"""Keep the original marked material chart and transport only its changing area density, with zero velocity at all protected marks."""
import json,sys
from pathlib import Path
import numpy as np
from numpy.polynomial import Chebyshev
from scipy.fft import dct
from scipy.interpolate import RectBivariateSpline
from scipy.optimize import linprog
import r940_construct_a_material_area_clock_and_preserve_the_protected_ten_marks_on_the_actual_equal_integral_sphere as orig
geo,joint,prev,pair,last=orig.geo,orig.joint,orig.prev,orig.pair,orig.last
col=orig.columns

class Atlas:
    def __init__(self,n):
        self.n=n;dx=np.pi/n;self.x=dx*np.arange(-5,n+6);self.f=dx*np.arange(2*n)
        x,f=np.meshgrid(self.x,self.f,indexing='ij')
        self.p=np.stack((np.sin(x)*np.cos(f),np.sin(x)*np.sin(f),np.cos(x)),axis=-1)
        self.size=self.p.shape[:2];self.ext=np.arange(-5,2*n+6);self.ff=self.ext*dx
    def spline(self,q):
        return RectBivariateSpline(self.x,self.ff,q[:,self.ext%(2*self.n)],kx=5,ky=5,s=0)
    def integral(self,q):
        co=dct(q.mean(axis=1)[5:6+self.n],type=1)/self.n;co[[0,-1]]/=2
        return Chebyshev(co).integ(lbnd=-1)
    def div_inverse(self,s):
        d=self.integral(s);k=np.fft.rfft(s,axis=1);k[:,0]=0;k[:,-1]=0;k[:,1:]/=1j*np.arange(1,self.n+1)
        h=np.fft.irfft(k,n=2*self.n,axis=1);n=self.p;z=n[:,:,2];xy=n.copy();xy[:,:,2]=0
        b=np.empty_like(z);good=1-z*z>1e-12;b[good]=d(z[good])/(1-z[good]**2)
        b[~good]=-.5*z[~good]*d.deriv()(z[~good])
        ez=np.array([0.,0.,1.]);return b[:,:,None]*(ez-z[:,:,None]*n)+h[:,:,None]*np.cross(ez,n)

def sph(p):
    z=np.clip(p[:,2],-1,1);r=np.linalg.norm(p[:,:2],axis=1);f=np.arctan2(p[:,1],p[:,0])%(2*np.pi);x=np.arctan2(r,z)
    E=orig.frame(z,f);return z,r,x,f,E

def jets(tab,p,der):
    z,r,x,f,E=sph(p);w=np.column_stack([s.ev(x,f) for s in tab])
    if not der:return w,None
    a=np.column_stack([s.ev(x,f,dx=1) for s in tab]);b=np.column_stack([s.ev(x,f,dy=1) for s in tab])/np.maximum(r[:,None],1e-9)
    bad=r<1e-7
    if np.any(bad):b[bad]=z[bad,None]*np.column_stack([s.ev(x[bad],(f[bad]+np.pi/2)%(2*np.pi),dx=1) for s in tab])
    return w,a[:,:,None]*E[:,None,:,0]+b[:,:,None]*E[:,None,:,1]

class Density:
    def __init__(self,atlas,sc,t,original):
        self.atlas=atlas;self.sc=sc;self.t=t;self.original=original;nn=atlas.p.reshape(-1,3);parts=[]
        for n in np.array_split(nn,max(1,(len(nn)+599)//600)):
            p,j=original(n,t);u,g,h,a,b,d=last.RawGeometry(atlas.axes,p).B@sc.c;w=np.sqrt(u*u+g*g+h*h)
            tr=u/w*(a+d-(a*g*g+2*b*g*h+d*h*h)/w**2);k=u**4*(a*d-b*b)/w**4
            source=w/u**3*(sc.s**2+sc.s*sc.d*tr+sc.d**2*k)
            jac=abs(np.einsum('ni,ni->n',np.cross(j[:,:,0],j[:,:,1]),p));parts.append(source*jac)
        self.m=np.concatenate(parts).reshape(atlas.size);assert self.m.min()>0
        self.volume=float(2*np.pi*atlas.integral(self.m)(1.))
    def world(self,n):
        p,J=self.original(n,self.t);g,x,_=self.sc.metric(p);B=col(joint.local_frame(p))@J
        return col(B)@g@B,x

class Flow:
    def __init__(self,first,last,marks,lam):
        self.src=first;self.end=last;self.p=marks;self.lam=lam;atlas=first.atlas
        target=last.m*(first.volume/last.volume);D=first.m-target;W=atlas.div_inverse(D)
        self.tab=[atlas.spline(W[:,:,i]) for i in range(3)]+[atlas.spline(np.log(first.m)),atlas.spline(np.log(target))]
        F=joint.local_frame(marks);B,_=jets(self.tab,marks,False);rhs=np.cross(marks,B[:,:3])
        # n cross grad(H) = -W iff the tangential gradient of H is n cross W.
        M=[];cand=joint.local_frame(marks).transpose(0,2,1).reshape(-1,3);cent=np.repeat(marks,2,axis=0)
        for p,v in zip(cent,cand):
            z=(marks@v);g=np.exp((marks@p-1.)/lam)[:,None]*(v[None,:]+z[:,None]*p/lam);M.append((col(F)@g[:,:,None]).ravel())
        weight=np.linalg.solve(np.array(M).T,(col(F)@rhs[:,:,None]).ravel())
        self.b=np.sum((weight[:,None]*cand).reshape(-1,2,3),axis=1)
        assert np.max(abs(marks*self.b).sum(axis=1))<1e4
        self.error=np.linalg.norm(self.rhs(0,marks,None)[0],axis=1).max()
    def rhs(self,s,node,D):
        length=np.linalg.norm(node,axis=1);n=node/length[:,None];q,Dq=jets(self.tab,n,D is not None);b=self.b;p=self.p;l=self.lam
        K=np.exp((n@p.T-1.)/l);z=n@b.T;g=K@b+((K*z)@p)/l;A=q[:,:3]+np.cross(n,g)
        # Project the interpolated field back to the exact tangent plane.
        normal=np.einsum('ni,ni->n',A,n);V=A-normal[:,None]*n;m0=np.exp(q[:,3]);m1=np.exp(q[:,4]);den=(1-s)*m0+s*m1;assert den.min()>0
        velocity=V/den[:,None]
        if D is None:return velocity,None
        U=(D-n[:,:,None]*np.einsum('ni,nia->na',n,D)[:,None,:])/length[:,None,None]
        w=Dq[:,:3]@U
        for j in range(U.shape[2]):
            v=U[:,:,j];H=K*(v@p.T)/l;dg=H@b+((H*z+K*(v@b.T))@p)/l
            w[:,:,j]+=np.cross(v,g)+np.cross(n,dg)
        w-=n[:,:,None]*(np.einsum('ni,nia->na',n,w)+np.einsum('ni,nia->na',A,U))[:,None,:]+U*normal[:,None,None]
        dd=np.einsum('ni,nia->na',(1-s)*m0[:,None]*Dq[:,3]+s*m1[:,None]*Dq[:,4],U);w=(w-velocity[:,:,None]*dd[:,None,:])/den[:,None,None]
        return velocity,w
    def apply(self,n,J,steps):
        p=n.copy();D=J.copy();h=1/steps
        for j in range(steps):
            s=j*h;k1,l1=self.rhs(s,p,D);k2,l2=self.rhs(s+h/2,p+h/2*k1,D+h/2*l1)
            k3,l3=self.rhs(s+h/2,p+h/2*k2,D+h/2*l2);k4,l4=self.rhs(s+h,p+h*k3,D+h*l3)
            p+=h/6*(k1+2*k2+2*k3+k4);D+=h/6*(l1+2*l2+2*l3+l4)
            r=np.linalg.norm(p,axis=1);p/=r[:,None];D=(D-p[:,:,None]*np.einsum('ni,nia->na',p,D)[:,None,:])/r[:,None,None]
        return p,D

class CanonicalWorld:
    def __init__(self,flow,clock,rk):
        self.flow=flow;self.clock=clock;self.rk=rk
    def world(self,y):
        n,B=self.clock.inverse(y);p,D=self.flow.apply(n,B,self.rk)
        g,x=self.flow.end.world(p);V=col(joint.local_frame(p))@D
        return col(V)@g@V,x

def cap_bank(u,points,end):
    bank=[]
    for a in u:
        cutoff=max(np.cos(1.02),max(points@a)+2e-8) if end else np.cos(1.02)
        if cutoff<.9999:bank.append((a,float(cutoff)))
    return bank

def cap_fields(n,D,a,cut):
    s=n@a;x=(s-cut)/(1-cut);b=np.zeros_like(x);bp=np.zeros_like(x);sel=x>1e-7
    b[sel]=np.exp(1-1/x[sel]);bp[sel]=b[sel]/(x[sel]**2*(1-cut))
    c=np.cross(a,n);v=b[:,None]*c
    dw=np.stack([np.cross(a,D[:,:,i]) for i in range(D.shape[2])],axis=2)*b[:,None,None]+c[:,:,None]*(bp[:,None,None]*(a@D)[:,None,:])
    return v,dw,b,bp

def cap_chain(n,D,steps,scale=1.):
    p=n;J=D
    if abs(scale)<1e-15:return p,J
    for a,c,alpha in steps:
        _,_,b,bp=cap_fields(p,J,a,c);th=b*alpha*scale;co=np.cos(th);si=np.sin(th)
        def rot(x):return co[:,None]*x+si[:,None]*np.cross(a,x)+((1-co)*(x@a))[:,None]*a
        y=rot(p);J=np.stack([rot(J[:,:,j]) for j in range(J.shape[2])],axis=2)+np.cross(a,y)[:,:,None]*(alpha*scale*bp)[:,None,None]*(a@J)[:,None,:];p=y
    return p,J

def one_step(world,p,D,bank,previous):
    G,_,eig,V=orig.strain(world,p,D);base=max(eig[:,1]);ii=np.argsort(eig[:,1])[-min(64,len(eig)):]
    q=p[ii];J=D[ii];E=joint.local_frame(q);v=np.einsum('nia,na->ni',J,V[ii,:,1])
    grad=[];dx=2e-5
    for k in range(2):
        hp=world.world(orig.unit(q+dx*E[:,:,k]))[0];hm=world.world(orig.unit(q-dx*E[:,:,k]))[0]
        grad.append(np.einsum('ni,nij,nj->n',v,(hp-hm)/(2*dx),v))
    gamma=np.einsum('nij,nj->ni',G[ii],v);mat=[]
    for a,c in bank:
        vel,dv,_,_=cap_fields(q,J,a,c);m=sum(grad[k]*np.einsum('ni,ni->n',vel,E[:,:,k]) for k in range(2))
        m+=2*np.einsum('ni,nia,na->n',gamma,dv,V[ii,:,1]);mat.append(m)
    A=np.array(mat).T;k=len(bank);lp=linprog(np.r_[np.full(2*k,.001),1.],A_ub=np.vstack([np.c_[A,-A,-np.ones(len(ii))],np.r_[np.ones(2*k),0.]]),b_ub=np.r_[-eig[ii,1],.65],bounds=[(0,.16)]*(2*k)+[(1,None)],method='highs')
    if not lp.success:return p,D,previous,[base,base]
    z=lp.x[:k]-lp.x[k:2*k]
    for f in .5**np.arange(6):
        upd=[(a,c,float(zj*f)) for (a,c),zj in zip(bank,z) if abs(zj)>1e-8];n,J=cap_chain(p,D,upd);ev=orig.strain(world,n,J)[2]
        if max(ev[:,1])<base-1e-6:return n,J,previous+upd,[base,max(ev[:,1])]
    return p,D,previous,[base,base]

def main():
    cfg=json.loads(Path(sys.argv[1]).read_text());rt=Path(sys.argv[2]);out=Path(sys.argv[3]);out.mkdir(parents=True,exist_ok=True)
    get=lambda s:np.load(next(rt.rglob(s)));files=[get(x) for x in ('changed-complete-registered-three-integral-movie.npz','complete-three-integral-contact-corrected-spherical-motion.npz','actual-balanced-three-integral-sphere-with-new-positive-registration.npz')]
    par,cur,bal=files;axes=get('analytic-reciprocal-sphere-6-0.npz')['axes'];m=joint.Model(6);m.centers=list(np.split(axes,np.cumsum([2*j+1 for j in range(6)])))
    original=lambda n,t:pair.maps(par,cur,bal,n,t);an,w=joint.quad(cfg['quadrature']);tab=m.tab(an)
    BB=last.RawGeometry(axes,an).B;v=cur['donor'];dc=float(bal['offset']);z=BB@cur['coeff'][0]
    _,_,A,M,_=geo.moments(z,np.zeros_like(z),BB@v,w,0.,0.,True);ref=np.array([M,M*M-4*np.pi*A]);target=float(cur['target'])
    def section(t):
        a=prev.fit_mass(last.mix(t,cur['coeff']),v,tab,w,target)[0]
        return prev.Section(m,a,dc,tab,w,v,ref)
    sc0=section(0.);ids=np.flatnonzero(np.max(bal['weights'],axis=0)>1e-9);nmark=orig.unit(bal['material'][ids]);wt=bal['weights'][:,ids].copy();wt/=wt.sum(axis=1)[:,None]
    charts=[Atlas(g) for g in cfg['grids']]
    for a in charts:a.axes=axes
    rawcl=orig.Clock(orig.Grid(axes,cfg['initial_clock']),sc0);ut=rawcl.forward(nmark)[0];cap=cap_bank(joint.sphere(cfg['caps'])[0],ut,True)
    n=joint.sphere(cfg['work'])[0];g0,x0,_=sc0.metric(n);y,j0=rawcl.forward(n);D=j0@joint.local_frame(n)@col(np.linalg.inv(np.linalg.cholesky(g0)))
    states=[];summary=[];test=[]
    knots=np.linspace(0,1,cfg['stations']);fine=np.unique(np.r_[knots,np.linspace(0,1,cfg['times'])]);marks=nmark.copy()
    for pole in np.array([[0.,0.,1.],[0.,0.,-1.]]):
        if min(np.linalg.norm(marks-pole,axis=1))>1e-5:marks=np.vstack([marks,pole])
    for ng,atlas in enumerate(charts):
        first=Density(atlas,sc0,0.,original)
        for t in fine:
            if ng==0 and min(abs(knots-t))>1e-10:continue
            lastden=first if t==0 else Density(atlas,section(t),t,original);flow=Flow(first,lastden,marks,cfg['kernel']);j=min(len(knots)-2,int(t*(len(knots)-1)));h=(t-knots[j])/(knots[j+1]-knots[j])
            world=CanonicalWorld(flow,rawcl,cfg['rk'][ng])
            if ng==0:
                steps=[];p=y.copy();J=D.copy();hist=[]
                for _ in range(0 if t==0 else cfg['steps']):
                    p,J,steps,row=one_step(world,p,J,cap,steps);hist.append(row)
                    if row[1]>=row[0]-1e-6:break
                states.append(steps);summary.append([t,hist]);(out/'protected-material-moser-hamiltonian-steps.json').write_text(json.dumps([[[a.tolist(),c,v] for a,c,v in s] for s in states]))
                print('CLAMPED AREA TRANSPORT AND TRUE HAMILTONIAN RESPONSE',t,lastden.m.min(),lastden.m.max(),lastden.volume/first.volume,flow.error,len(steps),hist,flush=True)
                continue
            nn=joint.sphere(cfg['test'])[0];gg,xx,_=sc0.metric(nn);uy,B=rawcl.forward(nn);J=B@joint.local_frame(nn)@col(np.linalg.inv(np.linalg.cholesky(gg)))
            uy,J=cap_chain(uy,J,states[j],1-h);uy,J=cap_chain(uy,J,states[j+1],h);n0,B0=rawcl.inverse(uy);np1,J1=flow.apply(n0,B0@J,cfg['rk'][ng]);E=joint.local_frame(np1);H,Y=lastden.world(np1);L=col(E)@J1
            B=col(np.linalg.cholesky(H))@L;sv=np.linalg.svd(B,compute_uv=False);dd=np.linalg.det(B);small=sv[:,1]**2;large=sv[:,0]**2
            pmark,jmark=flow.apply(nmark,joint.local_frame(nmark),cfg['rk'][ng]);diff=np.max(np.linalg.norm(pmark-nmark,axis=1))
            oldH,oldY=lastden.world(nn);L0=col(np.linalg.inv(np.linalg.cholesky(gg)));oe=np.linalg.eigvalsh(col(L0)@oldH@L0)
            test.append([t,small.min(),large.max(),dd.min(),dd.max(),diff,flow.error,oe[:,0].min(),oe[:,1].max(),lastden.volume/first.volume])
            print('INDEPENDENT MATERIALLY FIXED AREA TRANSPORT',test[-1],flush=True)
            if t==1:
                x=first.world(nmark)[1];z=lastden.world(pmark)[1];signed=[]
                for wi,sign in zip(wt,(1,-1)):
                    aa=x-wi@x;bb=z-wi@z;U,sv,V=np.linalg.svd((aa*wi[:,None]).T@bb)
                    signed.append(float(np.sqrt(wi@np.sum(aa*aa+bb*bb,axis=1)-2*(sv[0]+sv[1]+sign*np.linalg.det(U@V)*sv[2]))))
                print('ORIGINAL TRUE ENDPOINT REGISTER SURVIVES THE CLAMPED MATERIAL TRANSPORT',signed,flush=True)
            np.savez_compressed(out/'full-moser-registered-tensor-and-finite-transport-defects.npz',states=np.array(test),marks=nmark,weights=wt)
    a=np.array(test);print('FULL MEASURED RESPONSE OF THE MARK-FIXING MOSER FLOW',a[:,1].min(),a[:,2].max(),a[:,3].min(),a[:,4].max(),a[:,5:7].max(axis=0),flush=True)
if __name__=='__main__':main()
