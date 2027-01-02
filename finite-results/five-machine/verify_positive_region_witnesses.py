#!/usr/bin/env python3
"""Independent exact checker for rational witnesses of nonempty triple regions."""
import argparse, gzip, json, hashlib, itertools
from fractions import Fraction as F

H=(0,0,3,4,6,7)
STATES=[(r,s) for r in range(6) for s in range(r,6)]
ARCHIVE_SHA="92b0cafc3b7793e2e81de3da7b78817c8b1dc50fb6b2c42c128cefd991480b6f"
WITNESS_GZIP_SHA="5ef6621fe3572023bdf440c802009e1e2e97b3d39b75ddcf4070540087acda8b"

def constrain(lo,hi,a,b,strict=False):
    if a==0:
        return (lo,hi) if (b>0 if strict else b>=0) else None
    root=F(-b,a)
    if a>0:
        if root>lo[0]: lo=(root,not strict)
        elif root==lo[0]: lo=(root,lo[1] and not strict)
    else:
        if hi[0] is None or root<hi[0]: hi=(root,not strict)
        elif root==hi[0]: hi=(root,hi[1] and not strict)
    if hi[0] is not None and (lo[0]>hi[0] or (lo[0]==hi[0] and not(lo[1] and hi[1]))):
        return None
    return lo,hi

def forbidden(g0,g1):
    lo,hi=(F(0),False),(None,False)
    for a,b in (g0,g1):
        z=constrain(lo,hi,a,b)
        if z is None: return None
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
        if l>cur[0] or (l==cur[0] and cur[1] and not lc):
            out.append((cur,(l,not lc)))
        cur=(u,not uc)
        if u is None: return out
    out.append((cur,(None,False)))
    return [z for z in out if z[1][0] is None or z[0][0]<z[1][0] or
            (z[0][0]==z[1][0] and z[0][1] and z[1][1])]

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

def exact_domain(ms):
    weak=[]; strict=[]
    for i in range(5):
        v=[F(0)]*5; v[i]=1; strict.append(v)
    for i,j in itertools.combinations(range(5),2):
        parts=pair_allowed(ms[i],ms[j])
        if len(parts)!=1: raise ValueError("pairwise domain is not a singleton interval")
        (lo,lc),(hi,hc)=parts[0]
        if lo>0:
            v=[F(0)]*5; v[j]=1; v[i]=-lo
            (weak if lc else strict).append(v)
        if hi is not None:
            v=[F(0)]*5; v[i]=hi; v[j]=-1
            (weak if hc else strict).append(v)
    return weak,strict

def main():
    p=argparse.ArgumentParser()
    p.add_argument("--archive",required=True)
    p.add_argument("--witnesses",required=True)
    a=p.parse_args()
    ah=hashlib.sha256(open(a.archive,"rb").read()).hexdigest()
    wh=hashlib.sha256(open(a.witnesses,"rb").read()).hexdigest()
    if ah!=ARCHIVE_SHA: raise SystemExit("ABSTAIN: archive SHA mismatch")
    if wh!=WITNESS_GZIP_SHA: raise SystemExit("ABSTAIN: witness bundle SHA mismatch")
    archive={}
    with gzip.open(a.archive,"rt",encoding="utf-8") as f:
        for line_no,line in enumerate(f,1):
            if line.strip():
                r=json.loads(line); idx=r.get("idx")
                if type(idx)!=int or idx in archive:
                    raise SystemExit(f"ABSTAIN: malformed/duplicate archive index at line {line_no}")
                archive[idx]=r
    with gzip.open(a.witnesses,"rt",encoding="utf-8") as f:
        report=json.load(f)
    if report.get("archive_sha256")!=ah: raise SystemExit("ABSTAIN: embedded archive hash mismatch")
    totals=report["totals"]
    if totals.get("records")!=427 or totals.get("candidate_moves")!=435206 or totals.get("distinct_gain_pairs")!=340943 or totals.get("exact_witnesses")!=195345:
        raise SystemExit("ABSTAIN: witness summary totals mismatch")
    checked=0; records=0
    for row in report["records"]:
        idx=row["idx"]
        if archive[idx].get("type")!="UNIV_3": raise SystemExit(f"FAIL {idx}: wrong archive record type")
        ms=archive[idx]["ms"]
        weak,strict=exact_domain(ms)
        for g0s,g1s,lams in row["witnesses"]:
            g0=list(map(F,g0s)); g1=list(map(F,g1s)); lam=list(map(F,lams))
            if len(g0)!=5 or len(g1)!=5 or len(lam)!=5: raise SystemExit(f"FAIL {idx}: vector length")
            if sum(lam)!=1: raise SystemExit(f"FAIL {idx}: normalization")
            if any(sum(a*b for a,b in zip(v,lam))<0 for v in weak): raise SystemExit(f"FAIL {idx}: weak domain constraint")
            if any(sum(a*b for a,b in zip(v,lam))<=0 for v in strict): raise SystemExit(f"FAIL {idx}: strict domain constraint")
            x=sum(a*b for a,b in zip(g0,lam)); y=sum(a*b for a,b in zip(g1,lam))
            if x<0 or y<0 or x+y<=0: raise SystemExit(f"FAIL {idx}: blocking predicate")
            checked+=1
        if row["exact_witnesses"]!=len(row["witnesses"]): raise SystemExit(f"FAIL {idx}: row count")
        records+=1
    if records!=427 or checked!=195345: raise SystemExit("FAIL: aggregate count mismatch")
    print(json.dumps({"records":records,"exact_witnesses_rechecked":checked,"failures":0,
                      "archive_sha256":ah,"witness_bundle_sha256":wh},indent=2))

if __name__=="__main__": main()
