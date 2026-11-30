"""Continue the completed eleven-step shell with fixed material, ring poses, positive charts and Cartesian steps."""
import argparse,json,zipfile,hashlib
from pathlib import Path
import numpy as np
from r885_complete_named_scientific_operands import put,aid
from r935_actual_broad_shoulder_and_shared_closed_material import Material,Seed,A,B
from r935_solve_the_whole_actual_broad_shoulder import observe,report,observer,FAIL
from r935_whole_core_sparse_cartesian_spline_differential import Basis,Surface
from r935_public_all_coefficients_periodic_spatial_solve import jac_check,linear_system
from r935_bounded_signed_contact_rows_and_close_material_pairs import repair_directions,check_contacts
from r935_actual_whole_image_witness_and_signed_restoration_columns import hold_fd
from r935_full_log_metric_and_ordered_contact_spline_derivatives import check_log,better
from r935_positive_two_coordinate_spline_changes_on_the_same_material import material_step,check_chart,Registered
from r935_direct_public_search_on_the_shared_open_wings import PublicRun,Budget,write_meshes
from r935_postregistered_shell_and_clamped_spatial_jets import snapshot
from r935_wide_turn_physical_restoration_on_the_same_complete_material import improves,compact,metrics
from r935_whole_shell_search_on_the_bounded_flat_return_material import geometry_passes
from r935_finite_latitude_poses_on_the_broad_shoulder import Posed,check,proposals


def restore(F,archive,cfg):
    req=cfg['parent']
    if archive.stat().st_size!=req['size'] or hashlib.sha256(archive.read_bytes()).hexdigest()!=req['sha256']:
        raise ValueError('incorrect eleven-step artifact')
    with zipfile.ZipFile(archive) as z:
        names=[x for x in z.namelist() if x.split('/')[-1]=='summary.json']
        if len(names)!=1:raise ValueError('missing unique original state')
        prior=json.loads(z.read(names[0]))
    if prior['fixed']!=F.tag() or F.tag()[1]!=req['material'] or len(prior['accepted'])!=11:
        raise ValueError('different target or incomplete source shape')
    S=Seed(F,prior['chosen_center_translation_power']);tags=[]
    for u in prior['accepted']:
        co=np.asarray(u['coefficients'],float);S=Surface(S,Basis(u['knots'],u['angular']),co);tags.append(aid(co))
    oracle=prior['stages'][-1]['three_grids'][2]['sections']['entire']
    sample=S.orbit(np.array([oracle['y']]),np.array([oracle['phi']]),0.)['six'][0,1:3]
    debit=np.max(np.abs(sample@sample.T-oracle['actual_Gram']))
    if not np.isfinite(debit) or debit>2e-10:raise ArithmeticError('actual prior material point does not match')
    return S,dict(run=req['run'],artifact=req['id'],shape=aid(np.frombuffer(json.dumps(tags).encode(),dtype=np.uint8)),
                  direction_hashes=tags,drift=prior['chosen_center_translation_power'],worst=oracle,gram_replay=debit)


def boundary_and_sections(S,grid):
    result=report(S,grid)
    for part in result.values():
        h=np.asarray(part['actual_Gram']);m=np.asarray(part['frozen_Gram'])
        part['perpendicular_squared_speed_over_target']=(h[0,0]-h[0,1]**2/h[1,1])/m[0,0]
        part['normalized_shear']=h[0,1]/np.sqrt(m[0,0]*m[1,1])
    return result


def run(cfg,archive):
    book=PublicRun(cfg['seconds'],cfg['cache_mb']);out=Path(cfg['output']);out.mkdir(exist_ok=True,parents=True)
    F=Material(book,cfg['panels']);S,history=restore(F,archive,cfg)
    st=dict(material=F.tag(),parent=history,accepted=[],candidates=[],checks=[],stages=[],
            finite_geometry=False,whole_qualification=False,continuous=False)
    save=lambda:put(out/'summary.json',st)
    save();print('restored eleven actual latitude updates',history,flush=True)
    try:
        for k,level in enumerate(cfg['levels']):
            breaks=np.unique(np.r_[np.linspace(0.,1.,level['radial_intervals']+1),A,B])
            basis=Basis(breaks,level['angular_modes'])
            nets=[observer(book,level,cfg,basis,F,i) for i in range(3)]
            phases=np.linspace(0.,np.pi,level['phases']).tolist()
            grids,score=observe(S,nets[:2],phases)
            for it in range(level['iterations']):
                moved=False
                for kind in ('pose','chart','Cartesian'):
                    if kind=='pose':
                        signed=[check(S,grids,basis,cfg['directions'][0],cfg['signed_step'])]
                        specs=[(name,Posed,q,meta) for name,q,meta in proposals(S,grids,basis,score['physical'],level)]
                    else:
                        diff=linear_system(grids,S,basis)
                        if kind=='chart':
                            signed=check_chart(S,grids,diff,basis,cfg['directions'][0],cfg['signed_step'])
                            # Each finite chart already respects its global triangular orientation bound.
                            raw=material_step(S,diff,basis,nets[:2],phases,level,score['gram'],score['log'])
                            specs=[('clamped two-coordinate chart',Registered,q,dict(floors=t.floors,preselect=obj))
                                   for obj,t,read,q in raw[:2]]
                        else:
                            signed=[*jac_check(grids,diff,S,basis,cfg['directions'][:1],cfg['signed_step']),
                                *check_log(grids,diff,basis,S,cfg['directions'][:1],cfg['signed_step']),
                                hold_fd(S,grids,basis,score['physical'],cfg['directions'][1],cfg['signed_step']),
                                check_contacts(S,grids,basis,level['pairs_per_sign'],level['contact_band'],
                                               cfg['directions'][0],cfg['signed_step'])['relative']]
                            raw,meta=repair_directions(S,grids,diff,score['physical'],basis,level)
                            specs=[('physical operator '+str(i),Surface,q,meta['operators'][i]) for i,q in enumerate(raw)]
                    st['checks'].append(dict(k=k,it=it,kind=kind,signed=signed));save()
                    if not np.isfinite(signed).all() or max(signed)>cfg['jac_tol']:
                        print('signed verification failed',k,it,kind,signed,flush=True);continue
                    offers=[]
                    for name,constructor,q,meta in specs:
                        for fraction in ([1.] if kind=='chart' else cfg['fractions']):
                            co=fraction*q
                            try:
                                new=constructor(S,basis,co);ng,ns=observe(new,nets[:2],phases)
                                yes=improves(ns,score)
                                if kind=='chart':yes=yes and better(ns['gram'],ns['log'],score['gram'],score['log'])
                                m=metrics(ns)
                                row=dict(k=k,it=it,kind=kind,mode=name,fraction=fraction,eligible=bool(yes),
                                         true_geometry=bool(geometry_passes(ns['physical'])),**compact(ns))
                                if yes:offers.append(((not row['true_geometry'],8*m[0]+m[1]+.30*m[2]),new,ng,ns,co,row))
                            except FAIL as error:row=dict(k=k,it=it,kind=kind,mode=name,fraction=fraction,error=str(error))
                            st['candidates'].append(row)
                    if offers:
                        _,S,grids,score,co,row=min(offers,key=lambda t:t[0]);moved=True
                        st['accepted'].append(dict(k=k,it=it,kind=kind,mode=row['mode'],breaks=basis.name,
                                                   q=co.tolist(),true_geometry=row['true_geometry']))
                        print('whole shape and fixed material step',row,flush=True)
                    save()
                if not moved:break
            stage=[]
            for nr,net in enumerate(nets):
                ph=phases if nr<2 else np.linspace(0.,np.pi,2*level['phases']+1).tolist()
                g,z=observe(S,[net],ph);parts=boundary_and_sections(S,g[0])
                stage.append(dict(metrics=compact(z),physical=z['physical'][0],phase_gram=z['gram'][0],parts=parts))
                print('registered ring and Cartesian final',k,nr,compact(z),parts['entire'],flush=True)
            st['stages'].append(stage);st['finite_geometry']=all(geometry_passes([o['physical']]) for o in stage)
            st['exports']=write_meshes(S,nets[-1],[0.,np.pi/2,np.pi],out,snapshot);save()
        st['status']='completed finite same-material shape search'
    except Budget as error:st['status']='budget at '+str(error)
    except FAIL as error:st['status']='unresolved '+str(error)
    finally:
        st['costs']=dict(book.work);st['calls']=dict(book.calls);save()
        print(st.get('status','unexpected failure'),len(st['accepted']),flush=True)


if __name__=='__main__':
    p=argparse.ArgumentParser();p.add_argument('--config',type=Path,required=True);p.add_argument('--archive',type=Path,required=True)
    a=p.parse_args();run(json.loads(a.config.read_bytes()),a.archive)
