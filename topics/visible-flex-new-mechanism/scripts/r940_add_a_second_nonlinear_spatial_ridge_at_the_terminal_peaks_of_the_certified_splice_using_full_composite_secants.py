"""Bend the actual terminal ridge world through a second independent spatial ridge under the same fixed reference."""
from fractions import Fraction as F
from pathlib import Path
import json
import numpy as np
import first_nonlinear_ridge_of_the_certified_affine_splice as prior

parent=prior.p0
UNIT=prior.UNIT
RUN=48940480471
HASH='54be20731351d4eb538acabc6886f03ffa7f47887a9fbce2d77c7c44fa404392'
CHOICE=4
OUT='two_nonlinear_ridge_layers_on_the_actual_terminal_peak_of_the_certified_splice.json'
PAR='attained_second_spatial_ridge_and_full_tube_scales_at_the_terminal_peak.npz'
I=np.eye(3)


def recover(p):
    d=json.loads((p/prior.OUT).read_text())
    if not d['finished'] or d['selected']!=CHOICE or (d['source'],d['source_zip'],d['fixed_tensor'])!=(prior.RUN,prior.ZIP,prior.REF):
        raise ValueError('different physical first layer or reference')
    with np.load(p/prior.PAR,allow_pickle=False) as z:
        if (int(z['incoming']),int(z['selected']),int(z['reference']),int(z['unit']))!=(prior.RUN,prior.BASE,prior.REF,UNIT):
            raise ValueError('different saved ridge parameters')
        first=z['rational_parameters'][CHOICE].copy();ft=z['knots'].copy()
    k,tk,den,ep,c,cn,guards,_,_,_,_=prior.prev.read(p)
    a=json.loads((p/prior.prev.OUT).read_text())
    if not a['finished'] or a['selected']!=prior.BASE:raise ValueError('different accepted initial affine world')
    with np.load(p/prior.prev.PAR,allow_pickle=False) as z:
        L=z['triangular'][prior.BASE].copy();at=z['nodes'].copy();B=z['reference_triangular'][prior.REF].copy()
        prior.prev.check(L,z['positive_transfer'][prior.BASE])
    return k,tk,den,ep,c,cn,guards,at,L,B,ft,first,d['true_end'][CHOICE] if 'true_end' in d else d['ends'][CHOICE]


def first_at(t,at,A,ft,first,r):
    i,h=parent.at(t,at);U=A[i].astype(float)/parent.DEN;V=A[i+1].astype(float)/parent.DEN
    L=np.linalg.cholesky((1-h)*(U@U.T)+h*(V@V.T))
    j,h=parent.at(t,ft);row=((1-h)*first[j]+h*first[j+1])/UNIT
    e,k,phi,a,s0=row[:3],row[3],row[4],row[5:8],row[8]
    s=max(s0,prior.envelope(L,e,k,a,r))
    if t==0:s=1.
    if t==1:s=first[-1,8]/UNIT
    return L,e,k,phi,a,s


def apply_first(X,U,parameters):
    L,e,k,phi,a,s=parameters
    x=s*(X@L+np.sin(k*(X@e)-phi)[:,None]*a/k)
    Z=s*(U@L+((U@e)*np.cos(k*(X@e)-phi)[:,None])[:,:,None]*a)
    return x,Z


def gauge(first,e,k,a,r):
    L,u,ku,_,f,s=first
    if np.linalg.norm(a)==0:return min(1.,prior.envelope(L,u,ku,f,r)/s)
    p=s*np.stack([L-np.outer(u,f),L+np.outer(u,f)])
    q=np.stack([I-np.outer(e,a),I+np.outer(e,a)])
    chain=(p[:,None]@q[None]).reshape(4,3,3)
    inv=np.linalg.inv(chain);M=np.linalg.svd(chain,compute_uv=False)[:,0].max()
    old=r*s*ku*np.linalg.norm(f@q,axis=1).max()
    B=M*I+old*np.outer(u,u);v=p@e;A=[B+r*k*np.linalg.norm(a)*np.outer(x,x) for x in v]
    needed=max(np.linalg.eigvalsh((inv@z)@inv.swapaxes(1,2))[:,-1].max() for z in A)
    return min(needed,prior.envelope(I,e,k,a,r))


def optimize(x,T,first,r,limit):
    vals,V=np.linalg.eigh(T@T.swapaxes(1,2));lo,hi=vals[:,0],vals[:,1]
    il=np.argsort(lo)[:21];ih=np.argsort(hi)[-21:]
    v0,v1=V[il,:,0],V[ih,:,1];b0=np.einsum('ni,nij->nj',v0,T[il]);b1=np.einsum('ni,nij->nj',v1,T[ih])
    dirs=[*I,np.array([1.,1.,0.]),np.array([1.,-1.,0.]),b0[0],b1[-1],b0[0]+b1[-1],b0[0]-b1[-1]]
    base,h=prior.score(lo,hi,gauge(first,np.zeros(3),1.,np.zeros(3),r))
    best=(float(base),np.r_[1.,0.,0.,1.,0.,0.,0.,0.,h])
    for d in dirs:
        size=np.linalg.norm(d)
        if size<1.e-10:continue
        e=d/size;z=x@e;F=T@e
        for k in (.75,1.65,3.2):
            for ph in (0.,.5*np.pi,k*z[il[0]],k*z[ih[-1]]+.5*np.pi,k*(z[il[0]]+z[ih[-1]])/2+.5*np.pi):
                D=F*np.cos(k*z-ph)[:,None]
                aa=(v0*D[il]).sum(axis=1)[:,None]*b0/lo[il,None]
                bb=(v1*D[ih]).sum(axis=1)[:,None]*b1/hi[ih,None]
                g=aa.mean(0)-bb.mean(0);spread=np.vstack((aa-aa.mean(0),bb-bb.mean(0)))
                for vec in (g,np.linalg.solve(I+spread.T@spread,g),aa.mean(0),-bb.mean(0)):
                    n=np.linalg.norm(vec)
                    if n<1.e-13:continue
                    for gain in (.12,.4,1.):
                        a=limit*gain*vec/n;g0,g1=prior.endspectrum(T+D[:,:,None]*a)
                        score,h=prior.score(g0,g1,gauge(first,e,k,a,r))
                        if score<best[0]-1e-10:best=float(score),np.r_[e,k,ph,a,h]
    return best


def rational_norm(Q,upper):
    tag=1<<25;gram=Q@Q.T;lo,hi=np.linalg.eigvalsh(np.asarray(gram,float))[[0,-1]]
    n=int(np.ceil(tag*np.sqrt(hi)))+4 if upper else int(np.floor(tag*np.sqrt(lo)))-4
    for _ in range(20):
        x=F(n,tag);b=(I.astype(int)*x*x-gram) if upper else (gram-I.astype(int)*x*x)
        unit=max(F(v).denominator for v in b.flat)
        if n>0 and parent.psd(b*unit):return x
        n+=1 if upper else -1
    raise ArithmeticError('unverified rational norm')


def terminal(K,den,ep,c,guards,A,first,row,r):
    eye=np.eye(3,dtype=int).astype(object);L=A.astype(object)/F(parent.DEN)
    u=np.array([F(int(v),UNIT) for v in first[:3]],dtype=object);f=np.array([F(int(v),UNIT) for v in first[5:8]],dtype=object)
    e=np.array([F(int(v),UNIT) for v in row[:3]],dtype=object);a=np.array([F(int(v),UNIT) for v in row[5:8]],dtype=object)
    ku,k=F(int(first[3]),UNIT),F(int(row[3]),UNIT)
    s=F(int(first[8]),UNIT)
    J=[s*(L+d*np.outer(u,f)) for d in (-1,1)];Q=[eye+d*np.outer(e,a) for d in (-1,1)]
    chain=[j@q for j in J for q in Q]
    M=max(rational_norm(j,True) for j in chain)
    norm=lambda v:prior.ceil_positive_root(sum(F(x)**2 for x in v))
    B=M*eye+r*s*ku*max(norm(f@q) for q in Q)*np.outer(u,u)
    Bs=[B+r*k*norm(a)*np.outer(j@e,j@e) for j in J]
    def spectral_cap(chain,configs):
        floor=0
        for j in chain:
            m=j@j.T;inv=np.linalg.inv(np.asarray(j,float))
            for h in configs:
                n=int(np.ceil(np.linalg.eigvalsh(inv@np.asarray(h,float)@inv.T)[-1]*UNIT))+4
                for _ in range(20):
                    v=F(n,UNIT)*m-h;unit=max(F(x).denominator for x in v.flat)
                    if parent.psd(v*unit):break
                    n+=1
                else:raise ArithmeticError('uncertified directional endpoint scale')
                floor=max(floor,n)
        return floor
    both=spectral_cap(chain,Bs)
    M1=max(rational_norm(q,True) for q in Q)
    only=spectral_cap(Q,[M1*eye+r*k*norm(a)*np.outer(e,e)])
    n=max(int(row[8]),min(both,only));row[8]=n;scaled=F(n,UNIT)
    original=parent.DEN
    try:
        parent.DEN=original*UNIT**2
        out=parent.registered_ends(K,den,ep,c,guards,A.astype(object)*int(first[8])*n)
    finally:parent.DEN=original
    err=scaled*(s*norm(f)/ku+norm(a)/k);cap=F(*ep['D_rational'])
    for z in out['signed']:
        v=F(z[1],z[2])-err/cap;z[1:]=[v.numerator,v.denominator]
    out['valid']=all(10*n>3*d for _,n,d in out['signed']);out['total_nonlinear_terminal_displacement_upper']=[err.numerator,err.denominator]
    return out


def main():
    p=Path('previous');out=Path('world');out.mkdir(exist_ok=True)
    K,tk,den,ep,c,cn,guards,ak,A,B,ft,F1,old=recover(p)
    r=F(*ep['D_rational'])/10
    knots=np.unique(np.r_[0.,.75,np.linspace(.78,1.,23),tk[355::5],.96651786,1.])
    q=parent.core.parent.points
    Q=np.unique(np.vstack([q((39,43),.341),q((37,41),.775),*(np.asarray(z['q']) for z in guards),np.array([z['q'] for z in c.patches])]),axis=0)
    QE=np.unique(np.vstack([Q,q((67,71),.513),q((61,67),.845)]),axis=0)
    def W(qs):
        T=parent.physics(K,tk,den,c,cn,qs,0.)@(B.astype(float)/prior.prev.UNIT)
        return np.linalg.inv(np.linalg.cholesky(T@T.swapaxes(1,2)))
    ws={id(Q):W(Q),id(QE):W(QE)}
    neutral=np.array([1.,0.,0.,1.,0.,0.,0.,0.,1.])
    cases=np.tile(neutral,(5,len(knots),1))
    for j,t in enumerate(knots):
        if t<=.75:continue
        qs=QE if t>.985 else Q;w=ws[id(qs)];z=parent.clock.physical(K,tk,den,qs,t,c,cn)
        oldjet=first_at(t,ak,A,ft,F1,float(r));x,T=apply_first(z[:,0],w@z[:,1:3],oldjet)
        lo,hi=prior.endspectrum(T);_,h=prior.score(lo,hi,gauge(oldjet,np.zeros(3),1.,np.zeros(3),float(r)))
        cases[1,j,-1]=h
        low=optimize(x,T,oldjet,float(r),.032);high=optimize(x,T,oldjet,float(r),.12)
        for l,item in ((2,low),(3,min((low,high),key=lambda z:z[0]))):
            qv=item[1].copy()
            if qv[:3]@cases[l,j-1,:3]<0:qv[:3]*=-1;qv[5:8]*=-1;qv[4]*=-1
            qv[4]-=2*np.pi*np.rint((qv[4]-cases[l,j-1,4])/(2*np.pi));cases[l,j]=qv
        cases[4,j]=cases[3,j];cases[4,j,5:8]*=.5;cases[4,j,8]=(1+cases[4,j,8])/2
    laws=np.rint(UNIT*cases).astype(np.int64)
    if max(np.max(np.sum(v[:,5:8].astype(object)**2,axis=1))*np.max(np.sum(v[:,:3].astype(object)**2,axis=1)) for v in laws)*4>=UNIT**4:
        raise ArithmeticError('nonpositive second rank-one denominator')
    ends=[old]+[terminal(K,den,ep,c,guards,A[-1],F1[-1],v[-1],r) for v in laws[1:]]
    np.savez_compressed(out/PAR,source=RUN,first_layer_choice=CHOICE,knots=knots,rational_parameters=laws,unit=UNIT)
    Qf=np.unique(np.vstack([QE,q((59,63),.193),q((49,53),.671)]),axis=0)
    Tm=np.unique(np.r_[tk,ft,knots,(tk[1:]+tk[:-1])/2,(np.arange(199)+.591)/199,(np.arange(157)+.813)/157])
    w=W(Qf);lower=np.ones(len(laws))*np.inf;upper=-lower.copy();where=np.zeros((len(laws),2))
    D=dict(finished=False,source=RUN,source_zip=HASH,first_choice=CHOICE,reference=prior.REF,grid=[len(Tm),len(Qf)],ends=ends)
    def save():(out/OUT).write_text(json.dumps(D))
    for h,t in enumerate(Tm):
        z=parent.clock.physical(K,tk,den,Qf,t,c,cn);oldjet=first_at(t,ak,A,ft,F1,float(r));x,T=apply_first(z[:,0],w@z[:,1:3],oldjet)
        i,g=parent.at(t,knots)
        for j,rr in enumerate(laws):
            row=((1-g)*rr[i]+g*rr[i+1])/UNIT;e,k,ph,a,s0=row[:3],row[3],row[4],row[5:8],row[8]
            if j==0:s=1.;tang=T
            else:
                s=max(s0,gauge(oldjet,e,k,a,float(r)))
                if t==1:s=rr[-1,8]/UNIT
                tang=T+((T@e)*np.cos(k*(x@e)-ph)[:,None])[:,:,None]*a
            m,M=prior.endspectrum(tang);m=s*s*m.min();M=s*s*M.max()
            if m<lower[j]:lower[j]=m;where[j,0]=t
            if M>upper[j]:upper[j]=M;where[j,1]=t
        if (h+1)%160==0:D.update(priced=h+1,lower=lower.tolist(),upper=upper.tolist());save()
    peak=np.maximum(1-lower,upper-1.)
    keep=[i for i in range(2,len(laws)) if ends[i]['valid'] and peak[i]+1e-7<min(peak[0],peak[1])]
    sel=min(keep,key=lambda i:peak[i],default=None)
    shape=(37,41);q0=q(shape,.417);E=parent.physics(K,tk,den,c,cn,q0,0.)@(B.astype(float)/prior.prev.UNIT)
    target=parent.PeriodicForms(E.reshape(*shape,2,3))
    extra={j:[] for j in sorted({0,1,*([sel] if sel is not None else [])})}
    for t in np.unique(np.r_[knots,tk[::16],1.]):
        z=parent.clock.physical(K,tk,den,q0,t,c,cn);oldjet=first_at(t,ak,A,ft,F1,float(r));x,T=apply_first(z[:,0],z[:,1:3],oldjet)
        i,g=parent.at(t,knots)
        for j in extra:
            row=((1-g)*laws[j,i]+g*laws[j,i+1])/UNIT;e,k,ph,a,s0=row[:3],row[3],row[4],row[5:8],row[8]
            size=1. if not j else max(s0,gauge(oldjet,e,k,a,float(r)))
            if t==1 and j:size=laws[j,-1,8]/UNIT
            live=T if not j else T+((T@e)*np.cos(k*(x@e)-ph)[:,None])[:,:,None]*a
            hform=parent.PeriodicForms((size*live).reshape(*shape,2,3))
            extra[j].append([float(t),float(hform.area),*hform.H.ravel().tolist()])
    D.update(marked_periods_and_area=extra,reference_area_periods=[float(target.area),*target.H.ravel().tolist()])
    D.update(finished=True,selected=sel,lower=lower.tolist(),upper=upper.tolist(),worst_times=where.tolist());save()
    for i in sorted({0,1,*([sel] if sel is not None else [])}):
        print('second physical ridge on the terminal peak',i,D['grid'],lower[i],upper[i],where[i],[(s,n/d) for s,n,d in ends[i]['signed']],ends[i]['image'],flush=True)


if __name__=='__main__':main()
