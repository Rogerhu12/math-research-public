"""Physical clamped ambient modes, their material jets and a global D/10 reach test."""
from fractions import Fraction as Q
import numpy as np

BANDS=(('0.055','1.15'),('.055','.62'),('.25','1.15'),('.45','1.15'),('.65','1.15'),('.09','.85'))
WAVES=((0,0,'cos'),(1,0,'cos'),(1,0,'sin'),(0,1,'cos'),(0,1,'sin'),
       (1,1,'cos'),(1,1,'sin'),(1,-1,'cos'),(1,-1,'sin'),(2,0,'cos'),(0,2,'sin'))
TERMS=tuple((a,b,k,l,fn) for a,b in BANDS for k,l,fn in WAVES)


def modes(six):
    """For each scalar ambient field evaluate its six derivatives after the true seed immersion."""
    X=six[:,0];Z=X[:,2];unit=np.array([0.,0.,1.]);result=[]
    for a,b,k,l,fn in TERMS:
        width=float(Q(b)-Q(a));u=np.clip((Z-float(a))/width,0.,1.)
        v=4*u*(1-u);gate=v**3
        first=12*v*v*(1-2*u)/width
        second=(96*v-120*v*v)/width**2
        angle=k*X[:,0]+l*X[:,1];K=np.array([k,l,0.])
        h=np.cos(angle) if fn=='cos' else np.sin(angle)
        hp=-np.sin(angle) if fn=='cos' else np.cos(angle)
        grad=(first*h)[:,None]*unit+(gate*hp)[:,None]*K
        parts=[gate*h]
        for i in (1,2):parts.append(np.einsum('ij,ij->i',grad,six[:,i]))
        for j,(i,k2) in enumerate(((1,1),(1,2),(2,2)),3):
            V=six[:,i];W=six[:,k2];vi=V@K;wi=W@K
            val=(second*h*V[:,2]*W[:,2]+first*hp*(V[:,2]*wi+W[:,2]*vi)-gate*h*vi*wi)
            parts.append(val+np.einsum('ij,ij->i',grad,six[:,j]))
        result.append(np.stack(parts,axis=1))
    return np.stack(result,axis=2)


def certificate(co):
    e=d=h=Q(0)
    for (a,b,k,l,fn),row in zip(TERMS,co,strict=True):
        mass=sum(abs(Q.from_float(float(v))) for v in row)
        width=Q.from_float(float(Q(b)-Q(a)));freq=abs(k)+abs(l)
        # v=4u(1-u); (v^3)''=96v-120v² and max |(v³)'|<4 on the unit support.
        e+=mass;d+=mass*(4/width+freq);h+=mass*(24/width**2+8*freq/width+freq**2)
    D=Q(331,100)+2*e
    r=D/10
    L=Q(101,100)*(1+d)
    K=((1+d)*Q(291,100)+h)/(1-d)**2 if d<1 else None
    # sin(5pi/12) > 24/25. This restricts R919 intrinsically with no acos rounding.
    full=(K is not None and r*K<=1 and (r+Q(3,1000)+e)<Q(36,100)*Q(24,25)
          and 2*L*Q(36,100)*Q(5,12)*K<1)
    held=Q(109,100)-e
    return dict(position=str(e),derivative=str(d),second_derivative=str(h),
                diameter_upper=str(D),global_radius_tested=str(r),relative_radius='1/10',
                global_curvature_upper=str(K) if K is not None else None,
                all_phase_reach_proved=bool(full),held_distance_lower=str(held),
                held_verified=bool(held>=3*D/10),grip_verified=bool(Q(47,20)>=D/5))
