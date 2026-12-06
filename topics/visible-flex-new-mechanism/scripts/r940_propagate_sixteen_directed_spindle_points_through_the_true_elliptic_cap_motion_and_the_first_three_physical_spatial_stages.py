"""Directed C0 transfer of sixteen genuine pre-motion surface points through their first physical stages."""
from fractions import Fraction
from pathlib import Path
import json
import math
import sys
import time
import numpy as np
from flint import arb,ctx
from scipy.optimize import brentq
from scipy.special import ellipeinc
import r940_identify_and_contract_the_original_spindle_primitives_that_move_a_certified_set_of_rolling_witness_points as original


def exact(x):
    if isinstance(x,arb):return x
    v=Fraction(float(x)) if isinstance(x,(float,np.floating)) else Fraction(x)
    return arb(v.numerator)/v.denominator


def hull(a,b):
    return a.union(b)


def clamp(x,a,b):
    if x<=a:return a
    if x>=b:return b
    if x>=a and x<=b:return x
    m=(x+a+abs(x-a))/2
    return (m+b-abs(m-b))/2


def output_box(X):
    lower=[math.nextafter(float(x.lower()),-math.inf) for x in X]
    upper=[math.nextafter(float(x.upper()),math.inf) for x in X]
    return lower,upper


def record(X,measured):
    lo,hi=output_box(X)
    err=sum(max(abs(Fraction(l)-Fraction(float(m))),abs(Fraction(h)-Fraction(float(m))))**2
            for l,h,m in zip(lo,hi,measured,strict=True))
    return dict(lower=[v.hex() for v in lo],upper=[v.hex() for v in hi],error_squared_rational=str(err),
                error_upper_display=math.nextafter(math.sqrt(float(err)),math.inf),
                width_upper_display=max(math.nextafter(h-l,math.inf) for l,h in zip(lo,hi)))


def elliptic(x,h,n=512):
    """Composite Simpson enclosure with a uniform analytic fourth-derivative bound."""
    if not abs(h)<exact(.949) or not abs(x)<2:raise ValueError('Unexpected elliptic argument')
    def integrand(y):return (1-(h*y.sin())**2).sqrt()
    value=integrand(exact(0))+integrand(x)
    for i in range(1,n):
        value+=(4 if i%2 else 2)*integrand(x*i/n)
    # 1-h^2 sin^2 >= .099, hence the chain rule gives |(sqrt(q))''''| < 7000.
    radius=7000*abs(x)**5/(180*n**4)
    return x*value/(3*n)+arb(0,radius.upper())


def saturate(x,flat,maximum):
    if abs(x)<=flat:return x
    if not(x>0 or x<0):raise ArithmeticError('Undecided sign at a nonzero saturation boundary')
    sign=-1 if x<0 else 1
    y=abs(x);L=2*(maximum-flat)
    if not L>0:raise ArithmeticError('Saturation margin vanished')
    z=clamp((y-flat)/L,exact(0),exact(1))
    v=flat+L*(z+z**4*(-exact(5)/2+z*(3-z)))
    if not y>=flat:v=hull(v,y)
    return sign*v


def gate(z,lo,hi):
    t=clamp((z-lo)/(hi-lo),exact(0),exact(1))
    return t**4*(35+t*(-84+t*(70-20*t)))


def ease(t):
    return t**3*(10+t*(-15+6*t))


class Polar:
    def __init__(self,model,parameters,t):
        m=model.cap;self.m=m;self.motion=model
        self.S=exact(m.S);self.h0=exact(m.h0)
        self.a=ease(exact(t))
        self.h=self.h0+self.a*(exact(parameters['h'])-self.h0)
        self.turn=self.a*exact(parameters['yaw']);self.lift=self.a*exact(parameters['lift'])
        # Cover the analytic threshold as well as the finite threshold stored in the restored class.
        o=hull(exact(m.alpha)+exact(.009),exact(m.open))
        vl=(1/exact(m.high)).asin() if m.high>1 else arb.pi()/2
        vm=hull((o+vl)/2,exact(m.vmax))
        t0=o/self.h0;tl=arb.pi()*exact(m.low)/(2*self.h0)
        if tl>arb.pi()/2:tl=arb.pi()/2
        self.xflat=hull(self.S*elliptic(o,self.h0),exact(m.xflat))
        self.xmax=hull(self.S*elliptic(vm,self.h0),exact(m.xmax))
        self.yflat=hull(t0.sin(),exact(m.yflat))
        self.ymax=hull(((t0+tl)/2).sin(),exact(m.ymax))
        self.cs=exact(m.yaw).cos();self.sn=exact(m.yaw).sin()

    def read(self,X):
        x,y,z=X
        m=self.m
        if z<=exact(m.lo) and z<=exact(self.motion.lo):return list(X)
        a,b=self.cs,self.sn
        u=a*x+b*y;v=-b*x+a*y
        target=saturate(u,self.xflat,self.xmax)/self.S
        h0=float(self.h0.mid())
        guess=brentq(lambda q:ellipeinc(q,h0**2)-float(target.mid()),-1.57,1.57,xtol=2e-15)
        center=exact(guess)
        radius=abs(elliptic(center,self.h0)-target)/(1-self.h0**2).sqrt()
        eta=center+arb(0,radius.upper())
        cs=eta.cos()
        theta=saturate(v/(self.S*self.h0*cs),self.yflat,self.ymax).asin()
        scaled=theta*self.h0/self.h
        dx=self.S*(elliptic(eta,self.h)-elliptic(eta,self.h0))
        dy=self.S*cs*(self.h*scaled.sin()-self.h0*theta.sin())
        dz=self.S*(cs*(self.h*scaled.cos()-self.h0*theta.cos())-(self.h-self.h0))
        Z=z+gate(z,exact(m.lo),exact(m.hi))*dz
        g=gate(Z,exact(m.lo),exact(m.hi))
        u=u+g*dx;v=v+g*dy
        x=a*u-b*v;y=b*u+a*v
        weight=gate(Z,exact(self.motion.lo),exact(self.motion.hi))
        angle=self.turn*weight
        return [angle.cos()*x-angle.sin()*y,angle.sin()*x+angle.cos()*y,Z+self.lift*weight]


def spline(t,c,k,x):
    """de Boor on all active polynomial spans, including repeated endpoint knots."""
    t=list(map(exact,t));c=list(map(exact,c))
    if len(t)!=len(c)+k+1:raise ValueError(('Incompatible spline data',len(t),len(c),k))
    results=[]
    for i in range(k,len(c)):
        if not t[i]<t[i+1] or x<t[i] or x>t[i+1]:continue
        d=c[i-k:i+1].copy()
        for r in range(1,k+1):
            for j in range(k,r-1,-1):
                left=t[i-k+j];right=t[i+1+j-r]
                if not right>left:raise ArithmeticError('An invalid active spline span was selected')
                w=(x-left)/(right-left)
                d[j]=(1-w)*d[j-1]+w*d[j]
        results.append(d[k])
    if not results:raise ArithmeticError('No spline span contains the requested station')
    z=results[0]
    for a in results[1:]:z=hull(z,a)
    return z


def timespline(s,x):
    return spline(s.t,s.c[:len(s.t)-s.k-1],s.k,x)


def padded(grid,co):
    knots=[grid[0]]*5+list(grid)+[grid[-1]]*5
    return knots,[exact(0)]*3+list(co)+[exact(0)]*3


def compact(grid,co,x):
    lo,hi=exact(grid[0]),exact(grid[-1])
    if x<=lo or x>=hi:return exact(0)
    k,c=padded(grid,co);v=spline(k,c,5,x)
    return v if x>lo and x<hi else hull(v,exact(0))


def primitive(grid,co,x):
    k,c=padded(grid,co);t=list(map(exact,k));b=[exact(0)]
    for i,v in enumerate(c):b.append(b[-1]+exact(v)*(t[i+6]-t[i])/6)
    return spline([t[0]]+t+[t[-1]],b,6,clamp(x,t[0],t[-1]))


def first_horizontal(X,stage,t):
    if stage.stage=='source':return X
    if stage.stage!='horizontal':raise ValueError('The restored physical stage uses different coordinates')
    x,y,z=X;a=ease(exact(t))
    C=[[a*compact(stage.knots,stage.C[:,i,j],z) for j in range(2)] for i in range(2)]
    return [x+C[0][0]*x+C[0][1]*y,y+C[1][0]*x+C[1][1]*y,z]


def balanced(X,stage,t):
    x,y,z=X;a=timespline(stage.spline,ease(exact(t)))
    return [x,y,z+a*gate(z,exact(stage.lo),exact(stage.hi))]


def positive_and_shears(X,stage,t):
    x,y,z=X;a=ease(exact(t));b=4*a*(1-a)
    param=[a*exact(v)+b*exact(w) for v,w in zip(stage.controls[0],stage.controls[1],strict=True)]
    fields=np.array(param[:stage.nphys],dtype=object).reshape(stage.shape)
    def tensor(C,h):
        return compact(stage.z_grid,[compact(stage.horizontal_grid,row,h) for row in C],z)
    x=x+tensor(fields[0],y)
    y=y+tensor(fields[1],x)
    const=timespline(stage.time,a)
    co=[(v+const).exp()-1 for v in param[stage.nphys:]]
    return [x,y,z+primitive(stage.speed_grid,co,z)]


def main(cfg,src,out):
    tic=time.perf_counter();ctx.prec=160
    pc=json.loads((Path(__file__).resolve().parents[1]/cfg['physical_config']).read_text())
    full=original.movie.Movie(pc,src)
    table=json.loads((src/'actual-static-source-point-enclosures-for-original-spindle-obstructions.json').read_text())
    rows=[]
    for block in table:
        j=block['index'];t=full.ts[j]
        _,chain,_=original.map_nodes(full,j)
        orig=json.loads((src/f'upstream-position-obstruction-ancestry-and-material-chart-definitions-{j}.json').read_text())
        modules=[type(n).__module__ for n in chain]
        if modules!=orig['tracked_parent_modules'] or t!=orig['time']:raise ArithmeticError('The old physical stages have different identities')
        p=chain[30]
        if p.stage!='horizontal' or chain[29].parent is not p or chain[28].parent is not chain[29]:
            raise ArithmeticError('A different physical prefix has been restored')
        if not type(chain[29]).__module__.endswith('area_calibrated_height_on_the_true_continuous_horizontal_spindle_motion'):
            raise ArithmeticError('Expected the calibrated height stage')
        if not type(chain[28]).__module__.endswith('exact_vertical_curvature_intervals'):
            raise ArithmeticError('Expected the two shears with the positive height primitive')
        assert abs(float(p.motion.cap.open-p.motion.cap.alpha)-.009)<1.e-15
        polar=Polar(p.motion,p.parameters,t)
        idx=orig['source_charts'].index('parent_30.motion.eval')
        with np.load(src/f'actual-upstream-source-charts-and-physical-jets-of-excluded-point-sets-{j}.npz') as f:
            samples=[f[f'inner_{idx}_X']]+[f[f'level_{n}_X'] for n in (30,29,28)]
        result=[]
        for i,row in enumerate(block['rows']):
            if not row['enclosed']:raise ArithmeticError('A required source point has no directed enclosure')
            X=[hull(exact(float.fromhex(lo)),exact(float.fromhex(hi))) for lo,hi in zip(row['position_lower'],row['position_upper'],strict=True)]
            y=polar.read(X);z=first_horizontal(y,p,t);v=balanced(z,chain[29],t);w=positive_and_shears(v,chain[28],t)
            boxes=[record(a,b[i]) for a,b in zip((y,z,v,w),samples,strict=True)]
            result.append(dict(id=i,normal_turn=row['normal_turn'],source_z=row['z'],boxes=boxes))
        data=dict(index=j,time=t,points=len(result),stage_names=['polar_motion',modules[30],modules[29],modules[28]],
                  restore_stage=p.stage,model_parameters=p.parameters,points_by_original_material_seed=result,
                  max_error_by_stage=[max(r['boxes'][k]['error_upper_display'] for r in result) for k in range(4)])
        rows.append(data)
        (out/'true-spindle-point-enclosures-after-cap-motion-and-three-physical-stages.json').write_text(json.dumps(rows,allow_nan=False))
        print('REGISTERED_DIRECTED_MOVING_PREFIX',json.dumps({k:v for k,v in data.items() if k!='points_by_original_material_seed'},allow_nan=False),flush=True)
    (out/'summary.json').write_text(json.dumps(dict(anchors=[dict(index=r['index'],points=r['points'],max_error=r['max_error_by_stage']) for r in rows],
                                                    elapsed=time.perf_counter()-tic,precision=ctx.prec,quadrature_panels=512),allow_nan=False))


if __name__=='__main__':
    main(json.loads(Path(sys.argv[1]).read_text()),Path(sys.argv[2]),Path(sys.argv[3]))
