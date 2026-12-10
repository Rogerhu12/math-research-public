"""Exact-rim static disk and annular physical shape projection.

Every sweep performs the local rectangular polar decomposition and then the
global least-squares reconstruction of actual positions. Only its last true
position is carried to the next stage. Each annular trial asks for one metric
given by its angular mean, including the mixed entry.
"""
import numpy as np
from scipy.interpolate import BSpline
from scipy.linalg import cho_factor,cho_solve
from scipy.special import ellipeinc
from scipy.integrate import cumulative_simpson
from pathlib import Path
import json
import full_turn_disk as D
from variable_core_world import World,install,Physical,G

def axes(q):
    return np.stack((np.cos(q),np.sin(q),0*q),axis=-1)
def annulus(s,q,rc):
    e=np.arccos(.8); b=5/16; d=5/3; L=2.0
    s=np.asarray(s)[:,None]; q=np.asarray(q)[None,:]
    def cap(t):
        cc=D.cut2((t.ravel()-.07)/.24)[0].reshape(t.shape)
        return (1-cc)*t+cc*.16
    l=e+cap(s)*L/d
    y=-np.sin(l)*np.cos(q);v=np.sqrt(1-y*y)
    phi=np.arctan2(np.sin(l)*np.sin(q),np.cos(l))
    u=np.stack([d*ellipeinc(-np.arcsin(y),b*b),d*b*v*np.sin(phi/b),
                2.16+d*b*(v*np.cos(phi/b)-1)],axis=-1)
    o=axes(q)*(rc-L*cap(1-s))[:,:,None]+np.array([0.,0.,(7/16)*(1+np.pi/40)])
    a=D.cut2((s.ravel()-.045)/.91)[0][:,None,None]
    return (1-a)*u+a*o
def basejet(f,s,q):
    # Five-point centered reads of the smooth physical germs, across both ends.
    h=2e-5
    v=f(s,q);xp=f(s+h,q);xm=f(s-h,q);xpp=f(s+2*h,q);xmm=f(s-2*h,q)
    ds=(xm*-8+xp*8-xpp+xmm)/(12*h)
    ss=(-xmm+16*xm-30*v+16*xp-xpp)/(12*h*h)
    return np.stack([v,ds,D.qdiff(v,1),ss,D.qdiff(ds,1),D.qdiff(v,2)])
def regular_powers(r,degree,n,extent,harm,ann):
    rr=np.asarray(r);x=rr/extent
    if not ann:x=x*x
    knots=np.r_[[0.]*degree,np.linspace(0.,1.,n-degree+1),[1.]*degree]
    spline=BSpline(knots,np.eye(n),degree,extrapolate=False)
    x=np.clip(x,0.,1.);p=spline(x);p1=spline(x,1);p2=spline(x,2)
    if ann:
        y1=np.full_like(x,1/extent);y2=0.
        pref=np.ones_like(x);f1=0*x;f2=0*x
        a,a1,a2=D.cut2((rr-.025)/.09)
        a1=a1/.09;a2=a2/.09**2
        b,b1,b2=D.cut2((.975-rr)/.09)
        b1=-b1/.09;b2=b2/.09**2
        mask=a*b;m1=a1*b+a*b1;m2=a2*b+2*a1*b1+a*b2
    else:
        y1=2*rr/extent**2;y2=2/extent**2
        pref=(rr/extent)**harm
        f1=harm*(rr/extent)**max(0,harm-1)/extent
        f2=harm*(harm-1)*(rr/extent)**max(0,harm-2)/extent**2
        a,a1,a2=D.cut2((rr-1.14)/.20)
        mask=1-a;m1=-a1/.20;m2=-a2/.20**2
    def col(a):return np.asarray(a)[:,None]
    dr=col(y1)*p1;dd=col(y1**2)*p2+y2*p1
    a=p*col(pref);b=dr*col(pref)+p*col(f1)
    c=dd*col(pref)+2*dr*col(f1)+p*col(f2)
    return a*col(mask),b*col(mask)+a*col(m1),c*col(mask)+2*b*col(m1)+a*col(m2)
class Basis:
    def __init__(self,r,m,n,ext,ann,scale1,scale2,reg):
        self.h,self.d,self.dd=regular_powers(r,4,n,ext,m,ann)
        self.m=m;w=np.maximum(1e-8,np.gradient(r))
        if not ann:w*=np.maximum(r,.025)
        self.sw=np.sqrt(w)[:,None];self.r=r
        self.dot=np.vstack((self.sw*self.d/scale1[:,None],self.sw*self.h*m/scale2[:,None]))
        B=np.vstack((self.sw*self.dd/scale1[:,None]**2,
            self.sw*self.d*m/(scale1*scale2)[:,None],
            self.sw*self.h*m*m/scale2[:,None]**2))
        norms=np.maximum(1e-8,np.linalg.norm(self.dot,axis=0))
        self.bending=B;self.reg=reg
        self.lhs=cho_factor(self.dot.T@self.dot+reg**2*(B.T@B)+np.diag(1e-10*norms**2+1e-15))
    def solve(self,ds,dq,hess=None):
        # Complex Fourier coefficient: derivative in q is i*m.
        z=np.vstack([ds*self.sw,(-1j*dq)*self.sw])
        rhs=self.dot.T@z
        if hess is not None:
            h11,h12,h22=hess
            rhs+=self.reg**2*(self.bending.T@np.vstack([h11*self.sw,-1j*h12*self.sw,-h22*self.sw]))
        return cho_solve(self.lhs,rhs)
def extend(c,m,n,dim):
    a=np.zeros((m+1,n,dim),complex)
    if c is not None:a[:min(len(a),len(c))]=c[:min(len(a),len(c))]
    return a
def custom_polar(S,det_positive):
    # Stack of planar or spatial two-frames. eigh acts on symmetric 2x2 matrices.
    a,Sv,bt=np.linalg.svd(S,full_matrices=False)
    if det_positive:
        neg=np.linalg.det(a@bt)<0
        a[:,:,:,-1]*=np.where(neg,-1.,1.)[:,:,None]
    return a@bt
def sqr(g):
    v,u=np.linalg.eigh(g);v=np.maximum(v,2e-7)
    sq=(u*np.sqrt(v)[...,None,:])@np.swapaxes(u,-2,-1)
    inv=(u*(1/np.sqrt(v))[...,None,:])@np.swapaxes(u,-2,-1)
    return sq,inv
class Sheet:
    def __init__(self,r,q,X,ref,ann,metric,n,m,reg):
        self.r,self.q,self.X,self.X0=r,q,X,X.copy()
        self.ann=ann;self.metric=metric;self.capC=2.47;self.tau=0.;self.n=n;self.m=m;self.mode=np.arange(m+1)
        self.s1,self.s2=ref;self.d=3 if ann else 2
        self.b=[Basis(r,k,n,(1. if ann else 1.54),ann,self.s1,self.s2,reg) for k in self.mode]
        self.phase=np.exp(1j*q[None,:]*self.mode[:,None]);self.C0=extend(None,m,n,self.d)
    def world(self,co):
        x=self.X0.copy()
        for k,j in enumerate(self.b):
            A=j.h@co[k];B=j.d@co[k];C=j.dd@co[k];z=self.phase[k,None,:,None]
            def val(v):return np.real(v[:,None,:]*z)
            jets=(A,B,1j*k*A,C,1j*k*B,-k*k*A)
            for i,h in enumerate(jets):x[i,:,:,:self.d]+=val(h)
        return x
    def metric_data(self,x):
        U=x[1]/self.s1[:,None,None];V=x[2]/self.s2[:,None,None];D1=np.stack((U,V),axis=-1)
        G0=np.swapaxes(D1,-2,-1)@D1
        g=self.metric if self.metric is not None else G0.mean(1,keepdims=True)
        sq,iv=sqr(g);D2=D1@iv;G1=np.swapaxes(D2,-2,-1)@D2-np.eye(2)
        res=np.max(abs(np.linalg.eigvalsh(G1)),axis=-1)
        return D1,g,res
    def project(self,co):
        x=self.world(co);D1,g,_=self.metric_data(x)
        if self.ann:
            g=g.copy();g[:,:,1,1]=np.maximum(g[:,:,1,1],(self.tau/self.s2[:,None])**2)
        if self.d==2:
            v=D1[:,:,2,:]
            gp=g-v[..., :,None]*v[...,None,:]
        else:gp=g
        sq,iv=sqr(gp)
        Z=custom_polar(D1[:,:,:self.d,:]@iv,self.d==2)@sq
        ds=Z[:,:,:,0]-self.X0[1,:,:,:self.d]/self.s1[:,None,None]
        dq=Z[:,:,:,1]-self.X0[2,:,:,:self.d]/self.s2[:,None,None]
        fs=np.fft.fft(ds,axis=1)/len(self.q);fq=np.fft.fft(dq,axis=1)/len(self.q)
        hess=None
        if self.d==3:
            norm=np.cross(D1[:,:,:,0],D1[:,:,:,1]);ar=np.linalg.norm(norm,axis=-1)
            norm=norm/np.maximum(ar,1e-12)[:,:,None]
            scales=[self.s1**2,self.s1*self.s2,self.s2**2]
            h=[x[k]/z[:,None,None] for k,z in zip((3,4,5),scales)]
            l,mm,n=[np.sum(a*norm,axis=-1) for a in h]
            II=np.stack((np.stack((l,mm),-1),np.stack((mm,n),-1)),-2)
            actual=np.swapaxes(D1,-2,-1)@D1
            aa,ii=sqr(actual);sv,ev=np.linalg.eigh(ii@II@ii)
            Ctar=self.capC
            desired=aa@((ev*np.clip(sv,-Ctar,Ctar)[...,None,:])@np.swapaxes(ev,-2,-1))@aa
            dn=desired-II
            keys=[dn[:,:,0,0],dn[:,:,0,1],dn[:,:,1,1]]
            hess=[np.fft.fft(data+inc[:,:,None]*norm-self.X0[k]/scale[:,None,None],axis=1)/len(self.q)
                  for data,inc,k,scale in zip(h,keys,(3,4,5),scales)]
        return np.stack([(1 if j.m==0 else 2)*j.solve(fs[:,j.m,:],fq[:,j.m,:],
              None if hess is None else [f[:,j.m,:] for f in hess]) for j in self.b])
    def audit(self,c,hw=False):
        x=self.world(c);D1,g,ee=self.metric_data(x)
        u,v=x[1],x[2];E=np.sum(u*u,axis=-1);F=np.sum(u*v,axis=-1);Q=np.sum(v*v,axis=-1)
        nn=np.cross(u,v);a=np.linalg.norm(nn,axis=-1);N=nn/np.maximum(1e-15,a)[:,:,None]
        l,m,n=[np.sum(N*x[j],axis=-1) for j in (3,4,5)]
        h=(l*Q+n*E-2*m*F)/(2*np.maximum(a*a,1e-22))
        kg=(l*n-m*m)/np.maximum(a*a,1e-22);peak=abs(h)+np.sqrt(np.maximum(0,h*h-kg))
        active=(self.r>.0000001)
        wh=np.unravel_index(np.argmax(ee[active]),ee[active].shape)
        ret=dict(G=float(ee[active].max()),Grms=float(np.sqrt(np.mean(ee[active]**2))),
          C=float(peak[active].max()),minArea=float((a[active]/(self.s1*self.s2)[active,None]).min()),
          at=[float(self.r[active][wh[0]]),float(self.q[wh[1]])])
        if not self.ann:
            ret['minProjectedOrientation']=float((nn[active,:,2]/(self.s1*self.s2)[active,None]).min())
        if hw and not self.ann:
            # For the regular pole, the horizontal projection is an affine map
            # to first order. Height has zero differential at the pole. Form
            # the actual radial Hessian in the tangent metric of that chart.
            q=self.q;u=x[1,0,:,:2];J0=np.c_[2*np.mean(u*np.cos(q)[:,None],axis=0),2*np.mean(u*np.sin(q)[:,None],axis=0)]
            zz=x[3,0,:,2];a0=zz.mean();h2=2*np.mean(zz*np.exp(-2j*q))
            P=np.array([[a0+h2.real,-h2.imag],[-h2.imag,a0-h2.real]])
            g0=J0.T@J0;_,gi=sqr(g0)
            cp=float(np.max(abs(np.linalg.eigvalsh(gi@P@gi))));ep=float(np.max(abs(np.linalg.eigvalsh(g0-np.eye(2)))))
            if np.linalg.det(J0)<=0:ret['badPoleOrientation']=True
            ret['poleG']=ep;ret['poleC']=cp;ret['G']=max(ret['G'],ep);ret['C']=max(ret['C'],cp)
            ret.update(D.hardware(x[0],self.r,q,ret['C']))
        return ret
def fixed_back(rc,m=48):
    from scipy.integrate import quad
    q=2*np.pi*np.arange(m)/m;er=axes(q);ez=np.array([0.,0.,1.])
    ee=np.array([np.cos(.625),np.sin(.625),0.])
    bs=bl=7/16;off=1/64;dep=bs*(1+np.pi/40);w=rc+dep;rb=w-bl*(1+np.pi/20)
    X=[];NN=[]
    for v in np.linspace(0,np.pi/2,25):
        co=np.cos(v);si=np.sin(v)
        def ints(eta):
            if v==0:return 0.,0.
            return [quad(lambda t:g(t)*(1+eta/np.sqrt(np.sin(2*t))),0.,v,epsabs=1e-10)[0] for g in [np.cos,np.sin]]
        cs,ss=ints(.05);cl,sl=ints(.1)
        X.append((rc+bs*cs)*er+(dep-bs*ss)*ez);NN.append(si*er+co*ez)
        n=co*er-si*ez
        X.append((w-bl*sl)*er-bl*cl*ez+off*(si*si*ee+2*si*(n@ee)[:,None]*(-ez-si*n)))
        NN.append(n)
    for r in np.linspace(0.,rb,9):
        X.append(off*ee+r*er-bl*(1+np.pi/20)*ez);NN.append(-np.tile(ez,(m,1)))
    return np.concatenate(X),np.concatenate(NN)
def closed_diagnostic(rc,sheet,xyz):
    from scipy.spatial import cKDTree,ConvexHull
    from scipy.spatial.distance import pdist
    d=5/3;b=5/16;e=np.arccos(.8);H=2.16;q=np.linspace(0,2*np.pi,48,endpoint=False)[None,:]
    l=np.linspace(0,e,20)[:,None];y=-np.sin(l)*np.cos(q);sm=np.sqrt(1-y*y);ph=np.arctan2(np.sin(l)*np.sin(q),np.cos(l))/b
    vv=np.sqrt(1-b*b*y*y)
    cap=np.stack([d*ellipeinc(-np.arcsin(y),b*b),d*b*sm*np.sin(ph),H+d*b*(sm*np.cos(ph)-1)],axis=-1)
    cn=np.stack([-b*y,vv*np.sin(ph),vv*np.cos(ph)],axis=-1)
    ix=np.r_[np.arange(0,len(sheet.r),5),len(sheet.r)-1];ix=np.unique(ix)
    K=xyz[:,ix,::3,:];X=K[0].reshape(-1,3);N=np.cross(K[1],K[2]).reshape(-1,3)
    N/=np.maximum(1e-13,np.linalg.norm(N,axis=1))[:,None]
    top=np.r_[cap.reshape(-1,3),X];tn=np.r_[cn.reshape(-1,3),N];fix,fn=fixed_back(rc)
    all0=np.r_[top,fix];diam=float(pdist(all0[ConvexHull(all0).vertices]).max())
    def price(A,an,B):
        tree=cKDTree(B);dd,idx=tree.query(A,k=min(16,len(B)))
        v=B[idx]-A[:,None,:];dp=np.abs(np.sum(v*an[:,None,:],axis=2))
        return float(np.min(np.divide(dd*dd,2*dp,out=np.full_like(dp,1e10),where=(dd>.00003)&(dp>1e-12))))
    intr=price(top,tn,top);back=price(fix,fn,fix);cr=1e10
    for h in np.linspace(0,2*np.pi,17)[:-1]:
        ca,sa=np.cos(h),np.sin(h);rot=np.array([[ca,-sa,0],[sa,ca,0],[0,0,1]])
        tt=top@rot.T;tN=tn@rot.T
        cr=min(cr,price(tt,tN,fix),price(fix,fn,tt))
    return dict(initialWholePairDiameterSample=diam,fivePointLower=.88529745,
           curvatureTimesSampledDiameter=float(diam*sheet.audit_cache_curv),
           upperPairRadiusDiagnostic=intr,backPairRadiusDiagnostic=back,
           sixteenPhaseCrossPairRadiusDiagnostic=cr,
           upperPoints=len(top),fixedPoints=len(fix))
def setup_disk(args,nr,nq,m,n,reg):
    case,p,r0,c=args; w=World(p,r0,nr,nq);r,q=w.r,w.q
    f,ds,dq,ss,sq,qq=.025*w.raw
    ev=np.exp(f);a=ev-f;hess=ev-1;u=w.B@c
    z=np.expm1(f)-f*f/2+u[0]+w.height[:,None]
    zr=a*ds+u[1]+w.w[:,None];zq=a*dq+u[2];zr[0]=0;zq[0]=0
    zrr=a*ss+hess*ds**2+u[3]+w.wp[:,None]
    zrq=a*sq+hess*ds*dq+u[4];zqq=a*qq+hess*dq**2+u[5]
    R=np.maximum(r,1e-9)[:,None];vv=zq/R;c0=1-vv**2;N=1+zr*(zqq/R)/c0
    if min(c0.min(),N.min())<=.015:raise ValueError('source outside its chart')
    lo=(zr**2/c0).max(1);hi=lo+1.;emin=lo.copy()
    def fn(e):return np.mean(N/np.sqrt(np.maximum(1e-24,e[:,None]*c0-zr**2)),axis=1)
    for k in range(15):
        ii=fn(hi)>1;hi[ii]=emin[ii]+2*(hi[ii]-emin[ii])
    for k in range(55):
        md=(lo+hi)/2;ii=fn(md)>1;lo=np.where(ii,md,lo);hi=np.where(ii,hi,md)
    e=(hi+lo)/2
    er=axes(q);et=np.roll(er,1,axis=1);et=np.stack([-er[:,1],er[:,0],er[:,2]],axis=-1)
    bs=np.stack([r[:,None,None]*er,np.tile(er[None],(len(r),1,1)),r[:,None,None]*et,
         np.zeros((len(r),len(q),3)),np.tile(et[None],(len(r),1,1)),-r[:,None,None]*er])
    bs[0,:,:,2]=z[-1].mean()-z
    for i,t in enumerate([zr,zq,zrr,zrq,zqq],1):bs[i,:,:,2]=-t
    scales=(np.ones_like(r),R[:,0]);g=np.zeros((len(r),1,2,2));g[:,0,0,0]=e;g[:,0,1,1]=1
    sheet=Sheet(r,q,bs,scales,False,g,n,m,reg)
    norm=1-zr*zr/e[:,None]-(zq/R)**2
    minlam=float(norm.min());area=np.pi*r[-1]**2
    def area_gate(t):
        lo=cumulative_simpson(2*np.pi*r*np.sqrt(e)*np.mean(np.sqrt(np.maximum(0.,(1-t)*(norm-t))),axis=1),x=r,initial=0.)
        hi=cumulative_simpson(2*np.pi*r*np.sqrt(e)*np.mean(np.sqrt(np.maximum(0.,(1+t)*(norm+t))),axis=1),x=r,initial=0.)
        circumference=2*np.pi*r*np.mean(np.sqrt(np.maximum(0.,1+t-(zq/R)**2)),axis=1)
        deficit=4*np.pi*lo-circumference**2
        return max(lo[-1]-area,area-hi[-1],deficit[1:].max()),lo[-1],hi[-1],deficit[1:].max()
    low,high=0.,max(0.,minlam)
    for k in range(46):
        t=(low+high)/2
        if area_gate(t)[0]>3e-10:low=t
        else:high=t
    ds=area_gate(0.)
    # Closed translational holonomy of the ideal angular development: exact flat
    # data require zero. This diagnostic does not assign an epsilon from C0.
    om=N/np.sqrt(np.maximum(1e-20,e[:,None]*c0-zr*zr))
    k=np.fft.fftfreq(len(q))*len(q);L=np.fft.fft(om-om.mean(1)[:,None],axis=1)
    L[:,0]=0;L[:,1:]/=1j*k[1:][None,:];L[:,len(q)//2]=0
    th=q[None,:]+np.fft.ifft(L,axis=1).real
    ring=2*np.pi*np.abs(np.mean(np.sqrt(c0)*np.exp(1j*th),axis=1))
    sheet.area_gate=dict(maxRingTranslationOverR=float(ring.max()),epsDiagnostic=float(low),minLambda=minlam,atZeroProjectedArea=float(ds[1]),
        requiredArea=float(area),maxIsoperimetricGap=float(ds[3]),tinyNumericalSlack=3e-10)
    return sheet
def setup_ann(args,nr,nq,m,n,reg):
    rc=args
    # Include both endpoints and the start/end of each full open germ.
    s=np.unique(np.r_[np.linspace(0.,1.,nr),.025,.045,.955,.975])
    q=np.arange(nq)*2*np.pi/nq;x=basejet(lambda s,q:annulus(s,q,rc),s,q)
    scales=(np.full_like(s,2.),1+(rc-1)*s)
    sh=Sheet(s,q,x,scales,True,None,n,m,reg)
    allocation={1.:3.78,1.2:3.89,1.35:4.02,1.48:4.}[rc];sh.capC=10/allocation;sh.tau=allocation/10
    return sh
def staged(name,F,args,reg,nonmirror,store,full):
    c=None;rows=[]
    for j,(m,nr,nq,steps) in enumerate([(4,47,40,36),(8,71,64,46),(12,101,80,60)]):
        sh=F(args,nr,nq,m,13,reg);c=extend(c,m,13,sh.d)
        if j==0 and nonmirror:
            c[1,4:8,0]=.045j*np.array([1,-.35,.8,-.1])
            c[2,6:10,1]=.04j*np.array([1,-.6,.3,.8])
            if sh.d==3:c[3,4:8,2]=.097j*np.array([.3,.8,1,.2])
        old=sh.audit(c);best=c.copy()
        def score(z):
            return .70*z['Grms']+.3*z['G']+.014*max(0.,z['C']-sh.capC)
        bprice=score(old)
        for k in range(steps):
            # The solve optimizes the whole 2D differential on every sweep.
            new=sh.project(c);c=.82*new+.18*c
            if k%3==2 or k+1==steps:
                out=sh.audit(c);val=score(out)
                if val<bprice:bprice=val;best=c.copy()
        last=sh.audit(c);c=best
        fine=F(args,238 if sh.ann else 345,144,m,13,reg)
        audit=fine.audit(c,hw=True)
        if not sh.ann:audit['fixedHeightAreaDiagnostics']=fine.area_gate
        if sh.ann:
            X=fine.world(c)[0]
            hardcap=annulus(np.array([0.,1.]),fine.q,args)
            audit['capAndSeatPointError']=float(np.max(abs(X[[0,-1]]-hardcap)))
            audit['shoulderMaxNorm']=float(np.linalg.norm(X,axis=2).max())
            audit['shoulderZ']=[float(X[:,:,2].min()),float(X[:,:,2].max())]
            from scipy.spatial.distance import pdist
            cloud=X[::5,::4].reshape(-1,3); audit['shoulderChordLowerSample']=float(pdist(cloud).max())
            fine.audit_cache_curv=audit['C'];audit.update(closed_diagnostic(args,fine,fine.world(c)))
        stage=dict(stage=j,m=m,radialN=13,sweeps=steps,start=old,last=last,independent=audit)
        rows.append(stage);print('HODGE_STAGE '+json.dumps([name,stage],allow_nan=False),flush=True)
    store[name]=c;full.append(dict(word=name,reg=reg,asymSeed=nonmirror,stages=rows))
    dst=Path('hodge_native');np.savez_compressed(dst/'all_actual_coefficients.npz',**store)
    (dst/'full_original.json').write_text(json.dumps(full,allow_nan=False))
def main():
    d=Path('hodge_native');d.mkdir(exist_ok=True);full=[];save={}
    original=json.loads(Path('prior/all_original.json').read_text())
    controls=np.load('prior/full_changed_controls.npz')
    for case in [0,1]:
        row=next(x for x in original['world'] if x['case']==case and x['eps']==.025)
        T,qr,w,r0=[row[k] for k in ['T','qr','wL','r0']]
        rl,core,modes=install(T,qr,w)
        p=Physical.__new__(Physical);p.L=1.;p.rc=rl/np.e;p.d=G.Guarded(1.,2100)
        p.prepare(controls[f'pressure{case}'],True)
        args=case,p,r0,controls[f'case{case}_eps0.025']
        for reg in [.002,.018]:
            staged(f'hermite{case}_r{reg}',setup_disk,args,reg,False,save,full)
    for rc in [1.,1.2,1.35,1.48]:
        for reg,nonmirror in [(.032,True),(.060,False)]:
            staged(f'spindle{rc}_r{reg}',setup_ann,rc,reg,nonmirror,save,full)
    np.savez_compressed(d/'all_actual_coefficients.npz',**save)
    (d/'full_original.json').write_text(json.dumps(full,allow_nan=False))
if __name__=='__main__':main()
