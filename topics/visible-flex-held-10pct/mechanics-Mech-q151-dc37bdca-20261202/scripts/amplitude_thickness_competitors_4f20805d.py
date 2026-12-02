"""Cross-evaluate the two saved H150 K17 thicknesses and compare phase-only states with prescribed F_alpha."""
import argparse
import csv
import hashlib
import json
from pathlib import Path


RUN='46931697963'
REV='fa0a95e4e175de96e00964c071820d20b799863f'
PHASE_SHA='bc98b1a588a998f18849288eb805edc723bf4865e59b60c564ee5f4f4daa7bd9'
BASE=Path(__file__).resolve().parents[1]


def sha(path):
    return hashlib.sha256(path.read_bytes()).hexdigest()


def load_case(tag):
    root=BASE/'results/runs'/RUN/('extension-1-free-all-H150-h'+tag+'-K17')
    receipt=root/'run.json'
    rec=json.loads(receipt.read_bytes())
    if rec['source_sha']!=REV or rec['solver_step']!='success':
        raise ValueError('Incomplete or wrong original source')
    by_kind={}
    sources={'run_receipt':sha(receipt)}
    for kind in ('amplitude','cycle'):
        name,=[n for n in rec['outputs'] if n.startswith('4f20805d-'+kind) and n.endswith('.json')]
        path=root/'output'/name
        fine=path.with_name(path.stem+'-readback.csv')
        for p in (path,fine):
            if sha(p)!=rec['outputs'][p.name]['sha256']:
                raise ValueError('Signed field readback differs: '+p.name)
            sources[p.name]=sha(p)
        doc=json.loads(path.read_bytes())
        with fine.open(newline='') as f:
            rows=list(csv.DictReader(f))
        if doc['status']!='complete_solver_grid' or len(rows)!=len(doc['states']):
            raise ValueError('Incomplete controls or readback rows')
        for i,(r,q) in enumerate(zip(doc['states'],rows)):
            if (int(q['ordinal'])!=i or int(q['index'])!=r['index'] or q['branch']!=r['branch']
                or float(q['degree'])!=r['degree']):
                raise ValueError('Independent ordinal does not match its native state')
        by_kind[kind]=doc,rows
    return by_kind,sources


def part(record,dense):
    return float(record['membrane_J']),float(record['bending_J']),float(record['shell_J' if dense else 'total_J'])


def main():
    p=argparse.ArgumentParser(description=__doc__)
    p.add_argument('--out',type=Path,required=True)
    a=p.parse_args()
    a.out.mkdir(parents=True,exist_ok=True)
    thin,thin_inputs=load_case('010')
    thick,thick_inputs=load_case('060')
    fpath=BASE/'results/runs/46709564962/phase-fine/phase_q151_n512_g4.csv'
    if sha(fpath)!=PHASE_SHA:
        raise ValueError('Prescribed reference changed')
    with fpath.open(newline='') as f:
        orbit={round(float(q['alpha_deg']),8):q for q in csv.DictReader(f)}
    cases=[]
    summaries={}
    zero=1e-14
    for kind in ('amplitude','cycle'):
        lo,ld=thin[kind]
        hi,hd=thick[kind]
        if (lo['h_mm'],hi['h_mm'])!=(.1,.6):
            raise ValueError('Unexpected thickness')
        for key in ('size','scale','nr','nt','K','M','n_coeff','C0_mm','raw_angles_deg','kind'):
            if lo[key]!=hi[key]:
                raise ValueError('Different fields, trial space, ring or control')
        for key in ('source_revision','script_sha256','input_sha256','parameter_sha256','numpy'):
            if lo['provenance'][key]!=hi['provenance'][key]:
                raise ValueError('Original input or implementation changed')
        begin=len(cases)
        for i,(x,xf,y,yf) in enumerate(zip(lo['states'],ld,hi['states'],hd,strict=True)):
            if any(x[k]!=y[k] for k in ('degree','branch','index','target_mm')):
                raise ValueError('Thickness pair has different physical controls')
            row=dict(kind=kind,ordinal=i,branch=x['branch'],degree=x['degree'],target_mm=x['target_mm'],
                     C_fraction_h010=x['C_over_C0'],C_fraction_h060=y['C_over_C0'])
            for name,u,v,dense in [('native',x,y,False),('fine',xf,yf,True)]:
                lm,lb,le=part(u,dense)
                hm,hb,he=part(v,dense)
                row[name+'_h010_own_J']=le
                row[name+'_h060_own_J']=he
                row[name+'_h010_gain_J']=hm/6+hb/216-le
                row[name+'_h060_gain_J']=lm*6+lb*216-he
                row[name+'_M010_minus_M060_J_per_mm']=lm/.1-hm/.6
                row[name+'_B010_minus_B060_J_per_mm3']=lb/.1**3-hb/.6**3
            if kind=='cycle':
                ref=orbit[round(x['degree'],8)]
                first=float(ref['Um_J'])/6+float(ref['Ub_J'])/216
                last=float(ref['U_J'])
                row.update(F_h010_J=first,F_h060_J=last,
                           h010_fine_over_F=row['fine_h010_own_J']/first if first>1e-12 else None,
                           h060_fine_over_F=row['fine_h060_own_J']/last if last>1e-12 else None)
            cases.append(row)
        cohort=cases[begin:]
        stats={}
        for name in ('native','fine'):
            pairs=[(v[name+'_h010_gain_J'],v[name+'_h060_gain_J']) for v in cohort]
            stats[name]=dict(violations=sum(min(z)<-zero for z in pairs),both_strict_gains=sum(min(z)>zero for z in pairs),
                       smallest_h010_gain_J=min(z[0] for z in pairs),smallest_h060_gain_J=min(z[1] for z in pairs))
        summaries[kind]=dict(count=len(cohort),**stats)
    dest=a.out/'free_shell_H010_H060_competitors_4f20805d.csv'
    columns=list(dict.fromkeys(k for item in cases for k in item))
    with dest.open('w',newline='') as f:
        w=csv.DictWriter(f,fieldnames=columns,lineterminator='\n')
        w.writeheader()
        for row in cases:
            w.writerow({k:format(v,'.12g') if isinstance(v,float) else v for k,v in row.items()})
    result=dict(schema='q151-two-thickness-feasible-competitors-4f20805d-v1',source_revision=REV,run=RUN,
                source_sha256={'h010':thin_inputs,'h060':thick_inputs,'prescribed_phase':PHASE_SHA},
                tolerance_J=zero,pairs=summaries,case_csv=dest.name,reader_sha256=sha(Path(__file__)),
                earlier_native_and_independent_stationarity_see='free_shell_H150_h010_K17_summary_4f20805d.json and free_shell_H150_h060_K17_summary_4f20805d.json',
                scope='Signed two-field comparison for each matching control, native and independent quadrature. '
                    'A prescribed F_alpha is a competitor for a phase-only ray, not a fixed-C slice. '
                    'The prescribed energy and independent field re-evaluations have different quadratures.')
    (a.out/'free_shell_H010_H060_competitors_4f20805d.json').write_text(json.dumps(result,indent=2)+'\n')


if __name__=='__main__':
    main()
