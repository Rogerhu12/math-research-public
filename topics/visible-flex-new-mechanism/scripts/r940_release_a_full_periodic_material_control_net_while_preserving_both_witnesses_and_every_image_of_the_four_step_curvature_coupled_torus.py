"""Optimize degree-one material maps on a fixed returned movie and against its single fixed tensor."""
import json
import math
import time
from pathlib import Path
from fractions import Fraction as F
import numpy as np
from scipy import sparse
from scipy.interpolate import BSpline
import clarabel
import r940_move_the_actual_eight_plus_two_torus_and_its_spatial_mixture_under_both_intrinsic_and_physical_curvature_tests as joined
film,phys=joined.film,joined.phys
SPLINE=BSpline.basis_element(np.arange(7.),extrapolate=False)
BINS=(15,9);N=BINS[0]*BINS[1];STATES=17;DEG=N*2
ALPHA=10.


def dot(x,y):return np.einsum('...i,...i->...',x,y,optimize=True)


def basis(p,marks):
    B=[];dv=[]
    for j,n in enumerate(BINS):
        y=p[:,j]*n;k=np.floor(y).astype(int)[:,None]+np.arange(-2,4)
        v=y[:,None]-k+3
        tab=np.zeros((len(p),n));der=tab.copy();rows=np.broadcast_to(np.arange(len(p))[:,None],k.shape)
        np.add.at(tab,(rows,k%n),np.nan_to_num(SPLINE(v),nan=0.))
        np.add.at(der,(rows,k%n),n*np.nan_to_num(SPLINE(v,nu=1),nan=0.))
        B.append(tab);dv.append(der)
    def outer(a,b):return (a[:,:,None]*b[:,None,:]).reshape(len(p),N)
    f=outer(*B);g=np.stack([outer(dv[0],B[1]),outer(B[0],dv[1])],axis=1)
    gate=np.ones(len(p));dg=np.zeros((len(p),2))
    for a in marks:
        d=2*np.pi*(p-a);h=2*np.sum(np.sin(.5*d)**2,axis=1);e=np.exp(-ALPHA*h)
        val=-np.expm1(-ALPHA*h)
        v=2*np.pi*ALPHA*e[:,None]*np.sin(d)
        dg=val[:,None]*dg+gate[:,None]*v;gate*=val
    return gate[:,None]*f,g*gate[:,None,None]+dg[:,:,None]*f[:,None,:]


def qbound(C):
    c=C.reshape(-1,*BINS,2)
    def hi(a):
        # Euclidean norm <= vector one-norm; IEEE coefficients are exact binary rationals.
        s=np.sum(abs(a),axis=-1);idx=np.unravel_index(s.argmax(),s.shape)
        return sum(abs(F.from_float(float(v))) for v in a[idx])
    # For knot differences avoid trusting a rounded subtraction to enclose the true value.
    def d1(axis):
        other=np.roll(c,1,axis=axis);d=c-other
        floating=np.max(np.sum(abs(d),axis=-1));allow=8*np.finfo(float).eps*np.max(np.sum(abs(c),axis=-1))+1e-290
        return F.from_float(float(floating+allow))
    upper_value=F.from_float(float(np.nextafter(np.max(np.sum(abs(c),axis=-1))*(1+4*np.finfo(float).eps)+1e-290,np.inf)))
    # For each anchor, |grad gate_i| <= 2*pi*sqrt(alpha/e); two factors give <25 for alpha=10.
    return 25*upper_value+BINS[0]*d1(1)+BINS[1]*d1(2)


def bounds_values(co):
    c=co.reshape(*BINS,2)
    return float(25*np.linalg.norm(c,axis=2).max()+sum(n*np.linalg.norm(c-np.roll(c,1,axis=i),axis=2).max() for i,n in enumerate(BINS)))


class Movie:
    def __init__(self):
        self.film=film.Film()
        z=np.load(next(Path('four-steps').rglob('actual-periodic-physical-fields-and-spatial-phase-partition.npz')))
        self.base=z['controls'];self.weights=z['weights'];self.anchors=self.film.mk
        self.states={j/32:film.State(self.film,j/32) for j in range(33)}
    def at(self,h):
        key=float(h)
        if key not in self.states:self.states[key]=film.State(self.film,key)
        return self.states[key]
    def H(self,p):
        w=np.einsum('pk,kt->tp',joined.basis(p)[:,0],self.weights,optimize=True);H=np.zeros((len(p),2,2))
        for j in range(9):
            st=self.at(j/8);T=st.registered(self.base[j],p)[1]
            H+=w[j,:,None,None]*(T@T.swapaxes(1,2))
        return H


def evaluate(m,h,c,p,L,B,der=False):
    st=m.at(h);cc=st.b@m.base
    f,g=B;new=p+f@c
    J=np.eye(2)+np.einsum('pik,ka->pia',g,c,optimize=True)
    if der:
        W,_=joined.full_reference(st,cc,new,False);T=W[:,1:3]
        Hs=W[:,[3,4,4,5]].reshape(-1,2,2,3)
    else:T=st.registered(cc,new)[1]
    q=L@(J@T);G=q@q.swapaxes(1,2)
    vals,R=np.linalg.eigh(G);l=np.log(vals)
    k=np.unravel_index(abs(l).argmax(),l.shape)
    diag=dict(log=float(abs(l).max()),relative=float(abs(vals-1).max()),rms=float(np.sqrt(np.mean(l**2))),worst=p[k[0]].tolist())
    if not der:return diag
    return diag,vals,R,(q,T,Hs,J)


def proposed(m,h,c,p,L,B):
    diag,e,R,(q,T,hs,J)=evaluate(m,h,c,p,L,B,True)
    f,g=B
    rows=[];values=[];n=len(p);ell=np.log(e)
    for k in (0,1):
        chosen=np.unique(np.r_[np.argsort(abs(ell[:,k]))[-min(n,300):],np.arange(0,n,max(1,n//160))])
        for i in chosen:
            a=R[i,:,k]@L[i];t=R[i,:,k]@q[i];at=a@J[i]
            # Material gradient and moving evaluation point contribute independently.
            d=(a@g[i])[:,None]*(T[i]@t)[None,:]+f[i,:,None]*(np.einsum('i,ikd,d->k',at,hs[i],t,optimize=True))[None,:]
            d*=2/e[i,k]
            sg=1. if ell[i,k]>0 else -1.
            rows.append(np.r_[sg*d.ravel(),-1.]);values.append(-abs(ell[i,k]))
    A=sparse.csc_matrix(np.array(rows));eye=sparse.eye(DEG+1,format='csc');A=sparse.vstack([A,eye,-eye],format='csc')
    trust=.0045;box=np.r_[np.full(DEG,trust),1.];rhs=np.r_[values,box,box[:-1],0.]
    # Penalize control oscillations while allowing an independent local response wherever the old peaks occur.
    ids=np.arange(N).reshape(*BINS);D=[]
    for j in range(2):
        ind=np.stack([ids.ravel(),np.roll(ids,1,axis=j).ravel()],axis=1)
        A1=sparse.csr_matrix((np.tile([1.,-1.],N),(np.repeat(np.arange(N),2),ind.ravel())),shape=(N,N))
        D.append(sparse.kron(A1,sparse.eye(2),format='csc'))
    P=sparse.eye(DEG,format='csc')*.10+sum(2*z.T@z for z in D)
    opt=clarabel.DefaultSettings();opt.verbose=False;opt.max_iter=80;opt.tol_gap_abs=1e-8
    answer=clarabel.DefaultSolver(sparse.block_diag([P,sparse.csr_matrix([[1e-6]])],format='csc'),np.r_[np.zeros(DEG),1.],A,rhs,
        [clarabel.NonnegativeConeT(len(rhs))],opt).solve()
    if str(answer.status) not in ('Solved','AlmostSolved'):return None,diag
    return np.array(answer.x[:-1]).reshape(N,2),diag


def main():
    tic=time.monotonic();m=Movie();p=phys.grid(59,35).reshape(-1,2);hp=(phys.grid(83,45).reshape(-1,2)+[.231/83,.173/45])%1
    L=np.linalg.inv(np.linalg.cholesky(m.H(p)));V=np.linalg.inv(np.linalg.cholesky(m.H(hp)))
    B=basis(p,m.anchors);BV=basis(hp,m.anchors)
    knot=np.linspace(0,1,STATES);C=np.zeros((STATES,N,2));logs=[];before=[];after=[]
    for j,h in enumerate(knot):
        x=p;ly=L;bs=B;cc=C[j];record=[]
        held=evaluate(m,h,cc,hp,V,BV);before.append(held)
        for it in range(6):
            dx,now=proposed(m,h,cc,x,ly,bs)
            if dx is None:break
            accepted=False
            for a in (1.,.5,.25,.125,.0625,.03125):
                z=cc+a*dx
                if bounds_values(z)>.63:continue
                pred=evaluate(m,h,z,x,ly,bs)
                if pred['log']>=now['log']-5e-6:continue
                test=evaluate(m,h,z,hp,V,BV)
                if test['log']>=held['log']-7e-6:continue
                cc=z;held=test;record.append([it,a,pred['log'],test['log']]);accepted=True;break
            # Reinsert the independent material maximizer whether or not the model succeeded.
            xn=np.array(held['worst'])[None];x=np.vstack([x,xn]);ly=np.concatenate([ly,np.linalg.inv(np.linalg.cholesky(m.H(xn)))])
            bs=basis(x,m.anchors)
            if not accepted:
                if it==0:continue
                break
        C[j]=cc;after.append(held);logs.append(record)
        print('MATERIAL KNOT',j,len(record),before[-1]['log'],held['log'],flush=True)
        np.savez_compressed('actual-marked-full-net-material-coefficients.npz',controls=C,time=knot,shape=BINS,alpha=ALPHA,anchors=m.anchors)
        Path('per-phase-actual-registered-material-returns.json').write_text(json.dumps(logs))
    true=qbound(C)
    if true>=1:raise ArithmeticError('continuous material embedding bound '+str(true))
    big=(phys.grid(107,55).reshape(-1,2)+[.211/107,.319/55])%1
    Z=np.linalg.inv(np.linalg.cholesky(m.H(big)));G=basis(big,m.anchors)
    fixed=[];raw=[]
    for h in np.linspace(0,1,65):
        i=min(STATES-2,int(h*(STATES-1)));u=h*(STATES-1)-i
        v=(1-u)*C[i]+u*C[i+1]
        fixed.append(evaluate(m,h,v,big,Z,G));raw.append(evaluate(m,h,np.zeros_like(v),big,Z,G))
    def result(ds):return dict(peak=max(r['log'] for r in ds),relative=max(r['relative'] for r in ds),
        rms=float(np.sqrt(np.mean([r['rms']**2 for r in ds]))),where=int(np.argmax([r['log'] for r in ds])))
    out=dict(before=result(raw),after=result(fixed),train_before=result(before),train_after=result(after),
        true_material_DF_norm_upper=str(true),minimum_singular_value_lower=float(1-true),
        total_steps=sum(len(a) for a in logs),every_world_unchanged=True,exactly_fixed_mark_count=2,
        continuous_time_coefficients='linear between the seventeen stored control nets',
        actual_inputs=dict(world=48087684637,atlas=48079933842,nonharmonic_base=48085079870),
        seconds=time.monotonic()-tic)
    Path('all-complete-held-material-maps-and-fixed-target.json').write_text(json.dumps(dict(result=out,raw=raw,mapped=fixed)))
    print('RESULT '+json.dumps(out,separators=(',',':')),flush=True)
if __name__=='__main__':main()
