"""Authenticate the last decreasing state and the original same-control shapes on the H060 L2 material."""
import json
from pathlib import Path
import numpy as np

import amplitude_H060_true_return_from_180_4f20805d as descending

active=descending.active
radial=active.radial
require=active.require


def manifest(a,group):
    run,attempt,case,_,_=group['producer'].split('/')
    path=a.base/'results'/'runs'/run/f'extension-{attempt}-{case}'/'run.json'
    require(radial.sha(path)==group['manifest_sha256'],'Different signed producer manifest')
    m=json.loads(path.read_bytes())
    require(str(m['run_id'])==run and m['case']==case and m['solver_step']=='success','Wrong completed producer')
    return m


def preceding(a,p,tmp):
    group=p['return_parent']
    mf=manifest(a,group)
    proof_files=['phase_summary.json',group['point']]
    proof_files.extend(group[k]['member'] for k in ('field','G3_force','G5_force'))
    folder,proof=active.spectrum.fetch_members(a,group['producer'],proof_files,tmp)
    require(proof['members']['phase_summary.json']==group['summary_sha256'] and
            proof['members'][group['point']]==group['point_sha256'] and
            mf['source_sha']==group['source_sha'] and mf['script_sha256']==group['script_sha256'],
            'Wrong decreasing history or source')
    ss=json.loads((folder/'phase_summary.json').read_bytes())
    prev=p['signed_180']
    require(ss['source_stationary_through_135'] and [r['degree'] for r in ss['states']]==list(range(175,134,-5)),
            'Missing independent source equilibrium on the decreasing history')
    for r in ss['states']:
        require(r['stationary_prefix'] and r['incoming']==prev,'Broken decreasing physical history')
        prev=r['field']
    z=json.loads((folder/group['point']).read_bytes())
    field=group['field']
    require(r['point']==group['point'] and r['sha256']==group['point_sha256'] and prev==z['field']==field and
            z['source_qualified'] and z['degree']==135 and z['signed_start']==p['signed_180'] and
            mf['outputs'][field['member']]['npy_raw_payload_sha256']['x.npy']==field['x_sha256'] and
            proof['members'][field['member']]==field['npz_sha256'],'Wrong returned 135-degree field')
    x=active.nested.checked_x(folder/field['member'],field['x_sha256'],z['node_contract'])
    result=dict(x=x,field=field,node=z['node_contract'],G3=z['G3'],G5=z['G5'],g={})
    for rule in ('G3','G5'):
        f=group[rule+'_force']
        require(z[rule+'_force']==f and proof['members'][f['member']]==f['npz_sha256'] and
                mf['outputs'][f['member']]['npy_raw_payload_sha256']['g.npy']==f['g_payload_sha256'],
                'Different actual complete gradient')
        with np.load(folder/f['member'],allow_pickle=False) as arr:
            g=arr['g'].copy()
        require(g.shape==x.shape==(2985,) and radial.digest(g)==f['g_payload_sha256'],
                'Changed coefficient or full gradient dimensions')
        result['g'][rule]=g
    return result,ss


def outward(a,p,model,tmp):
    rows={}
    for group in p['opposite_sources']:
        mf=manifest(a,group)
        names=[file for q in group['states'] for file in (q['document'],q['field']['member'])]
        folder,proof=active.spectrum.fetch_members(a,group['producer'],names,tmp)
        for q in group['states']:
            degree=q['degree']
            field=q['field']
            require(degree not in rows and proof['members'][q['document']]==q['sha256'] and
                    proof['members'][field['member']]==field['npz_sha256'] and
                    mf['outputs'][field['member']]['npy_raw_payload_sha256']['x.npy']==field['x_sha256'],
                    'Different outgoing shape or adjacent source')
            d=json.loads((folder/q['document']).read_bytes())
            require(d['field']==field and d['node_contract']==q['node'] and d['degree']==degree and
                    d['target_mm'] is None and d['h_mm']==model.h==.6 and d['L2_dimension']==model.size==2985 and
                    d['material_ring_q']==model.grid.q[model.rings].tolist() and d['L2_source_qualified'],
                    'Outgoing shape belongs to another physical section')
            x=active.nested.checked_x(folder/field['member'],field['x_sha256'],d['node_contract'])
            offset,J=model.projected_equator(np.deg2rad(degree))
            u=offset+J@x
            require(abs(u[0]-d['G5']['C_mm'])<1e-8 and abs(u[1])<1e-8 and max(abs(model.gauge@x))<1e-8,
                    'Outgoing shape no longer has the source control and body frame')
            rows[degree]=dict(x=x,field=field,G3=d['G3'],G5=d['G5'],node=d['node_contract'],
                              previous=d['actual_previous_parent']['x_sha256'])
    require(set(rows)==set(range(5,45,5)) and
            all(rows[d]['previous']==rows[d-5]['field']['x_sha256'] for d in (10,15,20,25,30,40)),
            'Outgoing controls or measured parent links changed')
    zeros=np.zeros(model.size)
    key=radial.digest(zeros)
    require(rows[5]['previous']==key,'The true outgoing five-degree state did not start at natural A')
    pools=dict(total_J=0.,membrane_J=0.,bending_J=0.,quadrature_mid_abs=0.,quadrature_exterior_abs=0.,
               quadrature_interior_abs=0.,maximum_surface_abs=0.,min_area_ratio=1.)
    rows[0]=dict(x=zeros,field=dict(x_sha256=key,definition='X=A'),node='analytic_natural_A',G3=pools,G5=pools,
                 g={'G3':zeros,'G5':zeros})
    return rows


def replay(state,model,solver,old,degree):
    observed={}
    for level in ('G3','G5'):
        row=dict(degree=degree,target_mm=None)
        out,ok=active.observed(model,solver,old,row,state['x'],state['g'][level],state[level])
        require(ok and max(abs(out[k]-state[level][k]) for k in ('C_mm','S_mm','torque_Nm'))<1e-8,
                'The genuine return parent failed its own stationarity, gauge or force replay')
        observed[level]=out
    return observed
