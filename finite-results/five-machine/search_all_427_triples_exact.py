#!/usr/bin/env python3
"""Exhaustive exact search over the 427-record UNIV_3 triple universe.

Requires verify_244_blockers_exact.py in the same directory. It supplies exact
pairwise ratio intervals and exact active-set vertices. This version handles
open ratio endpoints exactly in the zero-face test, not just on the closure.
"""
import argparse, gzip, json, hashlib, itertools, collections, time
from fractions import Fraction as F
from verify_244_blockers_exact import H, STATES, exact_vertices, pair_allowed

ARCHIVE_SHA = "92b0cafc3b7793e2e81de3da7b78817c8b1dc50fb6b2c42c128cefd991480b6f"

def strict_forms(ms):
    pairs=[pair_allowed(ms[i],ms[j]) for i,j in itertools.combinations(range(5),2)]
    if any(not x for x in pairs) or any(len(x)!=1 for x in pairs):
        raise ValueError("record not in singleton pairwise-feasible class")
    strict=[]
    # Positive weights are strict inequalities lambda_i > 0.
    for i in range(5):
        row=[F(0)]*5; row[i]=1; strict.append(tuple(row))
    for (i,j),part in zip(itertools.combinations(range(5),2),pairs):
        (lo,lo_closed),(hi,hi_closed)=part[0]
        if lo>0 and not lo_closed:
            row=[F(0)]*5; row[i]=1; row[j]=-lo; strict.append(tuple(row))
        if hi is not None and not hi_closed:
            row=[F(0)]*5; row[j]=hi; row[i]=-1; strict.append(tuple(row))
    return strict

def blocks_positive_domain(verts,strict,support,old,new):
    a=[H[y[0]]-H[x[0]] for x,y in zip(old,new)]
    b=[H[y[1]]-H[x[1]] for x,y in zip(old,new)]
    G0=[F(0)]*5; G1=[F(0)]*5
    for j,i in enumerate(support):
        G0[i]=a[j]; G1[i]=b[j]
    vals=[(sum(z[i]*G0[i] for i in range(5)),sum(z[i]*G1[i] for i in range(5))) for z in verts]
    if any(x<0 or y<0 for x,y in vals):
        return False,0
    zero=[verts[k] for k,(x,y) in enumerate(vals) if x+y==0]
    if zero:
        # The zero face is conv(zero). A point in it satisfies every strict
        # form iff each strict form is positive at at least one zero vertex:
        # average all zero vertices to satisfy them simultaneously.
        positive_zero=all(any(sum(row[j]*z[j] for j in range(5))>0 for z in zero) for row in strict)
        if positive_zero:
            return False,len(zero)
    return True,len(zero)

def main():
    p=argparse.ArgumentParser()
    p.add_argument("--archive",required=True); p.add_argument("--pairwise",required=True)
    p.add_argument("--stored-ids",required=True); p.add_argument("--start",type=int,default=0)
    p.add_argument("--end",type=int,default=427); p.add_argument("--output",required=True)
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

    groups=collections.defaultdict(list)
    for t in itertools.product(STATES,repeat=3):
        groups[(sum(x[0] for x in t),sum(x[1] for x in t))].append(t)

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
                        "strict_forms":0,"blocker_records":0,"blocker_moves":0}
    t0=time.time()
    for n,idx in enumerate(target[a.start:a.end],a.start+1):
        rec=archive[idx]
        if rec.get("type")!="UNIV_3": raise SystemExit(f"FAIL {idx}: wrong archive type")
        ms=[tuple(x) for x in rec["ms"]]
        verts,active=exact_vertices(ms); strict=strict_forms(ms)
        candidates=0; blockers=[]; by_support=[]
        for support in itertools.combinations(range(5),3):
            old=tuple(ms[i] for i in support)
            key=(sum(x[0] for x in old),sum(x[1] for x in old))
            count=0
            for new in groups[key]:
                if new==old: continue
                candidates+=1; count+=1
                is_blocker,zero_count=blocks_positive_domain(verts,strict,list(support),list(old),list(new))
                if is_blocker:
                    g0=[0]*5; g1=[0]*5
                    for j,i in enumerate(support):
                        g0[i]=H[new[j][0]]-H[old[j][0]]
                        g1[i]=H[new[j][1]]-H[old[j][1]]
                    blockers.append({"support":list(support),"old":[list(x) for x in old],
                                     "new":[list(x) for x in new],"g0":list(map(str,g0)),
                                     "g1":list(map(str,g1)),"zero_vertices":zero_count})
            by_support.append(count)
        row={"idx":idx,"candidate_count":candidates,"candidate_counts_by_support":by_support,
             "vertices":len(verts),"active_sets":active,"strict_forms":len(strict),"blockers":blockers}
        records.append(row)
        totals["records"]+=1; totals["candidates"]+=candidates
        totals["vertices"]+=len(verts); totals["active_sets"]+=active; totals["strict_forms"]+=len(strict)
        if blockers:
            totals["blocker_records"]+=1; totals["blocker_moves"]+=len(blockers)
        if n%5==0: print("progress",n,totals,"seconds",round(time.time()-t0,1),flush=True)

    result={"archive_sha256":ah,"target_records":427,"range":[a.start,a.end],
            "declared_candidate_universe_total":universe_count,"batch_totals":totals,
            "records":records,
            "scope":"Exact positive-domain blocker test over the declared triple universe. Strict ratio endpoints and lambda_i>0 are handled explicitly. Four-machine moves and global theorem transfer are not covered."}
    with open(a.output,"w",encoding="utf-8") as f: json.dump(result,f,indent=2)
    print(json.dumps(totals,indent=2))
    if a.start==0 and a.end==427 and totals["candidates"]!=universe_count:
        raise SystemExit("FAIL: processed candidate count does not match full universe")

if __name__=="__main__": main()
