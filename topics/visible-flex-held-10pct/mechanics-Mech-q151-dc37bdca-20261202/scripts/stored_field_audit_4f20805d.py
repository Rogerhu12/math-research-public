"""Direct equivalence and timing audit of fast q151 stored-field jet evaluation."""
import argparse
import hashlib
import json
from pathlib import Path
import time
import numpy as np
from contact_readback_4f20805d import model_class
from phase_enrichment_4f20805d import phase_angles
from q151_ritz import L,R
from stored_field_4f20805d import StoredChart,StoredField,prepare_fields


TOL=1.e-10
JET_NAMES=('Y','Yq','Yu','Yqq','Yqu','Yuu')


def sha(buf):
    return hashlib.sha256(buf).hexdigest()


def main():
    p=argparse.ArgumentParser(description=__doc__)
    p.add_argument('--cycle',required=True,type=Path)
    p.add_argument('--states',required=True,type=Path)
    p.add_argument('--cache',required=True,type=Path)
    p.add_argument('--grid-dir',type=Path)
    p.add_argument('--model-dir',type=Path,default=Path(__file__).resolve().parent)
    p.add_argument('--frozen-free-shell',type=Path)
    p.add_argument('--loaded',default='0')
    p.add_argument('--released',default='')
    p.add_argument('--out',required=True,type=Path)
    p.add_argument('--bench-nt',type=int,default=384)
    args=p.parse_args()
    doc=json.loads(args.cycle.read_bytes())
    cls,sources=model_class(doc,args.model_dir,args.frozen_free_shell)
    c=doc['parameters']
    step=float(c.get('family_step_deg',15.))
    shell=cls(args.cache,c['nr'],c['nt'],c['K'],c['M'],c['h'],angles=phase_angles(step),grid_dir=args.grid_dir)
    states=[]
    with np.load(args.states,allow_pickle=False) as z:
        for spec,sym,key in ((args.loaded,'x','states'),(args.released,'release_x','releases')):
            for i in (int(t) for t in spec.split(',') if t):
                x=z[sym][i]
                states.append((dict(group=key,index=i,theta_deg=doc[key][i]['theta_deg'],
                    coefficients_sha256=sha(x.tobytes())),x,StoredField(shell,x)))
    out=dict(sources=sources,cycle_sha256=sha(args.cycle.read_bytes()),state_archive_sha256=sha(args.states.read_bytes()),
        stored_field_sha256=sha((Path(__file__).parent/'stored_field_4f20805d.py').read_bytes()),
        family_step_deg=step,enrichments=len(shell.enrichment),native_grid=[c[n] for n in ('nr','nt','K','M')],
        tolerance=TOL,states=[dict(**key,raw_weight_l1=field.raw_weight_l1) for key,x,field in states],samples=[])
    guarded,guard=prepare_fields(shell,[state[1] for state in states])
    out['startup_transfer_checks']=guard
    states=[(meta,x,f) for (meta,x,_),f in zip(states,guarded,strict=True)]
    for chart,extent in (('shoulder',L),('cap',R)):
        for side in (-1,1):
            rows=np.flatnonzero((shell.grid.side==side)&((shell.grid.dq<0)==(chart=='shoulder')))
            qs=rows[np.unique(np.linspace(0,len(rows)-1,min(4,len(rows)),dtype=int))]
            us=np.unique(np.linspace(0,shell.grid.nt-1,min(11,shell.grid.nt),dtype=int))
            tests=[('native',shell.grid.q[qs],shell.grid.u[us]),
                   ('offgrid',np.array([.0037,.497, .9941])*extent,np.array([-.17,.213,1.933,3.317,6.329])),
                   ('aliased-uniform',np.array([.187,.793])*extent,.043+2*np.pi*np.arange(shell.grid.nt)/shell.grid.nt),
                   ('uniform',np.array([.029,.689])*extent,.0113+np.arange(2*shell.grid.nt)*np.pi/shell.grid.nt)]
            if chart=='shoulder' and side==1:
                tests.append(('timing',np.linspace(.012,.203,8)*extent,2*np.pi*np.arange(args.bench_nt)/args.bench_nt))
            for label,q,u in tests:
                tic=time.perf_counter()
                slow=shell.sample(chart,q,u,side)
                expected=[slow.jets(x) for _,x,_ in states]
                direct_s=time.perf_counter()-tic
                tic=time.perf_counter()
                view=StoredChart(shell,chart,q,u,side)
                actual=[view.compressed_jets(f) for _,_,f in states]
                fast_s=time.perf_counter()-tic
                errors=[]
                for ex,got in zip(expected,actual):
                    diff=abs(ex-got).max(axis=(1,2,3))
                    rel=diff/np.maximum(1.,abs(ex).max(axis=(1,2,3)))
                    errors.append(dict(max_abs=dict(zip(JET_NAMES,diff.tolist(),strict=True)),
                        max_scaled=dict(zip(JET_NAMES,rel.tolist(),strict=True))))
                out['samples'].append(dict(chart=chart,side=side,sampling=label,
                    q_points=len(q),u_points=len(u),uniform_fft=view.uniform,slow_s=direct_s,fast_s=fast_s,
                    states=errors))
    out['max_absolute']=max(max(s['max_abs'].values()) for t in out['samples'] for s in t['states'])
    out['max_scaled']=max(max(s['max_scaled'].values()) for t in out['samples'] for s in t['states'])
    out['passes_absolute_1e_10']=bool(out['max_absolute']<=TOL)
    args.out.parent.mkdir(parents=True,exist_ok=True)
    args.out.write_text(json.dumps(out,indent=2,allow_nan=False)+'\n')
    print(out['family_step_deg'],out['max_absolute'],out['max_scaled'],out['passes_absolute_1e_10'],flush=True)


if __name__=='__main__':
    main()
