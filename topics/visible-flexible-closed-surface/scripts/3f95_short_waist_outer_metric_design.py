"""Design and freeze an exact angular-mean metric of a physical threefold outer waist."""
import importlib.util, argparse, json, hashlib
from pathlib import Path
import numpy as np
from scipy.sparse.linalg import LinearOperator,lsmr
from scipy.interpolate import BSpline
s=importlib.util.spec_from_file_location('outer',Path(__file__).with_name('3f95_short_waist_outer_rotating_solve.py'));A=importlib.util.module_from_spec(s);s.loader.exec_module(A)
class Active:
    def __init__(self,S):
        self.S=S;nr,na=S.nr,len(S.ks)
        a=S.bs(.5);er1=np.array([.5,np.sqrt(3)/2,0])
        L=np.outer(a,A.J.fs(np.array([0.]),S.ks,0)[0])[:,:,None]*np.array([1.,0.,0.])-np.outer(a,A.J.fs(np.array([np.pi/3]),S.ks,0)[0])[:,:,None]*er1
        self.line=self.sym(L.reshape(-1,3));self.den=np.sum(self.line**2)
    def sym(self,c):
        S=self.S;v=c.reshape(S.nr,S.nu,3);q=np.zeros_like(v);q[:,0,2]=v[:,0,2]
        for j,k in enumerate(S.ks):
            co=j+1;si=j+1+len(S.ks)
            if k%3==0:q[:,co,2]=v[:,co,2]
            else:
                sign=1 if k%3==1 else -1
                x=(v[:,co,0]+sign*v[:,si,1])/2;q[:,co,0]=x;q[:,si,1]=sign*x
        return q.reshape(c.shape)
    def proj(self,c):
        z=self.sym(c);return z-self.line*(np.sum(z*self.line)/self.den)

def install(g,c0):
    V,U=[x+b@c0 for x,b in zip(g.init[1:3],g.B[1:3])]
    nu=len(g.u);m=lambda x:np.repeat(x.reshape(-1,nu).mean(axis=1),nu)
    E=m(A.J.dot(V,V));G=m(A.J.dot(U,U));F=m(A.J.dot(V,U))
    if abs(F/np.sqrt(E*G)).max()>1e-11:raise ArithmeticError('lost reflection symmetry')
    g.l=1/np.sqrt(E);g.m=1/np.sqrt(G);g.b=E*0

def transfer(oldks,oldspan,x,S):
    old=A.Space(S.m,int(oldspan),oldks);y=x.reshape(old.nr,old.nu,3)
    if len(old.ks)>len(S.ks) or S.spans%old.spans or not np.array_equal(S.ks[:len(old.ks)],old.ks):raise ValueError('non-nested grids')
    b=BSpline(old.bs.t,np.pad(y,((3,3),(0,0),(0,0))),5)
    for k in np.unique(S.bs.t)[1:-1]:
        if np.min(abs(old.bs.t-k))>1e-12:b=b.insert_knot(k)
    z=np.zeros((S.nr,S.nu,3));idx=np.r_[0,np.arange(1,len(old.ks)+1),1+len(S.ks)+np.arange(len(old.ks))]
    z[:,idx,:]=b.c[3:-3];return z.reshape(-1,3)
def load(path,S):
    f=np.load(path);assert np.array_equal(f['roots'],S.m.bs) and float(f['eps'])==S.m.eps
    return transfer(f['ks'],f['spans'],f['c'],S)

def run():
    p=argparse.ArgumentParser();p.add_argument('--spans',type=int,default=24);p.add_argument('--degree',type=int,default=16)
    p.add_argument('--sample',type=int,default=31);p.add_argument('--angles',type=int,default=90);p.add_argument('--steps',type=int,default=12)
    p.add_argument('--warm',type=Path);p.add_argument('--freeze',type=Path);p.add_argument('--out',type=Path,required=True);o=p.parse_args()
    m=A.O.Outer();S=A.Space(m,o.spans,np.arange(1,o.degree+1));active=Active(S)
    G=A.Grid(S,o.sample,o.angles,.279);V=A.Grid(S,o.sample+11,o.angles+30,.141)
    c=np.zeros((S.nr*S.nu,3)) if not o.warm else load(o.warm,S)
    if o.freeze is None:c=active.proj(c)
    fixed=None if not o.freeze else load(o.freeze,S)
    if fixed is not None:
        assert np.max(abs(active.sym(fixed)-fixed))<2e-12
    def obs(g,c,jac=False):
        install(g,c if fixed is None else fixed);return g.evaluate(c,jac)
    start=obs(V,c);print('seed',json.dumps(start,default=float),V.compare(c),flush=True)
    o.out.mkdir(parents=True,exist_ok=True);history=[]
    for step in range(o.steps):
        tr,res,v,u,pe=obs(G,c,True);cur=obs(V,c);best=None
        nu=len(G.u);ng=len(pe);N=3*ng
        mean=lambda a:np.repeat(a.reshape(-1,nu).mean(axis=1),nu)
        e,f,q=res.T
        def T(x):
            if fixed is not None:return x
            a,b,d=x.T;ma=mean(a);md=mean(d)
            return np.stack([a-(1+2*e)*ma,b-f*(ma+md),d-(1+2*q)*md],axis=1)
        def TT(x):
            if fixed is not None:return x
            a,b,d=x.T
            return np.stack([a-mean((1+2*e)*a+f*b),b,d-mean((1+2*q)*d+f*b)],axis=1)
        for wt,reg,iters in [(24,.015,180),(90,.050,230),(7,.12,210),(2,.35,210)]:
            install(G,c if fixed is None else fixed)
            op,sw,scale=G.operator(v,u,1+wt*(pe/tr['peak'])**4,reg)
            def mv(x):
                dx=active.proj(x.reshape(c.shape)*scale[:,None]);z=op.matvec((dx/scale[:,None]).ravel())
                return np.r_[(T(z[:N].reshape(ng,3)/sw[:,None])*sw[:,None]).ravel(),z[N:]]
            def rv(y):
                a=TT(y[:N].reshape(ng,3)*sw[:,None])/sw[:,None]
                dx=op.rmatvec(np.r_[a.ravel(),y[N:]]).reshape(c.shape)/scale[:,None]
                return (active.proj(dx)*scale[:,None]).ravel()
            h=LinearOperator(op.shape,matvec=mv,rmatvec=rv,dtype=float)
            if step==0 and wt==24:
                rng=np.random.default_rng(401);x=rng.normal(size=op.shape[1]);y=rng.normal(size=op.shape[0]);assert abs(x@rv(y)-y@mv(x))<1e-8
                dg=active.proj(x.reshape(c.shape)*scale[:,None]);tt=2e-7
                ra=obs(G,c+tt*dg,True)[1];rb=obs(G,c-tt*dg,True)[1]
                install(G,c if fixed is None else fixed)
                fd=((ra-rb)/(2*tt))*sw[:,None]
                assert np.abs(fd.ravel()-mv(x)[:N]).max()<1e-7
            d=active.proj(lsmr(h,np.r_[-(sw[:,None]*res).ravel(),np.zeros(c.size)],atol=2e-9,btol=2e-9,maxiter=iters)[0].reshape(c.shape)*scale[:,None])
            for sc in (1,.7,.45,.27,.16,.1,.06,.035,.02,.01):
                y=c+sc*d;a=obs(G,y);b=obs(V,y)
                if a['peak']>=tr['peak'] or b['peak']>=cur['peak'] or max(a['K'],b['K'])>2.685:continue
                if best is None or b['peak']<best[0]['peak']:best=b,y,sc
            if best:break
        if not best:break
        r,c,alpha=best;history.append(r)
        np.savez(o.out/'field.npz',c=c,spans=o.spans,ks=S.ks,eps=m.eps,roots=m.bs)
        print('accepted',step+1,alpha,json.dumps(r,default=float),flush=True)
    np.savez(o.out/'field.npz',c=c,spans=o.spans,ks=S.ks,eps=m.eps,roots=m.bs)
    result=dict(field=hashlib.sha256(c.tobytes()).hexdigest(),target='new design' if fixed is None else hashlib.sha256(np.load(o.freeze)['c'].tobytes()).hexdigest(),
                start=start,final=obs(V,c),comparison=V.compare(c),steps=history)
    (o.out/'actual.json').write_text(json.dumps(result,default=float));print('final',json.dumps({k:v for k,v in result.items() if k!='steps'},default=float),flush=True)
if __name__=='__main__':run()
