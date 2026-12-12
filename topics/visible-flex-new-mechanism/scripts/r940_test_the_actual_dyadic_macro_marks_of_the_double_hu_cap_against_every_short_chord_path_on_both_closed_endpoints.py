"""Price both attained material sign certificates against the intrinsic paths forced by the tube."""
from fractions import Fraction as Q
from functools import lru_cache
from pathlib import Path
import json
import math
import sys

import numpy as np
import r940_enforce_exact_dyadic_marks_on_the_two_true_hu_caps_and_certify_both_rigid_components_with_rational_matrices as literal

R=Q(269999,10**6)
K=Q(100000100001,100000000000)
PI_UP=Q(314159265358979323847,10**20)
PI_LOW=PI_UP-Q(1,10**20)
DEN=2**33
INF=2**52
EPS=Q(1,10**12)


def sqrt_ticks(x):
    z=math.isqrt(x.numerator*DEN**2//x.denominator)
    q=Q(z,DEN)
    return q,q if q*q==x else Q(z+1,DEN)


def ceilq(x):
    return -(-x.numerator//x.denominator)


@lru_cache(maxsize=None)
def angle_upper(c,reach=R):
    if c==0:return Q(0)
    x=c/(2*reach)
    if x>=1:raise ValueError('open short chord required')
    y=Q(math.ceil(DEN*math.asin(float(x)))+2,DEN)
    while 2*y<PI_LOW:
        # Ten terms, with a negative last term, strictly underestimate sine.
        term=y;s=term
        for k in range(1,10):
            term=-term*y*y/((2*k)*(2*k+1));s+=term
        if s>=x:return 2*reach*y
        y+=Q(1,DEN)
    return reach*PI_UP


def matrices(P,soft):
    pts=P+[tuple(-a for a in p) for p in P];n=len(P);N=len(pts)
    upper=np.zeros((N,N),dtype=np.int64);lower=upper.copy();graph=np.full((N,N),INF,dtype=np.int64)
    np.fill_diagonal(graph,0)
    for i in range(N):
        for j in range(i):
            a,b=sqrt_ticks(sum((v-w)**2 for v,w in zip(pts[i],pts[j])))
            error=EPS*((i%n>=soft)+(j%n>=soft))
            lo=max(0,math.floor((a-error)*DEN));hi=ceilq((b+error)*DEN)
            lower[i,j]=lower[j,i]=lo;upper[i,j]=upper[j,i]=hi
            dist=Q(hi,DEN)
            if dist<2*R:
                val=ceilq(angle_upper(dist)*DEN);graph[i,j]=graph[j,i]=val
    return graph,lower,upper


def shortest(edges,global_ids):
    a=edges[np.ix_(global_ids,global_ids)].copy();n=len(a);back=np.tile(np.arange(n),(n,1))
    for k in range(n):
        v=a[:,k,None]+a[k,None,:];improved=v<a
        a=np.minimum(a,v);back=np.where(improved,back[:,k,None],back)
    return a,back


def inspect(A,B,IDs,n):
    idx=np.r_[IDs,n+IDs];all_w=[]
    for p,(G,C) in enumerate(((A,B),(B,A))):
        upper,back=shortest(G[0],idx);low=C[1][np.ix_(idx,idx)]
        # Compare the integer length bounds against the exact rational K.
        # Floating point only orders the pairs already proved incompatible.
        useful=np.triu(low>upper,1)
        safe=np.where(useful,upper,0)
        if int(safe.max())>2**62//int(K.numerator-K.denominator):raise ArithmeticError('path integer range')
        useful&=low>upper+(safe*int(K.numerator-K.denominator))//K.denominator
        delta=np.where(useful,low.astype(float)-float(K)*upper,-np.inf)
        selection=np.argsort(delta.ravel())[-min(38,np.count_nonzero(useful)):][::-1] if useful.any() else []
        for k in selection:
            i,j=np.unravel_index(k,delta.shape);l=int(low[i,j]);h=int(upper[i,j])
            debt=Q(l,DEN)-K*Q(h,DEN)
            if debt<=0:continue
            route=[int(i)]
            while route[-1]!=j:
                route.append(int(back[route[-1],j]))
                if len(route)>len(idx):raise ArithmeticError('invalid path predecessor')
            route=list(map(int,idx[route]))
            if sum(int(G[0][a,b]) for a,b in zip(route,route[1:]))!=h:raise ArithmeticError('path total')
            all_w.append(dict(initial_path=p==0,materials=route,chord_lower_ticks=l,path_upper_ticks=h,margin=str(debt)))
    return sorted(all_w,key=lambda p:Q(p['margin']),reverse=True)


def movement(w,A,B):
    G=A if w['initial_path'] else B
    route=w['materials'];s=[Q(int(G[2][a,b]),DEN) for a,b in zip(route,route[1:])]
    d=Q(w['chord_lower_ticks'],DEN)
    def test(e):
        reach=R-e/5
        # The two opposite initial hard marks have original separation 2.7.
        # If even those marks move by e, their new initial diameter is >=2.7-2e.
        if reach<=0 or any(c+2*e>=2*reach for c in s):return False
        return d-2*e>K*sum(angle_upper(c+2*e,reach) for c in s)
    a=Q(0);b=max(Q(0),min((2*R-c)/2 for c in s))
    for _ in range(34):
        m=(a+b)/2
        if test(m):a=m
        else:b=m
    return str(a)


def supporting_normal_gate(P,soft):
    from itertools import combinations
    from scipy.spatial import ConvexHull, QhullError
    X=P+[tuple(-v for v in p) for p in P];n=len(P);U=np.asarray(X,float)
    scores=[]
    for i in range(n):
        d=U-U[i];sq=np.sum(d*d,axis=1);ix=np.flatnonzero((sq>1e-12)&(sq<float(2*R)**2))
        if len(ix)<3:continue
        v=2*float(R)*d[ix]/sq[ix,None]
        try:
            h=ConvexHull(np.vstack((v,-v)))
        except QhullError:continue
        radius=float(np.min(-h.equations[:,-1]));scores.append((radius,i,ix))
    out=dict(largest_floating_polar_inradius=max((p[0] for p in scores),default=0.),certificates=[],upper_limits_for_any_reach=[])
    scale=2**28
    for radius,i,ix in sorted(scores,key=lambda p:-p[0])[:5]:
        if radius<.04:continue
        wanted=1.+.2*(radius-1.) if radius>1.00001 else .91*radius
        # Select a small spanning subset by successively covering the thinnest
        # exposed direction. Exact integer facet enumeration follows.
        D=U[ix]-U[i];V=2*float(R)*D/np.sum(D*D,axis=1)[:,None];picked=[]
        for e in np.eye(3):picked.append(int(np.argmax(abs(V@e))))
        picked=list(dict.fromkeys(picked))
        for _ in range(19):
            if len(picked)>=3:
                v=V[picked]
                try: hull=ConvexHull(np.vstack((v,-v)))
                except QhullError:hull=None
            else:hull=None
            if hull is not None:
                k=int(np.argmin(-hull.equations[:,-1]));normal=hull.equations[k,:3]
                if -hull.equations[k,-1]>wanted:break
            else:
                _,_,basis=np.linalg.svd(V[picked],full_matrices=True);normal=basis[-1]
            val=abs(V@normal);val[picked]=-1.
            if val.max()<0.:break
            picked.append(int(np.argmax(val)))
        vertices=[];err=Q(1,scale);minimum_length=None
        for jj in ix[picked]:
            j=int(jj);d=[b-a for a,b in zip(X[i],X[j])];sq=sum(v*v for v in d)
            length=sqrt_ticks(sq)[0];de=EPS*((i%n>=soft)+(j%n>=soft))
            minimum_length=length-de if minimum_length is None else min(minimum_length,length-de)
            err=max(err,Q(1,scale)+2*R*de/(length*(length-de)))
            vertices.append(tuple(round(scale*2*R*v/sq) for v in d))
        vertices=list(dict.fromkeys(vertices+[tuple(-v for v in p) for p in vertices]))
        def sub(a,b):return tuple(x-y for x,y in zip(a,b))
        def cross(a,b):return tuple(a[(k+1)%3]*b[(k+2)%3]-a[(k+2)%3]*b[(k+1)%3] for k in range(3))
        def dot(a,b):return sum(i*j for i,j in zip(a,b))
        minrad=None;nf=0
        if not any(dot(a,cross(b,c)) for a,b,c in combinations(vertices,3)):continue
        for a,b,c in combinations(vertices,3):
            normal=cross(sub(b,a),sub(c,a));nsq=dot(normal,normal)
            if not nsq:continue
            h=dot(normal,a)
            if h<0:normal=tuple(-x for x in normal);h=-h
            if any(dot(normal,w)>h for w in vertices):continue
            nf+=1
            value=Q(h*h,nsq*scale**2)
            minrad=value if minrad is None else min(minrad,value)
        if minrad is None:continue
        margin=sqrt_ticks(minrad)[0]-err
        if margin<=0:continue
        proof=dict(material=i,neighbors=ix[picked].tolist(),integer_scale=scale,
                   outward_vector_error=str(err),supporting_triples=nf,
                   polar_inradius_lower=str(margin),any_compatible_reach_at_most=str(R/margin))
        out['upper_limits_for_any_reach'].append(proof)
        if margin>1:
            length=minimum_length
            # Every true difference moves at most 2e. Even the original hard
            # diameter may shrink by 2e, lowering the required reach by e/5.
            a=Q(0);b=length/2
            for _ in range(34):
                e=(a+b)/2
                loss=2*e/(5*(length-2*e))+4*R*e/(length*(length-2*e))
                if margin-loss>1 and R>e/5:a=e
                else:b=e
            proof['compulsory_mark_displacement']=str(a);out['certificates'].append(proof)
    return out


def run(parent,out):
    p=next(Path(parent).rglob('exact-endpoint-hu-pairs-and-the-two-rational-rigid-motion-matrices.json'))
    doc=json.loads(p.read_text());ps=doc['patches'];d=doc['denominator'];m=len(ps)
    init=[tuple(Q(v,d) for v in s['p']) for s in ps];end=[tuple(Q(v,d) for v in s['q']) for s in ps]
    hard=[literal.hard_point(j) for j in range(64)]
    A,B=(matrices(P+hard,m) for P in (init,end));n=m+64
    X=init+hard;Y=end+hard;ids=list(range(n));H=np.asarray([[literal.four_matrix(x,y,s) for x,y in zip(X,Y)] for s in (1,-1)],float)
    weights=np.array([o['integer_weights'] for o in doc['proper_and_improper']],dtype=float)
    res=dict(chord_denominator=DEN,comparison_length_factor=str(K),reach_lower_used=str(R),history=[])
    res['normal_necessity']=[supporting_normal_gate(P+hard,m) for P in (init,end)]
    print('ANY NORMAL ON EITHER FIXED MARKED HU ENDPOINT',[(q['largest_floating_polar_inradius'],len(q['certificates']),
         min((float(Q(v['any_compatible_reach_at_most'])) for v in q['upper_limits_for_any_reach']),default=None)) for q in res['normal_necessity']],flush=True)
    path=Path(out)/'both-endpoint-short-chord-paths-between-the-literal-opposed-hu-marks.json'
    def save():
        tmp=path.with_suffix('.partial');tmp.write_text(json.dumps(res,separators=(',',':')));tmp.replace(path)
    def quick(rest):
        return min(np.linalg.eigvalsh(np.einsum('i,ijk->jk',w[rest],h[rest])/max(1.,sum(w[rest])))[0] for w,h in zip(weights,H))
    supports=[set([v['material']]+[int(j)%n for j in v['neighbors']]) for p in res['normal_necessity'] for v in p['certificates']]
    while True:
        bad=inspect(A,B,np.asarray(ids),n);normal=[u for u in supports if u.issubset(ids)]
        row=dict(soft_marks=sum(j<m for j in ids),number_conflicts_shown=len(bad),surviving_normal_certificates=len(normal))
        if bad:
            win=bad[0];row['worst']=win
            if not res['history']:res['compulsory_change_of_at_least_one_mark']=movement(win,A,B)
        res['history'].append(row);save()
        eligible={}
        for w in bad:
            for j in sorted(set(i%n for i in w['materials'] if i%n<m)):
                eligible[j]=eligible.get(j,0.)+float(Q(w['margin']))
        for u in normal:
            for j in u:
                if j<m:eligible[j]=eligible.get(j,0.)+.1
        if not eligible:break
        best=max(eligible,key=lambda j:(quick([i for i in ids if i!=j])>.8107771**2,eligible[j],quick([i for i in ids if i!=j])))
        row['deleted_material']=best;ids.remove(best)
    xa=[X[j] for j in ids];ya=[Y[j] for j in ids];u=np.asarray(xa,float);v=np.asarray(ya,float)
    left=sum(j<m for j in ids)
    res['remaining_normal_necessity']=[supporting_normal_gate(p,left) for p in (xa,ya)]
    signed=[]
    for s in (1,-1):
        w=literal.shared.make_weights(u,v,s,230)
        if literal.shared.signed_rms(u,v,s,w)<1e-5:signed.append(dict(sign=s,true_lower='0'))
        else:signed.append(literal.certify(xa,ya,w,s))
    res['remaining_ids']=ids;res['remaining_two_signed_lower_bounds']=signed;save()
    first=res['history'][0]
    print('EXACT SHORT-CHORD NETWORK ON EACH CLOSED HU ENDPOINT',m,first.get('worst'),res.get('compulsory_change_of_at_least_one_mark'),flush=True)
    print('RETAINED LITERAL HU MARKS AFTER COVERING ACTUAL SHORT-PATH CONFLICTS',sum(j<m for j in ids),
          [s['true_lower'] for s in signed],res['history'][-1]['number_conflicts_shown'],flush=True)


if __name__=='__main__':
    run(sys.argv[1],sys.argv[2])
