"""Improve the same complete static torus metric with a time-dependent nonlinear ambient ridge while retaining the full rolling tube."""
from fractions import Fraction as F
from math import isqrt
from pathlib import Path
import json
import numpy as np
import static_tensor_on_the_certified_physical_splice as prev

p0=prev.parent
RUN=48937409398
ZIP='a982291f5d1dafc859bd3ca14e8bacd8ee4bf9927a2bc45e0d5e7d02f40280e9'
BASE=2
REF=1
UNIT=1<<21
OUT='nonlinear_one_ridge_spatial_fields_on_the_complete_static_torus_reference.json'
PAR='attained_world_ridge_laws_and_gauge_controls_on_the_certified_temporal_splice.npz'


def fields(W,L,e,k,phase,a):
    B=W[:,1:3]@L
    u=(W[:,1:3]@e)*np.cos(k*(W[:,0]@e)-phase)[:,None]
    return B+u[:,:,None]*a


def envelope(L,e,k,a,r):
    J=np.stack([L-np.outer(e,a),L+np.outer(e,a)])
    sv=np.linalg.svd(J,compute_uv=False)
    m=np.min(sv[:,-1]);M=np.max(sv[:,0]);b=k*(e@e)*np.linalg.norm(a)
    if np.linalg.norm(e)*np.linalg.norm(a)>.65 or m<.25:raise ValueError('noninvertible candidate')
    # Compare both rank-one endpoint inverses in the actual Hessian direction.
    # For every old unit normal n, the exact normal covector at the new foot is J_p^{-1} n.
    H=M*np.eye(3)+r*k*np.linalg.norm(a)*np.outer(e,e)
    inv=np.linalg.inv(J);C=(inv@H)@inv.swapaxes(1,2)
    return min((M+r*b)/(m*m),float(np.linalg.eigvalsh(C)[:,-1].max()))


def endspectrum(T):
    G=T@T.swapaxes(1,2);a=G[:,0,0];b=G[:,1,1];h=np.hypot(a-b,2*G[:,0,1]);return (a+b-h)/2,(a+b+h)/2


def score(lo,hi,lower):
    h=np.maximum(lower,np.sqrt(2/(np.min(lo,axis=-1)+np.max(hi,axis=-1))))
    return np.maximum(1-h*h*np.min(lo,axis=-1),h*h*np.max(hi,axis=-1)-1),h


def optimize(W,L,r,budget):
    T=W[:,1:3];B=T@L;vals,V=np.linalg.eigh(B@B.swapaxes(1,2))
    lo,hi=vals[:,0],vals[:,1];base,ss=score(lo,hi,envelope(L,np.zeros(3),1,np.zeros(3),r))
    best=(float(base),np.r_[1.,0.,0.,1.,0.,0.,0.,0.,ss]);I=np.eye(3)
    dirs=[*I,np.array([1.,1.,0.]),np.array([1.,-1.,0.]),np.array([1.,0.,1.]),np.array([0.,1.,1.])]
    ia=np.argsort(lo)[:14];ib=np.argsort(hi)[-14:];v0=V[ia,:,0];v1=V[ib,:,1]
    a0=np.einsum('ni,nij->nj',v0,B[ia]);a1=np.einsum('ni,nij->nj',v1,B[ib])
    for direction in dirs:
        e=direction/np.linalg.norm(direction);x=W[:,0]@e;Z=T@e
        for k in (.625,1.5,3.):
            for phase in (0.,np.pi/2):
                U=Z*np.cos(k*x-phase)[:,None]
                g0=((v0*U[ia]).sum(1)[:,None]*a0/lo[ia,None]).mean(0)
                g1=((v1*U[ib]).sum(1)[:,None]*a1/hi[ib,None]).mean(0)
                for step in (g0-g1,g0,-g1):
                    size=np.linalg.norm(step)
                    if size<1.e-11:continue
                    for gain in (.18,.55,1.):
                        a=budget*gain*step/size
                        lam=endspectrum(B+U[:,:,None]*a)
                        cost,scale=score(*lam,envelope(L,e,k,a,r))
                        if cost<best[0]-1.e-10:best=(float(cost),np.r_[e,k,phase,a,scale])
    return best


def positive_bound(A,B,lo):
    J=[[F(int(x),p0.DEN)+y for x,y in zip(row,c)] for row,c in zip(A,B)]
    mat=np.array(J,dtype=object);M=mat@mat.T
    eig=np.linalg.eigvalsh(np.asarray(M,float))
    z=int(np.floor(np.sqrt(eig[0])*UNIT))-3 if lo else int(np.ceil(np.sqrt(eig[-1])*UNIT))+3
    for _ in range(32):
        h=F(z,UNIT);Q=(M-np.eye(3,dtype=int)*h*h)*(1 if lo else -1)
        scale=max(F(v).denominator for v in Q.flat)
        if z>0 and p0.psd(scale*Q):return h
        z+=-1 if lo else 1
    raise ArithmeticError('failed rational envelope enclosure')


def ceil_positive_root(q):
    a=q*(UNIT*UNIT)
    n=isqrt(a.numerator//a.denominator)
    return F(n+(n*n<a),UNIT)


def finish_endpoint(K,den,ep,c,guards,A,row,r):
    e,k,_,a=[F(int(x),UNIT) for x in row[:3]],F(int(row[3]),UNIT),int(row[4]),[F(int(x),UNIT) for x in row[5:8]]
    U=np.outer(e,a);m=min(positive_bound(A,d*U,True) for d in (-1,1));M=max(positive_bound(A,d*U,False) for d in (-1,1))
    b=k*sum(x*x for x in e)*ceil_positive_root(sum(x*x for x in a));s=max(F(int(row[8]),UNIT),(M+r*b)/(m*m))
    n=-((-s.numerator*UNIT)//s.denominator);s=F(n,UNIT)
    original=p0.DEN
    try:
        p0.DEN=original*UNIT
        ep1=p0.registered_ends(K,den,ep,c,guards,A.astype(object)*n)
    finally:p0.DEN=original
    err=s*ceil_positive_root(sum(x*x for x in a))/k;cap=F(*ep['D_rational'])
    for item in ep1['signed']:
        v=F(item[1],item[2])-err/cap;item[1:]=[v.numerator,v.denominator]
    ep1['valid']=all(10*n>3*d for _,n,d in ep1['signed'])
    ep1['added_norm_upper']=[err.numerator,err.denominator];ep1['terminal_gauge']=[s.numerator,s.denominator]
    row[8]=n
    return ep1


def main():
    folder=Path('previous');out=Path('world');out.mkdir(exist_ok=True)
    d=json.loads((folder/prev.OUT).read_text())
    if not d['finished'] or d['world']!=prev.RUN or d['world_sha']!=prev.HASH or d['selected']!=BASE or d['targets'][BASE]!=REF:
        raise ValueError('wrong full physical matrix law or frozen tensor')
    K,tk,den,ep,c,cn,guards,_,_,_,_=prev.read(folder)
    with np.load(folder/prev.PAR,allow_pickle=False) as z:
        A=z['triangular'][BASE].copy();nodes=z['nodes'].copy();B=z['reference_triangular'][REF].copy()
        if int(z['world'])!=prev.RUN or int(z['physical_denominator'])!=p0.DEN or int(z['reference_denominator'])!=prev.UNIT or z['targets'][BASE]!=REF:raise ValueError('field/reference identity')
        prev.check(A,z['positive_transfer'][BASE])
    P=prev.matrices(A);r=F(*ep['D_rational'])/10
    def law(t):
        j,h=p0.at(t,nodes);return np.linalg.cholesky((1-h)*P[j]+h*P[j+1])
    def jets(q,t):return p0.clock.physical(K,tk,den,q,t,c,cn)[:,:3].copy()
    axis=np.arange(13)*2*np.pi/13;circle=np.c_[np.cos(axis),np.sin(axis)]
    def sites(a,b):
        return np.unique(np.vstack([p0.core.parent.points(a,.675),p0.core.parent.points(b,.341),
               *(np.asarray(m['q']) for m in guards),*((np.array(z['q'])+.72*z['radius']*circle)%1 for z in c.patches)]),axis=0)
    def white(q):
        T=jets(q,0.)[:,1:3]@(B.astype(float)/prev.UNIT)
        return np.linalg.inv(np.linalg.cholesky(T@T.swapaxes(1,2)))
    def input_rows(q,w,t):
        Z=jets(q,t);Z[:,1:3]=w@Z[:,1:3];return Z
    q=sites((33,37),(23,29));w=white(q);nn=np.unique(np.r_[nodes,(nodes[1:]+nodes[:-1])/2])
    base=np.tile([1.,0.,0.,1.,0.,0.,0.,0.,1.],(len(nn),1));laws=[base.copy(),base.copy(),base.copy(),base.copy()]
    hist=[]
    for i,t in enumerate(nn):
        if not i:continue
        Z=input_rows(q,w,t);L=law(t);g=endspectrum(Z[:,1:3]@L);v,s=score(*g,envelope(L,np.zeros(3),1.,np.zeros(3),float(r)))
        b1=optimize(Z,L,float(r),.045);b2=optimize(Z,L,float(r),.135)
        laws[1][i,8]=s;laws[2][i]=b1[1];laws[3][i]=min((b1,b2),key=lambda x:x[0])[1]
        hist.append([float(t),float(v),b1[0],b2[0]])
    for j in (2,3):
        half=laws[j].copy();half[:,5:8]/=2;half[:,8]=(half[:,8]+1)/2;laws.append(half)
        fixed=laws[j].copy();fixed[-1]=base[-1];laws.append(fixed)
    law_int=np.rint(np.array(laws)*UNIT).astype(np.int64)
    # These exact squared-norm bounds hold on the piecewise-linear interpolation by convexity.
    for V in law_int:
        if np.max(np.sum(V[:,:3].astype(object)**2,axis=1))*np.max(np.sum(V[:,5:8].astype(object)**2,axis=1))*4>=UNIT**4 or np.min(V[:,3])<=0:
            raise ArithmeticError('uniform monotonicity from the actual saved ridge coefficients')
    ends=[d['endpoints'][BASE]]
    for v in law_int[1:]:ends.append(finish_endpoint(K,den,ep,c,guards,A[-1],v[-1],r))
    np.savez_compressed(out/PAR,incoming=RUN,world=prev.RUN,selected=BASE,reference=REF,knots=nn,rational_parameters=law_int,unit=UNIT)
    laws=law_int.astype(float)/UNIT
    qs=sites((67,71),(61,67));w=white(qs)
    ts=np.unique(np.r_[tk,nn,(tk[1:]+tk[:-1])/2,(np.arange(179)+.172)/179,(np.arange(113)+.367)/113])
    low=np.ones(len(laws))*np.inf;high=-low.copy();where=np.zeros((len(laws),2))
    D=dict(finished=False,source=RUN,source_zip=ZIP,parent_trial=BASE,fixed_tensor=REF,training=[len(nn),len(q)],
           independent=[len(ts),len(qs)],ends=ends,fit=hist,radius=[r.numerator,r.denominator])
    def save():(out/OUT).write_text(json.dumps(D))
    for j,t in enumerate(ts):
        Z=input_rows(qs,w,t);L=law(t);ii,h=p0.at(t,nn)
        for k,V in enumerate(laws):
            if not k:
                lo,hi=endspectrum(Z[:,1:3]@L);s=1.
            else:
                row=(1-h)*V[ii]+h*V[ii+1];e,fr,ph,a,f=row[:3],row[3],row[4],row[5:8],row[8]
                s=max(f,envelope(L,e,fr,a,float(r)))
                if t==0:s=1.
                if t==1:s=V[-1,8]
                lo,hi=endspectrum(fields(Z,L,e,fr,ph,a))
            v,u=s*s*np.min(lo),s*s*np.max(hi)
            if v<low[k]:low[k]=v;where[k,0]=t
            if u>high[k]:high[k]=u;where[k,1]=t
        if (j+1)%160==0:D.update(priced=j+1,lower=low.tolist(),upper=high.tolist());save()
    peak=np.maximum(1-low,high-1)
    good=[i for i in range(2,len(peak)) if ends[i]['valid'] and peak[i]+1.e-7<min(peak[0],peak[1])]
    sel=min(good,key=lambda i:peak[i],default=None)
    available=[i for i in range(len(peak)) if ends[i]['valid']]
    best=min(available,key=lambda i:peak[i])
    D.update(finished=True,lower=low.tolist(),upper=high.tolist(),worst_times=where.tolist(),selected=sel,best=best);save()
    for i in sorted(set([0,1,best]+([sel] if sel is not None else []))):
        print('true static tensor under an all-time nonlinear ridge',i,len(ts),len(qs),low[i],high[i],where[i],ends[i],flush=True)


if __name__=='__main__':main()
