"""Full Cartesian Gram and rolling fits on a registered positive-radial closed sphere."""
import json
import os
from pathlib import Path
import numpy as np
from scipy.interpolate import CubicSpline
from scipy.optimize import minimize
from scipy.spatial import cKDTree
import jax
jax.config.update('jax_enable_x64',True)
import jax.numpy as jn
import star_port_geometry as geo

TAU=geo.TAU
J=np.array([[0.,-1,0],[1.,0,0],[0,0,-1.]])
TAU_R=.997
SLOTS=5
HARM=5
SIZE=4*HARM+3*HARM+4


def field(a):return jn.stack([jn.ones_like(a),jn.cos(2*a),jn.sin(2*a),jn.cos(4*a),jn.sin(4*a)],axis=-1)
def bshape(a):return 64*a**3*(1-a)**3
def nrm(a):return jn.sqrt(jn.maximum((a*a).sum(axis=-1),1e-26))
def dot(a,b):return (a*b).sum(axis=-1)


class Grid:
    def __init__(self,L,hi,ns,nq,tt,micro,smallstep):
        self.ts=np.linspace(0,1,tt);self.q=TAU*np.arange(nq)/nq
        self.s=np.unique(np.r_[np.linspace(0,L,ns),micro,L-np.array(micro)])
        self.L=L;self.hi=hi
        self.hs,self.hq=(3.e-5,1.5e-5) if smallstep else (8.e-5,3.e-5)
        s,q=np.meshgrid(self.s,self.q,indexing='ij')
        s=s.ravel();q=q.ravel();self.n=len(s)
        st=np.array([(0,0),(1,0),(-1,0),(0,1),(0,-1),(1,1),(1,-1),(-1,1),(-1,-1)])
        ls=s[None]+st[:,0,None]*self.hs;qs=q[None]+st[:,1,None]*self.hq
        A=[];C=[];N=[];safe=[]
        for t in self.ts:
            ss=geo.features(t,ls,qs,L,hi).reshape(9,len(s),7)
            A.append(ss)
            p,n=geo.raw_cloud(t,max(48,nq),hi);C.append(p);N.append(n)
            h=geo.ref.constants(float(t),0)[1]
            safe.append([(1.0002+1.04*h)/1.52,(geo.height(t,hi)-.16)/1.2])
        self.features=jn.asarray(np.stack(A))
        self.C,self.N=map(jn.asarray,[np.stack(C),np.stack(N)])
        self.safe=jn.asarray(safe)
        self.bl=jn.asarray(CubicSpline(np.linspace(0,1,SLOTS),np.eye(SLOTS),axis=0,bc_type='natural')(self.ts))
        self.pj=jn.asarray(J)
        self.world=jax.jit(self.geometry)
        self.valgrad=jax.jit(jax.value_and_grad(self.loss))

    def positions(self,x):
        c=self.bl@x.reshape(SLOTS,SIZE)
        sigma,th,pb,gap,u,lr,inner=jn.moveaxis(self.features,-1,0)
        basis=field(th)
        # Three strict interval diffeomorphisms, each tangent to the identity to order two.
        rho=c[:,:4*HARM].reshape(len(c),4,HARM)
        rad=c[:,4*HARM:7*HARM].reshape(len(c),3,HARM)
        for i,(lo,hi) in enumerate(((0,1),(0,.62),(.38,1))):
            v=jn.clip((u-lo)/(hi-lo),0.,1.)
            a=jn.tanh(jn.einsum('tjnk,tk->tjn',basis,rad[:,i]))
            u=u+(hi-lo)*10*v**3*(1-v)**3*a*inner
        p=pb+gap*u
        v=(p-self.safe[:,0,None,None])/(self.safe[:,1]-self.safe[:,0])[:,None,None]
        v=jn.clip(v,0.,1.);auto=bshape(v)*inner
        for i,m in enumerate((2,2,4,4)):
            wav=jn.sin(m*th) if i%2==0 else jn.cos(m*th)
            th=th+.65*auto*jn.tanh(c[:,7*HARM+i,None,None])*wav/m
        s=sigma
        bern=jn.stack([(1-s)**3,3*s*(1-s)**2,3*s*s*(1-s),s**3],axis=-1)
        w=bshape(s)*1.8*jn.tanh(jn.einsum('tjnk,tjnb,tbk->tjn',basis,bern,rho))
        clock=jn.asarray(np.clip(4*self.ts,0,1))[:,None,None]
        live=(1-clock)*(jn.log(4.981)-jn.exp(-w)*(jn.log(4.981)-lr))+clock*(lr+w)
        r=jn.exp(live)/jn.sqrt(1+p*p)
        return r[:,:,:,None]*jn.stack([jn.cos(th),jn.sin(th),p],axis=-1)

    def geometry(self,x):
        p=self.positions(x)
        P,S,T=p[:,0],(p[:,1]-p[:,2])/(2*self.hs),(p[:,3]-p[:,4])/(2*self.hq)
        SS=(p[:,1]+p[:,2]-2*P)/self.hs**2;TT=(p[:,3]+p[:,4]-2*P)/self.hq**2
        ST=(p[:,5]-p[:,6]-p[:,7]+p[:,8])/(4*self.hs*self.hq)
        E,F,G=dot(S,S),dot(S,T),dot(T,T)
        cr=jn.cross(S,T);area=nrm(cr);N=cr/area[:,:,None]
        l,m,n=dot(N,SS),dot(N,ST),dot(N,TT)
        H=(G*l-2*F*m+E*n)/(2*area**2);K=(l*n-m*m)/area**2
        root=jn.sqrt(jn.maximum(H*H-K,0.)+1.e-15)
        curv=jn.stack([H-root,H+root],axis=-1)
        A,B,D=E.mean(axis=0),F.mean(axis=0),G.mean(axis=0)
        det=jn.maximum(A*D-B**2,1.e-16)
        aa=A**-.5;cc=jn.sqrt(A/det);bb=-B/A*cc
        R=jn.stack([aa**2*E-1,aa*(bb*E+cc*F),bb**2*E+2*bb*cc*F+cc**2*G-1],axis=-1)
        points=jn.concatenate([P,P@self.pj.T,self.C],axis=1)
        normals=jn.concatenate([N,N@self.pj.T,self.N],axis=1)
        return points,normals,R,curv,jn.stack([E,F,G],axis=-1),area

    def pairs(self,geom):
        P,N=map(np.asarray,geom[:2])
        ids=[];debts=[]
        for p,n in zip(P,N):
            tree=cKDTree(p);dist,idx=tree.query(np.concatenate([p-TAU_R*n,p+TAU_R*n]),k=1,workers=1)
            ids.append(idx);debts.append(float(np.maximum(TAU_R-dist,0).max()))
        return np.stack(ids).astype(np.int32),debts

    def loss(self,x,ids,kw,bw):
        P,N,R,curv,_,_=self.geometry(x)
        center=jn.concatenate([P-TAU_R*N,P+TAU_R*N],axis=1)
        other=jn.take_along_axis(P,ids[:,:,None],axis=1)
        debt=jn.maximum(TAU_R-nrm(other-center),0.)
        over=jn.maximum(abs(curv)-1/TAU_R,0.)
        # Pseudo-Huber curvature loss protects the true metric objective on steep initial jets.
        curvature=(2*(jn.sqrt(1+over**2)-1)).mean()
        metric=(R*R).mean()+.12*jn.sqrt((R**4).mean()+1.e-20)
        return metric+kw*curvature+bw*(debt*debt).mean()+1.e-8*(x*x).mean()

    def fit(self,x,nit,kw,bw):
        rec=[]
        def fun(v):
            g=self.world(jn.asarray(v));ids,ds=self.pairs(g)
            z,d=self.valgrad(jn.asarray(v),jn.asarray(ids),kw,bw)
            val=float(z);dv=np.asarray(d,dtype=float)
            rec.append([val,float(abs(np.asarray(g[2])).max()),max(ds),float(np.linalg.norm(dv))])
            if not np.isfinite(val) or not np.all(np.isfinite(dv)):raise ValueError('non-finite objective')
            return val,dv
        a=minimize(fun,x,jac=True,method='L-BFGS-B',bounds=[(-3.,3.)]*len(x),
                   options=dict(maxiter=nit,maxcor=16,maxls=18,ftol=1.e-12,gtol=2.e-8))
        return a.x,dict(iterations=int(a.nit),evaluations=int(a.nfev),message=str(a.message),trace=rec)

    def check(self,x):
        g=self.world(jn.asarray(x));P,N,R,curv,G,area=map(np.asarray,g)
        ids,ds=self.pairs(g);E,F,Q=G[0].T
        rows=abs((G-G[:1])/np.stack([E,np.sqrt(E*Q),Q],axis=-1))
        b=rows.reshape(len(self.ts),len(self.s),len(self.q),3)[:,[0,-1]]
        ns=self.n;pos=P[:,:ns];nor=N[:,:ns]
        support=abs((pos*nor).sum(axis=-1))
        return dict(rows=rows.max(axis=(0,1)).tolist(),phase=rows.max(axis=(1,2)).tolist(),
                    curvature=np.max(abs(curv),axis=(1,2)).tolist(),rolling=ds,
                    init_radius=float(np.linalg.norm(P[0],axis=-1).max()),minarea=float(area.min()),
                    maxradius=float(np.linalg.norm(P,axis=-1).max()),min_star=float(support.min()),
                    boundary=b.max(axis=(0,2,3)).tolist(),max_current=float(abs(R).max()))


def main():
    geo.calibration()
    word=os.environ['STAR_PORT']
    L,hi,kw,bw={'low_short':(4.6,False,.08,.60),'low_middle':(5.2,False,.08,.60),
                'low_metric':(5.2,False,.015,.24),'high':(5.2,True,.08,.60)}[word]
    x=np.zeros(SLOTS*SIZE);reports=[];arrays={}
    for stage,(ns,nq,tt,nit) in enumerate(((11,24,5,42),(17,40,7,68))):
        opt=Grid(L,hi,ns,nq,tt,[.015,.07],False)
        if stage==0:
            a=opt.check(x)
            print('STAR_REFERENCE',json.dumps(a,allow_nan=False),flush=True)
        x,log=opt.fit(x,nit,kw,bw)
        check=Grid(L,hi,2*ns-1,2*nq,2*tt-1,[.006,.033,.095],True)
        a=check.check(x);a.update(stage=stage,L=L,high=hi,curvature_weight=kw,rolling_weight=bw)
        print('STAR_PORT_RETURN',json.dumps(a,allow_nan=False),flush=True)
        a['solve']=log;reports.append(a);arrays['x'+str(stage)]=x.copy()
        np.savez_compressed('star_port.npz',**arrays)
        Path('star_port.json').write_text(json.dumps(reports,allow_nan=False)+'\n')
if __name__=='__main__':main()
