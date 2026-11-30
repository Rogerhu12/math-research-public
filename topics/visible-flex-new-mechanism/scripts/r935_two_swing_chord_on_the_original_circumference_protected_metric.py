"""Two equal-length paths remove the unknown mixed coefficient from a fixed-port obstruction."""
import argparse,json
from bisect import bisect_right
from fractions import Fraction as Q
from pathlib import Path
import numpy as np
from r885_complete_named_scientific_operands import raw,sha,put
from r894_certified_mass_energy_on_registered_tangent_boxes import I,interval,PI,wave
from r933_directed_shared_hermite_and_fourier_density import scalar,real,total,product,composition,mul,add,CZ,Piecewise
from r935_analytic_hard_Hermite_data_on_the_R937_core import A,L,W,hermite
from r935_directed_area_on_the_shared_r937_core import initial,JUNCTION
from r935_area_on_the_shared_r937_open_wings import core_nodes
from r935_circumference_protected_reference_on_the_true_open_wings import fixed_pair
from r935_direct_public_search_on_the_shared_open_wings import PublicRun
from r937_directed_two_open_collars_and_frozen_target import meridian
from r935_directed_ninety_six_angular_speeds_and_reference_quadrature import data,radial_jet

ZERO=interval(0);ONE=interval(1)
def pack(z):return [str(z.lo),str(z.hi)]
def hull(*v):return I(min(z.lo for z in v),max(z.hi for z in v))
def at(c,f,a,b):
    i=min(len(c)-2,bisect_right(c,a)-1)
    if not c[i]<=a<b<=c[i+1]:raise ValueError('incomplete polynomial subcell')
    h=c[i+1]-c[i];lo=(a-c[i])/h;hi=(b-c[i])/h
    return h*sum((v[0]*((hi**(j+1)-lo**(j+1))/(j+1)) for (j,k),v in f[i].items() if not k),ZERO)
def cutoff(x,e):
    z=min(Q(1),x/e,(1-x)/e)
    return z**3*(10+z*(-15+6*z))


def make_mass(F,reference):
    info=F.density_data();receipt=info['receipt'];stored=info['calibration']
    delta=Q(float(F.rule['delta']));e=Q(float(stored['epsilon']))
    c=[Q(float(x)) for x in info['uncalibrated_cuts']]
    J=receipt['common_square_root_jets'];mid=(J.shape[-1]-1)//2
    if np.any(J[:,:,mid].imag) or any(np.any(J[:,:,mid+k]!=J[:,:,mid-k].conj()) for k in range(1,mid+1)):
        raise ValueError('stored common real square-root field changed')
    basis=[]
    for i,(a,b) in enumerate(zip(c[:-1],c[1:],strict=True)):
        h=hermite(J,i,a,b,delta);z={}
        for (j,k),v in h.items():
            for n in range(6):
                key=(j+n,0)
                z[key]=add(z.get(key,CZ),mul(v,h[(n,-k)]))
        basis.append(z)
    cs=sorted(set(c)|{e,1-e});V=Piecewise(c,basis).refined(cs);first=[];second=[]
    S={(3,0):real(10),(4,0):real(-15),(5,0):real(6)}
    for a,b,v in zip(cs[:-1],cs[1:],V.fields,strict=True):
        g=composition(S,a/e,(b-a)/e) if b<=e else composition(S,(1-a)/e,-(b-a)/e) if a>=1-e else scalar(1)
        first.append(product(g,v));second.append(product(g,first[-1]))
    A0=V.column[0][0]+delta
    b=Piecewise(cs,first).column[0][0];c2=Piecewise(cs,second).column[0][0]
    if min(b.lo,c2.lo)<=0 or (A0-2*b+c2).hi>=reference.lo:raise ArithmeticError('positive area root unresolved')
    diff=reference-A0;s=diff/(b+(b.sq()+c2*diff).sqrt())
    s=hull(s,interval(Q(float(stored['lambda_density']))))
    if s.lo<=-1:raise ArithmeticError('area calibration branch unresolved')
    lc=[Q(float(x)) for x in info['cuts']]
    literal=[{(j,0):real(Q(float(x.real))) for j,x in enumerate(v[:,v.shape[1]//2])} for v in info['parts']]
    def mass(a,b):
        base=at(cs,V.fields,a,b)
        u,v=cutoff(a,e),cutoff(b,e)
        win=I(min(u,v),max(u,v))
        v=delta*(b-a)+base*(ONE+s*win).sq()
        return hull(v,at(lc,literal,a,b))
    return sorted(set(cs)|set(lc)),mass,s


def reference_mass(F):
    driver=F.shooting();u=driver.u;w=driver.weight[:,0]
    if len(driver.p)!=96 or len(w)!=len(u) or min(w)<=0:raise ValueError('changed inherited area quadrature')
    terms=[]
    for x,k in zip(u,w,strict=True):
        p=Q(float(x));terms.append(data(p,p,True)*Q(float(k))*96)
    exact=sum(terms,ZERO);stored=interval(Q(float(F.density_data()['calibration']['target'])))
    return hull(stored,exact)


def protected(z):
    r=Q(1,5)
    if z.lo>=2*r:return z
    ranges=[]
    if z.lo<=r:ranges.append(interval(5*r/4))
    a=max(z.lo,r);b=min(z.hi,2*r)
    if a<=b:
        t=I((a-r)/r,(b-r)/r)
        def w(y):return y**3*(10+y*(-15+6*y))
        s=I(w(t.lo),w(t.hi))
        a0=interval(5*r/4)+s*(I(a,b)-5*r/4)
        ranges.append(I(max(r,a0.lo),a0.hi))
    if z.hi>=2*r:ranges.append(I(2*r,z.hi))
    return hull(*ranges)


def sub(a,b,depth,mass):
    try:
        d=protected(data(a,b));v=mass(a,b)
        if d.lo<=0 or v.lo<0:raise ArithmeticError('unclear positive measures')
        return [(a,b,d,v)]
    except ArithmeticError:
        if depth==0:raise
        c=(a+b)/2
        return sub(a,c,depth-1,mass)+sub(c,b,depth-1,mass)


def run(cfg):
    out=Path(cfg['output']);out.mkdir(parents=True,exist_ok=True)
    _,F=fixed_pair(PublicRun(cfg['seconds'],cfg['cache_mb']),cfg)
    material=sha(raw(F.desc))
    if material!=cfg['frozen_sha256'] or any(F.q) or any(F.area) or F.shoot_rule!=[4,96,0]:
        raise ValueError('different physical or material input')
    ref=reference_mass(F)
    cuts,mass,s=make_mass(F,ref)
    cuts=sorted(set(cuts)|{Q(float(v)) for v in core_nodes(3)}|{Q(y) for z in initial() for y in z[:2]})
    rr=meridian(radial_jet(1,1))[0].d[0]
    H0=Q(47,40)-Q(14,10)*Q(1,400)-(Q(26,100)+Q(1,25)+W*A)
    rec=dict(material=material,calibration_mass=pack(ref),calibration=pack(s),outer_radius=pack(rr),
             lower_vertical=str(H0),results=[],certified=False)
    put(out/'summary.json',rec)
    for n in cfg['refinements']:
        leaves=[]
        for a,b in zip(cuts[:-1],cuts[1:],strict=True):
            for j in range(n):
                l=a+(b-a)*j/n;r=a+(b-a)*(j+1)/n
                leaves.extend(sub(l,r,12,mass))
        if leaves[0][0]!=0 or leaves[-1][1]!=1 or any(v[1]!=w[0] for v,w in zip(leaves,leaves[1:])):
            raise ArithmeticError('missing material subinterval')
        H=sum((v/d for _,__,d,v in leaves),ZERO)
        J=sum((v/d.sq() for _,__,d,v in leaves),ZERO)
        if J.lo<=0:raise ArithmeticError('undetermined total angular length density')
        trials=[]
        for turn in map(Q,cfg['swing_turns']):
            if not 0<turn<Q(1,4):raise ValueError('swing outside the two-path theorem')
            a=2*PI*turn
            _,sine=wave(turn/2,turn/2,1)
            sep=(4*Q(33,40)*rr*sine.sq()).sqrt()
            xy=Q(11,20)+sep-Q(3,50)-Q(7,5)*Q(1,400)**2/2
            chord=(xy.sq()+H0**2).sqrt()
            upper=H*(1+(a/J).sq()).sqrt()
            lb=chord.sq()/upper.sq()-1
            trials.append(dict(turn=str(turn),length=pack(upper),chord=pack(chord),relative_floor=str(lb.lo)))
        best=max(trials,key=lambda z:Q(z['relative_floor']))
        row=dict(n=n,count=len(leaves),H=pack(H),J=pack(J),best=best,trials=trials)
        rec['results'].append(row);rec['certified']=Q(best['relative_floor'])>Q(cfg['tolerance'])
        put(out/'summary.json',rec)
        print('full directed partition',n,len(leaves),'H',pack(H),'J',pack(J),'best',best,'excludes',rec['certified'],flush=True)
        if rec['certified']:break


if __name__=='__main__':
    ap=argparse.ArgumentParser();ap.add_argument('--config',type=Path,required=True)
    run(json.loads(ap.parse_args().config.read_bytes()))
