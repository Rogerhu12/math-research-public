"""Certify one spherical star-filling gap for every azimuthal rotation of the complete positive polar donor."""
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
        per=arb.pi()/2
        # h'_waist solves y''+y=R rho' >=0 with zero Dirichlet data on a quarter.
        # Its minimum waist support is the short-axis radius. The short axial displacement across the
        # shoulder is rho_star*(p(.30)-R); the preceding directed computation bounds its terminal position.
        b=A('.4395');short=A('.4670297');growth=A('10.546')*A('1.17')*((A('.22')*zL).cosh()-1)
        if not short-growth>b:raise ArithmeticError('Minimum horizontal support unavailable')
        R0=b
        if not A('.999')*R0>zL*S*cut:raise ArithmeticError('The polar elevations must exceed every shoulder elevation')
        yl=(r/(R0*R0+zmin*zmin).sqrt()).asin()
        fit=A(d['lipschitz']);gap=A(d['cosine_margin'])
        sc,cc=cut.sin(),cut.cos()
        stack=[(F(i,16),F(i+1,16),F('1.43'),F('1.50'),0) for i in range(16)]
        max_cosine=-2.;smallest_gap=2.;difficult=None
        while stack:
            ul,uh,hl,hh,depth=stack.pop()
            doc['nodes']+=1;doc['maximum_depth']=max(depth,doc['maximum_depth'])
            u=box(ul,uh)*per;H=box(hl,hh)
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
            dot=((x*x+y*y).sqrt()*R0+z*zL)/(length*(R0*R0+zL*zL).sqrt())
            yr=(r/length).asin()
            w0=(yr-A('.20'))/fit;w1=(yl-yr)/fit
            g0=w0.cos()-dot;g1=w1.cos()-dot
            if g0>gap and g1>gap and abs(w0)<arb.pi() and abs(w1)<arb.pi():
                doc['accepted']+=1
                lb=min(float(g0.lower()),float(g1.lower()))
                if lb<smallest_gap:smallest_gap=lb;difficult=[str(q) for q in (ul,uh,hl,hh)]
                max_cosine=max(max_cosine,float(dot.upper()));continue
            if depth>=d['max_depth']:
                doc['undecided'].append(dict(box=[str(x) for x in (ul,uh,hl,hh)],first=str(g0),second=str(g1)))
                if len(doc['undecided'])>=8:break
                continue
            widths=[uh-ul,(hh-hl)*F(2)]
            k=widths.index(max(widths));raw=[ul,uh,hl,hh];a,b0=raw[2*k:2*k+2];mid=(a+b0)/2
            for l,v in [(a,mid),(mid,b0)]:
                boxv=raw.copy();boxv[2*k:2*k+2]=[l,v];stack.append((*boxv,depth+1))
        doc.update(status='complete',certified=not doc['undecided'] and not stack,lipschitz_candidate=d['lipschitz'],
            exact_cosine_margin=d['cosine_margin'],smallest_returned_cosine_gap=smallest_gap,largest_dot_upper=max_cosine,
            smallest_leaf=difficult,pending_boxes=len(stack),scope='All true physical rim labels, every azimuthal rotation of the actual polar cap, the fixed complete cut .72 and each H in [1.43,1.50]. The angular body and both same-side traces are controlled by the independent convex-gauge theorem. This is not a global curvature bound or a certificate for a previously computed height graph.')
        save(doc);print('EVERY_REAL_POLAR_YAW_STAR_GAP',json.dumps(doc),flush=True)
    except BaseException as exc:doc.update(status='partial',error=repr(exc),trace=traceback.format_exc());save(doc);raise

if __name__=='__main__':main()
