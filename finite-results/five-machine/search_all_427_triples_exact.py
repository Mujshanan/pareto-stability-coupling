#!/usr/bin/env python3
"""Exhaustive exact search of the declared 427-record UNIV_3 triple universe.

Requires verify_244_blockers_exact.py in the same directory. That module
provides exact pairwise ratio constraints, exact active-set vertices, and the
closed-cone blocker predicate. This search is exhaustive for the declared
three-machine candidate universe, but conservative at open ratio endpoints.
"""
import argparse, gzip, json, hashlib, itertools, collections, time
from verify_244_blockers_exact import H, STATES, exact_vertices, verify_move

ARCHIVE_SHA = "92b0cafc3b7793e2e81de3da7b78817c8b1dc50fb6b2c42c128cefd991480b6f"

def main():
    p=argparse.ArgumentParser()
    p.add_argument("--archive",required=True)
    p.add_argument("--pairwise",required=True)
    p.add_argument("--stored-ids",required=True)
    p.add_argument("--start",type=int,default=0)
    p.add_argument("--end",type=int,default=427)
    p.add_argument("--output",required=True)
    a=p.parse_args()
    ah=hashlib.sha256(open(a.archive,"rb").read()).hexdigest()
    if ah!=ARCHIVE_SHA: raise SystemExit("ABSTAIN: archive SHA mismatch")
    archive={}
    with gzip.open(a.archive,"rt",encoding="utf-8") as f:
        for line_no,line in enumerate(f,1):
            if line.strip():
                r=json.loads(line); idx=r.get("idx")
                if type(idx)!=int or idx in archive:
                    raise SystemExit(f"ABSTAIN: malformed/duplicate archive index at line {line_no}")
                archive[idx]=r
    pair=json.load(open(a.pairwise,encoding="utf-8"))
    stored=set(json.load(open(a.stored_ids,encoding="utf-8")))
    if pair.get("archive_sha256")!=ah: raise SystemExit("ABSTAIN: pairwise/archive hash mismatch")
    pair_ids=set(pair["pairwise_feasible_record_indices"])
    if len(pair_ids)!=630 or len(stored)!=203 or not stored<=pair_ids:
        raise SystemExit("ABSTAIN: pairwise/stored partition mismatch")
    target=sorted(pair_ids-stored)
    if len(target)!=427 or not 0<=a.start<=a.end<=427:
        raise SystemExit("ABSTAIN: invalid target/range")

    # S^3 is the set of all ordered triples of admissible machine states.
    groups=collections.defaultdict(list)
    for t in itertools.product(STATES,repeat=3):
        groups[(sum(x[0] for x in t),sum(x[1] for x in t))].append(t)

    # Regenerate the full candidate-universe count, not a stored count.
    universe_count=0
    for idx in target:
        ms=archive[idx]["ms"]
        for support in itertools.combinations(range(5),3):
            old=tuple(tuple(ms[i]) for i in support)
            key=(sum(x[0] for x in old),sum(x[1] for x in old))
            universe_count+=sum(t!=old for t in groups[key])
    if universe_count!=435206:
        raise SystemExit(f"ABSTAIN: expected 435206 candidates, got {universe_count}")

    records=[]; totals={"records":0,"candidates":0,"vertices":0,"active_sets":0,
                        "blocker_records":0,"blocker_moves":0}
    t0=time.time()
    for n,idx in enumerate(target[a.start:a.end],a.start+1):
        rec=archive[idx]
        if rec.get("type")!="UNIV_3": raise SystemExit(f"FAIL {idx}: wrong archive type")
        ms=[tuple(x) for x in rec["ms"]]
        verts,active=exact_vertices(ms)
        candidates=0; blockers=[]; by_support=[]
        for support in itertools.combinations(range(5),3):
            old=tuple(ms[i] for i in support)
            key=(sum(x[0] for x in old),sum(x[1] for x in old))
            count=0
            for new in groups[key]:
                if new==old: continue
                candidates+=1; count+=1
                if verify_move(verts,ms,list(support),list(old),list(new)):
                    g0=[0]*5; g1=[0]*5
                    for j,i in enumerate(support):
                        g0[i]=H[new[j][0]]-H[old[j][0]]
                        g1[i]=H[new[j][1]]-H[old[j][1]]
                    zero=sum(1 for z in verts if sum(z[i]*(g0[i]+g1[i]) for i in range(5))==0)
                    blockers.append({"support":list(support),"old":[list(x) for x in old],
                                     "new":[list(x) for x in new],"g0":list(map(str,g0)),
                                     "g1":list(map(str,g1)),"zero_vertices":zero})
            by_support.append(count)
        row={"idx":idx,"candidate_count":candidates,"candidate_counts_by_support":by_support,
             "vertices":len(verts),"active_sets":active,"blockers":blockers}
        records.append(row)
        totals["records"]+=1; totals["candidates"]+=candidates
        totals["vertices"]+=len(verts); totals["active_sets"]+=active
        if blockers:
            totals["blocker_records"]+=1; totals["blocker_moves"]+=len(blockers)
        if n%5==0: print("progress",n,totals,"seconds",round(time.time()-t0,1),flush=True)

    result={"archive_sha256":ah,"target_records":427,"range":[a.start,a.end],
            "declared_candidate_universe_total":universe_count,"batch_totals":totals,
            "records":records,
            "scope":"Exhaustive exact search for the selected records over all ordered resource-preserving triple replacements. The closed-cone predicate is sufficient and can be conservative at open endpoints; this does not cover four-machine moves or prove global stability."}
    with open(a.output,"w",encoding="utf-8") as f: json.dump(result,f,indent=2)
    print(json.dumps(totals,indent=2))
    if a.start==0 and a.end==427 and totals["candidates"]!=universe_count:
        raise SystemExit("FAIL: processed candidate count does not match full universe")

if __name__=="__main__": main()
