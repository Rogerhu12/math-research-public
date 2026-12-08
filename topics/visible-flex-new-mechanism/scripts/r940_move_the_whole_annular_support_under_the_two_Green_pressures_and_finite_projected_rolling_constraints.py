"""Compare the physical two-end Green and coarea covectors on the exact new cubic support body."""
import json
import sys
from pathlib import Path
from math import comb
import numpy as np
from scipy.interpolate import BPoly
from scipy.optimize import linprog
from scipy.sparse import coo_matrix
from scipy.sparse.linalg import spsolve
from numpy.polynomial import Chebyshev,Polynomial
from all_level_pressure import geometry,AffineIntegrals
from true_two_ends import solve,screen,wall_screen
from cubic_projected_rolling import annular_levels,contraction,ellipse_growth
from broad_profile import H,R,eta,meridian,expansion,RoundedReleasedDisk,lift,mul,row,const,inverse_sqrt
from convex_distributions import atom,POLYS,ring_basis
from joined_material import member

LOW=.18
HIGH=1.96
DEG=5
MODES=4

def physical_coarea_adjoint(V,F,u,levels,left,right,na,price,Hhat):

    area,b,P=geometry(V,F,u)
    g=np.linalg.norm(P,axis=1)
    index=np.searchsorted(levels,u[F])
    order=np.argsort(index,axis=1,kind='stable')
    low,mid,high=np.take_along_axis(index,order,axis=1).T
    if np.any(high==low) or np.any(g<=0) or levels[0]<0:
        raise ArithmeticError("singular level stratum requires independent treatment")
    tree=AffineIntegrals(levels,left,right)
    A0,A1=tree.query(low,mid)
    B0,B1=tree.query(mid,high)
    def weight(w):
        return -2*w[:,0]+w[:,1]/g+g*w[:,2]
    ia,ib=weight(A1),weight(B0)
    il=ia+ib
    weighted=A1+B0
    ig=weighted[:,2]-weighted[:,1]/g**2
    total=levels[high]-levels[low]
    peak=2*area*g/total
    co_g=peak*(ig+il/g)
    bg=np.einsum('nij,nj->ni',b,P)/g[:,None]
    Xload=(il*peak)[:,None,None]*b-(co_g[:,None]*bg)[:,:,None]*P[:,None,:]
    sorted_load=np.zeros((len(F),3))
    sorted_load[:,0]=peak*il/total
    sorted_load[:,2]=-sorted_load[:,0]
    for ascend,(i,j,cs,ts) in enumerate(((mid,high,ib,weight(B1)),(low,mid,weight(A0),ia))):
        du=levels[j]-levels[i]
        ok=du>0
        factor=np.divide(peak,du,out=np.zeros_like(peak),where=ok)
        side=0 if ascend else 1
        sign=-1 if ascend else 1
        sorted_load[:,side] += sign*cs*factor
        sorted_load[:,side+1] += sign*ts*factor
        tie=np.flatnonzero(~ok)
        if len(tie):
            # Symmetric moving coincident levels use the central transverse trace.
            # At the fixed zero boundary these nodal loads are discarded by Dirichlet.
            idx=i[tie]
            mean=(right[np.maximum(idx-1,0)]+left[np.minimum(idx,len(left)-1)])/2
            val=-2*mean[:,0]+mean[:,1]/g[tie]+g[tie]*mean[:,2]
            for k in (side,side+1):
                sorted_load[tie,k] += .5*sign*peak[tie]*val
    local=co_g[:,None]*bg
    np.put_along_axis(local,order,np.take_along_axis(local,order,axis=1)+sorted_load,axis=1)
    rhs=np.bincount(F.ravel(),weights=local.ravel(),minlength=len(V))
    local_k=area[:,None,None]*(b@b.swapaxes(1,2))
    edges=np.arange(len(V)-na,len(V)); waists=np.arange(na)
    TD=screen(na)[0];TW=wall_screen(na,Hhat)[0]
    rr=np.r_[np.repeat(F,3,axis=1).ravel(),np.repeat(edges,na),np.repeat(waists,na)]
    cc=np.r_[np.tile(F,(1,3)).ravel(),np.tile(edges,na),np.tile(waists,na)]
    K=coo_matrix((np.r_[local_k.ravel(),TD.ravel(),TW.ravel()],(rr,cc)),shape=(len(V),len(V))).tocsc()
    del rr,cc,local_k
    adj=spsolve(K,rhs)
    Q=np.einsum('nij,ni->nj',b,adj[F]-adj[F][:,:1])
    PQ=np.sum(P*Q,axis=1)
    bP=np.einsum('nij,nj->ni',b,P)
    bQ=np.einsum('nij,nj->ni',b,Q)
    Xload-=area[:,None,None]*(PQ[:,None,None]*b-bP[:,:,None]*Q[:,None,:]-bQ[:,:,None]*P[:,None,:])
    G=np.stack([np.bincount(F.ravel(),weights=Xload[:,:,d].ravel(),minlength=len(V)) for d in range(3)],axis=1)
    check=dict(gradient_norm=float(np.linalg.norm(G)),translation=np.sum(G,axis=0).tolist(),
               rotation=np.sum(np.cross(V,G),axis=0).tolist(),dilation=float(np.sum(G*V)),twice_price=2*price,
               reassembled_price=float(np.sum(peak*il)/2),
               adjoint_residual=float(np.max(abs(K@adj-rhs))),
               free_collapsed_lower=int(np.sum((low==mid)&(low!=0))),
               free_collapsed_upper=int(np.sum(mid==high)))
    return G,adj,rhs,check



def basis(q,u):
    """Two bases and all needed derivatives in core height and normalized horizontal normal."""
    q=np.atleast_1d(q);u=np.atleast_1d(u)
    in_support=(q>LOW)&(q<HIGH)
    ts=np.clip((q-LOW)/(HIGH-LOW),0,1)
    pro=[]
    for j in range(DEG+1):
        c=np.zeros(DEG+9)
        c[j+4]=256*comb(DEG,j)/comb(DEG+8,j+4)
        b=BPoly(c[:,None],[0,1])
        pro.append([np.where(in_support,b.derivative(d)(ts)/(HIGH-LOW)**d,0.) for d in range(4)])
    angular=[]
    x=Polynomial([0.,1.]);arg=1-2*x
    for k in range(MODES):
        p=4*x*(1-x)*Chebyshev.basis(k).convert(kind=Polynomial)(arg)
        angular.append([p.deriv(d)(u) for d in range(4)])
    return np.array(pro),np.array(angular)


def load_stations(W,regs,ts,waist,L,G):
    num=len(waist.waist_complex(regs[0])[0])
    result=np.zeros((DEG+1,MODES))
    for k,(S,s,t) in enumerate(zip(W,regs,ts)):
        y=meridian(np.array([t]),L)[1][0][0]-H
        if y<=LOW or y>=HIGH:continue
        n=waist.waist_complex(s)[1][:,0]
        N=np.cross(S[:,1],S[:,2]);N/=np.linalg.norm(N,axis=1)[:,None]
        if np.mean(N[:,0]*n.real+N[:,2]*n.imag)<0:N*=-1
        nh=np.hypot(N[:,0],N[:,2])
        if np.min(nh)<1e-8:raise ArithmeticError('unexpected horizontal projection')
        b=-N[:,1]/nh
        hx=G[k,:,0]+1j*G[k,:,2];gn=(hx*np.conj(n)).real;gt=(hx*np.conj(1j*n)).real
        gy=-R*nh**3*(b*gn+G[k,:,1])
        B,A=basis(np.array([y]),n.imag**2)
        cost=A[:,0]@gn + (A[:,1]*(2*n.real*n.imag)[None])@gt
        result+=np.outer(B[:,0,0],cost)+np.outer(B[:,1,0],A[:,0]@gy)
    return result


def propose(L,TI):
    """A convex, finite-step inner test for the actual normalized rolling curvature."""
    nQ=56;nU=82
    Q=np.linspace(LOW,HIGH,nQ); U=np.linspace(0,1,nU)
    B,A=basis(Q,U)
    z=np.sqrt(U);x=np.sqrt(1-U)
    hm=np.where(x<=.35,1.,np.minimum(1.,.35*x+.937*z))
    lo=np.maximum(3.197*x,.080*z)
    hi=3.199*x+.089*z
    e=np.hypot(.35*x,z)
    Ac=A[:,0]+4*U[None]*(1-U)[None]*A[:,2]+2*(1-2*U)[None]*A[:,1]
    cons=[];rhs=[]
    def append(M,b):
        cons.append(M.reshape(-1,(DEG+1)*MODES))
        rhs.extend(np.ravel(b))
    for i,q in enumerate(Q):
        o=q/L-.02/.98
        aa=1-o**3
        f1=3*o**2/L;second=6*o/L**2
        w,wp,wpp,_=expansion(H+q)
        ee,ep,epp,_=ellipse_growth(H+q)
        low=-f1*hi+wp*z+ep*e;upper=-f1*lo+wp*hm+ep*e
        bhat=np.maximum(0.,low)+np.minimum(0.,upper)
        M=(1+bhat*bhat)**1.5/(2*R)+second*lo-wpp*hm-epp*e
        gamma=3*bhat*np.sqrt(1+bhat*bhat)/(2*R)
        ar=B[:,2,i,None,None]*A[None,:,0,:]-B[:,1,i,None,None]*A[None,:,0,:]*gamma[None,None,:]
        append(ar.transpose(2,0,1),.76*M)
        min_radius=.016*aa+ee*eta**2
        append(-(B[:,0,i,None,None]*Ac[None]).transpose(2,0,1),np.full(nU,.76*min_radius))
        margin=np.sqrt((9.34/2-R)**2-(H+q+.03)**2)-aa*hi-w*hm-ee*e
        append((B[:,0,i,None,None]*A[None,:,0,:]).transpose(2,0,1),.76*margin)
    if min(rhs)<-2e-12:raise ArithmeticError(('baseline analytic inner box',min(rhs)))
    M=np.vstack(cons);col=np.zeros((len(M),1))
    P=np.vstack((np.c_[M,col],np.c_[TI,-np.ones(len(TI))]))
    opt=linprog(np.r_[np.zeros(M.shape[1]),1.],A_ub=P,b_ub=np.r_[rhs,np.zeros(len(TI))],
                 bounds=[(-.6,.6)]*M.shape[1]+[(None,None)],method='highs')
    if not opt.success:raise ArithmeticError(opt.message)
    C=np.rint(opt.x[:-1].reshape(DEG+1,MODES)*1e8).astype('int64')
    return C,TI@C.ravel()/1e8,float(opt.fun)


def moved_row(waist,s,t,L,mix,C):
    z,n=waist.waist_complex(s);core=z-R*n
    a,y,W=ring_basis(np.full(len(s),t),L)
    aa=contraction(a);yy=row(y);yp=row(y[1:]);center=mul(row(aa),core)
    hs=mul(core.real,n.real)+mul(core.imag,n.imag)
    slope=const(0.,len(s))
    for k in np.flatnonzero(mix.sum(axis=0)>0):
        h,E=atom(n,k)
        v,v1,v2,v3=sum(w*c for w,c in zip(W,mix[:,k]) if c>0)
        center+=mul(lift(yy,v,v1,v2),E)
        slope+=mul(lift(yy,v1,v2,v3),h)
    h,E=atom(n,2);v,v1,v2,v3=ellipse_growth(y[0])
    center+=mul(lift(yy,v,v1,v2),E)
    slope+=mul(lift(yy,v1,v2,v3),h)
    if LOW<y[0][0]-H<HIGH:
        uj=mul(n.imag,n.imag)
        B,A=basis(np.array([y[0][0]-H]),uj[:,0])
        B=(B[:,:,0].T@C).T
        for k in range(MODES):
            v,v1,v2,v3=(np.full(len(s),b) for b in B[k])
            ang=lift(uj,*A[k,:3])
            ang1=2*mul(mul(n.real,n.imag),lift(uj,*A[k,1:]))
            E=mul(n,ang)+1j*mul(n,ang1)
            center+=mul(lift(yy,v,v1,v2),E)
            slope+=mul(lift(yy,v1,v2,v3),ang)
    nh=mul(yp,n);nv=-mul(row(aa[1:]),hs)-mul(yp,slope)
    inv=inverse_sqrt(mul(nh.real,nh.real)+mul(nh.imag,nh.imag)+mul(nv,nv))
    Z=center+R*mul(nh,inv);F=np.stack((Z.real,yy+R*mul(nv,inv),Z.imag),axis=-1)
    F[:,0,1]+=.030
    return F


def physical(V0,side,strip,regs,ts,waist,L,mix,C):
    begin=len(strip)*len(regs[0])
    W=side.copy()
    for k,(s,t) in enumerate(zip(regs,ts)):
        q=meridian(np.array([t]),L)[1][0][0]-H
        if LOW<q<HIGH:W[k]=moved_row(waist,s,t,L,mix,C)
    V=V0.copy();V[begin:begin+len(side)*len(regs[0])]=W[:,:,0].reshape(-1,3)
    return V,W


def main():
    cfg=json.loads(Path(sys.argv[1]).read_text());root,out=map(Path,sys.argv[2:4]);out.mkdir(exist_ok=True)
    for j in range(2):
        with np.load(member(root,f'physical-rolling-cubic-complete-surface-and-regular-polar-jets-{j}.npz')) as d:
            V,F,side,strip,regs,ts,ss=d['V'],d['F'],d['side_six'],d['strip_six'],d['registered_s'],d['t'],d['s']
            cap=d['polar_six'];L=float(d['L']);mix=d['mixture'];POLYS[:]=list(d['polynomial_supports'])
        with np.load(member(root,f'actual-Green-solution-both-traces-and-world-stress-on-the-cubic-sphere-{j}.npz')) as d:
            u=d['u'];GT=d['G'];T=float(d['J'])
        with np.load(member(root,f'every-new-cubic-annular-Green-level-on-the-same-two-end-form-{j}.npz')) as d:
            levels,left,right=d['levels'],d['left'],d['right']
            I=json.loads(str(d['report']))['exact_PL_positive_price']
        n=len(ss);P=n*(ss[1]-ss[0]);height=2*np.pi*H/P
        GI,adj,rhs,valid=physical_coarea_adjoint(V,F,u,levels,left,right,n,I,height)
        np.savez_compressed(out/f'real-two-ended-coarea-world-adjoint-on-the-full-cubic-annulus-{j}.npz',G=GI,adj=adj,load=rhs,I=I)
        if abs(valid['reassembled_price']-I)>2e-6 or abs(valid['dilation']-2*I)>2e-5 or valid['adjoint_residual']>1e-6:
            raise ArithmeticError(('all-level physical reassembly',valid))
        waist=RoundedReleasedDisk(root,P,cfg)
        ids=slice(len(strip)*n,(len(strip)+len(side))*n)
        TI=np.stack([load_stations(side,regs,ts,waist,L,X[ids].reshape(len(side),n,3)).ravel()/f for X,f in ((GT,T),(GI,I))])
        if j==0:coeff,works,gauge=propose(L,TI)
        else:works=TI@coeff.ravel()/1e8
        np.savez_compressed(out/f'complete-all-level-and-trace-support-works-with-finite-rolling-reserve-{j}.npz',TI=TI,C=coeff,works=works)
        print('SHARED_COMPLETE_TWO_OBJECTIVE_WORLD_CONE',j,json.dumps(dict(coeff=coeff.tolist(),works=works.tolist(),oldT=T,oldI=I,audit=valid)),flush=True)
        candidates=[1.,.5,.25,.125] if j==0 else [choice]
        choice=0.;result=[]
        for fac in candidates:
            if fac<=0:continue
            X,W=physical(V,side,strip,regs,ts,waist,L,mix,fac*coeff/1e8)
            newT,trace,nu,nadj,NG=solve(X,F,n,height)
            nl,nleft,nright,report=annular_levels(X,F,nu)
            newI=report['exact_PL_positive_price']
            result.append([fac,newT,newI,trace['wall_m2_abs'],trace['m2_abs']])
            if newT<T and newI<I:
                choice=fac
                np.savez_compressed(out/f'physical-all-level-and-two-trace-step-on-the-real-cubic-annulus-{j}.npz',
                    V=X,F=F,side_six=W,polar_six=cap,strip_six=strip,registered_s=regs,t=ts,s=ss,coefficients=coeff,
                    factor=fac,L=L,u=nu,adj=nadj,G=NG,T=newT,I=newI,levels=nl,left=nleft,right=nright,
                    mixture=mix,polynomial_supports=np.array(POLYS))
                break
        print('ACTUAL_BOTH_COMPLETE_SHAPE_PRICES_AFTER_THE_WORLD_STEP',j,json.dumps(result),flush=True)


if __name__=='__main__':main()
