"""Directed positions through the next six physical stages of the original spindle."""
from fractions import Fraction
from pathlib import Path
import json
import math
import sys
import time

import numpy as np
from flint import arb,ctx
from scipy.special import ellipeinc
from scipy.optimize import brentq
import r940_propagate_sixteen_directed_spindle_points_through_the_true_elliptic_cap_motion_and_the_first_three_physical_spatial_stages as pre

ex=pre.exact
def vec(a):return list(map(ex,a))
def dot(a,b):return sum((x*y for x,y in zip(a,b,strict=True)),ex(0))
def add(a,b):return [x+y for x,y in zip(a,b,strict=True)]
def sub(a,b):return [x-y for x,y in zip(a,b,strict=True)]
def scale(k,a):return [k*x for x in a]
def pos(x):return x if x>=0 else (ex(0) if x<=0 else pre.hull(ex(0),x.upper()))
def norm(x):return pos(sum((a**2 for a in x),ex(0))).sqrt()
def step(x,lo,hi):
    if not hi>lo:raise ArithmeticError('Degenerate cutoff interval')
    return pre.ease(pre.clamp((x-lo)/(hi-lo),ex(0),ex(1)))
def period_time(a,b,t):return step(t,ex(a),ex(b))
def linear_combine(weights,C):
    return [sum((w*ex(v) for w,v in zip(weights,c,strict=True)),ex(0)) for c in np.asarray(C).T]
def time_four(t):
    u=Fraction(float(t));s=u**3*(10+u*(-15+6*u));i=min(3,int(4*s));a=pre.ease(ex(4*s-i))
    w=[ex(0)]*5;w[i]=1-a;w[i+1]=a;return w
def recorded(stage,s,weights):
    c=linear_combine(weights,stage.C);q=pre.timespline(stage.time,s);return add(c,scale(q,vec(stage.v)))


def scalar_field(X,stage,s):
    op=stage.op;grid=op['z_grid'];z=X[2]
    if z<=ex(grid[0]) or z>=ex(grid[-1]):return X
    n=len(grid)-2;eye=np.eye(n)
    j=[pre.primitive(grid,zr,z) for zr in eye]
    m=[pre.primitive(grid,zr,ex(grid[-1])) for zr in eye]
    t=sum(j)/sum(m);w=[a-t*b for a,b in zip(j,m,strict=True)][:-1]
    def soft(x,centers,sigma):
        c=vec(centers);v=[((x*i-i*i/2)/ex(sigma)**2).exp() for i in c];d=sum(v)
        return [a/d for a in v]
    wx=soft(X[0],op['x_centers'],op['wx']);wy=soft(X[1],op['y_centers'],op['wy'])
    c=recorded(stage,s,[s,4*s*(1-s)])
    return add(X,scale(dot(c,[v*a*b for v in w for a in wx for b in wy]),vec(stage.e)))


def patches(X,definition,c,gate=None):
    out=list(X);active=0
    for k,(C,r,e,u,v) in enumerate(zip(*definition,strict=True)):
        co=list(c[6*k:6*k+6])
        if len(co)!=6:raise ValueError('Missing patch coefficients')
        if all(a==0 for a in co):continue
        y=scale(1/ex(r),sub(X,vec(C)));q=pos(1-dot(y,y))
        if q==0:continue
        active+=1
        a=dot(y,vec(u));b=dot(y,vec(v))
        f=ex(r)*q**5*dot(co,[ex(1),a,b,a*a/2,a*b,b*b/2])
        if gate is not None:f*=gate()
        out=add(out,scale(f,vec(e)))
    return out,active


def rotate(X,i,v):
    if v==0:return list(X)
    a=(i+1)%3;b=(i+2)%3;y=list(X);sn=v.sin();dc=-2*(v/2).sin()**2
    y[a]=X[a]+dc*X[a]-sn*X[b];y[b]=X[b]+sn*X[a]+dc*X[b]
    return y


class Pose:
    def __init__(self,chain,t,s):
        v=chain[28];b=chain[29];p=chain[30];stage=chain[24]
        q=pre.timespline(v.time,s)
        c=linear_combine([s,4*s*(1-s)],v.controls)[v.nphys:]
        rates=[(a+q).exp()-1 for a in c]
        mass=[pre.hull(pre.primitive(v.speed_grid,row,ex(v.speed_grid[-1])),ex(m)) for row,m in zip(np.eye(len(c)),v.masses,strict=True)]
        Z=ex(p.motion.H)+s*ex(p.parameters['lift'])+pre.timespline(b.spline,s)+dot(mass,rates)
        co=linear_combine(time_four(t),stage.controls)
        self.shift=np.asarray(co[:2*len(stage.height)],dtype=object).reshape(-1,2).tolist()
        self.angles=np.asarray(co[2*len(stage.height):],dtype=object).reshape(-1,3).tolist()
        self.height=stage.height;self.radii=stage.radii
        self.pole=[sum(q[0] for q in self.shift),sum(q[1] for q in self.shift),Z]
        self.S=ex(p.motion.cap.S);self.h=(1-s)*ex(p.motion.h0)+s*ex(p.parameters['h'])
        yaw=ex(p.motion.cap.yaw)+s*ex(p.parameters['yaw'])
        self.axis=[yaw.cos(),yaw.sin(),ex(0)];self.beta=vec([0,0,1])
        for i in range(3):
            a=sum(v[i] for v in self.angles);self.axis=rotate(self.axis,i,a);self.beta=rotate(self.beta,i,a)
        self.center=sub(self.pole,scale(self.S*self.h,self.beta))

    def apply(self,X):
        u=list(X)
        for c,(lo,hi) in zip(self.shift,self.height,strict=True):
            g=step(X[2],ex(lo),ex(hi));u[0]+=g*c[0];u[1]+=g*c[1]
        d=sub(u,self.pole);r=norm(d);ang=vec([0,0,0])
        for c,(lo,hi) in zip(self.angles,self.radii,strict=True):ang=add(ang,scale(1-step(r,ex(lo),ex(hi)),c))
        # Add the three incremental displacements to avoid subtracting the pole twice in interval arithmetic.
        for i,a in enumerate(ang):
            if a==0:continue
            j=(i+1)%3;k=(i+2)%3;dc=-2*(a/2).sin()**2;sn=a.sin()
            y=dc*d[j]-sn*d[k];z=sn*d[j]+dc*d[k]
            u[j]+=y;u[k]+=z;d[j]+=y;d[k]+=z
        return u

    def implicit(self,X,op):
        width=ex(float(op['external_width']));r=self.S*ex(.732)
        q=step(norm(sub(X,self.pole)),r,r+width)
        if q==1:return q
        span=sub(X,self.center);s=dot(span,self.axis);target=s/self.S
        y=float(target.mid());h=float(self.h.mid())
        bound=abs(y)/math.sqrt(1-h*h)+1
        v=ex(brentq(lambda v:ellipeinc(v,h*h)-y,-bound,bound,xtol=2.e-15))
        rad=abs(pre.elliptic(v,self.h)-target)/(1-self.h*self.h).sqrt()
        eta=v+arb(0,rad.upper());b=self.S*self.h*eta.cos()
        soft=ex(float(op['soft_radius']));perp=sub(span,scale(s,self.axis))
        d=(soft**2+dot(perp,perp)).sqrt()-(soft**2+b**2).sqrt()
        return (1-q)*d/(ex(float(op['delta']))**2+d**2).sqrt()+q

    def ceiling(self,op):
        a=ex(.732)
        return self.pole[2]-self.S*(1-a.cos())/self.h-self.S*a*(dot(self.beta[:2],self.beta[:2])+ex(float(op['smoothing']))**2).sqrt()-ex(.016)


def horizontal(X,c,angle,op,lo,hi,stretch=False):
    e=[angle.cos(),angle.sin(),ex(0)];n=[-e[1],e[0],ex(0)]
    y=pre.clamp((X[2]-lo)/(hi-lo),ex(0),ex(1));w=[ex(1)]
    for i in range(1,int(op['modes'])+1):
        a=i*ex(float(op['frequency']))*dot(X,n);w.extend([a.cos(),a.sin()])
    v=np.asarray(c if stretch else c[:-1],dtype=object).reshape(-1,len(w))
    amp=pre.compact(op['knots'],[dot(row,w) for row in v],y)
    if stretch:amp=dot(X,e)*(amp.exp()-1)
    else:amp+=c[-1]*pre.ease(y)
    return add(X,scale(amp,e))


def inverse_k(v):
    def bracket(t):
        lo=Fraction(0);hi=Fraction(1)
        for _ in range(110):
            m=(lo+hi)/2;value=ex((1-m)**-2-m**-2)
            if value<t:lo=m
            elif value>t:hi=m
            else:
                # k' >=32: the residual alone yields a rigorous interval.
                delta=abs(value-t)/32
                return ex(m)+arb(0,delta.upper())
        return pre.hull(ex(lo),ex(hi))
    return pre.hull(bracket(v.lower()),bracket(v.upper()))


def vertical(X,c,op,lo,hi):
    if X[2]<=lo or X[2]>=hi:return X
    args=[dot(X[:2],vec(row)) for row in op['vertical_frequencies']]
    a=dot(c,[ex(1)]+[v.cos() for v in args]+[v.sin() for v in args]);L=hi-lo
    if a==0:return X
    y=(X[2]-lo)/L
    if y>0 and y<1:
        v=inverse_k((1-y)**-2-y**-2+a)
        # Divided difference of k(v)-k(y) gives the change without cancellation.
        change=a/((2-y-v)/((1-y)*(1-v))**2+(y+v)/(y*v)**2)
    else:
        # The actual identity extension at and outside an endpoint is included.
        change=arb(0,(abs(a)/32).upper())
    return [X[0],X[1],X[2]+L*change]


def conditional(X,stage,pose,t):
    count=0
    for kind,f in stage.groups:
        a=period_time(*f['time_activation'],t)
        if a==0:continue
        hi=pose.ceiling(f);lo=ex(float(f['lower']))
        if not hi>lo:raise ArithmeticError('Invalid working height')
        if kind=='shift':
            for th,row in zip(f['angles'],f['coeff'],strict=True):
                X=horizontal(X,scale(a,vec(row)),ex(th),f,lo,hi);count+=1
            continue
        if kind!='conditional':raise ValueError('Unexpected physical map')
        if f['coeff'].size:
            n=(len(f['knots'])-2)*(2*int(f['modes'])+1)
            nv=1+2*len(f['vertical_frequencies'])
            c=scale(a,vec(f['coeff']));th=ex(float(f['angle']))
            if len(c)!=2*n+2*nv:raise ValueError('Conditional field dimensions disagree')
            X=horizontal(X,c[:n],th,f,lo,hi,True)
            th90=pre.hull(th+arb.pi()/2,ex(float(f['angle'])+np.pi/2))
            X=horizontal(X,c[n:2*n],th90,f,lo,hi,True)
            X=vertical(X,c[2*n:2*n+nv],f,lo,hi)
            X=vertical(X,c[2*n+nv:],f,lo+ex(.12)*(hi-lo),lo+ex(.69)*(hi-lo))
            count+=4
        y=pre.clamp((X[2]-lo)/(hi-lo),ex(0),ex(1));rate=(64*(y*(1-y))**3*a*ex(float(f['area_correction']))).exp()
        X=[rate*X[0],rate*X[1],X[2]];count+=2
    return X,count


def inactive(stage,i,t):
    if i in (20,21):
        rows=stage.groups if i==20 else stage.steps
        return all(t<=ex(json.loads(str(r['op_json'].item()))['time_activation'][0]) for r in rows)
    if i==19:
        return all(t<=ex(float(r['left'])) or t>=ex(float(r['right'])) for r in stage.definitions)
    return False


def main(cfg,src,out):
    start=time.perf_counter();ctx.prec=160
    pc=json.loads((Path(__file__).resolve().parents[1]/cfg['physical_config']).read_text())
    M=pre.original.movie.Movie(pc,src)
    rows=json.loads((src/'true-spindle-point-enclosures-after-cap-motion-and-three-physical-stages.json').read_text())
    answers=[]
    for group in rows:
        j=group['index'];t=M.ts[j];tau=ex(t);s=pre.ease(tau)
        _,chain,_=pre.original.map_nodes(M,j)
        anc=json.loads((src/f'upstream-position-obstruction-ancestry-and-material-chart-definitions-{j}.json').read_text())
        if t!=group['time'] or anc['tracked_parent_modules']!=[type(o).__module__ for o in chain]:
            raise ArithmeticError('The inherited points or original spatial hierarchy changed')
        model=Pose(chain,t,s)
        level=list(range(27,21,-1))
        for k in (21,20,19):
            if not inactive(chain[k],k,tau):break
            level.append(k)
        with np.load(src/f'actual-upstream-source-charts-and-physical-jets-of-excluded-point-sets-{j}.npz') as f:
            test={k:f[f'level_{k}_X'] for k in level}
        co26=recorded(chain[26],s,[s,4*s*(1-s)])
        co25=recorded(chain[25],s,time_four(t)[1:])
        gates=[]
        for mid,width in chain[25].period:
            gates.append(ex(1) if width>=2 else pos(1-((s-ex(mid))/ex(width))**2)**4)
        co25=[c*gates[k//6] for k,c in enumerate(co25)]
        pts=[];counts=[]
        for pt in group['points_by_original_material_seed']:
            base=pt['boxes'][-1];idx=pt['id']
            X=[pre.hull(ex(float.fromhex(a)),ex(float.fromhex(b))) for a,b in zip(base['lower'],base['upper'],strict=True)]
            boxes=[]
            def save(k):
                a=pre.record(X,test[k][idx]);a['level']=k;boxes.append(a)
            X=scalar_field(X,chain[27],s);save(27)
            X,c26=patches(X,chain[26].definition,co26);save(26)
            X,c25=patches(X,chain[25].regions,co25);save(25)
            X=model.apply(X);save(24)
            n23=0
            for f in chain[23].fields:
                w=period_time(*f['time_activation'],tau)
                if w==0:continue
                region=tuple(f[k] for k in ('centers','radii','axes','first','second'))
                X,count=patches(X,region,scale(w,vec(f['controls'])),lambda:model.implicit(X,f))
                n23+=count
            save(23)
            X,n22=conditional(X,chain[22],model,tau);save(22)
            for k in level[6:]:save(k)
            pts.append(dict(id=idx,boxes=boxes));counts.append([c26,c25,n23,n22])
        d=dict(index=j,time=t,levels=level,substeps=counts,points_by_original_material_seed=pts,
               max_error=[max(p['boxes'][i]['error_upper_display'] for p in pts) for i in range(len(level))])
        answers.append(d)
        (out/'directed-spindle-coordinate-enclosures-after-the-original-angular-pose-and-conditional-fields.json').write_text(json.dumps(answers,allow_nan=False))
        print('REGISTERED_DIRECTED_ANGULAR_POSE',json.dumps({k:v for k,v in d.items() if k!='points_by_original_material_seed'},allow_nan=False),flush=True)
    (out/'summary.json').write_text(json.dumps(dict(anchors=[{k:v for k,v in d.items() if k!='points_by_original_material_seed'} for d in answers],seconds=time.perf_counter()-start),allow_nan=False))


if __name__=='__main__':main(json.loads(Path(sys.argv[1]).read_text()),Path(sys.argv[2]),Path(sys.argv[3]))
