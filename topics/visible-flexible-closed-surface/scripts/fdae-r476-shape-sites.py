"""Extract actual high-curvature and high-Gram sites on all retained shifted material grids."""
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
    p.add_argument('--curvature',type=float,default=2.679);p.add_argument('--metric',type=float,default=.0016);p.add_argument('--pool',type=int,default=150);p.add_argument('--new-grid',type=float,nargs=3,action='append',default=[])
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
    def material(j,x):
        if j==4:return (1.+F.m.flat*x-1.02)/.1
        if j==1:return (F.m.rf-F.m.flat*x-1.02)/.1
        return x if j==5 else 1-x
    baseids=dict(field=field,grids=[list(x) for x in cfg],times=a.times,source=hashlib.sha256(Path(__file__).read_bytes()).hexdigest(),curvature=a.curvature,metric=a.metric,pool=a.pool)
    rows=[];sites={}
    if a.out.exists():
        old=json.loads(a.out.read_text())
        if old['identity']!=baseids:raise ValueError('foreign selected sites')
        rows=old['rows'];sites=old['sites']
    for t in np.linspace(0,1,a.times)[len(rows):]:
        c=np.tensordot(T.weights(len(cs)-1,t),cs,1);kv=0.;mv=0.;counts=[0,0]
        for idx,grid in enumerate(gr):
            grid.set_phase(t)
            for j,x,rb,base,E,G in grid.records:
                Y=np.stack([base[...,k,:]+np.einsum('rk,ukd->rud',rb[i]@c,grid.harm[l],optimize=True) for k,(i,l) in enumerate(ax.A.W.JET)],axis=-2)
                sig,_,K,*_=ax.A.evaluate(Y,E,G);metric=sig.max(axis=-1)
                kv=max(kv,float(K.max()));mv=max(mv,float(metric.max()))
                for typ,values,threshold in [('shape',K,a.curvature),('metric',metric,a.metric)]:
                    counts[int(typ=='metric')]+=int(np.sum(values>threshold))
                    for ir in np.flatnonzero(values.max(axis=1)>threshold):
                        # Preserve the strongest violation in every radial cell,
                        # four cyclic angular strips and observer type. Store the
                        # literal native chart coordinate and true body longitude.
                        v=float(material(j,x[ir]));ux=np.remainder(grid.u,2*np.pi/3)
                        strips=np.minimum(3,(ux*6/np.pi).astype(int))
                        for strip in range(4):
                            good=(strips==strip)&(values[ir]>threshold)
                            if not good.any():continue
                            kk=np.flatnonzero(good);iu=int(kk[np.argmax(values[ir,kk])]);val=float(values[ir,iu])
                            key=f'{j}/{round(v*1500)}/{strip}/{typ}'
                            if key not in sites or sites[key]['value']<val:
                                sites[key]=dict(chart=j,v=v,x=float(x[ir]),theta=float(ux[iu]),value=val,observer=typ,time=float(t),grid=idx)
            grid.drop()
        rows.append(dict(time=float(t),shape=kv,gram=mv,counts=counts));cache.trim()
        output=dict(identity=baseids,sites=sites,rows=rows,shape_max=max(r['shape'] for r in rows),gram_max=max(r['gram'] for r in rows))
        tmp=a.out.with_suffix('.tmp');tmp.write_text(json.dumps(output));tmp.replace(a.out);print(json.dumps(rows[-1]),flush=True)
    for typ in ('shape','metric'):
        selected=sorted((r for r in sites.values() if r['observer']==typ),key=lambda q:-q['value'])
        unique={}
        for r in selected:
            key=(r['chart'],round(r['v']*500))
            if key not in unique:unique[key]=r
        print(json.dumps(dict(observer=typ,highest=list(unique.values())[:12])),flush=True)


if __name__=='__main__':main()
