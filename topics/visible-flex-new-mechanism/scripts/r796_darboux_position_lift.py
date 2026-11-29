"""R796 physical C2 lift of the actual integrated Darboux trajectory and the two angular Taylor columns."""
import numpy as np
from scipy.interpolate import BPoly, CubicSpline

import r775_true_annulus_data as native
import r791_gauss_darboux_terminal_field as field
import r791_true_spatial_meridian as trace


NAMES=('value','ell','sigma','ell_ell','ell_sigma','sigma_sigma')
DER=((0,0),(1,0),(0,1),(2,0),(1,1),(0,2))
OUTER=(trace.START,.105)
INNER=(.642,native.FREE)
ANGULAR=(.076,.235)


def retained_nodes(grid,ref):
    """The interpolation mesh is explicit. Every original integration point remains in the donor trajectory."""
    grid=np.asarray(grid,float)
    if ref not in (1,2) or grid.ndim!=1 or grid[0]!=trace.START or grid[-1]!=trace.END:
        raise ValueError('different physical meridian span')
    mandatory=(trace.START,.063,.189,.463,.602,.759,native.FREE,trace.END)
    sep=.0031/ref
    candidates=[0];last=grid[0]
    for i,t in enumerate(grid[1:-1],1):
        is_break=any(abs(t-s)<2.e-14 for s in mandatory)
        if t-last>=sep or is_break:
            if t-last<1.e-6:
                if len(candidates)>1:candidates.pop()
                else:continue
            candidates.append(i);last=t
    if grid[-1]-grid[candidates[-1]]<1.e-6:candidates.pop()
    candidates.append(len(grid)-1)
    return np.asarray(candidates,int)


def clip_factor(ell):
    left=native.scaled_step(ell,*OUTER);right=native.scaled_step(ell,*INNER)
    a,ad,add=left;b,bd,bdd=1-right[0],-right[1],-right[2]
    return np.array((a*b,ad*b+a*bd,add*b+2*ad*bd+a*bdd))


def arc_factor(z):
    sg=np.sign(z);v,d,dd=native.scaled_step(abs(z),*ANGULAR)
    return np.array((1.-v,-sg*d,-dd))


def from_trajectory(build,phase,degree,q,trajectory,ref):
    grid=trajectory['actual_grid'];ids=retained_nodes(grid,ref);e=grid[ids]
    H=trajectory['all_endpoint_frames'][ids]
    A=H[:,:3,0];B=H[:,:3,1];n=H[:,:3,2];P=H[:,:3,3]
    mid=2.+.5*build.ring.LU
    layer=native.native(build,phase,e,np.array([mid]))
    refjet=layer['ref'][:,:,0,:]
    data=field.field_data(build,e,degree);h=data['h']
    L,m,N=field.coefficients(data,q)
    # The reference layer gives the original h' directly in the source material chart.
    src=layer['source'][:,:,0,:]
    hp=np.einsum('ij,ij->i',src[2],src[4])/h
    Fss=-((h*hp)[:,None])*A+(h*h*N)[:,None]*n
    actual=np.stack((P,A,h[:,None]*B,L[:,None]*n,hp[:,None]*B+(h*m)[:,None]*n,Fss))
    trial=actual-refjet
    knot_jets=np.empty((3,3,len(e),3))
    knot_jets[0]=trial[[0,1,3]]
    knot_jets[1,0]=trial[2];knot_jets[1,1]=trial[4]
    knot_jets[1,2]=CubicSpline(e,trial[4],axis=0)(e,1)
    second=CubicSpline(e,trial[5],axis=0)
    knot_jets[2]=np.stack((trial[5],second(e,1),second(e,2)))
    coefficients=[]
    for j in range(3):
        poly=BPoly.from_derivatives(e,np.swapaxes(knot_jets[j],0,1))
        coefficients.append(poly.c)
    return dict(knots=e,indices=ids,coefficients=np.array(coefficients),actual_six=actual,
                original_reference_six=refjet,all_three_ordered_knot_jets=knot_jets,mid=mid,
                first_actual_frame=H[0],last_actual_frame=H[-1],refinement=ref,
                hard_ends=trace.boundary(build,phase),same_material=layer['source'])


def radial_polynomial(state,ell):
    ell=np.asarray(ell,float);factor=clip_factor(ell)
    result=np.zeros((3,3,len(ell),3));live=(ell>OUTER[0])&(ell<INNER[1])
    if not np.any(live):return result
    u=ell[live];r=factor[:,live,None]
    for j,c in enumerate(state['coefficients']):
        spline=BPoly(c,state['knots'],extrapolate=False)
        p,dp,ddp=(spline(u,k) for k in (0,1,2))
        result[j,0,live]=r[0]*p
        result[j,1,live]=r[0]*dp+r[1]*p
        result[j,2,live]=r[0]*ddp+2*r[1]*dp+r[2]*p
    return result


def angular_polynomial(state,sigma):
    z=np.asarray(sigma)-state['mid']
    f,d,dd=arc_factor(z)
    out=[]
    for p,p1,p2 in ((np.ones_like(z),0.*z,0.*z),(z,np.ones_like(z),0.*z),
                     (.5*z*z,z,np.ones_like(z))):
        out.append(np.stack((f*p,d*p+f*p1,dd*p+2*d*p1+f*p2)))
    return np.asarray(out)


def six_columns(state,ell,sigma):
    radial=radial_polynomial(state,ell);angle=angular_polynomial(state,sigma)
    return np.stack([
        np.einsum('krc,ks->rsck',radial[:,i],angle[:,j]) for i,j in DER])
