"""Local radial Hessian corrections at true physical curvature peaks and the neighboring full rule."""
import numpy as np
from scipy import sparse
from r940c_full_exact_reference_and_broad_upper_cap_spatial_controls import target,L,UPPER
from r940_three_gram_components_and_true_all_phase_reach_on_the_large_rounded_shell import measured
from r940b_same_finite_hoops_true_screw_and_principal_curvature_repair import real_principal


BOUNDS={'tube':(0.,L),'upper':(0.,1.),'lower':(0.,1.),'upper-flat':(1.13,UPPER),'lower-flat':(1.e-6,.32)}


def label_bank(world,small,tau):
    peaks=[]
    for k,t,p,g in small:
        Y=world.six(k,t,p);_,S=real_principal(Y);val=np.max(abs(S),axis=1)*tau
        centres=[]
        for i in np.argsort(val)[::-1]:
            if len(centres)>=3 or val[i]<.92:break
            lo,hi=BOUNDS[k];a=t[i];b=p[i]
            if any(abs(a-x)<.035*(hi-lo) and abs(np.sin((b-y)/2))<.16 for x,y in centres):continue
            centres.append((a,b));peaks.append((float(val[i]),k,a,b))
    return sorted(peaks,reverse=True)[:8]


@measured('C_actual_parent_principal_labels_and_refined_neighborhoods_kept_in_all_trial_grids')
def neighborhood(world,small,tau):
    starts=label_bank(world,small,tau);blocks=[]
    for _,k,a,b in starts:
        lo,hi=BOUNDS[k];x=np.linspace(-1,1,17);v=np.unique(np.r_[0.,np.sign(x)*abs(x)**2])
        tt,pp=np.meshgrid(np.unique(np.clip(a+.025*(hi-lo)*v,lo,hi)),b+.24*v,indexing='ij')
        tt=tt.ravel();pp=pp.ravel()%(2*np.pi);blocks.append((k,tt,pp,target(k,tt,pp)))
    return blocks,starts


def prod(a,b):
    x,t,xp,tt,tp,pp=a;y,v,yp,vv,vp,yy=b
    return (x*y,t*y+x*v,xp*y+x*yp,tt*y+2*t*v+x*vv,tp*y+t*yp+xp*v+x*vp,pp*y+2*xp*yp+x*yy)


def mask(x,dx,dd):
    s=np.maximum(0.,1-x*x)
    f=s**4;d=-8*x*s**3;d2=48*x*x*s*s-8*s**3
    return f,d*dx,d2*dx**2+d*dd


def fields(t,p,rec):
    _,a,b,h,v,f0,f1,f2=rec;dt=t-a;phi=p-b
    p0=np.sin(phi);p1=np.cos(phi);z=0*t
    x,xt,xtt=mask(dt/h,1/h,0.)
    u=2*np.sin(phi/2)/v;w,wp,wpp=mask(u,np.cos(phi/2)/v,-np.sin(phi/2)/(2*v))
    radial=(x,xt,z,xtt,z,z);ang=(w,z,wp,z,z,wpp)
    window=prod(radial,ang);tv=(dt,1+z,z,z,z,z);pv=(p0,z,p1,z,z,-p0)
    def factor(q,s):return tuple(s*a for a in q)
    return (prod(window,factor(prod(tv,tv),f0/2)),prod(window,factor(prod(tv,pv),f1)),
            prod(window,factor(prod(pv,pv),f2/2)),prod(radial,factor(prod(tv,tv),f0/2)))


class LocalAugment:
    def __init__(self,base,records):
        self.base=base;self.records=records;self.size=base.size+4*len(records)
    def at(self,k,t,p):
        old=self.base.at(k,t,p);cols=[[] for _ in old]
        for rec in self.records:
            if k!=rec[0]:
                for a in cols:a.extend([np.zeros(len(t))]*4)
                continue
            for jet in fields(t,p,rec):
                for a,v in zip(cols,jet,strict=True):a.append(v)
        if not self.records:return old
        return [sparse.hstack((q,sparse.csr_matrix(np.column_stack(a))),format='csr') for q,a in zip(old,cols,strict=True)]


@measured('C_zero_first_jet_radial_principal_Hessian_centers_and_explicit_curvature_repair_offers')
def augment(world,base,blocks,c,tau):
    centers=label_bank(world,blocks,tau);records=[];data=[]
    for val,k,t,p in centers:
        lo,hi=BOUNDS[k]
        for width in (.008,.023):
            h=min(width*(hi-lo),.48*(t-lo),.48*(hi-t))
            if h<=4.e-6:continue
            Y=world.six(k,np.array([t]),np.array([p]))[0];delta=Y[0]-c;P=delta/np.linalg.norm(delta)
            T=Y[1:3];G=T@T.T;chol=np.linalg.cholesky(G)
            N=np.cross(T[0],T[1]);N/=np.linalg.norm(N);nu=N@P
            if abs(nu)<.06:continue
            II=(Y[3:]@N)[[0,1,1,2]].reshape(2,2)
            inv=np.linalg.inv(chol);S=inv@II@inv.T;s,V=np.linalg.eigh(S)
            H=chol@(V*np.clip(s,-.968/tau,.968/tau))@V.T@chol.T-II
            fac=np.array([G[0,0],np.sqrt(G[0,0]*G[1,1]),G[1,1]])/abs(nu)
            records.append((k,t,p,h,.23 if width<.01 else .46,*fac))
            data.append(H.ravel()[[0,1,3]]/(nu*fac))
    sp=LocalAugment(base,records);out=[]
    for j in range(len(records)):
        co=np.zeros((sp.size,4));index=base.size+4*j;co[index:index+3,0]=data[j]
        out.append((co,dict(affine_radius=True,local_exact_at_single_center=j)))
        if abs(data[j][0])>0:
            q=np.zeros_like(co);q[index+3,0]=data[j][0]
            out.append((q,dict(affine_radius=True,whole_latitude_second_radial=j)))
    if data:
        q=np.zeros((sp.size,4))
        for j,hess in enumerate(data):
            if j%2==0:q[base.size+4*j:base.size+4*j+3,0]=hess
        out.append((q,dict(affine_radius=True,combined_separated_centers=True)))
    return sp,records,out
