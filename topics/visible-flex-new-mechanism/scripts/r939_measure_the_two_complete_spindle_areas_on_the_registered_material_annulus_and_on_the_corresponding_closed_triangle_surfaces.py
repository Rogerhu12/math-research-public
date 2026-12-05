"""Read paired whole-annulus two-jets and closed meshes at one immutable initial metric."""
import json
import sys
import time
from pathlib import Path
import numpy as np
from scipy.integrate import simpson


def integrate(x,u,density):
    radial=np.unique(x);values=[]
    for a in radial:
        ids=np.flatnonzero(x==a);angles=np.mod(u[ids],2*np.pi);order=np.argsort(angles)
        az=angles[order];v=density[ids[order]]
        if len(az)<3 or np.min(np.diff(az))<1e-13:raise ValueError('A material latitude has repeated or insufficient angular nodes')
        az=np.r_[az,az[0]+2*np.pi];v=np.concatenate((v,v[:1]),axis=0)
        values.append(np.trapezoid(v,x=az,axis=0))
    values=np.array(values)
    if radial[0]<-1e-12 or radial[-1]>1+1e-12:raise ValueError('Unknown annular material range')
    extra=radial[0]*values[0]+(1-radial[-1])*values[-1]
    return dict(radial_nodes=len(radial),material_range=radial[[0,-1]].tolist(),
                edge_constant_completion=extra.tolist(),trapezoid=(np.trapezoid(values,x=radial,axis=0)+extra).tolist(),
                simpson=(simpson(values,x=radial,axis=0)+extra).tolist())


def pl_area(X,F):
    total=0.
    for tri in np.array_split(F,max(1,len(F)//4000)):
        a,b,c=np.moveaxis(X[tri],1,0)
        total+=np.linalg.norm(np.cross(b-a,c-a),axis=1).sum()/2
    return float(total)


def main():
    cfg=json.loads(Path(sys.argv[1]).read_text());src,out=map(Path,sys.argv[2:4]);op=cfg['area_read'];start=time.perf_counter();answer=[]
    with np.load(src/op['height_member']) as f:
        X=f['X'];pole=X[-1]
        H=float(pole[2]);m=dict(saved_pole=pole.tolist(),reflected_pole_separation=2*H,
                  pointwise_hausdorff_lower_if_height_certified=H-op['diameter_upper']/2)
    for rec in op['sources']:
        with np.load(src/rec['world']) as f:
            sl=slice(None)
            if 'part' in rec:
                cuts=f['layout_cut'];i=rec['part'];sl=slice(cuts[i],cuts[i+1])
            x,u=f['x'][sl],f['u'][sl];G=f['G'][sl]
            if 'reference_member' in rec:
                with np.load(src/rec['reference_member']) as z:
                    if not np.array_equal(z['x'],x) or not np.array_equal(z['u'],u):raise ValueError('Initial material samples differ')
                    ref=z['G']
            else:ref=f['reference_G'][sl]
            W=f['W'][:,sl]
            physical=np.linalg.norm(np.cross(W[1],W[2]),axis=1)
            g=np.sqrt(np.linalg.det(G));r=np.sqrt(np.linalg.det(ref))
            err=float(abs(g-physical).max())
            if err>3e-10:raise ValueError('Stored surface density differs from the Cartesian tangents')
            data=np.stack((r,g,g-r),axis=1);read=integrate(x,u,data)
            if 'mesh' in rec:
                with np.load(src/rec['mesh']) as mesh:
                    closed=pl_area(mesh['X'],mesh['F'])
                with np.load(src/rec['initial_mesh']) as mesh:
                    ref_closed=pl_area(mesh['X'],mesh['F'])
                pre=[ref_closed,closed,closed/ref_closed-1]
            else:pre=None
            result=dict(index=rec['index'],layout=rec['layout'],world=rec['world'],density_cross_error=err,
                      actual_mapped_samples=len(x),free_half_annular_quadratures=read,direct_closed_PL=pre)
            answer.append(result)
            with (out/'registered-area-reads.jsonl').open('a') as fh:fh.write(json.dumps(result,allow_nan=False)+'\n')
    (out/'summary.json').write_text(json.dumps(dict(seconds=time.perf_counter()-start,polar_height=m,actual_area_reads=answer),allow_nan=False))
    print('REGISTERED_AREA_READ',json.dumps(dict(seconds=time.perf_counter()-start,polar_height=m,
            areas=[[r['index'],r['layout'],r['free_half_annular_quadratures']['material_range'],
            r['free_half_annular_quadratures']['trapezoid'],r['free_half_annular_quadratures']['simpson'],r['direct_closed_PL']] for r in answer]),allow_nan=False),flush=True)

if __name__=='__main__':main()
