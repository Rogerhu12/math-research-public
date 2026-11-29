"""Both marked angular halves, left and right real shells, and finite physical qualification."""
import copy
import numpy as np
from scipy.spatial import ConvexHull,cKDTree

import r732_disk_qualification as physics
import r775_complete_position_qualification as source_geometry
import r775_same_position_primitive as gram
import r775_true_annulus_data as native
import r796_true_material_and_full_shell as old
import r802_registered_position_and_all_six as position
import r802_whole_ring_physical_seeds as seed


def additional_grid(build,degree,level,purpose,specs,original_labels):
    e,s=original_labels
    if purpose=='train':
        return e,s
    centres=seed.BUMP_START+seed.BUMP_LENGTH*np.array([0.,.25,.75,1.])
    fixed=np.r_[seed.START,seed.END,.326,seed.OUTER,seed.PITCH_UP,seed.PITCH_DOWN,
                centres-seed.KERNEL_RADIUS,centres,centres+seed.KERNEL_RADIUS]
    rad=np.r_[seed.radial_mesh(build,5,level),fixed]
    angle=seed.angle_mesh(build,5,level)
    # Original R796 labels are retained verbatim; the new labels only add actual
    # cells for the full registered columns and inflections of the centre motion.
    def join(oldlabels,more):
        add=[]
        for x in np.unique(more):
            k=np.searchsorted(oldlabels,x)
            if not any(abs(oldlabels[j]-x)<32*np.finfo(float).eps*max(1.,abs(x))
                       for j in (k-1,k) if 0<=j<len(oldlabels)):
                add.append(x)
        return np.sort(np.r_[oldlabels,add])
    return join(e,rad),join(s,angle)


def world_second(half,origin):
    out=half*position.AXES
    out[0,...,1:]+=2.*origin
    return out


def entire(build,phase,plus,minus,source,half):
    target=build.target(phase)
    other=world_second(minus,target.origin)
    actual=np.concatenate((plus[:,:,:-1],other[:,:,:-1]),axis=2)
    source=np.array(source_geometry.copy_half(source,build.ring.origin))
    normal,g0,defect,k=physics.geometry(actual,source)
    s=np.r_[half[:-1],half[:-1]+build.ring.length/2.]/build.ring.length
    ra=build.radius_at(np.array([native.ANCHOR]))[0]
    radii=np.unique(np.r_[np.linspace(.02,ra,36),native.weak.physical.R0*np.array([.25,.5,.75,1.])])
    core0=build.geometry(radii[:,None],s[None,:])[0]
    Q=native.old.turn(phase)
    core=[native.old.prescribed(build,phase,core0[0]),*[v@Q.T for v in core0[1:]]]
    nc,cg,ce,ck=physics.geometry(core,core0)
    centre0=np.r_[build.profile.endx,build.ring.origin][None,:]
    centre=native.old.prescribed(build,phase,centre0)
    right=np.concatenate((actual[0].reshape(-1,3),core[0].reshape(-1,3),centre))
    nr=np.concatenate((normal.reshape(-1,3),nc.reshape(-1,3),np.array([[1.,0.,0.]])))
    orig=np.concatenate((source[0].reshape(-1,3),core0[0].reshape(-1,3),centre0))
    ring,_,N,kc,_=target.jets(s);ring0=build.ring.jets(s)[0]
    phys=native.weak.physical
    x=np.linspace(-phys.W,phys.W,17)[1:-1]
    def cylinder(yz):
        return np.column_stack((np.repeat(x,len(yz)),np.tile(yz,(len(x),1))))
    flip=np.array([-1.,1.,1.]);P=np.concatenate((right,right*flip,cylinder(ring)))
    X0=np.concatenate((orig,orig*flip,cylinder(ring0)))
    Ns=np.concatenate((nr,nr*flip,np.tile(np.column_stack((np.zeros(len(N)),N)),(len(x),1))))
    seam1=np.linalg.norm(plus[:,:,-1]-other[:,:,0],axis=-1).max(axis=1)
    seam2=np.linalg.norm(plus[:,:,0]-other[:,:,-1],axis=-1).max(axis=1)
    return dict(P=P,N=Ns,full_six=actual,source_six=source,source_g=g0,
                metric=defect,curvatures=k,core_six=np.asarray(core),core_source=np.asarray(core0),
                source_core_g=cg,core_metric=ce,core_curvatures=ck,
                centre_P=centre,source_centre_P=centre0,centre_tangents=np.array([[0.,phys.EPS/phys.R0,0.],
                [0.,0.,phys.EPS/phys.R0]])@Q.T,centre_second=np.zeros((3,3)),
                hull=P[ConvexHull(P).vertices],source_hull=X0[ConvexHull(X0).vertices],
                max_metric=float(max(defect.max(),ce.max())),
                max_curvature=float(max(abs(k).max(),abs(ck).max(),abs(kc).max())),
                first_weld=np.asarray(seam1),second_weld=np.asarray(seam2),
                far=float(target.line.position(np.asarray(1.))[1]+.2))


class OriginalShell:
    """Original numerical representative for a previously started, partially paid physical examination."""
    def __init__(self,job):
        self.job=job;self.p=job.reader;self.build=job.build
        # This additional original read uses the phase alone with the source.
        # The independent union with the new run's retained poses follows below.
        self.s={'hulls':[]}

    def field(self,phase,d,purpose,ref):
        job=self.job;specs=[job.setup(phase,z) for z in (1,2)]
        ids=[job.array_id(x['knots']) for x in specs]
        e,s=self.p.get('r796_complete_physical_material_labels',[d,job.level,purpose,ids],
                       lambda:old.grid(job.build,d,job.level,purpose,specs))
        key=[job.array_id(e),job.array_id(s)]
        layer=self.p.get('r796_fixed_source_complete_orthogonal_metric',key,
                         lambda:native.fixed_layer(job.build,e,s))
        refjet=self.p.get('r796_actual_two_hard_component_reference',[phase,*key],
                          lambda:native.native(job.build,phase,e,s,layer)['ref'])
        g={k:layer[k] for k in ('ell','sigma','perimeter','h','a','b','sleeve_weight',
                                'sleeve_weight_s','sleeve_weight_ss','source')}
        g['ref']=refjet
        return specs[ref-1],dict(source=g)


def full_original_qualification(job,row,key):
    """Exactly the old finite physical test set, at the same two registered positions."""
    reference=row['physical'];reports=[]
    for v in reference['two_real_full_physical_shells']:
        r=v['refinement'];oldkey=[row['phase'],row['degree'],job.level,row['q'],r]
        newkey=key+[r]
        oldshell=job.reader.get('r796_actual_closed_shell_curvature_hull',oldkey,None)
        hull=job.p.get('r802_accepted_physical_hull',newkey,lambda:oldshell['hull'])
        previous=[job.p.get('r802_accepted_physical_hull',k+[r],None) for k in job.s['hulls']]
        # The previous pool can differ from the original pool. Only the new
        # comparison of their measured hulls is charged for this candidate.
        D=job.p.get('r802_current_and_all_retained_diameters',newkey+[job.s['hulls']],
                    lambda:float(physics.diameter(np.vstack([hull,oldshell['source_hull'],*previous]))))
        report=copy.deepcopy(v)
        same_geometry=(v['metric']<=1.e-6 and v['curvature']<=10.4 and v['violating_pairs']==0
                       and max(v['all_six_hard']+v['all_six_forced']+v['all_six_halfturn'])<=1.e-6)
        support=v['lower_full_support']
        report.update(diameter=D,inherited_exact_R796=oldkey,source_report=v,finite_sample_gates=bool(
                      same_geometry and v['lower_held']>=.2*D and v['tested_radius']>=.03*D and
                      (support is None or support>=.3*D)))
        reports.append(report)
    return dict(two_real_full_physical_shells=reports,inherited_original_R796_exact_physical_test_labels=True,
                original_input=job.donor.identity,same_material_refinement_differences=reference['same_material_refinement_differences'],
                continuous_space_and_time=False)


def qualify(job,phase,degree,q,key):
    if not np.any(q[-position.EXTRA:]):
        parent=job.donor.previous_qualification(phase,degree,q[:-position.EXTRA])
        if parent is not None:return full_original_qualification(job,parent,key)
        for od,oq in job.original_degrees(q[:-position.EXTRA],degree,job.build.ring.length/2.):
            oid=job.array_id(oq);oldkey=[phase,od,job.level,oid]
            if job.donor.maybe('r796_true_position_and_all_five_derivatives',oldkey+[1]) is not None:
                physical=old.qualify(OriginalShell(job),phase,od,oq,oldkey)
                row=dict(phase=phase,degree=od,q=oid,physical=physical)
                return full_original_qualification(job,row,key)
    paid=job.p;reports=[];last=None;refdiff=None
    for ref in (1,2):
        spec,sample,extra=job.field(phase,degree,'qualification',ref)
        g=sample['source'];e=g['ell'];ss=g['sigma'];sub=key+[ref]
        def actual():
            sides=[position.evaluate(sample,spec,degree,q,extra,t,True) for t in (1,-1)]
            held=(e<=native.HC)|(e>=native.FREE);forced=gram.forced_mask(sample)
            def errors(j,mask):
                return np.linalg.norm((j-g['ref'])[:,mask],axis=-1).reshape(6,-1).max(axis=1,initial=0.)
            return dict(plus=sides[0],minus=sides[1],
                        hard=[errors(j,held) for j in sides],forced=[errors(j,forced) for j in sides],
                        energy=[position.energy_and_tilt(job.build,sample,j) for j in sides])
        v=paid.get('r802_both_actual_halves_and_six_physical_boundary_jets',sub,actual)
        shell=paid.get('r802_two_angular_halves_two_caps_all_original_pieces',sub,
                       lambda:entire(job.build,phase,v['plus'],v['minus'],g['source'],ss))
        if last is not None:
            if last.shape!=shell['full_six'].shape:
                raise ValueError('R802 refinements must use identical physical test material')
            refdiff=np.linalg.norm(last-shell['full_six'],axis=-1).max(axis=(1,2))
        last=shell['full_six'];P=shell['P'];tree=cKDTree(P);parts=[]
        for lo in range(0,len(P),256):
            hi=min(lo+256,len(P))
            parts.append(paid.get('r802_full_shell_ordered_normal_pairs',sub+[lo,hi],
                         lambda:source_geometry.chords_chunk(tree,P,shell['N'],1/10.4,lo,hi)))
        hull=paid.get('r802_accepted_physical_hull',sub,lambda:shell['hull'])
        previous=[paid.get('r802_accepted_physical_hull',k+[ref],None) for k in job.s['hulls']]
        D=paid.get('r802_current_and_all_retained_diameters',sub+[job.s['hulls']],
                   lambda:float(physics.diameter(np.vstack([hull,shell['source_hull'],*previous]))))
        bad=sum(z['bad'] for z in parts);worst=max(parts,key=lambda z:z['worst'])
        passed=(shell['max_metric']<=1.e-6 and shell['max_curvature']<=10.4 and bad==0
                and max(np.max(v['hard']),np.max(v['forced']),np.max(shell['first_weld']),np.max(shell['second_weld']))<=1.e-6
                and .67>=.2*D and 1/10.4>=.03*D and (phase!=1. or shell['far']-.251>=.3*D))
        reports.append(dict(refinement=ref,finite_sample_gates=bool(passed),
                            metric=shell['max_metric'],curvature=shell['max_curvature'],diameter=D,lower_held=.67,
                            tested_radius=1./10.4,lower_full_support=shell['far']-.251 if phase==1. else None,
                            bad_pairs=bad,checked_pairs=sum(z['pairs'] for z in parts),worst_pair=worst,
                            first_weld=shell['first_weld'].tolist(),second_weld=shell['second_weld'].tolist(),
                            hard=np.asarray(v['hard']).tolist(),forced=np.asarray(v['forced']).tolist(),
                            measured_full_S_energy=sum(z['half_integral'] for z in v['energy']),
                            each_U_measured_slope=[z['U_maximum_observed_slope'] for z in v['energy']]))
    return dict(two_real_full_physical_shells=reports,same_material_refinement_differences=refdiff.tolist(),
                continuous_space_and_time=False)
