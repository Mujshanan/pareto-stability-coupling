#!/usr/bin/env python3
"""Exact active-set replay of the 203 stored and 286 fresh UNIV_3 blockers.

The 435206 candidate count is regenerated, but this is not a full search for
additional blockers on all 427 target records. No four-machine or global claim.
"""
import argparse, gzip, json, hashlib, itertools, collections
from fractions import Fraction as F

H=(0,0,3,4,6,7)
STATES=[(r,s) for r in range(6) for s in range(r,6)]
ARCHIVE_SHA="92b0cafc3b7793e2e81de3da7b78817c8b1dc50fb6b2c42c128cefd991480b6f"

def constrain(lo,hi,a,b,strict=False):
    if a==0: return (lo,hi) if (b>0 if strict else b>=0) else None
    root=F(-b,a)
    if a>0:
        if root>lo[0]: lo=(root,not strict)
        elif root==lo[0]: lo=(root,lo[1] and not strict)
    else:
        if hi[0] is None or root<hi[0]: hi=(root,not strict)
        elif root==hi[0]: hi=(root,hi[1] and not strict)
    if hi[0] is not None and (lo[0]>hi[0] or (lo[0]==hi[0] and not(lo[1] and hi[1]))): return None
    return lo,hi

def forbidden(g0,g1):
    lo,hi=(F(0),False),(None,False)
    for a,b in (g0,g1):
        z=constrain(lo,hi,a,b)
        if z is None:return None
        lo,hi=z
    return constrain(lo,hi,g0[0]+g1[0],g0[1]+g1[1],True)

def merge(intervals):
    intervals=sorted(intervals,key=lambda z:(z[0][0],not z[0][1])); out=[]
    for z in intervals:
        if not out: out.append(z); continue
        (l,lc),(u,uc)=out[-1]; (a,ac),(b,bc)=z
        if not(u is None or a<u or (a==u and (uc or ac))):
            out.append(z); continue
        if u is None or b is None: nu,nuc=None,False
        elif b>u: nu,nuc=b,bc
        elif b<u: nu,nuc=u,uc
        else: nu,nuc=u,uc or bc
        out[-1]=((l,lc),(nu,nuc))
    return out

def complement(bad):
    out=[]; cur=(F(0),False)
    for (l,lc),(u,uc) in bad:
        if l>cur[0] or (l==cur[0] and cur[1] and not lc): out.append((cur,(l,not lc)))
        cur=(u,not uc)
        if u is None:return out
    out.append((cur,(None,False)))
    return [z for z in out if z[1][0] is None or z[0][0]<z[1][0] or (z[0][0]==z[1][0] and z[0][1] and z[1][1])]

def pair_allowed(a,b):
    total=(a[0]+b[0],a[1]+b[1]); bad=[]
    for x in STATES:
        for y in STATES:
            if (x[0]+y[0],x[1]+y[1])!=total or (x,y)==(a,b): continue
            g0=(H[x[0]]-H[a[0]],H[y[0]]-H[b[0]])
            g1=(H[x[1]]-H[a[1]],H[y[1]]-H[b[1]])
            z=forbidden(g0,g1)
            if z is not None: bad.append(z)
    return complement(merge(bad))

def solve(A,b):
    n=len(b); M=[[F(x) for x in row]+[F(y)] for row,y in zip(A,b)]
    for c in range(n):
        p=next((r for r in range(c,n) if M[r][c]),None)
        if p is None:return None
        M[c],M[p]=M[p],M[c]; z=M[c][c]; M[c]=[v/z for v in M[c]]
        for r in range(n):
            if r!=c and M[r][c]:
                z=M[r][c]; M[r]=[M[r][j]-z*M[c][j] for j in range(n+1)]
    return tuple(M[i][-1] for i in range(n))

def exact_vertices(ms):
    pairs=[pair_allowed(ms[i],ms[j]) for i,j in itertools.combinations(range(5),2)]
    if any(not x for x in pairs) or any(len(x)!=1 for x in pairs):
        raise ValueError("record not in the singleton pairwise-feasible class")
    rows=[]
    for i in range(5):
        v=[F(0)]*5; v[i]=1; rows.append(v)
    for (i,j),part in zip(itertools.combinations(range(5),2),pairs):
        (lo,_),(hi,_)=part[0]
        if lo>0:
            v=[F(0)]*5; v[i]=1; v[j]=-lo; rows.append(v)
        if hi is not None:
            v=[F(0)]*5; v[j]=hi; v[i]=-1; rows.append(v)
    verts=set(); active=0
    for ids in itertools.combinations(range(len(rows)),4):
        active+=1
        v=solve([[F(1)]*5]+[rows[k] for k in ids],[1,0,0,0,0])
        if v is not None and all(sum(row[j]*v[j] for j in range(5))>=0 for row in rows):
            verts.add(v)
    if not verts: raise ValueError("no vertices")
    return sorted(verts),active

def verify_move(verts,ms,support,old,new,g0=None,g1=None):
    if len(support)!=3 or len(set(support))!=3 or any(type(i)!=int or not 0<=i<5 for i in support):
        raise ValueError("bad support")
    if [tuple(ms[i]) for i in support]!=[tuple(x) for x in old]:
        raise ValueError("old-state/archive mismatch")
    if len(old)!=3 or len(new)!=3: raise ValueError("bad move size")
    for s in old+new:
        if len(s)!=2 or any(type(x)!=int for x in s) or not 0<=s[0]<=s[1]<=5:
            raise ValueError("bad machine state")
    if sum(x[0] for x in old)!=sum(x[0] for x in new) or sum(x[1] for x in old)!=sum(x[1] for x in new):
        raise ValueError("resource totals changed")
    a=[H[y[0]]-H[x[0]] for x,y in zip(old,new)]
    b=[H[y[1]]-H[x[1]] for x,y in zip(old,new)]
    G0=[F(0)]*5; G1=[F(0)]*5
    for j,i in enumerate(support): G0[i]=a[j]; G1[i]=b[j]
    if g0 is not None and list(map(str,G0))!=g0: raise ValueError("g0 mismatch")
    if g1 is not None and list(map(str,G1))!=g1: raise ValueError("g1 mismatch")
    vals=[(sum(v[i]*G0[i] for i in range(5)),sum(v[i]*G1[i] for i in range(5))) for v in verts]
    if any(x<0 or y<0 for x,y in vals): return False
    zero=[verts[k] for k,(x,y) in enumerate(vals) if x+y==0]
    return not (zero and all(any(v[j]>0 for v in zero) for j in range(5)))

def main():
    p=argparse.ArgumentParser()
    p.add_argument("--archive",required=True); p.add_argument("--pairwise",required=True)
    p.add_argument("--stored-ids",required=True); p.add_argument("--report",required=True)
    p.add_argument("--start",type=int,default=0); p.add_argument("--end",type=int,default=244)
    p.add_argument("--output",required=True); a=p.parse_args()
    h=hashlib.sha256(open(a.archive,"rb").read()).hexdigest()
    if h!=ARCHIVE_SHA: raise SystemExit("ABSTAIN: archive SHA mismatch")
    archive={}
    with gzip.open(a.archive,"rt",encoding="utf-8") as f:
        for n,line in enumerate(f,1):
            if line.strip():
                r=json.loads(line); i=r.get("idx")
                if type(i)!=int or i in archive: raise SystemExit(f"ABSTAIN: malformed archive line {n}")
                archive[i]=r
    pair=json.load(open(a.pairwise,encoding="utf-8")); stored=set(json.load(open(a.stored_ids,encoding="utf-8")))
    rep=json.load(open(a.report,encoding="utf-8")); fresh=rep["fresh_alternative_triple_search"]
    if pair.get("archive_sha256")!=h or rep.get("archive_sha256")!=h: raise SystemExit("ABSTAIN: report/archive hash mismatch")
    pair_ids=set(pair["pairwise_feasible_record_indices"]); fresh_ids=set(fresh["record_indices"])
    per={x["idx"]:x for x in fresh["per_record"]}
    if (len(pair_ids),len(stored),len(fresh_ids))!=(630,203,41) or stored&fresh_ids or len(stored|fresh_ids)!=244:
        raise SystemExit("ABSTAIN: blocker record partition mismatch")
    if not stored<=pair_ids or not fresh_ids<=(pair_ids-stored): raise SystemExit("ABSTAIN: blocker IDs outside pairwise-feasible set")
    if sum(len(per[i]["blockers"]) for i in fresh_ids)!=286: raise SystemExit("ABSTAIN: fresh move count mismatch")
    target=pair_ids-stored
    S=STATES; groups=collections.defaultdict(list)
    for t in itertools.product(S,repeat=3): groups[(sum(x[0] for x in t),sum(x[1] for x in t))].append(t)
    candidates=0
    for idx in target:
        ms=archive[idx]["ms"]
        for support in itertools.combinations(range(5),3):
            old=tuple(tuple(ms[i]) for i in support); key=(sum(x[0] for x in old),sum(x[1] for x in old))
            candidates+=sum(t!=old for t in groups[key])
    if candidates!=435206 or candidates!=fresh["candidate_replacements_checked"]:
        raise SystemExit("ABSTAIN: candidate-universe count mismatch")
    ids=sorted(stored|fresh_ids)
    if not 0<=a.start<=a.end<=244: raise SystemExit("ABSTAIN: invalid replay range")
    totals={"records":0,"vertices":0,"active_sets":0,"moves":0,"passed":0}; failures=[]
    for idx in ids[a.start:a.end]:
        rec=archive[idx]; ms=rec["ms"]
        if rec.get("type")!="UNIV_3": raise SystemExit(f"FAIL {idx}: wrong archive type")
        verts,active=exact_vertices(ms); totals["records"]+=1; totals["vertices"]+=len(verts); totals["active_sets"]+=active
        if idx in stored:
            support=rec["Q"]; old=[ms[i] for i in support]; new=rec["y"]
            ok=verify_move(verts,ms,support,old,new); totals["moves"]+=1; totals["passed"]+=int(ok)
            if not ok: failures.append({"idx":idx,"kind":"stored"})
        else:
            for m in per[idx]["blockers"]:
                ok=verify_move(verts,ms,m["support"],m["old"],m["new"],m["g0"],m["g1"])
                totals["moves"]+=1; totals["passed"]+=int(ok)
                if not ok: failures.append({"idx":idx,"kind":"fresh"})
    result={"archive_sha256":h,"range":[a.start,a.end],"stored_records":203,"fresh_records":41,
            "fresh_moves":286,"fresh_candidate_count_recomputed":candidates,
            "exact_active_set_replay":totals,"failures":failures,
            "scope":"Exact full active-set replay of the 203 stored moves and 286 fresh moves. The 435206 candidate count is regenerated, but the full candidate blocker search is not rerun."}
    json.dump(result,open(a.output,"w",encoding="utf-8"),indent=2); print(json.dumps(result,indent=2))
    if failures or totals["moves"]!=totals["passed"]: raise SystemExit(1)

if __name__=="__main__": main()
