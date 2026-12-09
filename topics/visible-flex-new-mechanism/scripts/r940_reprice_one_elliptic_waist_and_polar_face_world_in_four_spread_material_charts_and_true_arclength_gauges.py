"""Change only the material registration of one saved actual elliptic-waist sphere."""
import json,sys
from pathlib import Path
import numpy as np
from scipy.interpolate import CubicSpline
from r940_evaluate_the_complete_analytic_elliptic_waist_and_round_polar_disk_with_its_own_soft_physical_annulus import Ellipse,J,step,Developed,actual


def integrated_step(x):
    # Integral from 0 to x of the clamped quintic smoothstep.
    v=2.5*x**4-3*x**5+x**6
    return J.raw([np.where(x.v<0.,0.,np.where(x.v>1.,(x-.5).q[k],y)) for k,y in enumerate(v.q)])


def radial_axis(r,r0,r1,k,w0,w1):
    c=(r1-k*r0-k*w0/2-w1/2)/(r1-r0-(w0+w1)/2)
    if min(k,c,1.)<=0:raise ValueError('decreasing material radial axis')
    return k*r+(c-k)*w0*integrated_step((r-r0)/w0)+(1-c)*w1*integrated_step((r-r1+w1)/w1)


class Material(Ellipse):
    def __init__(self,shape,variant):super().__init__(shape);self.variant=variant
    def material(self,r,u):
        if self.variant=='original':return super().material(r,u)
        phi,d,dd=self.arcinv(u.v);true=u.lift(phi,d,dd)
        if self.variant=='wide':
            s=((1-step(r,.03,.735))*np.log(self.b/self.a)).exp()
            co=u.cos();sn=u.sin();k=((s*co)**2+sn**2)**.5
            aa=u+(((1-s)*sn*co)/(s*co**2+sn**2)).atan()
            # Angular interpolation follows the actual preceding chart as an orientation-preserving lift.
            p,j,k2=self.arcinv(aa.v)
            return r*k,aa+step(r*k,.02,.795)*(aa.lift(p,j,k2)-aa)
        speed=float(self.variant);r0=.313/speed;r1=.78
        angle=u+step(r,r0,.795)*(true-u)
        x=radial_axis(r,r0,r1,speed/self.a,.055,.08)
        z=radial_axis(r,r0,r1,speed/self.b,.055,.08)
        cc=angle.cos();ss=angle.sin()
        # The two increasing semiaxes produce determinant
        # x' z cos²+ x z' sin²; the first angular lift also has positive derivative.
        rad=((x*cc)**2+(z*ss)**2)**.5
        aa=angle+(((z-x)*ss*cc)/(x*cc**2+z*ss**2)).atan()
        return rad,aa


def prefix(theta,a):
    return CubicSpline(theta,np.r_[a,a[:1]],bc_type='periodic').antiderivative()


def registered(E,G,r,angles,width,nq):
    knots=np.linspace(0,2*np.pi,nq+1);grid=knots[:-1]
    W=actual(E,G,np.full(nq,r),grid,width)
    v=np.linalg.norm(W[:,2],axis=1);T=W[:,2]/v[:,None]
    vr=np.sum(T*W[:,4],axis=1);vtheta=np.sum(T*W[:,5],axis=1)
    dT=(W[:,5]-vtheta[:,None]*T)/v[:,None]
    dd=(np.sum(W[:,4]**2,axis=1)-vr**2)/v-np.sum(dT*W[:,3],axis=1)
    A=prefix(knots,v);B=prefix(knots,vr);C=prefix(knots,dd)
    K=A(knots);period=K[-1];Pr=B(knots[-1]);Prr=C(knots[-1])
    if np.min(np.diff(K))<=0:raise ValueError('angular quadrature loses monotonicity')
    target=period*angles/(2*np.pi);idx=np.clip(np.searchsorted(K,target,side='right')-1,0,nq-1)
    lo=knots[idx].copy();hi=knots[idx+1].copy();p=np.interp(target,K,knots);ap=A.derivative()
    for _ in range(14):
        d=A(p)-target
        if np.max(abs(d))<1e-13:break
        lo=np.where(d<0,p,lo);hi=np.where(d>0,p,hi);u=p-d/ap(p)
        p=np.where((u>=lo)&(u<=hi),u,(lo+hi)/2)
    w=actual(E,G,np.full(len(p),r),p,width);old=w.copy()
    a=np.linalg.norm(w[:,2],axis=1);tt=w[:,2]/a[:,None]
    ar=np.sum(tt*w[:,4],axis=1);at=np.sum(tt*w[:,5],axis=1)
    pr=(angles*Pr/(2*np.pi)-B(p))/a;pu=period/(2*np.pi*a)
    hrr=C(p)+(np.sum(tt*w[:,3],axis=1)-np.sum(T[0]*W[0,3]))
    prr=(angles*Prr/(2*np.pi)-hrr-2*ar*pr-at*pr*pr)/a
    pru=(Pr/(2*np.pi)-(ar+at*pr)*pu)/a
    puu=-at*pu*pu/a
    w[:,1]=old[:,1]+pr[:,None]*old[:,2];w[:,2]=pu[:,None]*old[:,2]
    w[:,3]=old[:,3]+2*pr[:,None]*old[:,4]+(pr*pr)[:,None]*old[:,5]+prr[:,None]*old[:,2]
    w[:,4]=pu[:,None]*(old[:,4]+pr[:,None]*old[:,5])+pru[:,None]*old[:,2]
    w[:,5]=(pu*pu)[:,None]*old[:,5]+puu[:,None]*old[:,2]
    return w,np.stack([p,pr,pu,prr,pru,puu],axis=1),np.max(abs(ap(p)/a-1.))


def gram(W):
    T=W[:,1:3];a=T@T.transpose(0,2,1);N=np.cross(T[:,0],T[:,1]);N/=np.linalg.norm(N,axis=1)[:,None]
    b=np.einsum('ni,nki->nk',N,W[:,3:]);B=b[:,[0,1,1,2]].reshape(-1,2,2)
    iv=np.linalg.inv(np.linalg.cholesky(a))
    return a,np.max(abs(np.linalg.eigvalsh(iv@B@iv.transpose(0,2,1))))


def main():
    c=json.loads(Path(sys.argv[1]).read_text());d=np.load(sys.argv[2]);out=Path(sys.argv[3]);out.mkdir(exist_ok=True,parents=True)
    G=Developed(d['meridian_arclength'],d['angle'],d['position_radial_jet']);width=float(d['width']);records=[]
    for vi,variant in enumerate(c['registrations']):
        E=Material(d['shape'],variant);rows=[];jets=[];maps=[];means=[];selected=[]
        rad=np.unique(np.r_[np.linspace(.002,1.,c['radial_levels']),np.linspace(.66,.835,51)])
        nn=c['true_angular_count'];u0=np.arange(nn)*2*np.pi/nn;u1=np.mod(u0+.341*2*np.pi/nn,2*np.pi)
        for r in rad:
            raw=actual(E,G,np.full(nn,r),u0,width);w,j,qe=registered(E,G,r,u0,width,c['quadrature'])
            fine,jj,qq=registered(E,G,r,u1,width,c['refined_quadrature']);raw1=actual(E,G,np.full(nn,r),u1,width)
            a,_=gram(raw);a1,_=gram(raw1);b,_=gram(w);b1,km=gram(fine)
            m0=np.linalg.inv(np.linalg.cholesky(a.mean(axis=0)));m1=np.linalg.inv(np.linalg.cholesky(b.mean(axis=0)))
            v0=np.linalg.eigvalsh(m0@a1@m0.T);v1=np.linalg.eigvalsh(m1@b1@m1.T)
            az=float(np.ptp(b1[:,1,1])/b1[:,1,1].mean())
            rows.append([r,float(abs(v0-1).max()),float(abs(v1-1).max()),az,km,max(qe,qq),
                         np.max(abs(b1[:,0,0]/b1[:,0,0].mean()-1)),np.max(abs(b1[:,0,1]))])
            jets.append(fine);maps.append(jj);means.append(b.mean(axis=0))
            if .55<r<.85 and len(rows)%13==0:
                w2,j2,err=registered(E,G,r,u1,width,c['quadrature'])
                selected.append(np.max(abs(w2-fine),axis=(0,2)))
        R=np.array(rows);rep=dict(variant=variant,raw_peak=float(R[:,1].max()),registered_peak=float(R[:,2].max()),
              worst_radius=float(R[np.argmax(R[:,2]),0]),angular_length_relative_range=float(R[:,3].max()),
              principal_curvature=float(R[:,4].max()),arc_primitive_integrand_error=float(R[:,5].max()),
              maximum_relative_Gr_r=float(R[:,6].max()),independent_quadrature_six=np.max(selected,axis=0).tolist())
        print('ACTUAL_SAME_ELLIPTIC_WORLD_REGISTRATION',json.dumps(rep),flush=True);records.append(rep)
        np.savez_compressed(out/f'actual-elliptic-polar-registration-{vi}.npz',material_radius=rad,material_angle=u1,
              world_six=np.asarray(jets),inverse_angular_six=np.asarray(maps),radial_tensor=np.asarray(means),diagnostics=R,
              variant=variant,shape=d['shape'],width=d['width'])
        (out/'summary.json').write_text(json.dumps(records,indent=2))
if __name__=='__main__':main()
