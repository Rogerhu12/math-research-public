"""Fit and observe real world-coordinate returns of the two R464 wings."""
import argparse
import hashlib
import importlib.util
import json
from pathlib import Path

import numpy as np
from scipy.interpolate import BSpline
from scipy.linalg import solve

def load():
    n='3f95_strong_waist_two_bearing_rims_family'
    s=importlib.util.spec_from_file_location(n,Path(__file__).with_name(n+'.py'))
    m=importlib.util.module_from_spec(s);s.loader.exec_module(m);return m
P=load()
def dot(a,b):return np.einsum('...i,...i->...',a,b)
def sc(x):return float(x)
class Grid:
    def __init__(self,f,level,grid,shift):
        ns,m,td=level;nr,nu,nt=grid
        self.shape=(td+1,ns-1,2*m+1,3);self.groups=[]
        ts=.5-.5*np.cos(np.pi*np.arange(nt)/(nt-1));self.time=np.polynomial.chebyshev.chebvander(1-2*ts,td)
        u=np.unique(np.r_[2*np.pi*(np.arange(nu)+shift)/nu,0.,.001,2*np.pi/3,4*np.pi/3])
        for j in range(6):
            extra=([1-P.END,.25,.38] if j==0 else [P.END,.75,.62] if j==5 else
                   [.11/.12,.108/.12] if j==1 else [.01/.12,.012/.12] if j==4 else [])
            x=np.unique(np.r_[0.,1.,(np.arange(nr)+shift)/nr,extra]);r,az=f.basis(j,x,u,ns,m)
            B=np.stack([np.einsum('xi,uk->xuik',r[d],az[o]).reshape(len(x)*len(u),-1) for d,o in P.JETS])
            geom,_,kg=f.original.geometry(j,x,u);g=geom.reshape(-1,2,2)
            wh=np.linalg.inv(np.linalg.cholesky(g))
            base=[f.six(j,x,u,t*np.pi/3).reshape(6,-1,3) for t in ts]
            self.groups.append((j,x,u,B,g,wh,kg.ravel(),base))
    def evaluate(self,c,weight=None):
        linear=weight is not None;nc=int(np.prod(c.shape[1:]));nw=c.size
        H=np.zeros((nw,nw)) if linear else None;rhs=np.zeros(nw) if linear else None
        peak=K=energy=cone=collar=0.;detmin=np.inf
        for it,tw in enumerate(self.time):
            ct=(tw@c.reshape(len(tw),-1)).reshape(-1,3)
            if linear:lH=np.zeros((nc,nc));lb=np.zeros(nc)
            for j,x,u,B,g,wh,kg,base in self.groups:
                X,V,U,A,M,D=base[it]+B@ct
                I=np.empty_like(g);I[:,0,0]=dot(V,V);I[:,0,1]=I[:,1,0]=dot(V,U);I[:,1,1]=dot(U,U)
                NN=np.cross(V,U);area=np.linalg.norm(NN,axis=-1);n=NN/area[:,None]
                R=wh@(I-g)@wh.swapaxes(-1,-2)
                errs=np.max(abs(np.linalg.eigvalsh(R)),axis=1);i=np.argmax(errs)
                if errs[i]>=peak:peak=errs[i];ps=(it,j,float(x[i//len(u)]),float(u[i%len(u)]))
                fix=np.repeat(((j==0)&(x<=1-P.END+1e-14))|((j==5)&(x>=P.END-1e-14)),len(u))
                if fix.any():collar=max(collar,np.max(errs[fix]))
                W=np.linalg.inv(np.linalg.cholesky(I));II=np.empty_like(g)
                II[:,0,0]=dot(A,n);II[:,0,1]=II[:,1,0]=dot(M,n);II[:,1,1]=dot(D,n)
                kap,vec=np.linalg.eigh(W@II@W.swapaxes(-1,-2))
                ks=np.max(abs(kap),axis=1);i=np.argmax(ks)
                if ks[i]>=K:K=ks[i];kp=(it,j,float(x[i//len(u)]),float(u[i%len(u)]))
                use=kg>1e-7
                if use.any():cone=max(cone,np.max(np.maximum(0.,np.minimum(-kap[use,0],kap[use,1]))))
                detmin=min(detmin,np.min(area**2))
                if not linear:continue
                scale=np.array([g[:,0,0],np.sqrt(g[:,0,0]*g[:,1,1]),g[:,1,1]])
                raw=np.stack([I[:,0,0]-g[:,0,0],I[:,0,1]-g[:,0,1],I[:,1,1]-g[:,1,1]])
                w=np.array([1.,np.sqrt(2.),1.])[:,None]*np.maximum(.25,np.minimum(errs+.005,2.)**.8)/scale
                def add(mat,res):
                    nonlocal lH,lb
                    mat=mat.reshape(len(res),-1);lH+=mat.T@mat;lb-=mat.T@res
                for ik,(a,b) in enumerate([(2*V,None),(U,V),(None,2*U)]):
                    mat=0.
                    if a is not None:mat=B[1,:,:,None]*(w[ik,:,None]*a)[:,None,:]
                    if b is not None:mat=mat+B[2,:,:,None]*(w[ik,:,None]*b)[:,None,:]
                    add(mat,w[ik]*raw[ik])
                for k in range(2):
                    idx=np.flatnonzero((abs(kap[:,k])>2.60)&(~fix))
                    if len(idx)==0:continue
                    val=kap[idx,k];ab=(W[idx].swapaxes(-1,-2)@vec[idx,:,k,None])[...,0]
                    a,b=ab[:,0,None],ab[:,1,None]
                    T=a*V[idx]+b*U[idx];acc=a*a*A[idx]+2*a*b*M[idx]+b*b*D[idx]
                    nn=n[idx];acc=(acc-dot(acc,nn)[:,None]*nn)/area[idx,None]
                    gs=[np.cross(U[idx],acc)-2*val[:,None]*a*T,
                        np.cross(acc,V[idx])-2*val[:,None]*b*T,a*a*nn,2*a*b*nn,b*b*nn]
                    mat=sum(B[d,idx,:,None]*grad[:,None,:] for d,grad in enumerate(gs,1))
                    add(weight*mat,weight*(val-2.60*np.sign(val)))
            if linear:H+=np.kron(np.outer(tw,tw),lH);rhs+=np.kron(tw,lb)
        report=dict(peak=sc(peak),peak_at=ps,K=sc(K),K_at=kp,indefinite_debt=sc(cone),
                    min_det=sc(detmin),retained_wings_sample_peak=sc(collar))
        return (report,H,rhs) if linear else report

def nested(c,level):
    ns,m,td=level;old=c.shape[1]+1;oldm=(c.shape[2]-1)//2
    if ns%old or oldm>m or c.shape[0]>td+1:raise ValueError('nonnested spaces')
    q=np.zeros((old+5,c.shape[0],c.shape[2],3));q[3:-3]=c.swapaxes(0,1)
    s=BSpline(np.r_[np.zeros(5),np.linspace(0,1,old+1),np.ones(5)],q,5)
    for j in range(1,ns):
        if j%(ns//old):s=s.insert_knot(j/ns)
    ans=np.zeros((td+1,ns-1,2*m+1,3));ans[:c.shape[0],:,:2*oldm+1]=s.c[3:-3].swapaxes(0,1)
    return ans

def write(out,tag,rec):
    (out/('layer-'+tag+'.json')).write_text(json.dumps(rec,indent=2)+'\n')
    print(json.dumps(rec),flush=True)

def run(o):
    f=P.Family(o.manifest);out=Path(o.out);out.mkdir(exist_ok=True,parents=True)
    prior=None
    stages=[((8,4,2),(12,31,5),(15,39,7),(19,47,9),8),
            ((16,8,4),(19,43,7),(23,53,9),(27,61,11),8)]
    for idx,(level,g1,g2,g3,steps) in enumerate(stages):
        if idx>=o.levels:break
        fit=Grid(f,level,g1,.31);other=Grid(f,level,g2,.713)
        c=np.zeros(fit.shape) if prior is None else nested(prior,level)
        accepted=0
        write(out,str(idx)+'-initial',dict(stage='initial',level=level,parent=f.physical,identity=f.identity,
                                            fit=fit.evaluate(c),independent=other.evaluate(c)))
        for step in range(steps):
            a=fit.evaluate(c);b=other.evaluate(c);em=max(a['peak'],b['peak']);km=max(a['K'],b['K']);won=False
            for curvature,ridge in ((.12,.001),(.045,.0003),(.28,.003)):
                _,H,rb=fit.evaluate(c,curvature);H.flat[::len(H)+1]+=ridge*(1+np.diag(H).copy())
                d=solve(H,rb,assume_a='pos').reshape(c.shape);del H
                for alpha in (1.,.7,.45,.3,.18,.10,.06,.03,.015,.007):
                    z=c+alpha*d;v=fit.evaluate(z)
                    if v['peak']>=em or v['K']>max(km,2.68)*1.0002 or v['min_det']<.0001:continue
                    t=other.evaluate(z)
                    if max(v['peak'],t['peak'])>=em*(1-2e-7) or t['K']>max(km,2.68)*1.0002 or t['min_det']<.0001:continue
                    c=z;accepted+=1;won=True;digest=hashlib.sha256(c.tobytes()).hexdigest()
                    dst=out/('physical-'+str(idx)+'-'+str(step)+'.npz')
                    np.savez_compressed(dst,c=c,level=level,parent=f.physical,target=f.original.metric_id,
                                        field=digest)
                    write(out,str(idx)+'-step-'+str(step),dict(stage='accepted',level=level,step=step,alpha=alpha,
                          curvature_weight=curvature,ridge=ridge,fit=v,independent=t,field=digest,
                          archive=hashlib.sha256(dst.read_bytes()).hexdigest()))
                    break
                if won:break
            if not won:break
        del fit,other
        observer=Grid(f,level,g3,.487)
        write(out,str(idx)+'-terminal',dict(stage='third-grid',level=level,accepted=accepted,
              field=hashlib.sha256(c.tobytes()).hexdigest(),independent=observer.evaluate(c),grid=g3))
        prior=c;del observer
if __name__=='__main__':
    p=argparse.ArgumentParser();p.add_argument('manifest');p.add_argument('out');p.add_argument('--levels',type=int,default=2)
    run(p.parse_args())
