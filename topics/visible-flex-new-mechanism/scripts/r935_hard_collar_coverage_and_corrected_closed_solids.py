"""Both hard collars and both reflected, marked solids for the R937 core solution."""
from fractions import Fraction as Q
from r894_certified_mass_energy_on_registered_tangent_boxes import PI
from r932_complete_slices_and_rigid_inertia_of_the_marked_solids import moments
from r932_verify_the_whole_time_Lie_bound_and_actual_short_orbit import psd,curvature_form
from r932_enclose_the_extended_actual_ports_and_cartesian_shell import source as prior
from r937_directed_two_open_collars_and_frozen_target import source
from r930_certify_full_time_material_family_and_corrected_shape import descend
from r935_directed_area_on_the_shared_r937_core import PORT,A,B,W,START,END


def linear(e,a,b):return [e*x-y for x,y in zip(a,b,strict=True)]


def hard_cover(book,state,save,budget):
    if not state:
        spans=((START,START+W*A),(START+W*B,END))
        state.update(pending=[[str(a),str(b),str(Q(k,8)),str(Q(k+1,8))]
              for a,b in spans for k in range(8)],accepted=[],tested=0)
    for _ in range(budget):
        if not state['pending']:break
        v=state['pending'][0];box=tuple(map(Q,v));patch='bridge' if box[1]<=START+W*A else 'return'
        def read():
            try:
                h,II=curvature_form(source(patch,box,[],[],PORT))
                g,_=curvature_form(prior(patch,box,[],[],PORT))
                stretch=psd(linear(Q(501,500)**2,g,h))
                bounds=all(psd([x+s*y/Q(111,10) for x,y in zip(h,II,strict=True)]) for s in (-1,1))
                return dict(length=stretch,curvature=bounds)
            except (ArithmeticError,ValueError) as ex:return dict(unresolved=str(ex))
        r=book.unit('R937_same_label_true_open_wings_against_the_original_R932_length_and_curvature',v,read)
        state['tested']+=1;state['pending'].pop(0)
        if r.get('length') and r.get('curvature'):state['accepted'].append(v)
        else:state['pending'].extend(descend(v))
        save()
    def size(box):
        a,b,c,d=map(Q,box);return (b-a)*(d-c)
    full=W*(A+1-B)
    area=sum(map(size,state['accepted']),Q(0));left=sum(map(size,state['pending']),Q(0))
    if area+left!=full:raise ValueError('lost a real open hard collar')
    state['covered_hard_parameter_area']=str(area)
    return area==full


def closed(book,d):
    def facts():
        z=moments(*PORT);r=z['reference']
        return {k:str(v) for k,v in dict(reference_radius=r['reference_normal_radius'],
            D=r['diameter_upper'],held=r['opposing_waist_lower'],grip=r['grip'],mx=z['unmarked_mx_lower'],
            added=z['added_cap_horizontal_x_moment_lower']).items()}
    src=book.unit('R932_reference_solid_bounds_for_the_same_three_prescribed_port_values',list(map(str,PORT)),facts)
    norm=Q(155,100);Rc=Q(94,1000);k=Q(111,10);L=Q(501,500)
    D=Q(src['D'])+2*d;r=3*D/100;a=Q(145,100)
    balls=(Q(src['reference_radius'])>Rc and r*k<1 and r+d<Q(99,100)*Rc and
           a*2*Rc*L*k<PI.lo and a-a**3/6+a**5/120-a**7/5040>Q(99,100))
    area=(4*PI.hi*Q(164,100)**3/3)/(2*Q(9,100))
    vol=2*d*area+8*PI.hi*d**3/3
    mx=Q(src['mx'])-norm*vol;micro=4*PI.hi*Q(2,1000)**2*Q(1,10**15)
    moment=mx*Q(src['added'])-(32+norm*vol)*micro
    inertia=4*moment/(16+vol);slope=2*area+8*PI.hi*Q(1,10000)**2/3
    pure=min(Q(1,10000),inertia/(9*slope))
    held=Q(src['held'])-d;grip=Q(src['grip'])
    ok=(balls and d<=Q(1,2000) and area<105 and pure>0 and D+Q(2,10000)<3 and held>D*Q(3,10) and grip>D/5)
    return dict(reference=src,displacement=str(d),radius=str(r),D=str(D),fixed_grip=str(grip),
                held=str(held),rigid_registration_lower=str(pure) if ok else None,proved=bool(ok))
