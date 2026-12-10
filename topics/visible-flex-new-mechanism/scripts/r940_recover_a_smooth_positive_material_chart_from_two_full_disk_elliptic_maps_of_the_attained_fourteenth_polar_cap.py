"""Fit strictly invertible smooth material changes to two discrete disk registrations of one attained physical cap."""
import hashlib,json,sys
from pathlib import Path
import numpy as np
from scipy.sparse import coo_matrix,diags
from scipy.sparse.linalg import spsolve
from scipy.integrate import cumulative_trapezoid
from scipy.interpolate import PchipInterpolator
from r940_change_the_actual_chiral_spatial_reciprocal_radius_and_positive_material_clock_with_the_complete_metric import (
    Bank,ContactSupport,IntegralClock,sphere_fields,clock_fields,radial_metric,window)
TAU=2*np.pi

class Isothermal:
    def __init__(self,L,coeff):
        self.L=L
        v=np.linspace(0,15,15001);rem=np.exp(-v);s=L*(-np.expm1(-v))
        a,b,d=radial_metric(s,L,coeff).T
        E=a-b*b/d
        # rho/(1-s/L) remains smooth and positive at the pole.
        logratio=cumulative_trapezoid(1-L*np.sqrt(E/d),v,initial=0)
        twist=cumulative_trapezoid(L*b/d,v,initial=0)
        self.h=PchipInterpolator(s,np.exp(logratio));self.t=PchipInterpolator(s,twist)
        rr=rem*np.exp(logratio);k=np.sqrt(d)/np.exp(logratio)
        self.k=PchipInterpolator(np.r_[0,rr[::-1]],np.r_[k[-1],k[::-1]])
    def data(self,s,u,x,C):
        Z=clock_fields(s,u,C.L)
        D=Z@x[63:105];V=Z@x[105:147]
        sn=s+D[:,0];angle=u+V[:,0]+self.t(sn)
        rem=1-s/C.L;rn=1-sn/C.L
        scale=self.h(sn);rho=rn*scale
        dr=rn*self.h(sn,1)-scale/C.L
        c=np.cos(angle);h=np.sin(angle);E=np.c_[c,h];T=np.c_[-h,c]
        ds=np.c_[1+D[:,1],D[:,2]/rem];da=np.c_[V[:,1],(1+V[:,2])/rem]+self.t(sn,1)[:,None]*ds
        jq=dr[:,None,None]*ds[:,:,None]*E[:,None,:]+rho[:,None,None]*da[:,:,None]*T[:,None,:]
        return rho[:,None]*E,jq

def mesh(S,C,x,n,nr,off):
    az=(np.arange(n)+off)*TAU/n;b=S.boundary(az);xx=[];ss=[];uu=[]
    for m in range(nr+1):
        azm=az[:1] if m==nr else az
        if m==0:X,N=b["X"],b["N"]
        else:
            bd=S.boundary(azm) if m==nr else b
            X,N,*_=S.world(azm,m/nr*(np.pi/2-bd["b"]),bd)
        s,u,_,_=C.metric(X,N);Y=X-C.O;u0=1/np.linalg.norm(Y,axis=1);om=Y*u0[:,None]
        aa=np.arctan2(om[:,1],om[:,0]);vv=np.arcsin(np.clip(om[:,2],-1,1))
        eu=sphere_fields(aa,vv,C)[:,0,:]@x[:63]
        xx.append(C.O+om/(u0+eu)[:,None]);ss.append(s);uu.append(u)
    vs=np.concatenate(xx);faces=[]
    for i in range(nr):
        for j in range(n):
            a=i*n+j;b0=i*n+(j+1)%n
            if i+1==nr:faces.append((a,b0,nr*n))
            else:faces.extend([(a,b0,b0+n),(a,b0+n,a+n)])
    return vs,np.array(faces),np.concatenate(ss),np.concatenate(uu),np.c_[np.cos(b["parameter"]),np.sin(b["parameter"])]

def forms(X,f):
    p=X[f];e=p[:,1]-p[:,0];d=p[:,2]-p[:,0]
    return np.stack((e,d),axis=1)@np.stack((e,d),axis=2)

def disks(X,f,bd):
    n=len(bd);nv=len(X);ii=[];jj=[];mc=[];ct=[]
    for i in range(3):
        a,b,c=f[:,i],f[:,(i+1)%3],f[:,(i+2)%3];v=X[b]-X[a];w=X[c]-X[a]
        lv=np.linalg.norm(v,axis=1);lw=np.linalg.norm(w,axis=1);dot=np.sum(v*w,axis=1)
        area=np.linalg.norm(np.cross(v,w),axis=1)
        half=np.where(dot>=0,area/(lv*lw+dot),(lv*lw-dot)/area)
        cotB=(lw*lw-dot)/area;cotC=(lv*lv-dot)/area
        for dst,wm,wc in [(b,half/lv,.5*cotB),(c,half/lw,.5*cotC)]:
            ii.append(a);jj.append(dst);mc.append(wm);ct.append(wc)
    out={}
    for lab,W in [('positive',mc),('energy',ct)]:
        A=coo_matrix((np.concatenate(W),(np.concatenate(ii),np.concatenate(jj))),shape=(nv,nv)).tocsc()
        K=diags(np.asarray(A.sum(axis=1)).ravel())-A
        q=np.vstack([bd,spsolve(K[n:,n:].tocsc(),-K[n:,:n]@bd)])
        mat=q[f[:,1:]]-q[f[:,:1]];jac=np.linalg.det(mat)
        ev=np.linalg.eigvalsh(np.linalg.inv(mat)@forms(X,f)@np.linalg.inv(mat).transpose(0,2,1))
        rho=np.linalg.norm(q[f].mean(axis=1),axis=1)
        out[lab]=q,dict(reverse=int(np.sum(jac<=0)),min_signed_area2=float(jac.min()),
            K_dilatation=float(np.sqrt((ev[:,1]/ev[:,0]).max())),min_physical_eig=float(ev.min()),
            max_physical_eig=float(ev.max()),max_radius=float(rho.max()),edge_energy=(bd.T@(K@q)[:n]).tolist())
    return out

class LocalMap:
    """Compact C2 cubic cardinal tensor field, using clamped support at the true rim."""
    def __init__(self,h,box=1.24):
        self.h=h;self.axis=np.arange(-np.ceil(box/h),np.ceil(box/h)+1)*h
    def one(self,u):
        t=(u[:,None]-self.axis)/self.h;a=abs(t);near=a<1;far=np.maximum(0,2-a)
        B=np.where(near,2/3-a*a+a**3/2,far**3/6)
        D=np.where(near,-2*t+1.5*t*a,-np.sign(t)*far**2/2)/self.h
        return B,D
    def data(self,xy):
        x,y=xy.T;X,D=self.one(x);Y,E=self.one(y);s=1-x*x-y*y
        mask,dm,_=window(s,.22)
        base=(X[:,:,None]*Y[:,None,:]).reshape(len(x),-1)
        fx=(D[:,:,None]*Y[:,None,:]).reshape(len(x),-1)
        fy=(X[:,:,None]*E[:,None,:]).reshape(len(x),-1)
        return (mask[:,None]*base,np.stack((mask[:,None]*fx-2*(x*dm)[:,None]*base,
            mask[:,None]*fy-2*(y*dm)[:,None]*base),axis=1))
    def fit(self,xy,target):
        A,_=self.data(xy);G=A.T@A
        coef=np.linalg.solve(G+np.eye(len(G))*.002,A.T@(target-xy))
        shape=coef.reshape(len(self.axis),len(self.axis),2)
        padded=np.pad(shape,((1,1),(1,1),(0,0)))
        slope=np.hypot(*[np.linalg.norm(np.diff(padded,axis=i),axis=2).max()/self.h for i in (0,1)])
        # The smoothstep derivative is at most 15/8 and |grad(1-|x|²)| <= 2 in the disk.
        lip=slope+3.75/.22*np.linalg.norm(coef,axis=1).max()
        return coef,lip
    def apply(self,xy,jac,coef):
        xy2=[];j2=[]
        for i in range(0,len(xy),800):
            a,b=self.data(xy[i:i+800]);xy2.append(xy[i:i+800]+a@coef)
            if jac is not None:j2.append(jac[i:i+800]@(np.eye(2)+b@coef))
        return np.concatenate(xy2),np.concatenate(j2) if j2 else None

def audit(q,j,G,I):
    m=I.k(np.minimum(1,np.linalg.norm(q,axis=1)))[:,None,None]**2*(j@j.transpose(0,2,1))
    L=np.linalg.inv(np.linalg.cholesky(m));eig=np.linalg.eigvalsh(L@G@L.transpose(0,2,1))
    return [float(np.max(abs(np.log(eig)))),float(eig.min()),float(eig.max())]

def main():
    cfg=json.loads(Path(sys.argv[1]).read_text());p=Path(sys.argv[2]);out=Path(sys.argv[3]);out.mkdir(exist_ok=True,parents=True)
    def file(n):return next(p.rglob(n))
    f=file('attained-physical-reciprocal-radius-material-clock-and-comparison-spd.npz')
    assert hashlib.sha256(f.read_bytes()).hexdigest()==cfg['physical_sha']
    x=np.load(f)['coefficients'];S=ContactSupport(np.load(file('actual-chiral-parabolic-port-for-the-positive-disk.npz')),
        np.load(file('actual-complete-spherical-support-cap-and-parabolic-boundary.npz')),cfg)
    C=IntegralClock(S,{**cfg,'velocity_width':.08});iso=Isothermal(C.L,x[147:].reshape(-1,3))
    banks=[];allrec=[];record={}
    for grid in [cfg['training'],cfg['guard'],cfg['independent_grid']]:
        bk=Bank(S,C,cfg,grid);rr,b=bk.evaluate(x,True);g=b[5];G=bk.J@g@bk.J.transpose(0,2,1)
        q,j=iso.data(bk.s,bk.u,x,C);banks.append([q,j,G]);allrec.append(audit(q,j,G,iso))
    record['before']=allrec;model=LocalMap(.21);layers=[]
    for level,(nr,n,off) in enumerate(cfg['triangulations']):
        X,f,s,u,bd=mesh(S,C,x,n,nr,off);sol=disks(X,f,bd);q,_=iso.data(s,u,x,C)
        for c in layers:q,_=model.apply(q,None,c)
        report={k:v[1] for k,v in sol.items()};print(json.dumps(dict(triangles=len(f),prices=report)),flush=True)
        record[str(level)]={'triangles':len(f),'disks':report,'iterations':[]}
        for it in range(8):
            best=None
            for name,(goal,_) in sol.items():
                cf,lip=model.fit(q,goal)
                for mult in [.88,.44,.22,.11,.055]:
                    alpha=min(1.,mult/max(lip,1.e-12));c=alpha*cf
                    pair=[model.apply(t,j,c) for t,j,g in banks]
                    prices=[audit(z,j,banks[k][2],iso) for k,(z,j) in enumerate(pair)]
                    obj=max(prices[k][0] for k in [0,1])
                    if best is None or obj<best[0]:best=obj,name,alpha,alpha*lip,c,pair,prices
            obj,name,alpha,bound,c,pair,prices=best
            accepted=obj<max(allrec[k][0] for k in [0,1])-1e-6
            row=dict(layer=len(layers)+1,accepted=bool(accepted),name=name,alpha=alpha,global_lipschitz_upper=bound,prices=prices)
            record[str(level)]['iterations'].append(row);print(json.dumps(row),flush=True)
            if not accepted:break
            layers.append(c);q,_=model.apply(q,None,c);allrec=prices
            banks=[[z,j,banks[k][2]] for k,(z,j) in enumerate(pair)]
        np.savez_compressed(out/'physical-fourteenth-cap-and-smooth-disk-registrations.npz',x=x,layers=np.asarray(layers),spacing=model.h)
        record['final']=allrec
        (out/'two-disk-registrations-and-smooth-physical-Gram.json').write_text(json.dumps(record))
if __name__=='__main__':main()
