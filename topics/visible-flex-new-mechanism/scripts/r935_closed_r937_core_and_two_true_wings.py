"""Build the complete common R937 marked sphere from the solved core, both exact open wings, and both grips."""
import numpy as np
from r859_material_two_jets_with_variations import variable
from r912_displaced_circular_meridian_and_folded_sheet import HARD,END
from r925_complete_marked_shell_and_both_ordered_phase_balls import ordered_ball_min
from r925_complete_time_flow_and_actual_metric_at_fixed_labels import push
from r926_stationary_nonaxisymmetric_cap_and_both_normal_partners import polar
from r930_complete_marked_whole_sphere_and_contacts import fixed_geometry,attach,MIRROR
from r930_registered_cartesian_surface_and_full_orbit import metric,covariance
from r932_common_closed_phase_flow_and_visible_stationary_caps import rotate,wings,diameter
from r937_two_open_hard_collars_and_exact_material_coordinates import START,SPAN,meridian
from r935_area_on_the_shared_r937_open_wings import LEFT,RIGHT,LENGTH,PORT_PARAMETERS,ID

CORE_WIDTH=SPAN*LENGTH


def lower_pose_translation(W,beta):
    # The gripped disks stay fixed when the complete cylindrical waist translates.
    xy=np.zeros(2);node=W
    while node is not None:
        if hasattr(node,'own_waist_translation'):
            xy+=np.asarray(node.own_waist_translation,float)
        node=getattr(node,'parent',None)
    c,s=np.cos(beta),np.sin(beta)
    return np.array([c*xy[0]+s*xy[1],-s*xy[0]+c*xy[1],0.])


def parts(W,p,n,beta):
    key=[ID,list(PORT_PARAMETERS),n,p.tolist(),float(beta)]
    def read():
        # The zero R932 three-port controls are exactly the prescribed default three parameters.
        low,high=wings(p,n,beta,np.zeros(3))
        ts=np.unique(np.r_[np.linspace(0.,START+SPAN*LEFT,n+2),START])[:-1]
        te=np.linspace(START+SPAN*RIGHT,END,n+2)[1:]
        rings=[]
        for patch,t in [('bridge',ts),('return',te)]:
            tt,pp=np.meshgrid(t,p+beta,indexing='ij')
            rings.append(rotate(W.original(patch,tt,pp),beta))
        return dict(low=np.concatenate([low,rings[0]]),high=np.concatenate([rings[1],high]))
    known=W.book.unit('R937_both_true_analytic_open_wings_at_the_same_phase',key,read)
    shift=lower_pose_translation(W,beta)
    if not np.any(shift):return known
    def translated():
        low=known['low'].copy();low[:,:,0,:]+=shift
        return dict(low=low,high=known['high'])
    return W.book.unit('same R937 hard material with the specified rigid waist translation',
                       [key,shift.tolist()],translated)


def rim_jets(W,p,beta,core):
    n=len(p);pk=p+beta
    I=np.broadcast_to(np.eye(2),(n,2,2)).copy();H=np.zeros((n,2,2,2))
    I[:,0,0]=CORE_WIDTH
    outer=START+SPAN*RIGHT
    # Reconstruct on the exactly planar side using the separate plate chart.
    rho=meridian(variable(outer,(1,0,0)))[0]
    inner=wings(pk,4,0.,np.zeros(3))[0][0].copy()
    inner[:,0,2]+=.26+START+SPAN*LEFT
    start=push(inner,I,H,beta)
    shift=lower_pose_translation(W,beta)
    if np.any(shift):start[:,0,:]+=shift
    upper=W.original('plate',np.full(n,.8-float(rho.value)),pk)
    I[:,0,0]=-CORE_WIDTH*rho.at(1,0);H[:,0,0,0]=-CORE_WIDTH**2*rho.at(2,0)
    end=push(upper,I,H,beta)
    I[:,0,0]=1.;H[:,0,0,0]=0.
    at_disk=push(W.original('plate',np.full(n,.8-HARD),pk),I,H,beta)
    hard=[core[0]-start,core[-1]-end,at_disk-polar(HARD,p,1)['six'],
          at_disk*MIRROR-polar(HARD,p,-1)['six']]
    # Complete original bridge/return and return/plate joins in their own true labels.
    a=W.original('bridge',np.full(n,.8),pk);b=W.original('return',np.full(n,.8),pk)
    hard.append(rotate(a-b,beta))
    radius=meridian(variable(END,(1,0,0)))[0]
    I[:,0,0]=-radius.at(1,0);H[:,0,0,0]=-radius.at(2,0)
    plate=push(W.original('plate',np.zeros(n),pk),I,H,beta)
    hard.append(rotate(W.original('return',np.full(n,END),pk),beta)-plate)
    return np.stack(hard)


def assembly(W,y,p,beta,n):
    def read():
        Z=W.orbit(y[:,None],p[None,:],beta)
        g=parts(W,p,n,beta)
        bodies=[fixed_geometry(W.book,p,n,s) for s in (1,-1)]
        rings=np.concatenate((g['low'],Z['six'],g['high']))
        V,f,chi=attach(rings,*bodies)
        return dict(core=Z,known=g,caps=bodies,V=V,faces=f,chi=chi)
    return W.book.unit('R937_single_shared_closed_sphere_at_the_actual_phase',
        [W.tag(),y.tolist(),p.tolist(),beta,n],read)


def snapshot(W,y,p,beta,order):
    n=max(4,order+3)
    def read():
        a=assembly(W,y,p,beta,n);z=assembly(W,y,p,0.,n)
        D=W.book.unit('R937_full_phase_zero_mesh_diameter',
            [W.tag(),y.tolist(),p.tolist(),n],lambda:diameter(z['V'][:,0]))
        source=z['known']['low'][0,0,0]
        d=1./65536+.07*float(np.sum(abs(W.q)))+abs(W.amplitude())
        D_upper=2.919+2*d;tau=.03*D_upper
        va,k=ordered_ball_min(a['V'],tau);g0=z['known'];g1=a['known']
        hard=[covariance(metric(g1[d]),metric(g0[d]))[0] for d in ('low','high')]
        held=None
        if beta==np.pi:
            tri=a['V'][:,0][a['faces']]
            diff=np.maximum(np.maximum(tri.min(axis=1)-source,source-tri.max(axis=1)),0.)
            held=float(np.min(np.linalg.norm(diff,axis=1)))
        return dict(complete_six=a['V'],triangles=a['faces'],chi=a['chi'],
            all_four_actual_seam_differences=rim_jets(W,p,beta,a['core']['six']),
            finite_ball_witnesses=va,curvature_times_budget=k,hard_gram=hard,
            finite_antipodal_image_enclosure=held,original_world_witness=source,
            base_displacement_upper=d,continuous_diameter_upper=D_upper,held_bound=.894-d,
            reference_mesh_diameter=D,tested_radius=tau,grip_diameter=2*HARD,
            known_wings_exact_in_all_phases=True,continuous_geometry_certified=False)
    return W.book.unit('R937_complete_two_signs_and_both_directions_physical_snapshot',
        [W.tag(),y.tolist(),p.tolist(),beta,n],read)
