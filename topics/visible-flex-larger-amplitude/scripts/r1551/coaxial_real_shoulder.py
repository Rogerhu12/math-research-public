"""Real annular embeddings on exact untilted, strongly anisotropic spindle data.
Both open boundaries and each Cartesian second jet are built in, including
the non-polynomial angular dependence of the complete positive upper disk.
"""
import json
from pathlib import Path
import numpy as np
from numpy.polynomial import Polynomial as P
from numpy.polynomial.legendre import leggauss
from scipy.optimize import least_squares
from spindle_true_mixed_cauchy import stepjet
from spindle_low_p import directions

nodes,weights=leggauss(36);D=5/3;b=5/16;e=np.arcsin(3/5);H=2.16;BS=7/16;BL=7/16;OFF=1/64
Zseat=BS*(1+np.pi/40)
def dq(a,o):
    z=np.fft.rfft(a,axis=1);k=1j*np.arange(z.shape[1]);v=(k**o).reshape((1,-1)+(1,)*(a.ndim-2))
    return np.fft.irfft(z*v,n=a.shape[1],axis=1)
def dot(a,b):
    return (a*b).sum(-1)
def jet(u,lo,hi):
    v=np.array([stepjet(t) for t in ((u-lo)/(hi-lo))]);return v*np.array([1.,1/(hi-lo),1/(hi-lo)**2])
def mul(a,b):
    return np.column_stack((a[:,0]*b[:,0],a[:,1]*b[:,0]+a[:,0]*b[:,1],a[:,2]*b[:,0]+2*a[:,1]*b[:,1]+a[:,0]*b[:,2]))
def poly(a,u):
    return np.stack([a.deriv(k)(u) for k in range(3)],axis=-1)
def cap(l,q):
    sl=np.sin(l);cl=np.cos(l);co=np.cos(q);si=np.sin(q)
    y=-sl*co;sm=np.sqrt(1-y*y);v=np.sqrt(1-b*b*y*y);phi=np.arctan2(sl*si,cl+0*q)/b
    vs=np.arcsin(np.clip(-y,-1,1));h=vs*(np.sqrt(1-b*b*np.sin(vs[...,None]*(nodes+1)/2)**2)@(weights/2))
    cp=np.cos(phi);sp=np.sin(phi);X=np.stack([D*h,D*b*sm*sp,H+D*b*(sm*cp-1)],axis=-1)
    G=np.stack([v,b*y*sp,b*y*cp],axis=-1);C=np.stack([0*y,cp,-sp],axis=-1)
    su=cl*co/sm;cu=si/sm;U=su[...,None]*G+cu[...,None]*C;T=-cu[...,None]*G+su[...,None]*C;N=np.cross(U,T)
    k1=b*sm/(D*v);k2=v/(D*b*sm);l0=-(k1*su**2+k2*cu**2)
    return X,U,l0[...,None]*N,N
def chain(Pb,c1,c2):
    a,x,xx=Pb
    return [a,x*c1,xx*c1*c1+x*c2]
def blend(A,B,g):
    d=[b-a for a,b in zip(A,B)];v,v1,v2=[g[:,i,None,None] for i in range(3)]
    return [A[0]+v*d[0],A[1]+v*d[1]+v1*d[0],A[2]+v*d[2]+2*v1*d[1]+v2*d[0]]
class Actual:
    def __init__(self,R,Tau,length,n,Q,L,K):
        self.R=R;self.tau=Tau;self.length=length
        u=self.u=np.linspace(0,1,n);q=self.q=2*np.pi*np.arange(Q)/Q
        er=np.stack([np.cos(q),np.sin(q),q*0],axis=-1);et=np.stack([-np.sin(q),np.cos(q),q*0],axis=-1);ez=np.tile([0.,0.,1.],(Q,1))
        a=cap(e,q);x0,ux,ax=a[:3];x1=R*er+[0.,0.,Zseat]
        v=P([0,1]);w=1-v;h0=1-10*v**3+15*v**4-6*v**5;h1=v-6*v**3+8*v**4-3*v**5;h2=(v**2-3*v**3+3*v**4-v**5)/2
        A=[np.zeros((n,Q,3)) for _ in range(3)]
        for p,y in [(h0,x0),(h1,length*ux),(h2,length**2*ax),(h0(w),x1),(-h1(w),length*er)]:
            for j in range(3):A[j]+=p.deriv(j)(u)[:,None,None]*y
        # Only the actual open polar continuation near the inner boundary
        # is used; remote evaluations are clipped outside its cutoff support.
        ac=cap((e+np.minimum(u,.041)*length/D)[:,None],q)
        left=[ac[0],length*ac[1],length**2*ac[2]]
        gc=jet(u,.012,.04);A=blend(left,A,gc)
        right=[x1[None]+((u-1)*length)[:,None,None]*er[None],np.broadcast_to(length*er,A[1].shape),np.zeros_like(A[2])]
        A=blend(A,right,jet(u,.958,.99))
        self.base=[A[0],A[1],dq(A[0],1),A[2],dq(A[1],1),dq(A[0],2)]
        win=mul(jet(u,.012,.08),jet(1-u,.012,.08)*[1,-1,1])
        self.keys=[]
        basis=[[] for _ in range(6)]
        for i in range(L):
            pol=np.polynomial.Legendre.basis(i).convert(kind=P)(2*v-1)*(4*v*w)**3
            bb=mul(poly(pol,u),win)
            for mode in range(K+1):
                for kind,angular in [('r',np.cos(2*mode*q)[:,None]*er),('z',np.cos(2*mode*q)[:,None]*ez)]+([('t',np.sin(2*mode*q)[:,None]*et)] if mode else []):
                    self.keys.append((i,mode,kind))
                    A0=bb[:,0,None,None]*angular;A1=bb[:,1,None,None]*angular
                    for buf,val in zip(basis,[A0,A1,dq(A0,1),bb[:,2,None,None]*angular,dq(A1,1),dq(A0,2)]):buf.append(val)
        self.B=[np.moveaxis(np.array(x),0,-1).copy() for x in basis]
        self.last=None;self.wc=.17
    def calc(self,c,mode='val'):
        if self.last is not None and np.array_equal(self.last,c) and mode in self.saved:return self.saved[mode]
        X,U,V,S,M,T=[a+f@c for a,f in zip(self.base,self.B)]
        Bx,Bu,Bv,Bs,Bm,Bt=self.B
        E=dot(U,U);F=dot(U,V);G=dot(V,V);E0=E.mean(1)[:,None];G0=G.mean(1)[:,None];sc=np.sqrt(E0*G0)
        Z=np.cross(U,V);area=np.linalg.norm(Z,axis=-1);N=Z/np.maximum(area[...,None],1e-12)
        I=dot(N,S);J=dot(N,M);K=dot(N,T);dd=np.maximum(area**2,1e-14)
        H0=(I*G+K*E-2*J*F)/(2*dd);cur=abs(H0)+np.sqrt(np.maximum(0,H0**2-(I*K-J*J)/dd))
        if mode=='audit':
            dirs=directions(48);d2=0.;wr=self.R+BS*(1+np.pi/40);lo=-BL*(1+np.pi/20)
            hard=cap(np.linspace(0,e,49)[:,None],self.q)[0]
            Zs=np.r_[X.reshape(-1,3),hard.reshape(-1,3)]
            for a in np.array_split(dirs,24):
                xy=np.hypot(a[:,0],a[:,1]);z=a[:,2]
                def sup(xy,z,a):
                    fixed=np.where(z>=0,self.R*xy+BS+BS*np.pi/40*(xy+z),(wr-BL)*xy+BL+BL*np.pi/20*(-z)+OFF*xy)
                    return np.maximum(np.max(Zs@a.T,axis=0),fixed)
                # fixed part is an upper support envelope; finite directions
                # and finite moving samples do not give a proved whole width.
                d2=max(d2,float(np.max(sup(xy,z,a)+sup(xy,-z,-a))))
            seam=max(np.max(abs(X[0]-self.base[0][0])),np.max(abs(X[-1]-self.base[0][-1])),
                     np.max(abs(U[[0,-1]]-self.base[1][[0,-1]])),np.max(abs(S[[0,-1]]-self.base[3][[0,-1]])))
            return dict(E=float(np.max(abs(E/E0-1))),F=float(np.max(abs(F/sc))),G=float(np.max(abs(G/G0-1))),
                rms=float(np.sqrt(np.mean((E/E0-1)**2+2*(F/sc)**2+(G/G0-1)**2))),C=float(cur.max()),
                areaMin=float(np.min(area)/self.length),Dmixed=d2,minZ=float(X[...,2].min()),maxZ=float(X[...,2].max()),
                seam=float(seam),proper=float(np.trapezoid(np.sqrt(E0[:,0]),self.u)),minRad=float(np.sqrt(G0.min())))
        dE=2*np.einsum('nqc,nqcp->nqp',U,Bu);dG=2*np.einsum('nqc,nqcp->nqp',V,Bv)
        dF=np.einsum('nqc,nqcp->nqp',V,Bu)+np.einsum('nqc,nqcp->nqp',U,Bv)
        dE0=dE.mean(1)[:,None];dG0=dG.mean(1)[:,None]
        vals=[E/E0-1,F/sc,G/G0-1];jac=[(dE-E[:,:,None]*dE0/E0[:,:,None])/E0[:,:,None],
            (dF-.5*F[:,:,None]*(dE0/E0[:,:,None]+dG0/G0[:,:,None]))/sc[:,:,None],
            (dG-G[:,:,None]*dG0/G0[:,:,None])/G0[:,:,None]]
        capC=.98/self.tau
        for phi in np.pi*np.arange(6)/6:
            a=np.cos(phi)/self.length;b=np.sin(phi)/self.R
            W=a*a*S+2*a*b*M+b*b*T;f=a*a*I+2*a*b*J+b*b*K
            metric=a*a*E+2*a*b*F+b*b*G;guard=abs(f)/np.maximum(metric,1e-10)-capC
            active=guard>0
            vals.append(self.wc*np.maximum(0,guard))
            out=np.zeros(dE.shape)
            if np.any(active):
                Vq=V[active];Uq=U[active];Wq=W[active]-f[active,None]*N[active]
                dc1=np.cross(Vq,Wq)/area[active,None];dc2=np.cross(Wq,Uq)/area[active,None]
                df=np.einsum('nc,ncp->np',dc1,Bu[active])+np.einsum('nc,ncp->np',dc2,Bv[active])+np.einsum('nc,ncp->np',N[active],(a*a*Bs[active]+2*a*b*Bm[active]+b*b*Bt[active]))
                dm=(a*a*dE[active]+2*a*b*dF[active]+b*b*dG[active]);mv=metric[active,None]
                out[active]=self.wc*(np.sign(f[active,None])*df-abs(f[active,None])*dm/mv)/mv
            jac.append(out)
        reg=.025*np.array([(1+i/3+k/2) for i,k,kind in self.keys])
        out=np.concatenate([v.ravel() for v in vals]+[reg*c])
        grad=np.concatenate([a.reshape(-1,len(c)) for a in jac]+[np.diag(reg)])
        self.last=c.copy();self.saved={'val':out,'jac':grad}
        return self.saved[mode]
def main():
    rows=[]
    for R,D0,Ls in [(1.,3.78,1.60),(1.20,3.89,1.65),(1.35,4.02,1.78),(1.48,4.14,1.95)]:
        prev={}
        for n,Q,L,K,bud in [(26,28,4,3,24),(38,36,6,4,29)]:
            m=Actual(R,D0/10,Ls,n,Q,L,K);start=np.array([prev.get(k,0.) for k in m.keys]);m.wc=.16
            z=least_squares(m.calc,start,jac=lambda c:m.calc(c,'jac'),max_nfev=bud,bounds=(-1.55,1.55),ftol=1e-9,xtol=1e-9,gtol=1e-9)
            prev=dict(zip(m.keys,z.x));fine=Actual(R,D0/10,Ls,97,92,L,K)
            a=dict(R=R,Dstar=D0,n=n,Q=Q,L=L,K=K,nvar=len(m.keys),budget=bud,nfev=int(z.nfev),
                   training=m.calc(z.x,'audit'),zero=fine.calc(np.zeros(len(z.x)),'audit'),fine=fine.calc(z.x,'audit'))
            rows.append(dict(a,controls=z.x.tolist()));print('COAXIAL_REAL_SHOULDER '+json.dumps(a),flush=True)
    Path('full_coaxial_real_shoulders.json').write_text(json.dumps(rows))
if __name__=='__main__':main()
