"""Reevaluate literal stored fields on all six retained grids of the same true fixed g."""
import argparse,hashlib,json
from pathlib import Path
import numpy as np
from window_accurate_field import AccurateWindowField
from window_fixed_stream import Grid,embed,FixedReference
from window_fixed_contact import physical
from reference_audit import radial_metric

def run(args):
    knots=np.r_[np.zeros(6),np.arange(1,48)/48,np.ones(6)]
    fields=[]
    for path in args.fields:
        c,order=embed(path,knots,8)
        raw=np.load(path)
        fields.append((path.name,hashlib.sha256(raw['coeff'].astype('<f8').tobytes()).hexdigest(),c))
    field=AccurateWindowField(args.source);ref=FixedReference(field,order)
    reports={name:[] for name,sha,c in fields}
    for ny,nu,sy,su in [(73,72,.37,0.),(101,84,.61,.29),(129,96,.37,0.),(197,128,.61,.29),(271,144,.19,.43),(383,192,.53,.17)]:
        y=np.unique(np.r_[0.,(np.arange(ny)+sy)/ny,.4,.5,1.]);u=2*np.pi*(np.arange(nu)+su)/nu
        gr=Grid(ref,knots,8,y,u,f'{ny}x{nu}-{sy}-{su}');gr.kg=np.empty((len(y),1))
        for i in range(0,len(y),8):
            sl=slice(i,min(i+8,len(y)));gr.kg[sl]=radial_metric(field.jets(y[sl],ref.u),True)[0][5]
        for name,sha,c in fields:
            st=gr.state(c);ph=physical(gr,c)
            record=dict(st[-1],gauss=float(abs(ph['K']-gr.kg).max()),curvature=float(np.maximum(abs(ph['km']),abs(ph['kp'])).max()),area=float(ph['area'].min()),diameter_observation=float(2*np.linalg.norm(ph['x'],axis=-1).max()),positive_target_negative_actual=int(np.sum((gr.kg[:,0]>1e-6)&(ph['K'].min(axis=1)<-1e-6))))
            reports[name].append(record)
            print(json.dumps(dict(field=name,coeff_sha=sha,grid=record)),flush=True)
    for name,sha,c in fields:
        records=reports[name]
        print(json.dumps(dict(final_field=name,coeff_sha=sha,peaks={k:max(r[k] for r in records) for k in ('gram','gauss','curvature')},grids=records)),flush=True)
if __name__=='__main__':
    p=argparse.ArgumentParser();p.add_argument('--source',type=Path,required=True);p.add_argument('fields',type=Path,nargs='+');run(p.parse_args())
