"""Evaluate the actual marked angular feet independently of the global sufficient polynomial interval test."""
import sys,json
from pathlib import Path
import numpy as np
from flint import arb,ctx
import r940_complete_the_spherical_contact_cells_by_interpolating_the_correlated_focal_determinants_before_bounding_their_angular_remainders as complete

bridge=complete.bridge
initial=complete.initial
mass=complete.mass
dy=mass.dy


def main():
    cfg=json.loads(Path(sys.argv[1]).read_text());root=Path(sys.argv[2]);out=Path(sys.argv[3]);out.mkdir(exist_ok=True,parents=True);ctx.prec=192
    get=lambda fname:np.load(next(root.rglob(fname)))
    frozen=get('complete-correlated-spherical-focal-polynomial-proof.npz')
    cells=frozen['remaining'];n=int(frozen['grid']);axes=frozen['axes'];coeff=frozen['raw'];L,H=frozen['ranges']
    old=get('complete-three-integral-contact-corrected-spherical-motion.npz');bal=get('actual-balanced-three-integral-sphere-with-new-positive-registration.npz')
    X0,X=[mass.build_samples(axes,z[None])[:,:,0] for z in (old['coeff'][0],coeff)]
    (a0,m0),_,_=initial.price.true_moments(X0);(area,mean),_,_=initial.price.true_moments(X)
    scale=((m0*m0-4*arb.pi()*a0)/(mean*mean-4*arb.pi()*area)).sqrt()
    offset=dy(float(bal['offset']))+(m0-scale*mean)/(4*arb.pi())
    sc=float(scale.mid());d=float(offset.mid());mins=np.full(3,np.inf);points=np.zeros((3,3))
    compare=np.zeros(6);signs=None
    rule=mass.WorldGrid.axes(None,2*n,False,False)
    for chunk in np.array_split(cells,max(1,(len(cells)+cfg['batch']-1)//cfg['batch'])):
        if not len(chunk):continue
        a=np.pi*(chunk//(2*n))/n;b=np.pi*(chunk%(2*n))/n
        ray=np.stack((np.sin(a)*np.cos(b),np.sin(a)*np.sin(b),np.cos(a)),axis=1)
        G=initial.first.last.RawGeometry(axes,ray).B@coeff;u,g,h,aa,bb,cc=G
        x=g/u;y=h/u;v=1+x*x+y*y
        tr=(aa+cc-(aa*x*x+2*bb*x*y+cc*y*y)/v)/np.sqrt(v)
        det=(aa*cc-bb*bb)/v**2;gap=np.sqrt(np.maximum(0.,tr*tr-4*det))
        va=np.stack((sc/np.maximum(1e-15,(tr+gap)/2)+d,sc/np.maximum(1e-15,(gap-tr)/2)-d,sc/(u*np.sqrt(v))+d),axis=1)
        sparse=complete.full.cert.sample.sparse_grid(rule,chunk,X,n).T
        su,sg,sh,sa,sb,scc=sparse;sx=sg/su;sy=sh/su;vv=1+sx*sx+sy*sy
        ts=(sa+scc-(sa*sx*sx+2*sb*sx*sy+scc*sy*sy)/vv)/np.sqrt(vv);ds=(sa*scc-sb*sb)/vv**2
        compare=np.maximum(compare,[np.max(abs(u-su)),np.max(abs(tr-ts)),np.max(abs(det-ds)),np.max(abs((u*u+g*g+h*h)-(su*su+sg*sg+sh*sh))),np.max(abs(1+L*tr+L*L*det-(1+L*ts+L*L*ds))),np.max(abs(1+H*tr+H*H*det-(1+H*ts+H*H*ds)))])
        for j in range(3):
            k=np.argmin(va[:,j])
            if va[k,j]<mins[j]:mins[j]=va[k,j];points[j]=ray[k]
    axis=[[dy(v) for v in row] for row in axes];co=[dy(v) for v in coeff]
    actual=[bridge.section_values(q,co,axis,scale,offset) for q in points]
    print('INDEPENDENT REAL FOCAL AND SUPPORT INVARIANTS',compare.tolist(),flush=True)
    print('ACTUAL DYADIC RAYS AND THEIR DIRECTED SIGNED RADII',points.tolist(),[[str(x) if x is not None else None for x in row] for row in actual],mins.tolist(),flush=True)
    (out/'literal-new-spherical-contact-feet.json').write_text(json.dumps(dict(points=points.tolist(),radii=[[str(x) for x in row] for row in actual],old_vs_true=compare.tolist(),found=mins.tolist())))
    np.savez_compressed(out/'true-angular-feet-for-physical-repair.npz',rays=points,raw=coeff,axes=axes,scale=str(scale),offset=str(offset))
if __name__=='__main__':main()
