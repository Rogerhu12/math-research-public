"""Fit genuine trigonometric covariant tensors on the smooth base metric.

For g=m*b and II=H*g+B with trace_b B=0, Codazzi is div_b B=m*dH.
The analytic pointwise differential does not differentiate m. The full
physical shape is evaluated at independent sites, including held points and
the genuine two SE(3) cycles. Two small trace-free modes and their two moment
equations remain present. Least-squares remainders from unrepresented modes
are measured rather than silently truncated.
"""
from fractions import Fraction
from pathlib import Path
import time,json
import numpy as np
from scipy import linalg,sparse
from scipy.spatial import cKDTree
import clarabel
import r940_eliminate_the_entire_periodic_trace_free_codazzi_operator_with_two_moment_conditions_before_returning_a_focally_bounded_torus_shape as old
co=old.co
CAP=old.CAP

def frequencies(a,b):
    return np.array([(i,j) for i in range(a+1) for j in range(-b,b+1) if i>0 or j>0],float)
def basis(p,kk):
    z=2*np.pi*p@kk.T;c=np.cos(z);s=np.sin(z)
    out=[np.column_stack((np.ones(len(p)),c,s))]
    for k in kk.T:
        out.append(np.column_stack((np.zeros(len(p)),s*(-2*np.pi*k),c*(2*np.pi*k))))
    return out
kh=frequencies(6,4);kb=frequencies(13,8)

def geom(me,p):
    f=co.fields(me,p)
    x,b,z,v=f[0].T; A=np.exp(x);C=np.exp(z);m=me.c*np.exp(2*v)
    os=(f[1,:,1]-A*f[2,:,0])/C
    ou=(C*f[1,:,2]+b*os)/A
    return A,b,C,m,os/A,(ou-b*os/A)/C
def columns(me,p):
    A,b,C,m,w1,w2=geom(me,p)
    v1=(1/A)[:,None];v2=(-b/(A*C))[:,None];v3=(1/C)[:,None]
    Hb,Hs,Hu=basis(p,kh);X,Xs,Xu=basis(p,kb)
    H1=v1*Hs;H2=v2*Hs+v3*Hu;D1=v1*Xs;D2=v2*Xs+v3*Xu
    # The rows are the two covector components in the unit base frame.
    C_H=np.vstack((-m[:,None]*H1,-m[:,None]*H2))
    C_B=np.block([[D1+2*w2[:,None]*X,D2-2*w1[:,None]*X],
                  [-D2+2*w1[:,None]*X,D1+2*w2[:,None]*X]])
    weight=np.tile(m**-1.5,2)[:,None]
    return Hb,X/m[:,None],weight*C_H,weight*C_B

class Directions:
    def __init__(self,metric,p):
        self.metric=metric
        H,X,B,D=columns(metric,p)
        U,s,V=linalg.svd(D,full_matrices=False,lapack_driver='gesdd',check_finite=False)
        P=-(V[:-2].T/s[:-2])@(U[:,:-2].T@B)
        T=np.c_[U[:,-2:].T@B,np.diag(s[-2:])]
        Z=linalg.null_space(T,rcond=1e-12)
        self.h=np.c_[np.eye(B.shape[1]),np.zeros((B.shape[1],2))]@Z
        self.q=np.c_[P,V[-2:].T]@Z
        n=X.shape[1]
        self.meta=dict(held_modes=list(map(float,s[-5:])),moment_singular=linalg.svdvals(T).tolist(),moment_error=float(np.max(abs(T@Z))),rank=self.h.shape[1],tracefree_modes=n)
    def at(self,p):
        H,X,B,D=columns(self.metric,p);n=X.shape[1]
        h=H@self.h;a=X@self.q[:n];b=X@self.q[n:]
        return np.stack([h+a,b,h-a]),B@self.h+D@self.q

def forms(columns,z):
    return columns@z
def largest(x):return np.max(abs((x[0]+x[2])/2)+np.hypot((x[0]-x[2])/2,x[1]))
def periods(metric,maps,z,der):
    rows=[];jr=[]
    for g,B,axis in maps:
        n=len(g);H=np.einsum('nkr,r->nk',B,z)
        pref=[np.eye(4)];M=[];D=[]
        for v,w in zip(g,H):
            T,J=co.group(v,w,axis,1/n,der);M.append(T);D.append(J);pref.append(pref[-1]@T)
        V=pref[-1]-np.eye(4);V[:3,3]/=3;rows.extend(V[:3].ravel())
        if der:
            Q=np.eye(4);JSt=np.zeros((12,len(z)))
            for i in range(n-1,-1,-1):
                v=pref[i]@D[i]@Q;v[:,:3,3]/=3
                JSt+=v[:,:3,:].reshape(3,12).T@B[i];Q=M[i]@Q
            jr.extend(JSt)
    return np.asarray(rows),np.asarray(jr)
def make_periods(model,n):
    out=[]
    for axis in (0,1):
        p=np.zeros((n,2));p[:,axis]=(np.arange(n)+.5)/n
        B,_=model.at(p);out.append((co.cartan(model.metric,p).T,B.transpose(1,0,2),axis))
    return out

def properties(z,metric,X,C,K,sg,marks,der=False):
    a,b,c=X@z;g=a*c-b*b-K;cod=C@z;h=(a+c)/2;pp=(a-c)/2;ev=np.abs(h)+np.hypot(pp,b)
    pos=K>0;ell=np.maximum(0,np.sqrt(np.maximum(0.,K))-sg*h)*pos
    periods_vec,P=periods(metric,marks,z,der);N=len(K)
    y=np.r_[g,1.4*cod,1.8*ell,.35*np.sqrt(N)*periods_vec]
    J=None
    if der:
        J=np.vstack((a[:,None]*X[2]+c[:,None]*X[0]-2*b[:,None]*X[1],1.4*C,
                     -1.8*((ell>0)*sg)[:,None]*(X[0]+X[2])/2,.35*np.sqrt(N)*P))
    return y,J,dict(gauss_rms=float(np.sqrt(np.mean(g*g))),codazzi_rms=float(np.sqrt(np.mean(cod*cod))),codazzi_max=float(np.max(abs(cod))),
                    abs_max_k=float(ev.max()),det_max=float(np.max(abs(g))),max_positive_sign_violation=float(ell.max()),world_periods=[float(np.linalg.norm(periods_vec[:12])),float(np.linalg.norm(periods_vec[12:]))])

def descend(z,metric,X,C,K,sg,period):
    hist=[];m=len(z);N=len(K)
    for i in range(13):
        y,J,status=properties(z,metric,X,C,K,sg,period,True)
        a,b,c=X@z;H=(a+c)/2;P=(a-c)/2
        act=np.unique(np.r_[np.argsort(abs(H)+np.hypot(P,b))[-220:],np.arange(i%11,N,11)])
        XX=X[:,act,:];dh=(XX[0]+XX[2])/2;dp=(XX[0]-XX[2])/2
        mats=[];rhs=[];cones=[]
        for sgn in (-1,1):
            mats.append(-np.stack([sgn*dh,dp,XX[1]],axis=1).reshape(-1,m))
            rhs.append(np.stack([CAP-2e-5+sgn*H[act],P[act],b[act]],axis=1).ravel())
            cones.extend([clarabel.SecondOrderConeT(3) for _ in act])
        mats.append(np.vstack((np.eye(m),-np.eye(m))));rhs.append(np.full(2*m,.09));cones.append(clarabel.NonnegativeConeT(2*m))
        hess=J.T@J/N+.0005*np.eye(m)
        opt=clarabel.DefaultSettings();opt.verbose=False;opt.max_iter=85
        result=clarabel.DefaultSolver(sparse.triu(sparse.csc_matrix(hess),format='csc'),J.T@y/N,sparse.csc_matrix(np.vstack(mats)),np.concatenate(rhs),cones,opt).solve()
        nudge=np.asarray(result.x);gain=0.
        if str(result.status) in ('Solved','AlmostSolved'):
            for step in (1.,.5,.25,.125,.0625,.03125):
                n=z+step*nudge
                if largest(X@n)>CAP-5e-6:continue
                yn,_,nv=properties(n,metric,X,C,K,sg,period)
                if yn@yn<y@y-1e-9:z=n;gain=step;break
        hist.append(dict(iteration=i,before=status,status=str(result.status),scale=gain))
        if not gain:break
    return z,hist

def main():
    tic=time.monotonic();metric=co.target.Metric()
    cfg=json.loads(next(Path('area-narrow').rglob('tight-true-area-normalizer-of-the-same-prescribed-torus-metric.json')).read_text())
    metric.c=float(sum(map(Fraction,cfg['scale']))/2)
    ref=np.load(next(Path('constrained-cartan').rglob('gauss-exact-elliptic-branches-and-their-physical-world-increments.npz')))
    prev=np.load(next(Path('eliminated').rglob('five-codazzi-eliminated-periodic-physical-shape-proposals.npz')))
    p=co.grid(55,39);ph=(co.grid(91,63)+[.271/91,.413/63])%1;raw=co.System(metric,49,35)
    s=raw.K>0;tree=cKDTree(raw.p[s],boxsize=1)
    sharp=lambda pt:ref['phase_shared_sign'][s][tree.query(pt)[1]]
    model=Directions(metric,p);X,C=model.at(p);Xh,Ch=model.at(ph)
    P=make_periods(model,73);Ph=make_periods(model,137)
    K=co.cartan(metric,p)[-1];Kh=co.cartan(metric,ph)[-1]
    sg=sharp(p);sgh=sharp(ph)
    pold=co.grid(35,25);O,_=model.at(pold);O=O.reshape(-1,model.h.shape[1])
    pinv=linalg.pinv(O,rtol=5e-12);rows=[];coeff=[]
    for t,f in zip(prev['time'],prev['shape']):
        z=pinv@f.ravel();z*=min(1.,.997*CAP/(largest(X@z)+1e-16));initial=properties(z,metric,Xh,Ch,Kh,sgh,Ph)[2]
        z,log=descend(z,metric,X,C,K,sg,P);res=properties(z,metric,X,C,K,sg,P)[2];held=properties(z,metric,Xh,Ch,Kh,sgh,Ph)[2]
        rows.append(dict(t=float(t),held_initial=initial,fit=res,held=held,steps=log));coeff.append(z)
        print('PHYSICAL COVARIANT SHAPE',float(t),res,held,flush=True)
    result=dict(steps=sum(int(x['scale']>0) for row in rows for x in row['steps']),time=prev['time'].tolist(),material_grids=[[55,39],[91,63]],tail=model.meta,
                held_gauss=max(x['held']['gauss_rms'] for x in rows),held_codazzi=max(x['held']['codazzi_max'] for x in rows),held_rms_codazzi=max(x['held']['codazzi_rms'] for x in rows),
                held_abs_k=max(x['held']['abs_max_k'] for x in rows),seconds=time.monotonic()-tic)
    np.savez_compressed('analytic-covariant-tracefree-torus-fields-and-all-five-coefficient-vectors.npz',H=model.h,B=model.q,parameters=coeff,frequency_h=kh,frequency_b=kb,time=prev['time'])
    Path('conformal-divergence-elimination-and-actual-whole-torus-shape-tests.json').write_text(json.dumps(dict(result=result,phases=rows)))
    print('RESULT '+json.dumps(result,separators=(',',':')),flush=True)
if __name__=='__main__':main()
