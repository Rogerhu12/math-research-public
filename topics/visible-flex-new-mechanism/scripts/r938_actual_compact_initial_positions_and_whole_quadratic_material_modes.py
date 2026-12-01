"""Nine scalar spatial directions made from the actual compact endpoint of the strong-sphere motion."""
from fractions import Fraction
from itertools import product
import numpy as np
from scipy.optimize import linprog
from r938_the_supersemicircular_primitive_and_full_tip_to_tip_meridians import (
    constant,prod)
from r938_bernstein_primitives_and_actual_spatial_jets_of_the_coherent_strong_shell import position,equal_base as finite_base
from r938_true_labels_and_interval_positions_on_the_33_change_signed_disk_sphere import SignedDiskPosition
from r938_bernstein_quadrature_transfer_for_all_partial_strong_spines import strip_boxes
from r938_the_rounded_material_strip_and_its_whole_cartesian_reference import canonical,tip_labels
from r938_enclose_the_complete_corrected_terminal_image_of_the_actual_47_change_state import root
from r938_outward_binary_intervals_for_the_actual_registered_strip import total
from r938_local_spatial_jets_and_their_complete_position_on_the_strong_sphere import Complete,PhysicalPosition,frames
from r938_outward_binary_intervals_for_the_actual_registered_strip import Box,linear,stack,up

PAIRS=((0,0),(0,1),(0,2),(1,1),(1,2),(2,2))

def poly_fields(Z,origin):
    """Compose with a fixed position, so each scalar has the true six spatial traces."""
    linear_parts=[(Z[:,:,j]-constant(origin[j]))/.5 for j in range(3)]
    return np.stack([*linear_parts,*[prod(linear_parts[i],linear_parts[j]) for i,j in PAIRS]],axis=2)

def path_position(mesh,donor,frozen):
    p=mesh.paths;M=p.M
    F=mesh.complete_meridian_basis
    if F.shape[2]+3!=len(frozen) or p.B.shape!=F[:,1,:].shape:
        raise ValueError('actual full material-curve basis dimension changed')
    old=finite_base(p.f,p.ax,p.lat,1.)
    wide=position(M,1.)
    result=old+F@frozen[:-3]+(wide-old)@frozen[-3:]
    return result,float(np.max(abs(F[:,1]-p.B)))

def add_physical_modes(mesh,donor,frozen,origin):
    mesh.select(1.)
    old=mesh.primitives[1.]+mesh.b@frozen
    p,discrepancy=path_position(mesh,donor,frozen)
    v=poly_fields(old,origin);w=poly_fields(p,origin)
    mesh.fixed=np.concatenate((mesh.fixed,v),axis=2)
    mesh.paths.B=np.column_stack((mesh.paths.B,w[:,1]))
    mesh.nvar=mesh.fixed.shape[2]+3;mesh.parent_n=mesh.nvar-3
    mesh.paths.blocks.clear();mesh.phase=None;mesh.cache=None;mesh.area_cache=None
    mesh.long_key=None;mesh.pose_key=None;mesh.registered_key=None;mesh.loop_key=None
    return dict(new_scalar_fields=9,maximum_prior_path_basis_first_jet_difference=discrepancy,
        largest_new_scalar_field_jet_on_mesh=np.max(abs(v),axis=(0,2)).tolist())

class ReversedPosition:
    def __init__(self,base,old,coeff,center):
        self.base=base;self.old=old;self.extra=coeff;self.center=Box(center)
    def evaluate(self,bounds,reference=False):
        result=self.base.evaluate(bounds,reference)
        if reference or not np.any(self.extra):return result
        z=(self.old.evaluate(bounds)-self.center)/.5
        v=[z[:,j] for j in range(3)]
        return result+linear(stack([*v,*[(v[i].sq() if i==j else v[i]*v[j]) for i,j in PAIRS]]),self.extra)

class SmoothPhysical(PhysicalPosition):
    def __init__(self,q,labels,disks,frame,radius,errors):
        count=6*len(frame)
        if not count:raise ValueError('missing physical material jets')
        self.jet=q[-3-count:-3];self.frame=frame;self.radius=radius
        SignedDiskPosition.__init__(self,np.concatenate((q[:-3-count],q[-3:])),labels,disks,errors,'polynomial_integral')

class CompactInitial(Complete):
    def __init__(self,domain,donor,frozen,center,errors,wide_D,reverse):
        super().__init__(domain,donor,donor['localized_cartesian_jet_centers'],donor['jet_radius'])
        self.frozen=frozen.copy();self.center=center.copy()
        # A fixed support supplies a new direct proof for any configuration, including its coherent transfer.
        # A rigid-cell partition would require its complete covering tree. Only whole-parity rows are imported here.
        known={(sign,tuple(map(tuple,lab)),tuple(mass)) for sign,cell,lab,mass in self.global_supports}
        for event in reversed(donor.get('history',[])):
            rows=event.get('whole_proposal_rows',{}).get('material_rows',[])
            if not rows:continue
            for row in rows:
                if row['cell'] is not None:continue
                sign=row['parity'];lab=row['labels'];mass=row['masses'];key=(sign,tuple(map(tuple,lab)),tuple(mass))
                if sign not in (-1,1) or len(lab)!=len(mass) or any(type(k)!=int or k<0 for k in mass) or sum(mass)<=0:
                    raise ValueError('incorrect nonnegative material support in the original joint step')
                if key not in known:self.global_supports.append((sign,None,lab,mass));known.add(key)
            break
        self.reverse=reverse;self.errors=errors;self.parent_model=self.base_model(frozen)
        tips=[canonical(p) for p in tip_labels()[:2]]
        ref=self.parent_model.evaluate(strip_boxes(tips),reference=True)
        chord=root(total((ref[0]-ref[1]).sq(),axis=0).clip(0.,np.inf))
        self.cover=(*domain[:3],float(chord.lo),wide_D)
    def base_model(self,q):
        m=SmoothPhysical(q,self.registration,self.disks,self.frame,self.radius,self.errors);m.cached=self.cache
        return m
    def model(self,coef):
        prior=np.concatenate((coef[:-12],coef[-3:]),axis=0)
        return ReversedPosition(self.base_model(prior),self.parent_model,coef[-12:-3],self.center)
    def mix(self,coefs,centers,merit,budget):
        if not self.reverse:return super().mix(coefs,centers,merit,budget)
        d,b,R,width,cosine,spent,rows=self.table(coefs,centers,budget,goal=.80)
        groups={p:[r for r in rows if r['parity']==p and r['cell'] is None] for p in (-1,1)}
        target=Fraction(123,500)**2;bound=Fraction(41,50)
        gain=(np.asarray(merit)-merit[0])/max(1.e-9,float(np.ptp(merit)))
        solution=None
        for l,r in product(groups[-1],groups[1]):
            good=np.array([l['affine_lower'],r['affine_lower']])
            for values,lim in ((R,float(bound/2)),(width,float(bound)*cosine)):
                fit=linprog(gain,A_ub=np.vstack((values,-good)),
                    b_ub=np.r_[np.full(len(values),lim-1.e-7),-np.full(2,float(up(float(target)))+1.e-9)],
                    A_eq=np.ones((1,len(coefs))),b_eq=[1.],bounds=(0.,1.),method='highs')
                if fit.success and (solution is None or fit.fun<solution[0]):solution=(fit.fun,fit.x)
        return (None if solution is None else solution[1],
            dict(material_rows=rows,leaf_count=len(b),children=spent,compact_initial_D_limit='41/50',material_lower_limit='123/500'),
            dict(depth=d,boxes=b,radii=R,centers=centers,directional_widths=width,cosine_lower=cosine))
    def strict(self,coef,center,budget,goal=.80):
        out=super().strict(coef,center,budget,goal=.80)
        D=Fraction(out['terminal_diameter_upper']);A=Fraction(out['material_lower'])
        ok=(D<=Fraction(41,50) and A>=Fraction(123,500) and Fraction(out['image_lower'])>0) if self.reverse else out['both_endpoint_tests']
        out.update(physical_initial_diameter_upper=str(D if self.reverse else Fraction(self.cover[4])),
                   fixed_target_metric='metric induced by the coherent wide mild polynomial-integral field',
                   endpoint_orientation='compact to wide' if self.reverse else 'wide to compact',
                   physical_delta_E_lower=out['image_lower'],both_orientation_specific_endpoint_tests=bool(ok))
        return out
