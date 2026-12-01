"""Compact first-derivative controls on the two tangent directions of the same coherent material."""
from fractions import Fraction
from math import isqrt
import numpy as np
from r938_a_transverse_reference_chart_and_the_full_turned_back_bending_sphere import prod
from r938_complete_physical_observations_with_two_moving_endpoints_of_the_coherent_sphere import DesignAmbient,DesignShell,whole_endpoint_perturbation
from r938_ambient_level_set_normal_balls_and_true_spatial_differentials_across_chart_seams import material_point

VALUE_MAX=Fraction(4096,19683)


def principal_fields(material,centers,radius):
    if not len(centers) or not radius>0:raise ValueError('positive radius and at least one measured center required')
    one=np.zeros_like(material[:,:,0]);one[:,0]=1.
    slots=np.moveaxis(material,2,0);result=[]
    for center in centers:
        d=[(x-float(c)*one)/radius for x,c in zip(slots,center,strict=True)]
        r=one-sum(prod(x,x) for x in d)
        r[r[:,0]<=0]=0.
        r2=prod(r,r);w=prod(r2,r2)
        result.extend(prod(w,x) for x in d)
    return np.stack(result,axis=2)


def distinct_centers(labels,limit,radius):
    """Choose frozen dyadic centers once and check their real separation by exact fractions."""
    stored=[];selected=[];offset=[];r=Fraction.from_float(float(radius))
    if limit<1 or r<=0:raise ValueError('invalid number of centers or chart radius')
    for label in labels:
        _,mid,ep=material_point(tuple(label))
        c=[float(v) for v in mid];b=list(map(Fraction.from_float,c))
        if any(sum((i-j)**2 for i,j in zip(b,v,strict=True))<=(2*r)**2 for v in stored):continue
        error=ep+max(abs(a-k) for a,k in zip(mid,b,strict=True))
        selected.append(list(label));stored.append(b);offset.append(str(error))
        if len(stored)==limit:break
    if not stored:raise ValueError('no active material label supplied')
    return selected,np.array(stored,dtype=float),offset


def upper_frobenius(matrix,denominator=10**14):
    total=sum(Fraction.from_float(float(v))**2 for v in np.asarray(matrix).ravel())
    x=total*denominator**2;n=isqrt(x.numerator//x.denominator)
    if n*n*x.denominator!=x.numerator:n+=1
    return Fraction(n,denominator)


def amplitude_bounds(coefficients,n_quadratic,radius):
    n_old=64+6*n_quadratic
    groups=coefficients[n_old:].reshape(-1,3,3)
    size=max((upper_frobenius(g) for g in groups),default=Fraction(0))
    r=Fraction.from_float(float(radius))
    return dict(absolute_position=whole_endpoint_perturbation(coefficients[:n_old])+VALUE_MAX*size,
                added_position=VALUE_MAX*size,added_first_derivative=size/r,
                added_second_derivative=Fraction(54,5)*size/r**2)


class TangentAmbient(DesignAmbient):
    def __init__(self,source,compact,origin,quadratic_centers,contraction,linear_centers,linear_radius):
        super().__init__(source,compact,origin,quadratic_centers,contraction)
        self.linear_centers=np.asarray(linear_centers);self.linear_radius=float(linear_radius)
        self.new_width+=3*len(self.linear_centers)
    def static(self,M):
        original,base=super().static(M)
        first=principal_fields(M,self.linear_centers,self.linear_radius)
        return original,np.concatenate((base,first),axis=2)


class TangentShell(DesignShell):
    def __init__(self,mesh,ambient,parent_at,tau):
        super().__init__(mesh,ambient,parent_at,tau)
        first=principal_fields(mesh.material,ambient.linear_centers,ambient.linear_radius)
        self.bernstein=np.concatenate((self.bernstein,first),axis=2)


def clipped_frame(T,W,eta_lower,eta_upper):
    if not 0<=eta_lower<1 or eta_upper<0:raise ValueError('invalid relative metric thresholds')
    normalized=W@T
    U,s,Vh=np.linalg.svd(normalized,full_matrices=False)
    wanted=np.clip(s,np.sqrt(1.-eta_lower),np.sqrt(1.+eta_upper))
    return (U*(wanted-s))@Vh,s,wanted


def frame_update(shell,times,packets,time_basis,controls,source_labels,columns,eta_lower,eta_upper,
                 trust,select_wide=False):
    """Joint fit of true time-shaped endpoint and interior tangent frames.

    In the selection phase the target principal stretches are the midpoint of the measured
    compact stretch and the wide stretch in the wide orthonormal frame. After freezing, the
    reference is exactly the selected wide metric. Both frames use the same material label.
    """
    ts=sorted(set(map(float,times)));indices={lab:i for i,lab in enumerate(shell.labels)}
    if 0. not in ts or 1. not in ts:raise ValueError('both genuine physical endpoints are required')
    terms=[];targets=[];saved=[];M=len(columns);H=len(controls)
    for label in source_labels:
        i=indices[tuple(label)];W=packets[0.]['W'][i]
        if select_wide:
            compact=W@packets[1.]['Y'][i,1:3]
            V,s0,_=np.linalg.svd(compact,full_matrices=False)
            G=(V*((1.+s0)/2))@V.T
        else:G=np.eye(2)
        for t in ts:
            T=packets[t]['Y'][i,1:3]
            target_frame=np.linalg.solve(G,W)
            lo,hi=(.035,.035) if select_wide else (eta_lower,eta_upper)
            relative,s,d=clipped_frame(T,target_frame,lo,hi);delta=G@relative
            how=time_basis(t,H-1)
            gradient=W@shell.bernstein[i,1:3][:,columns]
            rows=np.einsum('t,im->itm',how,gradient).reshape(2,H*M)
            weight=1.+min(3.,float(np.max(abs(s-d))))
            terms.append(rows*weight);targets.append(delta*weight)
            saved.append(dict(label=list(label),geometric_time=t,physical_time=1.-t,
                source_singular_values=s.tolist(),requested_singular_values=d.tolist(),
                midpoint_stretch=G.tolist()))
    if not terms:raise ValueError('no shared material-time tangent coordinates')
    A=np.vstack(terms);target=np.vstack(targets)
    # Original quadratic modes are held zero on the wide end; the genuine first-order
    # fields can change it during selection, with their whole-prism Lipschitz budget.
    first=64+6*len(shell.ambient.centers);mask=np.ones((H,M),bool)
    if select_wide:mask[0]=(columns<64)|(columns>=first)
    else:mask[0]=False
    block=A[:,mask.ravel()]
    ridge=max(.25,1.e-3*np.linalg.norm(block,ord='fro')/np.sqrt(block.shape[1]))
    aug=np.vstack((block,ridge*np.eye(block.shape[1])));rhs=np.vstack((target,np.zeros((block.shape[1],3))))
    x,_,rank,_=np.linalg.lstsq(aug,rhs,rcond=None)
    maxnorm=np.linalg.norm(x,axis=1).max()
    if maxnorm>trust:x*=trust/maxnorm
    Z=np.zeros((H,M,3));Z[mask]=x
    out=np.zeros_like(controls);out[:,columns,:]=Z
    return out,dict(true_tangent_rows=saved,unregularized_initial_residual=float(np.linalg.norm(target)),
        unregularized_predicted_residual=float(np.linalg.norm(block@x-target)),ridge=float(ridge),
        proposed_wide_change=float(np.linalg.norm(Z[0])),proposed_compact_change=float(np.linalg.norm(Z[-1])),
        system_rank=int(rank),trial_requires_all_original_physical_checks=True)
