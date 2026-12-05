"""Audit two material endpoints and measure an exact periodic ruled band and its closed returns."""
import json
import sys
import time
from fractions import Fraction
from pathlib import Path

import numpy as np
from flint import arb, ctx
from scipy.integrate import cumulative_simpson, quad
from scipy.interpolate import PchipInterpolator
from scipy.optimize import brentq


def exact(value):
    fraction = Fraction(str(value))
    return arb(fraction.numerator) / fraction.denominator


def dot(a, b):
    return sum(x*y for x, y in zip(a, b))


def norm(a):
    return sum(x**2 for x in a).sqrt()


def cross(a, b):
    return [a[1]*b[2]-a[2]*b[1], a[2]*b[0]-a[0]*b[2], a[0]*b[1]-a[1]*b[0]]


def directors(par, scale, x):
    A, B, c, e, f, g = par
    horizontal = [A, A*c, A*e, 0]
    vertical = [-B*(3*c+5*e*f), B, B*f, B*g]
    xy = [[arb(0), arb(0)] for _ in range(4)]
    for k, u, v in zip((1, 3, 5, 7), horizontal, vertical):
        si, co = (k*x).sin(), (k*x).cos()
        for row, (d, z) in enumerate(zip((co,-si,-co,si),(si,co,-si,-co))):
            xy[row][0] += scale*u*k**row*d
            xy[row][1] += scale*v*k**row*z
    d, p, h, j = xy
    rad = 1-dot(d,d)
    if not rad > 0:
        raise ValueError('the spherical director left its upper chart')
    d.append(rad.sqrt())
    p.append(-dot(d[:2],p)/d[2])
    h.append(-(dot(p,p)+dot(d[:2],h))/d[2])
    j.append(-(3*dot(p,h)+dot(d[:2],j))/d[2])
    return d,p,h,j


def speed_and_primitive(par, scale, x):
    d,p,h,j = directors(par,scale,x)
    speed = norm(p)
    dd_speed = (dot(h,h)+dot(p,j))/speed - dot(p,h)**2/speed**3
    velocity = cross(d,p)
    dd_velocity = [a+b for a,b in zip(cross(p,h),cross(d,j))]
    return speed, dd_speed, velocity, dd_velocity, d, p, h


def envelope(err):
    return arb(0).union(abs(err).upper()).union(-abs(err).upper())


def exact_end(par, cfg):
    par=list(map(exact,par))
    n=cfg['end_bins']
    step=2*arb.pi()/n
    target=exact(cfg['period'])
    w=exact(cfg['half_width'])
    def length(lam):
        mid=arb(0); rem=arb(0)
        for i in range(n):
            x=step*(i+arb(1)/2)
            mid+=speed_and_primitive(par,lam,x)[0]
            rem+=abs(speed_and_primitive(par,lam,(step*i).union(step*(i+1)))[1]).upper()
        return step*mid+envelope(step**3*rem/24)
    # The exact normalizing root is monotone in the common horizontal scale.
    # Isolate it before computing any material coordinates or diameters.
    lo=hi=None
    for radius in ('0.00013','0.00055','0.0015','0.004'):
        lower=1-exact(radius); upper=1+exact(radius)
        L=length(lower); U=length(upper)
        if L<target and U>target:
            lo,hi=lower,upper
            break
    if lo is None:
        raise ValueError('the endpoint length root missed its directed enclosing bracket')
    scale=lo.union(hi)
    prefixes=[arb(0)]*3
    records=[]
    scalar=cfg['xy_scale']
    interp=arb(0)
    def integer_bounds(value):
        return [int((value*scalar).lower().floor().unique_fmpz()),int((value*scalar).upper().ceil().unique_fmpz())]
    for i in range(n):
        ix=(i*step).union((i+1)*step)
        d,p,h,_=directors(par,scale,ix)
        curvature=[abs(z).upper()+w*abs(y).upper() for z,y in zip(cross(d,h),h)]
        interp=max(interp,(norm(curvature)*step**2/8).upper())
        d0=directors(par,scale,i*step)[0]
        for sign in (-1,1):
            records.append([integer_bounds(g+sign*w*v) for g,v in zip(prefixes,d0)])
        _,_,vel,_,_,_,_=speed_and_primitive(par,scale,(i+arb(1)/2)*step)
        _,_,_,dv,_,_,_=speed_and_primitive(par,scale,ix)
        prefixes=[g+step*v+envelope(step**3*h/24) for g,v,h in zip(prefixes,vel,dv)]
    boxes=np.asarray(records,dtype=np.int64)
    diameter_lower=diameter_upper=0; li=lj=0
    for i in range(len(boxes)):
        a=boxes[i]
        left=np.maximum(boxes[:,:,0]-a[:,1],a[:,0]-boxes[:,:,1])
        near=np.maximum(left,0)
        far=np.maximum(abs(boxes[:,:,0]-a[:,1]),abs(boxes[:,:,1]-a[:,0]))
        if np.max(far)>1000000000:
            raise ValueError('integer square budget exceeded')
        dl=np.sum(near**2,axis=1)
        if int(dl.max())>diameter_lower:
            diameter_lower=int(dl.max()); li=i;lj=int(np.argmax(dl))
        diameter_upper=max(diameter_upper,int(np.sum(far**2,axis=1).max()))
    lower=arb(diameter_lower).sqrt()/scalar
    upper=arb(diameter_upper).sqrt()/scalar+2*interp
    return dict(scale=[str(lo),str(hi)],length_bracket=[str(L),str(U)],diameter_lower=str(lower),
                diameter_upper=str(upper),witness=[li,lj],endpoint_interpolation=str(interp),
                closure=[str(p) for p in prefixes]), boxes


def trig(params, xi):
    A,B,c,e,f,g=params
    ks=np.array([1,3,5,7])
    xw=A*np.array([1,c,e,0])
    yw=B*np.array([-3*c-5*e*f,1,f,g])
    phase=xi[:,None]*ks
    deriv=[]
    for n in range(4):
        shift=n*np.pi/2
        deriv.append(np.stack((np.cos(phase+shift)@(ks**n*xw),np.sin(phase+shift)@(ks**n*yw)),axis=1))
    d,p,h,j=deriv
    dd=lambda a,b:np.sum(a*b,axis=1)
    z=np.sqrt(1-dd(d,d))
    pz=-dd(d,p)/z
    hz=-(dd(p,p)+pz*pz+dd(d,h))/z
    jz=-(3*(dd(p,h)+pz*hz)+dd(d,j))/z
    return tuple(np.column_stack((a,b)) for a,b in zip(deriv,(z,pz,hz,jz)))


def state(raw, L, n):
    grid=np.linspace(0,2*np.pi,6145)
    def scale(s):
        w=raw.copy();w[:2]*=s
        speed=np.linalg.norm(trig(w,grid)[1],axis=1)
        return np.trapezoid(speed,grid)
    root=brentq(lambda v:scale(v)-L,.94,1.06,xtol=8e-15)
    par=raw.copy();par[:2]*=root
    d,p,_,_=trig(par,grid)
    s=cumulative_simpson(np.linalg.norm(p,axis=1),x=grid,initial=0.)
    g=cumulative_simpson(np.cross(d,p),x=grid,axis=0,initial=0.)
    v=np.arange(n)*s[-1]/n
    xi=PchipInterpolator(s,grid)(v)
    gamma=PchipInterpolator(grid,g,axis=0)(xi)
    d,p,h,j=trig(par,xi)
    speed=np.linalg.norm(p,axis=1)
    e=p/speed[:,None]
    f=np.cross(d,e)
    kg=np.einsum('ij,ij->i',np.cross(d,p),h)/speed**3
    kg_v=np.einsum('ij,ij->i',np.cross(d,p),j)/speed**4-3*kg*np.einsum('ij,ij->i',p,h)/speed**3
    return gamma,d,e,f,kg,kg_v,s[-1],root,g[-1]


def pairs(pos,normals,curvature):
    X=pos.reshape((-1,3));N=normals.reshape((-1,3))
    diameter=0.; radius=1/curvature; idx=None
    for i in range(0,len(X),80):
        delta=X[i:i+80,None,:]-X[None,:,:]
        den=2*np.abs(np.einsum('ijk,ik->ij',delta,N[i:i+80]))
        dd=np.einsum('ijk,ijk->ij',delta,delta)
        diameter=max(diameter,float(dd.max()))
        corr=np.divide(dd,den,out=np.full_like(dd,np.inf),where=den>1e-12)
        flat=np.argmin(corr); m=float(corr.flat[flat])
        if m<radius:
            radius=m;j,k=np.unravel_index(flat,corr.shape);idx=[int(i+j),int(k)]
    return dict(diameter=np.sqrt(diameter),signed_ball_radius=radius,active_pair=idx,max_curvature=curvature)


def cross_section(radius,taper,width,side,nt):
    def turn(x):
        if x<taper:return x*x/(2*taper)
        if x>1-taper:return (1-taper)-(1-x)**2/(2*taper)
        return x-taper/2
    def angle(x):return np.pi*turn(x)/(1-taper)
    L=np.pi*radius/(1-taper)
    def vector(t):
        cuts=[x for x in (taper,1-taper) if x<t]
        return np.array([quad(lambda u:fn(angle(u)),0,t,points=cuts,epsabs=2e-14)[0] for fn in (np.cos,np.sin)])*L
    full=vector(1)
    rows=[]
    for k in (0,1):
        start=np.array((width,0.)) if k==0 else np.array((-width,full[1]))
        sign=(-1)**k
        for j in range(nt):
            t=j/nt
            a=angle(t)
            r,z=start+sign*vector(t)
            rows.append((r,side*z,sign*np.cos(a),side*sign*np.sin(a),side*min(t/taper,(1-t)/taper,1)/radius))
        for j in range(6):
            rows.append((sign*width*(1-2*j/6),side*full[1]*(1-k),-sign,0.,0.))
    return np.array(rows)


def surface(st,T):
    gamma,d,e,f,kg,kp=st[:6]
    r,z,co,si,k=T.T
    k0=kg[:,None]
    one=np.ones((len(kg),len(r)))
    h=1+k0*z
    a=np.stack((one*co,one*si,0*one),axis=-1)
    b=np.stack((-one*z,one*r,h),axis=-1)
    normal=np.cross(a,b)
    det=np.sum(normal**2,axis=-1)
    normal/=np.sqrt(det)[:,:,None]
    A,B,C=normal.transpose(2,0,1)
    G=r*r+z*z+h*h
    F=-co*z+si*r
    B00=k*(-si*A+co*B)
    B01=-si*A+co*B+k0*si*C
    B11=-r*A+(-z-k0*h)*B+(k0*r+kp[:,None]*z)*C
    trace=(G*B00-2*F*B01+B11)/det
    K=(B00*B11-B01*B01)/det
    curvature=float(np.max((abs(trace)+np.sqrt(np.maximum(trace**2-4*K,0)))/2))
    X=gamma[:,None,:]+r[None,:,None]*d[:,None,:]+z[None,:,None]*e[:,None,:]
    N=A[:,:,None]*d[:,None,:]+B[:,:,None]*e[:,None,:]+C[:,:,None]*f[:,None,:]
    return X,N,curvature,G,F,float(det.min())


def run(cfg,out):
    ctx.prec=138
    out.mkdir(exist_ok=True,parents=True)
    report={'endpoints':[],'band':[],'returns':[]}
    def save():
        (out/'summary.json').write_text(json.dumps(report,indent=2)+'\n')
    save()
    for key in ('compact','expanded'):
        endpoint,boxes=exact_end(cfg[key],cfg)
        report['endpoints'].append(endpoint)
        np.save(out/(key+'-directed-position-boxes.npy'),boxes)
        save();print('DIRECTED_COMPLETE_BAND_ENDPOINT',key,json.dumps(endpoint),flush=True)
    initial=arb(report['endpoints'][0]['diameter_upper'])
    terminal=arb(report['endpoints'][1]['diameter_lower'])
    gap=(terminal-initial)/2
    report['diameter_motion_certificate']={'hausdorff_and_material_lower':str(gap),'margin_above_three_tenths_initial':str(gap-3*initial/10)}
    save();print('UNMARKED_BAND_MOTION',json.dumps(report['diameter_motion_certificate']),flush=True)
    a=np.asarray(cfg['compact'],float);b=np.asarray(cfg['expanded'],float)
    stages=np.linspace(0,1,cfg['new_times'])
    w=float(cfg['half_width'])
    for t in stages:
        st=state((1-t)*a+t*b,float(cfg['period']),cfg['new_u'])
        # This profile spans the true entire ruled band. It is measured at three radii.
        T=np.array([[v,0.,1.,0.,0.] for v in (-w,0.,w)])
        X,N,C,G,F,det=surface(st,T)
        rec=pairs(X,N,C)
        rec.update(time=t,scale=st[7],period=st[6],period_error=float(np.linalg.norm(st[8])),jacobian_squared=det)
        report['band'].append(rec)
        np.savez_compressed(out/f'ruled-band-{len(report["band"])-1:02}.npz',X=X,N=N,gamma=st[0],director=st[1],tangent=st[2],normal=st[3],kg=st[4],kg_v=st[5],metric_vv=G,metric_qv=F)
        save()
    print('NEW_TRUE_BAND',json.dumps(dict(frames=len(stages),minimum_sampled_radius=min(s['signed_ball_radius'] for s in report['band']),maximum_curvature=max(s['max_curvature'] for s in report['band']))),flush=True)
    for radius in cfg['return_caps']:
        for side in cfg['sides']:
            T=cross_section(radius,cfg['taper'],w,side,cfg['return_steps'])
            initial_G=None
            for t in cfg['return_times']:
                st=state((1-t)*a+t*b,float(cfg['period']),192)
                X,N,C,G,F,det=surface(st,T)
                if initial_G is None:initial_G=G.copy()
                err=float(np.max(abs(G-initial_G)/(initial_G-F**2)))
                # Full position and curvature, with an independent strided all-pair load.
                rec=pairs(X[::3],N[::3],C)
                rec.update(time=t,side=side,cap_radius=radius,jacobian_squared=det,relative_gram=err)
                report['returns'].append(rec)
                np.savez_compressed(out/f'closed-return-{len(report["returns"])-1:02}.npz',X=X,N=N,Gvv=G,F=F,qprofile=T)
                save()
            print('TRUE_CLOSED_STADIUM_RETURN',side,radius,json.dumps(report['returns'][-3:]),flush=True)


if __name__=='__main__':
    cfg=json.loads(Path(sys.argv[1]).read_text())
    start=time.perf_counter()
    run(cfg,Path(sys.argv[2]))
    print('PERIODIC_BAND_WALL',time.perf_counter()-start,flush=True)
