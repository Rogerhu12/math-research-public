"""Bound the whole initial bodies using true positive center mass, a false-free radial hull envelope and the original native shoulder."""
import argparse,hashlib,json,time
from fractions import Fraction
from pathlib import Path
import numpy as np
from flint import arb,ctx
import r939_certify_the_height_and_normal_longitude_coordinates_and_the_ball_size_of_the_original_negative_shoulder_before_its_positive_center_bridge as native

def A(n,d=1):return arb(n)/d
def polyint(p,s,t):
    return sum(c*(t**(i+1)-s**(i+1))/(i+1) for i,c in enumerate(p))
def mul(p,q):
    out=[A(0) for _ in range(len(p)+len(q)-1)]
    for i,a in enumerate(p):
        for j,b in enumerate(q):out[i+j]+=a*b
    return out

def initial():
    ctx.prec=156
    S=A(11,10);h=A(69,100);H=A(139,100);q=A(83,100);v=A(836,1000);B=S*h;O=H-B
    b=A(32,100);width=A(45,10000);tip=A(22,1000)
    g=h*v.sin();cg=(1-g*g).sqrt();a=B*v.cos();den=(h*v.cos())**2
    R=S*cg/den.sqrt();d1=S*(h*h-1)/den**A(3,2);d2=-3*S*(h*h-1)*cg/den**A(5,2)
    smooth=[0,0,0,10,-15,6]
    term=mul([R-b,-d1*width,d2*width**2/2],[1,0,0,-10,15,-6])
    hardmass=width*polyint(term,A(0),A(1));ex=(a-b*cg-hardmass)/(3*tip/4)
    def xbound(v):
        s2=v/2-(2*v).sin()/4
        s4=3*v/8-(2*v).sin()/4+(4*v).sin()/32
        return S*(v-h*h*s2/2-h**4*s4/8)
    x=xbound(v)-b*g;ac=a-b*cg
    bound=A(0);axbound=A(0)
    def record(x,a):
        nonlocal bound,axbound
        bound=max(bound,(x*x+(O+a)**2).sqrt().upper())
        axbound=max(axbound,(x*x+a*a).sqrt().upper())
    for i in range(768):
        aa=xbound(v*A(i+1,768));ac0=B*(v*A(i,768)).cos()
        record(aa,ac0)
    orig=bound;orig_axis=axbound;bound=A(0);axbound=A(0)
    for lo,hi,coeff in ((cg,cg-width,term),(tip,tip/2,[ex*c for c in smooth]),(tip/2,A(0),[ex])):
        for j in range(192):
            s=A(j,192);t=A(j+1,192);c=lo+(hi-lo)*s
            m=(lo-hi)*polyint(coeff,s,t)
            if not m>0:raise ValueError('Positive added meridian mass could not be enclosed')
            x+=m*c/(1-c*c).sqrt()
            record(x,ac);ac-=m
    if not abs(ac)<A(1,10**30):raise ValueError('Enclosed rolling center does not reach its axial pole')
    bound=max(orig,(bound+b).upper());axbound=max(orig_axis,(axbound+b).upper())
    return bound,axbound,dict(original_spindle_radius=float(orig),closed_receiver_radius=float(bound),radius_about_spindle_axis_origin=float(axbound),
                                center_mass_quadrature_subcells=576,original_source_latitude_subcells=768)

def capped_stop(z,edge,width,high=False):
    x=(edge-z if high else z-edge)/width
    # Monotone stop derivative = 1-smoothstep; bound the hull by its two endpoints.
    def at(v):
        if v<=0:return A(0)
        if v>=1:return width/2
        return width*(v-v**4*(A(5,2)-3*v+v*v))
    low=at(x.lower());high0=at(x.upper());y=low.union(high0)
    return edge-y if high else edge+y

def shapes(M0,M1,Mmid):
    SS=A(11,10);h=A(69,100);H=A(139,100);O=H-SS*h
    lo=A(11,100);hi=O+SS*h*(A(83,100)/h).cos()-A(32,1000)
    rows=[]
    for lsize,rsize,ease in ((A(74,1000),A(145,1000),A(0)),(A(116,1000),A(22,100),A(66,100)),(A(88,1000),A(28,100),A(1))):
        rsize=min(rsize,(A(85,100)*(hi-O)).lower())
        worst=A(0);maximum_left=A(0)
        for j in range(2048):
            z=lo+(hi-lo)*(A(j,2048).union(A(j+1,2048)))
            l=capped_stop(z,lo,lsize);u=capped_stop(z,hi,rsize,True)
            if not u>l or not u>O:raise ValueError('Stopped source heights escaped their actual physical domains')
            x=(z-l)/(u-l);w=x+ease*(x**3*(10-15*x+6*x*x)-x)
            # All donor points satisfy these two scalar radial envelopes. Their physical horizontal coordinates are convexly mixed.
            rL=(M0**2-l*l).sqrt();rU=(Mmid**2-(u-O)**2).sqrt()
            rh=rL+w*(rU-rL)
            bb=(rh*rh+z*z).sqrt().upper();worst=max(worst,bb)
            maximum_left=max(maximum_left,l.upper())
        sphere=max(M0,M1,worst);rows.append(dict(maximum_stopped_native_height=float(maximum_left),
            free_radius_upper=float(worst),whole_radius_upper=float(sphere),whole_diameter_upper=float((2*sphere).upper())))
    return rows

def main():
    ap=argparse.ArgumentParser()
    for n in ('config','input','out'):ap.add_argument('--'+n,type=Path,required=True)
    arg=ap.parse_args();cfg=json.loads(arg.config.read_bytes());arg.out.mkdir(exist_ok=True);start=time.perf_counter_ns()
    doc=dict(status='begin')
    def write():
        doc['elapsed_ns']=time.perf_counter_ns()-start
        (arg.out/'summary.json').write_text(json.dumps(doc,allow_nan=False)+'\n')
    try:
        M,ax,geom=initial();doc['receiver']=geom;doc['joins']=shapes(A(1427238,1000000),M,ax);write()
        info=cfg['native']['definition'];path=arg.input/'native'/info['name'];bb=path.read_bytes()
        if len(bb)!=info['bytes'] or hashlib.sha256(bb).hexdigest()!=info['sha256']:raise ValueError('True original native definition mismatches')
        with np.load(path,allow_pickle=False) as f:definition=dict(f)
        def remain(report):doc['original_physical_chart']=report;write()
        outcome=native.run(definition,cfg['true_center_chart'],remain)
        doc.update(status='complete',original_physical_chart=outcome,definition=info,scope='The entire exact closed joins use the proved true physical shoulder through height .170, the rounded receiver and nonnegative radial-height interpolation. The independent finite material/curvature arrays remain numerical.');write()
    except BaseException as exc:doc.update(status='partial',issue=repr(exc));write();raise
if __name__=='__main__':main()
