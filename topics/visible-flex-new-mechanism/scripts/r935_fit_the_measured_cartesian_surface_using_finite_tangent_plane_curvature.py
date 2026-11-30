"""A finite curvature- and Gram-controlled Cartesian continuation from the measured two-input shell."""
import argparse
import json
from pathlib import Path
import numpy as np
from r885_complete_named_scientific_operands import raw,sha,put,aid
from r935_direct_public_search_on_the_shared_open_wings import PublicRun,Budget,write_meshes
from r935_six_fifths_arclength_radius_and_the_shallow_hard_ports import Material
from r935_restore_two_complete_gauss_shots_from_one_spectral_state import pair
from r935_two_measured_gauss_fields_and_their_affine_spatial_blend import Fields,Body,Mesh
from r935_solve_two_registered_spatial_shots_on_the_same_full_shell import observe,FAIL,KINDS
from r935_solve_the_cross_shoulder_splines_and_opposite_image import grid,merit
from r935_finite_curvature_cones_in_the_measured_tangent_plane import proposal
from hashlib import sha256
from zipfile import ZipFile


def restore(F,c,files):
    card=c['measured_spatial_parent'];f=files[-1]
    if f.stat().st_size!=card['size'] or sha256(f.read_bytes()).hexdigest()!=card['sha256']:
        raise ValueError('unexpected two-source spatial return')
    with ZipFile(f) as z:
        names=[n for n in z.namelist() if n.split('/')[-1]=='summary.json']
        if len(names)!=1:raise ValueError('ambiguous result')
        record=json.loads(z.read(names[0]))
    (A,a),(B,b)=pair(F,c,files[:-1])
    fields=Fields(c['blend_fields'])
    S=Body(A,B,fields,np.asarray(record['current'],float))
    if (record.get('error') or record['material']!=F.tag() or sha(raw(S.tag()))!=record['scene'] or
        [a['scene'],b['scene']]!=[q['scene'] for q in record['parents']] or
        [len(record['accepted']),len(record['trials'])]!=card['counts'] or
        [sum(record['calls'].values()),sum(record['exclusive_ns'].values())]!=card['paid']):
        raise ValueError('different measured physical parent, proposals, or ledger')
    warm=[]
    for row in record['trials']:
        if np.array_equal(row.get('starting',[]),S.q) and '0.46' in row['method'] and not row['accepted']:
            warm.append(np.asarray(row['step'],float).ravel())
    return S,record,warm


def run(c,files,out):
    out.mkdir(parents=True,exist_ok=True)
    book=PublicRun(c['seconds'],c['cache_mb']);F=Material(book,c['panels'])
    S,source,warm=book.unit('restore the registered shell and read its three accepted spatial controls',
                            [c['measured_spatial_parent'],c['actual_spatial_shot'],c['other_real_gauss']],lambda:restore(F,c,files))
    state=dict(material=F.tag(),measured_parent=c['measured_spatial_parent'],parent_scene=source['scene'],
               initial_steps=52,models=[],trials=[],accepted=[],hold=[],continuous_qualification=False)
    def save():
        state.update(current=S.q.tolist(),scene=sha(raw(S.tag())),steps=52+len(state['accepted']),
                     calls=dict(book.calls),exclusive_ns=dict(book.work))
        put(out/'summary.json',state)
    gs=[grid(F,z,'actual two-branch full-body fit '+str(i)) for i,z in enumerate(c['axis_grids'])]
    ph=np.pi*np.asarray(c['axis_phases'])
    hg=grid(F,c['axis_hold'],'separate full tilted-cap geometry and material grid')
    hp=np.pi*np.asarray(c['axis_hold_phases'])
    def read(Y,g,p,grad=False,hold=False):
        return book.unit('measured complete Cartesian surface, two-sided ball and O(3) registration reads',
                        [Y.tag(),g.id,list(p),grad,hold,c['registered_motion']],lambda:observe(Y,g,p,c['registered_motion'],grad,hold))
    def independent():
        tag=sha(raw(S.tag()))
        if state['hold'] and state['hold'][-1]['scene']==tag:return
        # The complete verified parent already contains this identical interior/cap source and held-out grid.
        previous=source['hold'][-1] if source['hold'] else {}
        if (tag==source['scene'] and previous.get('scene')==tag and
            c['inherited_hold']==[c['axis_hold'],c['axis_hold_phases'],c['registered_motion']] and
            np.array_equal([x[0] for x in previous['whole']['material_sweep']],hp)):
            row=previous['whole'];how='exact parent observation'
        else:
            row=read(S,hg,hp,False,True)[0];how='fresh complete independent observation'
        state['hold'].append(dict(scene=tag,source=how,whole=row))
        save();print('INDEPENDENT_FINITE_TANGENT_CONE',state['steps'],how,row['summary'],flush=True)
    deadline=book.limit;independent()
    try:
        book.limit=deadline-c['axis_reserve']
        for it in range(c['cone_iterations']):
            center=S
            measured=[read(center,g,ph,True) for g in gs]
            base=[merit(m[0],c['physical_weights'],KINDS) for m in measured]
            D=max(m[0]['summary']['D'] for m in measured)
            accepted=False
            for level,ratio in enumerate(c['cone_ratios']):
                settings=dict(c,tangent_cone=dict(c['tangent_cone'],curvature_ratio=ratio))
                extra=warm if it==0 else []
                key=[center.tag(),[g.id for g in gs],list(ph),settings['tangent_cone'],
                     [aid(x) for x in extra],D]
                dq,model=book.unit('two working meshes with full finite old-plane and relative Gram separation',
                            key,lambda:proposal(center,gs,ph,settings,[m[1] for m in measured],D,extra))
                state['models'].append(dict(center=sha(raw(center.tag())),ratio=ratio,model=model))
                save();print('FINITE_TANGENT_CONE_MODEL',it,level,model['center_peaks'],
                             model['records'][-1] if model['records'] else None,flush=True)
                if dq is None or np.max(abs(dq))<1e-9:continue
                for factor in c['cone_scales']:
                    Z=center.trial(factor*dq)
                    try:
                        rows=[read(Z,g,ph)[0] for g in gs]
                    except FAIL as error:
                        state['trials'].append(dict(iteration=it,ratio=ratio,scale=factor,accepted=False,error=repr(error)))
                        save();continue
                    scores=[merit(r,c['physical_weights'],KINDS) for r in rows]
                    sweeps=[r['summary'] for r in rows]
                    ok=all(np.isfinite(s) and s<old-1e-8 for s,old in zip(scores,base))
                    ok=ok and all(z['duplicates']==0 and z['seam']<1e-7 and
                         z['k_tau']<=max(1.001,m[0]['summary']['k_tau']*1.015) for z,m in zip(sweeps,measured))
                    state['trials'].append(dict(iteration=it,ratio=ratio,scale=factor,accepted=bool(ok),scores=scores,
                        center_scores=base,scope=sweeps,controls=Z.q.tolist()))
                    if ok:
                        S=Z;accepted=True
                        state['accepted'].append(dict(index=len(state['trials'])-1,scene=sha(raw(S.tag())),controls=S.q.tolist()))
                    save();print('FINITE_TANGENT_CONE_TRIAL',it,ratio,factor,bool(ok),
                          [[m[k] for k in ('eta','k_tau','squared_ball_margin','registered_lower_over_D','D')] for m in sweeps],flush=True)
                    if ok:break
                if accepted:break
            if not accepted:break
        state['status']='finite tangent-plane search completed'
    except Budget:state['status']='scientific time limit'
    except FAIL as error:state['error']=repr(error);raise
    finally:
        book.limit=deadline
        try:
            independent()
            def snap(W,y,p,b,n):
                C=Mesh(W,hg,b);return dict(complete_six=C.Y,triangles=C.faces)
            state['meshes']=book.unit('write the three full meshes of the selected finite-cone field',
                         [S.tag(),hg.id],lambda:write_meshes(S,hg,[0.,np.pi/2,np.pi],out,snap))
        except (Budget,*FAIL) as error:state['terminal_output_error']=repr(error)
        save();print('FINITE_CARTESIAN_TANGENT_PLANE_FINAL',len(state['accepted']),len(state['trials']),
                     sum(book.calls.values()),sum(book.work.values()),flush=True)


if __name__=='__main__':
    p=argparse.ArgumentParser();p.add_argument('--config',type=Path,required=True)
    p.add_argument('--inputs',nargs='+',type=Path,required=True);p.add_argument('--output',type=Path,required=True)
    a=p.parse_args();run(json.loads(a.config.read_bytes()),a.inputs,a.output)
