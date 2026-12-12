"""Fit a full symmetric quadratic support tensor to the actual returned parallel projective torus."""
from fractions import Fraction as F
from math import isqrt
from pathlib import Path
import json
import numpy as np
from scipy.optimize import linprog
import projective_parallel as pp
from physical_parallel_result import RUN,HASH

OUT='full_quadratic_gauss_support_tensors_on_the_completed_parallel_projective_torus_and_same_registered_metric.json'
PAR='exact_interpolated_quadratic_normal_tensors_and_scales_on_the_projective_parallel_world.npz'
I=np.eye(3)
pairs=list(zip(*np.triu_indices(3)))
BASIS=np.array([(I[i,:,None]*I[j,None,:]+(I[j,:,None]*I[i,None,:] if i!=j else 0)) for i,j in pairs])


def positive(A):
    a,b,c=map(int,A[0]);_,d,e=map(int,A[1]);f=int(A[2,2])
    return min(a,d,f,a*d-b*b,a*f-c*c,d*f-e*e,a*d*f+2*b*c*e-a*e*e-d*c*c-f*b*b)>=0


def bound(A):
    ev=np.linalg.eigvalsh(A.astype(float));lo=int(np.floor(ev[0]));hi=int(np.ceil(ev[-1]));eye=np.eye(3,dtype=np.int64)
    while not positive(A-lo*eye):lo-=1
    while not positive(hi*eye-A):hi+=1
    return lo,hi


def realize(u,x,unit):
    z=np.rint(unit*x).astype(np.int64);A=np.tensordot(z,BASIS.astype(np.int64),axes=1)
    lo,hi=bound(A);cost2=max(2*hi-lo,hi-2*lo)
    v=max(unit+(cost2+1)//2,int(round(u*unit)))
    return np.r_[v,z],(lo,hi)


def value_bound(A,unit,shift):
    lo,hi=bound(A);l=F(lo,unit)+shift;L=F(hi,unit)+shift
    x=max(l,min(L,2*(L+l)/3));square=(L+l)*x-L*l-3*x*x/4
    if square<0:raise ArithmeticError('negative squared displacement')
    d=1<<45;i=isqrt(square.numerator*d*d//square.denominator)
    return F(i+int(i*i*square.denominator<square.numerator*d*d),d)


def directions(N,DN):
    cols=[]
    for A in BASIS:
        h=.5*np.sum((N@A)*N,axis=1)
        x=DN@A
        cols.append(x-np.sum(x*N[:,None,:],axis=2)[:,:,None]*N[:,None,:]-h[:,None,None]*DN)
    return np.asarray(cols)


def eig(T):
    g=T@T.swapaxes(1,2)
    return np.linalg.eigh(g)


def active(Z,cols,coef,rows,rhs,seen):
    X=coef[0]*Z+np.tensordot(coef[1:],cols,axes=1)
    ev,V=eig(X)
    for j,sign in ((0,-1),(1,1)):
        error=sign*(ev[:,j]-1);v=V[:,:,j]
        for p in np.argsort(-error)[:22]:
            w=v[p];key=(int(p),j,*(np.round(np.outer(w,w).ravel(),6)))
            if key in seen:continue
            seen.add(key);Xw=w@X[p];d=np.r_[Xw@(w@Z[p]),(w@cols[:,p])@Xw]*2*sign
            # The LP is a local metric linearization. Every proposed law is repriced on the actual quadratic metric.
            rows.append(np.r_[d,0.,0.,-1.]);rhs.append(-error[p]+d@coef)
    return float(np.max(np.abs(ev-1)))


def cut_extreme(w,column,rows,rhs):
    vals=np.einsum('i,kij,j->k',w,BASIS,w)
    if column==0:rows.append(np.r_[0.,-vals,1.,0.,0.])
    else:rows.append(np.r_[0.,vals,0.,-1.,0.])
    rhs.append(0.)


def search(Z,cols,unit,trust):
    coef=np.r_[1.,np.zeros(6)];rows=[];rhs=[];seen=set()
    vals=[coef.copy()]
    for w in I:
        cut_extreme(w,0,rows,rhs);cut_extreme(w,1,rows,rhs)
    rows.extend([np.r_[-1.,np.zeros(6),-.5,1.,0.],np.r_[-1.,np.zeros(6),-1.,.5,0.]])
    rhs.extend([-1.,-1.])
    for k in range(4):
        active(Z,cols,coef,rows,rhs,seen)
        sol=linprog(np.r_[np.zeros(9),1.],A_ub=rows,b_ub=rhs,bounds=[(1.,1.+2*trust)]+[(-trust,trust)]*6+
                    [(-2*trust,2*trust)]*2+[(0.,3.)],method='highs')
        if not sol.success:break
        trial=sol.x[:7];A=np.tensordot(trial[1:],BASIS,axes=1);_,V=np.linalg.eigh(A)
        cut_extreme(V[:,0],0,rows,rhs);cut_extreme(V[:,-1],1,rows,rhs)
        for a in (1.,.5):vals.append(coef+a*(trial-coef))
        coef=trial
    ans=[];score=[]
    for v in vals:
        law,sg=realize(v[0],v[1:],unit);x=law/unit
        spec,_=eig(x[0]*Z+np.tensordot(x[1:],cols,axes=1));score.append(np.max(abs(spec-1.)));ans.append(law)
    return ans[int(np.argmin(score))]


def main():
    p=Path('previous');o=Path('world');o.mkdir(exist_ok=True);a=pp.World(p)
    d=json.loads((p/pp.OUT).read_text())
    if not d['finished'] or d['parent']!=pp.RUN or d['parent_zip']!=pp.HASH or d['actual_choice']!=pp.CHOICE:
        raise ValueError('undeclared previous parallel physical family')
    pick=d['selected']
    if pick is None:pick=int(d['endpoint'][1]['valid'] and d['peaks'][1]<d['peaks'][0])
    with np.load(p/pp.PAR,allow_pickle=False) as z:
        if int(z['parent'])!=pp.RUN or int(z['denominator'])!=a.unit or int(z['choice'])!=pp.CHOICE:
            raise ValueError('other Fourier-normal law')
        first=z['exact_uv'][pick].copy();ft=z['nodes'].copy()
    if np.any(first[:,0]-abs(first[:,1])<a.unit) or not d['endpoint'][pick]['valid']:raise ValueError('unproved parent tube or macro')
    r=float(a.radius);unit=int(first[-1,0]);qfn=pp.parent.core.parent.points
    q=np.unique(np.vstack([qfn((43,47),.615),qfn((39,41),.307),*(np.asarray(g['q']) for g in a.guards)]),axis=0)
    knots=np.unique(np.r_[a.knots,a.tk[::17],np.linspace(0,1,37),1.]);W=a.white(q)
    def frame(t,qs):
        _,T,N,DN=a.jet(t,qs);i,b=pp.parent.at(t,ft);u,v=((1-b)*first[i]+b*first[i+1])/a.unit
        return u*T+r*v*DN,N,DN
    rows=[]
    for t in knots:
        T,N,DN=frame(t,q);Z=W@T;cols=r*(W@directions(N,DN));zero=realize(1.,np.zeros(6),unit)[0]
        spec,_=eig(Z);scalar=max(1.,np.sqrt(2./(spec.min()+spec.max())))
        rows.append([zero,realize(scalar if t else 1.,np.zeros(6),unit)[0],
                     *(search(Z,cols,unit,trust) if t else zero for trust in (.025,.065,.15))])
    laws=np.asarray(rows,dtype=np.int64).swapaxes(0,1)
    for j in (2,3,4):
        for donor in (0,1):
            mid=(laws[j]/unit+laws[donor]/unit)/2
            h=np.array([realize(x[0],x[1:],unit)[0] for x in mid])
            laws=np.concatenate((laws,h[None]))
    ends=[];ext=[]
    for law in laws:
        if not np.array_equal(law[0],np.r_[unit,np.zeros(6,dtype=np.int64)]):raise ValueError('different initial world')
        coeff=np.tensordot(law[:,1:],BASIS.astype(np.int64),axes=1);bounds=[bound(A) for A in coeff]
        if any(2*(int(u)-unit)<max(2*L-l,L-2*l) for u,(l,L) in zip(law[:,0],bounds)):
            raise ArithmeticError('incorrect sharp full-sphere support window')
        ext.append(bounds)
        u=int(law[-1,0]);shift=2*F(u,unit)*F(int(first[-1,1]),a.unit)
        off=a.radius*value_bound(coeff[-1],unit,shift)
        e=pp.projective.endpoints(a.K,a.den,a.A[-1],a.pole[-1],u,a.clock,a.guards,a.ep)
        signs=[]
        for sg,num,de in e['signed']:
            v=F(num,de)-off/a.cap;signs.append([sg,v.numerator,v.denominator])
        image=F(*e['image'])-off
        ends.append(dict(valid=image>0 and all(10*n>3*l for _,n,l in signs),signed=signs,
                         image=[image.numerator,image.denominator],displacement=[off.numerator,off.denominator]))
    np.savez_compressed(o/PAR,source=RUN,sha256=HASH,parallel_choice=pick,denominator=unit,nodes=knots,
                        quadratic_support=laws,complete_extreme_eigen_bounds=np.asarray(ext,dtype=np.int64))
    D=dict(finished=False,source=RUN,source_zip=HASH,physical_parallel_choice=pick,true_radius=d['tube'],
           true_D0=d['own_initial_diameter'],reference=d['invariant_initial_section_tensor'],ends=ends)
    def save():(o/OUT).write_text(json.dumps(D))
    save()
    qf=np.unique(np.vstack([q,qfn((67,71),.395),qfn((61,67),.732),qfn((43,53),.215)]),axis=0)
    W=a.white(qf);ts=np.unique(np.r_[a.tk,ft,knots,(a.tk[:-1]+a.tk[1:])/2,(np.arange(163)+.618)/163,(np.arange(139)+.291)/139])
    low=np.full(len(laws),np.inf);high=-low.copy();where=np.zeros((len(laws),2,3));H=[[] for law in laws]
    shape=(37,41);qh=qfn(shape,.719);check_times=set(np.r_[knots[::5],1.])
    for h,t in enumerate(ts):
        T,N,DN=frame(t,qf);Z=W@T;cols=r*(W@directions(N,DN));i,z=pp.parent.at(t,knots)
        if t in check_times:
            hT,hN,hDN=frame(t,qh);hC=r*directions(hN,hDN)
        for j,law in enumerate(laws):
            x=((1-z)*law[i]+z*law[i+1])/unit;V=x[0]*Z+np.tensordot(x[1:],cols,axes=1)
            g=V@V.swapaxes(1,2);center=.5*(g[:,0,0]+g[:,1,1]);rad=np.hypot(.5*(g[:,0,0]-g[:,1,1]),g[:,0,1])
            a0=center-rad;b0=center+rad;u=int(np.argmin(a0));v=int(np.argmax(b0))
            if a0[u]<low[j]:low[j]=a0[u];where[j,0]=[t,*qf[u]]
            if b0[v]>high[j]:high[j]=b0[v];where[j,1]=[t,*qf[v]]
            if t in check_times:
                M=pp.parent.PeriodicForms((x[0]*hT+np.tensordot(x[1:],hC,axes=1)).reshape(*shape,2,3))
                H[j].append([float(t),float(M.area),*M.H.ravel().tolist()])
        if (h+1)%140==0:D.update(priced=h+1,lower=low.tolist(),upper=high.tolist());save()
    peaks=np.maximum(1-low,high-1);ok=[j for j in range(2,len(laws)) if np.any(laws[j,:,1:]) and ends[j]['valid'] and peaks[j]<min(peaks[:2])-1.e-8]
    chosen=min(ok,key=lambda j:peaks[j],default=None)
    D.update(finished=True,selected=chosen,grid=[len(ts),len(qf)],peaks=peaks.tolist(),lower=low.tolist(),
             upper=high.tolist(),worst=where.tolist(),periods_and_area=H);save()
    print('full quadratic physical support on the true returned parallel torus',pick,chosen,D['grid'],low,high,flush=True)
    for i in ([0,1,chosen] if chosen is not None else [0,1]):print('sharp two-sphere window and marked prices',i,peaks[i],where[i],ends[i],flush=True)


if __name__=='__main__':main()
