"""Enclose both directions of all three distance comparisons on the focal-repaired physical sphere."""
import json
import sys
from itertools import combinations
from pathlib import Path

import numpy as np
from flint import arb,ctx

import r940_certify_the_new_initial_diameter_both_geometric_marks_and_three_layer_bridge_by_propagating_the_actual_parent_mesh as whole

cal=whole.cal;fit=whole.fit;cert=whole.cert


def main():
    cfg=json.loads(Path(sys.argv[1]).read_text());root=Path(sys.argv[2]);out=Path(sys.argv[3]);out.mkdir(exist_ok=True,parents=True);ctx.prec=144
    get=lambda name:np.load(next(root.rglob(name)))
    first=get('physical-shortcut-and-chord-correction.npz');last=get('physical-corrections-of-both-ends-and-recomputed-initial-diameter.npz')
    route=get('two-physically-scaled-endpoints-and-all-six-relaxed-intrinsic-paths.npz')
    peak=get('time-local-focal-repair-on-the-two-changed-three-mark-endpoints.npz')
    report=json.loads(next(root.rglob('directed-three-layer-sphere-diameter-marks-and-positive-tube.json')).read_text())
    model=fit.bank.old.Actual(root,cfg);base=whole.make_base(root,model);st=whole.current_stages((first,last,route,peak))
    r=arb(cfg['radius'])
    if not arb(str(report['initial_chord_lower']))>10*r:raise ArithmeticError('reach gauge exceeds the proved lower gauge')
    cases=list(combinations(range(3),2));upper=[];rawtags=[]
    for i in range(2):
        _,ray,_=model.model.site(float(i),peak['marks'][i]);rawtags.append(ray.copy())
        row=[]
        for e,(j,k) in enumerate(cases):
            _,raw,_=model.model.site(float(i),route['path_'+str(i)+'_'+str(e)])
            raw[0],raw[-1]=ray[j],ray[k]
            x=[cal.enclose_geometry(v,base[i],st[i])[0] for v in raw];arc=arb(0)
            for a,b in zip(x[:-1],x[1:]):
                h=whole.length(whole.plus(a,b,-1))/(2*r)
                if not h<1:raise ArithmeticError('upper path edge')
                arc+=2*r*h.asin()
            row.append(arc)
        upper.append(row)
    print('ALL SIX GENUINE ROUTE UPPERS',[[cal.upper(q) for q in row] for row in upper],flush=True)
    audits=[]
    for lv in cfg['levels']:
        lower=[];numbers={}
        for i in (0,1):
            grid=fit.bank.old.lat.loop.joint.sphere(lv)[0];tags=rawtags[i]
            keep=np.min(np.linalg.norm(grid[:,None,:]-tags[None,:,:],axis=2),axis=1)>cfg['relative_spacing']*2**(-lv)
            raw=np.vstack([tags,grid[keep]]);tri=cal.faces_at(raw/np.linalg.norm(raw,axis=1)[:,None])
            rays=[whole.unit(cert.vdy(v)) for v in raw];cal.verify_oriented_sphere(tri,rays)
            surf=[cal.enclose_geometry(v,base[i],st[i]) for v in raw]
            xx=np.asarray([[float(q.mid()) for q in z[0]] for z in surf])
            bounds=[];G=[];mx=0.;area=1e4
            for f in tri:
                a,g,delta,w=cal.face_bound([surf[j][0] for j in f],[surf[j][1] for j in f],[rays[j] for j in f],r)
                bounds.append(a.lower());G.append(g);mx=max(mx,cal.upper(delta));area=min(area,cal.lower(w))
            prices=[];b=np.asarray([cal.lower(v) for v in bounds]);saved={}
            for e,(j,k) in enumerate(cases):
                h,status=cal.best_potential(xx,tri,b,cfg,j,k)
                L,hh,sc=cal.potential_audit(h,tri,bounds,G,j,k)
                prices.append(L);saved['dyadic_'+str(e)]=hh;saved['scale_'+str(e)]=sc
                print('TRUE THREE-LAYER CALIBRATED EDGE',lv,i,e,cal.lower(L),status,flush=True)
            lower.append(prices);numbers[str(i)]=dict(faces=len(tri),mesh_radius=mx,min_singular=b.min(),winding_clearance=area)
            np.savez_compressed(out/('true-three-layer-distance-calibrations-'+str(lv)+'-'+str(i)+'.npz'),
                                faces=tri,raw_directions=raw,**saved)
        floor=[]
        for i in (0,1):
            for e in range(3):
                ratio=lower[i][e]/upper[1-i][e]
                value=(ratio**2-1)/(ratio**2+1)
                floor.append(cal.lower(value))
        rec=dict(level=lv,geometry=numbers,lower=[[cal.lower(q) for q in row] for row in lower],
                 upper=[[cal.upper(q) for q in row] for row in upper],signed_floors=floor,largest=max(floor),radius=str(r))
        audits.append(rec);print('DIRECTED ALL THREE TRUE MARKED SIDES',json.dumps(rec),flush=True)
        (out/'all-three-true-space-distance-intervals-on-the-focal-repaired-sphere.json').write_text(json.dumps(audits,indent=2)+'\n')
if __name__=='__main__':main()
