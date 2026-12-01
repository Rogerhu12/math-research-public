"""Whole-sphere shape directions using different labelled witnesses in different rigid-rotation cells."""
from fractions import Fraction
import numpy as np
from scipy.optimize import linprog
from r938_complete_rotation_cubes_for_registered_material_clouds import fit_pool,witness_gradients
from r938_actual_closed_material_loops_of_the_gauss_map_on_the_registered_strong_sphere import disk_columns,chart
from r938_the_rounded_material_strip_and_its_whole_cartesian_reference import tip_labels

def pool_indices(mesh,clearance):
    xyz=mesh.material[:,0]
    if not clearance:return np.arange(len(xyz))
    distance=np.linalg.norm(xyz[:,None]-np.asarray(tip_labels())[None,:],axis=2).min(axis=1)
    ids=np.flatnonzero(distance>=clearance)
    if len(ids)<4:raise ValueError('a mobile material pool is empty')
    return ids

def seed_weights(mesh,ids):
    lookup={int(j):i for i,j in enumerate(ids)}
    old=getattr(mesh,'registered_endpoint',{})
    seeds=[]
    for comp in old.get('components',()):
        indices=comp['support']
        if all(int(v) in lookup for v in indices):
            w=np.rint((1<<25)*np.asarray(comp['weights'])).astype(int)
            seeds.append((tuple(lookup[int(i)] for i in indices),tuple(map(int,w))))
    return seeds

def work_cells(mesh,packet,clearance,threshold,budget):
    ids=pool_indices(mesh,clearance);x=mesh.f[ids,0];y=packet[0][ids,0]
    result=fit_pool(x,y,Fraction(str(threshold)),budget,seed_weights(mesh,ids))
    return ids,result

def records(mesh,ids,cover):
    out=dict(threshold=cover['threshold'],all_rotations_excluded=cover['all_rotations_excluded'],
             finite_upper_below_threshold=cover['finite_upper_below_threshold'],materials=len(ids),parts=[])
    for comp in cover['parts']:
        used=sorted(set(k for _,_,_,k,_ in comp['leaves'])|{row[2] for row in comp['near']})
        labels=[dict(weight_index=k,labels=[mesh.label(int(ids[j])) for j in comp['weights'][k]['ids']],
                     integer_masses=comp['weights'][k]['mass']) for k in used]
        out['parts'].append(dict(parity=comp['parity'],visited=comp['visits'],covered=comp['covered'],
            remaining_cells=len(comp['pending']),accepted_cells=len(comp['leaves']),supports=labels,
            exact_upper_squared=comp['exact_upper_squared'],upper_pose=comp['explicit_upper_pose']))
    return out

def mobile_support(mesh,c,tau,threshold):
    mesh.select(1.)
    _,packet=mesh.sample(np.stack((c,np.zeros_like(c))),1.,tau)
    ids,cover=work_cells(mesh,packet,.055,threshold,16)
    chosen=[]
    for co in cover['parts']:
        for _,_,k in co['near'][:3]:
            for j in co['weights'][k]['ids']:
                i=int(ids[j]);p=mesh.material[i,0]
                if all(np.linalg.norm(p-mesh.material[h,0])>.038 for h in chosen):chosen.append(i)
    if not chosen:raise ValueError('no physical registration support')
    return [tuple(mesh.label(i)) for i in chosen[:10]],records(mesh,ids,cover)

def install(mesh,labels):
    xyz=chart(labels)[:,0]
    mesh.fixed=np.concatenate((mesh.fixed,disk_columns(mesh.material,xyz)),axis=2)
    mesh.nvar=mesh.fixed.shape[2]+3
    mesh.paths.B=np.column_stack((mesh.paths.B,disk_columns(mesh.paths.M,xyz)[:,1,:]))
    # A phase-only meridian entry stores the entire old-width derivative matrix.
    mesh.paths.blocks.clear()
    mesh.phase=None;mesh.cache=None;mesh.area_cache=None
    mesh.long_key=None;mesh.pose_key=None;mesh.registered_key=None;mesh.loop_key=None

def all_labels(mesh,c,tau,threshold,budget):
    mesh.select(1.);_,packet=mesh.sample(np.stack((c,np.zeros_like(c))),1.,tau)
    ids,out=work_cells(mesh,packet,0.,threshold,budget)
    record=records(mesh,ids,out)
    record['proof_parts']=[{'parity':p['parity'],'leaves':p['leaves'],'pending':p['pending']} for p in out['parts']]
    return record

def step(mesh,c,tau,existing,trust,threshold):
    mesh.select(1.)
    _,packet=mesh.sample(np.stack((c,np.zeros_like(c))),1.,tau)
    rows=[];observed=[]
    for clear in (.035,.065):
        ids,cells=work_cells(mesh,packet,clear,threshold,12)
        observed.append(records(mesh,ids,cells))
        rows.extend(witness_gradients(mesh,ids,packet,cells))
    if not rows:return None,observed
    def bounded(v):
        size=float(np.linalg.norm(v,axis=1).max())
        return v*min(1.,trust/max(size,1.e-300))
    basis=[bounded(existing)]
    for _,gradient,*_ in rows:
        size=float(np.linalg.norm(gradient,axis=1).max())
        if size>1.e-12:basis.append(gradient*(trust/size))
    basis=np.asarray(basis);J=np.vstack([r[1].ravel() for r in rows])
    v=np.array([r[0] for r in rows]);A=J@basis.reshape(len(basis),-1).T
    # Maximize the worst selected affine coefficient, leaving the full physical Newton direction available.
    constraints=np.column_stack((-A,np.ones(len(v))))
    constraints=np.vstack((constraints,np.r_[np.ones(len(basis)),0.]))
    rhs=np.r_[v,1.]
    result=linprog(np.r_[np.zeros(len(basis)),-1.],A_ub=constraints,b_ub=rhs,
                   bounds=[(.22,1.)]+[(0.,1.)]*(len(basis)-1)+[(None,None)],method='highs')
    summary=dict(pools=observed,selected_rows=len(rows),direction_count=len(basis),solver=result.message,
                 all_affine_constraints_enforced=False)
    if not result.success:return None,summary
    summary['mixture']=result.x[:-1].tolist();summary['selected_worst_lower']=float(result.x[-1])
    return np.einsum('i,ijk->jk',result.x[:-1],basis),summary
