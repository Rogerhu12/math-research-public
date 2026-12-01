"""Use the matched derivative data to audit a real accepted fourth-order q151 annular field."""
import argparse,json,subprocess,sys,tempfile
from pathlib import Path
import numpy as np
from scipy.interpolate import CubicHermiteSpline
sys.path.insert(0,str(Path(__file__).resolve().parent.parent/'tail'))
from q151_annulus import digest,SOURCES

p=argparse.ArgumentParser(description=__doc__)
for k in ('field','source_history','out'):p.add_argument('--'+k.replace('_','-'),type=Path,required=True)
p.add_argument('--angles',type=int,default=384);p.add_argument('--per-span',type=int,default=3)
a=p.parse_args()
src=np.load(a.field);sha=digest(a.field)
run=json.loads((a.field.parent/'history.json').read_text())
row=next(r for r in run if r['accepted'] and r['field_sha256']==sha)
assert src['y'].shape[0]==2*row['modes']+1 and len(src['Hphysical'])==row['modes']
native=json.loads(a.source_history.read_text());assert tuple(native['source_sha256'])==SOURCES
assert all(r['metric']==src['geometry'].item() for r in native['history'])
with tempfile.TemporaryDirectory() as tmp:
    tmp=Path(tmp);field=tmp/'field.npz';history=tmp/'history.json';out=tmp/'report.json'
    c=CubicHermiteSpline(src['x'],src['y'].T,src['dy'].T).c
    np.savez_compressed(field,x=src['x'],y=src['y'],c=c,Hphysical=src['Hphysical'],scale=src['scale'],geometry=src['geometry'])
    history.write_text(json.dumps(dict(source_sha256=SOURCES,geometry=native['geometry'],
        method='undivided cubic Hermite collocation with nodal derivative values',native_geometry_history_sha256=digest(a.source_history),
        history=[dict(accepted=True,field_sha256=digest(field),metric=src['geometry'].item(),scale=float(src['scale']),
                      lobatto_source_sha256=sha,lobatto_projected_node_residual=row['iterations'][-1])])))
    script=Path(__file__).resolve().parent.parent/'tail/q151_cartesian_annulus.py'
    subprocess.run([sys.executable,script,'--field',field,'--history',history,'--out',out,
                    '--angles',str(a.angles),'--per-span',str(a.per_span)],check=True)
    data=json.loads(out.read_text());data['lobatto_defining_input_sha256']=sha
    a.out.write_text(json.dumps(data,indent=2)+'\n')

