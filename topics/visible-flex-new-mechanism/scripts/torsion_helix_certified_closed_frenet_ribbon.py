"""Validate a genuinely closed, nearby C1 polynomial-curvature Frenet ribbon.

The dyadic Hermite knot data describe a NEW exact curvature input. The public
legacy spline is used to choose data, not as an exact Frenet solution.
"""
import argparse
from hashlib import sha256
from bisect import bisect_right
from fractions import Fraction as Q
from itertools import combinations
from pathlib import Path
import json
import time
import numpy as np
from scipy.interpolate import CubicSpline
from flint import arb,arb_mat,ctx
import torsion_bm_helix_corridor_continuation as hel
from torsion_full_torus_periodic_fit import BASE,Orbit
from torsion_helix_true_band_minimax import ROWS,ScientificCheckpoint,json_safe

ONE=arb('0 +/- 1')
LABELS={-1:([(1,239),(-1,292),(-1,28),(1,134),(-1,133),(1,79),(-1,188)],
 [.12771204213664913,.22639324149128268,.14645025813359744,.16670932920220108,
  .05893844467331232,.1479037252415359,.12589295912142137]),
 +1:([(-1,284),(1,142),(-1,308),(1,231),(-1,196),(1,214),(-1,212),(1,54),(-1,37),(1,70)],
 [.038038862105336475,.1733553967252626,.13609608093503603,.12909444553880284,.1152526251043098,
  .05767762549278996,.02005189730508062,.04595189527747478,.11849623823184076,.16598493328406616])}


def exact(x):
    p=Q(x);return arb(p.numerator)/p.denominator


def I():
    return arb_mat([[1,0,0,0],[0,1,0,0],[0,0,1,0],[0,0,0,1]])


def ball(v):
    return [str(v.lower()),str(v.upper())]


def mat0():
    return arb_mat(4,4)


def twist(k,c,d):
    return arb_mat([[0,-k,0,d],[k,0,-c,0],[0,c,0,0],[0,0,0,0]])


def cubic(y0,y1,m0,m1,h):
    return [y0,h*m0,3*(y1-y0)-h*(2*m0+m1),2*(y0-y1)+h*(m0+m1)]


class Data:
    def __init__(self,n):
        row=next(v for v in ROWS if v['index']==4)
        orbit=Orbit(BASE,-1,8192);ref,_,_=hel.cosine_reference(orbit,128)
        prof=hel.Profile(ref,orbit.length/4,row['side'],row['width'],row['policy'])
        z=np.array(row['z']);self.h=Q.from_float(float(prof.length(z)))
        self.N=n;xx=np.arange(n+1)/n
        _,m=prof.basis(xx)
        vals=np.column_stack((prof.values(xx,z),m[:,:3]))
        slopes=CubicSpline(xx,vals,axis=0,bc_type=((1,np.zeros(4)),(1,np.zeros(4))))(xx,1)
        # Exact input values are the dyadic displayed samples, with all nodes
        # in the stipulated plateau assigned identically and with zero slope.
        self.plateau=Q(14,25)
        count=int(n*self.plateau)
        vals[:count+1,0]=vals[0,0];vals[:count+1,1:]=0.
        slopes[:count+1]=0.;slopes[-1]=0.
        self.values=vals;self.slopes=slopes
        qvals=[[Q.from_float(float(v)) for v in row] for row in vals]
        qder=[[Q.from_float(float(v)) for v in row] for row in slopes]
        step=Q(1,n)
        self.pieces=[]
        for i in range(n):
            self.pieces.append(tuple(tuple(cubic(qvals[i][k],qvals[i+1][k],qder[i][k],qder[i+1][k],step))
                                    for k in range(4)))


class Integrator:
    def __init__(self,data,order):
        self.data=data;self.order=order
        self.grid=exact(data.h/data.N)
        self.domain=arb(6);self.scale=1/self.domain
        # In each segment the full local coordinate is 0<=t<=1.
        # Use one norm envelope for the point block plus all sensitivity blocks.
        self.eye=I()

    def increments(self,piece,params,ids,with_deriv):
        n=self.order;d=self.grid
        allc=[[exact(v) for v in line] for line in piece]
        JJ=[];Jp=[]
        for j in range(4):
            kj=allc[0][j]+sum(par*allc[i+1][j] for par,i in zip(params,ids))
            JJ.append(twist(d*kj,d if j==0 else arb(0),d if j==0 else arb(0)))
            Jp.append([twist(d*allc[i+1][j],arb(0),arb(0)) for i in ids] if with_deriv else [])
        dim=len(ids) if with_deriv else 0
        sup=arb(0)
        for j in range(4):
            mats=[JJ[j]]+Jp[j]
            # Sum of absolute matrix entries is an upper bound on all
            # induced row sums of the block triangular coefficient matrix.
            sup+=self.domain**j*sum(z[i,k].abs_upper() for z in mats for i in range(4) for k in range(4))
        rem=(self.domain*sup).exp()*self.scale**(n+1)/(1-self.scale)
        T=[self.eye];P=[[mat0()] for _ in range(dim)]
        for k in range(1,n+1):
            tm=mat0();pm=[mat0() for _ in range(dim)]
            for j in range(min(3,k-1)+1):
                q=k-1-j;tm+=T[q]*JJ[j]
                for u in range(dim):pm[u]+=P[u][q]*JJ[j]+T[q]*Jp[j][u]
            T.append(tm/arb(k))
            for u in range(dim):P[u].append(pm[u]/arb(k))
        return [T]+P,rem.abs_upper()

    def apply(self,poly,timepoint,err):
        T=poly[-1]
        for k in range(len(poly)-2,-1,-1):T=T*timepoint+poly[k]
        e=ONE*err
        return T+arb_mat([[e]*4 for _ in range(4)])

    def run(self,params,ids,derivatives=True,queries=()):
        qnodes={}
        N=self.data.N
        for x in queries:
            if not 0<=x<=1:raise ValueError('A quarter coordinate is outside [0,1]')
            idx=min(N-1,int(x*N))
            qnodes.setdefault(idx,[]).append((x,exact(x*N-idx)))
        M=self.eye;S=[mat0() for _ in ids] if derivatives else []
        cache={};out={};big=arb(0)
        for j,piece in enumerate(self.data.pieces):
            if piece not in cache:cache[piece]=self.increments(piece,params,ids,derivatives)
            pol,tail=cache[piece]
            if tail>big:big=tail
            for x,t in qnodes.get(j,()):
                out[x]=M*self.apply(pol[0],t,tail)
            X=self.apply(pol[0],arb(1),tail)
            if derivatives:
                S=[S[d]*X+M*self.apply(pol[d+1],arb(1),tail) for d in range(len(ids))]
            M=M*X
        return M,S,out,big


def closure(M,S):
    # N0=(0,1,0), N0 cross N=(N_z,0,-N_x).
    n=M[1,1];p=M[0,3]*M[2,1]-M[2,3]*M[0,1]
    deriv=[[D[1,1] for D in S],[(D[0,3]*M[2,1]+M[0,3]*D[2,1]-
               D[2,3]*M[0,1]-M[2,3]*D[0,1]) for D in S]]
    return [n,p],deriv


def center_jac(F,D):
    return np.array([float(x.mid()) for x in F]),np.array([[float(x.mid()) for x in row] for row in D])


def enclosed_root(integ,cp):
    M,S,_,_=integ.run([arb(0)]*3,[0,1,2]);f,d=closure(M,S);vf,vd=center_jac(f,d)
    ids=max(combinations(range(3),2),key=lambda i:abs(np.linalg.det(vd[:,i])))
    cp.save('true_model_independent_closure_jacobian',dict(initial_residual=vf,jacobian=vd,chosen_ids=ids))
    x=np.zeros(2)
    for _ in range(3):
        M,S,_,_=integ.run([exact(Q.from_float(float(v))) for v in x],ids)
        F,D=closure(M,S);v,A=center_jac(F,D)
        if np.linalg.norm(v,np.inf)<1.e-15:break
        x-=np.linalg.solve(A,v)
    xc=[exact(Q.from_float(float(v))) for v in x]
    M,S,_,_=integ.run(xc,ids);F,D=closure(M,S);v,A=center_jac(F,D)
    B=arb_mat([[exact(Q.from_float(float(w))) for w in row] for row in np.linalg.inv(A)])
    xcM=arb_mat([[w] for w in xc]);ff=arb_mat([[w] for w in F]);eye=arb_mat([[1,0],[0,1]])
    for eps in ('2e-12','2e-11','2e-10','2e-9','2e-8','2e-7','2e-6'):
        radius=arb(eps);xx=[w+ONE*radius for w in xc]
        MM,SS,_,tail=integ.run(xx,ids)
        _,d=closure(MM,SS);Z=eye-B*arb_mat(d)
        K=xcM-B*ff+Z*arb_mat([[ONE*radius],[ONE*radius]])
        width=[(K[i,0]-xc[i]).abs_upper() for i in range(2)]
        norm=max(sum(Z[i,j].abs_upper() for j in range(2)) for i in range(2))
        ok=all(bool(a<radius) for a in width) and bool(norm<1)
        cp.save('rigorous_closed_Frenet_Krawczyk_box',dict(chosen_ids=ids,center=x,epsilon=eps,
             inclusion=[ball(z) for z in width],matrix_norm_upper=str(norm),passed=ok,local_Taylor_tail=str(tail)))
        if ok:return ids,[K[i,0] for i in range(2)],dict(centers=x,box_radius=eps,
                     Krawczyk=[ball(K[i,0]) for i in range(2)],contraction=str(norm))
    raise ArithmeticError('No actual Frenet root box was verified')



def mv(A,v):return [sum(A[i][j]*v[j] for j in range(3)) for i in range(3)]
def plus(a,b):return [x+y for x,y in zip(a,b)]
def minus(a,b):return [x-y for x,y in zip(a,b)]
def sm(a,x):return [v*x for v in a]
def dot(a,b):return sum(x*y for x,y in zip(a,b))


def fold(s):
    q=s%4;k=int(q);u=q-k
    return k,(u if k%2==0 else 1-u)


class TrueCurve:
    def __init__(self,M,queries):
        self.Q=queries;uh=[M[i,1] for i in range(3)]
        self.R=[[2*uh[i]*uh[j]-int(i==j) for j in range(3)] for i in range(3)]
        p=[M[i,3] for i in range(3)];self.t=minus(p,mv(self.R,p))

    def frame(self,s):
        k,x=fold(s);F=self.Q[x]
        p,t,n,b=([F[i,j] for i in range(3)] for j in (3,0,1,2))
        if k%2==1:
            p=plus(self.t,mv(self.R,p));t=sm(mv(self.R,t),-1);n=mv(self.R,n);b=sm(mv(self.R,b),-1)
        if k>=2:
            def transform(a):return mv(self.R,[-a[0],a[1],-a[2]])
            p=plus(self.t,transform(p));t,n,b=[transform(a) for a in (t,n,b)]
        return p,t,n,b

    def point_normal(self,s,u):
        p,T,N,B=self.frame(s);h=exact(u)
        return plus(p,sm(B,h)),sm(plus(N,sm(T,h)),1/(1+h*h).sqrt())


def positive_delta(x,y,w,sgn):
    # Davenport's quaternion quadratic gives the exact maximum for SO(3);
    # reflecting the first source component covers the det=-1 branch.
    x=[([p[0]*sgn,p[1],p[2]]) for p in x]
    qweights=[Q.from_float(float(f)) for f in w];sw=sum(qweights)
    prob=[exact(a/sw) for a in qweights]
    bx=[sum(k*p[i] for p,k in zip(x,prob)) for i in range(3)]
    by=[sum(k*p[i] for p,k in zip(y,prob)) for i in range(3)]
    a=[minus(p,bx) for p in x];b=[minus(p,by) for p in y]
    S=[[sum(z*p[i]*q[j] for z,p,q in zip(prob,a,b)) for j in range(3)] for i in range(3)]
    en=sum(k*(dot(p,p)+dot(q,q)) for p,q,k in zip(a,b,prob))
    tr=sum(S[i][i] for i in range(3))
    cross=[S[1][2]-S[2][1],S[2][0]-S[0][2],S[0][1]-S[1][0]]
    KK=[[tr]+cross]+[[cross[i]]+[S[i][j]+S[j][i]-(tr if i==j else 0) for j in range(3)]
                          for i in range(3)]
    def pd(L):
        lam=(en-exact(L)**2)/2
        A=[[((lam if i==j else 0)-KK[i][j]) for j in range(4)] for i in range(4)]
        for i in range(4):
            if not A[i][i]>0:return False
            for j in range(i+1,4):
                for k in range(i+1,4):
                    A[j][k]-=A[j][i]*A[i][k]/A[i][i]
        return True
    lo,hi=Q(0),Q(2)
    for _ in range(34):
        m=(lo+hi)/2
        if pd(m):lo=m
        else:hi=m
    # Failure of a PD test can be inconclusive; only lo is used as a bound.
    return lo


def bdvec(v):
    return np.array([float(x.mid()) for x in v])


def get_probes(path,core,r,half):
    from scipy.optimize import minimize
    with np.load(path,allow_pickle=False) as dat:
        c=dat['centers'];q2=dat['squared_radii'];p=dat['material_ribbon_points'];n=dat['material_ribbon_normals']
        labels=dat['material_ribbon_parameters']
    N=len(p);base=c[:N];ret=[]
    for j in range(N,len(c)):
        dif=c[j]-base
        score=r*r+.5*np.sum(dif*dif,axis=1)-2*r*np.einsum('ij,ij->i',dif,n)-q2[j]
        j0=int(np.argmin(score))
        start=np.array([labels[j0,0]*2/np.pi,labels[j0,1]])
        def test(w):
            QP,tt,nn,bb,_=core.frame(np.array([w[0]*np.pi/2]))
            nm=nn[0]+w[1]*tt[0];nm/=np.linalg.norm(nm)
            z=c[j]-(QP[0]+w[1]*bb[0]-r*nm)
            return r*r+.5*(z@z)-2*r*(nm@z)-q2[j]
        sol=minimize(test,start,method='L-BFGS-B',bounds=[(start[0]-.12,start[0]+.12),(-half,half)],
                     options={'ftol':1.e-15,'gtol':1.e-12,'maxiter':90})
        # These are solely choices of rational test labels. The final reported
        # inequality is evaluated with the TRUE enclosed Frenet field.
        s=Q.from_float(float(sol.x[0]));u=max(-Q(3,200),min(Q(3,200),Q.from_float(float(sol.x[1]))))
        ret.append((j,s,u,tuple(Q.from_float(float(a)) for a in c[j]),Q.from_float(float(q2[j])),
                    float(score[j0]),j0))
    return ret


def main():
    ap=argparse.ArgumentParser(description=__doc__)
    ap.add_argument('--intervals',type=int,default=200);ap.add_argument('--order',type=int,default=25)
    ap.add_argument('--precision',type=int,default=144);ap.add_argument('--embedding-nodes',type=int,default=320)
    ap.add_argument('--finite-skin-archive');ap.add_argument('--save-spec',required=True)
    ap.add_argument('--checkpoint-file',default='true_frenet_polynomial.jsonl')
    o=ap.parse_args()
    if o.intervals%25 or min(o.intervals,o.order,o.precision,o.embedding_nodes)<1:
        ap.error('Use a partition divisible by 25 and positive tolerances')
    ctx.prec=o.precision;cp=ScientificCheckpoint(o.checkpoint_file);start=time.perf_counter_ns()
    try:
        data=Data(o.intervals);integ=Integrator(data,o.order)
        dest=Path(o.save_spec);dest.parent.mkdir(parents=True,exist_ok=True)
        np.savez_compressed(dest,values=data.values,slopes=data.slopes,
                            quarter_length=float(data.h),knots_denominator=data.N)
        spec_hash=sha256(dest.read_bytes()).hexdigest()
        cp.save('new_exact_shared_Hermite_data',dict(intervals=data.N,quarter_length=str(data.h),NPZ_sha256=spec_hash,
              plateau=str(data.plateau),regularity='C1 curvature with even endpoint continuation and constant open corridor'))
        ids,box,root=enclosed_root(integ,cp)
        hphase=Q.from_float(1.0294772969279262)/data.h;w=Q(3,200)
        sites={Q(4*j,o.embedding_nodes) for j in range(o.embedding_nodes)}
        for labels,_ in LABELS.values():
            for edge,k in labels:
                s=Q(4*k,320);sites.update((s,s+hphase))
        probes=[]
        if o.finite_skin_archive:
            from torsion_helix_true_band_minimax import Core
            row=next(v for v in ROWS if v['index']==4)
            core=Core(row,stored_period=row['source_period'])
            probes=get_probes(o.finite_skin_archive,core,.27872,float(w))
            sites.update(x[1] for x in probes)
        need={fold(s)[1] for s in sites}
        M,S,q,tail=integ.run(box,ids,False,need)
        curve=TrueCurve(M,q)
        bounds={}
        for sign,(labs,prob) in LABELS.items():
            x=[curve.point_normal(Q(4*k,320),sg*w)[0] for sg,k in labs]
            y=[curve.point_normal(Q(4*k,320)+hphase,sg*w)[0] for sg,k in labs]
            low=positive_delta(x,y,prob,sign)
            bounds[str(sign)]=dict(exact_dyadic_lower=str(low),decimal_lower=float(low),labels=len(labs))
        cp.save('true_closed_continuous_ribbon_material_witness_over_all_O3',dict(
            phase_arclength=str(hphase*data.h),true_material_lower=bounds))
        # Curve-to-curve separation checked on an exact rational grid. If
        # arclength separation>=a, nearest grid nodes differ by >=a-L/N.
        L=4*data.h;ds=L/o.embedding_nodes;a=Q(1,8)
        kmax=arb(0)
        for piece in set(data.pieces):
            mag=sum((exact(piece[0][j])+sum(v*exact(piece[i+1][j]) for i,v in zip(ids,box))).abs_upper()
                     for j in range(4))
            kmax=kmax.max(mag)
        local=1-kmax*kmax*exact(a)**2/6-exact(w)
        vectors=[curve.frame(Q(4*j,o.embedding_nodes))[0] for j in range(o.embedding_nodes)]
        needed=(2*exact(w)+exact(ds))**2;min_square=None;bad=0
        for i in range(o.embedding_nodes):
            for j in range(i):
                if min(i-j,o.embedding_nodes-i+j)*ds<a-ds:continue
                delta=minus(vectors[i],vectors[j]);dd=dot(delta,delta)
                if not dd>needed:bad+=1
                if min_square is None:min_square=dd.lower()
                else:min_square=min_square.min(dd.lower())
        embed=dict(tangent_projection_margin=ball(local),kappa_abs_upper=str(kmax),nonlocal_failures=bad,
                   squared_distance_lower=str(min_square),required_squared_distance=str(needed),
                   embedded_ribbon_proved=bool(local>0 and bad==0))
        cp.save('rigorous_global_injectivity_of_true_binormal_band',embed)
        jets=[]
        for j,s,u,c,wt,old,orig in probes:
            pp,nn=curve.point_normal(s,u);r=exact(Q.from_float(.27872))
            delta=minus([exact(v) for v in c],minus(pp,sm(nn,r)))
            slack=r*r+dot(delta,delta)/2-2*r*dot(nn,delta)-exact(wt)
            jets.append(dict(site=j,normalized_quarter_label=str(s),u=str(u),finite_sample_slack=old,
                  nearest_old_sample=orig,true_contact_slack=ball(slack),continuous_violation_certified=bool(slack<0)))
        if jets:cp.save('actual_retained_finite_site_against_true_continuous_label',dict(jets=jets))
        report=dict(root=root,corrector_columns=ids,quarter_length=str(data.h),spec_NPZ_sha256=spec_hash,ribbon_material=bounds,
                    true_band_embedding=embed,old_jet_tests=jets,Taylor_local_tail=str(tail),
                    science_ns=time.perf_counter_ns()-start)
        print(json.dumps(json_safe(report),sort_keys=True,allow_nan=False),flush=True)
    finally:
        cp.close();print('CERTIFIED_FRENET_BAND_SCIENCE_NS',time.perf_counter_ns()-start,flush=True)


if __name__=='__main__':
    main()
