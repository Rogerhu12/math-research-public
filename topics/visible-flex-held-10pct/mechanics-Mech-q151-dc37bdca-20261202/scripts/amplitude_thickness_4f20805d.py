"""Separate the exact fixed-field thickness scaling from relaxed-shape changes."""
import argparse
import csv
import hashlib
import json
from pathlib import Path

import numpy as np
from free_shell_4f20805d import E,NU,FreeShell
from free_paths_readback_4f20805d import choose_root,verified_rows


def sha(path):
    return hashlib.sha256(path.read_bytes()).hexdigest()


def ratio(value,base):
    return value/base if abs(base)>1e-14 else None


def principal_quadratic(s,tensor):
    a,b,c=tensor
    trace=s.s.ai[0]*a+2*s.s.ai[1]*b+s.s.ai[2]*c
    det=s.s.detai*(a*c-b*b)
    mid=trace/2
    disc=np.sqrt(np.maximum(mid**2-det,0.))
    low,high=mid-disc,mid+disc
    return low**2+high**2+2*NU*low*high


def compare_relaxed(files,out,sha_map):
    ordered=sorted(files,key=lambda it:it[1]['h_mm'])
    rows=[]
    for (pa,lo),(pb,hi) in zip(ordered,ordered[1:]):
        for field in ('size','nr','nt','K','M','raw_angles_deg'):
            if lo[field]!=hi[field]:
                raise ValueError('relaxed thickness comparison changed '+field)
        ha,hb=lo['h_mm'],hi['h_mm']
        if hb<=ha:
            raise ValueError('one receipt per increasing wall thickness is required')
        a={(r['branch'],r['degree'],round(r['C_over_C0'],8)):r for r in lo['states']}
        b={(r['branch'],r['degree'],round(r['C_over_C0'],8)):r for r in hi['states']}
        if set(a)!=set(b):
            raise ValueError('match entire amplitude grid before comparing thicknesses')
        for key in sorted(a):
            ra,rb=a[key],b[key]
            m1,m2=ra['membrane_J']/ha,rb['membrane_J']/hb
            b1,b2=ra['bending_J']/ha**3,rb['bending_J']/hb**3
            rows.append(dict(branch=key[0],degree=key[1],fraction=key[2],h1_mm=ha,h2_mm=hb,
                Um1_per_h_J_per_mm=m1,Um2_per_h_J_per_mm=m2,relaxed_normalized_membrane_ratio=ratio(m2,m1),
                Ub1_per_h3_J_per_mm3=b1,Ub2_per_h3_J_per_mm3=b2,relaxed_normalized_bending_ratio=ratio(b2,b1),
                stationary_both=ra['stationary'] and rb['stationary'],low_sha256=sha_map[pa],high_sha256=sha_map[pb]))
    if rows:
        with out.open('w',newline='') as f:
            w=csv.DictWriter(f,fieldnames=rows[0]);w.writeheader(); w.writerows(rows)
    return len(rows)


def main():
    p=argparse.ArgumentParser(description=__doc__)
    p.add_argument('--amplitude',nargs='+',required=True,type=Path)
    p.add_argument('--frozen',type=Path,help='one of the amplitude inputs with available solver arrays')
    p.add_argument('--angles',default='0,45,90')
    p.add_argument('--fractions',default='0,.5,1')
    p.add_argument('--walls',default='.1,.2,.4,.6,.8')
    p.add_argument('--checkpoint-dir',type=Path)
    p.add_argument('--cache',type=Path)
    p.add_argument('--receipt',type=Path,help='optional published Actions run.json for the frozen arrays')
    p.add_argument('--grid-dir')
    p.add_argument('--out',type=Path,required=True)
    args=p.parse_args()
    files=[(f,json.loads(f.read_text())) for f in args.amplitude]
    if any(q['kind']!='amplitude' or q.get('status')!='complete_solver_grid' for _,q in files):
        raise ValueError('use completed amplitude-path receipts')
    sha_map={f:sha(f) for f,_ in files}
    args.out.parent.mkdir(parents=True,exist_ok=True)
    result=dict(schema='q151-thickness-energy-audit-v1',source_sha256={f.name:sha_map[f] for f,_ in files},
                script_sha256=sha(Path(__file__)),h0_frozen_mm=None,frozen_states=[],
                scope='The fixed-array audit reevaluates principal invariants at each h. The adjacent relaxed ratios also include the change in equilibrium geometry.')
    csvpath=args.out.with_suffix('.csv')
    result['relaxed_pairs']=compare_relaxed(files,csvpath,sha_map)
    if result['relaxed_pairs']:
        result['relaxed_csv']=dict(file=csvpath.name,sha256=sha(csvpath))
    if args.frozen:
        doc=next((q for f,q in files if f.resolve()==args.frozen.resolve()),None)
        if doc is None or not args.cache or not args.checkpoint_dir:
            raise ValueError('select an input path and provide its geometry/array directories')
        original=doc['provenance']
        for name,value in original['input_sha256'].items():
            if sha(args.cache/name)!=value:
                raise ValueError('frozen solver geometry hash mismatch')
        source_root=Path(__file__).resolve().parent
        for name in ('free_shell_4f20805d.py','q151_geometry.py','q151_ritz.py','ritz_tangent.py'):
            if sha(source_root/name)!=original['script_sha256'][name]:
                raise ValueError('frozen solver geometry/basis code mismatch')
        result['frozen_provenance']=dict(run_id=original.get('run_id'),source_revision=original.get('source_revision'),
            input_sha256=original['input_sha256'],script_sha256=original['script_sha256'])
        h0=doc['h_mm']
        s=FreeShell(args.cache,*(doc[k] for k in ('nr','nt','K','M')),h0,scale=doc['scale'],
                    angles=doc['raw_angles_deg'],grid_dir=args.grid_dir)
        cp=choose_root(args.checkpoint_dir,args.frozen,doc)
        entries=verified_rows(args.frozen,cp,doc,json.loads(args.receipt.read_text()) if args.receipt else None)
        angles=set(map(float,args.angles.split(',')))
        fractions=list(map(float,args.fractions.split(',')))
        walls=list(map(float,args.walls.split(',')))
        if not all(h>0 for h in walls):
            raise ValueError('positive thicknesses required')
        result['h0_frozen_mm']=h0
        for row,entry in zip(doc['states'],entries):
            if row['branch']!='from-full' or row['degree'] not in angles or not any(abs(f-row['C_over_C0'])<1e-7 for f in fractions):
                continue
            with np.load(entry['path'],allow_pickle=False) as z:
                x=z['x']
            _,_,e,k=s.forms_at(s.jets(x))
            qm,qb=principal_quadratic(s,e),principal_quadratic(s,k)
            vals=[]
            for h in walls:
                um=float(np.sum(s.weights*(E*h/(2*(1-NU**2)))*qm)/1000)
                ub=float(np.sum(s.weights*(E*h**3/(24*(1-NU**2)))*qb)/1000)
                pm=row['membrane_J']*(h/h0);pb=row['bending_J']*(h/h0)**3
                vals.append(dict(h_mm=h,independent_membrane_J=um,independent_bending_J=ub,
                                 original_shape_membrane_prediction_J=pm,original_shape_bending_prediction_J=pb,
                                 membrane_abs_error_J=abs(um-pm),bending_abs_error_J=abs(ub-pb),
                                 membrane_relative_error=ratio(abs(um-pm),abs(pm)),
                                 bending_relative_error=ratio(abs(ub-pb),abs(pb))))
            result['frozen_states'].append(dict(angle_deg=row['degree'],C_over_C0=row['C_over_C0'],
                original_x_sha256=entry['x_sha256'],original_npz_sha256=entry['npz_sha256'],values=vals))
        if not result['frozen_states']:
            raise ValueError('no frozen sections matched requested angles/fractions')
    args.out.write_text(json.dumps(result,indent=2,allow_nan=False)+'\n')


if __name__=='__main__':
    main()
