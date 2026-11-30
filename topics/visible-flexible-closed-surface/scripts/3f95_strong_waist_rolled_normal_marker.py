"""World P/P_r/P_u/P_rr/P_ru/P_uu on the analytic R395 rolled annulus with normal marks."""
import argparse,importlib.util,json
from pathlib import Path
import numpy as np

def load(name):
    s=importlib.util.spec_from_file_location(name,Path(__file__).with_name(name+'.py'))
    m=importlib.util.module_from_spec(s);s.loader.exec_module(m);return m

F=load('3f95_r262_waist_rolled_field')
R=load('3f95_r262_waist_rolled_seam_jets')
J=load('3f95_short_waist_complete_metric_jets')
TAU=2*np.pi
def times(s,v):return s[...,None]*v
def sincos(x):return np.sin(x),np.cos(x)

class MarkedCollar:
    def __init__(self,roll=None):
        self.roll=roll if roll is not None else R.Rolled()
        self.height=1.25*(1-.045+2*.045**2/7)

    def coords(self,rr,angle):
        roll=self.roll;r0=R.R0
        x=angle.copy()
        for j in range(10):
            xm=x%TAU;data=roll.ode.sol(xm.ravel()).reshape((4,)+x.shape)
            a=data[0]+TAU*np.floor(x/TAU)
            th=R.A0*np.sin(3*x);th1=3*R.A0*np.cos(3*x)
            st,ct=sincos(th)
            w=np.hypot(ct,th1)
            tensor=(ct*ct+2*th1*th1)*st-9*ct*th
            beta=-roll.k*tensor/(roll.lam*w**3)
            weight_der=(-ct*st*th1-9*th*th1)/(w*w)
            tensor_der=ct*th1*(ct*ct-2*st*st+2*th1**2-9)-27*st*th1*th
            bp=-(roll.k/w)**2*(tensor_der-3*tensor*weight_der)/(w*w*roll.lam)
            v=(rr-r0)*(rr+r0)/(r0+np.sqrt(r0*r0+(1+beta**2)*(rr-r0)*(rr+r0)))
            jac=r0+v*(1-bp+beta**2)
            residual=a+np.arctan2(-beta*v,r0+v)-angle
            if np.max(abs(residual))<3e-15:break
            x-=residual*((r0+v*(1+beta**2))*roll.k)/(w*jac)
        if np.max(abs(residual))>5e-13 or np.min(jac)<.22:raise ArithmeticError('rolled material inverse')
        return x,a,v,jac,data

    def bare(self,r,u):
        rr,angle=np.meshgrid(r,u,indexing='ij')
        if np.min(rr)<1-2e-14 or np.max(rr)>R.R0+2e-14:raise ValueError('true material annulus 1..1.02 required')
        x,a,v,den,data=self.coords(rr,angle)
        gamma=data[1:].transpose(1,2,0)-self.roll.center
        roll=self.roll;T,N,B,w,_=R.sphere(x)
        e=(-N+roll.lam*B)/roll.k;n=np.cross(e,T)
        xi=F.Jet(x,1.,0.);ell=(3*xi).sin()*R.A0;d=(3*xi).cos()*(3*R.A0)
        c,s=ell.cos(),ell.sin();wj=(c*c+d*d).sqrt()
        bj=-roll.k*((c*c+2*d*d)*s-9*c*ell)/(roll.lam*wj*wj*wj)
        k,w=roll.k,wj.x;rate=k/w
        beta=bj.x;bp=rate*bj.d;bpp=rate**2*(bj.dd-bj.d*wj.d/w)
        eu=T+times(roll.lam*beta,n)
        na=-roll.lam*(times(beta,e)+T)
        naa=-roll.lam*(times(bp,e)+times(beta,eu)+k*N)
        st,ct=sincos(angle-a);er=times(ct,e)+times(st,T);et=-times(st,e)+times(ct,T)
        gr=beta*ct+st;gu=rr*(ct-beta*st);cur=roll.lam/den
        base=[gamma+times(v,e-times(beta,T)),er,times(rr,et),times(cur*gr**2,n),
              et+times(cur*gr*gu,n),-times(rr,er)+times(cur*gu**2,n)]
        # Invert the material differential in the frame at the original seam label.
        def inv(dx,dy):
            da=(beta*dx+dy)/den
            return da,dx-v*beta*da
        ar,vr=inv(ct,st);au,vu=inv(-rr*st,rr*ct)
        qxx=-R.R0+v*(2*bp-1);qxy=v*(beta-bpp)
        def second(dx,dy,ai,vi,aj,vj):
            ai2=ai*aj;cross=ai*vj+vi*aj
            return inv(dx-qxx*ai2-beta*cross,dy-qxy*ai2-(1-bp)*cross)[0]
        arr=second(0.,0.,ar,vr,ar,vr)
        aru=second(-st,ct,ar,vr,au,vu)
        auu=second(-rr*ct,-rr*st,au,vu,au,vu)
        nod=[n,times(ar,na),times(au,na),times(ar**2,naa)+times(arr,na),
             times(ar*au,naa)+times(aru,na),times(au**2,naa)+times(auu,na)]
        return base,nod

    @staticmethod
    def bump(r,u,upper):
        rr,az=np.meshgrid(r,u,indexing='ij');s,c=sincos(az)
        er=np.stack([c,s,rr*0],axis=-1);et=np.stack([-s,c,rr*0],axis=-1)
        vals=[times(rr,er),er,times(rr,et),er*0,et,-times(rr,er)]
        J.marker(1 if upper else 4,vals)
        return [x[...,2].copy() for x in vals]

    def six(self,r,u,h=0.,upper=True,mark=True):
        r=np.atleast_1d(r);u=np.atleast_1d(u);zsign=-1 if upper else 1
        p,n=self.bare(r,u-h)
        co,si=np.cos(h),np.sin(h)
        def rigid(x):
            return np.stack([co*x[...,0]-si*x[...,1],si*x[...,0]+co*x[...,1],zsign*x[...,2]],axis=-1)
        p=list(map(rigid,p));p[0][...,2]+=(self.height if upper else -self.height)
        if mark:
            n=[zsign*rigid(z) for z in n];b,br,bu,brr,bru,buu=self.bump(r,u,upper)
            nn,nr,nu,nrr,nru,nuu=n
            d=[times(b,nn),times(br,nn)+times(b,nr),times(bu,nn)+times(b,nu),
               times(brr,nn)+2*times(br,nr)+times(b,nrr),
               times(bru,nn)+times(br,nu)+times(bu,nr)+times(b,nru),
               times(buu,nn)+2*times(bu,nu)+times(b,nuu)]
            p=[x+y for x,y in zip(p,d)]
        return p

def fixture():
    m=MarkedCollar();rr=np.array([1.0005,1.009,1.0108,1.0115,1.0147,1.01975])
    u=np.array([.0003,.0011,np.pi/3,2*np.pi/3+.0009,np.pi,5.63]);h=1e-6
    fd=peak=cur=0.;identity=0.
    for phase in (0.,.168,np.pi/3):
        for upper in (True,False):
            p,v,w,a,b,d=m.six(rr,u,phase,upper)
            xm=m.six(rr-h,u,phase,upper);xp=m.six(rr+h,u,phase,upper)
            ym=m.six(rr,u-h,phase,upper);yp=m.six(rr,u+h,phase,upper)
            for jj,ii,exact in [(xp[0],xm[0],v),(yp[0],ym[0],w),(xp[1],xm[1],a),(yp[1],ym[1],b),(yp[2],ym[2],d)]:
                fd=max(fd,float(np.max(abs((jj-ii)/(2*h)-exact))))
            dot=lambda v,w:np.sum(v*w,axis=-1)
            h0,br,bu,*_=m.bump(rr,u,upper);bu=bu/rr[:,None]
            strain=np.stack([dot(v,v)-1-br**2,dot(v,w)/rr[:,None]-br*bu,dot(w,w)/rr[:,None]**2-1-bu**2],axis=-1)
            peak=max(peak,float(np.max((abs(strain[...,0]+strain[...,2])+np.hypot(strain[...,0]-strain[...,2],2*strain[...,1]))/2)))
            n=np.cross(v,w);n=n/np.linalg.norm(n,axis=-1,keepdims=True)
            metric=np.stack([dot(v,v),dot(v,w),dot(v,w),dot(w,w)],axis=-1).reshape(v.shape[:2]+(2,2))
            form=np.stack([dot(n,a),dot(n,b),dot(n,b),dot(n,d)],axis=-1).reshape(metric.shape)
            cur=max(cur,float(np.max(abs(np.linalg.eigvals(np.linalg.solve(metric,form))))))
            raw,normal=m.bare(rr,u-phase);_,nr,nu,*_=normal
            for i,j,old in ((1,1,0),(1,2,1),(2,2,2)):
                ni=normal[i];nj=normal[j]
                rhs=(-1 if upper else 1)*h0*(dot(ni,raw[j])+dot(nj,raw[i]))
                div=rr[:,None]**(int(i==2)+int(j==2))
                identity=max(identity,float(np.max(abs(strain[...,old]-(rhs+h0*h0*dot(ni,nj))/div))))
    if fd>3e-5 or identity>3e-13 or peak>3.1e-8:raise ValueError((fd,peak,cur,identity))
    return dict(analytic_six_fd=fd,full_marked_gram_sample=peak,normal_graph_identity=identity,max_abs_curvature_sample=cur)
if __name__=='__main__':print(json.dumps(fixture()),flush=True)
