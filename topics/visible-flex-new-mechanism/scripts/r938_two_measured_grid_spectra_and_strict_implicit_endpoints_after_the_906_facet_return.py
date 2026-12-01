"""Joint endpoint proof and real time-shape proposals after the first positive moving-facet gap."""
from fractions import Fraction as Q
import numpy as np

from r938_an_entire_time_chord_axis_area_field_and_its_native_cubic_helical_motion import AllTimeArea
from r938_full_time_relative_gram_spectra_of_the_implicit_chord_area_motion import AreaGram,exactly_at_terminal
from r938_cubic_helical_time_arcs_and_their_normal_balls_and_curvatures_in_every_direction import world
from r938_piecewise_cartesian_positions_from_two_complete_helical_endpoint_fields import interval_time

def new_envelopes(op,shells,q,depth):
    """Share one finite area rule and its variable scalar with both fresh independent material nets."""
    cert=AreaGram(op.chord,op.rule.w,op.cubic[0][0],op.gain)
    all_reads=[]
    for sh in shells:
        full=sh.original.copy();nc=sh.B.shape[2]
        full[:,sh.old_n:sh.old_n+nc]=q
        checks=[];labels=[]
        for e,at in enumerate(op.cubic):
            raw=world(sh.mesh,sh.nodes,full,e)[:,:,1:3]
            # This comparison treats returned whitened control entries as fixed binary input.
            # The directed endpoint positions below use the analytic spatial representation separately.
            wt=sh.mesh.W@raw
            checks.append(cert.cover(cert.prepared(at,wt),depth))
            ids=checks[-1]['coefficient_witnesses']
            labels.append([None if v is None else sh.mesh.label(v[2]) for v in ids])
        unresolved=sum((len(v['unresolved_cells']) for v in checks),0)
        good=[(e,c) for e,c in enumerate(checks) if c['settled_least_eigenvalue_lower'] is not None]
        if not good:
            all_reads.append(dict(all_time_finite_material_covered=False,undecided=unresolved,arcs=checks));continue
        lo,lrow=min(good,key=lambda x:x[1]['settled_least_eigenvalue_lower'])
        hi,hrow=max(good,key=lambda x:x[1]['settled_largest_eigenvalue_upper'])
        eig=[lrow['settled_least_eigenvalue_lower'],hrow['settled_largest_eigenvalue_upper']]
        t=[]
        for j,(e,row) in enumerate(((lo,lrow),(hi,hrow))):
            cell,k,_=row['coefficient_witnesses'][j]
            # A large control coefficient is a proposal for new actual-time evaluation, not an attained value.
            h=(cell+k/6.)/(2**depth);t.append(float(interval_time(sh.nodes[e],sh.nodes[e+1],h)))
        all_reads.append(dict(all_time_finite_material_covered=not unresolved,undecided=unresolved,arcs=checks,
               lower=eig[0],upper=eig[1],error=max(eig[1]-1.,1.-eig[0]),actual_time_proposals=t,
               material_labels=[labels[lo][0],labels[hi][1]],roundoff_to_native_observers_included=False))
    return all_reads


def drift(end,received,d0,d1):
    def size(i,j):
        return sum((abs(Q(float(a))-Q(float(b))) for a,b in zip(end[i:j].flat,received[i:j].flat,strict=True)),Q(0))
    return d0*size(0,3)+(d0+d1)*size(3,6)+2*size(7,None)


def endpoint(sh,op,table,proof,facets,carried,baseline,extra_pairs):
    new=op.terminal()
    err=exactly_at_terminal(op,table) if op.gain else dict(initial_basis=0.,end_minus_initial_basis=0.,local_basis=0.,
            lambda_interval=[1.,1.])
    eps=proof.d0*Q(err['initial_basis'])+(proof.d0+proof.d1)*Q(err['end_minus_initial_basis'])+2*Q(err['local_basis'])
    # An oscillation bound gives a position bound after a single translation.
    # It costs eps at material/whole-image distances and at most 2 eps in hull depth.
    motion=drift(new,baseline,proof.d0,proof.d1)
    marks=proof.certificate(new,extra_pairs)
    dep,_=facets.read(new)
    old_image=Q(carried['image_lower']);best_image=max(Q(0),Q(marks['image_lower'])-eps,old_image-motion-eps)
    depth=max(Q(0),Q(dep['terminal_depth_lower'])-2*eps,Q(carried['convex_depth']['terminal_depth_lower'])-2*(motion+eps))
    initial_depth=Q(carried['convex_depth']['initial_depth_upper'])
    image=max(best_image,(depth-initial_depth)/2)
    mat=max(Q(0),Q(marks['registered_material_lower'])-eps,Q(carried['registered_material_lower'])-motion-eps)
    # The original chord-axis source pair is unchanged in the analytic affine transform
    # only when the axis is built from its exact physical points. We use the outward comparison instead.
    marks.update(material_proved=mat>3*proof.d0/10,registered_material_lower=str(mat),
                 image_proved=image>0,image_lower=str(image),facet_chain=dep,
                 convex_depth=dict(terminal_depth_lower=str(depth),initial_depth_upper=str(initial_depth)),
                 transfer_oscillation=str(eps),motion_upper_from_true_three=str(motion+eps),coefficient_transfer=err)
    return new,marks,motion+eps
