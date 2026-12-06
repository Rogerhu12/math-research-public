"""Nonlinear S4 correction from a genuine full-meridian Jacobi input.

Actual Cartesian metric and curvature; exchanged normal-chord sample
constraints. Every finite result is a design trial, not a reach/isometry proof.
The independent selected meridian is read from an executable input definition.
"""
from __future__ import annotations
import argparse,importlib.util,json,os
os.environ.setdefault('OPENBLAS_NUM_THREADS','1')
import numpy as np
from scipy.optimize import least_squares
from larger_torus_s4_protected import Protected
from torus_mode import Mode2,tighten

class NormalChord(Protected):
    def __init__(self,*args,mark_s=np.pi/2,**kwargs):
        super().__init__(*args,**kwargs)
        self.mark_s=mark_s;self.pairs=np.empty((0,2),dtype=int)
        self.gauge_target=1.;self.minimum_area=.05
    def markrows(self):
        r=np.zeros(len(self.modes));zp=r.copy();zm=r.copy()
        for i,(c,n,j) in enumerate(self.modes):
            odd=(j%2==1) if c<2 else (j%2==0)
            sf=np.sin(n*self.mark_s) if odd else np.cos(n*self.mark_s)
            if c==0:r[i]=sf*(1-(-1)**j)
            if c==2:zp[i]=sf*(1+(-1)**j);zm[i]=sf*(1-(-1)**j)
        return r,zp,zm
    def assess(self,x):
        out=super().assess(x)
        for key in ['offsetSamples','gap','gapD','gauge']:out.pop(key,None)
        return out
    def exchange(self,x,limit=1600):
        P=(self.B@x).T;S,Q,_=self.parts(x)
        nu=-np.cross(S.T,Q.T);nu/=np.maximum(np.linalg.norm(nu,axis=1),1e-30)[:,None]
        norms=np.sum(P*P,axis=1);count=len(P)
        candidates=[];scores=[];row_best=[];maximum=-1e20
        for first in range(0,count,192):
            last=min(first+192,count);Pc=P[first:last];nc=nu[first:last]
            d2=norms[first:last,None]+norms[None,:]-2*Pc@P.T
            proj=nc@P.T-np.sum(nc*Pc,axis=1)[:,None]
            score=2*self.offset*np.abs(proj)/np.maximum(d2,1e-20)-1
            score[d2<1e-14]=-1e20
            maximum=max(maximum,float(score.max()))
            take=min(limit,score.size)
            ids=np.argpartition(score.ravel(),-take)[-take:]
            row,col=np.unravel_index(ids,score.shape)
            candidates.append(np.c_[row+first,col]);scores.append(score.ravel()[ids])
            row_best.append(np.c_[np.arange(first,last),np.argmax(score,axis=1)])
        cand=np.concatenate(candidates);val=np.concatenate(scores)
        keep=np.argpartition(val,-min(limit,len(val)))[-min(limit,len(val)):]
        self.pairs=np.unique(np.r_[cand[keep],np.concatenate(row_best)],axis=0)
        return dict(maxSampleChordViolation=maximum,pairCount=len(self.pairs),
                    sampledNormalChordRadius=float(self.offset/(1+maximum)))
    def residual(self,x,gap,anchor,lam):
        z=super().residual(x,gap,anchor,lam)
        z[3*self.size]=20*(self.gauge[0]@x-self.gauge_target)
        return z
    def targets(self,x):
        _,_,gram=self.parts(x)
        means=[a.reshape(self.shape).mean(axis=1) for a in gram]
        self.scaleE=np.repeat(means[0],len(self.q))
        self.scaleG=np.repeat(means[2],len(self.q))
        self.scaleF=np.sqrt(self.scaleE*self.scaleG)
        self.weights=self.scaleE,self.scaleF,self.scaleG
        self.gauge_target=float(self.gauge[0]@x)
        self.minimum_area=float(.35*np.min(np.sqrt(gram[0]*gram[2]-gram[1]**2)))
    def geometry(self,x,jac=False):
        P=self.B@x;S,Q,gram=self.parts(x);E,F,G=gram
        V=np.cross(S.T,Q.T).T;area=np.linalg.norm(V,axis=0);nu=-V/np.maximum(area,1e-30)
        SS=self.Bss@x;SQ=self.Bsq@x;QQ=self.Bqq@x
        L=np.sum(nu*SS,axis=0);M=np.sum(nu*SQ,axis=0);N=np.sum(nu*QQ,axis=0)
        dnu=None
        if jac:
            dV=(np.cross(self.Bs.transpose(1,2,0),Q.T[:,None,:])+np.cross(S.T[:,None,:],self.Bq.transpose(1,2,0))).transpose(2,0,1)
            nu_dV=np.einsum('cp,cpj->pj',nu,dV)
            dnu=-(dV-nu[:,:,None]*nu_dV[None,:,:])/np.maximum(area,1e-30)[None,:,None]
            dE=2*np.einsum('cp,cpj->pj',S,self.Bs);dF=np.einsum('cp,cpj->pj',S,self.Bq)+np.einsum('cp,cpj->pj',Q,self.Bs);dG=2*np.einsum('cp,cpj->pj',Q,self.Bq)
            dL=np.einsum('cp,cpj->pj',SS,dnu)+np.einsum('cp,cpj->pj',nu,self.Bss)
            dM=np.einsum('cp,cpj->pj',SQ,dnu)+np.einsum('cp,cpj->pj',nu,self.Bsq)
            dN=np.einsum('cp,cpj->pj',QQ,dnu)+np.einsum('cp,cpj->pj',nu,self.Bqq)
        values=[];ders=[]
        def penalty(v,dv=None):
            values.append(self.geometry_weight*np.maximum(v,0))
            if jac:ders.append(self.geometry_weight*np.where((v>0)[:,None],dv,0))
        for pm in [-1,1]:
            A=(self.Cbound*E+pm*L)/self.scaleE;B=(self.Cbound*F+pm*M)/self.scaleF;C=(self.Cbound*G+pm*N)/self.scaleG
            diff=(A-C)/2;hyp=np.sqrt(diff*diff+B*B+1e-20);low=(A+C)/2-hyp
            dl=None
            if jac:
                dA=(self.Cbound*dE+pm*dL)/self.scaleE[:,None];dB=(self.Cbound*dF+pm*dM)/self.scaleF[:,None];dC=(self.Cbound*dG+pm*dN)/self.scaleG[:,None]
                dl=((dA+dC)/2-(diff[:,None]*(dA-dC)/2+B[:,None]*dB)/hyp[:,None])/(-self.Cbound)
            penalty(-low/self.Cbound,dl)
        penalty((self.minimum_area-area)/self.minimum_area,nu_dV/self.minimum_area if jac else None)
        pr=np.sum(P*P,axis=0);dp=2*np.einsum('cp,cpj->pj',P,self.B) if jac else None
        penalty(pr/self.ball**2-1,dp/self.ball**2 if jac else None)
        r,zp,zm=self.markrows();rv=r@x
        for zz in [zp,zm]:
            z=zz@x;v=np.array([1-(rv*rv+z*z)/(self.mark_floor**2)])
            dv=(-2*(rv*r+z*zz)/(self.mark_floor**2))[None,:] if jac else None
            penalty(v,dv)
        if len(self.pairs):
            i,j=self.pairs.T
            d=(P[:,j]-P[:,i]).T
            dsq=np.sum(d*d,axis=1)
            dot=np.sum(nu[:,i].T*d,axis=1)
            ratio=2*self.offset*np.abs(dot)/np.maximum(dsq,1e-20)
            derivative=None
            if jac:
                dd=(self.B[:,j,:]-self.B[:,i,:]).transpose(1,0,2)
                dnormal=dnu[:,i,:].transpose(1,0,2)
                dz=np.einsum('pc,pcn->pn',d,dnormal)+np.einsum('pc,pcn->pn',nu[:,i].T,dd)
                dd2=2*np.einsum('pc,pcn->pn',d,dd)
                derivative=2*self.offset*(np.sign(dot)[:,None]*dz/dsq[:,None]-np.abs(dot)[:,None]*dd2/dsq[:,None]**2)
            penalty(ratio-1,derivative)
        return np.concatenate(ders if jac else values)

def initial(m,v,mu):
    mode=Mode2(v)
    s=2*np.pi*np.arange(max(1024,16*m.ns))/max(1024,16*m.ns)
    k=np.arange(1,len(v))
    rad=1+np.cos(s[:,None]*k)@v[:-1];height=v[-1]*np.sin(s)
    scale=m.ball/np.max(np.hypot(rad,height))
    U,W=mode.fields(s)
    x=np.zeros(len(m.modes))
    for i,(c,n,j) in enumerate(m.modes):
        if j==0:
            if c==0:x[i]=scale*(1 if n==0 else (v[n-1] if n<len(v) else 0))
            if c==2 and n==1:x[i]=scale*v[-1]
        if j==1:
            sf=np.sin(n*s) if c<2 else np.cos(n*s)
            field=(U if c==0 else -U/2) if c<2 else W
            x[i]=scale*mu*np.mean(sf*field)/np.mean(sf*sf)
    return x,dict(scale=scale,jacobiResidual=mode.residual().tolist(),
                  infinitesimalTwoMarkGain=float(2*scale*np.max(np.hypot(U,W))))

def main():
    p=argparse.ArgumentParser()
    p.add_argument('input',help='Python mathematical input exposing COEFFICIENTS')
    p.add_argument('--ns',type=int,default=48);p.add_argument('--nq',type=int,default=3)
    p.add_argument('--amplitude',type=float,default=.005);p.add_argument('--mark-floor',type=float)
    p.add_argument('--passes',type=int,default=2);p.add_argument('--max',type=int,default=200)
    p.add_argument('--out',required=True);p.add_argument('--load');p.add_argument('--check-jac',action='store_true')
    p.add_argument('--regularization',type=float,default=1e-6)
    a=p.parse_args()
    spec=importlib.util.spec_from_file_location('selected_meridian',a.input)
    inp=importlib.util.module_from_spec(spec);spec.loader.exec_module(inp)
    v=np.array(inp.parameters() if hasattr(inp,'parameters') else inp.COEFFICIENTS,dtype=float)
    mode=Mode2(v);ss=np.linspace(0,np.pi,2049);U,W=mode.fields(ss)
    mark_s=float(ss[np.argmax(U*U+np.minimum((v[-1]*np.sin(ss)/a.amplitude)**2,W*W))])
    m=NormalChord(a.ns,a.nq,2,mark_s=mark_s);m.geometry_weight=30
    x,identity=initial(m,v,a.amplitude);m.targets(x)
    if a.load:
        prior=np.load(a.load)
        for key,value in zip(prior['modes'],prior['x']):
            if tuple(key) in m.index:x[m.index[tuple(key)]]=value
    m.mark_floor=a.mark_floor or .98*m.assess(x)['fourOrbitLower']
    anchor=x.copy();pairs=m.exchange(x)
    print(json.dumps(dict(input=identity,mark_s=mark_s,mark_floor=m.mark_floor,
          initial=m.assess(x),pairScreen=pairs)),flush=True)
    if a.check_jac:
        rng=np.random.default_rng(137);x+=rng.normal(size=len(x))*1e-7
        direction=rng.normal(size=len(x));direction/=np.linalg.norm(direction)
        h=1e-7;fd=(m.residual(x+h*direction,0,anchor,a.regularization)-m.residual(x-h*direction,0,anchor,a.regularization))/(2*h)
        pred=m.jac(x,0,anchor,a.regularization)@direction
        print(json.dumps(dict(jacobianRelativeError=float(np.linalg.norm(fd-pred)/np.linalg.norm(fd)),
                         jacobianMaxError=float(np.max(abs(fd-pred))))),flush=True);return
    for outer in range(a.passes):
        count=[0]
        def callback(intermediate_result):
            count[0]+=1
            if count[0]%20==0:
                print(json.dumps(dict(passIndex=outer,iteration=count[0],cost=float(intermediate_result.cost))),flush=True)
                np.savez_compressed(a.out,x=intermediate_result.x,modes=m.modes,v=v,mark_s=mark_s)
        sol=least_squares(m.residual,x,jac=m.jac,args=(0,anchor,a.regularization),
             x_scale='jac',max_nfev=a.max,ftol=2e-12,xtol=2e-12,gtol=1e-10,callback=callback)
        x=sol.x;pairs=m.exchange(x)
        np.savez_compressed(a.out,x=x,modes=m.modes,v=v,mark_s=mark_s)
        print(json.dumps(dict(passIndex=outer,cost=float(sol.cost),optimality=float(sol.optimality),
           evaluations=sol.nfev,grid=m.assess(x),pairScreen=pairs)),flush=True)
    del m
    fine=NormalChord(a.ns,a.nq,3,mark_s=mark_s)
    # Diagnostic only; it does not select a different reference metric.
    print(json.dumps(dict(fine=fine.assess(x),finePairScreen=fine.exchange(x,800))),flush=True)
if __name__=='__main__':main()
