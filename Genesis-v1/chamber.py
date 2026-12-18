"""Genesis v1.0 offline scenario layer. Only synthetic, trusted local fixtures."""
import json
import multiprocessing as mp
import os
from pathlib import Path
import sys
from baseline.genesis import verify_golden

ROOT = Path(__file__).resolve().parent
ROLES = json.loads((ROOT/'baseline/roles.json').read_text())['agents']


def analyze(i, case, reports):
    rows = case['rows']
    if i == 1:
        return dict(records=rows, raw_lb=sum(x[2] for x in rows))
    if i == 2:
        return dict(undated=sorted({r for _, r, _, _, w in rows if w == 'unknown'}),
                    question='Which week owns each undated batch?')
    if i == 3:
        return dict(hypothesis='A photo may repeat an existing batch.',
                    excess_if_all_copies_counted=sum(x[2] for x in rows)
                    - sum({r: lb for _, r, lb, _, _ in rows}.values()))
    if i == 4:
        return {s: {'hamburger':'beef','beef':'beef','pork':'pork'}.get(k, '?')
                for s, _, _, k, _ in rows}
    if i == 5:
        return {r: sorted(s for s, root, *_ in rows if root == r)
                for r in sorted({x[1] for x in rows})}
    if i == 6:
        low = high = 0
        for _, lb, kind, week in {r:(r,lb,k,w) for _,r,lb,k,w in rows}.values():
            if kind in ('beef','hamburger'):
                low += lb * (week == 'current')
                high += lb * (week != 'prior')
        return dict(min_lb=low, max_lb=high, assumption='Each root represents one batch.')
    if i == 7:
        flags = []
        if len({x[0] for x in rows}) != len(rows):
            flags.append('Repeated record ID')
        for root in sorted({x[1] for x in rows}):
            if len({tuple(x[2:]) for x in rows if x[1] == root}) > 1:
                flags.append('Inconsistent copies of '+root)
        return dict(flags=flags, challenge='A second image cannot establish the week.')
    obs, conflict, cause, kinds, roots, sim, audit = reports
    reasons = list(audit['flags'])
    if case.get('stop') is not False:
        reasons.append('STOP')
    if '?' in kinds.values():
        reasons.append('Unknown product')
    if obs['raw_lb'] - cause['excess_if_all_copies_counted'] != sum(
            next(x[2] for x in rows if x[1] == r) for r in roots):
        reasons.append('Lineage mismatch')
    review = case['review']
    if review is not None and (not isinstance(review, dict)
            or set(review) != {'root','week','source'}
            or review['root'] not in conflict['undated']
            or review['week'] not in ('prior','current')
            or review['source'] != 'register-'+review['root']):
        reasons.append('Review does not match unresolved batch')
        review = None
    total = 0
    for root, ids in roots.items():
        s, _, lb, _, w = next(x for x in rows if x[0] == ids[0])
        if w == 'unknown':
            if review and review['root'] == root:
                w = review['week']
            else:
                reasons.append('Check original register for '+root)
        if kinds[s] == 'beef' and w == 'current':
            total += lb
    if not sim['min_lb'] <= total <= sim['max_lb']:
        reasons.append('Outside simulated range')
    return dict(state='HOLD' if reasons else 'READY_FOR_REVIEW',
                proposed_lb=None if reasons else total, reasons=reasons, actions=[])


def worker(i, case, pipe):
    try:
        pipe.send((os.getpid(), analyze(i, case, pipe.recv())))
    finally:
        pipe.close()


def run(case):
    if not verify_golden()[0]:
        raise ValueError('Invalid baseline')
    rows = case['rows']
    if not rows or any(not (isinstance(s,str) and s.strip() and isinstance(r,str)
            and r.strip() and type(lb) is int and lb > 0 and isinstance(k,str)
            and w in ('prior','current','unknown')) for s,r,lb,k,w in rows):
        raise ValueError('Invalid fixture')
    jobs, reports, pids = [], [], []
    try:
        for i in range(1,9):
            conn, child = mp.Pipe()
            proc = mp.Process(target=worker, args=(i,case,child))
            proc.start()
            child.close()
            jobs.append((proc, conn))
        for i,(proc,conn) in enumerate(jobs):
            conn.send(reports if i == 7 else [])
            if not conn.poll(10):
                raise TimeoutError('Incomplete chamber')
            pid, result = conn.recv()
            proc.join(3)
            if proc.exitcode != 0 or pid != proc.pid or pid in pids:
                raise RuntimeError('Worker mismatch')
            pids.append(pid)
            reports.append(result)
        return dict(fixture=case, workers=pids, reports={
            role['name']: report for role,report in zip(ROLES,reports)})
    finally:
        for proc,conn in jobs:
            conn.close()
            if proc.is_alive():
                proc.terminate()
            proc.join()


if __name__ == '__main__':
    data = json.loads((Path(sys.argv[1]) if len(sys.argv)>1 else ROOT/'case.json').read_text())
    print(json.dumps(run(data), indent=2))
