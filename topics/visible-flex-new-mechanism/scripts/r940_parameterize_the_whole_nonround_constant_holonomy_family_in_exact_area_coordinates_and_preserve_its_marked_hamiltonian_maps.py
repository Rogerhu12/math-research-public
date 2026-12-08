"""Positive-area asymmetric 2/5 sections with an independent parallel component and a common material area chart."""
import json
from pathlib import Path
import numpy as np
from scipy.ndimage import map_coordinates,spline_filter
from scipy.interpolate import PchipInterpolator
from scipy.optimize import brentq
from scipy.spatial import ConvexHull,cKDTree
from scipy.spatial.distance import pdist
import constant
import axis
import support as S
import anchored as an
from sections import signed_witness
from signed import direction
T=2*np.pi
def grid(n,m,off=0):
    u,x=np.broadcast_arrays(*S.grid(n,m,off));return np.stack([u,x],-1)
def spectra(a,axisno,op):
    k=np.fft.fftfreq(a.shape[axisno],1/a.shape[axisno]);shape=[1]*a.ndim;shape[axisno]=len(k);k=k.reshape(shape)
    if op=='integral':
        p=np.zeros_like(k,dtype=complex);np.divide(1,1j*k,out=p,where=k!=0)
    else:p=1j*k
    return np.fft.ifft(np.fft.fft(a,axis=axisno)*p,axis=axisno).real
def pack(a):return a[..., [0,0,1],[0,1,1]]
def alt(st):return max(float(direction(o,p)[0].max()) for i,o in enumerate(st) for p in st[:i])
class Section:
    def __init__(self,body,shape,target,n=85,m=91):
        self.body=body;self.shape=np.asarray(shape);self.R=body.R;self.integral=body.coeff.antiderivative()
        self.nu=float((self.integral(T)-self.integral(0))[3]/T);self.target=target
        self.nuerr=abs(1-self.nu)
        mat=grid(n,m);u,th=np.moveaxis(mat,-1,0)
        z,k,d,h,_,_=self.parts(u,th,0.);z1,k1,d1,h1,_,_=self.parts(u,th,1.);q0,H0,D0=z,h,d;dq=z1-z;dh=h1-h;dd=d1-d
        def excess(l):
            Q=q0+l*dq;H=H0+l*dh;D=D0+l*dd
            if min(Q.min(),H.min())<=0:raise ValueError('support degeneracy before true area root')
            return T*T*np.mean(H*D*D/(np.hypot(Q,D)+Q))
        prev=0.;self.alpha=None
        for hi in (.004,.008,.014,.022,.032,.048,.071,.10,.14):
            if excess(hi)>=target:
                self.alpha=brentq(lambda v:excess(v)-target,prev,hi,xtol=1e-14);break
            prev=hi
        if self.alpha is None:raise ValueError('positive nonparallel area root missed')
        self.area_slope=(excess(self.alpha+1e-6)-excess(self.alpha-1e-6))/.000002
    def parts(self,u,theta,amp):
        c=self.body.coeff(u%T);L,k1,k2,omega=np.moveaxis(c,-1,0)
        v=self.shape;R=self.R;G=(self.integral(u%T)[...,3]-self.integral(0)[3])+(1-self.nu)*(u%T);Gp=omega+1-self.nu
        # G changes by precisely 2pi. Its longitudinal integration constant is fixed at the same central material mark.
        hp=1.;dp=0.;H=1.;hu=0.;hut=0.
        def term(A,Au,m,f,fp):
            a=np.cos(f);b=np.sin(f);return A*a,-m*A*b,(1-m*m)*A*a,Au*a-A*b*fp,-m*(Au*b+A*a*fp)
        gamma=v[0]
        rows=[term(gamma,0.,2,2*(theta+G)-v[1],2*Gp),
              term(amp*(1+.12*np.cos(u)+v[4]*np.sin(2*u)),amp*(-.12*np.sin(u)+2*v[4]*np.cos(2*u)),2,2*(theta+G)+3*u+v[2],2*Gp+3),
              term(amp*v[3],0.,5,5*(theta+G)-2*u+v[5],5*Gp-2)]
        for row in rows:
            a,b,c,d,e=row;hp=hp+a;dp=dp+b;H=H+c;hu=hu+d;hut=hut+e
        hp,dp,H,hu,hut=(R*a for a in (hp,dp,H,hu,hut))
        ct,st=np.cos(theta),np.sin(theta);k=k1*ct+k2*st;kp=k2*ct-k1*st
        return L-hp*k-dp*kp,omega*hp+hut,hu-omega*dp,H,hp,dp
    def raw(self,u,th):
        u,th=np.broadcast_arrays(u,th);Q,E,D,H,h,ht=self.parts(u,th,self.alpha)
        b=self.body;C=b.raw.C(u%T);Cu=b.raw.Cu(u%T);T0=Cu/np.linalg.norm(Cu,axis=-1)[...,None]
        S=np.stack([-b.raw.omega*C[...,1],b.raw.omega*C[...,0],np.zeros_like(u)+b.v],-1)
        N=np.cross(S,Cu);N/=np.linalg.norm(N,axis=-1)[...,None];B=np.cross(T0,N)
        n=np.cos(th)[...,None]*N+np.sin(th)[...,None]*B;e=-np.sin(th)[...,None]*N+np.cos(th)[...,None]*B
        X=C+h[...,None]*n+ht[...,None]*e
        U=Q[...,None]*T0+D[...,None]*n+E[...,None]*e;V=H[...,None]*e
        normal=(Q[...,None]*n-D[...,None]*T0)/np.hypot(Q,D)[...,None]
        return X,U,V,normal,H*np.hypot(Q,D)
    def actual_area_error(self,n,m):
        u,th=np.moveaxis(grid(n,m,.37),-1,0);Q,E,D,H,_,_=self.parts(u,th,self.alpha)
        return T*T*np.mean(H*D*D/(np.hypot(Q,D)+Q))-self.target
class MassAtlas:
    def __init__(self,body,shape,target,n=83,m=89):
        self.s=Section(body,shape,target,n,m)
        u,th=np.moveaxis(grid(n,m),-1,0);Q,E,D,H,_,_=self.s.parts(u,th,self.s.alpha)
        P=H*np.hypot(Q,D);M=P.mean(1);self.A=M.mean();self.M=axis.raw.g.curve(M)
        b=spectra(M/self.A-1,0,'integral');self.B=axis.raw.g.curve(b-b[0])
        v=spectra(P/M[:,None]-1,1,'integral');vu=spectra(v,0,'derive')
        self.v,self.vu=[spline_filter(q,order=5,mode='grid-wrap') for q in (v,vu)];self.n=n;self.m=m
    def interp(self,f,u,th):
        shp=u.shape;p=np.vstack([(u.ravel()%T)*self.n/T,(th.ravel()%T)*self.m/T])
        return map_coordinates(f,p,order=5,mode='grid-wrap',prefilter=False).reshape(shp)
    def material(self,mat,shear):
        p=mat.copy();J=np.broadcast_to(np.eye(2),p.shape[:-1]+(2,2)).copy();p+=shear[:2]
        modes=[(1,0),(0,1),(1,1),(1,-1),(2,1),(1,2),(2,-1),(1,-2)]
        for j,m in enumerate(modes):
            a,b=shear[2+2*j:4+2*j];m=np.array(m);n=np.array([-m[1],m[0]])/(m@m);f=p@m;s=np.sin(f);c=np.cos(f)
            p=p+(a*s+b*c)[...,None]*n;J=J+(a*c-b*s)[...,None,None]*n[:,None]*np.einsum('i,...ij->...j',m,J)[...,None,:]
        U,V=np.moveaxis(p,-1,0);U=U%T;u=U.copy()
        for _ in range(5):u-=(u+self.B(u%T)-U)*self.A/self.M(u%T)
        mu=self.M(u%T);th=V.copy()
        for _ in range(8):
            Q,E,D,H,_,_=self.s.parts(u,th,self.s.alpha);P=H*np.hypot(Q,D)
            res=th+self.interp(self.v,u,th)-V;th-=res*mu/P
            if np.max(abs(res))<5e-13:break
        X,Y,Z,N,P=self.s.raw(u,th);uU=self.A/mu;tv=mu/P;tu=-self.interp(self.vu,u,th)*tv
        U0=uU[...,None]*(Y+tu[...,None]*Z);V0=tv[...,None]*Z
        D=J[...,0,:,None]*U0[...,None,:]+J[...,1,:,None]*V0[...,None,:]
        return X,D,N,pack(D@D.swapaxes(-1,-2)),np.max(abs(th+self.interp(self.v,u,th)-V))
    def geometry(self,mat,r=None):
        u,th=np.moveaxis(mat,-1,0);s=self.s;X,U,V,N,P=s.raw(u,th);x=X.reshape(-1,3);n=N.reshape(-1,3)
        D=pdist(x[ConvexHull(x).vertices]).max();r=D/10 if r is None else r
        ders=[];eps=8e-5
        for du,dt in [(eps,0),(0,eps)]:
            pos=s.raw(u+du,th+dt)[3];neg=s.raw(u-du,th-dt)[3]
            dp=s.raw(u+2*du,th+2*dt)[3];dn=s.raw(u-2*du,th-2*dt)[3];ders.append((8*(pos-neg)-(dp-dn))/(12*eps))
        W=np.stack([U,V],-2);b=-np.stack(ders,-2)@W.swapaxes(-1,-2);g=W@W.swapaxes(-1,-2)
        sh=np.linalg.solve(g,(b+b.swapaxes(-1,-2))*.5);tr=np.trace(sh,axis1=-1,axis2=-2)/2;d=np.sqrt(np.maximum(0,tr*tr-np.linalg.det(sh)));k=np.maximum(abs(tr+d),abs(tr-d))
        tree=cKDTree(x);margin=min(tree.query(x+sign*r*n)[0].min()-r for sign in (-1,1));margin=min(margin,cKDTree(x+r*n).query(x-r*n)[0].min()-2*r)
        return dict(D=D,r=r,focal=r*k.max(),ball=margin,area_root_error=s.actual_area_error(127,133),slope=s.area_slope),k
class Complete:
    def __init__(self,old,branch):
        self.p=np.array(old['p']);self.R=old['R'];self.tar=old['area_target'];self.pitch=old['previous_pitch']
        self.c=PchipInterpolator(np.linspace(0,1,len(branch['knots'])),branch['knots'],axis=0);self.src={}
    def axis(self,t,delta,n=192):
        if (t,n) not in self.src:self.src[t,n]=constant.Raw(self.p,self.R,(1-t)*self.pitch[0]+t*self.pitch[1],n)
        a=self.src[t,n];c=self.c(t).copy();c[:len(delta)]+=delta
        z,lam,b=constant.correct(a,c,1.);return a.body(z),lam,b
    def construct(self,t,axis_d,shape,n,m):
        b,fix,slope=self.axis(t,axis_d);ob=MassAtlas(b,shape,self.tar,n,m)
        return ob,fix,slope
def check():
    out=Path('world');out.mkdir(exist_ok=True);p=Path('previous')
    old=json.loads((p/'released-spatial-axes-and-both-true-periods.json').read_text());src=json.loads((p/'constant-normal-holonomy-physical-axes-and-nonround-fields.json').read_text())
    branch=next(b for b in src['branches'] if b['target']==1.);mod=Complete(old,branch);mat=grid(39,47,.31);zero=np.zeros(18);end=[];result=[]
    for alpha in (.008,.017,.032,.045,-.012,-.027):
        sh=np.array([alpha,.54,.8,.075,.04,.3]);g=[];ends=[];geo=[];qinv=[];material=[]
        for i,t in enumerate(np.linspace(0,1,25)):
            at,fix,sl=mod.construct(t,np.zeros(12),sh,79,81);X,D,N,G,inv=at.material(mat,zero);gr,k=at.geometry(grid(61,73,.23),None if i==0 else rad);qinv.append(inv)
            if i==0:rad=gr['r']
            g.append(G);geo.append(gr);material.append([at.A,float(np.max(abs(np.linalg.norm(np.cross(D[...,0,:],D[...,1,:]),axis=-1)-at.A)))])
            if i in (0,24):ends.append(X.reshape(-1,3))
        r=dict(alpha=alpha,log=alt(g),macro=min(signed_witness(*ends,k)['lower'] for k in (-1,1))/geo[0]['D'],focal=max(a['focal'] for a in geo),ball=min(a['ball'] for a in geo),D0=geo[0]['D'],D1=geo[-1]['D'],area_error=max(abs(a['area_root_error']) for a in geo),uniform_jac=np.ptp(np.array(material)[:,0]),det_error=max(a[1] for a in material),inverse_residual=max(qinv))
        result.append(r);print('positive exact area full family with parallel nonround component',r,flush=True)
    d=mat[::4,::5].copy();sh=np.array([.017,.54,.8,.075,.04,.3]);at,*_=mod.construct(.37,np.zeros(12),sh,117,127);zz=.12*np.sin(np.arange(18)+1.);X,D,N,G,err=at.material(d,zz);fd=[]
    for i in (0,1):
        v=np.eye(2)[i];h=3e-5
        fd.append(np.max(abs((at.material(d+h*v,zz)[0]-at.material(d-h*v,zz)[0])/(2*h)-D[...,i,:])))
    print('actual material map step finite difference',fd,flush=True)
    if max(fd)>3e-5:raise ValueError('uniform material-Jacobian check')
    (out/'explicit-whole-nonround-isoarea-hamiltonian-fields.json').write_text(json.dumps(dict(rows=result,FD=fd,p=mod.p.tolist(),R=mod.R),indent=1))
if __name__=='__main__':check()
