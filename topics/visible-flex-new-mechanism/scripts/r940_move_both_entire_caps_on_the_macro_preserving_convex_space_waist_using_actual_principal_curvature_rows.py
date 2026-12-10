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
        g,l,lp,_,T,_,_,_=self.w.rim(th)
        if t==0:
            zeros=np.zeros((len(th),3))
            return zeros,zeros.copy(),zeros.copy(),g,-1j*T,0.
        th=th%(2*np.pi);S=self.S0(th)
        ang=th.copy()
        # Bracketed bisection in the true normal polar angle.
        lo=np.zeros_like(th);hi=np.full_like(th,2*np.pi)
        for _ in range(60):
            ang=.5*(lo+hi)
            v=(1-t)*self.r0(ang)+t*self.r1(ang)-S
            hi=np.where(v>=0,ang,hi);lo=np.where(v<0,ang,lo)
        if max(abs(v))>2e-10:raise ArithmeticError(('bisecting arclength',max(abs(v)),self.origper,self.tarper))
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
        self.scale=np.array([2*np.pi/waist.per,2*np.pi/waist.per,1.])
        self.pos*=self.scale;self.P*=self.scale;self.Q*=self.scale;self.S*=self.scale;self.xrim*=self.scale[0]
        p0,q0,_,_=w.tangent(ys,th)
        e0=np.stack((p0*self.scale,q0*self.scale),axis=2)
        self.H=np.linalg.inv(np.linalg.cholesky(e0@e0.swapaxes(2,3)))
        self.sections=[];wave=np.exp(1j*np.outer(th,b.mode))*np.where(b.cs,-1j,1);wr=wave.real;w1=(1j*b.mode*wave).real
        br=b.rad(y)[:,3:];d1=b.rad(y,1)[:,3:];d2=b.rad(y,2)[:,3:];k=b.q
        for i in range(len(y)):
            ids=np.flatnonzero((br[i]!=0)|(d1[i]!=0)|(d2[i]!=0));cols=(ids[:,None]*len(k)+np.arange(len(k))).ravel();axes=np.tile(b.ax,len(ids))
            b0,b1,b2=(u[i,ids,None] for u in (br,d1,d2));rr=r[i];u=rr**k;uy=k*rr**(k-1)*ry[i];uyy=k*(k-1)*rr**(k-2)*ry[i]**2+k*rr**(k-1)*ryy[i]
            fv=b0*u;fy=b1*u+b0*uy;fyy=b2*u+2*b1*uy+b0*uyy
            W=(fv,fy/aa[i],fv/rr,(fyy-fy*ap[i]/aa[i])/aa[i]**2,(fy/rr-fv*ry[i]/rr**2)/aa[i],-b.mode**2*fv/rr**2+fy*ry[i]/(aa[i]**2*rr))
            self.sections.append((cols,axes,[(X[None,:,:]*ang[:,None,:]).reshape(len(th),-1)*self.scale[axes] for X,ang in zip(W,(wr,wr,w1,wr,w1,wr))]))
    def station(self,i,x,jac=False):
        ids,ax,F=self.sections[i];c=x[ids]
        V=np.stack([np.column_stack([z[:,ax==a]@c[ax==a] for a in range(3)]) for z in F],axis=1)
        pos=self.pos[i]+V[:,0];P=self.P[i]+V[:,1];Q=self.Q[i]+V[:,2];S=self.S[i]+V[:,3:6]
        E=np.stack((P,Q),axis=1);G=E@E.swapaxes(1,2);N=np.cross(Q,P);area=norm(N)
        if area.min()<1e-9:raise ArithmeticError('degenerate cap')
        N/=area[:,None];B=np.einsum('nij,nj->ni',S,N)
        Bmat=np.stack((B[:,[0,1]],B[:,[1,2]]),axis=1)
        L=np.linalg.inv(np.linalg.cholesky(G));ks,u=np.linalg.eigh(L@Bmat@L.swapaxes(1,2));relative=self.H[i]@G@self.H[i].swapaxes(1,2);ev=np.linalg.eigvalsh(relative);raw=relative-np.eye(2)
        stat=(pos,N,ks,ev,area,raw)
        if not jac:return stat
        if not len(ids):return stat,np.zeros((0,0)),np.zeros(0),ids
        ph=P[:,ax];qh=Q[:,ax];fy,ft=F[1:3];M=np.stack((2*fy*ph,np.sqrt(2)*(fy*qh+ft*ph),2*ft*qh),axis=1)
        e=np.stack((raw[:,0,0],np.sqrt(2)*raw[:,0,1],raw[:,1,1]),axis=1)
        WG=1+np.minimum(2,np.sqrt(np.sum(e*e,axis=1)));h=self.H[i];a,b,c=(v[:,None] for v in (h[:,0,0],h[:,1,0],h[:,1,1]))
        mg=np.stack((a*a*M[:,0],np.sqrt(2)*a*b*M[:,0]+a*c*M[:,1],b*b*M[:,0]+np.sqrt(2)*b*c*M[:,1]+c*c*M[:,2]),axis=1)
        A=[(mg*WG[:,None,None]).reshape(-1,len(ids))];rhs=[(e*WG[:,None]).ravel()]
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
def check_derivative(c,x):
    v=np.sin(.421+np.arange(c.nc)*.69);v/=np.linalg.norm(v);h=2e-6
    err=[0.,0.];counts=[0,0]
    for i in range(1,len(c.y)-1,2):
        stat,A,_,ids=c.station(i,x,True)
        if not len(ids):continue
        plus=c.station(i,x+h*v);minus=c.station(i,x-h*v)
        def pack(g):return np.stack((g[:,0,0],np.sqrt(2)*g[:,0,1],g[:,1,1]),axis=1)
        base=pack(stat[-1]);w=1+np.minimum(2,np.linalg.norm(base,axis=1));p=(pack(plus[-1])-pack(minus[-1]))*w[:,None]/(2*h);pred=A@v[ids];n=p.size
        err[0]=max(err[0],float(np.max(abs(pred[:n]-p.ravel()))/(1+abs(p).max())));counts[0]+=n
        k=stat[2]
        for j in (0,1):
            shape=ROLL*abs(k[:,j]);ok=np.flatnonzero(shape>.92)
            if not len(ok):continue
            w=3*np.maximum(.15,np.minimum(3,(shape[ok]-.92)/.08))
            p=w*ROLL*(abs(plus[2][ok,j])-abs(minus[2][ok,j]))/(2*h)
            err[1]=max(err[1],float(np.max(abs(pred[n:n+len(ok)]-p))/(1+abs(p).max())));counts[1]+=len(ok);n+=len(ok)
    print('FROZEN TRUE GRAM AND FOCAL JVP',json.dumps(dict(errors=err,rows=counts)),flush=True)
    if max(err)>3e-5:raise ArithmeticError(('full physical jacobian',err,counts))
def sampled_geometry(c,x,rows=False):
    xyz=[];normal=[];sites=[];local=0.;geomrows=[];mirror=0.
    for i in range(len(c.y)):
        X,N,k,ev,area,raw=c.station(i,x)
        height=(ROLL*abs(N[:,2])-X[:,2])/ROLL
        mirror=max(mirror,height.max());local=max(local,ROLL*abs(k).max())
        if i%2==0:
            ids=np.arange(0,len(c.th),2);xyz.append(X[ids]);normal.append(N[ids]);sites.extend((i,int(j)) for j in ids)
    for z in np.linspace(0,HALF,5):
        xyz.append(np.column_stack((xy(c.xrim),np.full(len(c.th),z))))
        normal.append(np.column_stack((xy(c.nrim),np.zeros(len(c.th)))));sites.extend([None]*len(c.th))
    X=np.concatenate(xyz);N=np.concatenate(normal);tree=cKDTree(X);candidates=[];ordinary=0.
    for a in range(0,len(X),160):
        for j,near in enumerate(tree.query_ball_point(X[a:a+160],2*ROLL)):
            i=a+j;ids=np.asarray(near,dtype=int);d=X[ids]-X[i];ds=np.sum(d*d,axis=1);ok=ds>1.e-14
            if not ok.any():continue
            ids=ids[ok];d=d[ok];ds=ds[ok];dot=d@N[i];b=2*ROLL*dot/ds;ordinary=max(ordinary,abs(b).max())
            if rows:
                take=np.flatnonzero((abs(b)>.986)&(ds>.04**2))
                if len(take):
                    j=take[np.argmax(abs(b[take]))];dd=d[j];s=ds[j];sg=np.sign(b[j]);v=2*ROLL*sg*(N[i]/s-2*dot[j]*dd/s**2)
                    candidates.append((abs(b[j])-.986,i,ids[j],-v,2*ROLL*sg*dd/s,v,np.zeros(3)))
    gap,jj=cKDTree(X-ROLL*N).query(X+ROLL*N);opp=float(gap.min()/(2*ROLL))
    if rows:
        for i in np.where(gap<2*ROLL*(1-2e-6))[0]:
            j=jj[i];w=((X[j]-ROLL*N[j])-(X[i]+ROLL*N[i]))/max(gap[i],1e-12)
            candidates.append((1-gap[i]/(2*ROLL),i,j,w/(2*ROLL),w/2,-w/(2*ROLL),w/2))
        cache={}
        def at(site,v,q):
            if site is None:return [],[]
            i,j=site;ids,axes,F=c.sections[i]
            if not len(ids):return [],[]
            if (i,j) not in cache:
                p=c.P[i,j]+np.bincount(axes,weights=F[1][j]*x[ids],minlength=3)
                t=c.Q[i,j]+np.bincount(axes,weights=F[2][j]*x[ids],minlength=3)
                n=np.cross(t,p);n/=np.linalg.norm(n);E=np.array([p,t]);cache[i,j]=(n,np.linalg.solve(E@E.T,E))
            n,L=cache[i,j];l=L@q
            return ids,F[0][j]*v[axes]-(l[0]*F[1][j]+l[1]*F[2][j])*n[axes]
        for val,i,j,vi,ni,vj,nj in sorted(candidates,key=lambda e:-e[0])[:140]:
            ai,di=at(sites[i],vi,ni);aj,dj=at(sites[j],vj,nj)
            if not len(ai) and not len(aj):continue
            g=np.zeros(c.nc);np.add.at(g,np.asarray(ai,dtype=int),di);np.add.at(g,np.asarray(aj,dtype=int),dj)
            ids=np.flatnonzero(g);geomrows.append((ids,g[ids],val))
    defect=max(0.,local-.992,ordinary-.994,1.-opp-1.e-6,mirror)
    return dict(focal=float(local),ordinary=float(ordinary),opposite=float(opp),mirror=float(mirror),defect=float(defect)),geomrows
def geometric_direction(c,x,damp,eta):
    B=sparse.lil_matrix((c.nc,c.nc));z=np.zeros(c.nc)
    for i in range(len(c.y)):
        st,A,e,ids=c.station(i,x,True)
        if not len(ids):continue
        X,N,k=st[:3];n=3*len(c.th);mat=[eta*A[:n]];rhs=[eta*e[:n]]
        for j in (0,1):
            m=ROLL*abs(k[:,j]);ix=np.flatnonzero(m>.92);w=3*np.maximum(.15,np.minimum(3,(m[ix]-.92)/.08))
            active=m[ix]>.983
            if active.any():
                mat.append(A[n:n+len(ix)][active]/w[active,None]);rhs.append(m[ix][active]-.983)
            n+=len(ix)
        F=c.sections[i][2];ax=c.sections[i][1];h=(ROLL*abs(N[:,2])-X[:,2])/ROLL
        act=np.where(h>-.0005)[0]
        if len(act):
            fy=F[1][act];ft=F[2][act];EE=[]
            for j in act:
                P=c.P[i,j]+np.bincount(ax,weights=F[1][j]*x[ids],minlength=3);Q=c.Q[i,j]+np.bincount(ax,weights=F[2][j]*x[ids],minlength=3);E=np.array([P,Q]);EE.append(np.linalg.solve(E@E.T,E[:,2]))
            l=np.array(EE);dn=-(l[:,0,None]*fy+l[:,1,None]*ft)*N[act][:,ax]
            mat.append(np.sign(N[act,2])[:,None]*dn-F[0][act]*(ax==2)[None,:]/ROLL);rhs.append(h[act]+.0005)
        V=np.vstack(mat);a=np.concatenate(rhs);B[np.ix_(ids,ids)]+=V.T@V;z[ids]-=V.T@a
    _,pairs=sampled_geometry(c,x,True)
    for ids,g,e in pairs:
        if len(ids):
            B[np.ix_(ids,ids)]+=np.outer(g,g)*3;z[ids]-=3*g*e
    B=B.tocsc();s=1/np.sqrt(np.maximum(B.diagonal(),1e-12));D=sparse.diags(s)
    return s*splu((D@B@D+damp*sparse.eye(c.nc)).tocsc()).solve(s*z)
def run(root,out):
    out.mkdir(exist_ok=True);world,=root.rglob('frozen-closed-polynomial-cap-and-mass.npz');w=World(world);waist=Waist(w);ns,mm=20,13
    ys=np.r_[0.,(np.arange(73)+.414)/73,1-1e-6];th=2*np.pi*(np.arange(157)+.337)/157
    yh=np.r_[0.,(np.arange(137)+.177)/137,1-1e-7];uh=2*np.pi*(np.arange(241)+.479)/241
    parent,=root.rglob('actual-moving-waist-caps-1.npz');saved=np.load(parent)
    if float(saved['t'])!=.15 or int(saved['ns'])!=ns or int(saved['mm'])!=mm:raise ValueError('wrong saved endpoint')
    x=saved['world'].copy();history=[];t=.15
    for jj,tt in enumerate((0.,.05,.15)):
        oldx=np.zeros_like(x) if jj==0 else np.load(next(root.rglob('actual-moving-waist-caps-'+str(jj-1)+'.npz')))['world']
        b=Cap(w,waist,yh,uh,tt,ns,mm);price=b.audit(oldx,True);print('EXACT INITIAL FULL METRIC REPRICE',tt,json.dumps(price,separators=(',',':')),flush=True)
        if jj==0 and price['peak']>1e-8:raise ArithmeticError(('true initial tensor mismatch',price))
    c=Cap(w,waist,ys,th,t,ns,mm);held=Cap(w,waist,yh,uh,t,ns,mm);check_derivative(c,x)
    g,_=sampled_geometry(held,x);p=held.audit(x);eta=.012;damp=3e-4;solvebank=c
    print('RESTORED HELD UPPER AND MIRROR GEOMETRY',json.dumps(g),flush=True)
    for it in range(28):
        if g['defect']<=1e-7:eta=max(.18,eta)
        dx=geometric_direction(solvebank,x,damp,eta);accepted=False
        for j in range(10):
            a=2.**-j;v=x+a*dx
            try:
                q=held.audit(v)
                if q['min_normalized_area']<=.30:continue
                ng,_=sampled_geometry(held,v)
            except (ArithmeticError,np.linalg.LinAlgError):continue
            if g['defect']>1.e-7:ok=ng['defect']<g['defect']*(1-1e-4) and q['peak']<=max(.12,p['peak']+.004)
            else:ok=ng['defect']<=1.e-7 and q['peak']<p['peak']*(1-1e-6)
            if ok:
                x=v;p=q;g=ng;damp=max(1e-7,damp/2);accepted=True
                row=dict(it=it,alpha=a,true_gram=p,geometry=g,eta=eta);history.append(row)
                np.savez_compressed(out/'actual-cap-015-geometry-return.npz',world=x,t=t,ns=ns,mm=mm,waist=[waist.R,waist.b,waist.d,waist.a])
                print('ACTUAL SAVED .15 GEOMETRY STEP',json.dumps(row,separators=(',',':')),flush=True);break
        if not accepted:
            solvebank=held
            damp*=8
            if g['defect']>1.e-7:eta=max(.0005,eta*.5)
            if damp>10:break
    price=held.audit(x,True);p2=Cap(w,waist,np.r_[0.,(np.arange(183)+.211)/183,1-1.2e-7],2*np.pi*(np.arange(307)+.467)/307,t,ns,mm)
    fine=p2.audit(x,True);fg,_=sampled_geometry(p2,x)
    tail=dict(t=t,steps=len(history),held=price,independent=fine,independent_geometry=fg)
    print('FINAL INDEPENDENT .15 TRUE GRAM AND TUBE',json.dumps(tail,separators=(',',':')),flush=True)
    (out/'actual-cap-015-geometry-and-three-gram.json').write_text(json.dumps(dict(history=history,final=tail),separators=(',',':')))
if __name__=='__main__':run(*map(Path,sys.argv[1:3]))
