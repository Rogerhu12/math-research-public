"""Recover a global Jacobi spin bound and both archived endpoint positions on one material sphere."""
from fractions import Fraction
from types import SimpleNamespace
import numpy as np
from r935_ambient_projective_polar_jets_and_whole_endpoint_supports import constants
from r935_the_calibrated_twofold_velocity_of_a_complete_quartic_sphere import unary
from r935_bound_the_non_circular_quartic_diameter_and_two_material_handednesses import (
    I, F, basis, combine, prange)
from r935_quartic_spatial_rows_with_an_independent_normal_radius_differential import physical
from r940_material_labeled_rigid_alignment_for_closed_shell_positions import registration


def absmax(interval):
    return max(abs(interval.a),abs(interval.b))


def spin_bound(model,physical_axes,intervals=48):
    b=F(model['b']);L=list(map(F,physical_axes));det=L[0]*L[1]*L[2]
    A=combine(map(F,model['A']),basis(len(model['A']),'L'))
    Ap=[j*A[j] for j in range(1,len(A))] or [Fraction(0)]
    alpha,c=constants(model['projective_half_parameter'])
    worst=0
    for j in range(intervals):
        lo=Fraction(2*j,intervals)-1;hi=Fraction(2*j+2,intervals)-1
        z=I(lo,hi);S=1-z.sq();U=b+(1-b)*z.sq();R=U.sqrt()
        if R.a<=0:raise ValueError('the selected quartic has an unresolved radial factor')
        ratio=(1-b)*z*I(1/U.b,1/U.a)
        a=prange(A,lo,hi);ap=prange(Ap,lo,hi)
        B=S*ap-4*z*a;C=(12*z*a-S*(ap+8*ratio*a))*Fraction(1,9)
        wh=absmax(ap-4*ratio*a)*S.b**2/3+absmax(B-3*C)*S.b/2
        wz=Fraction(8,3)*absmax(a)*S.b*S.sqrt().b/R.a
        trans=absmax(a)*S.b**2+wh*absmax(z)+wz*R.b*S.sqrt().b
        h=(wh+abs(alpha)*trans)*max(L[:2])/(c*det);v=wz*L[2]/det
        worst=max(worst,I(h*h+v*v).sqrt().b)
    return worst


def conjugate_displacement(charts,powers,other):
    # The mathematical endpoint is the sum of its archived binary power coefficients.
    # The directed evaluator retains the same powers individually as exact rationals.
    coefficients=np.sum(np.asarray(powers,float),axis=0)
    current,opposite,R=charts
    if not other:return current.six(coefficients)-current.X
    y=(opposite.six(coefficients)-opposite.X)@R.T
    # The absolute-coordinate pivot chooses the same Cartesian axis on opposite labels.
    # For R=diag(-1,-1,1), both tangent rows gain its pivot sign; second rows gain its square.
    pivot=np.argmin(abs(current.labels),axis=1)
    y[:,1:3]*=R.diagonal()[pivot,None,None]
    return y


def time_factors(theta):
    c,s=np.cos(theta/2),np.sin(theta/2)
    return np.array((c*c*s*s,c*s**3,s**4,np.sin(theta)**3,s**6))


class Path:
    def __init__(self,fields,co,lock_second,endpoint,active):
        ch=fields.chart
        self.ch=ch;self.B=np.concatenate((ch.P,ch.X),axis=2)
        self.first=fields.first
        self.forms=np.array(co,copy=True)
        self.third_fill=(self.B@co[4],self.B@co[5]) if len(co)==6 else (0.,0.)
        self.base_second=2*fields.second if lock_second else self.B@co[1]
        self.end=self.B@co[3] if endpoint is None else endpoint-self.third_fill[1]
        self.active=np.asarray(active,dtype=int)
        self.columns=ch.P[:,:,self.active]
        n=ch.labels;u=np.eye(3)[np.argmin(abs(n),axis=1)]
        u-=n*np.sum(n*u,axis=1)[:,None];u/=np.linalg.norm(u,axis=1)[:,None]
        v=np.cross(n,u)
        self.z=np.column_stack((n[:,2],u[:,2],v[:,2],-n[:,2],np.zeros(len(n)),-n[:,2]))
        self.a=self.z/8.;self.a[:,0]+=3./8.
        self.proxy=SimpleNamespace(labels=ch.labels,L=ch.L,weights=ch.weights,P=self.columns,V=ch.V)
        self.n=len(active)

    def rational_columns(self,theta):
        # The conjugate moving poles have two independent real vector residue fields.
        # The square root permits a nonzero exactly isotropic complex leading residue.
        s2=np.sin(theta/2.)**2
        d=s2*self.a;d[:,0]+=1.
        x=d[:,0];inv=unary(d,1./x,-1./x**2,2./x**3)
        g=self.a.copy();g[:,0]+=1.
        r=np.sqrt(g[:,0]);root=unary(g,r,.5/r,-.25/r**3)
        def multiply(h,b):
            H=h[:,:,None];out=H[:,0:1]*b
            out[:,1:]+=H[:,1:]*b[:,0:1]
            out[:,3]+=2*H[:,1]*b[:,1]
            out[:,4]+=H[:,1]*b[:,2]+H[:,2]*b[:,1]
            out[:,5]+=2*H[:,2]*b[:,2]
            return out
        odd=multiply(s2*s2*np.sin(theta)*inv,self.columns)
        both=multiply(inv,root[:,:,None])[:,:,0]
        even=multiply(2*s2**3*both,self.columns)
        return odd,even

    def six(self,theta,corr,rational=None):
        c,s=np.cos(theta/2),np.sin(theta/2)
        t=time_factors(theta)
        y=(self.ch.X+2*c**3*s*self.first+t[0]*self.base_second
           +t[1]*(self.B@self.forms[2])+t[2]*self.end+t[3]*self.third_fill[0]+t[4]*self.third_fill[1])
        rational=self.rational_columns(theta) if rational is None else rational
        return y+self.columns@np.einsum('a,akb->kb',t,corr[:5])+rational[0]@corr[5]+rational[1]@corr[6]

    def measure(self,theta,corr,radius,opt,derivative=False):
        rational=self.rational_columns(theta)
        y=self.six(theta,corr,rational)
        if derivative:self.proxy.P=np.concatenate((self.columns,*rational),axis=2)
        self.proxy.six=lambda unused:y
        ans=physical(self.proxy,None,radius,opt,linear=derivative)
        if not derivative:return ans,y[:,0]
        obs,res,jac,_=ans
        # Release the second acceleration in the common spatial refinement. The
        # actual nonzero Jacobi first velocity and its image witness stay exact.
        base=jac[:,1:1+3*self.n];extra=jac[:,1+3*self.n:]
        J=np.column_stack(((base[:,None]*time_factors(theta)[None,:,None]).reshape(len(jac),-1),extra))
        return obs,y[:,0],res,J

    def moment_row(self,theta,y,reg,D):
        ids=np.asarray(reg['indices'],int);w=np.asarray(reg['weights'])
        R=np.asarray(reg['rotation']);b=np.asarray(reg['translation'])
        d=y[ids]-self.ch.X[ids,0]@R.T-b
        mag=np.sqrt(max(0.,reg['lower_squared']))
        if mag<=1.e-12:return None
        grad=(self.columns[ids,0].T*(w/mag))@d
        extra=[(b[ids,0].T*(w/mag))@d for b in self.rational_columns(theta)]
        return np.concatenate([(time_factors(theta)[:,None,None]*grad[None]).ravel(),*[u.ravel() for u in extra]])/D


def observation(path,corr,phase,D,radius,opt,registration_rounds,derivative=False):
    logs=[];mat=[];eq=[]
    for theta in phase:
        result=path.measure(theta,corr,radius,opt,derivative)
        geom,y=result[:2]
        reg=registration(path.ch.X[:,0],y,rounds=registration_rounds)
        ratio=reg['lower']/D
        item=dict(theta=float(theta),eta=geom['eta'],curvature=geom['curvature_ratio'],
                  ball_gap=geom['ball_gap'],worst_curvature_label=geom['curvature_label'],
                  two_sided_ordered_witness=geom['ball_pair'],worst_grams=geom['worst_grams'],
                  material_positive_and_negative=[float(np.sqrt(max(0.,v['lower_squared']))/D) for v in reg['components']],
                  measured_material_lower_over_D_upper=ratio,sampled_alignment_upper=reg['finite_upper'])
        logs.append(item);mat.append((ratio,theta,y,reg))
        if derivative:eq.append((result[2],result[3]))
    best=max(mat,key=lambda r:r[0])
    if derivative and best[0]<.312:
        for part in best[3]['components']:
            a=path.moment_row(best[1],best[2],part,D)
            if a is not None:
                deficit=.312-np.sqrt(max(0.,part['lower_squared']))/D
                if deficit>0:eq.append((np.array([7.*deficit]),(-7.*a)[None]))
    return dict(eta=max(q['eta'] for q in logs),curvature=max(q['curvature'] for q in logs),
                ball_gap=min(q['ball_gap'] for q in logs),
                material_lower_over_D_upper=best[0],phases=logs,
                material_witness=dict(theta=float(best[1]),components=[
                    dict(parity=v['parity'],indices=v['indices'],weights=v['weights']) for v in best[3]['components']])),eq

