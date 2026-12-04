"""New thicker complete sphere: true XYZ, two forward labels, and one common candidate metric."""
import hashlib,json,sys,time,traceback
from pathlib import Path
import numpy as np
from scipy.sparse.linalg import LinearOperator,lsmr
from r938_exact_material_two_jets_on_a_smooth_folded_stadium_with_codirected_polar_disks import FoldedStadium
from r938_positive_tensor_material_clocks_with_exact_open_collars_and_actual_inverse_two_jets import TensorDensity,PositiveClock,ClockedCurve,StadiumCurve
from r938_pull_smooth_ambient_bridge_directions_back_to_the_complete_material_two_jets import AmbientBasis,choose_centres
from r938_change_a_wider_complete_folded_sphere_in_real_space_after_positive_material_clocks import AmbientModel
from r938_change_the_complete_folded_stadium_bridge_and_one_rotational_metric import ActualObjective,diverse_pairs,full_mesh
from r938_complete_two_tilted_round_disks_with_free_spatial_splines_and_one_rotational_metric import ball_pairs,norm,dot,info,plain
from r938_use_two_forward_material_labels_and_their_exact_inverse_two_jets_on_a_complete_world import Labels,Reference
from r938_fit_true_world_shape_two_material_labels_and_one_metric_in_the_same_jacobian import JointObjective

def restore_clocks(c,seed):
    row=c['retained_clock_definition'];path=Path('restored')/row['name'];raw=path.read_bytes()
    if len(raw)!=row['bytes'] or hashlib.sha256(raw).hexdigest()!=row['sha256']:raise ArithmeticError('Retained definition mismatch')
    curve=StadiumCurve(seed);clocks=[]
    with np.load(path,allow_pickle=False) as z:
        for i in range(int(z['clock_count'])):
            p='clock_'+str(i)+'_'
            den=TensorDensity(z[p+'knots'],z[p+'coefficients'],float(z[p+'offset']))
            clock=PositiveClock(str(z[p+'kind']),den,z[p+'window'],float(z[p+'amplitude']))
            curve=ClockedCurve(curve,clock);clocks.append(clock)
    return curve,clocks,dict(run=c['restore_run'],definition=info(path),positive_clocks=len(clocks),old_source_evaluations_repeated=0)

def save_definition(out,name,model,labels,x,c):
    ns=model.nshape;nd=labels.size;C=x[:ns].reshape(model.nr,1,3)
    D=x[ns:ns+nd].reshape(labels.nr,labels.na,2);G=x[ns+nd:].reshape(model.ng,3)
    data=dict(shape_coefficients=C,label_coefficients=D,metric_coefficients=G,complete_variables=x,
        configuration=np.array(json.dumps(c,sort_keys=True)),ambient_centres=model.ambient.centres,
        ambient_radii=model.ambient.radii,clock_count=np.array(len(model.clocks)))
    for i,clock in enumerate(model.clocks):
        for key,value in clock.definition().items():data['clock_'+str(i)+'_'+key]=np.asarray(value)
    path=out/(name+'.npz');np.savez_compressed(path,**data);return info(path)

def objective(model,grid,labels,reference,hard,x,opt,c):
    C=x[:model.nshape];gx=np.r_[C,np.zeros(3*model.ng)];s=grid.state(gx)
    pairs,far,read=diverse_pairs(np.vstack((s['W'][0],hard[0])),np.vstack((s['N'],hard[1])),
        c['test_radius'],c['minimum_ball_distance'])
    weights=dict(metric=0.,curvature=opt['curvature_weight'],radius=0.,
        orientation=opt['orientation_weight'],gauss=0.,balls=opt['ball_ratio_weight'])
    oo=dict(weights=weights,actual_ball_weight=opt['actual_ball_weight'],diameter_weight=opt['diameter_weight'])
    reg=np.r_[np.full(model.nshape,c['coefficient_regularization']),np.zeros(3*model.ng)]
    geometry=ActualObjective(grid,hard,pairs,far,oo,reg,c,None)
    return JointObjective(model,grid,labels,reference,geometry,opt,c),read

def complete(out,name,obj,x,hard,c):
    z=obj.prepare(x);W=z['physical']['W'];Z=z['chart']['Z'];M=z['chart']['M'];R=z['reference']
    path=out/(name+'.npz');q=obj.grid.q;u=obj.grid.u
    np.savez_compressed(path,q=q,u=u,six_world_jets=W.reshape(6,len(q),len(u),3),
        six_true_material_jets=Z.reshape(6,len(q),len(u),3),six_forward_labels=M.reshape(6,len(q),len(u),2),
        unit_normal=z['physical']['N'].reshape(len(q),len(u),3),principal_curvatures=z['physical']['k'].reshape(len(q),len(u),2),
        reference_lapse=R['lam'].reshape(len(q),len(u)),reference_radius=R['p'].reshape(len(q),len(u)),
        reference_connection=R['a'].reshape(len(q),len(u)),reference_gauss=R['K'].reshape(len(q),len(u)))
    XX=np.vstack((W[0],hard[0]));NN=np.vstack((z['physical']['N'],hard[1]))
    unused,balls=ball_pairs(XX,NN,c['test_radius'],c['active_ball_pairs'],c['minimum_ball_distance'])
    return dict(definition=info(path),**obj.summary(x),normal_balls=balls)

def admissible(x,model,labels,c):
    ns=model.nshape;nd=labels.size
    if np.max(abs(x[:ns]))>=c['maximum_coordinate_coefficient']:return False
    D=x[ns:ns+nd].reshape(labels.nr,labels.na,2)
    if labels.guard(D)['global_scaled_lipschitz_upper']>=c['maximum_label_lipschitz']:return False
    G=x[ns+nd:].reshape(model.ng,3)
    return bool(np.all(G>np.array(c['metric_lower'])) and np.all(G<np.array(c['metric_upper'])))

def variables_scales(model,labels,c):
    ls=np.empty((labels.nr,labels.na,2));ls[:,:,0]=c['linear_scales']['label_radial'];ls[:,:,1]=c['linear_scales']['label_angular']
    return np.r_[np.full(model.nshape,c['linear_scales']['shape']),ls.ravel(),np.full(3*model.ng,c['linear_scales']['metric'])]
