#!/usr/bin/env python3
"""Exact four-triple-move exclusion for the two candidate minimal cores.
Stdlib only; all branch feasibility and vertex arithmetic use Fraction.

For t in {3,4}, the core is ((1,1),(1,t),(2,5)). Four 3-machine
resource-preserving redistributions suffice to prove that for every strictly
positive core weight vector, at least one move is Pareto-positive at a=5/2.
All payoff slopes in these moves are nonpositive, so the same obstruction
persists for every 1<a<=5/2. Any larger configuration containing the core
inherits these blocking moves by leaving all filler machines unchanged.
"""
from fractions import Fraction as F
from itertools import combinations, product

Q=(0,0,1,3,6,10)
S={(r,s) for r in range(6) for s in range(r,6)}

def payoff(k,a): return a*int(k>=1)+Q[k]
def dot(u,v): return sum(x*y for x,y in zip(u,v))

def solve3(A,b):
    M=[[F(x) for x in row]+[F(rhs)] for row,rhs in zip(A,b)]
    for k in range(3):
        p=next((i for i in range(k,3) if M[i][k]),None)
        if p is None:return None
        M[k],M[p]=M[p],M[k]
        q=M[k][k];M[k]=[x/q for x in M[k]]
        for i in range(3):
            if i!=k and M[i][k]:
                q=M[i][k];M[i]=[M[i][j]-q*M[k][j] for j in range(4)]
    return tuple(M[i][3] for i in range(3))

def exact_branch_test(pairs):
    # Variables (x,y,delta), z=1-x-y. Positive weights require x,y,z>=delta.
    base=[((-1,0,1),0),((0,-1,1),0),((1,1,1),1),((0,0,-1),0)]
    results=[]
    for branch in product(range(3),repeat=4):
        ineq=[(tuple(map(F,r)),F(b)) for r,b in base]; eq=[]
        for choice,(g0,g1) in zip(branch,pairs):
            if choice in (0,1):
                g=(g0,g1)[choice]
                # g(x,y,1-x-y) <= -delta
                ineq.append(((g[0]-g[2],g[1]-g[2],F(1)),-g[2]))
            else:
                for g in (g0,g1):
                    eq.append(((g[0]-g[2],g[1]-g[2],F(0)),-g[2]))
        rows=eq+ineq
        best=None; bestv=None
        for ix in combinations(range(len(rows)),3):
            v=solve3([rows[i][0] for i in ix],[rows[i][1] for i in ix])
            if v is None:continue
            if any(dot(r,v)!=rhs for r,rhs in eq):continue
            if any(dot(r,v)>rhs for r,rhs in ineq):continue
            if best is None or v[2]>best:best,bestv=v[2],v
        results.append((branch,best,bestv))
    feasible=[r for r in results if r[1] is not None]
    positive=[r for r in results if r[1] is not None and r[1]>0]
    return results,feasible,positive

def build(t):
    before=((1,1),(1,t),(2,5))
    q=t+1
    afters=(
      ((4,5),(0,q),(0,0)),
      ((0,0),(4,5),(0,q)),
      ((0,q),(0,0),(4,5)),
      ((0,0),(0,q),(4,5)),
    )
    pairs=[]; slopes=[]
    for aft in afters:
        assert all(v in S for v in before+aft)
        assert sum(v[0] for v in before)==sum(v[0] for v in aft)
        assert sum(v[1] for v in before)==sum(v[1] for v in aft)
        s0=tuple(int(n[0]>=1)-int(o[0]>=1) for o,n in zip(before,aft))
        c0=tuple(Q[n[0]]-Q[o[0]] for o,n in zip(before,aft))
        s1=tuple(int(n[1]>=1)-int(o[1]>=1) for o,n in zip(before,aft))
        c1=tuple(Q[n[1]]-Q[o[1]] for o,n in zip(before,aft))
        assert all(v<=0 for v in s0+s1)
        g0=tuple(2*(F(5,2)*s0[i]+c0[i]) for i in range(3))
        g1=tuple(2*(F(5,2)*s1[i]+c1[i]) for i in range(3))
        assert all(v.denominator==1 for v in g0+g1)
        pairs.append((tuple(map(int,g0)),tuple(map(int,g1))))
        slopes.append((s0,s1))
    return before,afters,pairs,slopes

for t in (3,4):
    before,afters,pairs,slopes=build(t)
    results,feasible,positive=exact_branch_test(pairs)
    assert len(results)==81 and len(feasible)==5 and not positive
    assert all(r[1]==0 for r in feasible)
    print(f't={t}: PASS; core={before}; 76 branches infeasible, 5 boundary-only, 0 positive-delta branches')
    for i,(aft,(g0,g1)) in enumerate(zip(afters,pairs)):
        print(f'  M{i+1}: {before} -> {aft}; 2*gains@5/2={g0,g1}; slopes={slopes[i]}')
    print('  boundary branches:',[(r[0],r[2]) for r in feasible])
print('CONCLUSION: neither core admits a positive 4-stable weight vector for any 1<a<=5/2.')
print('Any six-machine completion containing either core is excluded, because these are valid 3-machine moves with all fillers unchanged.')