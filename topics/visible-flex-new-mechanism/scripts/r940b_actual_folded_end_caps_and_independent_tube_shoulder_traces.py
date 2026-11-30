"""Release the physical upper flat fold, both proper cap jets and the actual tube/shoulder interface."""
import numpy as np
from scipy.spatial import cKDTree
from r940b_tilted_blind_cap_and_curved_tube_physical_two_jets import CAP,frozen
from r940b_returned_vertical_spine_and_registered_equal_length_meridians import FOLD
from r940b_normalized_hoops_center_velocity_and_nonplanar_same_material_solve import cloud
from r940b_same_finite_hoops_true_screw_and_principal_curvature_repair import principal_source_points,geometry
from r940_three_gram_components_and_true_all_phase_reach_on_the_large_rounded_shell import measured


def seeds(q):
    a,b,c,d=np.abs(q[FOLD:FOLD+4])
    configs=(('convex-side-both',[-a,b,-c,d]),('opposite-side-both',[a,-b,c,-d]),
             ('planar-both',[0.,0.,0.,0.]),('convex-upper-retain-lower',[-a,b,q[FOLD+2],q[FOLD+3]]),
             ('planar-upper-retain-lower',[0.,0.,q[FOLD+2],q[FOLD+3]]))
    taken=set()
    for name,amps in configs:
        z=q.copy();z[FOLD:FOLD+4]=amps
        if z[FOLD:FOLD+4].tobytes() in taken:continue
        taken.add(z[FOLD:FOLD+4].tobytes());yield name,z


def signed_second(Y,sign):
    n=np.cross(Y[:,1],Y[:,2]);n*=sign/np.linalg.norm(n,axis=1)[:,None]
    return np.sum(n*Y[:,5],axis=1)


@measured('actual_terminal_flat_and_positive_curvature_cap_signs_and_all_three_Gram_components')
def cap_read(surface,q):
    info={}
    for k,rad,xc,sign,i in (('upper',1.16,1.145,1.,0),('lower',.32,.285,-1.,2)):
        angles=np.arccos(np.array([xc,-xc])/rad);flat=k+'-flat'
        yy=surface.six(flat,np.full(2,rad),angles);b=signed_second(yy,sign)
        p=np.arange(83)*2*np.pi/83
        cap_t=np.r_[np.linspace(0.,1.,30),.945,.976,.991,.997]
        t,u=np.meshgrid(cap_t,p,indexing='ij');t=t.ravel();u=u.ravel()
        cap=surface.six(k,t,u);g=frozen(t,u,k)
        B=cap[:,1:3]/np.sqrt(g)[:,:,None];ev=np.linalg.eigvalsh(B@B.swapaxes(1,2))
        near=signed_second(cap,-sign)
        middle=(t>.37)&(t<.63)
        orient=np.sign(np.median(near[middle]));br,bl=q[FOLD+i:FOLD+i+2]
        # A necessary pair sign for this physical cylindrical terminal data.
        info[k]=dict(fold=[br,bl],points=yy[:,0],actual_signed_IIpp=b,
            plane_material_angles=angles,terminal_outward_normal_sign=sign,
            same_terminal_second_form_sign=bool(br*bl<=0.),
            observed_outward_central_shoulder_sign=orient,
            observed_shoulder_sign_compatible=bool(np.all(orient*b>=-1e-12)),
            maximum_cap_Gram=float(np.max(abs(ev-1.))),
            rms_cap_Gram=float(np.sqrt(np.mean((ev-1.)**2))))
    return info


class Port:
    """Independent actual hoop position or transverse derivative at the upper sleeve rim."""
    def __init__(self,harm,sine,radial,velocity):
        self.tag=dict(kind='upper-rim',harm=harm,sine=sine,radial=radial,velocity=velocity)
        self.harm,self.sine,self.radial,self.velocity=harm,sine,radial,velocity

    def six(self,k,t,p):
        t,p=np.asarray(t,float),np.asarray(p,float)
        out=np.zeros((len(t),6,3))
        if k not in ('upper','tube'):return out
        ds=1. if k=='tube' else -CAP
        s=ds*t;h=.68 if k=='tube' else .91*CAP
        u=s/h;inside=abs(u)<1;v=1-u**4
        a=np.where(inside,v**3,0.)
        d=np.where(inside,-12*u**3*v**2/h,0.)
        dd=np.where(inside,(-36*u**2*v**2+96*u**6*v)/h**2,0.)
        if self.velocity: a,d,dd=.13*s*a,.13*(a+s*d),.13*(2*d+s*dd)
        else:a,d,dd=.028*a,.028*d,.028*dd
        d*=ds;dd*=ds*ds
        h=self.harm
        cs=np.cos(h*p);sn=np.sin(h*p)
        val=sn if self.sine else cs
        der=h*(cs if self.sine else -sn)
        if self.radial:
            R=np.stack((np.cos(p),np.sin(p),np.zeros_like(p)),axis=1)
            T=np.stack((-np.sin(p),np.cos(p),np.zeros_like(p)),axis=1)
            F=val[:,None]*R
            Ft=der[:,None]*R+val[:,None]*T
            Ftt=-(1+h*h)*F+2*der[:,None]*T
        else:
            z=np.array([0.,0.,1.]);F=val[:,None]*z;Ft=der[:,None]*z;Ftt=-h*h*F
        return np.stack((a[:,None]*F,d[:,None]*F,a[:,None]*Ft,dd[:,None]*F,d[:,None]*Ft,a[:,None]*Ftt),axis=1)


class Shoulder:
    """A physical angular mode over the full open upper or lower shoulder."""
    def __init__(self,kind,harm,sine,vertical):
        self.tag=dict(kind='full-shoulder',patch=kind,harm=harm,sine=sine,vertical=vertical)
        self.patch,self.harm,self.sine,self.vertical=kind,harm,sine,vertical
    def six(self,k,t,p):
        t,p=np.asarray(t,float),np.asarray(p,float)
        if k!=self.patch:return np.zeros((len(t),6,3))
        z=t*(1-t);dz=1-2*t
        a=.04*64*z**3;d=.04*192*z*z*dz;dd=.04*384*z*(dz*dz-z)
        h=self.harm;cm=np.cos(h*p);sm=np.sin(h*p)
        v,dv=(sm,h*cm) if self.sine else (cm,-h*sm)
        if self.vertical:
            ez=np.array([0.,0.,1.]);F=v[:,None]*ez;G=dv[:,None]*ez;H=-h*h*F
        else:
            er=np.stack((np.cos(p),np.sin(p),np.zeros_like(p)),axis=1)
            ep=np.stack((-np.sin(p),np.cos(p),np.zeros_like(p)),axis=1)
            F=v[:,None]*er;G=dv[:,None]*er+v[:,None]*ep;H=-(1+h*h)*F+2*dv[:,None]*ep
        return np.stack((a[:,None]*F,d[:,None]*F,a[:,None]*G,dd[:,None]*F,d[:,None]*G,a[:,None]*H),axis=1)


def port_fields():
    fields=[Port(k,sine,radial,vel) for k,sine,radial,vel in (
        (2,False,True,False),(2,True,True,False),(2,False,False,False),
        (2,True,False,False),(2,False,True,True),(2,True,True,True),
        (2,False,False,True),(2,True,False,True))]
    fields.extend(Shoulder(side,h,s,z) for side in ('upper','lower') for h,s,z in (
        (0,False,True),(0,False,False),(2,False,True),(2,True,True),(2,False,False),(2,True,False)))
    return fields


def axis_projection(X):
    return np.stack((np.hypot(X[:,0],X[:,1]),X[:,2]),axis=1)


def between(a,tree,cyclic):
    dist,idx=tree.query(a,k=1);i=int(np.argmin(dist));j=int(idx[i])
    ans=dict(distance2=float(dist[i]*dist[i]),source=i,target=j)
    if cyclic:ans['all_phase_radial_height_projection']=True
    return ans


def within(X,tree,normal,rs):
    R=X+rs*normal;dist,ix=tree.query(R,k=2)
    col=(ix[:,0]==np.arange(len(X))).astype(int);d=dist[np.arange(len(X)),col];i=int(np.argmin(d))
    return dict(distance2=float(d[i]*d[i]),source=i,target=int(ix[i,col[i]]))


@measured('all_angles_both_orders_mixed_point_balls_by_exact_radial_height_minimum_on_the_finite_cloud')
def geometry_all_angles(surface,rows):
    old=geometry(surface,rows);rho=old['tau']
    X,N,cap,cn,_=cloud(surface);xx,nn,_=principal_source_points(surface,rows)
    X=np.vstack((X,xx));N=np.vstack((N,nn))
    tree_m=cKDTree(X);tree_s=cKDTree(cap)
    cyl_m=cKDTree(axis_projection(X));cyl_s=cKDTree(axis_projection(cap))
    report=[];maximum=-np.inf
    for sign in (-1,1):
        for kind,row in (('moving-moving',within(X,tree_m,N,sign*rho)),
                ('static-static',within(cap,tree_s,cn,sign*rho)),
                ('moving-center-to-static',between(axis_projection(X+sign*rho*N),cyl_s,True)),
                ('static-center-to-moving',between(axis_projection(cap+sign*rho*cn),cyl_m,True))):
            defect=rho*rho-row['distance2'];maximum=max(maximum,defect)
            report.append(dict(kind=kind,sign=sign,defect=float(defect),**row))
    old['all_phase_finite_source_target_pairs']=report
    old['ball_defect']=float(max(maximum,old['ball_defect']))
    old['passed']=bool(old['passed'] and np.isfinite(maximum) and maximum<=3e-8)
    return old
