"""Complete contact tangent of an actually released polar pose using the current two sphere centers."""
from copy import copy
from time import monotonic
import numpy as np
from scipy.spatial.transform import Rotation


def assembled_pose_contact(control,x,tail,step,guard):
    """Use the exact shell/contact derivative and two step sizes for every spring and world-pose coordinate."""
    from contact_loaded_tangent_4f20805d import assemble_loaded
    from contact_waist_4f20805d import SIGNS,rotate_z
    start=monotonic()
    W=control.W
    n=W.shape[1]
    mt=len(tail)
    if not control.free_pose or mt not in (6,8) or not np.isfinite(step) or step<=0:
        raise ValueError('Expected an actual free polar pose with two optional spring travels')
    fingers,rot,shift=control.split(tail)
    rotation=Rotation.from_rotvec(rot).as_matrix()@rotate_z(np.eye(3),control.theta).T
    centers=control.cp.rest_centers.copy()
    centers[:,1]+=SIGNS*fingers
    body_contact=copy(control.cp)
    body_contact.rest_centers=(centers-shift)@rotation
    zeros=np.zeros(2)
    Hxx,gx,base_set,geometry=assemble_loaded(body_contact,x,0.,zeros,control.p.penalty,W,guard=guard)
    _,full_g,original=control.contact(x,tail)
    count_by_finger=[sum(node[0]==j for node in base_set) for j in range(2)]
    reference_e=1000.*original['contact_J']
    e_error=abs(geometry['contact_energy_Nmm']-reference_e)
    g_error=float(np.linalg.norm(gx-full_g[:n]))
    if (count_by_finger!=[f['active_nodes'] for f in original['fingers']] or
        e_error>1.e-10+1.e-8*abs(reference_e) or g_error>1.e-8+1.e-7*np.linalg.norm(full_g[:n])):
        raise ValueError('Transformed centers do not reproduce the original world-coordinate energy, active counts or shell gradient')
    if geometry['nodes_within_contact_boundary_band']:
        raise ValueError('The registered shell touches the discrete contact-boundary band')
    def directional(direction,t):
        xp,ep=control.trial(x,tail,t*direction)
        xm,em=control.trial(x,tail,-t*direction)
        _,gp,plus=control.contact(xp,ep)
        _,gm,minus=control.contact(xm,em)
        ap,_=control.active(xp,ep,0.)
        am,_=control.active(xm,em,0.)
        for data,active in ((plus,ap),(minus,am)):
            if [f['active_nodes'] for f in data['fingers']]!=[sum(node[0]==j for node in active) for j in range(2)]:
                raise ValueError('Original world and transformed active counts differ at a perturbed field')
        changed=len((ap^base_set)|(am^base_set))
        floor=float(96*np.finfo(float).eps*(np.linalg.norm(gp)+np.linalg.norm(gm)+np.linalg.norm(full_g))/t)
        return (gp-gm)/(2*t),changed,floor
    matrices=[]
    details=[]
    staged=[]
    for t in (step,step/2):
        matrix=np.empty((n+mt,n+mt))
        matrix[:n,:n]=Hxx
        switches=[]
        for j in range(mt):
            guard()
            vector=np.zeros(n+mt);vector[n+j]=1.
            deriv,changed,_=directional(vector,t)
            matrix[:,n+j]=deriv
            switches.append(changed)
        if any(switches):
            raise ValueError('The finite pose or spring columns cross an actual contact switch')
        # The energy is twice differentiable on a strict fixed contact set. Each tail column above
        # differentiates every original shell, all travel, and all pose gradient components.
        matrix[n:,:n]=matrix[:n,n:].T
        matrices.append(matrix)
        staged.append(dict(step=float(t),active_changes_by_tail_column=switches))
    rng=np.random.default_rng(151335)
    shell=np.r_[rng.standard_normal(n),np.zeros(mt)]
    probes=[('shell_only',shell),('shell_travel_pose',rng.standard_normal(n+mt))]
    passed=True
    for name,vector in probes:
        vector=vector/np.linalg.norm(vector)
        expected=matrices[1]@vector
        actions=[]
        switches=[];floors=[]
        for t in (step,step/2):
            guard()
            action,changed,floor=directional(vector,t)
            actions.append(action);switches.append(changed);floors.append(floor)
        delta=float(np.linalg.norm(actions[0]-actions[1]))
        residual=float(np.linalg.norm(actions[1]-expected))
        # Same scale as the loaded contact calibration, with the observed step-half variation explicit.
        allowed=max(1.e-8+1.e-7*np.linalg.norm(expected),4*delta+floors[1])
        ok=not any(switches) and np.isfinite(residual) and residual<=allowed
        passed=passed and ok
        details.append(dict(kind=name,complete_half_step_residual=residual,half_step_reference_l2=float(np.linalg.norm(actions[1])),
                   step_halving_change=delta,half_step_floating_floor=floors[1],numerical_tolerance=float(allowed),both_active_node_changes=switches,passed=bool(ok)))
    if not passed:
        raise ValueError('Released full contact action disagrees with the original world-coordinate gradient differences')
    return matrices,dict(complete_dimension=n+mt,shell=n,springs=2*int(control.soft),pose=6,
        checked_source='Original pressure/contact and spring gradient with the original world pose and actuated yaw.',
        body_frame_centers_mm=body_contact.rest_centers.tolist(),current_world_centers_mm=centers.tolist(),
        true_body_contact_active_sha256=geometry['active_set_sha256'],active_by_finger=count_by_finger,
        shell_gradient_difference_l2=g_error,contact_energy_difference_Nmm=e_error,
        exact_shell_block_skew_norm=geometry['full_unsymmetrized_skew_norm'],tail_columns=staged,
        independent_full_world_HVPs=details,elapsed_s=monotonic()-start,
        scope='The complete shell-shell block uses the registered analytic active-set derivative. Every true travel and pose column uses the original world gradient at both step sizes. Mixed derivatives use symmetry on the checked fixed active set. A separate lowest-mode check includes the complete source shell.')
