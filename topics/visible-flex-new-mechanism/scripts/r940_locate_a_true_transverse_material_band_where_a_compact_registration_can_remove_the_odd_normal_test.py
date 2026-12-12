"""Certify a transverse physical band where an integrable compact material shear can remove the phase test."""
from pathlib import Path
import sys,json
import numpy as np
from flint import arb,ctx
import r940_certify_a_nonzero_tangent_phase_winding_on_the_actual_joint_terminal_sphere as wind

def main():
    cfg=json.loads(Path(sys.argv[1]).read_text());root=Path(sys.argv[2]);out=Path(sys.argv[3]);out.mkdir(exist_ok=True,parents=True);ctx.prec=160
    get=lambda f:np.load(next(root.rglob(f)))
    old=wind.old;dy=wind.dy
    base=get('actual-higher-angular-and-physical-sphere-from-the-saved-eight-power-updates.npz')
    fr=get('frozen-full-tensor-parallel-physical-and-material-movie.npz')
    changed=get('actual-global-sphere-after-joint-positive-mass-normal-loop-and-marked-constraints.npz')
    data=dict(base);data['physical']=changed['physical'];data['field']=fr['field'];data['material']=np.zeros_like(base['material'])
    assert np.array_equal(data['physical'][0],fr['physical'][0])
    raw=get('complete-three-integral-contact-corrected-spherical-motion.npz');off=dy(float(get('actual-balanced-three-integral-sphere-with-new-positive-registration.npz')['offset']))+dy(float(fr['offset']))
    S=old.exact.mass.build_samples(base['axes'],np.vstack((data['physical'][[0]],raw['coeff'][[0]])))
    (a,m),_,_=old.exact.initial.price.true_moments(S[:,:,1]);(ai,mi),_,_=old.exact.initial.price.true_moments(S[:,:,0])
    scale=((m*m-4*arb.pi()*a)/(mi*mi-4*arb.pi()*ai)).sqrt();off+=(m-scale*mi)/(4*arb.pi())
    certified=json.loads(next(root.rglob('whole-circle-directed-normal-phase-winding-and-signed-dyadic-polygon.json')).read_text())
    assert certified['winding']==-1 and certified['halfwidth_power'] is not None
    r=float(certified['radius']);pw=int(certified['halfwidth_power']);c=certified['center']
    def make(rr,hw):
        f=wind.Winding(data,c,rr,[1.,0.,0.],scale,off);f.widen(rr,hw);return f
    f=make(r,arb(0));n=cfg['angles'];scores=[]
    for i in range(n):
        _,a,b=f.pair(2*arb.pi()*i/n)
        if b.lower()>0:scores.append((float((a.upper()/b.lower()).upper()),i))
    threshold,ib=min(scores);mid=2*arb.pi()*ib/n;print('CHOSEN RADIAL CROSSING',ib,n,threshold,flush=True)
    for split in cfg['radial_splits']:
        half=arb(2)**(-pw)/split
        fields=[]
        for j in range(split):
            rr=dy(r)+(2*j+1-split)*half
            assert rr==dy(float(rr))
            fields.append(make(float(rr),half))
        for ap in cfg['angular_halfwidth_powers']:
            w=arb(2)**(-ap);lo=mid-w;hi=mid+w;best=arb(0);ok=True;count=cfg['angular_panels']
            for field in fields:
                for j in range(count):
                    x=lo+(hi-lo)*j/count;y=lo+(hi-lo)*(j+1)/count
                    try:
                        xy,a,b=field.pair(x.union(y))
                        if not b.lower()>0:ok=False;break
                        best=max(best,(a.upper()/b.lower()).upper())
                    except ArithmeticError:ok=False;break
                if not ok:break
            if not ok or not best<dy(cfg['goal']):continue
            ep=arb(1)/2000000;mu=(best-ep)/(1-best*ep)
            rec=dict(radius=r,radial_halfwidth_power=pw,material_center=c,azimuth_grid=n,numerator=ib,azimuth_halfwidth_power=ap,
                    radial_subbands=split,azimuth_panels=count,max_ratio=str(best),beltrami_crossing_bound_to_half_ppm=str(mu.upper()),
                    fixed_field_lower=certified['min_ratio_lower'])
            print('CERTIFIED INTEGRABLE TRANSVERSE REGISTERING BAND',rec,flush=True)
            (out/'actual-transverse-band-for-the-explicit-mark-preserving-local-material-chart.json').write_text(json.dumps(rec));return
    raise ArithmeticError('no transverse rectangle at requested widths and thresholds')
if __name__=='__main__':main()
