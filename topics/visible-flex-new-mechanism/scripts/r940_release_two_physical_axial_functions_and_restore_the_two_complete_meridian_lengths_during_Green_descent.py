"""Vary the two full meridian laws while preserving their actual common length through a nonlinear physical root."""
import json
import sys
from pathlib import Path
import numpy as np
from scipy.optimize import brentq,linprog
from numpy.polynomial.legendre import leggauss
from broad_profile import H,R,eta,meridian,expansion,RoundedReleasedDisk,const,row,lift,mul,inverse_sqrt
from convex_distributions import POLYS,ring_basis,atom
from cubic_projected_rolling import contraction,ellipse_growth,annular_levels
from signed_support_pressure import basis,physical_coarea_adjoint,LOW,HIGH,DEG,MODES
from true_two_ends import solve
from joined_material import member


def axis_integral(L,axes,C,correction=0.,linear=False):
    g,w=leggauss(128)
    q=(LOW+HIGH)/2+(HIGH-LOW)*g/2
    wt=w*(HIGH-LOW)/2
    B,_=basis(q,np.array([.5]))
    weight=B[:,1]
    old=-3*(q/L-1/49)**2/L
    grow=expansion(H+q)[1]+ellipse_growth(H+q)[1]
    p=axes[:,None]*old+np.array([eta,1.])[:,None]*grow
    d=axes[:,None]*(C[0]@weight)+np.array([eta,1.])[:,None]*((C[1]+correction)@weight)
    if linear:
        T=p/np.hypot(1,p)
        return np.stack(((weight@(wt*(axes[0]*T[0]-axes[1]*T[1]))),
                         (weight@(wt*(eta*T[0]-T[1])))))
    diff=d*(2*p+d)/(np.hypot(1,p+d)+np.hypot(1,p))
    return float(wt@(diff[0]-diff[1]))


def compensated(L,axes,C):
    f=lambda t:axis_integral(L,axes,C,t)
    for width in [.002,.01,.03,.07,.14,.3]:
        a,b=f(-width),f(width)
        if a*b<=0:return brentq(f,-width,width,xtol=4e-14)
    return None


def axis_load(W,regs,ts,waist,L,G):
    total=np.zeros((2,DEG+1))
    for k,(s,t,A) in enumerate(zip(regs,ts,W)):
        q=meridian(np.array([t]),L)[1][0][0]-H
        if not LOW<q<HIGH:continue
        z,nj=waist.waist_complex(s);n=nj[:,0];Z=(z-R*nj)[:,0]
        E=(eta**2*n.real+1j*n.imag)/np.hypot(eta*n.real,n.imag)
        out=np.cross(A[:,1],A[:,2]);out/=np.linalg.norm(out,axis=1)[:,None]
        if np.mean(out[:,0]*n.real+out[:,2]*n.imag)<0:out*=-1
        nh=np.hypot(out[:,0],out[:,2]);b=-out[:,1]/nh
        gh=G[k,:,0]+1j*G[k,:,2]
        gn=(gh*np.conj(n)).real;gy=-R*nh**3*(b*gn+G[k,:,1])
        he=np.stack([Z,E])
        fl=(he*np.conj(n)).real@gy
        horizontal=(he*np.conj(gh)).real.sum(axis=1)
        B,_=basis(np.array([q]),np.array([.5]))
        total+=np.outer(horizontal,B[:,0,0])+np.outer(fl,B[:,1,0])
    return total


def initialize_program(L,axes,C0,works):
    Q=np.linspace(LOW,HIGH,60);U=np.linspace(0,1,101)
    B,A=basis(Q,U);z=np.sqrt(U);x=np.sqrt(1-U);hmin=np.maximum(3.197*x,.080*z)
    hmax=3.199*x+.089*z; em=np.where(x<=.35,1.,np.minimum(1.,.35*x+.937*z));E=np.hypot(eta*x,z)
    Acur=A[:,0]+4*U*(1-U)*A[:,2]+2*(1-2*U)*A[:,1]
    cons=[];rhs=[]
    def add(t,b):
        t=np.asarray(t);b=np.broadcast_to(b,t.shape[:-1])
        cons.append(t.reshape(-1,2*(DEG+1)));rhs.extend(b.ravel().tolist())
    for i,q in enumerate(Q):
        B0,B1,B2=B[:,0,i],B[:,1,i],B[:,2,i]
        a=1-(q/L-1/49)**3; fr=3*(q/L-1/49)**2/L; sec=6*(q/L-1/49)/L**2
        e,ep,epp,_=ellipse_growth(H+q);w,wp,wpp,_=expansion(H+q)
        vv=[(z0@C0)@A[:,0] for z0 in (B0,B1,B2)]
        vr=(B0@C0)@Acur
        lower=-fr*hmax+wp*z+ep*E+vv[1]; upper=-fr*hmin+wp*em+ep*E+vv[1]
        mid=np.maximum(0,lower)+np.minimum(0,upper)
        D=3*mid*np.sqrt(1+mid*mid)/(2*R)
        M=(1+mid**2)**1.5/(2*R)+sec*hmin-wpp*em-epp*E-vv[2]
        Z=B2[None]-D[:,None]*B1[None]
        margin=np.sqrt((9.341/2-R)**2-(H+q+.03)**2)-a*hmax-w*em-e*E-vv[0]
        for h in (hmin,hmax):
            add(np.c_[h[:,None]*Z,E[:,None]*Z],.80*M)
            add(np.c_[np.outer(h,B0),np.outer(E,B0)],.80*margin)
        # This lower curvature estimate is valid because both multiplying support coefficients stay nonnegative.
        base=.016*a+e*eta**2+vr
        add(np.broadcast_to(-np.r_[.016*B0,eta**2*B0],(len(U),2*len(B0))),.80*base)
        add(-np.r_[B0,0*B0],.80*a);add(-np.r_[0*B0,B0],.80*e)
    if min(rhs)<-1e-9:raise ArithmeticError(('geometry baseline margins',min(rhs)))
    M=np.vstack(cons)
    from scipy.optimize import linprog
    eq=axis_integral(L,axes,np.zeros((2,DEG+1)),linear=True).ravel()
    op=linprog(np.r_[np.zeros(len(eq)),1.],A_ub=np.vstack((np.c_[M,np.zeros(len(M))],np.c_[works,-np.ones(2)])),
               b_ub=np.r_[rhs,0,0],A_eq=np.r_[eq,0.][None],b_eq=[0.],
               bounds=[(-.80,.80)]*len(eq)+[(None,None)],method='highs')
    if not op.success:raise ArithmeticError(op.message)
    C=np.rint(1e8*op.x[:-1]).astype('int64').reshape(2,-1)
    return C,eq,float(op.fun)


def physical(V,side,strip,regs,ts,waist,L,mix,C0,delta,correct):
    WW=side.copy()
    for i,(s,t) in enumerate(zip(regs,ts)):
        q=meridian(np.array([t]),L)[1][0][0]-H
        if not LOW<q<HIGH:continue
        z,n=waist.waist_complex(s);core=z-R*n;a,y,W=ring_basis(np.full(len(s),t),L)
        aa=contraction(a);yy=row(y);yp=row(y[1:]);hs=mul(core.real,n.real)+mul(core.imag,n.imag)
        center=mul(row(aa),core);slope=const(0.,len(s))
        for k in np.flatnonzero(mix.sum(axis=0)>0):
            h,E=atom(n,k)
            v,v1,v2,v3=sum(w*c for w,c in zip(W,mix[:,k]) if c>0)
            center+=mul(lift(yy,v,v1,v2),E);slope+=mul(lift(yy,v1,v2,v3),h)
        hE,E=atom(n,2);v,v1,v2,v3=ellipse_growth(y[0])
        center+=mul(lift(yy,v,v1,v2),E);slope+=mul(lift(yy,v1,v2,v3),hE)
        arg=mul(n.imag,n.imag)
        B,A=basis(np.array([q]),arg[:,0]);Bd=B[:,:,0].T
        for k in range(MODES):
            v,v1,v2,v3=(np.full(len(s),b) for b in Bd@C0[:,k])
            h=lift(arg,*A[k,:3]);hp=2*mul(mul(n.real,n.imag),lift(arg,*A[k,1:]))
            EE=mul(n,h)+1j*mul(n,hp)
            center+=mul(lift(yy,v,v1,v2),EE);slope+=mul(lift(yy,v1,v2,v3),h)
        for coeff,he,EE in ((delta[0],hs,core),(delta[1]+correct,hE,E)):
            v,v1,v2,v3=(np.full(len(s),b) for b in Bd@coeff)
            center+=mul(lift(yy,v,v1,v2),EE);slope+=mul(lift(yy,v1,v2,v3),he)
        nh=mul(yp,n);nv=-mul(row(aa[1:]),hs)-mul(yp,slope)
        inv=inverse_sqrt(mul(nh.real,nh.real)+mul(nh.imag,nh.imag)+mul(nv,nv))
        Z=center+R*mul(nh,inv);F=np.stack((Z.real,yy+R*mul(nv,inv),Z.imag),axis=-1)
        F[:,0,1]+=.03;WW[i]=F
    X=V.copy();n=regs.shape[1];first=len(strip)*n;last=first+len(side)*n
    X[first:last]=WW[:,:,0].reshape(-1,3)
    return X,WW

def main():
    cfg=json.loads(Path(sys.argv[1]).read_text());root,out=map(Path,sys.argv[2:4]);out.mkdir(exist_ok=True)
    for j in range(2):
        with np.load(member(root,f'physical-all-level-and-two-trace-step-on-the-real-cubic-annulus-{j}.npz')) as d:
            V,F,W,strip,cap=d['V'],d['F'],d['side_six'],d['strip_six'],d['polar_six']
            regs,ts,s=d['registered_s'],d['t'],d['s'];L=float(d['L'])
            C0=d['coefficients']*float(d['factor'])/1e8;mix=d['mixture'];POLYS[:]=list(d['polynomial_supports'])
            u,GT,T,I,lev,left,right=d['u'],d['G'],float(d['T']),float(d['I']),d['levels'],d['left'],d['right']
        n=len(s);P=n*(s[1]-s[0]);height=2*np.pi*H/P
        waist=RoundedReleasedDisk(root,P,cfg)
        z,nv=waist.waist_complex(np.array([0.,P/4]));cc=(z-R*nv)[:,0];axes=np.array([cc[0].real,cc[1].imag])
        GI,adj,rhs,report=physical_coarea_adjoint(V,F,u,lev,left,right,n,I,height)
        if abs(report['reassembled_price']-I)>2e-6 or abs(report['dilation']-2*I)>2e-5:raise ArithmeticError(report)
        using=slice(len(strip)*n,(len(strip)+len(W))*n)
        works=np.stack([axis_load(W,regs,ts,waist,L,G[using].reshape(len(W),n,3)).ravel()/v for G,v in ((GT,T),(GI,I))])
        if j==0:C,eq,pred=initialize_program(L,axes,C0,works)
        np.savez_compressed(out/f'whole-axis-profile-works-and-proposed-physical-controls-{j}.npz',
                            G=GI,work=works,rhs=rhs,C=C,eq=eq,pred=pred,axes=axes,L=L,adj=adj)
        print('AXIAL_FUNCTIONS_REAL_COSTS',j,json.dumps(dict(C=C.tolist(),works=(works@C.ravel()/1e8).tolist(),
              slope=pred,linear_length=float(eq@C.ravel()/1e8),oldT=T,oldI=I)),flush=True)
        candidates=[1.,.75,.5,.25,.125] if j==0 else [choice]
        choice=0.;rows=[]
        for fac in candidates:
            if fac<=0:continue
            coeff=fac*C/1e8;cor=compensated(L,axes,coeff)
            if cor is None:continue
            X,NW=physical(V,W,strip,regs,ts,waist,L,mix,C0,coeff,cor)
            newT,tdata,nu,na,NG=solve(X,F,n,height)
            levels,ll,rr,irep=annular_levels(X,F,nu);newI=irep['exact_PL_positive_price']
            rows.append([fac,cor,newT,newI,axis_integral(L,axes,coeff,cor),tdata['wall_m2_abs'],tdata['m2_abs']])
            if newT<T and newI<I:
                choice=fac
                np.savez_compressed(out/f'nonlinear-two-axis-physical-root-and-both-entire-Green-costs-{j}.npz',
                    V=X,F=F,side_six=NW,strip_six=strip,polar_six=cap,registered_s=regs,t=ts,s=s,
                    previous_C=C0,C=C,factor=fac,axis_ellipse_correction=cor,axes=axes,L=L,mixture=mix,
                    polynomial_supports=np.array(POLYS),T=newT,I=newI,u=nu,adj=na,G=NG,levels=levels,left=ll,right=rr)
                break
        print('REAL_NONLINEAR_EQUAL_LENGTH_AND_BOTH_WHOLE_PRESSURES',j,json.dumps(rows),flush=True)

if __name__=='__main__':main()
