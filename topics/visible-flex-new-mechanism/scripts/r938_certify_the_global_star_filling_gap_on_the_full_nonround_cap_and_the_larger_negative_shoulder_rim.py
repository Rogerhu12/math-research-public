"""Certify the spherical Lipschitz gap between the complete larger shoulder rim and the full nonround polar cut."""
import json,sys,time,traceback
from fractions import Fraction as F
from pathlib import Path
from flint import arb,fmpq,ctx


def A(x):
    x=F(x);return arb(fmpq(x.numerator,x.denominator))


def box(a,b):
    return A((a+b)/2)+arb(0,A((b-a)/2).upper())


def main():
    cfg=json.loads(Path(sys.argv[1]).read_text());out=Path(sys.argv[2]);out.mkdir(exist_ok=True)
    d=cfg['operator'];ctx.prec=d['precision'];start=time.perf_counter_ns()
    def save(doc):
        doc['inner_ns']=time.perf_counter_ns()-start
        tmp=out/'next.json';tmp.write_text(json.dumps(doc,allow_nan=False)+'\n');tmp.replace(out/'summary.json')
    doc=dict(status='enter',accepted=0,nodes=0,undecided=[],maximum_depth=0)
    try:
        S,h,r=[A(d[k]) for k in ('S','h','r')];cut=A(d['alpha']);zL=A('.30');zmin=zL*A('.983')
        b=A('.4137');Along=A('1.567');g=b/Along;per=arb.pi()/2
        fit=A(d['lipschitz']);gap=A(d['cosine_margin'])
        sc,cc=cut.sin(),cut.cos()
        stack=[(F(i,8),F(i+1,8),F(j,8),F(j+1,8),F('1.43'),F('1.50'),0) for i in range(8) for j in range(8)]
        max_cosine=-2.;smallest_gap=2.;difficult=None
        while stack:
            pl,ph,ul,uh,hl,hh,depth=stack.pop()
            doc['nodes']+=1;doc['maximum_depth']=max(depth,doc['maximum_depth'])
            phi=box(pl,ph)*per;u=box(ul,uh)*per;H=box(hl,hh)
            # At any smaller angle the radial lower bound for the convex hull is at least this endpoint value.
            bound=b
            pmax=A(ph)*per
            if pmax<g.acos():
                bound=b/(g*pmax.cos()+(1-g*g).sqrt()*pmax.sin())
            R0=bound.lower()
            # Cap source has an exact elementary enclosure of the incomplete elliptic integral.
            # The multiplier of h^2 sin^2 v in 1-sqrt(1-h^2 sin^2 v) belongs to [1/2,1/(1+sqrt(1-h^2))].
            sn=sc*u.cos()
            # Clamp exact sn=sin(cut)cos(u) to its proved sign and upper endpoint for roundoff near u=pi/2.
            eta=sn.asin()
            I=eta/2-(2*eta).sin()/4
            dif=1/(1+(1-h*h).sqrt())
            El=eta-h*h*I*dif;Eu=eta-h*h*I/2
            E=El.union(Eu)
            bearing=(sc*u.sin()/cc).atan()/h
            x=S*E;y=S*h*eta.cos()*bearing.sin();z=H-S*h+S*h*eta.cos()*bearing.cos()
            length=(x*x+y*y+z*z).sqrt()
            # beta_L<=atan(.30/R0)<beta_R, so the upper dot occurs at beta_L,max.
            dot=((x*phi.cos()+y*phi.sin())*R0+z*zL)/(length*(R0*R0+zL*zL).sqrt())
            yl=(r/(R0*R0+zmin*zmin).sqrt()).asin();yr=(r/length).asin()
            w0=(yr-A('.20'))/fit;w1=(yl-yr)/fit
            g0=w0.cos()-dot;g1=w1.cos()-dot
            if g0>gap and g1>gap and abs(w0)<arb.pi() and abs(w1)<arb.pi():
                doc['accepted']+=1
                lb=min(float(g0.lower()),float(g1.lower()))
                if lb<smallest_gap:smallest_gap=lb;difficult=[str(q) for q in (pl,ph,ul,uh,hl,hh)]
                max_cosine=max(max_cosine,float(dot.upper()));continue
            if depth>=d['max_depth']:
                doc['undecided'].append(dict(box=[str(x) for x in (pl,ph,ul,uh,hl,hh)],first=str(g0),second=str(g1)))
                if len(doc['undecided'])>=8:break
                continue
            widths=[ph-pl,uh-ul,(hh-hl)*F(2)]
            k=widths.index(max(widths));raw=[pl,ph,ul,uh,hl,hh];a,b0=raw[2*k:2*k+2];mid=(a+b0)/2
            for l,v in [(a,mid),(mid,b0)]:
                boxv=raw.copy();boxv[2*k:2*k+2]=[l,v];stack.append((*boxv,depth+1))
        doc.update(status='complete',certified=not doc['undecided'] and not stack,lipschitz_candidate=d['lipschitz'],
            exact_cosine_margin=d['cosine_margin'],smallest_returned_cosine_gap=smallest_gap,largest_dot_upper=max_cosine,
            smallest_leaf=difficult,pending_boxes=len(stack),scope='All true physical rim labels, the fixed complete cap of opening .72 and every H in [1.43,1.50]. The angular body and both same-side traces are controlled by the independent convex-gauge theorem. This is not a global curvature bound or a certificate for a previously computed height graph.')
        save(doc);print('TRUE_MAXIMUM_CUT_HEMISPHERE_SUPPORT_GAP',json.dumps(doc),flush=True)
    except BaseException as exc:doc.update(status='partial',error=repr(exc),trace=traceback.format_exc());save(doc);raise

if __name__=='__main__':main()
