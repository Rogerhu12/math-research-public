"""Independent endpoint negative-curvature masses and a normal-graph point test.

The Gaussian shape invariant uses complete original-material area quadrature.
The pointwise fixed-registration obstacle uses the genuine C2 two-mark ray
atlas previously evaluated at three phases. Values here are numerical until
the underlying world, area and coordinate integrals have directed bounds.
"""
from fractions import Fraction as F
from pathlib import Path
import json,time
import numpy as np
from flint import ctx
import r940_price_the_saved_three_step_torus_proposal_with_independent_physical_and_material_ray_parameters as ray

joint=ray.joint
ph=ray.ph
chart=ray.chart


def mass(m,t,p,co):
    W=m.geo(t,p)
    for k,f in ph.neighboring(t):
        if f and np.any(co[k]):
            # All displacements are evaluated on the same antecedent shape.
            if 'base' not in locals():base=W.copy()
            W+=f*(ph.columns(base,m.anchor[k],m.direction[k])@co[k])
    n=ph.normals(W);J=ph.areas(W)
    b=np.einsum('pi,pji->pj',n,W[:,3:])
    g=(b[:,0]*b[:,2]-b[:,1]**2)/J
    return np.sum(np.maximum(-g,0.)),np.sum(np.maximum(g,0.)),g.min(),g.max()


def geometric_data(m,t,W,z,co):
    v=ph.state(m,t,(W,np.broadcast_to(np.eye(2),(len(z),2,2)),z),co)
    T=v['W'][:,1:3];G=T@T.swapaxes(1,2)
    n=m.s.gauge*ph.normals(v['W'])
    b=np.einsum('pi,pji->pj',n,v['W'][:,3:])
    B=b[:,[0,1,1,2]].reshape(G.shape)
    return G,B,float(v['scale'])


def saddle(H,G,B,z):
    L=np.linalg.inv(np.linalg.cholesky(G))
    k,V=np.linalg.eigh(L@B@L.swapaxes(1,2))
    dirs=V.swapaxes(1,2)@L
    h=np.diagonal(dirs@H@dirs.swapaxes(1,2),axis1=1,axis2=2)
    i=np.flatnonzero((k[:,0]<0)&(k[:,1]>0))
    ratio=((k[i,1]-k[i,0])/(k[i,1]*np.sqrt(h[i,0])-k[i,0]*np.sqrt(h[i,1])))**2
    def witness(j):
        a=i[j]
        return dict(index=int(a),label=z[a].tolist(),epsilon=float(ratio[j]-1),
                    principal=k[a].tolist(),target_principal_direction_values=h[a].tolist())
    im=np.flatnonzero(i<2)
    return dict(total_saddles=len(i),full=witness(np.argmax(ratio)),
                marked=witness(im[np.argmax(ratio[im])]) if len(im) else None)


def main():
    tic=time.monotonic();ctx.prec=120;m=ray.FastMovie()
    old=np.load(next(Path('four-world').rglob('true-harmonic-material-world-torus-with-its-actual-nine-time-shape-coefficients.npz')))
    ret=np.load(next(Path('joint-three').rglob('new-physical-torus-and-its-full-positive-material-shears-with-a-single-smooth-metric.npz')))
    m.anchor=ret['world_centers'];m.direction=ret['world_directions']
    full=np.load(next(Path('ruled-atlas').rglob('actual-localized-C2-two-mark-atlas-bulk-and-free-knot-jets.npz')))
    z=np.vstack((full['marks'],full['fixed_bulk_labels']))
    weights=[np.zeros_like(old['coef']),old['coef'],ret['proposed_world']]
    results=[];saved={}
    for family,co in enumerate(weights):
        rates=[]
        for ti,t in enumerate((F(0),F(7,8),F(1))):
            W=full['registered_phase_%d'%ti]
            G,B,q=geometric_data(m,t,W,z,co)
            if ti==0:H=G
            graph=saddle(H,G,B,z)
            test=[]
            for nx,ny,offset in ((91,49,(.19,.37)),(151,83,(.31,.713)),(233,127,(.537,.211)),(311,169,(.687,.341))):
                pts=chart.grid(nx,ny,offset)
                sums=np.array([0.,0.]);low=float('inf');high=-float('inf')
                for group in np.array_split(pts,(len(pts)+1400)//1401):
                    a,b,c,d=mass(m,t,group,co)
                    sums+=np.array([a,b]);low=min(low,c);high=max(high,d)
                neg,pos=sums/len(pts)
                test.append([nx,ny,float(neg),float(pos),float(pos-neg),low,high])
            row=dict(t=str(t),physical_area_scale=q,saddle=graph,negative_positive_GB=test)
            rates.append(row)
            saved['metric_%i_%i'%(family,ti)]=G;saved['second_%i_%i'%(family,ti)]=B
            print('TRUE NEGATIVE MASS',family,str(t),test[-1],graph,flush=True)
        results.append(rates)
    out=dict(families=['raw repaired parallel','four accepted world coefficients','nonzero three-step proposed world coefficients'],
             data=results,elapsed=time.monotonic()-tic,reg='same original two-mark atlas at all three phases')
    np.savez_compressed('actual-registered-three-phase-metric-and-all-saddle-point-data.npz',labels=z,**saved)
    Path('physical-negative-curvature-mass-and-normal-graph-saddle-return.json').write_text(json.dumps(out))
    print('RESULT '+json.dumps(out,separators=(',',':')),flush=True)

if __name__=='__main__':
    main()
