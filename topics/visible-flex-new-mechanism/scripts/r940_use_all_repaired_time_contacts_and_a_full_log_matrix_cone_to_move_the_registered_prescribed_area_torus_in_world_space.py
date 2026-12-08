"""Continue the actual 105-phase geometry repair using a new relative-matrix cone and the original contact labels."""
from pathlib import Path
import json
import math
import time
import numpy as np
from scipy import sparse
import clarabel
import r940_repair_the_forty_four_joint_torus_steps_with_true_initial_directional_compression_and_continuous_phase_scales_under_all_three_tensor_components as fix
joint=fix.joint
base=fix.base
R=.949060
DMAX=9.49064
GEOM_EPS=8.e-6
N=joint.N


def unit(a):
    return a/np.maximum(1e-25,np.linalg.norm(a,axis=-1,keepdims=True))


def blend(time,table,h):
    j=max(0,min(len(time)-2,np.searchsorted(time,h,side='right')-1))
    r=float((h-time[j])/(time[j+1]-time[j]))
    return (1-r)*table[j]+r*table[j+1]


class Changed:
    def __init__(self):
        self.base=fix.Repaired()
        z=np.load(next(Path('actual-physical-repair').rglob('physical-focal-and-diameter-repair-of-all-44-accepted-knots.npz')))
        d=json.loads(next(Path('actual-physical-repair').rglob('actual-diameter-focal-remote-macro-and-entire-metric-after-real-time-scaling.json')).read_text())
        if d['result']['phases']!=105 or not np.array_equal(z['source_world'],self.base.C):
            raise ArithmeticError('different repaired parent')
        self.base.a=float(z['initial_a']);self.base.eta=float(z['initial_eta']);self.base.axis=z['axis']
        self.base.clock_sc=z['real_scale_time'];self.base.log_sc=z['real_log_scale']
        self.hist=d['held_geometry'];self.t0=np.asarray(d['time'])
        candidate=np.sort(np.r_[self.base.ts,np.linspace(self.t0[0],self.t0[-1],13)])
        self.clock=candidate[np.r_[True,np.diff(candidate)>1e-11]]
        self.M=np.zeros((len(self.clock),N,2));self.cent=[];self.matrices=[];self.wdir=[];self.weight=[];self.rings=[]
        ps=fix.pts(57,35,.418,.13);B=self.base.metric(ps)
        eig=lambda z:abs(np.log(np.linalg.eigvalsh(z@z.swapaxes(1,2)))).max(1)
        for h in self.clock:
            W=self.base.registered(h,ps)
            score=eig(B@W[:,1:3]);ii=[]
            for k in range(6):
                j=score.argmax();ii.append(j);dp=(ps-ps[j]+.5)%1-.5
                score*=1-np.exp(-((dp[:,0]/.085)**2+(dp[:,1]/.12)**2))
            ww=W[ii];fr=unit(ww[:,1]);nn=unit(np.cross(ww[:,1],ww[:,2]));ff=np.cross(nn,fr)
            I=np.broadcast_to(np.eye(3),(len(ii),3,3))
            def dy(a,b):return a[:,:,None]*b[:,None,:]
            self.cent.append(ww[:,0]);self.matrices.append(np.stack([I,dy(fr,fr)-dy(ff,ff),dy(fr,ff)+dy(ff,fr)],axis=1))
            j=int(np.argmin(abs(self.t0-h)));raw=self.base.raw(h,np.asarray([self.hist[j]['local_label']]))
            self.wdir.append(unit(np.cross(raw[:,1],raw[:,2]))[0]);self.rings.append(raw[0,0])
        self.cent=np.asarray(self.cent);self.matrices=np.asarray(self.matrices);self.rings=np.asarray(self.rings);self.wdir=np.asarray(self.wdir)
        self.sym=self.base.loc.sym;self.nd=3*len(ii)+2+6;self.C=np.zeros((len(self.clock),self.nd))
    def basis(self,W,h):
        p=W[:,0];T=W[:,1:3];ii,jj=[0,0,1],[0,1,1]
        for c,modes in zip(blend(self.clock,self.cent,h),blend(self.clock,self.matrices,h)):
            y=p-c;w2=.82**2;e=np.exp(-np.sum(y*y,axis=1)/(2*w2))
            yT=np.einsum('pd,pid->pi',y,T);dl=-yT/w2
            gh=dl[:,ii]*dl[:,jj]-(np.einsum('pid,pid->pi',T[:,ii],T[:,jj])+np.einsum('pd,pid->pi',y,W[:,3:]))/w2
            for M in modes:
                v=y@M.T;tw=T@M.T;out=np.empty_like(W);out[:,0]=v
                out[:,1:3]=tw+dl[:,:,None]*v[:,None]
                out[:,3:]=W[:,3:]@M.T+dl[:,ii,None]*tw[:,jj]+dl[:,jj,None]*tw[:,ii]+gh[:,:,None]*v[:,None]
                yield out*e[:,None,None]
        c=blend(self.clock,self.rings,h);n=unit(blend(self.clock,self.wdir,h));y=p-c
        Py=y-(y@n)[:,None]*n
        for width in (.31,.72):
            inv=1/width**2;f=(Py*Py).sum(1)/2;e=np.exp(-inv*(y*y).sum(1)/2)
            df=Py-inv*f[:,None]*y;gr=np.einsum('pd,pid->pi',df,T)
            uv=inv*np.einsum('pd,pid->pi',y,T);pt=np.einsum('pd,pid->pi',Py,T);tt=np.einsum('pid,pid->pi',T[:,ii],T[:,jj]);nt=T@n
            sec=tt-nt[:,ii]*nt[:,jj]-pt[:,ii]*uv[:,jj]-pt[:,jj]*uv[:,ii]+f[:,None]*(uv[:,ii]*uv[:,jj]-inv*tt)
            sec+=np.einsum('pd,pid->pi',df,W[:,3:]);a=np.column_stack([f,gr,sec])*e[:,None]
            yield a[:,:,None]*n
        for m in self.sym:yield W@m.T
    def transform(self,W,h,w,der=False):
        Y=W.copy()
        if not der and not w.any():return Y
        cols=[]
        for ci,col in zip(w,self.basis(W,h)):
            if ci:Y+=ci*col
            if der:cols.append(col)
        return (Y,np.stack(cols,axis=-1)) if der else Y
    def raw(self,h,p):
        return self.transform(self.base.raw(h,p),h,blend(self.clock,self.C,h))
    def eval(self,h,p,M,w,B=None,der=False):
        if B is None:B=joint.net(p)
        q=(p+B[:,0]@M)%1;J=np.eye(2)+B[:,1:3]@M;W=self.base.registered(h,q)
        if der:Y,V=self.transform(W,h,w,True)
        else:Y=self.transform(W,h,w)
        return (J,Y,V) if der else J@Y[:,1:3]
    def mark(self):
        out=[]
        for k in (0,-1):
            p=self.base.ms;h=self.clock[k];q=(p+joint.net(p)[:,0]@self.M[k])%1
            out.append(self.transform(self.base.registered(h,q),h,self.C[k])[:,0])
        return base.macro(out,self.base.weights)


def primitive(m,h,p,M,w,L,B,der):
    def values(t):
        vals,Q=np.linalg.eigh(t@t.swapaxes(1,2));lg=np.log(vals)
        return vals,Q,lg
    if not der:
        t=L@m.eval(h,p,M,w,B);v,Q,l=values(t)
        return [float(abs(l).max()),float(abs(v-1).max()),float((l*l).mean())]
    J,Y,V=m.eval(h,p,M,w,B,True);lj=L@J;t=lj@Y[:,1:3];v,Q,lv=values(t)
    def one(a,b):
        u=Q[:,:,a];x=np.einsum('pi,pid->pd',Q[:,:,b],t)
        l=np.einsum('pi,pij->pj',u,L);j=np.einsum('pi,pij->pj',u,lj)
        dt=np.einsum('pi,pij->pj',l,B[:,1:3]);dx=np.einsum('pid,pd->pi',Y[:,1:3],x)
        dd=np.einsum('pi,pijd,pd->pj',j,Y[:,[3,4,4,5]].reshape(-1,2,2,3),x,optimize=True)
        dm=dt[:,:,None]*dx[:,None,:]+B[:,0,:,None]*dd[:,None,:]
        dw=np.einsum('pi,pidk,pd->pk',j,V[:,1:3],x,optimize=True)
        return np.column_stack([dm.reshape(len(p),-1),dw])
    a=2*one(0,0)/v[:,:1];b=2*one(1,1)/v[:,1:]
    gap=v[:,1]-v[:,0];ex=np.divide(np.log1p(gap/v[:,0]),gap,out=1/v[:,0],where=gap>1e-13)
    off=(one(0,1)+one(1,0))*ex[:,None]
    W=np.stack([(a+b)/2,(a-b)/2,off],axis=1)
    return lv,W


def geomvals(Y,ki,Q):
    T=Y[...,1:3,:];B=np.linalg.inv(np.linalg.cholesky(T@T.swapaxes(-1,-2)));n=unit(np.cross(T[...,0,:],T[...,1,:]))
    hy=np.einsum('...id,...d->...i',Y[...,3:,:],n)[...,[0,1,1,2]].reshape(B.shape)
    k=np.linalg.eigvalsh(B@hy@B.swapaxes(-1,-2))
    vals=[1-R*k[0,1],1+R*k[0,0]]
    if ki is not None:
        d=Y[1,0]-Y[2,0];dl=d@d
        vals.extend([1-2*R*abs(d@n[i])/dl for i in (1,2)])
        vals.append(1-(2*R*abs(d@(n[1]+n[2]))+R**2*np.sum((n[1]-n[2])**2))/dl)
    if Q:vals.append(DMAX-np.linalg.norm(Y[-1,0]-Y[-2,0]))
    return np.asarray(vals)


def make_guards(m,k):
    guards=[]
    left=m.clock[max(0,k-1)];right=m.clock[min(k+1,len(m.clock)-1)]
    for i in np.flatnonzero((m.t0>=left-1e-13)&(m.t0<=right+1e-13)):
        h=m.t0[i];q=m.hist[i];lg=[q['local_label']];pr=q['pair']
        if pr is not None:lg.extend(pr[0])
        if i==0:lg.extend(q['diameter_pair'])
        raw=m.base.raw(h,np.asarray(lg));W,V=m.transform(raw,h,blend(m.clock,m.C,h),True)
        wd=blend(m.clock,np.eye(len(m.clock))[:,k],h)
        if wd<1e-12:continue
        vals=geomvals(W,pr,i==0);eps=2e-6;V*=wd
        grad=np.stack([(geomvals(W+eps*y,pr,i==0)-geomvals(W-eps*y,pr,i==0))/(2*eps) for y in np.moveaxis(V,-1,0)],axis=1)
        guards.append((vals,grad,W,V,pr,i==0))
    return guards


def matrix_step(m,k,p,gs):
    h=m.clock[k];B=joint.net(p);L=m.base.metric(p);M=m.M[k];w=m.C[k]
    actual=primitive(m,h,p,M,w,L,B,False)
    yy=m.eval(h,p,M,w,B);ev=np.linalg.eigvalsh((L@yy)@(L@yy).swapaxes(1,2))
    rank=abs(np.log(ev)).max(1);labels=np.unique(np.r_[np.argsort(rank)[-155:],np.argsort(np.linalg.norm(np.log(ev),axis=1))[-83:],np.arange(0,len(p),max(1,len(p)//45))])
    lv,gr=primitive(m,h,p[labels],M,w,L[labels],B[labels],True)
    nv=2*N+m.nd;rhs=[];mat=[];cones=[]
    for l,g in zip(lv,gr):
        md,dd=(l[0]+l[1])/2,(l[0]-l[1])/2
        for sg in (-1,1):
            # tau+sg*(mean log + Dmean log), d(log)+Ddelta, Doff must belong to the Lorentz cone.
            rr=np.c_[-np.stack([sg*g[0],g[1],g[2]]),[-1.,0.,0.]]
            mat.extend(rr);rhs.extend([sg*md,dd,0.]);cones.append(clarabel.SecondOrderConeT(3))
    for val,D,*_ in gs:
        for z,row in zip(val,D):
            mat.append(np.r_[np.zeros(2*N),-row,0.]);rhs.append(z-GEOM_EPS)
    nr=len(rhs)-3*len(cones);cones.append(clarabel.NonnegativeConeT(nr))
    box=np.r_[np.full(2*N,.0023),np.full(m.nd,.0008),1.]
    I=sparse.eye(nv+1,format='csc');AA=sparse.vstack([sparse.csc_matrix(np.asarray(mat)),I,-I],format='csc')
    cones.append(clarabel.NonnegativeConeT(2*len(box)));rhs=np.r_[rhs,box,box[:-1],0.]
    Rg=sparse.diags(np.r_[np.full(2*N,2.),np.full(m.nd,6.),1e-7],format='csc')
    cfg=clarabel.DefaultSettings();cfg.verbose=False;cfg.max_iter=95
    sol=clarabel.DefaultSolver(Rg,np.r_[np.zeros(nv),1.],AA,rhs,cones,cfg).solve()
    if str(sol.status) not in ('Solved','AlmostSolved'):return actual,None
    return actual,np.asarray(sol.x[:-1])


def audit(m):
    q=fix.pts(103,51,.531,.187);p=fix.pts(111,61,.377,.831);B=joint.net(p);L=m.base.metric(p)
    ts=np.unique(np.r_[m.t0,m.clock,np.linspace(m.clock[0],m.clock[-1],57)])
    g=[];geom=[]
    for i,h in enumerate(ts):
        g.append(primitive(m,h,p,blend(m.clock,m.M,h),blend(m.clock,m.C,h),L,B,False))
        geom.append(fix.facts(m,h,q,i==0))
    a=np.asarray(g);D=geom[0]['diameter']
    return dict(D=D,focal=min(v['focal'] for v in geom),remote=min(v['remote'] for v in geom),macro=m.mark(),
                log=float(a[:,0].max()),rel=float(a[:,1].max()),rms=float(np.sqrt(a[:,2].mean())),phases=len(ts)),[g,geom,ts.tolist()]


def derivative_check(m):
    h=m.clock[len(m.clock)//2];p=fix.pts(5,3,.33,.76);B=joint.net(p);L=m.base.metric(p)
    M=0*m.M[0];w=0*m.C[0];lv,W=primitive(m,h,p,M,w,L,B,True)
    T=L@m.eval(h,p,M,w,B);v,Q=np.linalg.eigh(T@T.swapaxes(1,2))
    rng=np.random.default_rng(830719);dm=rng.normal(size=M.shape)*.008;dw=rng.normal(size=w.shape)*.004
    truth=W@np.r_[dm.ravel(),dw]
    def logmat(a):
        T=L@m.eval(h,p,M+a*dm,w+a*dw,B);v,U=np.linalg.eigh(T@T.swapaxes(1,2))
        A=(U*np.log(v)[:,None,:])@U.swapaxes(1,2);G=Q.swapaxes(1,2)@A@Q
        return np.stack([(G[:,0,0]+G[:,1,1])/2,(G[:,0,0]-G[:,1,1])/2,G[:,0,1]],axis=1)
    e=2e-5;err=float(np.max(abs((logmat(e)-logmat(-e))/(2*e)-truth)))
    if err>2e-5:raise ArithmeticError(('complete two-state logarithm derivative mismatch',err))
    return err


def main():
    tic=time.monotonic();m=Changed();p=fix.pts(61,35,.07,.65);check=fix.pts(83,47,.399,.161);B=joint.net(check);L=m.base.metric(check)
    before=m.mark();rows=[];fd=derivative_check(m)
    av=fix.pts(111,61,.377,.831);ab=joint.net(av);al=m.base.metric(av)
    pre=np.asarray([primitive(m,h,av,m.M[0],m.C[0],al,ab,False) for h in np.unique(np.r_[m.t0,m.clock,np.linspace(m.clock[0],m.clock[-1],57)])])
    parent_metric=[float(pre[:,0].max()),float(pre[:,1].max()),float(np.sqrt(pre[:,2].mean()))]
    for k in range(len(m.clock)):
        h=m.clock[k];M,w=m.M[k].copy(),m.C[k].copy();gs=make_guards(m,k)
        old,dir=matrix_step(m,k,p,gs);held=primitive(m,h,check,M,w,L,B,False)
        if dir is None:continue
        dm=dir[:2*N].reshape(N,2);dw=dir[2*N:];ok=False
        for ww in (dw,0*dw):
            for alpha in (1.,.5,.25,.125,.0625,.03125):
                if joint.netbound(M+alpha*dm)>.62:continue
                if any(geomvals(Y+alpha*np.einsum('pijk,k->pij',V,ww),kk,ini).min()<GEOM_EPS/2 for val,G,Y,V,kk,ini in gs):continue
                q=primitive(m,h,check,M+alpha*dm,w+alpha*ww,L,B,False)
                if q[0]>held[0]-1e-5:continue
                m.M[k]=M+alpha*dm;m.C[k]=w+alpha*ww
                if m.mark()-.3*DMAX<.012:
                    m.M[k]=M;m.C[k]=w;continue
                rows.append([k,alpha,bool(ww.any()),held,q]);ok=True;break
            if ok:break
        print('NEW GUARD LOEWNER KNOT',k,h,ok,flush=True)
    rawM=m.M.copy();rawC=m.C.copy();runs=[];chosen=None
    for scale in (1.,.5,.25,.125,0.):
        m.C=scale*rawC;v,all0=audit(m);runs.append([scale,v]);print('INDEPENDENT CONTACT AND ALL TENSOR',scale,v,flush=True)
        if v['focal']>=R and v['remote']>=R and v['D']<=DMAX and v['macro']-.3*v['D']>.01:
            chosen=(scale,v,all0);break
    if chosen is None:chosen=(scale,v,all0)
    sc,v,all0=chosen;v.update(new_material_steps=len(rows),new_world_steps=sum(int(a[2]) for a in rows),world_factor=sc,
             macro_before=before,log_derivative_check=fd,parent_on_same_held_grid=parent_metric,finite_geometry_pass=bool(v['focal']>=R and v['remote']>=R and v['D']<=DMAX),seconds=time.monotonic()-tic)
    np.savez_compressed('complete-guarded-matrix-cone-world-and-material-field.npz',time=m.clock,new_net=rawM,new_world=m.C,centers=m.cent,matrices=m.matrices,normal=m.wdir,focal_centers=m.rings,parent=48104077023)
    Path('complete-guarded-real-torus-metric-continuation.json').write_text(json.dumps(dict(summary=v,accepted=rows,all_trials=runs,independent=all0)))
    print('RESULT '+json.dumps(v,separators=(',',':')),flush=True)
if __name__=='__main__':main()
