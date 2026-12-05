"""Read three registered H060 fields and add the 36 physical material derivatives to each."""
import json
from pathlib import Path
import time

import numpy as np
from scipy.linalg import cho_solve

import amplitude_H060_first5_F2p5_measured_coordinates_4f20805d as coordinates

survey = coordinates.survey
radial, require = coordinates.radial, coordinates.require


def recover_frame(a, p, tmp):
    old_plan = coordinates.document(a, p['first5_material_plan'])
    observed = coordinates.document(a, p['qualified_first5_response'])
    require(observed['qualified_adjacent_responses'] and observed['achieved_source_stationarity'] and
            observed['degree'] == 5 and observed['physical_coordinates'] == 3045,
            'Different measured first five-degree material comparison')
    captured = {}
    def capture(solver, model, stored):
        captured['solver'] = solver
        return coordinates.augmented_frame(solver, model, stored)
    recover = survey.archived.bind(coordinates.recover, augmented_frame=capture)
    model, _, _, D, W, inverse, x, _, doc, rules = recover(a,old_plan,tmp)
    require(model.size == 3045 and doc['field']['x_sha256'] == radial.digest(x[:-36]),
            'Different archived common material frame')
    return model,captured['solver'],D[:-36,:-36],W,inverse,rules


class RotatedSearch:
    """Transport the positive five-degree search block through the common natural metric."""
    def __init__(self, inverse, D5, D0, H0, solver):
        self.factor = inverse.factor
        action = H0@D0
        self.change = D5.T@action
        W = solver.W
        s5 = solver.control(5.,False)[1][1]@W
        unit = W@(s5/np.linalg.norm(s5))
        self.missing = unit@action

    def __matmul__(self, v):
        old = v[:-36]
        guess = self.change.T@cho_solve(self.factor,self.change@old,check_finite=False)
        guess += self.missing*float(self.missing@old)
        return np.r_[guess,v[-36:]]


def fixed_phase(model,solver,D5,W,inverse,angle):
    off, A = model.projected_equator(np.deg2rad(angle))
    _, old_A, _, _, _, _, D0, _ = solver.control(angle,False)
    H = model._reference
    F,T,info = survey.constrained_frame(H[:-36,:-36],D0,np.vstack((model.legacy.gauge,old_A[1])),
        np.vstack((model.gauge[:,-36:],A[1,-36:])),H[:-36,-36:],H[-36:,-36:])
    require(info['rank']==36 and max(info['whitening_error'],info['old_to_new_natural_cross'])<1e-5 and
            info['constraint_error']<1e-8,'Different physical complement at the current phase')
    D = np.block([[D0,F],[np.zeros((36,D0.shape[1])),T]])
    require(D.shape==(3045,3038) and W.shape==(3045,3039) and
            max(np.max(abs(A[1]@D)),np.max(abs(model.gauge@D)))<1e-8,'Different current fixed-phase section')
    search = RotatedSearch(inverse,D5,D0,H[:-36,:-36],solver)
    return off,A,D,search,info


def fields(a,p,tmp):
    manifest,m = survey.history.manifest_for(a,p['history_producer'])
    require(radial.sha(manifest)==p['history_manifest_sha256'] and m['source_sha']==p['history_source_commit'],
            'Different canonical history source')
    names = {}
    points = {}
    previous = p['initial_F5_field']
    for rec in p['points']:
        point = coordinates.document(a, rec['document'])
        field = point['field']
        degree = point['degree']
        require(point['h_mm']==.6 and point['size']=='H150' and point['n_coeff']==3009 and
            point['source_stationarity_both'] and point['same_fixed_material_dictionary_for_every_control'] and
            point['actual_previous_parent']['field']['x_sha256']==previous and degree==rec['degree'] and
            field['x_sha256']==rec['x_sha256'] and point['control']['target_mm'] is None,
            'Different original phase-controlled H060 history')
        previous = field['x_sha256']
        names[field['member']] = field['npz_sha256']
        for lab in ('G3','G5'):
            force = point[lab+'_force']
            require(force['x_sha256']==field['x_sha256'] and force['contract']==point['node_contract'] and
                    force['g_payload_sha256']==rec[lab+'_sha256'],'Different original source gradient')
            names[force['member']]=force['npz_sha256']
        points[degree] = dict(point=point)
    require(list(points)==[10,15,20] and all(m['outputs'][n]['sha256']==v for n,v in names.items()),
            'Different original history members')
    root,proof = survey.archived.archive.fetch_members(a,p['history_producer'],list(names),tmp)
    require(proof['members']==names,'Different extracted history members')
    for item in points.values():
        point = item['point']
        field = point['field']
        with np.load(root/field['member'],allow_pickle=False) as ar:
            x=ar['x'].copy()
            require(x.shape==(3009,) and radial.digest(x)==field['x_sha256'] and
                    str(ar['contract'])==point['node_contract'],'Different physical field')
        item['x']=np.r_[x,np.zeros(36)]
        for lab in ('G3','G5'):
            force=point[lab+'_force']
            with np.load(root/force['member'],allow_pickle=False) as ar:
                g=ar['g'].copy()
            require(g.shape==(3009,) and radial.digest(g)==force['g_payload_sha256'],'Different source-force payload')
            item[lab]=g
    return points


def measure_new_work(a,model,rule,points,contract):
    lab='G'+str(rule.meta['order'])
    order=list(points)
    stream=survey.blocks.spans(rule)
    require(len(stream)==(328 if lab=='G3' else 556) and rule.meta['nt']==128,'Different material source quadrature')
    owner=survey.history.nested.signature([contract,lab,rule.meta,[(d,radial.digest(points[d]['x']),
                                            radial.digest(points[d][lab])) for d in order]])
    folder=a.out/'initial_work'
    folder.mkdir(exist_ok=True)
    file=folder/(lab+'.npz')
    data=dict(work=np.zeros((3,36)),old_work=np.zeros((3,2)),energy=np.zeros((3,2)))
    done=0
    if file.exists():
        with np.load(file,allow_pickle=False) as z:
            require(str(z['contract'])==owner and 0<int(z['done'])<=len(stream),'Different initial-work cursor')
            done=int(z['done'])
            for k,v in data.items():
                require(z[k].shape==v.shape and np.isfinite(z[k]).all(),'Invalid work accumulator '+k)
                v[:]=z[k]
    ids=[]
    for angle in order:
        g=points[angle][lab]
        ids.append([int(np.argmax(abs(g[:2970]))),2970+int(np.argmax(abs(g[2970:])))])
    probes={idx:np.eye(1,model.size,k=idx).ravel() for idx in {j for pair in ids for j in pair}}
    for i,(chart,side,part) in enumerate(stream[done:],done+1):
        if time.monotonic()>=a.deadline:raise TimeoutError('Stored initial midpoint-work source cursor')
        tile=survey.pieces.ChartBlock(rule,chart,side,part)
        (b,_,_),=radial.SplitQuadrature(model,tile,False).blocks()
        new_jets=np.stack(b.basis.extra[-36:])[:,1:].reshape(36,-1)
        old_jets={j:np.asarray(b.basis.apply(v))[1:].reshape(-1) for j,v in probes.items()}
        for j,degree in enumerate(order):
            _,f,um,ub,_=survey.forces(b,points[degree]['x'])
            f=f.reshape(-1)
            data['work'][j]+=new_jets@f
            data['old_work'][j]+=[old_jets[k]@f for k in ids[j]]
            data['energy'][j]+=[um.sum(),ub.sum()]
        if i%8==0 or i==len(stream) or time.monotonic()>=a.deadline:
            survey.checkpoint(file,contract=owner,done=i,**data)
            done=i
    require(done==len(stream),'Incomplete physical midpoint work')
    proof=dict(contract=owner,blocks=done,order=rule.meta['order'],member=str(file.relative_to(a.out)),
               sha256=radial.sha(file),field_degrees=order)
    for j,d in enumerate(order):
        item=points[d]
        old=item[lab]
        obs=item['point'][lab]
        real=old[ids[j]]
        require(np.max(abs(real-data['old_work'][j]))<=1e-8*max(1.,np.max(abs(real))) and
                np.allclose(data['energy'][j]/1000.,[obs['membrane_J'],obs['bending_J']],rtol=1e-8,atol=1e-13),
                'Physical source replay differs from the original field')
        item[lab+'_full']=np.r_[old,data['work'][j]]
        item[lab+'_proof']=dict(proof,source_row=j,original_work_indices=ids[j],
            archived_old_work=real.tolist(),replayed_old_work=data['old_work'][j].tolist(),
            original_gradient_sha256=radial.digest(old),full_gradient_sha256=radial.digest(item[lab+'_full']))
    return proof
