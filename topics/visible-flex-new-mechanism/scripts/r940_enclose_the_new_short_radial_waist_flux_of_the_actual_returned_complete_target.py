"""A new directed waist-flux obstruction for the returned complete radial tensor.

Reuse the previously certified defining area integral. Integrate only the
new short tail from the reported latitude to the cylindrical waist.
No full material bank, old world direction, or Cauchy PDE is replayed.
"""
import hashlib,json,math,sys,time
from pathlib import Path
from fractions import Fraction as F
import numpy as np
from flint import arb,ctx
from actual_pole_path_restore import restore_same_pair

ctx.prec=224
def ar(x):
    if isinstance(x,arb):return x
    if isinstance(x,np.floating):x=float(x)
    q=x if isinstance(x,F) else F(x)
    return arb(q.numerator)/arb(q.denominator)
def hull(v):
    v=list(v);a=v[0]
    for b in v[1:]:a=a.union(b)
    return a
def clip01(x):
    return max(arb(0),min(arb(1),arb(x.lower()))).union(max(arb(0),min(arb(1),arb(x.upper()))))
def positive_part(x):
    return max(arb(0),arb(x.lower())).union(max(arb(0),arb(x.upper())))
def bounds(x):
    return [math.nextafter(float(x.lower()),-math.inf),math.nextafter(float(x.upper()),math.inf)]
def upper(x):return arb(x.upper())
def absupper(x):return arb(x.abs_upper())
def sha(p):
    with Path(p).open('rb') as f:return hashlib.file_digest(f,'sha256').hexdigest()

class J:
    """Coefficients of 1, ds, ds^2; the third slot is half the second derivative."""
    def __init__(self,x,y=0,z=0):
        if isinstance(x,J):self.v=x.v
        else:self.v=[ar(x),ar(y),ar(z)]
    def __getitem__(self,i):return self.v[i]
    def __add__(self,b):
        b=J(b);return J(*[self[i]+b[i] for i in range(3)])
    __radd__=__add__
    def __neg__(self):return J(*[-q for q in self.v])
    def __sub__(self,b):return self+-J(b)
    def __rsub__(self,b):return J(b)+-self
    def __mul__(self,b):
        b=J(b);return J(*[sum((self[i]*b[k-i] for i in range(k+1)),arb(0)) for k in range(3)])
    __rmul__=__mul__
    def power(self,p):
        p=F(p);z=self[0]
        if not z.lower()>0:raise ArithmeticError(('nonpositive jet power',str(z)))
        if p==F(1,2):v=z.sqrt()
        elif p==F(-1,2):v=1/z.sqrt()
        elif p.denominator==1:v=z**p.numerator
        else:v=(ar(p)*z.log()).exp()
        return J(v,ar(p)*v*self[1]/z,
                 ar(p)*v*self[2]/z+ar(p*(p-1)/2)*v*self[1]**2/z**2)
    def __truediv__(self,b):return self*J(b).power(-1)
    def __rtruediv__(self,b):return J(b)*self.power(-1)
    def exp(self):
        v=self[0].exp();return J(v,v*self[1],v*(self[2]+self[1]**2/2))

class Spline:
    def __init__(self,knots,controls,degree):
        self.k=[F(float(q)) for q in knots];self.p=degree
        self.c=[[ar(q) for q in controls]]
        kk=self.k
        for order in (1,2):
            old=self.c[-1];p=degree-order+1
            self.c.append([ar(p)*(v-u)/ar(kk[i+p+1]-kk[i+1])
                for i,(u,v) in enumerate(zip(old,old[1:]))])
            kk=kk[1:-1]
    def at_span(self,k,c,p,x,i):
        d=list(c[i-p:i+1])
        for r in range(1,p+1):
            for j in range(p,r-1,-1):
                t=(x-ar(k[i-p+j]))/ar(k[i+1+j-r]-k[i-p+j])
                d[j]=(1-t)*d[j-1]+t*d[j]
        return d[p]
    def jets(self,x):
        out=[[],[],[]]
        for i in range(self.p,len(self.c[0])):
            a,b=self.k[i:i+2]
            if a==b or x.upper()<ar(a).lower() or x.lower()>ar(b).upper():continue
            for o in range(3):
                kk=self.k[o:len(self.k)-o] if o else self.k
                out[o].append(self.at_span(kk,self.c[o],self.p-o,x,i-o)/math.factorial(o))
        if not out[0]:raise ArithmeticError(('spline interval left its domain',str(x)))
        return J(*[hull(v) for v in out])
    def compose(self,x):
        w=self.jets(x[0])
        return J(w[0],w[1]*x[1],w[1]*x[2]+w[2]*x[1]**2)

class Enclosure:
    def __init__(self,actual,area_result,cfg):
        self.actual=actual;self.cfg=cfg
        base=actual['target'].base;d=base.density
        self.R=hull([ar(F(q)) for q in cfg['reused_R_interval']])
        self.Af=hull([ar(F(q)) for q in cfg['reused_Af_interval']])
        # These widened rational bounds include the previously directed receipt.
        assert self.Af.contains(ar(F(float(area_result['area_interval'][0]))))
        assert self.Af.contains(ar(F(float(area_result['area_interval'][1]))))
        assert self.R.contains(ar(F(float(area_result['primitive_R'][0]))))
        assert self.R.contains(ar(F(float(area_result['primitive_R'][1]))))
        self.e=ar(F(float(d.model.e)));self.tr=ar(F(float(d.model.tr)))
        self.density=Spline(d.model.knots,d.coeff,3)
        self.cross=Spline(d.model.knots,base.cross,3)
        self.W=Spline(base.wspline.t,base.wspline.c,5)
        self.Wknots=[F(float(q)) for q in base.wspline.t]
        self.sf=(-2*self.e/self.R).exp()
        self.cutoff=F(float(actual['target'].cutoff))
        C=actual['target'].controls()
        self.T=[[Spline(actual['target'].knots,C[:,i,j],5) for j in range(2)] for i in range(2)]
        self.quartic_xf=F(str(cfg['negative_tail_first_area_knot']))
        self.lam=hull([ar(F(3,25)),ar(F(float(cfg['lambda'])))])
        self.eta=self.lam**2/(96*arb.pi()**4*self.R**2)
    def alpha_H(self,s):
        p=self.density.jets(s);u=clip01((-self.R*s.log()/2-self.e)/self.tr)
        up=-self.R/(2*self.tr*s);upp=-up/s
        h=u**3*(10-15*u+6*u**2)
        hp=30*u**2*(1-u)**2*up
        hpp=60*u*(1-u)*(1-2*u)*up**2+30*u**2*(1-u)**2*upp
        H=J(h,hp,hpp/2)
        L=J((self.R**2/s).log(),-1/s,1/(2*s**2))
        return L+H*(p-L),H
    def density_integral(self,a,b):
        z=ar(a).union(ar(b));mid=ar((a+b)/2);h=ar(b-a)
        f=self.alpha_H(z)[0].exp();fm=self.alpha_H(mid)[0].exp()[0]
        # f[2] is f''/2, hence midpoint error <= h^3 sup|f[2]|/12.
        return arb.pi()*(fm*h+arb(0,absupper(f[2])*h**3/12))
    def model(self,s,tail_integral):
        a,H=self.alpha_H(s);rho=a.exp();sj=J(s,1,0)
        # d = A_f-A(s), computed by a new short tail integral, not by subtracting two old global quadratures.
        rawd=tail_integral-2*arb.pi()*self.R*self.e
        d=positive_part(rawd);x=clip01(1-d/self.Af)
        xj=J(x,arb.pi()*rho[0]/self.Af,arb.pi()*rho[1]/(2*self.Af))
        W_literal=self.W.compose(xj)
        # Also enclose the mathematically dependent quartic tail. This preserves
        # both the saved binary evaluator and its exact integral/R endpoint family.
        if not x.lower()>ar(self.quartic_xf).upper():
            raise ArithmeticError(('new short interval leaves the already proved quartic tail',str(x)))
        dj=J(d,-arb.pi()*rho[0],-arb.pi()*rho[1]/2)
        W_exact=J(self.R**2)+(dj*dj*dj*dj)*self.eta
        # On the exact cylindrical part d=0, the quartic derivatives vanish.
        W=J(*[W_literal[i].union(W_exact[i]) for i in range(3)])
        b=sj*H*self.cross.jets(s);c=W/sj
        aa=(rho*rho+b*b)/c
        G=[[aa,b],[b,c]]
        denominator=(aa+c+2*rho).power(F(-1,2))
        S=[[(G[i][j]+(rho if i==j else 0))*denominator for j in range(2)] for i in range(2)]
        if s.lower()>=ar(self.cutoff).upper():
            T=[[J(int(i==j)) for j in range(2)] for i in range(2)]
        else:T=[[self.T[i][j].jets(s) for j in range(2)] for i in range(2)]
        ST=[[sum((S[i][k]*T[k][j] for k in range(2)),J(0)) for j in range(2)] for i in range(2)]
        Q=[[sum((ST[i][k]*S[k][j] for k in range(2)),J(0)) for j in range(2)] for i in range(2)]
        aa,bb,cc=Q[0][0],Q[0][1],Q[1][1]
        determinant=aa*cc-bb*bb
        if not determinant[0].lower()>0:raise ArithmeticError(('no directed SPD on short interval',str(determinant[0])))
        orbit=(sj*cc).power(F(1,2))
        Ws=cc[0]+s*cc[1];Wss=2*cc[1]+2*s*cc[2]
        K=-2*Wss/determinant[0]+determinant[1]*Ws/determinant[0]**2
        return dict(C=orbit[0],Cs=orbit[1],K=K,det=determinant[0],x=x,d=d)

def main():
    cfgpath,root,out=map(Path,sys.argv[1:]);began=time.perf_counter()
    actual=restore_same_pair(cfgpath,root,out);cfg=actual['cfg']
    prior=root/'prior-integral'/'true-integral-and-correlated-endpoint-witnesses.json'
    ardata=json.loads(prior.read_text())
    e=Enclosure(actual,ardata,cfg)
    rho0=F(cfg['witness_radius_numerator'],cfg['witness_radius_denominator']);s0=rho0*rho0
    allcuts=sorted(set([s0,F(1),e.cutoff]+
        [q for q in e.density.k+e.Wknots+[F(float(q)) for q in actual['target'].knots] if s0<q<1]))
    depth=int(cfg['short_tail_subdivision_depth'])
    cuts=[]
    for a,b in zip(allcuts[:-1],allcuts[1:]):
        cuts.extend(a+(b-a)*F(j,2**depth) for j in range(2**depth))
    cuts.append(F(1))
    ints=[e.density_integral(a,b) for a,b in zip(cuts[:-1],cuts[1:])]
    suffix=[arb(0)]*(len(ints)+1)
    for j in range(len(ints)-1,-1,-1):suffix[j]=suffix[j+1]+ints[j]
    witness=e.model(ar(s0),suffix[0])
    total=arb(0);min_det=arb(10**9);smallest_x=arb(1);cell_records=[]
    for j,(a,b) in enumerate(zip(cuts[:-1],cuts[1:])):
        if ar(a).lower()>e.sf.upper() and a>=e.cutoff:
            cell_records.append(dict(a=str(a),b=str(b),exact_cylinder=True,variation_upper=0));continue
        s=ar(a).union(ar(b))
        # Positive density makes the true integral to 1 monotone in its lower endpoint.
        tail=arb(suffix[j+1].lower()).union(arb(suffix[j].upper()))
        v=e.model(s,tail);bound=absupper(v['Cs'])*ar(b-a)
        total+=upper(bound);min_det=min(min_det,arb(v['det'].lower()))
        smallest_x=min(smallest_x,arb(v['x'].lower()))
        cell_records.append(dict(a=str(a),b=str(b),variation_upper=bounds(bound)[1],
            determinant_lower=bounds(v['det'])[0],normalized_area_interval=bounds(v['x'])))
    cases=[]
    for radius in (ar(F(89,100)),ar(F(float(actual['r'])))):
        margin=radius**2*witness['C']*witness['K']-radius-total
        slope=2*radius*witness['C']*witness['K']-1
        cases.append(dict(radius=bounds(radius),C=bounds(witness['C']),K=bounds(witness['K']),
            waist_variation_upper=bounds(total)[1],waist_Q_violation_lower=bounds(margin)[0],
            derivative_of_r_squared_CK_minus_r_lower=bounds(slope)[0],
            positive_strict_violation=bool(margin.lower()>0),positive_radius_derivative=bool(slope.lower()>0)))
    result=dict(status='new_directed_short_radial_waist_flux_finished',
        parent_run=cfg['await_actual_parent']['run'],world_sha256=cfg['continued_world_sha256'],
        comparison_sha256=cfg['comparison_bundle_sha256'],actual_joint_state_sha256=str(actual['parent']['actual_joint_state_sha256']),
        witness_material_radius=str(rho0),witness_s=str(s0),actual_radius=actual['r'],
        cells=len(ints),reused_prior_integral_run=48140806819,
        reused_Af_interval=cfg['reused_Af_interval'],reused_R_interval=cfg['reused_R_interval'],
        prior_integral_member_sha256=sha(prior),short_interval_minimum_determinant_lower=bounds(min_det)[0],
        short_interval_smallest_normalized_area_lower=bounds(smallest_x)[0],
        two_radius_tests=cases,
        excluded_exact_target_for_all_r_at_least_point_89=bool(cases[0]['positive_strict_violation'] and cases[0]['positive_radius_derivative']),
        numerical_sampled_TV_not_used_as_upper_bound=True,
        both_literal_binary_W_and_correlated_exact_quartic_tail_enclosed=True,
        no_finite_Gram_lower_bound_claimed=True,no_entire_class_excluded=True,
        no_old_PDE_world_proposal_or_full_material_grid_repeated=True,wall_seconds=time.perf_counter()-began)
    (out/'new-directed-short-waist-flux-cells.json').write_text(json.dumps(cell_records,separators=(',',':')))
    (out/'new-directed-short-waist-flux-summary.json').write_text(json.dumps(result,indent=2)+'\n')
    result['cell_output_sha256']=sha(out/'new-directed-short-waist-flux-cells.json')
    result['summary_sha256']=sha(out/'new-directed-short-waist-flux-summary.json')
    print('ACTUAL_DIRECTED_RETURNED_TARGET_WAIST_FLUX_RESULT',json.dumps(result),flush=True)
    if not result['excluded_exact_target_for_all_r_at_least_point_89']:
        raise ArithmeticError('The new directed enclosure did not establish the intended strict obstruction')
if __name__=='__main__':main()
