"""Rational continuous metric audit for the explicitly rounded nodal Cartesian height jets."""
import argparse
import hashlib
import json
from fractions import Fraction as F
from pathlib import Path
import numpy as np
from annulus_lobatto import Annulus,Q,R,fl,SOURCES,digest
from bernstein_laurent import Poly,angular_height,mean_slope,macro_exact

def main():
    p=argparse.ArgumentParser(description=__doc__)
    for k in ('field','geometry','out'):p.add_argument('--'+k,type=Path,required=True)
    p.add_argument('--fixed-bits',type=int,help='Outward dyadic coefficient balls for the regular-sector polynomial products')
    args=p.parse_args();z=np.load(args.field);gh=json.loads(args.geometry.read_text())
    key=hashlib.sha256(json.dumps(gh['geometry'],separators=(',',':')).encode()).hexdigest()
    assert tuple(gh['source_sha256'])==SOURCES and key==z['geometry'].item()
    assert any(v['accepted'] and v['field_sha256']==digest(args.field) for v in json.loads((args.field.parent/'history.json').read_text()))
    cells=[(Q(l),Q(u),list(map(Q,c))) for l,u,c in gh['geometry']];fl.RO=Q(1,10**5)
    m=len(z['Hphysical']);md=Annulus(fl.numerical(cells),z['Hphysical'],np.zeros(m),2*m+1)
    r,w,A=md.background(z['x']);r[-1]=R;y=z['y'];dy=z['dy']
    jets=((r*w)[:,None]*y[:m].T,w[:,None]*y[m+1:].T,(w/r)[:,None]*(dy[m+1:]+A*y[m+1:]).T)
    means=(w*y[m],(w/r)*(dy[m]+A*y[m]))
    hasher=hashlib.sha256()
    for v in (r,*jets,*means):hasher.update(np.asarray(v,dtype='<f8').tobytes())
    amax=max(fl.K,max(max(abs(v) for v in c) for _,_,c in cells))
    sw=max(fl.K,max(max(abs(v+q)for v,q in zip(c,fl.lift(fl.derivative(c,h-l))))for l,h,c in cells))
    first=next(i for i,v in enumerate(r) if F(v)>=F(1,100000))
    floor=F(1);outside=F(R);small=F(0);worst_small=F(0);init=None
    for i in range(len(r)-1):
        l,u=F(r[i]),F(r[i+1]);d=u-l
        h=angular_height(jets,i,d);hr=h.radial_derivative(d);p=hr+mean_slope(means,i,d)
        P=p.upper();T=h.angular().upper()/l
        w_abs=(amax if i<first else fl.K)*u
        D=1-(w_abs+P)**2-T*T
        floor=min(floor,D)
        if i<first:
            pr=p.radial_derivative(d).upper()
            C=h.angular().angular().upper()/l**2+P/l
            B=(hr.angular()*Poly.rational([[l],[d]])-h.angular()).upper()/l**2
            L=pr+w_abs*sw*P
            # Bound det_g Hess f - Kg D after subtracting the exact rotational background.
            gb=sw*C+amax*L+L*C+B*B+amax*sw*(2*w_abs*P+P*P+T*T)
            mass=(u*u-l*l)/2-(u**3-l**3)/(3*outside)
            small+=mass*gb;worst_small=max(worst_small,gb)
            if i==0:
                init=dict(fr_coef=(w_abs+P)/l,q_coef=T/l,ar=sw+pr,bmix=B,w_coef=amax,wprime=sw)
    print('micro',float(small),float(floor),first,flush=True)
    if args.fixed_bits:
        import bernstein_laurent as bl
        from fixed_laurent import FixedPoly
        FixedPoly.bits=args.fixed_bits;FixedPoly.one=1<<args.fixed_bits;bl.Poly=FixedPoly
    macro,worst,top=macro_exact(jets,means,r,fl.K,R,first)
    # Deliberately rational exterior bounds. sqrt(E)<1.01, D>0.97 imply sqrt(E)^2/D^(3/2)<1.08.
    assert floor>F(97,100)
    welt=max(amax*F(r[first]),fl.K*F(r[-1]));assert 1+welt**2<F(101,100)**2
    metric_factor=F(108,100);assert metric_factor**2*floor**3>F(101,100)**4
    # The inner circular horizontal development has phase zero at every theta.
    # The elementary initial-frame inequalities in the proof require only these generous constants.
    assert init['fr_coef']<15 and init['q_coef']<15 and init['ar']<20 and init['bmix']<20 and amax<3 and sw<6 and F(r[0])<F(1,10**30)
    inner=F(3000)*F(r[0])**2;eta=inner+metric_factor*(small+macro)
    # Relative symmetric 2x2 metric has rr error zero, |F|<=eta and |G|<=2eta+eta^2.
    metric=F(5,2)*eta+2*eta**2
    def upper(x):return float(np.nextafter(float(x),np.inf))
    data=dict(field_sha256=digest(args.field),geometry_sha256=key,physical_radius_height_jets_sha256=hasher.hexdigest(),modes=m,radial_nodes=len(r),fixed_bits=args.fixed_bits,first_entire_regular_span=first,
              lower_D=float(np.nextafter(float(floor),-np.inf)),initial_frame_inputs={k:upper(v) for k,v in init.items()},inner_eta_upper=upper(inner),
              micro_weighted_defect_upper=upper(small),macro_weighted_defect_upper=upper(macro),max_micro_defect_upper=upper(worst_small),
              max_macro_defect_upper=upper(worst),worst_macro_span=top[1],eta_upper=upper(eta),relative_metric_upper=upper(metric),
              scope='Exact rational operations on rounded material knots, scalar knot derivatives and exact frozen target metric constants; analytic continuous horizontal Cartesian ODE from the circular frame at the annular inner knot.')
    args.out.write_text(json.dumps(data,indent=2)+'\n');print(json.dumps(data),flush=True)
if __name__=='__main__':main()
