"""Retain the original certified endpoint boxes and allow both actual images to change in Hausdorff distance."""
import json,sys
from pathlib import Path
import numpy as np
from scipy.spatial import cKDTree
from scipy.sparse import coo_matrix
from scipy.sparse.csgraph import dijkstra
from flint import arb,ctx
import r940_test_the_intrinsic_lengths_of_the_three_conformal_marks_on_the_fully_thick_sphere_and_screen_other_triples as path
e,dy=path.e,path.dy

def main():
    cfg=json.loads(Path(sys.argv[1]).read_text());root=Path(sys.argv[2]);out=Path(sys.argv[3]);out.mkdir(exist_ok=True,parents=True);ctx.prec=192
    get=lambda s:np.load(next(root.rglob(s)))
    old=json.loads(next(root.rglob('ten-true-endpoint-world-coordinate-boxes-and-verified-marked-bounds.json')).read_text())['coordinates']
    bags=[[[arb(v[0]).union(arb(v[1])) for v in xyz] for side,xyz in old if side==k] for k in (0,1)]
    i,j=0,5;c0=path.chord(bags[0][i],bags[0][j]);c1=path.chord(bags[1][i],bags[1][j]);amplitude=(c0[0]-c1[1])/2
    original=get('directed-two-physical-endpoint-chains-and-other-shortest-path-screened-witnesses.npz');rays=original['directions1'];n=len(rays)
    s=arb('.1')*0+arb(cfg['scale'][0]).union(arb(cfg['scale'][1]));d=arb(cfg['offset'][0]).union(arb(cfg['offset'][1]));b=arb(cfg['beta'][0]).union(arb(cfg['beta'][1]))
    cur=get('complete-three-integral-contact-corrected-spherical-motion.npz');ax=get('analytic-reciprocal-sphere-6-0.npz')['axes'];axes=[[dy(a) for a in row] for row in ax]
    C=[dy(x)+b*dy(y) for x,y in zip(cur['coeff'][16],cur['donor'])];cc=cur['coeff'][16]+float(b.mid())*cur['donor']
    model=path.prev.positions(rays,cc,ax,float(s.mid()),float(d.mid()));cache={i:bags[1][i],j:bags[1][j]}
    for k in (i,j):model[k]=[float(x.mid()) for x in cache[k]]
    def position(k):
        if k not in cache:
            q=e.unit([dy(v) for v in rays[k]]);U,g=e.sphere_field(q,axes,C);w=(U*U+sum(v*v for v in g)).sqrt()
            cache[k]=[s*q[a]/U+d*(U*q[a]+g[a])/w for a in range(3)]
        return cache[k]
    def enclose(eta,trial=None):
        dl=c0[0]-2*eta;rad=dl/10;rp=float(rad.lower())-1e-8;v=float(eta.upper())+1e-8
        if trial is None:
            edges=cKDTree(model).query_pairs(1.92*rp-2*v,output_type='ndarray');l,m=edges.T
            c=np.linalg.norm(model[l]-model[m],axis=1)+2*v
            length=2*rp*np.arcsin(c/(2*rp))
            G=coo_matrix((np.r_[length,length],(np.r_[l,m],np.r_[m,l])),shape=(n,n)).tocsr()
            dist,pred=dijkstra(G,directed=False,indices=i,return_predecessors=True)
            if not np.isfinite(dist[j]):return None
            trial=path.chain(pred,i,j)
        rad=rad.lower();h=arb(0);edges=[]
        for k,z in zip(trial,trial[1:]):
            _,hi=path.chord(position(int(k)),position(int(z)));hi=hi+2*eta
            if not hi.upper()<2*rad:return None
            edges.append(str(hi));h+=2*rad*(hi/(2*rad)).asin()
        bound=(dl**2-h.upper()**2)/(dl**2+h.upper()**2)
        return [float(eta.lower())-1e-12,float(rad.lower())-1e-12,float(dl.lower())-1e-12,float(h.upper())+1e-12,float(bound.lower())-1e-12,list(map(int,trial)),edges]
    exact=enclose(arb(0),original['chain1']);print('ORIGINAL TEN-MARK PAIR AND ENDPOINT INTRINSIC OBSTRUCTION',str(amplitude),str(c0),str(c1),exact[:5],flush=True)
    best=None;lo=0.;hi=.24
    for _ in range(16):
        z=(lo+hi)/2;res=enclose(dy(z))
        if res is not None and res[4]>1e-6:lo=z;best=res
        else:hi=z
    assert best is not None
    print('STABLE ORIGINAL MARKED PAIR UNDER REAL CHANGES OF BOTH SURFACES',best[:6],flush=True)
    (out/'original-two-mark-world-boxes-and-a-certified-physical-perturbation-barrier.json').write_text(json.dumps(dict(c0=[str(x) for x in c0],c1=[str(x) for x in c1],amplitude=str(amplitude),original=exact,perturbed=best,original_endpoints=[[str(v) for v in row] for row in (bags[0][i],bags[0][j],bags[1][i],bags[1][j])],directions=rays[best[5]].tolist())))
if __name__=='__main__':main()
