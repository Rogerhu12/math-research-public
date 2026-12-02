"""Independent retained spatial-grid/physical-time observations for an actual derived temporal field."""
import argparse
import hashlib
import importlib
import json
from pathlib import Path
import sys
import numpy as np


def main():
    p=argparse.ArgumentParser(description=__doc__)
    for k in ('scripts','native','reference','overlay','warp','field','cache','out'):p.add_argument('--'+k,type=Path,required=True)
    p.add_argument('--allow-field',required=True);p.add_argument('--times',type=int,default=9)
    p.add_argument('--new-grid',type=float,nargs=3,action='append',default=[])
    a=p.parse_args();sys.path[:0]=[str(Path(__file__).resolve().parent),str(a.scripts)]
    def mod(x):
        return importlib.import_module(x if Path(__file__).resolve().with_name(x+'.py').exists() else 'fdae-'+x.replace('_','-'))
    M=mod('r476_chiral_release');T=mod('r476_temporal_cartesian');cache=mod('r476_grid_cache');st=mod('r476_stream_refinement')
    ax=importlib.import_module('2026-12-02-2f975-fixed-r436-curved-axial');F=ax.CurvedFamily(a.native,a.reference,a.overlay)
    flat=M.nearby(['flat_meridian_registration.py','fdae-fixed-flat-meridian-registration.py'])
    with np.load(a.warp) as z:w=flat.Warp(int(z['spans']));w.anchor=1/40;warp=z['coeff'];wid=hashlib.sha256(warp.tobytes()).hexdigest()
    with np.load(a.field) as z:
        raw=z['temporal'];field=hashlib.sha256(raw.tobytes()).hexdigest()
        if field!=a.allow_field or str(z['overlay'])!=F.field_id or str(z['warp'])!=wid:raise ValueError('wrong trajectory')
        rel=M.Chiral(ax.A,F,int(z['spans']),len(z['ks']));cs=np.stack([rel.phy.unpack(c) for c in raw])
    gr,cfg=cache.grids(st,ax,rel,w,warp,[(int(r),int(n),o) for r,n,o in a.new_grid],a.cache)
    ident=dict(field=field,grids=[list(x) for x in cfg],times=a.times,source=hashlib.sha256(Path(__file__).read_bytes()).hexdigest());rows=[]
    if a.out.exists():
        z=json.loads(a.out.read_text())
        if z['identity']!=ident:raise ValueError('foreign audit')
        rows=z['rows']
    for t in np.linspace(0,1,a.times)[len(rows):]:
        c=np.tensordot(T.weights(len(cs)-1,t),cs,1);audit=[]
        for g in gr:
            g.set_phase(t);q=g.score(c)[0];audit.append(q);g.drop()
        row=dict(t=float(t),peaks=[r['peak'] for r in audit],maximum=max(r['peak'] for r in audit),K=max(r['K'] for r in audit),
                 support=min(r['support'] for r in audit),rho=min(r['rho'] for r in audit),offset=max(r['offset'] for r in audit),
                 D=max(r['D'] for r in audit),old_circles=rel.rings(c),phase=rel.signs(c))
        rows.append(row);cache.trim();ans=dict(identity=ident,rows=rows,maximum=max(r['maximum'] for r in rows),shape_K=max(r['K'] for r in rows))
        tmp=a.out.with_suffix('.tmp');tmp.write_text(json.dumps(ans));tmp.replace(a.out);print(json.dumps(row),flush=True)


if __name__=='__main__':main()
