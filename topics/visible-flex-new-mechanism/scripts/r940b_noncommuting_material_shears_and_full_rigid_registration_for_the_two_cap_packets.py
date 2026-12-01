"""Noncommuting material sphere shears, exact smooth inverses, and their physical first variations."""
from collections import OrderedDict
import numpy as np
from scipy.optimize import linprog
from fractions import Fraction
from r938_complete_rotation_cubes_for_registered_material_clouds import fit_pool
from r938_rotation_cell_material_weights_and_their_cartesian_derivatives import (
    cell_data,controls,davenport,linear_controls)
from r940b_large_material_sphere_rotations_and_native_physical_two_jet_pullbacks import native_labels,sphere_rows,unfold,compose
from r940b_three_physical_fibre_translations_of_true_material_constellations import clock
from r940c_bipolar_green_fields_and_single_pole_regular_cartesian_positions import times,chain
from r940b_true_phase_material_correspondence_and_rolling_on_the_B11_sphere import spectra
from r940_three_gram_components_and_true_all_phase_reach_on_the_large_rounded_shell import measured


def factors(z):
    unit=z*0.;unit[:,0]=1.
    z2=times(z,z)
    return np.stack((unit,z,1.5*z2-.5*unit,.5*(5.*times(z2,z)-3.*z)),axis=-1)


def scalar_vector(w,v):
    return np.stack([times(w,v[:,:,j]) for j in range(3)],axis=2)


class SphereShears:
    def __init__(self,axes,co):
        self.axes=np.asarray(axes,float);self.axes=self.axes/np.linalg.norm(self.axes,axis=1)[:,None]
        self.co=np.asarray(co,float).reshape(len(self.axes),4)
    def apply(self,S,t,backward=False):
        if t==0.:return S
        pairs=list(zip(self.axes,self.co,strict=True));weight=clock(t)
        if backward:pairs=pairs[::-1];weight*=-1.
        P=S
        for a,c in pairs:
            z=P@a;f=weight*(factors(z)@c)
            ss=chain(f,np.sin,np.cos,lambda x:-np.sin(x))
            omc=chain(f,lambda x:2.*np.sin(x/2.)**2,np.sin,np.cos)
            A=np.cross(a,P)
            P=P+scalar_vector(ss,A)+scalar_vector(omc,np.cross(a,A))
        return P


def moved(S,t,stack,backward=False):
    p=S
    # The latest increment acts on the right of the current material map.
    for step in (stack if backward else reversed(stack)):p=step.apply(p,t,backward)
    return p


def material_jet(Y,g,S,t,axes):
    X=Y[:,1:3];h=Y[:,3:6];K=S[:,1:3];scale=np.linalg.norm(K,axis=2)
    E=K/scale[:,:,None];inv=np.linalg.solve(E@E.swapaxes(1,2),E)/scale[:,:,None]
    W=np.linalg.inv(np.linalg.cholesky(g))
    vals=[];positions=[]
    for axis in axes:
        fi=factors(S@axis);base=np.cross(axis,S)
        for k in range(fi.shape[-1]):
            V=clock(t)*scalar_vector(fi[:,:,k],base)
            v=(inv@V[:,0,:,None])[:,:,0]
            dv=[]
            for i,(a,b) in enumerate(((0,1),(1,2))):
                bc=V[:,1+i]-S[:,3+a]*v[:,0,None]-S[:,3+b]*v[:,1,None]
                dv.append((inv@bc[:,:,None])[:,:,0])
            grad=np.stack((h[:,0]*v[:,0,None]+h[:,1]*v[:,1,None],h[:,1]*v[:,0,None]+h[:,2]*v[:,1,None]),axis=1)+np.stack(dv,axis=1)@X
            H=W@((grad@X.swapaxes(1,2))+(X@grad.swapaxes(1,2)))@W.swapaxes(1,2)
            vals.append(H);positions.append(np.einsum('ni,nij->nj',v,X))
    return np.stack(vals,axis=-1),np.stack(positions,axis=-1)


class SavedTwist:
    def __init__(self,surface,path,op,spatial):
        self.surface=surface;self.path=path;self.op=op;self.spatial=spatial
        self.cache=OrderedDict();self.spatial_cache=OrderedDict()

    def native(self,names,material,t,explore,added):
        from r940b_large_material_sphere_rotations_and_native_physical_two_jet_pullbacks import exact_coefficients
        from r940b_opposite_cap_packets_and_complete_physical_height_twist_controls import phase
        from r940b_spatial_hessians_and_two_alignment_components_on_a_large_material_swing import SpatialModes
        tau,_=phase(t);F,c=exact_coefficients(self.path,tau);S=sphere_rows(names,*material.T);Y=np.empty_like(S)
        for name in np.unique(names):
            g=np.flatnonzero(names==name);r,p=material[g].T
            Y[g]=self.surface.regular_native(name,r,p,(r==0.)&(name in ('lower-flat','upper-disk')),F,c)
        if explore:Y=self.op.apply(Y,t)
        for centres,w,d,co,gain in ((self.spatial if explore else [])+added):
            Y=Y+gain*SpatialModes(S,centres,w,d).delta(t,co)
        return Y,S

    def surface_at(self,g,t,explore,added,maps):
        from r940b_spatial_hessians_and_two_alignment_components_on_a_large_material_swing import SpatialModes
        key=g,float(t),bool(explore),tuple(maps)
        if key not in self.cache:
            if not maps or t==0.:
                Y,S=self.native(g.names,g.material,t,explore,[])
            else:
                S=moved(g.sphere,t,maps);names,rp=native_labels(S[:,0])
                raw,K=self.native(names,rp,t,explore,[]);Y=compose(raw,*unfold(S,K))
            self.cache[key]=Y,S
            if len(self.cache)>72:self.cache.popitem(last=False)
        y,S=self.cache[key]
        for centres,w,d,co,gain in added:
            mk=(key,centres.tobytes(),float(w),int(d))
            if mk not in self.spatial_cache:
                self.spatial_cache[mk]=SpatialModes(S,centres,w,d)
                if len(self.spatial_cache)>10:self.spatial_cache.popitem(last=False)
            y=y+gain*self.spatial_cache[mk].delta(t,co)
        return y


def coverage(x,y,D,threshold,budget):
    cover=fit_pool(x,y,Fraction.from_float(float(threshold*D)),budget)
    parts=[]
    for comp in cover['parts']:
        parts.append(dict(parity=comp['parity'],visits=comp['visits'],binary_coordinates_covered=comp['covered'],
                          pending=len(comp['pending']),leaves=len(comp['leaves']),
                          exact_finite_upper_squared=comp['exact_upper_squared']))
    return cover,dict(material_points=len(x),threshold=threshold*D,parts=parts,
                      double_cover=cover['all_rotations_excluded'],finite_upper_below_threshold=cover['finite_upper_below_threshold'],
                      threshold_used_sampled_initial_D=True,physical_position_error_enclosed=False)


def rigid_rows(x,y,J,cover,D):
    vals=[];jac=[]
    for comp in cover['parts']:
        parity=comp['parity']
        for _,cell,k in comp['near'][:3]:
            rec=comp['weights'][k];ids=list(rec['ids']);mass=rec['mass'];w=np.asarray(mass,float);w/=w.sum()
            a=x[ids].copy();b=y[ids].copy();a[:,0]*=parity;a-=w@a;b-=w@b
            C=(a*w[:,None]).T@b;K=davenport(C)
            g=np.sum(w*np.sum(a*a+b*b,axis=1))-(float(Fraction(*cover['threshold'])))**2
            H=[[(g if i==j else 0.)-2.*K[i][j] for j in range(4)] for i in range(4)]
            den,_,_=cell_data(*cell);v=np.array(controls(H,*cell))/(4*den**2)
            u=linear_controls(x[ids],y[ids],np.zeros_like(J[ids]),J[ids],parity,list(range(len(ids))),mass,cell)
            low=np.argsort(v)[:3];vals.extend((-v[low]/D**2).tolist());jac.extend(-u[low]/D**2)
    return np.asarray(vals),np.asarray(jac)


@measured('B1_material_shear_steps_on_the_actual_closed_cap_twist_and_both_rigid_components')
def material_directions(g,samples,D,axes,ids):
    cuts=[];rhs=[];detail=[]
    x=g.Y[ids,0]
    W=np.linalg.inv(np.linalg.cholesky(g.h))
    for t,Y in samples:
        dh,J=material_jet(Y,g.h,g.sphere,t,axes)
        Z=W@Y[:,1:3];E,rot=np.linalg.eigh(Z@Z.swapaxes(1,2))
        for k,sign in ((0,-1.),(1,1.)):
            val=sign*(E[:,k]-1.);pick=np.argsort(val)[-72:]
            r=rot[pick,:,k]
            jj=sign*np.einsum('ni,nijk,nj->nk',r,dh[pick],r)
            cuts.extend(jj);rhs.extend(val[pick])
        if t in (1.,.8):
            y=Y[ids,0];cv,doc=coverage(x,y,D,.302,30)
            v,d=rigid_rows(x,y,J[ids],cv,D);detail.append((t,doc))
            if len(v):cuts.extend(11.*d);rhs.extend(11.*v)
    A=np.asarray(cuts);r=np.asarray(rhs);out=[]
    for trust in (.12,.32,.62):
        res=linprog(np.r_[np.zeros(A.shape[1]),1.],A_ub=np.column_stack((A,-np.ones(len(r)))),b_ub=-r,
                    bounds=[(-trust,trust)]*A.shape[1]+[(0.,None)],method='highs')
        if res.success:out.append((SphereShears(axes,res.x[:-1]),dict(trust=trust,objective=float(res.fun))))
    return out,detail
