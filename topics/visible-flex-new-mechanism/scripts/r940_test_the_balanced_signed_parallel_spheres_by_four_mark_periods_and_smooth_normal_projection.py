"""Measure four-mark harmonic periods and the normal-projection distortion on the actual balanced spheres."""
import itertools,json,sys
from pathlib import Path
import numpy as np
from r940_price_the_complete_material_metric_and_steiner_moment_controls_on_the_analytic_reciprocal_sphere_movie import Model,physical,sphere,unit
from r940_use_four_of_the_actual_hard_material_marks_as_branch_values_for_a_closed_torus_period_test import SphereMesh,closed_periods,gap


def mesh(data,m,s,d,lev,r):
    n=sphere(lev)[0];marks=unit(data['marks'])
    # Keep registered vertices, removing nearly coincident background samples.
    n=n[np.max(n@marks.T,axis=1)<np.cos(.36/2**lev)]
    ids=np.arange(len(n),len(n)+len(marks));n=np.vstack((n,marks))
    X,N,*_=physical(m,data['coeff'],n);Y=s*X+d*N
    v=SphereMesh(Y,n,ids);ff=v.f;xx=Y[ff]
    e=np.roll(xx,-1,axis=1)-xx;h=np.linalg.norm(e,axis=2).max(axis=1)
    normal=unit(np.cross(e[:,0],xx[:,2]-xx[:,0]));theta0=np.arccos(np.clip(np.einsum('fi,fki->fk',normal,N[ff]),-1,1)).max(axis=1)
    if np.max(h)>=r:K=np.inf
    else:
        dist=r-np.sqrt(r*r-h*h/3);ang=theta0+2*np.arcsin((h/np.sqrt(3)+dist)/(2*r))
        K=np.max((1+dist/r)/((1-dist/r)*np.cos(ang))) if np.max(ang)<np.pi/2 else np.inf
    sig=np.einsum('fki,fli->fkl',Y[ff],n[ff]).min()
    return v,float(K),[float(h.max()),float(theta0.max()),float(sig)]


def main():
    cfg=json.loads(Path(sys.argv[1]).read_text());root=Path(sys.argv[2]);out=Path(sys.argv[3]);out.mkdir(exist_ok=True,parents=True)
    data=[np.load(next(root.rglob(f'analytic-reciprocal-sphere-6-{i}.npz'))) for i in range(3)]
    bal=np.load(next(root.rglob('physical-balanced-parallel-prices.npz')));tt=np.array([0,len(bal['stations'])//2,-1]);sc=bal['scale'][tt];dd=bal['off'][tt]+cfg['delta']
    m=Model(6);m.centers=list(np.split(data[0]['axes'],np.cumsum([2*l+1 for l in range(6)])))
    picks=list(itertools.combinations(range(10),4));snap=[]
    for lev,keep in zip(cfg['levels'],cfg['keep']):
        vv=[];cc=[];geom=[]
        for b,s,d in zip(data,sc,dd):
            v,K,g=mesh(b,m,s,d,lev,cfg['conditional_reach']);vv.append(v);cc.append(K);geom.append(g)
        rows=[]
        for idx in picks:
            mats=[]
            for v in vv:
                f,cp,pair=v.cover(idx);H,_=closed_periods(v.x[cp],f,cp,pair);mats.append(H)
            ld=[gap(mats[0],Q)[0] for Q in mats[1:]];dem=[np.linalg.det(z) for z in mats]
            marg=[ld[i]-.5*np.log(dem[0]*dem[i+1])-np.log(cc[0]*cc[i+1]) for i in (0,1)]
            rows.append(dict(marks=idx,logK=ld,dets=dem,projection_adjusted=marg,matrices=np.array(mats).tolist()))
        ranked=sorted(rows,key=lambda z:max(z['logK']),reverse=True);snap.append(dict(level=lev,geometry=geom,projection=cc,rows=rows))
        print('ACTUAL FOUR MARK BALANCED SPHERE PERIODS',lev,geom,cc,ranked[0],flush=True)
        picks=list(dict.fromkeys([v['marks'] for v in ranked[:keep]]+[max(rows,key=lambda z:z['logK'][i])['marks'] for i in (0,1)]))
        (out/'actual-period-tables.json').write_text(json.dumps(snap))
    best=max(rows,key=lambda v:max(v['projection_adjusted']));idx=best['marks'];other=1+np.argmax(best['projection_adjusted'])
    for j in [0,other]:
        v=vv[j];f,cp,pair=v.cover(idx)
        H,J=closed_periods(v.x[cp],f,cp,pair,True,(out/f'balanced-sphere-periods-phase-{j}.npz',v,idx))
        np.savez_compressed(out/f'actual-linear-period-loads-{j}.npz',weights=J,s=sc[j],d=dd[j],indices=idx,phase=j)
    print('SAVED BOTH ACTUAL MARKED COVERS',idx,other,best,flush=True)
if __name__=='__main__':main()
