#!/usr/bin/env python3
"""Exact pairwise-cone reconstruction for all archived UNIV_3 records."""
import argparse, gzip, hashlib, itertools, json
from fractions import Fraction as F

ARCHIVE_SHA="92b0cafc3b7793e2e81de3da7b78817c8b1dc50fb6b2c42c128cefd991480b6f"
H=(0,0,3,4,6,7)
STATES=[(r,s) for r in range(6) for s in range(r,6)]
EXPECTED={"empty_pairwise":1523,"cycle_inconsistent":483,"pairwise_feasible":630}

def constrain(lo,hi,a,b,strict=False):
    if a==0:return (lo,hi) if (b>0 if strict else b>=0) else None
    root=F(-b,a)
    if a>0:
        if root>lo[0]:lo=(root,not strict)
        elif root==lo[0]:lo=(root,lo[1] and not strict)
    else:
        if hi[0] is None or root<hi[0]:hi=(root,not strict)
        elif root==hi[0]:hi=(root,hi[1] and not strict)
    if hi[0] is not None and (lo[0]>hi[0] or (lo[0]==hi[0] and not(lo[1] and hi[1]))):return None
    return lo,hi

def forbidden(g0,g1):
    lo,hi=(F(0),False),(None,False)
    for a,b in (g0,g1):
        z=constrain(lo,hi,a,b)
        if z is None:return None
        lo,hi=z
    return constrain(lo,hi,g0[0]+g1[0],g0[1]+g1[1],True)

def merge(intervals):
    intervals=sorted(intervals,key=lambda z:(z[0][0],not z[0][1]));out=[]
    for z in intervals:
        if not out:out.append(z);continue
        (l,lc),(u,uc)=out[-1];(a,ac),(b,bc)=z
        if not(u is None or a<u or (a==u and (uc or ac))):out.append(z);continue
        if u is None or b is None:nu,nuc=None,False
        elif b>u:nu,nuc=b,bc
        elif b<u:nu,nuc=u,uc
        else:nu,nuc=u,uc or bc
        out[-1]=((l,lc),(nu,nuc))
    return out

def complement(bad):
    out=[];cur=(F(0),False)
    for (l,lc),(u,uc) in bad:
        if l>cur[0] or (l==cur[0] and cur[1] and not lc):out.append((cur,(l,not lc)))
        cur=(u,not uc)
        if u is None:return out
    out.append((cur,(None,False)))
    return [z for z in out if z[1][0] is None or z[0][0]<z[1][0] or (z[0][0]==z[1][0] and z[0][1] and z[1][1])]

def pair_allowed(a,b):
    total=(a[0]+b[0],a[1]+b[1]);bad=[]
    for x in STATES:
        for y in STATES:
            if (x[0]+y[0],x[1]+y[1])!=total or (x,y)==(a,b):continue
            g0=(H[x[0]]-H[a[0]],H[y[0]]-H[b[0]])
            g1=(H[x[1]]-H[a[1]],H[y[1]]-H[b[1]])
            z=forbidden(g0,g1)
            if z is not None:bad.append(z)
    return complement(merge(bad))

def ratio_edges(pair_intervals):
    edges=[]
    for (i,j),parts in zip(itertools.combinations(range(5),2),pair_intervals):
        if len(parts)!=1:raise ValueError("nonempty pair ratio set is not a single interval")
        (lo,lo_closed),(hi,hi_closed)=parts[0]
        if lo>0:edges.append((j,i,lo,not lo_closed))
        if hi is not None:edges.append((i,j,1/hi,not hi_closed))
    return edges

def bad_cycle(edges):
    adj={i:[] for i in range(5)}
    for u,v,c,strict in edges:adj[u].append((v,c,strict))
    for start in range(5):
        def dfs(path,product,strict):
            u=path[-1]
            for v,c,s in adj[u]:
                if v==start and len(path)>=2:
                    p=product*c;st=strict or s
                    if p>1 or (p==1 and st):return path+[start],p,st
                elif v>start and v not in path:
                    ans=dfs(path+[v],product*c,strict or s)
                    if ans:return ans
            return None
        ans=dfs([start],F(1),False)
        if ans:return ans
    return None

def main():
    p=argparse.ArgumentParser()
    p.add_argument("--archive",required=True);p.add_argument("--output",required=True)
    a=p.parse_args()
    digest=hashlib.sha256(open(a.archive,"rb").read()).hexdigest()
    if digest!=ARCHIVE_SHA:raise SystemExit("ABSTAIN: archive SHA-256 mismatch")
    records=[];seen=set()
    with gzip.open(a.archive,"rt",encoding="utf-8") as f:
        for line_no,line in enumerate(f,1):
            if not line.strip():continue
            rec=json.loads(line);idx=rec.get("idx")
            if type(idx)!=int or idx in seen:raise SystemExit(f"ABSTAIN: malformed/duplicate index at line {line_no}")
            seen.add(idx)
            if rec.get("type")=="UNIV_3":records.append(rec)
    if len(records)!=2636:raise SystemExit(f"ABSTAIN: expected 2636 UNIV_3 rows, got {len(records)}")
    empty=[];cycles=[];feasible=[]
    for rec in records:
        ms=[tuple(x) for x in rec["ms"]]
        comps=[pair_allowed(ms[i],ms[j]) for i,j in itertools.combinations(range(5),2)]
        empty_pairs=[list(pair) for pair,z in zip(itertools.combinations(range(5),2),comps) if not z]
        if empty_pairs:
            empty.append({"idx":rec["idx"],"empty_pairs":empty_pairs});continue
        witness=bad_cycle(ratio_edges(comps))
        if witness:
            cyc,product,strict=witness
            cycles.append({"idx":rec["idx"],"cycle":cyc,"product":str(product),"strict_edge":strict})
        else:feasible.append(rec["idx"])
    counts={"empty_pairwise":len(empty),"cycle_inconsistent":len(cycles),"pairwise_feasible":len(feasible)}
    if counts!=EXPECTED:raise SystemExit(f"ABSTAIN: category counts differ: {counts}")
    out={"status":"PASS","archive_sha256":digest,"univ3_records":len(records),
         "pair_constraints_rebuilt":len(records)*10,"counts":counts,
         "empty_pairwise_records":empty,"cycle_inconsistent_records":cycles,
         "pairwise_feasible_record_indices":feasible,
         "proof_interpretation":{
          "empty_pairwise":"At least one machine pair has no admissible positive weight ratio; every positive ratio is excluded by some exact two-machine Pareto-improving replacement.",
          "cycle_inconsistent":"Every pairwise ratio set is nonempty, but an exact directed cycle has multiplicative product > 1 (or product = 1 with a strict edge), impossible for positive weights.",
          "pairwise_feasible":"All ten pairwise ratio sets are nonempty and their exact multiplicative constraint graph has no contradictory cycle."},
         "scope_limit":"This classifies pairwise feasibility for the archived UNIV_3 category. The 630 pairwise-feasible records are classified separately for support sizes 2–5; exporter completeness and global theorem transfer remain open."}
    json.dump(out,open(a.output,"w",encoding="utf-8"),indent=2)
    print(json.dumps({"status":"PASS","archive_sha256":digest,"univ3_records":len(records),
        "pair_constraints_rebuilt":len(records)*10,"counts":counts,
        "cycle_witnesses":len(cycles),"feasible_ids":len(feasible)},indent=2))
if __name__=="__main__":main()
