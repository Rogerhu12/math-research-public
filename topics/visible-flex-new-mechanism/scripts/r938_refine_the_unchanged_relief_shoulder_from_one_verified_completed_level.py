"""Refine the unchanged relieved shoulder once from one verified completed material field."""
import argparse
import hashlib
import json
from pathlib import Path
import time
import traceback

import numpy as np

import r938_develop_one_full_negative_entrance_and_register_both_rims_of_the_single_spindle_bridge as prior


def checked(root,ref):
    p=root/ref['name']
    with p.open('rb') as f:
        if p.stat().st_size!=ref['bytes'] or hashlib.file_digest(f,'sha256').hexdigest()!=ref['sha256']:
            raise ValueError('Different previously paid shoulder object: '+ref['name'])
    return p


def main():
    ap=argparse.ArgumentParser()
    for k in ('config','input','out'):
        ap.add_argument('--'+k,required=True,type=Path)
    args=ap.parse_args()
    cfg=json.loads(args.config.read_bytes());args.out.mkdir(exist_ok=True,parents=True)
    start=time.perf_counter_ns()
    doc=dict(status='entered',levels=[],old_PDE_solves=0,old_bridge_trials=0,new_resolutions=1)
    def save():
        doc['inner_ns']=time.perf_counter_ns()-start
        p=args.out/'summary.tmp'
        p.write_text(json.dumps(doc,allow_nan=False)+'\n')
        p.replace(args.out/'summary.json')
    save()
    try:
        pin=cfg['previous']
        old_summary=json.loads(checked(args.input,pin['summary']).read_bytes())
        if old_summary['status']!='complete':
            raise ValueError('Expected a completed saved shoulder resolution')
        candidates=[v for v in old_summary['levels'] if v['options']['angles']==pin['angles']]
        if len(candidates)!=1:
            raise ValueError('The verified input must identify exactly one paid resolution')
        old_level=candidates[0]
        if old_level['restorable']!=pin['field']:
            raise ValueError('Different fine input or ledger')
        with np.load(checked(args.input,pin['field']),allow_pickle=False) as h:
            old_s=h['s'].copy();labels=h['material_labels'].copy()
            old_jets=h['six_at_labels'].copy()
            old_coeff=h['shoulder_primary_coefficients'].copy()
            old_theta=h['theta'].copy();old_u=h['material_u'].copy()
            old_rho=h['rho'].copy()
            old_body=h['final_unprojected_radial_frame'].copy()
        if len(old_theta)!=pin['angles'] or old_jets.shape!=(len(old_s),6,len(labels),3):
            raise ValueError('Changed complete old material field')
        times=np.sort(np.r_[old_s,(old_s[:-1]+old_s[1:])/2])
        if np.any(np.diff(times)<=0):
            raise ValueError('Repeated physical meridian station')
        opt=cfg['refinement'];design=cfg['design']
        if opt['angles']!=2*len(old_theta) or times[-1]!=design['shoulder_length']:
            raise ValueError('Expected the next angular refinement of exactly the same shoulder')
        doc['paid_input']=dict(run=pin['run'],job=pin['job'],summary=pin['summary'],field=pin['field'],
            retained_old_rings=len(old_s),old_final=old_level['rings'][-1],
            old_waist=old_level['waist'],old_angular_closure=old_level['final_angular_development'])
        save()
        new=prior.level(args.out,opt,design,times,labels,doc,save)
        old_indices=np.searchsorted(times,old_s)
        if not np.array_equal(times[old_indices],old_s):
            raise ValueError('Original radial stations were not retained')
        err=np.linalg.norm(new['jets'][old_indices]-old_jets,axis=-1)
        old_waist=prior.model.Waist(design,old_level['options']['waist_gauss'])
        old_clock=prior.model.Meridian(design)
        old_reader=prior.geom.AngleRead(old_waist,labels[::2]+.271*(2*np.pi/len(labels)),len(old_theta))
        new_reader=prior.geom.AngleRead(new['wa'],old_reader.u,opt['angles'])
        fine_ref=args.out/doc['levels'][0]['restorable']['name']
        with np.load(fine_ref,allow_pickle=False) as h:
            new_coeff=h['shoulder_primary_coefficients'].copy()
        interior=[]
        # These are new comparisons of two continuous maps at points not used
        # in either original station read. No old evolution is rerun.
        for j in np.unique(np.r_[np.arange(0,len(old_s)-1,4),len(old_s)-2]):
            s=float(old_s[j]+.413*(old_s[j+1]-old_s[j]))
            A=prior.geom.inside_shoulder(old_waist,old_clock,old_reader,s,old_s,old_coeff)
            B=prior.geom.inside_shoulder(new['wa'],new['mer'],new_reader,s,times,new_coeff)
            interior.append(dict(s=s,six=np.linalg.norm(A-B,axis=-1).max(axis=1).tolist(),
                new_position=prior.geom.measures(B[:,None],.25,np.array([new['mer'].data(s)[0]]))))
        theta_u=new['wa'].evaluate(new['theta'][::2])[0]
        doc['same_fixed_input_comparison']=dict(
            full_stored_six=err.max(axis=(0,2)).tolist(),
            last_stored_six=err[-1].max(axis=1).tolist(),
            largest_at_each_ring=err.max(axis=-1).tolist(),
            same_theta_material_label=float(np.max(abs(theta_u-old_u))),
            same_theta_final_body=np.linalg.norm(new['body'][:,::2]-old_body,axis=-1).max(axis=1).tolist(),
            old_mean=old_waist.mu,new_mean=new['wa'].mu,
            new_shifted_interiors=interior)
        doc['status']='complete'
        doc['scope']='One new '+str(opt['angles'])+'-angle evolution of the same mathematical shoulder; all old and new finite definitions are separate. Differences and sampled geometry are numerical evidence, not continuous C2 enclosures. No old shoulder evolution, disk solve, or old bridge trial is repeated.'
        save()
    except Exception as err:
        doc.update(status='partial',exception=repr(err),traceback=traceback.format_exc())
        save()
        raise

if __name__=='__main__':
    main()
