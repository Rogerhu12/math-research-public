"""Apply the two directional PL cover to a selected, already materialized constant-amplitude history."""
import argparse
import hashlib
from io import BytesIO
import json
from pathlib import Path
import time
from zipfile import ZipFile
import numpy as np
from r851_native_paid_book import aid,save_json
from r938_adaptive_two_directed_distances_of_the_complete_rotating_shell import certify


def digest(path):
    with open(path,'rb') as f:return hashlib.file_digest(f,'sha256').hexdigest()


def exact_member(z,name):
    paths=[v.filename for v in z.infolist() if v.filename.rsplit('/',1)[-1]==name]
    if len(paths)!=1:raise ValueError('missing unique '+name)
    return z.read(paths[0])


def stored_core_peaks(z,state):
    """Locate the prior cached raw rows from their area-invariant nine translation derivatives."""
    records=[]
    for it,step in enumerate(state['raw_steps']):
        name='actual-90-columns-'+str(it)+'.npz'
        with np.load(BytesIO(exact_member(z,name)),allow_pickle=False) as paid:
            if aid(paid['q'])!=step['at']:raise ValueError('different cached J coordinate')
            for grid,stat in enumerate(step['mesh_reports']):
                na=(20,31)[grid]
                l1=47/40;l2=13/20;h=1/32
                # The original two-buffer knots and the exact node filters of the paid measure.
                def nodes(lo,hi,k,knots,a,b):
                    return np.unique(np.r_[np.linspace(lo,hi,k),[x for x in knots if a<x<b]])
                x1=nodes(.012,l1-.012,(12,17)[grid],[h,l1-h,l1/8,5*l1/8,15*l1/16],.01,l1-.01)
                x2=nodes(.043,l2-.052,(10,14)[grid],[h,l2-h,3*l2/8,3*l2/4,15*l2/16],.042,l2-.051)
                J=paid['J'+str(grid)].reshape(-1,3,90);r=paid['r'+str(grid)].reshape(-1,3)
                cut=len(x1)*na
                if len(r)!=(len(x1)+len(x2))*na or np.any(J[:cut,:,45:]!=0.) or np.any(J[cut:,:,:45]!=0.):
                    raise ValueError('paid radial blocks and original source labels disagree')
                arm=int(np.argmax(stat['individual']));shift=45*arm
                peak=float(stat['peak']);ref=np.asarray(stat['peak_column'])[shift+36:shift+45]
                block=r[cut:] if arm else r[:cut]; JJ=J[cut:] if arm else J[:cut]
                x=x2 if arm else x1
                e,f,g=block.T
                matrices=np.array([[e,f],[f,g]]).transpose(2,0,1)
                lam,V=np.linalg.eigh(matrices);ids=np.argmax(abs(lam),axis=1);ii=np.arange(len(lam))
                val=lam[ii,ids];u,w=V[ii,:,ids].T
                col=np.sign(val)[:,None]*(u[:,None]**2*JJ[:,0]+2*(u*w)[:,None]*JJ[:,1]+w[:,None]**2*JJ[:,2])
                # The angular density does not vary under pure Cartesian center translations.
                # At the recorded extremum weight=abs(weighted eigenvalue)/paid unweighted peak.
                weight=abs(val)/max(peak,1.e-300);ok=weight>1.e-14
                discrepancy=np.full(len(weight),np.inf)
                est=col[ok,shift+36:shift+45]/weight[ok,None]
                discrepancy[ok]=np.linalg.norm(est-ref,axis=1)/max(1.,np.linalg.norm(ref))
                candidates=np.flatnonzero(discrepancy<2.e-8)
                out=[]
                for row in candidates[:12]:
                    a,b=divmod(int(row),na)
                    out.append(dict(radial_slot=a,raw_angular_slot=b,bridge_arclength=float(x[a]),
                        raw_theta=float(2*np.pi*(b+(.317 if grid else 0.))/na),
                        reconstructed_signed_relative_three_Gram=(block[row]/weight[row]).tolist(),
                        nine_center_column_discrepancy=float(discrepancy[row])))
                records.append(dict(iteration=it,mesh=grid,q=step['at'],core=('first','middle')[arm],
                    all_core_peaks=stat['individual'],raw_peak=peak,candidate_count=len(candidates),
                    center_fingerprint_norm=float(np.linalg.norm(ref)),candidates=out,
                    unique_stored_fingerprint=bool(len(candidates)==1 and np.linalg.norm(ref)>1.e-8)))
    return records


def measure(cfg,archive,actual_sha,mode,out):
    if digest(archive)!=actual_sha:raise ValueError('the selected archive digest does not match')
    out.mkdir(exist_ok=True)
    result=dict(source_archive_sha256=actual_sha,mode=mode,mesh_reports=[],smooth_curvature_certified=False,
                whole_continuum_qualification=False,scientific_seconds=0.,all_four_tables_completed=False)
    with ZipFile(archive) as z:
        if mode=='initial':
            if actual_sha!=cfg['first_orbit']['sha256'] or archive.stat().st_size!=cfg['first_orbit']['bytes']:
                raise ValueError('different original constant-amplitude orbit')
            state=json.loads(exact_member(z,'constant-amplitude-orbit.json'))
            if state['history_endpoint_amplitudes']!=[.08,.08]:raise ValueError('wrong original history')
            q=np.load(BytesIO(exact_member(z,'constant-amplitude-q.npy')),allow_pickle=False)
            if aid(q)!=state['constant_history_q']:raise ValueError('original coordinates changed')
            reports=state['meshes']
            base='registered-phase-zero-';key='piece';result['state_status']='original registered initial state'
        else:
            state=json.loads(exact_member(z,'raw-angle-search-state.json'))
            if state.get('history')!='same gamma=.08 at every phase' or state['material']!=cfg['fixed_material']:
                raise ValueError('different history or fixed material')
            q=np.asarray(state['last_raw_q'],dtype=float)
            if 'latest_raw_q_id' not in state or aid(q)!=state['latest_raw_q_id']:
                raise ValueError('a new retained proposal on both physical orbit grids is required')
            bound=cfg['default_retained']
            if actual_sha==bound['sha256'] and (archive.stat().st_size!=bound['bytes'] or aid(q)['sha256']!=bound['q']):
                raise ValueError('different official retained operands')
            reports=state['final_swept_PL']
            base='retained-swept-reference-';key='labels';result['state_status']='retained raw spatial proposal'
            result['whole_step_accepted']=any(i.get('accepted')==aid(q) for i in state['whole_accepted'])
            result['producer']=dict(whole_accepted=state['whole_accepted'],new_units=state['new_units'],
                new_exclusive_seconds=state['new_exclusive_seconds'],baseline_full=state.get('baseline_full'),
                trial_full=state.get('trial_full'),material_core_initial=state.get('material_core_initial'),
                material_core_proposal=state.get('material_core_proposal'),
                first_forward_to_base_ratios=state['preserved_original_ratios'],
                retained_forward_to_base_ratios=[item['PL_ratio_lower'] for item in reports],
                accepted_q=aid(state['q']),retained_raw_q=aid(q))
            result['producer']['artifact_member_names']=z.namelist()
            result['producer']['original_raw_variation_checks']=json.loads(exact_member(z,'raw-J-vs-two-original-physical-fields.json'))
            started=time.perf_counter()
            try:
                result['producer']['stored_raw_core_peak_fingerprints']=stored_core_peaks(z,state)
            except (ValueError,KeyError,IndexError,ArithmeticError) as e:
                result['producer']['stored_raw_core_peak_fingerprints_unavailable']=repr(e)
            result['producer']['stored_peak_analysis_seconds']=time.perf_counter()-started
            result['producer']['whole_four_grid_raw_labels_and_six_jets_saved']=False
            result['producer']['whole_four_grid_contents']='Producer saved eta, rms, gates and diameter in each original summary; full() retained each full chart only in its working ledger outside the uploaded directory'
            print('R938_READ_COMPLETED_CONSTANT_90',json.dumps(result['producer']),flush=True)
        result['q']=aid(q)
        if len(reports)!=2:raise ValueError('two measured physical meshes required')
        for stage in (0,1):
            raw=exact_member(z,base+str(stage)+'.npz')
            with np.load(BytesIO(raw),allow_pickle=False) as data:
                if not np.array_equal(data['q'],q):raise ValueError('mesh and q mismatch')
                p=data['vertices'];f=data['faces'];labels=data[key]
                if aid(data['t'])!=reports[stage]['true_radial_labels'] or aid(data['phi'])!=reports[stage]['angular_labels']:
                    raise ValueError('different marked material grid')
            item=dict(input_npz_sha256=hashlib.sha256(raw).hexdigest(),stage=stage,orders=[])
            result['mesh_reports'].append(item)
            for order in (0,1):
                save_json(out/'all-time-macro.json',result)
                start=time.perf_counter()
                file=out/('cover-'+str(stage)+'-'+str(order)+'.npz')
                r=certify(p,f,labels,reports[stage],order,cfg,file)
                r['seconds']=time.perf_counter()-start;r['cover_sha256']=digest(file)
                result['scientific_seconds']+=r['seconds'];item['orders'].append(r)
                save_json(out/'all-time-macro.json',result)
                print('R938_BIDIRECTIONAL_PL_ORDER',stage,order,
                      json.dumps({k:r[k] for k in ('ratio_lower','ratio_upper','below_threshold','above_threshold','leaf_cells',
                                                  'unresolved_at_requested_threshold','seconds','cover_sha256')}),flush=True)
            from fractions import Fraction as F
            item['Hausdorff_ratio_lower']=str(max(F(r['ratio_lower']) for r in item['orders']))
            item['Hausdorff_ratio_upper']=str(max(F(r['ratio_upper']) for r in item['orders']))
            item['all_time_PL_strictly_below_threshold']=all(z['below_threshold'] for z in item['orders'])
            item['all_time_PL_at_least_threshold']=any(z['above_threshold'] for z in item['orders'])
    result['all_four_tables_completed']=True
    save_json(out/'all-time-macro.json',result)
    print('R938_BIDIRECTIONAL_PL_FINAL',json.dumps({**result,'mesh_reports':[
        {k:v for k,v in x.items() if k!='orders'} for x in result['mesh_reports']]}),flush=True)


def main():
    p=argparse.ArgumentParser()
    for k in ('config','archive','out'):p.add_argument('--'+k,type=Path,required=True)
    p.add_argument('--sha256',required=True);p.add_argument('--mode',required=True,choices=['initial','retained'])
    args=p.parse_args();cfg=json.loads(args.config.read_text())
    for path,sha in cfg['source_sha256'].items():
        if digest(path)!=sha:raise ValueError('different certificate source '+path)
    measure(cfg,args.archive,args.sha256,args.mode,args.out)


if __name__=='__main__':main()
