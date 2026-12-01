"""Continuous R160 Cartan estimate for a fixed, accepted 13-control scalar annular field."""
import argparse,hashlib,json
from fractions import Fraction as F
from pathlib import Path
import numpy as np

from affine_macro_model import install_background
from affine_macro_polynomials import atoms,background,decode,restricted,to_fixed
from annulus_lobatto import Annulus,Q,R,fl,SOURCES,digest
from bernstein_laurent import Poly,angular_height,mean_slope
from fixed_laurent import FixedPoly

def field_data(path,gpath):
    z=np.load(path);spec=json.loads(gpath.read_text());cells,controls=decode(spec,z)
    row=next(r for r in json.loads((path.parent/'history.json').read_text())if r['accepted'] and r['field_sha256']==digest(path))
    assert tuple(row['source_sha256'])==SOURCES and row['metric']==z['geometry'].item()
    cells=[(Q(l),Q(u),list(map(Q,c))) for l,u,c in cells];fl.RO=Q(1,10**5)
    m=len(z['Hphysical']);md=Annulus(fl.numerical(cells),z['Hphysical'],np.zeros(m),2*m+1)
    install_background(md,z['coefficients']);r,w,A=md.background(z['x']);r=r.copy();r[-1]=R;y=z['y'];dy=z['dy']
    jets=((r*w)[:,None]*y[:m].T,w[:,None]*y[m+1:].T,(w/r)[:,None]*(dy[m+1:]+A*y[m+1:]).T)
    means=(w*y[m],(w/r)*(dy[m]+A*y[m]));hs=hashlib.sha256()
    for v in (r,*jets,*means):hs.update(np.asarray(v,dtype='<f8').tobytes())
    return z,cells,controls,r,jets,means,hs.hexdigest()

def main():
    p=argparse.ArgumentParser(description=__doc__)
    for k in ('field','geometry','out'):p.add_argument('--'+k,type=Path,required=True)
    p.add_argument('--bits',type=int,default=224)
    a=p.parse_args();z,cells,controls,r,jets,means,hsha=field_data(a.field,a.geometry)
    assert a.bits>=192;FixedPoly.bits=a.bits;FixedPoly.one=1<<a.bits
    rim=F(R);amax=max(fl.K,max(max(map(abs,c)) for _,_,c in cells))
    sw=max(fl.K,max(max(abs(v+b)for v,b in zip(c,fl.lift(fl.derivative(c,u-l))))for l,u,c in cells))
    first=next(i for i,v in enumerate(r) if F(v)>=fl.RO);assert F(r[first])<F(18,1000)
    floor=F(1);small=F(0);large=F(0);worst_micro=F(0);worst=F(0);maxw=F(0);init=None
    top=(F(0),None);pieces=0;unweighted=F(0);prefix=F(0)
    def include_prefix(l,u,upper):
        nonlocal unweighted,prefix
        prefix=max(prefix,unweighted/l)
        unweighted+=upper*(u*u-l*l)/2
        prefix=max(prefix,unweighted/u)
    for i in range(len(r)-1):
        l,u=F(r[i]),F(r[i+1]);d=u-l
        h=angular_height(jets,i,d);mean=mean_slope(means,i,d)
        if i<first:
            hr=h.radial_derivative(d);p=hr+mean;P=p.upper();T=h.angular().upper()/l;wabs=amax*u
            floor=min(floor,1-(wabs+P)**2-T*T);maxw=max(maxw,wabs)
            pr=p.radial_derivative(d).upper();C=h.angular().angular().upper()/l**2+P/l
            B=(hr.angular()*Poly.rational([[l],[d]])-h.angular()).upper()/l**2
            L=pr+wabs*sw*P;gb=sw*C+amax*L+L*C+B*B+amax*sw*(2*wabs*P+P*P+T*T)
            mass=(u*u-l*l)/2-(u**3-l**3)/(3*rim);small+=gb*mass;worst_micro=max(worst_micro,gb)
            include_prefix(l,u,gb)
            if i==0:init=[(wabs+P)/l,T/l,sw+pr,B]
            continue
        for aa,bb in atoms(l,u):
            dd=bb-aa;alpha=(aa-l)/d;beta=dd/d;pieces+=1
            hp=to_fixed(restricted(h,alpha,beta));mn=to_fixed(restricted(mean,alpha,beta))
            wq,wpq=background(aa,bb,fl.K,rim,controls)
            w,wp=to_fixed(wq),to_fixed(wpq);rad=FixedPoly.rational([[aa],[dd]])
            hr=hp.radial_derivative(dd);P=mn+hr+w;T=hp.angular()
            floor=min(floor,1-P.upper()**2-(T.upper()/aa)**2);maxw=max(maxw,w.upper())
            rr=rad*rad;r3=rr*rad;E=1+w*w;B=hr.angular()*rad-T;L=E*P.radial_derivative(dd)-w*wp*P
            C=-E*T.angular()+rad*P;ww=w*wp
            num=rr*L*C+E*E*B*B-r3*E*ww-rad*E*ww*T*T+r3*ww*P*P
            bound=num.upper()/aa**4;mass=(bb**2-aa**2)/2-(bb**3-aa**3)/(3*rim);value=bound*mass
            include_prefix(aa,bb,bound)
            worst=max(worst,bound);large+=value
            if value>top[0]:top=(value,i)
    assert floor>F(9,10) and maxw<1 and init[0]<15 and init[1]<15 and init[2]<20 and init[3]<20 and amax<3 and sw<6 and F(r[0])<F(1,10**30)
    Emax=1+maxw**2;factor=F(108,100)
    if factor**2*floor**3<Emax**2:factor=Emax/floor**2
    assert factor**2*floor**3>=Emax**2
    inner=3000*F(r[0])**2;eta=inner+factor*(small+large)
    upper=lambda v:float(np.nextafter(float(v),np.inf))
    record=dict(field_sha256=digest(a.field),geometry_sha256=z['geometry'].item(),geometry_file_sha256=digest(a.geometry),
                physical_radius_height_jets_sha256=hsha,radial_nodes=len(r),modes=len(z['Hphysical']),macro_subspans=pieces,fixed_bits=a.bits,
                relative_metric_upper=upper(F(5,2)*eta+2*eta**2),eta_upper=upper(eta),initial_circular_eta=upper(inner),
                micro_weighted_upper=upper(small),macro_weighted_upper=upper(large),lower_D=float(np.nextafter(float(floor),-np.inf)),
                prefix_integral_over_r=upper(prefix),max_abs_background_slope=upper(maxw),metric_factor=upper(factor),worst_micro=upper(worst_micro),worst_macro=upper(worst),largest_weighted_macro_span=top[1],
                scope='All material radii between the first rounded knot and R, all angles, exact 13-window metric, circular initial horizontal frame as in R160. Actual native frame transport, complete surface, reach, and convergence remain distinct.')
    a.out.write_text(json.dumps(record,indent=2)+'\n');print(json.dumps(record),flush=True)

if __name__=='__main__':main()
