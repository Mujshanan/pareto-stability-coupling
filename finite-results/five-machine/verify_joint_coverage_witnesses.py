#!/usr/bin/env python3
"""Exact verifier for stable-weight witnesses against all 3-machine moves."""
import argparse, gzip, hashlib, itertools, json
from fractions import Fraction as F
from verify_244_blockers_exact import H, STATES, pair_allowed

ARCHIVE_SHA = "92b0cafc3b7793e2e81de3da7b78817c8b1dc50fb6b2c42c128cefd991480b6f"

def strict_forms(ms):
    pairs=[pair_allowed(tuple(ms[i]),tuple(ms[j])) for i,j in itertools.combinations(range(5),2)]
    if any(len(p)!=1 for p in pairs):
        raise ValueError("pair ratio set is not a singleton interval")
    forms=[]
    for i in range(5):
        row=[F(0)]*5; row[i]=F(1); forms.append(row)
    for (i,j),parts in zip(itertools.combinations(range(5),2),pairs):
        (lo,lo_closed),(hi,hi_closed)=parts[0]
        if lo>0 and not lo_closed:
            row=[F(0)]*5; row[i]=F(1); row[j]=-lo; forms.append(row)
        if hi is not None and not hi_closed:
            row=[F(0)]*5; row[j]=hi; row[i]=F(-1); forms.append(row)
    return forms

def main():
    p=argparse.ArgumentParser()
    p.add_argument("--archive",required=True)
    p.add_argument("--witnesses",required=True)
    p.add_argument("--output",required=True)
    a=p.parse_args()
    h=hashlib.sha256(open(a.archive,"rb").read()).hexdigest()
    if h!=ARCHIVE_SHA: raise SystemExit("ABSTAIN: archive SHA-256 mismatch")
    archive={}
    with gzip.open(a.archive,"rt",encoding="utf-8") as f:
        for line_no,line in enumerate(f,1):
            if line.strip():
                rec=json.loads(line); idx=rec.get("idx")
                if type(idx)!=int or idx in archive:
                    raise SystemExit(f"ABSTAIN: malformed/duplicate archive index at line {line_no}")
                archive[idx]=rec
    data=json.load(open(a.witnesses,encoding="utf-8"))
    if data.get("archive_sha256")!=h or data.get("record_count")!=378:
        raise SystemExit("ABSTAIN: witness manifest/archive identity or count mismatch")
    rays=data.get("rays"); assignments=data.get("assignments")
    if not isinstance(rays,list) or not isinstance(assignments,list) or len(assignments)!=378:
        raise SystemExit("ABSTAIN: malformed witness manifest")
    rows=[]
    for idx,k in assignments:
        if type(idx)!=int or type(k)!=int or not 0<=k<len(rays):
            raise SystemExit("ABSTAIN: malformed ray assignment")
        rows.append([idx,*rays[k]])
    ids=[r[0] for r in rows]
    if len(set(ids))!=378:
        raise SystemExit("ABSTAIN: duplicate witness record")
    groups={}
    for t in itertools.product(STATES,repeat=3):
        key=(sum(x[0] for x in t),sum(x[1] for x in t))
        groups.setdefault(key,[]).append(t)
    total_candidates=0
    for row in rows:
        if len(row)!=6 or type(row[0]) is not int:
            raise SystemExit("ABSTAIN: malformed witness tuple")
        idx=row[0]; rec=archive.get(idx)
        if rec is None or rec.get("type")!="UNIV_3":
            raise SystemExit(f"FAIL {idx}: missing/non-UNIV_3 source")
        ms=[tuple(x) for x in rec["ms"]]
        w=[F(x) for x in row[1:]]
        if any(x<=0 for x in w):
            raise SystemExit(f"FAIL {idx}: nonpositive weight")
        forms=strict_forms(ms)
        if any(sum(form[j]*w[j] for j in range(5))<=0 for form in forms):
            raise SystemExit(f"FAIL {idx}: weight violates a strict domain condition")
        count=0
        for support in itertools.combinations(range(5),3):
            old=tuple(ms[i] for i in support)
            key=(sum(x[0] for x in old),sum(x[1] for x in old))
            for new in groups[key]:
                if new==old: continue
                count+=1
                g0=[0]*5; g1=[0]*5
                for j,i in enumerate(support):
                    g0[i]=H[new[j][0]]-H[old[j][0]]
                    g1[i]=H[new[j][1]]-H[old[j][1]]
                x=sum(w[i]*g0[i] for i in range(5))
                y=sum(w[i]*g1[i] for i in range(5))
                if x>=0 and y>=0 and x+y>0:
                    raise SystemExit(f"FAIL {idx}: improving triple move {support}, {old} -> {new}")
        total_candidates+=count
    family=data.get("family_covered_records")
    if not isinstance(family,list) or len(family)!=8 or set(ids)&set(family) or len(set(family))!=8:
        raise SystemExit("ABSTAIN: family-covered record partition malformed")
    result={"status":"PASS","archive_sha256":h,"witness_records":len(rows),
            "candidate_moves_checked":total_candidates,"strict_domain_checks":len(rows),
            "family_covered_records":len(family),
            "claim":"Each listed witness record has one strictly admissible positive weight at which no move in the declared 3-machine replacement universe is Pareto-improving.",
            "nonclaim":"This does not establish stability at every weight on the 378 witness records; the 8 family-covered records are certified separately by exact Farkas certificates; four-machine moves remain outside scope."}
    json.dump(result,open(a.output,"w",encoding="utf-8"),indent=2)
    print(json.dumps(result,indent=2))

if __name__=="__main__": main()
