"""Held waist phase refinement on two actual meridian arcs with clamped spline six-jets."""
import argparse, hashlib, importlib.util, json
from pathlib import Path
import numpy as np
from scipy.interpolate import BSpline
from scipy.sparse import csr_matrix, vstack, kron, coo_matrix
from scipy.sparse.linalg import LinearOperator, lsmr

def mod(n):
    sp=importlib.util.spec_from_file_location(n,Path(__file__).with_name(n+'.py'))
    m=importlib.util.module_from_spec(sp);sp.loader.exec_module(m);return m
M=mod('3f95_short_waist_held_phase_positions');H=M.H
def dot(x,y):return np.einsum('ij,ij->i',x,y)
def vec(a,v):return a[:,None]*v
def fs(u,ks,b):
    args=u[:,None]*ks+b*np.pi/2
    return np.column_stack([np.full(len(u),float(b==0)),np.cos(args)*ks**b,np.sin(args)*ks**b])
class Space:
    def __init__(self,model,arc,spans,ks):
        self.arc=arc;self.m=model;self.spans=spans;self.ks=np.array(ks)
        nodes=np.r_[np.zeros(5),np.linspace(0,1,spans+1),np.ones(5)]
        n=len(nodes)-6;self.bs=BSpline(nodes,np.eye(n)[:,3:-3],5)
        self.nr=n-6;self.nu=2*len(ks)+1
    def factors(self,j,t):
        arc=self.arc;s=arc.length(j,t);sp=arc.speed(j,t);h=1e-5
        spp=(arc.speed(j,t+h)-arc.speed(j,t-h))/(2*h)
        if j in (0,5):
            si=0;L=arc.edges[1]+arc.edges[-1]-arc.edges[5]
            x=(s+arc.edges[-1]-arc.edges[5])/L if j==0 else (s-arc.edges[5])/L
        elif j in (2,3):
            si=1;L=arc.edges[4]-arc.edges[2];x=(s-arc.edges[2])/L
        else:
            return [csr_matrix((len(t),2*self.nr)) for k in range(3)]
        rr=self.bs(x);rs=self.bs(x,1)/L;rss=self.bs(x,2)/L**2
        out=[]
        for a in (rr,vec(sp,rs),vec(sp**2,rss)+vec(spp,rs)):
            q=np.zeros((len(t),2*self.nr));q[:,si*self.nr:(si+1)*self.nr]=a
            out.append(csr_matrix(q))
        return out
class Grid:
    def __init__(self,S,phase,eps,ns,nu,off,fine=False):
        self.S=S;self.phase=phase
        ang=np.pi*(1-phase);h=1.4e-5
        u=2*np.pi*(np.arange(nu)+off)/nu
        self.B=[];self.init=[];self.g=[];self.labels=[]
        for j in range(6):
            nj=max(4,ns//5) if j in (1,4) else ns
            t=(np.arange(nj)+off)/nj
            uu=u
            if fine and j==1:
                # Explicit local sampling of both positive-area grips and of the volume marker.
                u0=np.pi/6
                uu=np.unique(np.r_[u,*[a+np.linspace(-.058,.058,35) for a in [u0,np.pi+u0,0]]])
                t=np.unique(np.r_[t,np.linspace(.05,.95,17)])
            def pos(t,u):
                x,y=S.m.chart(j,t,u,0,0);_,s=S.m.chart(j,t,u,0,np.pi/2)
                return x,x+eps*y,x+eps*(np.cos(ang)*y+np.sin(ang)*s)
            cen,ep,P=pos(t,uu)
            sp,sp0,Sp=pos(t+h,uu);sm,sm0,Sm=pos(t-h,uu)
            ap,ap0,Ap=pos(t,uu+h);am,am0,Am=pos(t,uu-h)
            tv=(sp-sm)/(2*h);tu=(ap-am)/(2*h)
            yv=((sp0-sp)-(sm0-sm))/(2*h);yu=((ap0-ap)-(am0-am))/(2*h)
            d=lambda v,w:np.einsum('...i,...i->...',v,w)
            self.g.append([d(tv,tv)+d(yv,yv),d(tv,tu)+d(yv,yu),d(tu,tu)+d(yu,yu)])
            B=(pos(t+h,uu+h)[2]-pos(t+h,uu-h)[2]-pos(t-h,uu+h)[2]+pos(t-h,uu-h)[2])/(4*h*h)
            self.init.append([P,(Sp-Sm)/(2*h),(Ap-Am)/(2*h),(Sp+Sm-2*P)/h**2,B,(Ap+Am-2*P)/h**2])
            rt=S.factors(j,t);ub=[csr_matrix(fs(uu,S.ks,b)) for b in range(3)]
            self.B.append([kron(rt[a],ub[b],format='csr') for a,b in [(0,0),(1,0),(0,1),(2,0),(1,1),(0,2)]])
            tt,vv=np.meshgrid(t,uu,indexing='ij');self.labels+=list(zip(np.full(tt.size,j),tt.ravel(),vv.ravel()))
        self.B=[vstack(z,format='csr') for z in zip(*self.B,strict=True)]
        self.init=[np.concatenate([x.reshape(-1,3) for x in z]) for z in zip(*self.init,strict=True)]
        E,F,G=[np.concatenate([v.ravel() for v in z]) for z in zip(*self.g,strict=True)]
        self.l=1/np.sqrt(E);self.m=1/np.sqrt(G-F*F/E);self.b=-self.m*F/E
    def evaluate(self,c,details=False):
        P,V,U,A,B,D=[z+q@c for z,q in zip(self.init,self.B,strict=True)]
        v=vec(self.l,V);u=vec(self.b,V)+vec(self.m,U)
        e=(dot(v,v)-1)/2;f=dot(v,u)/np.sqrt(2);g=(dot(u,u)-1)/2
        peak=abs(e+g)+np.hypot(e-g,np.sqrt(2)*f)
        N=np.cross(V,U);sn=np.linalg.norm(N,axis=-1);N/=sn[:,None]
        E=dot(V,V);F=dot(V,U);p=1/np.sqrt(E);q=-F*p/sn;r=1/(sn*p)
        h0=dot(N,A);h1=dot(N,B);h2=dot(N,D)
        a=p*p*h0;b=p*(q*h0+r*h1);d=q*q*h0+2*q*r*h1+r*r*h2
        K=(abs(a+d)+np.hypot(a-d,2*b))/2
        im=int(peak.argmax());ik=int(K.argmax())
        result=dict(peak=float(peak[im]),K=float(K[ik]),at=self.labels[im],K_at=self.labels[ik],rmax=float(np.linalg.norm(P,axis=-1).max()))
        if not details:return result
        return result,np.stack([e,f,g],axis=1),v,u,peak
    def operator(self,v,u,weight,reg):
        _,s,t,*_=self.B
        sw=np.sqrt(weight/np.mean(weight));n=len(v);d=s.shape[1];rt=np.sqrt(2.)
        # Diagonal preconditioner from the real sampled physical basis derivatives.
        st2=s.multiply(self.l[:,None]).power(2)
        ut=t.multiply(self.m[:,None])+s.multiply(self.b[:,None])
        coef=np.sqrt(np.asarray((st2+ut.power(2)).sum(axis=0)).ravel()+reg**2)
        scale=1/np.maximum(coef,1e-9)
        def mv(x):
            C=x.reshape(d,3)*scale[:,None];ds=s@C;dt=t@C
            dv=vec(self.l,ds);du=vec(self.b,ds)+vec(self.m,dt)
            val=np.stack([dot(dv,v),(dot(dv,u)+dot(du,v))/rt,dot(du,u)],axis=1)
            return np.r_[(sw[:,None]*val).ravel(),(reg*C).ravel()]
        def adj(y):
            a,b,c=(y[:3*n].reshape(-1,3)*sw[:,None]).T
            dv=vec(a,v)+vec(b/rt,u);du=vec(b/rt,v)+vec(c,u)
            grad=s.T@(vec(self.l,dv)+vec(self.b,du))+t.T@vec(self.m,du)
            return ((grad+reg*y[3*n:].reshape(d,3))*scale[:,None]).ravel()
        op=LinearOperator((3*(n+d),3*d),matvec=mv,rmatvec=adj,dtype=float)
        return op,sw,scale

def main():
    p=argparse.ArgumentParser();p.add_argument('--spans',type=int,default=14)
    p.add_argument('--modes',type=int,nargs='+',default=[1,2,3,4,5,6,7,8,11,12,13])
    p.add_argument('--phase',type=float,default=.5);p.add_argument('--eps',type=float,default=.0025)
    p.add_argument('--steps',type=int,default=8);p.add_argument('--sample',type=int,default=24)
    p.add_argument('--angles',type=int,default=73);p.add_argument('--wall',type=float,default=2.685)
    p.add_argument('--out',type=Path,required=True);o=p.parse_args()
    f=H.Model(.045,.12,4);S=Space(f,M.Arc(f),o.spans,o.modes)
    g=Grid(S,o.phase,o.eps,o.sample,o.angles,.39)
    w=Grid(S,o.phase,o.eps,o.sample+7,o.angles+14,.173,True)
    c=np.zeros((2*S.nr*S.nu,3));o.out.mkdir(parents=True,exist_ok=True)
    base=w.evaluate(c);print('seed',json.dumps(base,default=float),flush=True)
    hist=[]
    for step in range(o.steps):
        tr,res,v,u,peak=g.evaluate(c,True);cur=w.evaluate(c);best=None
        for W,reg in [(20,.025),(75,.12),(8,.3),(30,.60)]:
            op,sw,scale=g.operator(v,u,1+W*(peak/tr['peak'])**4,reg)
            if step==0 and W==20:
                rng=np.random.default_rng(53);a=rng.normal(size=op.shape[1]);b=rng.normal(size=op.shape[0])
                assert abs(op.matvec(a)@b-a@op.rmatvec(b))<1e-8
            d=lsmr(op,np.r_[-(sw[:,None]*res).ravel(),np.zeros(c.size)],atol=1e-8,btol=1e-8,maxiter=120)[0].reshape(c.shape)*scale[:,None]
            for alpha in (1,.7,.4,.2,.1,.05,.025,.0125):
                y=c+alpha*d;a=g.evaluate(y);b=w.evaluate(y)
                if max(a['K'],b['K'])>o.wall or a['peak']>=tr['peak'] or b['peak']>=cur['peak']:continue
                if best is None or b['peak']<best[0]['peak']:best=b,y,(alpha,W,reg)
            if best:break
        if best is None:break
        b,c,parm=best;hist.append(b)
        print('actual',step+1,parm,json.dumps(b,default=float),flush=True)
    np.savez(o.out/'field.npz',c=c,spans=o.spans,ks=S.ks,phase=o.phase,eps=o.eps,roots=f.bs)
    result=dict(phase=o.phase,eps=o.eps,roots=f.bs,seed=base,steps=hist,final=w.evaluate(c),coeff=hashlib.sha256(c.tobytes()).hexdigest())
    (o.out/'actual.json').write_text(json.dumps(result,default=float))
if __name__=='__main__':main()
