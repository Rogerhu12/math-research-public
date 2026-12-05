"""A posteriori inverse enclosures for the finite periodic biquintic center.

Real data at a material point and the pullback Jacobian on its neighborhood
certify the inverse image of a complete box in height and normal angle.
"""
import numpy as np
from math import comb
import r939_enclose_the_actual_wide_native_biquintic_center_and_its_six_support_traces_on_every_source_cell_meeting_the_initial_bridge as lower
ar=lower.ar;I=ar.I;stack=lower.stack
def image(W,r):
    X,T,U,A,M,C=W;raw=ar.cross(U,T);area=ar.length(raw);N=raw/area[...,None]
    nh=(N[...,0].sq()+N[...,1].sq()).sqrt()
    n=N[...,:2]/nh[...,None];tx=-n[...,1];ty=n[...,0]
    def tangent(v):return v[...,0]*tx+v[...,1]*ty
    def normal(v):return v[...,0]*n[...,0]+v[...,1]*n[...,1]
    def normder(v):return (v-N*ar.dot(N,v)[...,None])/area[...,None]
    nt=normder(ar.cross(M,T)+ar.cross(U,A));nu=normder(ar.cross(C,T)+ar.cross(U,M))
    X=X-r*N;T=T-r*nt;U=U-r*nu
    pt=tangent(nt)/nh;pu=tangent(nu)/nh
    zt=T[...,2];zu=U[...,2];j=zt*pu-zu*pt
    p=-N[...,2]/nh
    dt=-nt[...,2]/nh+N[...,2]*normal(nt)/nh.sq()
    du=-nu[...,2]/nh+N[...,2]*normal(nu)/nh.sq()
    k=(pu*dt-pt*du)/j;b=(zt*du-zu*dt)/j
    rho=(zt*tangent(U)-zu*tangent(T))/j
    h=normal(X)
    return (X[...,2],n,zt,zu,pt,pu),stack((h,p,k,tangent(X),b,rho),axis=-1)




def derivative(a,axis):
    if axis==0:return (a.l.shape[0]-1)*(a[1:]-a[:-1])
    return (a.l.shape[1]-1)*(a[:,1:]-a[:,:-1])
def basis(x,k):
    a=[I(np.ones_like(x.l))]
    for j in range(k):
        left=x*a[-1];b=[(I(1)-x)*a[0]]
        b.extend(x*v+(I(1)-x)*w for v,w in zip(a,a[1:]))
        a=b+[left]
    return a
def bound_surface(w,i,j,s,u):
    # s,u are normalized coordinates of a closed subrectangle, restricted to
    # this particular native cell. Centering the physical positions precedes
    # all Bernstein differences to limit the error in second derivatives.
    c,ref,ds,du=lower.controls2(w,i,j)
    b={(0,0):c}
    for k in range(1,4):
        for v in range(k+1):
            t=k-v
            b[t,v]=derivative(b[t-1,v],0) if t else derivative(b[0,v-1],1)
    sm=I(s.mid());um=I(u.mid());sw=(s-sm).absup();uw=(u-um).absup()
    bs=[basis(sm,k) for k in range(6)];bu=[basis(um,k) for k in range(6)]
    result=[]
    for a,d in ((0,0),(1,0),(0,1),(2,0),(1,1),(0,2)):
        cell=b[a,d];mid=I(np.zeros_like(ref.l))
        for l,sj in enumerate(bs[5-a]):
            for k,uj in enumerate(bu[5-d]):
                mid=mid+cell[l,k]*(sj*uj)[...,None]
        spread=I(b[a+1,d].absup().max(axis=(0,1)))*sw[...,None]+I(b[a,d+1].absup().max(axis=(0,1)))*uw[...,None]
        z=ar.inflate(mid,spread);glob=lower.hull(cell)
        z=I(np.maximum(z.l,glob.l),np.minimum(z.h,glob.h))
        for _ in range(a):z=z/ds
        for _ in range(d):z=z/du
        result.append(z+ref if a+d==0 else z)
    return result


def clamp(a):return I(np.maximum(0,np.minimum(1,a.l)),np.maximum(0,np.minimum(1,a.h)))
class Inverse:
    def __init__(self,w,r=.30):
        self.w=w;self.r=I(r);self.f=lower.yaw.receiver.old.ports
    def proposal(self,z,phi):
        w=self.w;Z=z.mid();s=np.clip(Z-.015,w.grid[0],w.grid[-1])
        target=w.pilot_phi[0]+(phi-w.pilot_phi[0])%(2*np.pi)
        u=np.interp(target,w.pilot_phi,w.pilot)
        for _ in range(34):
            H,(zz,zt,zu,pt,pu,J),p=self.f.from_jet(w.raw(s,u),.30)
            dz=zz-Z;da=np.angle(np.exp(1j*(p-phi)))
            if max(abs(dz).max(),abs(da).max())<3e-12:break
            ds=(pu*dz-zu*da)/J;du=(zt*da-pt*dz)/J
            fac=np.maximum(1,np.maximum(abs(ds)/.036,abs(du)/.22))
            s=np.clip(s-ds/fac,w.grid[0],w.grid[-1]);u-=du/fac
        return s,u,zt,zu,pt,pu,J
    def physical(self,s,u):
        w=self.w
        ix=np.clip(np.searchsorted(w.grid,s.l,side='left')-1,0,len(w.grid)-2)
        iy=np.clip(np.searchsorted(w.grid,s.h,side='right')-1,0,len(w.grid)-2)
        r0=I(u.l)/I(w.du);r1=I(u.h)/I(w.du)
        ua=np.floor(r0.l).astype(int);ub=np.floor(r1.h).astype(int)
        shape=s.l.shape+(6,3);low=np.full(shape,np.inf);high=np.full_like(low,-np.inf)
        for t in range(int((iy-ix).max())+1):
            ii=np.minimum(ix+t,iy)
            for i in np.unique(ii):
                common=ii==i;ds=I(w.grid[i+1])-I(w.grid[i])
                for k in range(int((ub-ua)[common].max())+1):
                    use=common&(ua+k<=ub);j=ua[use]+k
                    if not len(j):continue
                    ss=clamp((s[use]-w.grid[i])/ds);uu=clamp(u[use]/w.du-I(j))
                    v=stack(bound_surface(w,int(i),j%w.count,ss,uu),axis=1)
                    low[use]=np.minimum(low[use],v.l);high[use]=np.maximum(high[use],v.h)
        if not(np.isfinite(low).all() and np.isfinite(high).all()):raise ArithmeticError('Uncovered proposed material rectangle')
        W=I(low,high)
        return image([W[:,k] for k in range(6)],self.r)
    def enclose(self,z,phi,nx,ny,angle_width):
        # phi proposes a numerical inverse only. (nx,ny) encloses the exact
        # central unit direction and angle_width bounds its signed displacement.
        s,u,zt,zu,pt,pu,J=self.proposal(z,phi)
        M=np.stack((pu/J,-zu/J,-pt/J,zt/J),axis=-1)
        mid,_=self.physical(I(s),I(u));zz,n,*_=mid
        ang=n[...,1]*nx-n[...,0]*ny
        f0=zz-z;f1=ang+I(-angle_width,angle_width)
        ss=-(I(M[:,0])*f0+I(M[:,1])*f1);uu=-(I(M[:,2])*f0+I(M[:,3])*f1)
        rs=ar.UP(2.5*ss.absup()+3e-10);ru=ar.UP(2.5*uu.absup()+3e-10)
        a=I(-rs,rs);b=I(-ru,ru)
        dx=I(s)+a;dy=I(u)+b
        if dx.l.min()<self.w.grid[0] or dx.h.max()>self.w.grid[-1]:raise ArithmeticError('A proposed inverse reaches a native-domain end')
        (v,d,zt,zu,pt,pu),H=self.physical(dx,dy)
        cosine=d[...,0]*nx+d[...,1]*ny
        if cosine.l.min()<=0:raise ArithmeticError('Two inverse angular branches conflict')
        p=pt*cosine;w=pu*cosine
        A=I(M[:,0]);B=I(M[:,1]);C=I(M[:,2]);D=I(M[:,3])
        S=ss+(I(1)-A*zt-B*p)*a+(-A*zu-B*w)*b
        U=uu+(-C*zt-D*p)*a+(I(1)-C*zu-D*w)*b
        valid=(S.l>=a.l)&(S.h<=a.h)&(U.l>=b.l)&(U.h<=b.h)&((A*D-B*C).l>0)
        # Brouwer supplies a root for each target, and the previously certified
        # global height/normal chart supplies uniqueness. Shrink once more.
        if np.any(valid):
            sr=I(s[valid])+S[valid];ur=I(u[valid])+U[valid]
            _,tight=self.physical(sr,ur)
            H.l[valid]=np.maximum(H.l[valid],tight.l);H.h[valid]=np.minimum(H.h[valid],tight.h)
        return H,valid
