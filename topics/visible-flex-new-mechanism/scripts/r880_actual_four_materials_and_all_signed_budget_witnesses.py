"""Apply R877's necessary condition to four genuine R860/R862 candidate records."""
import argparse
import hashlib
import json
import os
from fractions import Fraction as Q
from pathlib import Path
import time
import traceback

import numpy as np
from r851_native_paid_book import ClockStop,aid,plain,rebuild,save_json,sha
from r858_book_and_completed_donor import Paid
from r880_marked_positive_circle_and_actual_curvature_budget import Material,packed,signed_test,stationary_pair,weights


def unbox(d):
    return tuple(Q(int(n),int(m)) for n,m in d)


def data_sources(folder):
    rec=json.loads((folder/'receipt.json').read_bytes())
    def check(file):
        doc=rec['members'][file];p=folder/file
        with p.open('rb') as f:
            if p.stat().st_size!=doc['bytes'] or hashlib.file_digest(f,'sha256').hexdigest()!=doc['sha256']:
                raise IOError('changed original selected file '+file)
        return p
    def read(file):return json.loads(check(file).read_bytes())
    old=read('r860-final.json');fc=read('r862-final.json');p=read('r860-provider.json')
    sel=read('r860-selected.json')
    mother=[float.fromhex(v) for v in p['previous_33']['original_cut']['original_float64_hex']]
    def mesh(filename):
        spec=rec['geometries'][filename];gp=check(filename)
        with np.load(gp,allow_pickle=False) as z:
            doc=json.loads(z['meta'].tobytes())
            if (doc['id']!=old['identity'] or doc['kind']!=spec['kind'] or plain(doc['key'])!=plain(spec['key'])
                    or spec not in sel.values()):raise ValueError('geometry does not have the original physical identity')
            m=doc['data']['mesh']
            return {k:rebuild(m[k],z) for k in ('material_phi','phase','points','faces','label')}
    return rec,p,old,fc,mother,mesh


def geometry_tests(book,rec,old,reader):
    rays=[]
    count=old['actual']['history'][-1]['design_count']
    shape=aid(old['actual']['q'][:-count])
    for name,spec in sorted(rec['geometries'].items()):
        if spec['key'][-2]!=shape:raise ValueError('the stationary geometry comes from another actual shape')
        rays.append(book.unit('r880_two_actual_stationary_points_and_analytic_label_chord',
                    [rec['members'][name],spec['key']],lambda:stationary_pair(reader(name),spec['key'][-1])))
    common=max(Q(row['common_lower']) for row in rays)
    hard=2*Q.from_float(1.05)
    ideal=2*(Q.from_float(1.05+.001)+Q.from_float(.070))
    return rays,{'hard_outer_circle':1/(Q(3,100)*hard),
        'common_actual_and_analytic_nodes':1/(Q(3,100)*max(common,hard)),
        'analytic_turn_antipodes':1/(Q(3,100)*ideal),'fixed_radius':1/Q(68,1000)}


def designs(fc,old,cfg):
    out=[]
    for idx,(stage,spec) in enumerate(zip(fc['actual']['history'],cfg['levels'],strict=True)):
        q=stage['inputq'];nd=spec['design']+1
        if (aid(q)!=stage['q'] or stage['stage']!=idx or stage['accepted']!=0 or
                any(q[-2*nd:]) or stage['stop']!='complete_real_field_differential_unverified'):
            raise ValueError('missing genuine retained pre-trial zero design')
        out.append((dict(source='R862',identity=fc['identity'],stage=idx,q=stage['q'],design_count=2*nd,
                         accepted=0,frozen=False,coefficients=q[-2*nd:]),q[-2*nd:]))
    st=old['actual']['history'][-1];q=old['actual']['q'];count=st['design_count']
    if len(q)!=439 or count!=10 or aid(q)!=st['q'] or old['material_selected'] is not None:
        raise ValueError('different original final R860 439 design')
    out.append((dict(source='R860',identity=old['identity'],stage=st['level'],q=st['q'],
                     design_count=count,accepted=old['actual']['accepted'],frozen=False,
                     coefficients=q[-count:]),q[-count:]))
    return out


def run(book,folder,config):
    rec,provider,old,fc,mother,readmesh=data_sources(folder)
    witness,Ms=geometry_tests(book,rec,old,readmesh)
    sources=designs(fc,old,config)
    material_results={};inputs=[]
    hs=[Q(1,4),Q(3,8),Q(1,2),Q(5,8),Q(3,4),Q(7,8),Q(1)]
    constants={h:weights(h) for h in hs}
    ts=[Q(i,4096) for i in range(1,257)]+[Q(i,4096) for i in range(264,513,8)]
    for origin,coefs in sources:
        pair=np.asarray(coefs,dtype='<f8').reshape(2,-1)
        field=Material(mother,[[Q.from_float(float(x)) for x in row] for row in pair])
        key=sha(plain([provider['previous_33']['original_cut'],field.key]).encode())
        inputs.append(dict(**origin,actual_design_key=key))
        if key in material_results:continue
        eligible={}; decisions={};previous_t=Q(0);arc=(Q(0),Q(0));positive=0
        for t in ts:
            def row():
                length,formula,V,K=field.step(previous_t,t,arc)
                panels={}
                if K[0]>0:
                    for name,M in Ms.items():
                        panels[name]=[signed_test(length,V,h,M,constants[h]) for h in hs]
                return dict(material=formula,tests=panels,positive=K[0]>0,
                    exact_arc_centers=['0','pi/2'],positive_or_negative_second_form='both signs',
                    source_metric=key,previous_t=str(previous_t))
            k=[key,str(previous_t),str(t),packed(arc),[str(M) for M in Ms.values()]]
            item=book.unit('r880_actual_radial_step_curvature_and_both_signed_hard_arcs',k,row)
            previous_t=t;arc=unbox(item['material']['arclength'])
            if not item['positive']:continue
            positive+=1
            file='r880_actual_radial_step_curvature_and_both_signed_hard_arcs-'+sha(plain([
                    book.id,'r880_actual_radial_step_curvature_and_both_signed_hard_arcs',k]).encode())+'.npz'
            for name,rows in item['tests'].items():
                for cell in rows:
                    if not cell['hemisphere']:continue
                    eligible[name]=eligible.get(name,0)+1
                    if cell['strict_necessary_condition_fails'] and name not in decisions:
                        decisions[name]=dict(material=item['material'],signed=cell,native_file=file)
        material_results[key]=dict(inputs_are_frozen=False,original_deep_normalizer_bound=packed(field.coeff),
            intervals=len(ts),positive_curvature_latitudes=positive,hemisphere_tests=eligible,
            budgets={tag:dict(M=str(M),strict_rejection=tag in decisions,
                    first_witness=decisions.get(tag)) for tag,M in Ms.items()})
    return dict(source_inputs=inputs,distinct_materials=material_results,
        static_pairs=witness,reference_curvature_bounds={n:str(v) for n,v in Ms.items()},
        original_R860_units=3904,original_R862_units=3884,original_R855_units=33,
        original_R862_columns=810,original_R862_spectra=3,old_signed_fields_or_trials_recomputed=0,
        new_physical_shape_acceptances=0,conclusion_applies_to_exact_material_only=True)


def main():
    p=argparse.ArgumentParser()
    for n in ('request-path','config','parent','state'):p.add_argument('--'+n,type=Path,required=True)
    a=p.parse_args()
    if os.environ.get('GITHUB_ACTIONS')!='true' or os.environ.get('GITHUB_REPOSITORY','').lower()!='rogerhu12/math-research-public':
        raise SystemExit('registered public allocation required')
    req=json.loads(a.request_path.read_bytes())
    for name,digest in req['source_sha256'].items():
        if sha(Path(name).read_bytes())!=digest:raise ValueError('different registered source '+name)
    config=json.loads(a.config.read_bytes())
    raw=(a.parent/'receipt.json').read_bytes()
    ident=dict(science=req['scope']['scientific_bindings'],original=req['scope']['source'],
               config=sha(a.config.read_bytes()),original_final_files=json.loads(raw)['members'])
    book=Paid(a.state,ident,req['scope']['new_scientific_budget_seconds'])
    reason='completed';error=None;result=None
    try:result=run(book,a.parent,config)
    except ClockStop:reason='paid_partial'
    except Exception as exc:reason='scientific_error';error=repr(exc);traceback.print_exc()
    out=dict(kind=reason,next=book.next if reason=='paid_partial' else None,identity=book.id,
        new_paid=len(book.saved),new_scientific_seconds=book.cost,archive_io=book.io,
        elapsed=time.monotonic()-book.start,source_transport_sha256=sha(raw),actual=result,error=error)
    save_json(a.state/'final.json',out);print('R880_ACTUAL_HARD_DISK_CURVATURE_BUDGETS',plain(out),flush=True)
    if error:raise SystemExit(1)


if __name__=='__main__':main()
