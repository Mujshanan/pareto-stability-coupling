#!/usr/bin/env python3
"""Exact Farkas verifier for 8 triple-family coverage certificates."""
import argparse, gzip, hashlib, itertools, json
from fractions import Fraction as F
from verify_244_blockers_exact import H, STATES, pair_allowed
try:
    from verify_244_blockers_exact import exact_vertices
except ImportError:
    from verify_244_blockers_exact import vertices_exact as exact_vertices

ARCHIVE_SHA = "92b0cafc3b7793e2e81de3da7b78817c8b1dc50fb6b2c42c128cefd991480b6f"

def forced_rows(ms):
    groups={}
    for t in itertools.product(STATES,repeat=3):
        key=(sum(x[0] for x in t),sum(x[1] for x in t))
        groups.setdefault(key,[]).append(t)
    forced=set()
    candidate_count=0
    for support in itertools.combinations(range(5),3):
        old=tuple(tuple(ms[i]) for i in support)
        key=(sum(x[0] for x in old),sum(x[1] for x in old))
        for new in groups[key]:
            if new==old: continue
            candidate_count+=1
            g0=[0]*5;g1=[0]*5
            for j,i in enumerate(support):
                g0[i]=H[new[j][0]]-H[old[j][0]]
                g1[i]=H[new[j][1]]-H[old[j][1]]
            if not any(g0) and any(g1): forced.add(tuple(g1))
            elif any(g0) and not any(g1): forced.add(tuple(g0))
    return forced,candidate_count

def strict_forms(ms):
    forms=[]
    for i in range(5):
        row=[F(0)]*5; row[i]=F(1); forms.append(row)
    for (i,j) in itertools.combinations(range(5),2):
        parts=pair_allowed(tuple(ms[i]),tuple(ms[j]))
        if len(parts)!=1: raise ValueError("non-singleton pair interval")
        (lo,lo_closed),(hi,hi_closed)=parts[0]
        if lo>0 and not lo_closed:
            row=[F(0)]*5; row[i]=F(1); row[j]=-lo; forms.append(row)
        if hi is not None and not hi_closed:
            row=[F(0)]*5; row[j]=hi; row[i]=F(-1); forms.append(row)
    return forms

def constraint_rows(ms,forced):
    A=[]
    for i in range(5):
        row=[F(0)]*5;row[i]=F(-1);A.append(row)
    for (i,j) in itertools.combinations(range(5),2):
        parts=pair_allowed(tuple(ms[i]),tuple(ms[j]))
        if len(parts)!=1: raise ValueError("non-singleton pair interval")
        (lo,_),(hi,_)=parts[0]
        if lo>0:
            row=[F(0)]*5;row[i]=F(-1);row[j]=lo;A.append(row)
        if hi is not None:
            row=[F(0)]*5;row[i]=F(1);row[j]=-hi;A.append(row)
    for g in sorted(forced):
        A.append([F(x) for x in g])
    return A

def main():
    p=argparse.ArgumentParser()
    p.add_argument("--archive",required=True)
    p.add_argument("--certificates",required=True)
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
    data=json.load(open(a.certificates,encoding="utf-8"))
    if data.get("archive_sha256")!=h or len(data.get("certificates",[]))!=8:
        raise SystemExit("ABSTAIN: certificate manifest/archive mismatch")
    total_candidates=total_forced=total_rows=0
    total_vertices=total_active_sets=0
    for cert in data["certificates"]:
        idx=cert["idx"]; rec=archive.get(idx)
        if rec is None or rec.get("type")!="UNIV_3":
            raise SystemExit(f"FAIL {idx}: missing/non-UNIV_3 archive record")
        forced,ncand=forced_rows(rec["ms"])
        A=constraint_rows(rec["ms"],forced)
        verts,active=exact_vertices(rec["ms"])
        avg=[sum((v[j] for v in verts),F(0))/len(verts) for j in range(5)]
        if any(sum(row[j]*avg[j] for j in range(5))<=0 for row in strict_forms(rec["ms"])):
            raise SystemExit(f"FAIL {idx}: strict positive domain not independently witnessed")
        total_vertices+=len(verts); total_active_sets+=active
        if len(A)!=cert["row_count"] or len(forced)!=cert["forced_vector_count"]:
            raise SystemExit(f"FAIL {idx}: regenerated constraint dimensions differ")
        y=[F(0)]*len(A)
        for k,value in cert["multipliers"]:
            if type(k)!=int or not 0<=k<len(A) or y[k]!=0:
                raise SystemExit(f"FAIL {idx}: malformed/duplicate multiplier index")
            y[k]=F(value)
            if y[k]<0: raise SystemExit(f"FAIL {idx}: negative Farkas multiplier")
        target=[F(x) for x in cert["target"]]
        lhs=[sum(y[k]*A[k][j] for k in range(len(A))) for j in range(5)]
        if lhs!=target:
            raise SystemExit(f"FAIL {idx}: exact Farkas identity mismatch: {lhs} != {target}")
        if cert["target_name"]=="sum_lambda":
            if target!=[F(1)]*5:
                raise SystemExit(f"FAIL {idx}: wrong normalization target")
        elif cert["target_name"]=="lambda_0":
            if target!=[F(1),F(0),F(0),F(0),F(0)]:
                raise SystemExit(f"FAIL {idx}: wrong strict-coordinate target")
        else:
            raise SystemExit(f"FAIL {idx}: unknown target")
        total_candidates+=ncand;total_forced+=len(forced);total_rows+=len(A)
    result={"status":"PASS","archive_sha256":h,"coverage_records":8,
            "candidate_moves_enumerated":total_candidates,
            "unique_forced_gain_vectors":total_forced,
            "constraint_rows_rebuilt":total_rows,
            "exact_vertices_rebuilt":total_vertices,
            "active_sets_solved":total_active_sets,
            "strict_domain_nonempty_checks":8,
            "exact_farkas_identities":8,
            "claim":"For every admissible positive weight on each listed record, at least one resource-preserving triple move with one gain coordinate identically zero has strictly positive gain in the other coordinate.",
            "proof":"If no such move improved, every regenerated forced gain row would satisfy g dot lambda <= 0. The nonnegative exact multipliers combine these rows and valid closed-domain inequalities to either sum(lambda)<=0 or lambda_0<=0, contradicting normalization or strict positivity."}
    json.dump(result,open(a.output,"w",encoding="utf-8"),indent=2)
    print(json.dumps(result,indent=2))

if __name__=="__main__": main()
