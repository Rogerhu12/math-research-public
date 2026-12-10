"""Continue the actual fifth caps on a constant-perimeter moving convex waist whose material macro is independent of all interior coefficients."""
import sys,json
from pathlib import Path
import numpy as np
from numpy.polynomial import chebyshev as ch
from scipy import sparse
from scipy.interpolate import CubicSpline
from scipy.special import ellipe
from scipy.sparse.linalg import splu
from scipy.spatial import cKDTree
from r940_solve_the_complete_two_cap_linearized_three_Gram_problem_with_nonplanar_material_waist_loads_on_the_actual_fifth_sphere import World,Bank,herm,xy,HALF
from r940_evaluate_both_complete_finite_caps_clamped_to_the_nonplanar_rectifying_waist_of_the_fifth_sphere import positions,primitive
ROLL=.207808
def norm(x):return np.sqrt(np.einsum('...i,...i->...',x,x))
def vec(z):return np.concatenate((xy(z),np.zeros(z.shape+(1,))),axis=-1)
def curve(w,u,n):return np.concatenate([w.curve(k,n) for k in np.array_split(u,max(1,(len(u)+2047)//2048))])
class Waist:
    def __init__(self,w,ng=16384):
        self.w=w;u=np.arange(ng)*2*np.pi/ng;cs=curve(w,u,1)
        self.S0,self.per=primitive(abs(cs));self.R=.225;self.b=.110;self.d=.02
        self.a=(self.per-2*np.pi*self.R)/(4*ellipe(1-self.d**2))-self.b
        self.u0=u.copy()
        for _ in range(6):
            v=curve(w,self.u0,1);a=curve(w,self.u0,2);kp=(v.conj()*a).imag/abs(v)**2
            self.u0-=np.angle(v*np.exp(-1j*(u+np.pi/2)))/kp
        v=curve(w,self.u0,1);a=curve(w,self.u0,2);rho0=abs(v)**3/(v.conj()*a).imag
        self.rho0=CubicSpline(np.linspace(0,2*np.pi,ng+1),np.r_[rho0,rho0[0]],bc_type='periodic')
        self.r0,self.origper=primitive(rho0);g,self.rho1=self.support(u);self.r1,self.tarper=primitive(self.rho1)
        off=self.u0-u
        self.inv=CubicSpline(np.linspace(0,2*np.pi,ng+1),np.r_[off,off[0]],bc_type='periodic')
    def support(self,ang):
        co=np.cos(ang);si=np.sin(ang);f=np.hypot(co,self.d*si);g=np.hypot(si,self.d*co)
        h=self.R+self.a*f+self.b*g
        ht=(1-self.d**2)*si*co*(-self.a/f+self.b/g)
        rho=self.R+self.d**2*(self.a/f**3+self.b/g**3)
        return (h+1j*ht)*np.exp(1j*ang),rho
    def jets(self,th,t):
        g,l,lp,*_=self.w.rim(th);th=th%(2*np.pi);S=self.S0(th)
        ang=th.copy()
        # Monotone safeguarded Newton in the true normal polar angle.
        lo=np.zeros_like(th);hi=np.full_like(th,2*np.pi)
        for _ in range(30):
            v=(1-t)*self.r0(ang)+t*self.r1(ang)-S;rho=(1-t)*self.rho0(ang)+t*self.support(ang)[1]
            if max(abs(v))<5e-14:break
            hi=np.where(v>=0,ang,hi);lo=np.where(v<0,ang,lo);nexta=ang-v/rho
            ang=np.where((nexta>=lo)&(nexta<=hi),nexta,.5*(lo+hi))
        if max(abs(v))>2e-10:raise ArithmeticError(('inverting arclength',max(abs(v))))
        base=curve(self.w,ang+self.inv(ang),0);g1,r1=self.support(ang);rho=(1-t)*self.rho0(ang)+t*r1
        nu=np.exp(1j*ang);T=1j*nu;X=(1-t)*base+t*g1
        return vec(X-g),vec(T*l-self.w.curve(th,1)),vec(T*lp-nu*l**2/rho-self.w.curve(th,2)),X,nu,float(max(abs(v)))
class Cap:
    def __init__(self,w,waist,ys,th,t,ns,mm):
        self.w=w;self.W=waist;self.y=ys;self.th=th;self.t=t;self.bank=Bank(w,ns,mm);self.nc=self.bank.nc
        # The source and target waist share the two genuine mirror axes, but all half-turn Cartesian modes remain free.
        b=self.bank;y=ys;s=1-y**4;r=np.sqrt(s);m=w.mass(y);d=y**6+s*m*m
        iy=np.minimum((len(w.mcoef)*y).astype(int),len(w.mcoef)-1)
        mc=ch.chebder(w.mcoef.T,axis=0)*2*len(w.mcoef);my=ch.chebval(2*(len(w.mcoef)*y-iy)-1,mc[:,iy],tensor=False)
        ry=-2*y**3/r;ryy=-6*y*y/r-4*y**6/r**3
        aa=2*np.sqrt(d)/r;dp=6*y**5-4*y**3*m**2+2*s*m*my;ap=aa*(dp/(2*d)-ry/r)
        EX=np.exp(1j*np.outer(w.k,th));circle=np.exp(1j*th);a=herm(w.H,y);ay=herm(w.H,y,1);ayy=herm(w.H,y,2)
        A=a@EX+circle;Ay=ay@EX;Ayy=ayy@EX;At=(a*(1j*w.k))@EX+1j*circle;Ayt=(ay*(1j*w.k))@EX;Att=(a*(-w.k*w.k))@EX-circle
        co=np.cos(np.outer(w.vertical_k,th));si=np.sin(np.outer(w.vertical_k,th));z=herm(w.Z,y);zy=herm(w.Z,y,1);zyy=herm(w.Z,y,2)
        B=z[:,1:]@co;By=zy[:,1:]@co;Byy=zyy[:,1:]@co;Bt=-(z[:,1:]*w.vertical_k)@si;Byt=-(zy[:,1:]*w.vertical_k)@si;Btt=-(z[:,1:]*w.vertical_k**2)@co
        Y=y[:,None];S=s[:,None];R=r[:,None];Ry=ry[:,None];Ryy=ryy[:,None];Z=z[:,:1]+S*B;Zy=zy[:,:1]-4*Y**3*B+S*By;Zyy=zyy[:,:1]-12*Y**2*B-8*Y**3*By+S*Byy;Zt=S*Bt;Zyt=-4*Y**3*Bt+S*Byt
        def make(x,z):return np.concatenate((xy(x),z[...,None]),axis=-1)
        fy=make(Ry*A+R*Ay,2*m[:,None]+7*Y**6*Z+Y**7*Zy);ft=make(R*At,Y**7*Zt)
        fyy=make(Ryy*A+2*Ry*Ay+R*Ayy,2*my[:,None]+42*Y**5*Z+14*Y**6*Zy+Y**7*Zyy)
        fyt=make(Ry*At+R*Ayt,7*Y**6*Zt+Y**7*Zyt);ftt=make(R*Att,Y**7*S*Btt)
        V,Vt,Vtt,self.xrim,self.nrim,self.inverse=waist.jets(th,t);chi=(1-y**3)**3;cy=-9*y*y*(1-y**3)**2;cyy=-18*y*(1-y**3)**2+54*y**4*(1-y**3)
        def ex(x):return x[:,None,None]
        self.pos=positions(w,y,th)+ex(chi)*V
        fy+=ex(cy)*V;ft+=ex(chi)*Vt;fyy+=ex(cyy)*V;fyt+=ex(cy)*Vt;ftt+=ex(chi)*Vtt
        self.P=fy/ex(aa);self.Q=ft/ex(r)
        self.S=np.stack((fyy/ex(aa**2)-fy*ex(ap/aa**3),fyt/ex(aa*r)-ft*ex(ry/(aa*r*r)),ftt/ex(r*r)+fy*ex(ry/(aa*aa*r))),axis=2)
        self.sections=[];wave=np.exp(1j*np.outer(th,b.mode))*np.where(b.cs,-1j,1);wr=wave.real;w1=(1j*b.mode*wave).real
        br=b.rad(y)[:,3:];d1=b.rad(y,1)[:,3:];d2=b.rad(y,2)[:,3:];k=b.q
        for i in range(len(y)):
            ids=np.flatnonzero((br[i]!=0)|(d1[i]!=0)|(d2[i]!=0));cols=(ids[:,None]*len(k)+np.arange(len(k))).ravel();axes=np.tile(b.ax,len(ids))
            b0,b1,b2=(u[i,ids,None] for u in (br,d1,d2));rr=r[i];u=rr**k;uy=k*rr**(k-1)*ry[i];uyy=k*(k-1)*rr**(k-2)*ry[i]**2+k*rr**(k-1)*ryy[i]
            fv=b0*u;fy=b1*u+b0*uy;fyy=b2*u+2*b1*uy+b0*uyy
            W=(fv,fy/aa[i],fv/rr,(fyy-fy*ap[i]/aa[i])/aa[i]**2,(fy/rr-fv*ry[i]/rr**2)/aa[i],-b.mode**2*fv/rr**2+fy*ry[i]/(aa[i]**2*rr))
            self.sections.append((cols,axes,[(X[None,:,:]*ang[:,None,:]).reshape(len(th),-1) for X,ang in zip(W,(wr,wr,w1,wr,w1,wr))]))
    def station(self,i,x,jac=False):
        ids,ax,F=self.sections[i];c=x[ids]
        V=np.stack([np.column_stack([z[:,ax==a]@c[ax==a] for a in range(3)]) for z in F],axis=1)
        pos=self.pos[i]+V[:,0];P=self.P[i]+V[:,1];Q=self.Q[i]+V[:,2];S=self.S[i]+V[:,3:6]
        E=np.stack((P,Q),axis=1);G=E@E.swapaxes(1,2);N=np.cross(Q,P);area=norm(N)
        if area.min()<1e-9:raise ArithmeticError('degenerate cap')
        N/=area[:,None];B=np.einsum('nij,nj->ni',S,N)
        Bmat=np.stack((B[:,[0,1]],B[:,[1,2]]),axis=1)
        L=np.linalg.inv(np.linalg.cholesky(G));ks,u=np.linalg.eigh(L@Bmat@L.swapaxes(1,2));ev=np.linalg.eigvalsh(G);raw=G-np.eye(2)
        stat=(pos,N,ks,ev,area,raw)
        if not jac:return stat
        if not len(ids):return stat,np.zeros((0,0)),np.zeros(0),ids
        ph=P[:,ax];qh=Q[:,ax];fy,ft=F[1:3];M=np.stack((2*fy*ph,np.sqrt(2)*(fy*qh+ft*ph),2*ft*qh),axis=1)
        e=np.stack((raw[:,0,0],np.sqrt(2)*raw[:,0,1],raw[:,1,1]),axis=1)
        WG=1+np.minimum(2,np.sqrt(np.sum(e*e,axis=1)));A=[(M*WG[:,None,None]).reshape(-1,len(ids))];rhs=[(e*WG[:,None]).ravel()]
        target=.985;shape=ROLL*abs(ks)
        sub=np.linalg.solve(G,E@S.swapaxes(1,2)).swapaxes(1,2);v=L.swapaxes(1,2)@u
        for j in (0,1):
            ok=np.flatnonzero(shape[:,j]>.92)
            if not len(ok):continue
            a,b=v[ok,0,j],v[ok,1,j];mix=np.stack((a*a,2*a*b,b*b),axis=1)
            Z=mix[:,0,None]*F[3][ok]+mix[:,1,None]*F[4][ok]+mix[:,2,None]*F[5][ok]
            link=np.einsum('ni,nij->nj',mix,sub[ok]);Z=(Z-link[:,0,None]*fy[ok]-link[:,1,None]*ft[ok])*N[ok][:,ax]
            met=M[ok,0]*mix[:,0,None]+M[ok,1]*(mix[:,1,None]/np.sqrt(2))+M[ok,2]*mix[:,2,None]
            weight=3*np.maximum(.15,np.minimum(3,(shape[ok,j]-.92)/.08));ee=np.maximum(0,shape[ok,j]-target)
            A.append((Z-met*ks[ok,j,None])*(ROLL*np.sign(ks[ok,j])*weight)[:,None]);rhs.append(weight*ee)
        return stat,np.concatenate(A),np.concatenate(rhs),ids
    def audit(self,x,balls=False):
        acc=peak=focal=0.;ar=np.inf;obj=0.;points=[];normals=[]
        for i in range(len(self.y)):
            X,N,k,ev,area,G=self.station(i,x);err=np.sum(G*G,axis=(1,2));m=ROLL*abs(k);focal=max(focal,m.max());peak=max(peak,abs(ev-1).max());ar=min(ar,area.min());acc+=err.sum()
            obj+=np.sum(err*(1+np.minimum(2,np.sqrt(err)))**2)+np.sum(9*np.maximum(0,m-.985)**2*np.maximum(.15,np.minimum(3,(m-.92)/.08))**2)
            if balls and i%2==0:points.append(X[::2]);normals.append(N[::2])
        out=dict(peak=float(peak),focal=float(focal),rms=float(np.sqrt(acc/(len(self.y)*len(self.th)))),min_normalized_area=float(ar),merit=float(obj/(len(self.y)*len(self.th))),waist_inverse=self.inverse)
        if balls:
            x=np.concatenate(points);n=np.concatenate(normals);flip=np.array([1,1,-1]);X=np.r_[x,x*flip];N=np.r_[n,n*flip]
            for vz in np.linspace(-HALF,HALF,7):
                X=np.r_[X,np.column_stack((xy(self.xrim),np.full(len(self.th),vz)))];N=np.r_[N,np.column_stack((xy(self.nrim),np.zeros(len(self.th))))]
            k=cKDTree(X);ordinary=0.
            for begin in range(0,len(X),150):
                for j,row in enumerate(k.query_ball_point(X[begin:begin+150],2*ROLL)):
                    i=begin+j;d=X[row]-X[i];ds=np.sum(d*d,axis=1);ok=ds>1e-15
                    if ok.any():ordinary=max(ordinary,np.max(2*ROLL*abs(d[ok]@N[i])/ds[ok]))
            gaps=cKDTree(X-ROLL*N).query(X+ROLL*N)[0];out.update(ordinary_near_ratio=float(ordinary),minimum_opposite_centers_over_2r=float(np.min(gaps)/(2*ROLL)),sampled_diameter_upper_about_origin=float(2*np.max(norm(X))))
        return out
    def direction(self,x,damp):
        B=sparse.lil_matrix((self.nc,self.nc));z=np.zeros(self.nc)
        for i in range(len(self.y)):
            stat,A,e,c=self.station(i,x,True)
            if len(c):B[np.ix_(c,c)]+=A.T@A;z[c]-=A.T@e
        B=B.tocsc();s=1/np.sqrt(np.maximum(B.diagonal(),1e-12));D=sparse.diags(s)
        return s*splu((D@B@D+damp*sparse.eye(self.nc)).tocsc()).solve(s*z)
def run(root,out):
    out.mkdir(exist_ok=True);world,=root.rglob('frozen-closed-polynomial-cap-and-mass.npz');w=World(world);waist=Waist(w);ns,mm=20,13
    ys=np.r_[0.,(np.arange(73)+.414)/73,1-1e-6];th=2*np.pi*(np.arange(157)+.337)/157
    yh=np.r_[0.,(np.arange(137)+.177)/137,1-1e-7];uh=2*np.pi*(np.arange(241)+.479)/241
    x=np.zeros(Bank(w,ns,mm).nc);history=[]
    for step,t in enumerate((.05,.15,.3,.5,.70,.85,1.)):
        c=Cap(w,waist,ys,th,t,ns,mm);held=Cap(w,waist,yh,uh,t,ns,mm);alpha=1.;damping=3e-5;start=c.audit(x)
        for it in range(7):
            here=c.audit(x);dx=c.direction(x,damping);accepted=False
            for j in range(9):
                a=2.**-j;v=x+a*dx
                try:o=c.audit(v)
                except (ArithmeticError,np.linalg.LinAlgError):continue
                if o['merit']<here['merit']*(1-1e-7) and o['min_normalized_area']>.30:
                    x=v;accepted=True;damping=max(1e-8,damping/2);break
            if not accepted:damping*=20
            if damping>1:break
        fin=c.audit(x);hp=held.audit(x,True)
        row=dict(t=t,spans=ns,angular_order=mm,columns=c.nc,initial=start,final_work=fin,independent=hp)
        np.savez_compressed(out/('actual-moving-waist-caps-'+str(step)+'.npz'),world=x,t=t,ns=ns,mm=mm,waist=[waist.R,waist.b,waist.d,waist.a])
        history.append(row);print('FIFTH COMPLETE CAP AND ITS MACRO WAIST',json.dumps(row,separators=(',',':')),flush=True)
    (out/'full-caps-on-a-fixed-macro-waist.json').write_text(json.dumps(history,separators=(',',':')))
if __name__=='__main__':run(*map(Path,sys.argv[1:3]))
