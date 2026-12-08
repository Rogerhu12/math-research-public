"""Actual positive-radius geometry and independent all-time free material registration."""
import json,sys
from pathlib import Path
import numpy as np
from scipy.interpolate import BSpline,CubicSpline
from scipy.optimize import minimize
from scipy.spatial import cKDTree,ConvexHull,distance
import disks,star
from common import CurrentMeanCommonGram,actual_gram
from fit import grid,shape,eigmetric,transform,frames,mus,T
from tensor import TensorBasis
from capsule import CapsuleGeometry
D=4.82;R=.483
def mask(y):
    one=np.ones_like(y);zero=np.zeros_like(y)
    return np.array([(2*y-1)**2,4*(2*y-1),zero,8*one,zero,zero])
def timesvec(A,w):
    return np.moveaxis(np.array([star.mul(w,np.moveaxis(A[...,i],-1,0)) for i in range(3)]),[0,1],[-1,-2])
def tx(w,g):
    """Transpose the scalar Leibniz map d -> w*d on two-jets."""
    z,a,b,c,d,e=w;Z,A,B,C,D,E=g
    return np.array([z*Z+a*A+b*B+c*C+d*D+e*E,z*A+2*a*C+b*D,z*B+a*D+2*b*E,z*C,z*D,z*E])
def local_basis(y,u,C,spans=12,modes=5):
    knots=np.r_[np.zeros(6),np.arange(1,spans)/spans,np.ones(6)];n=len(knots)-6
    sy=BSpline(knots,np.eye(n),5);col=np.arange(3,n-3)
    az=[];yy,aa=np.broadcast_arrays(y,u)
    for j in range(3):
        q=[np.ones_like(aa) if j==0 else np.zeros_like(aa)]
        for k in range(1,modes+1):q.extend([k**j*np.cos(k*aa+np.pi*j/2),k**j*np.sin(k*aa+np.pi*j/2)])
        az.append(np.stack(q,-1))
    vals=[]
    for a,b in [(0,0),(1,0),(0,1),(2,0),(1,1),(0,2)]:
        by=sy(yy,nu=a)[...,col]
        vals.append(np.einsum('...i,ij,...j->...',by,C,az[b],optimize=True))
    return np.array(vals)
def apply_rad(B,beta,y):
    X=B.copy();X[...,0,:]-=disks.O
    c=star.mul(beta,mask(y));rad=star.exp(c);Y=timesvec(X,rad);Y[...,0,:]+=disks.O
    return Y
def full_geometry(Y,Q,H,caps):
    """Geometry loads price the true image independently of the material registration."""
    J=0.;load=np.zeros_like(Y)
    for t,W in enumerate(Y):
        V=transform(W,Q,H).reshape(-1,6,3);V[:,0]-=disks.O;n=len(V)
        A=caps[t].linearize(V,D);v,U=np.linalg.eigh(A.matrices);v=np.minimum(v,0.)
        coeff=np.array([.08,.08,.10])[None,:,None]/(n*len(Y))
        e=np.maximum(A.scalars[:,2],0.);J+=.5*np.sum(coeff*v*v)+.5*.08*np.sum(e*e)/(n*len(Y))
        sc=np.zeros_like(A.scalars);sc[:,2]=.08*e/(n*len(Y))
        mat=(U*(coeff*v)[...,None,:])@U.swapaxes(-1,-2);dW,_=A.vjp(mat,sc)
        if t==0:
            V[:,0]+=disks.O-disks.M;A=caps[t].linearize(V,D)
            sc=np.zeros_like(A.scalars);sc[:,:2]=np.maximum(A.scalars[:,:2],0.)
            J+=.5*.5*np.sum(sc**2)/n;dx,_=A.vjp(np.zeros_like(A.matrices),.5*sc/n);dW+=dx
        load[t]=transform(dW.reshape(W.shape),Q,H,True)
    return J,load
class Fit:
    def __init__(self,ny,nu,amp):
        self.y,self.a=grid(ny,nu);self.yy,self.uu=np.meshgrid(self.y,self.a,indexing='ij')
        self.base=np.array([star.at(self.yy,self.uu,m,amp)[0] for m in mus(T)])
        self.Q,self.H=frames(self.base);self.geom=[];self.B=TensorBasis(self.y,self.a,1,12,5)
        for W in self.base:
            V=transform(W,self.Q,self.H).reshape(-1,6,3)
            self.geom.append(CapsuleGeometry(V,disks.unit(np.cross(V[:,1],V[:,2])),rank_floor=.03,support_floor=0.,half_length=1e-8))
        self.mean=CurrentMeanCommonGram(0);self.scalar_shape=self.B.shape[:2]
    def ev(self,c):
        co=np.zeros(self.B.shape);co[:,:,0]=c.reshape(self.scalar_shape)
        return np.moveaxis(self.B.eval(co)[...,0],-1,0)
    def tr(self,ld):
        W=np.zeros(self.base.shape[1:]);W[...,0]=np.moveaxis(ld,0,-1)
        return self.B.transpose(W)[:,:,0]
    def physical(self,cc):
        return np.array([apply_rad(W,self.ev(c),self.yy) for W,c in zip(self.base,cc)])
    def radius(self,x):
        cc=x.reshape((len(T),)+self.scalar_shape);Y=self.physical(cc);J,load=self.mean.value_and_loads(Y)
        K,extra=full_geometry(Y,self.Q,self.H,self.geom);J+=K;load+=extra
        out=[]
        for W,L in zip(Y,load):
            Z=W.copy();Z[...,0,:]-=disks.O;d=0
            for i in range(3):d+=tx(np.moveaxis(Z[...,i],-1,0),np.moveaxis(L[...,i],-1,0))
            out.append(self.tr(tx(mask(self.yy),d)))
        return float(J),np.array(out).ravel()
def constraint_monitor(rad,shear,amp,ts,ny=75,nu=96,save=True):
    yy,uu=np.meshgrid(*grid(ny,nu),indexing='ij')
    rc=CubicSpline(T,rad,axis=0)(ts);sc=CubicSpline(T,shear,axis=0)(ts)
    wlist=[];stats=[];meshes=[];trace=0.
    for t,m,c,p in zip(ts,mus(ts),rc,sc):
        d=local_basis(yy,uu,p[0]);k=local_basis(yy,uu,p[1]);s=d.copy();a=k.copy();s[0]+=yy;s[1]+=1;a[0]+=uu;a[2]+=1
        if s[0].min()<0 or s[0].max()>1:raise ValueError(('out-of-annulus',s[0].min(),s[0].max()))
        seed,st=star.at(s[0],a[0],m,amp)
        phys=apply_rad(seed,local_basis(s[0],a[0],c),s[0])
        W=np.stack([np.moveaxis(star.direct(np.moveaxis(phys[...,j],-1,0),s,a),0,-1) for j in range(3)],-1)
        G,N,kcur=shape(W);wlist.append(W);x,n,tri=disks.physical_mesh(yy[:,0],uu[0],m,W)
        tree=cKDTree(x);pin=x-R*n;pout=x+R*n;vr=x[ConvexHull(x).vertices]
        diam=max(distance.cdist(b,vr).max() for b in np.array_split(vr,max(1,len(vr)//160)))
        tr0=disks.rescale_radial(disks.lower(1,uu[0],m),.90);tr1=disks.rescale_radial(disks.upper(1,uu[0]),-2.)
        trace=max(trace,abs(W[0]-tr0).max(),abs(W[-1]-tr1).max());P=disks.primary(m)
        # The separator is a material curve only in the native star chart; re-registration may move its labels.
        z0=star.annulus(np.array([.5]),uu[0],m,amp)[0][0,:,0]
        ssum=np.linalg.norm(z0-P,axis=1)+np.linalg.norm(z0-disks.Q,axis=1)
        stats.append(dict(t=float(t),mu=float(m),sampled_D=float(diam),normal_support=float(((x-disks.O)*n).sum(1).min()),
            max_soft_curvature=float(abs(kcur).max()),min_gram=float(np.linalg.eigvalsh(G).min()),reg_det=float((s[1]*a[2]-s[2]*a[1]).min()),
            inner=float(tree.query(pin)[0].min()-R),outer=float(tree.query(pout)[0].min()-R),opposite=float(cKDTree(pin).query(pout)[0].min()-2*R),
            separator_length_bound=float(ssum.min()),hard_chord=float(np.linalg.norm(P-disks.Q)),**st))
        if save and any(abs(t-z)<1e-9 for z in [0,.3,.5,.7,1]):meshes.append((t,x,n,tri,W))
    g=actual_gram(np.array(wlist));target=g[::2].mean(0) if len(ts)==11 else g.mean(0)
    e=eigmetric(g,target);logerr=max(abs(np.log(np.maximum(1e-30,eigmetric(g[i],g[j])))).max() for i in range(len(g)) for j in range(i))
    return dict(common=float(abs(e-1).max()),rms=float(np.sqrt(np.mean((e-1)**2))),pair_log=float(logerr),traces=float(trace),phases=stats),meshes
from scipy.interpolate import RectBivariateSpline
class Registration:
    def __init__(self,P,cc):
        self.P=P;self.spl=[];G=actual_gram(P.physical(cc))
        ang=np.r_[P.a[-5:]-2*np.pi,P.a,P.a[:5]+2*np.pi]
        for gs in G:
            L=np.linalg.cholesky(gs);arr=[np.log(L[...,0,0]),L[...,1,0],np.log(L[...,1,1])]
            self.spl.append([RectBivariateSpline(P.y,ang,np.c_[v[:,-5:],v,v[:,:5]],s=0) for v in arr])
    def val(self,flat):
        P=self.P;cc=flat.reshape((len(T),2)+P.scalar_shape);W=np.zeros_like(P.base);saved=[];cost=0.
        for t,(c,d) in enumerate(cc):
            s=P.ev(c);a=P.ev(d);s[0]+=P.yy;s[1]+=1;a[0]+=P.uu;a[2]+=1
            loc=np.clip(s[0],0,1);ang=np.mod(a[0],2*np.pi);D=np.stack([s[1:3],a[1:3]],-1).transpose(1,2,0,3)
            def val(i,j):
                return np.array([sp.ev(loc.ravel(),ang.ravel(),dx=i,dy=j).reshape(loc.shape) for sp in self.spl[t]])
            p=val(0,0);J=np.zeros_like(D);J[...,0,0]=np.exp(p[0]);J[...,1,0]=p[1];J[...,1,1]=np.exp(p[2])
            def grad(v):
                H=np.zeros_like(D);H[...,0,0]=J[...,0,0]*v[0];H[...,1,0]=v[1];H[...,1,1]=J[...,1,1]*v[2]
                return H
            W[t,...,1:3,:2]=D@J
            det=np.linalg.det(D);vi=np.minimum(det-.36,0);vlow=np.minimum(s[0],0)+np.maximum(s[0]-1,0)
            cost+=.5*np.mean(8*vi**2+10*vlow**2)/len(T)
            saved.append((D,J,grad(val(1,0)),grad(val(0,1)),vi,vlow,(s[0]>=0)&(s[0]<=1)))
        val,load=P.mean.value_and_loads(W);out=[]
        for i,(D,J,Jy,Ju,vi,vlow,ok) in enumerate(saved):
            L=load[i,...,1:3,:2];K=L@J.swapaxes(-1,-2);C=D.swapaxes(-1,-2)@L
            cof=np.stack([D[...,1,1],-D[...,1,0],-D[...,0,1],D[...,0,0]],-1).reshape(D.shape)
            K+=8*vi[...,None,None]*cof/(vi.size*len(T))
            ds=np.zeros((6,)+P.yy.shape);du=np.zeros_like(ds)
            ds[0]=np.sum(C*Jy,axis=(-2,-1))*ok+10*vlow/(vlow.size*len(T));du[0]=np.sum(C*Ju,axis=(-2,-1))
            ds[1]=K[...,0,0];ds[2]=K[...,1,0];du[1]=K[...,0,1];du[2]=K[...,1,1]
            out.append([P.tr(ds),P.tr(du)])
        return float(val+cost),np.array(out).ravel()
def bound_shears(sc,P):
    # A Bezier hull in time bounds every tensor coefficient on every knot interval.
    spl=CubicSpline(T,sc,axis=0);B=[sc[:-1],sc[1:],sc[:-1]+np.diff(T)[:,None,None,None]*spl(T[:-1],1)/3,sc[1:]-np.diff(T)[:,None,None,None]*spl(T[1:],1)/3]
    knots=P.B.knots;nb=len(knots)-6;q=np.zeros((4,len(T)-1,2,nb,P.B.shape[1]))
    q[:,:,:,P.B.free,:]=np.array(B);d=5*np.diff(q,axis=-2)/np.maximum(knots[6:6+nb-1]-knots[1:nb],1e-300)[None,None,None,:,None]
    k=np.r_[0,np.repeat(np.arange(1,6),2)]
    A=np.max(abs(d),axis=-2);V=np.max(abs(q),axis=-2)*k
    C=(A[:,:,0]+2*np.pi*V[:,:,0]+A[:,:,1]/(2*np.pi)+V[:,:,1]).sum(-1).max()
    return float(C)
def solve(fun,x,n):
    rng=np.random.default_rng(104);d=rng.normal(size=x.shape);d/=np.linalg.norm(d);h=1e-6;J,g=fun(x.ravel())
    fd=(fun((x+h*d).ravel())[0]-fun((x-h*d).ravel())[0])/(2*h);ad=float(d.ravel()@g)
    err=abs(fd-ad)/max(1,abs(fd),abs(ad))
    if err>2e-5:raise ArithmeticError(('physical derivative',fd,ad,err))
    r=minimize(fun,x.ravel(),jac=True,method='L-BFGS-B',options={'maxiter':n,'maxcor':12,'ftol':1e-14,'gtol':1e-10,'maxls':25})
    data=dict(before=float(J),after=float(r.fun),calls=int(r.nfev),iterations=int(r.nit),fd=float(fd),ad=ad,relative_error=err)
    return r.x.reshape(x.shape),data
def main():
    out=Path('result');out.mkdir(exist_ok=True);amp=float(sys.argv[1]);P=Fit(37,48,amp)
    rad=np.zeros((len(T),)+P.scalar_shape);shear=np.zeros((len(T),2)+P.scalar_shape)
    ts=np.linspace(0,1,11);seed,_=constraint_monitor(rad,shear,amp,T,39,64,False)
    print('full_radial_seed',amp,seed['common'],seed['pair_log'],seed['traces'],seed['phases'][0],flush=True)
    rad,rs=solve(P.radius,rad,65);work,_=constraint_monitor(rad,shear,amp,T,39,64,False)
    print('full_radius_step',rs,work['common'],work['pair_log'],flush=True)
    reg=Registration(P,rad);shear,mr=solve(reg.val,shear,55)
    cb=bound_shears(shear,P);fraction=min(1.,.86/max(1.e-14,cb));shear*=fraction
    full,meshes=constraint_monitor(rad,shear,amp,ts,65,96,True)
    print('whole_positive_star_and_both_material_coordinates',amp,'common',full['common'],'55pairs',full['pair_log'],'max_trace',full['traces'],'D0',full['phases'][0]['sampled_D'],'min_separator',min(i['separator_length_bound'] for i in full['phases']),'max_k',max(i['max_soft_curvature'] for i in full['phases']),'registration_fraction',fraction,flush=True)
    (out/'actual-entire-shape-and-material-data.json').write_text(json.dumps(dict(seed=seed,radius_stage=rs,unregistered=work,registration=mr,upper_derivative=cb,safe_fraction=fraction,held=full),indent=1)+'\n')
    np.savez_compressed(out/'all-geometry-and-registered-material-coefficients.npz',times=T,radial=rad,shear=shear,amp=amp)
    for t,x,n,tri,W in meshes:np.savez_compressed(out/f'full-sphere-{t:.1f}.npz',x=x,N=n,tri=tri,six=W)
if __name__=='__main__':main()
