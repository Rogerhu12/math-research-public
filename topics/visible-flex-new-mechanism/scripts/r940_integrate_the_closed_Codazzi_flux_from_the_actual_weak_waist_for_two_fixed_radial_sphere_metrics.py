"""Integrate the periodic Codazzi flux on the actual weak seat and complete orbit of two fixed radial targets."""
import json
import math
import sys
from fractions import Fraction
from pathlib import Path
import numpy as np
from flint import arb,ctx
from joined_material import member
from true_radial_curvature import ActualRadialTarget,exact,low,high,bounds,interval,de_boor
from curvature_radial_weight import CurvatureMetric,controls,diff_controls,exact_double


class Frozen:
    name='fixed-metric Green sphere'
    def __init__(self,root):
        with np.load(member(root,'one-positive-curvature-screened-material-weight-for-all-real-sphere-steps.npz')) as z:
            self.knots=[Fraction(float(j)) for j in z['knots']]
            self.c=list(map(exact_double,z['coeff']))
        self.R=(arb.pi()-arb(31)/1500-arb(3)/25*(1+arb(1)/300)+arb(31)/5+arb(6)/25)/arb.pi()
        self.a=arb(144)/10000*self.R*self.R*5
        self.k=list(map(exact,self.knots));self.c[-3:]=CurvatureMetric.last(self.R,self.k,lambda x:arb(x).log())
        self.p=diff_controls(self.c,self.k,3);self.pp=diff_controls(self.p,self.k[1:-1],2)
        self.sigma=1/self.R;self.radius=9.359577924193305/10.
    def fields(self,a,b):
        s=interval(a,b);j=max(i for i,v in enumerate(self.knots) if v<=(a+b)/2)
        j=min(len(self.c)-1,max(3,j))
        C=controls(self.c,self.k,3,j,s);Cp=controls(self.p,self.k[1:-1],2,j-1,s)
        Cpp=controls(self.pp,self.k[2:-2],1,j-2,s)
        z=1+self.a*s
        h=2*self.R.log()+arb(5).log()+2*z.log()+C
        d=2*self.a/z+Cp;K=-2*(-h).exp()*(2*self.a/z**2+Cp+s*Cpp)
        return h,d,K


class Cartesian:
    def __init__(self,root,variant):
        self.name='root Cartesian '+variant
        with np.load(member(root,'actual-curvature-certified-radial-target.npz')) as z:
            parameters={key:z[key] for key in z.files}
            parameters.setdefault('diameter_bound',10.*float(parameters['radius']))
            self.rad=ActualRadialTarget(parameters)
        self.variant=variant;self.sigma=self.rad.sigmas[variant]
        self.radius=self.rad.radius;self.knots=[Fraction(float(s)) for s in self.rad.knots]
    def fields(self,a,b):
        z=self.rad;s=interval(a,b);sig=self.sigma;mid=(a+b)/2
        h,K=z.directed(a,b,self.variant)
        if -exact(a).log()/(2*sig)<=exact(z.extension):return h,-1/s,K
        rp=de_boor(z.pieces[1],s,mid)
        if -exact(b).log()/(2*sig)>=exact(z.extension)+exact(z.transition):return h,rp,K
        rho=de_boor(z.pieces[0],s,mid)
        u=(-s.log()/(2*sig)-exact(z.extension))/exact(z.transition)
        v=interval(Fraction(max(0.,low(u))),Fraction(min(1.,high(u))))
        H=v**3*(10-15*v+6*v*v);Hu=30*v*v*(1-v)**2
        base=-2*sig.log()-s.log()
        hp=-(1-H)/s+H*rp-Hu*(rho-base)/(2*sig*exact(z.transition)*s)
        return h,hp,K


def screen(obj,resolution,cut=Fraction(1,1024)):
    # Each actual binary spline knot is respected; subdivide finely relative to its
    # parent polynomial span as well as in the common integration coordinate.
    nodes=sorted(set([cut,Fraction(1)]+[v for v in obj.knots if cut<v<1]))
    pieces=[]
    for a,b in zip(nodes,nodes[1:]):
        n=max(32,int(math.ceil(float(b-a)*resolution)))
        tmp=[a+(b-a)*i/n for i in range(n+1)]
        pieces.extend(zip(tmp[:-1],tmp[1:]))
    length=arb(0);intK=arb(0);TV=arb(0);chosen={}
    for a,b in reversed(pieces):
        h,hp,K=obj.fields(a,b);s=interval(a,b);ds=exact(b-a)
        e=(h/2).exp();W=e/(2*s.sqrt());dJ=obj.sigma*W*(1+s*hp)
        length+=ds*W;intK+=ds*W*K;TV+=ds*abs(dJ)
        H,dC,Kc=obj.fields(a,a);J=obj.sigma*exact(a).sqrt()*(H/2).exp()
        if not Kc>0:continue
        for label,k0,L in (('weak open arc',arb(1)/300,arb(31)/5),('full orbit',obj.sigma,None)):
            A=J*Kc if L is None else J*Kc+intK/L
            B=TV if L is None else TV+length/L
            if not A>0:continue
            cap=(k0+(k0*k0+4*A*B).sqrt())/(2*A)
            r=exact(obj.radius);margin=r*r*A-r*k0-B
            if label not in chosen or high(cap)<chosen[label]['upper_reach_bound']:
                chosen[label]=dict(s=[a.numerator,a.denominator],K=bounds(Kc),J=bounds(J),
                    length=bounds(length),signed_curvature_integral=bounds(intK),total_variation=bounds(TV),
                    upper_reach_bound=high(cap),parameter_bound=bounds(cap),tested_radius=obj.radius,
                    signed_contradiction=bounds(margin),strict_obstruction_at_stated_radius=bool(margin>0))
    return dict(name=obj.name,resolution=resolution,cut=[cut.numerator,cut.denominator],
                scanned=len(pieces),best_by_actual_arcs=chosen)


def main():
    cp,root,out=map(Path,sys.argv[1:4]);out.mkdir(exist_ok=True);cfg=json.loads(cp.read_text());ctx.prec=180
    rows=[]
    objects=(Cartesian(root/str(cfg['root_archive']),'exact_two_pi_over_saved_period'),
             Cartesian(root/str(cfg['root_archive']),'actual_binary_runtime'),Frozen(root/str(cfg['green_archive'])))
    for obj in objects:
        for n in (4096,32768):
            rec=screen(obj,n);rows.append(rec)
            print('ACTUAL_DIRECTED_GLOBAL_CODAZZI_ARC_WINDOW',json.dumps(rec),flush=True)
            (out/'periodic-weak-seat-Codazzi-integral-on-two-real-frozen-targets.json').write_text(json.dumps(rows,indent=2))
    print('COMPLETE_NEW_SCALAR_INTEGRAL_AUDIT',flush=True)

if __name__=='__main__':main()
