"""Release the actual inherited spatial components and full tilted meridian in one small affine physical system."""
import numpy as np
from r940c_full_exact_reference_and_broad_upper_cap_spatial_controls import reference
from scipy import sparse
from scipy.optimize import linprog
from r940b_distributed_Gauss_two_jet_and_complete_normal_circle_spatial_projection import Field
from r940c_shared_material_space_over_both_upper_joins_and_the_entire_constricted_sleeve import SurfaceSpace
from r940c_complete_meridian_tilt_rate_and_principal_curvature_intervals import Profile,ControlCircle
from r940c_real_tilt_rate_control_and_the_retained_noncircular_spatial_field import Distal
from r940c_affine_physical_radius_at_a_fixed_spherical_map_and_its_finite_curvature_cones import align,cone_values
from r940b_same_finite_hoops_true_screw_and_principal_curvature_repair import real_principal
from r940_three_gram_components_and_true_all_phase_reach_on_the_large_rounded_shell import SCIENCE,measured


class ShoulderSecant:
    """Replace the actual radial curvature on a central strip, with unmodified material neighborhoods on both ends."""
    def __init__(self,body,anchor,span,width,control):
        self.body=body;self.anchor=anchor;self.span=span;self.width=width;self.control=control
    def difference(self,t,p):
        ref=reference('upper',t,p) if self.control is None else self.control.six('upper',t,p)
        return self.body.six('upper',t,p)-ref
    def six(self,k,t,p):
        out=np.zeros((len(t),6,3))
        if k!='upper':return out
        d=t-self.anchor;inside=abs(d)<self.width
        if not np.any(inside):return out
        d=d[inside];t=t[inside];p=p[inside];pu,ip=np.unique(p,return_inverse=True)
        span=self.span;a=self.anchor
        lo=self.difference(np.full_like(pu,a-span),pu)[ip]
        hi=self.difference(np.full_like(pu,a+span),pu)[ip]
        slope=(hi-lo)/(2*span);scale=((d+span)/(2*span))[:,None]
        linear=lo[:,(0,2,5)]+scale[:,None,:]*(hi-lo)[:,(0,2,5)]
        jet=-self.difference(t,p)
        jet[:,0]+=linear[:,0];jet[:,1]+=slope[:,0];jet[:,2]+=linear[:,1]
        jet[:,4]+=slope[:,2];jet[:,5]+=linear[:,2]
        half=.52*self.width
        v=np.clip((abs(d)-half)/(self.width-half),0.,1.)
        dv=np.sign(d)/(self.width-half);free=(abs(d)>half)
        w=1-v**3*(10+v*(-15+6*v))
        wt=-30*v*v*(1-v)**2*dv*free
        wtt=-60*v*(1-v)*(1-2*v)*dv**2*free
        y=w[:,None,None]*jet
        y[:,1]+=wt[:,None]*jet[:,0]
        y[:,3]+=2*wt[:,None]*jet[:,1]+wtt[:,None]*jet[:,0]
        y[:,4]+=wt[:,None]*jet[:,2]
        out[inside]=y
        return out


class Bank:
    def __init__(self,arr,body):
        self.fields=[]
        for k in ('retained_tilt_Cglobal_','Cglobal_'):
            for i in range(1 if k.startswith('retained') else 3):
                j=str(i);sp=SurfaceSpace(arr[k+'breaks_'+j],int(arr[k+'count_'+j]))
                self.fields.append(Field(sp,arr[k+'shape_'+j]))
        lo,hi,self.distal=arr['distal_guide_parameters'];self.field=Distal(lo,hi)
        ps=Profile(arr['controlled_rate_cuts']);co=arr['controlled_rate_coefficients']
        self.start=ControlCircle(ps,co,int(arr['controlled_center_cells']))
        weights=ps.matrices(ps.cuts[-1:])[0][0]
        z=np.linspace(0.,1.,len(co));self.secants=[];self.rates=[]
        profiles=[('tilt amplitude',-.28*co),('tilt amplitude positive',.25*co)]
        for j in (1,2,3):
            for kind,b in (('cos',np.cos(j*np.pi*z)),('sin',np.sin(j*np.pi*z))):
                h=.75*co*b;h-=weights*(weights@h)/(weights@weights)
                profiles.append((f'fixed terminal tilt {kind} {j}',h))
        for name,d in profiles:
            self.rates.append((name,d.copy()));self.secants.append(ControlCircle(ps,co+d,int(arr['controlled_center_cells'])))
        self.base_count=9*len(self.fields)+3+len(self.secants)+2
        self.strips=[ShoulderSecant(body,.53125,span,width,control)
                     for control in (None,self.start) for span,width in ((.045,.16),(.085,.24),(.14,.32))]
        self.count=self.base_count+len(self.strips)
    def jet(self,k,t,p):
        vec=[]
        for f in self.fields:
            V=f.six(k,t,p)
            for source in range(3):
                for destination in range(3):
                    a=np.zeros_like(V);a[:,:,destination]=V[:,:,source];vec.append(a)
        v=self.field.six(k,t,p)[:,:,0]*self.distal
        for j in range(3):
            a=np.zeros(v.shape+(3,));a[:,:,j]=v;vec.append(a)
        original=self.start.six(k,t,p)
        for w in self.secants:vec.append(w.six(k,t,p)-original)
        for ang in (-.47,.47):
            c,s=np.cos(ang),np.sin(ang);q=np.array([[c,-s,0],[s,c,0],[0,0,1.]])
            vec.append(self.start.six(k,t,p-ang)@q.T-original)
        vec.extend(v.six(k,t,p) for v in self.strips)
        return np.stack(vec,axis=-1)
    def apply(self,k,t,p,q):
        # Contract old spline channels without allocating the full bank on a large physical geometry grid.
        result=np.zeros((len(t),6,3));j=0
        for f in self.fields:
            a=q[j:j+9].reshape(3,3);j+=9
            if np.any(a):result+=f.six(k,t,p)@a
        if np.any(q[j:j+3]):result+=self.field.six(k,t,p)[:,:,0,None]*(self.distal*q[j:j+3])
        j+=3;original=self.start.six(k,t,p)
        for w,gain in zip(self.secants,q[j:j+len(self.secants)],strict=True):
            if gain:result+=gain*(w.six(k,t,p)-original)
        j+=len(self.secants)
        for ang,gain in zip((-.47,.47),q[j:j+2],strict=True):
            if gain:
                c,s=np.cos(ang),np.sin(ang);rot=np.array([[c,-s,0],[s,c,0],[0,0,1.]])
                result+=gain*(self.start.six(k,t,p-ang)@rot.T-original)
        for f,a in zip(self.strips,q[self.base_count:],strict=True):
            if a:result+=a*f.six(k,t,p)
        return result


class Correction:
    def __init__(self,bank,q):self.bank=bank;self.q=np.asarray(q)
    def six(self,k,t,p):return self.bank.apply(k,t,p,self.q)


@measured('actual_inherited_Cartesian_component_and_redistributed_meridian_exclusive_physical_fields')
def model(world,bank,groups):
    X=[];Z=[];SC=[];point=[]
    for group in groups:
        for k,t,p,g in group:
            Y=world.six(k,t,p);T=Y[:,1:3]/np.sqrt(g)[:,:,None]
            e=np.max(abs(np.linalg.eigvalsh(T@T.swapaxes(1,2))-1.),axis=1)
            _,curvature=real_principal(Y)
            i=np.unique(np.r_[np.argsort(e)[-45:],np.argsort(np.max(abs(curvature),axis=1))[-55:],
                               np.linspace(0,len(t)-1,min(48,len(t)),dtype=int)])
            X.append(Y[i]);Z.append(bank.jet(k,t[i],p[i]));SC.append(np.sqrt(g[i]))
            point.extend((k,float(a),float(b)) for a,b in zip(t[i],p[i],strict=True))
    xyz=np.concatenate(X);J=np.concatenate(Z);scale=np.vstack(SC)
    col=[[sparse.csr_matrix(J[:,i,d]) for i in range(1,6)] for d in range(3)]
    return align(xyz,col,scale),xyz,J,point


@measured('small_global_Cartesian_pose_and_meridian_steps_with_exact_finite_principal_curvature_envelope')
def proposals(dat,xyz,J,labels,eta,tau):
    n=J.shape[-1];out=[];summary=[];upper=[]
    for fraction,rho in ((.88,.988),(.70,.978),(.97,.991),(.60,.965)):
        x=np.zeros(n);lhs=[];rhs=[];trace=[];best=None;cap=.987/tau
        for it in range(8):
            cons=cone_values(dat,x,fraction*eta,rho,cap);maximum=max(float(z.max()) for _,z,_ in cons)
            entry=dict(i=it,violation=maximum,pieces={name:float(e.max()) for name,e,_ in cons})
            trace.append(entry)
            if it and (best is None or maximum<best[0]):best=(maximum,x.copy())
            if maximum<2e-6:break
            for name,y,A in cons:
                ids=np.argsort(y)[-28:];ids=ids[y[ids]>-1.e-4]
                if len(ids):
                    D=A[ids].toarray();lhs.append(np.column_stack((D,-np.ones(len(ids)))))
                    rhs.append(D@x-y[ids])
            if not lhs:break
            # A direction may reverse a retained physical field. The final diameter, grip and balls are checked independently.
            fit=linprog(np.r_[np.zeros(n),1.],A_ub=np.vstack(lhs),b_ub=np.concatenate(rhs),
                        bounds=[(-1.10,1.10)]*n+[(0,None)],method='highs',options={'time_limit':6.})
            entry['LP']=fit.message
            if not fit.success:break
            x=fit.x[:-1]
        if best is not None:out.append((best[1],dict(goal=fraction*eta,rho=rho,measured_model_slack=best[0])))
        summary.append(dict(target=fraction*eta,rho=rho,steps=trace))
    # Individual removal identifies whether a curvature hot spot belongs to a particular retained spline field.
    for j in (0,1,2,3):
        q=np.zeros(n);q[9*j:9*j+9]=-np.eye(3).ravel()
        out.append((q,dict(reduction_of_actual_inherited_field=j)))
    for i in range(36,n):
        q=np.zeros(n);q[i]=1.;out.append((q,dict(physical_preexisting_basis=i)))
    return out,summary


@measured('all_relative_three_Gram_and_both_physical_eigenvalues_on_actual_affine_control_previews')
def preview(data,xyz,q,eta):
    from r940c_affine_physical_radius_at_a_fixed_spherical_map_and_its_finite_curvature_cones import delta
    A,U,dA,T,dT,H,dH=data
    Z=A+delta(dA,q);ev=np.linalg.eigvalsh(Z@Z.swapaxes(1,2));debt=abs(ev-1)
    # Reference physical tangent is orthonormal; its transformed derivative uses the same original fixed connection.
    newT=T+delta(dT,q);I=newT@newT.swapaxes(1,2)
    N=np.cross(newT[:,0],newT[:,1]);N/=np.linalg.norm(N,axis=1)[:,None]
    hi=np.einsum('ni,nji->nj',N,H+delta(dH,q));L=np.linalg.inv(np.linalg.cholesky(I))
    kk=np.linalg.eigvalsh(L@hi[:,[0,1,1,2]].reshape(-1,2,2)@L.swapaxes(1,2))
    return float(debt.max()),float(np.max(abs(kk))),int(np.argmax(np.max(abs(kk),axis=1)))
