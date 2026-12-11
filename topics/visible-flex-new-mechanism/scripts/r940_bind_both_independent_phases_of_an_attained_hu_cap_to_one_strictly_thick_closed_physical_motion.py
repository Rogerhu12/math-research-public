"""Exact margins for the scaled, outward-paired nonlinear Hu worlds."""
from fractions import Fraction as Q

def rat(x):
    if isinstance(x, Q):
        return x
    if isinstance(x, str) or isinstance(x, int):
        return Q(x)
    return Q.from_float(float(x))

def bspline_envelopes(control, knots, degree):
    """Coefficient hulls for the function and its first two derivatives."""
    c = list(map(rat, control))
    t = list(map(rat, knots))
    d = int(degree)
    hulls = []
    for j in range(3):
        hulls.append(max(map(abs, c), default=Q(0)))
        if j == 2:
            break
        dc = []
        for i in range(len(c)-1):
            delta = t[i+d+1]-t[i+1]
            if delta <= 0:
                raise ValueError("degenerate active derivative span")
            dc.append(d*(c[i+1]-c[i])/delta)
        c,t,d = dc,t[1:-1],d-1
    return hulls

def displacement_bounds(alpha, shift_x, shift_z, rows, knots, degree, spline_start, a, b,
                        radial_slope, height_hessian, pole_oscillation):
    """rows are (max harmonic derivative frequency, the complete control row).

    All radii and slope parameters are bounds for this particular literal world.
    The polar splines and quintic cutoff have vanished by the fixed outer rim.
    """
    a,b,radial_slope,height_hessian,pole_oscillation = map(
        rat,(a,b,radial_slope,height_hessian,pole_oscillation))
    spline_start=rat(spline_start)
    if not (0 < a < b and spline_start > 0):
        raise ValueError("invalid cutoff")
    alpha,shift_x,shift_z = map(abs,map(rat,(alpha,shift_x,shift_z)))
    # The core orbit is Rot_y(alpha)(F-F_pole)+F_pole+(shift_x,0,shift_z).
    # The horizontal radius and vertical deviation enter the triangle inequality.
    core0 = alpha*(b+pole_oscillation) + shift_x+shift_z
    core1 = (1+radial_slope)*alpha
    core2 = height_hessian*alpha
    # 10s^3-15s^4+6s^5 has |d/ds|<=15/8 and |d2/ds2|<=6.
    cp = Q(15,8)/(b-a)
    cpp = 6/(b-a)**2
    # |chi'/r| <= cpp since the cutoff is constant on the inner disk.
    v0,v1,v2 = core0, core1+cp*core0, core2+2*cp*core1+cpp*core0
    for freq, row in rows:
        n = int(freq)
        if n < 0 or any(rat(v) for v in row[:3]) or any(rat(v) for v in row[-3:]):
            raise ValueError("expected a cutoff mode with two vanishing endpoint jets")
        u,d,dd = bspline_envelopes(row,knots,degree)
        dur = min(u/spline_start,d)
        u_r2 = min(u/spline_start**2,d/spline_start,dd/2)
        d_r = min(d/spline_start,dd)
        v0 += u
        v1 += d+n*dur
        # Uniform on every unit material direction, in an orthonormal polar frame.
        v2 += dd+2*n*(d_r+u_r2)+d_r+n*n*u_r2
    return v0,v1,v2

def geometric_price(v0,v1,v2,reference_k,reference_hessian,rho,
                    clearance_height, radial_reach, top_height, diameter_limit):
    reference_k,reference_hessian,rho,clearance_height,radial_reach,top_height,diameter_limit = map(
        rat,(reference_k,reference_hessian,rho,clearance_height,radial_reach,top_height,diameter_limit))
    if not 0 < rho or v1 >= 1:
        return None
    # The old graph metric dominates the Euclidean material metric. Its old
    # Euclidean coordinate Christoffels satisfy |Gamma(v,v)|<=|D2h(v,v)|/2.
    curv=(reference_k+v2+reference_hessian*v1/2)/(1-v1)**2
    eps=2*v1+v1*v1
    # Both full top and bottom parallel leaves stay in the original closed disk.
    # The fixed side has its separate previously verified diameter bound.
    d2=4*(radial_reach**2+(top_height+v0)**2)
    return dict(graph=True,material_upper=2*v0,upper_z_lower=clearance_height-v0, diameter_squared=d2,
                cap_diameter=d2<diameter_limit**2,
                focal=curv*rho,full_tube=(curv*rho<1 and clearance_height-v0>rho),
                fixed_reference_eps=eps,
                induced_initial_eps=2*eps/(1-eps) if eps<1 else None)

def noncentrality(alpha,shift_x,gap_tan_quarter,inner_radius,clearance_height,v0):
    """All half-angle factors are rational; angle alpha is the actual coefficient."""
    x=abs(rat(alpha)); q=abs(rat(gap_tan_quarter))
    if not 0 < x < 1 or not q>0:
        return Q(0)
    beta=2*q/(1+q*q)
    s=rat(inner_radius)*(1-x*x/2)-abs(rat(shift_x))*beta
    if s<=0:
        return Q(0)
    k=(x-x**3/6)*beta
    # Two opposite witnesses cancel the unknown rigid symmetry center.
    # The fixed side determines its horizontal support midpoint in every direction.
    return max(Q(0),min(s*k/(1+4*k),(rat(clearance_height)-v0)/2))

def report_intervals(record):
    import math
    def bound(x):
        if isinstance(x,Q):
            y=float(x)
            if not math.isfinite(y):
                raise ArithmeticError("nonfinite reporting bound")
            f=Q.from_float(y)
            return [math.nextafter(y,-math.inf) if f>x else y,
                    math.nextafter(y, math.inf) if f<x else y]
        return x
    return {k:bound(v) for k,v in record.items()}

def pole_to_side_mark(shift_x, upper_tan_quarter, gap_tan_quarter, side_radius, cap):
    # Use the side material mark in the horizontal direction of the pole motion.
    p,q=map(rat,(upper_tan_quarter,gap_tan_quarter))
    sp,cp=2*p/(1+p*p),(1-p*p)/(1+p*p)
    sq,cq=2*q/(1+q*q),(1-q*q)/(1+q*q)
    return rat(side_radius)*abs(rat(shift_x))*max(abs(sp),abs(sp*cq-cp*sq))/rat(cap)

def optimize_signed_marks(X,Y,w0=None,steps=26):
    """Both optimal determinant signs, with a single set of paired true labels."""
    import numpy as np
    n=len(X)
    def price(w,sign):
        xbar=w@X; ybar=w@Y
        x=X-xbar; y=Y-ybar
        U,s,Vt=np.linalg.svd((w[:,None]*x).T@y)
        k=sign*(1 if np.linalg.det(U@Vt)>=0 else -1)
        D=np.array([1.,1.,float(k)])
        R=(U*D)@Vt
        e=x@R-y
        costs=(e*e).sum(axis=1)
        return float(np.sqrt(w@costs)),int(np.argmax(costs)),float(np.sqrt(costs.max())),w
    out={}
    for sign in (-1,1):
        w=np.full(n,1/n) if w0 is None else w0.copy()
        best=price(w,sign)
        for it in range(steps):
            val,k,sup,_=price(w,sign)
            e=np.zeros(n); e[k]=1.
            lo,hi=0.,1.
            # Along a simplex segment the optimized squared error is concave.
            for _ in range(11):
                a=lo+(hi-lo)/3;b=hi-(hi-lo)/3
                if price(w+a*(e-w),sign)[0] < price(w+b*(e-w),sign)[0]: lo=a
                else: hi=b
            w=w+(lo+hi)/2*(e-w)
            now=price(w,sign)
            if now[0] > best[0]:
                best=now
        out[sign]={"rms_lower":best[0],"sample_upper":best[2],"weights":best[3]}
    return out

def angular_world(cap_eval,radii,angles,gap,which,stationary,phase_center=0.):
    """Phase-compensated top and centrally opposite bottom, side stays pointwise fixed.
    cap_eval uses actual polar material coordinates and returns true outward XYZ.
    """
    import numpy as np
    u,r=np.broadcast_arrays(angles[None,:],radii[:,None])
    def turned(t):
        xyz=np.array(cap_eval(r.ravel(),(u+t).ravel()),copy=True).reshape(-1,3)
        c,s=np.cos(t),np.sin(t)
        return xyz@np.array([[c,-s,0],[s,c,0],[0,0,1.]])
    if which==0:
        cap=turned(0.)
        return np.vstack([cap,-cap,stationary])
    return np.vstack([turned(phase_center+gap/2),-turned(phase_center-gap/2),stationary])

def angular_energy_floor(coef,a,b,p,q):
    """Directed rational fixed-material necessary bound from the entire G_uu polynomial."""
    from math import factorial,isqrt
    alpha=coef[-3]
    if abs(alpha)>4:raise ArithmeticError('trig chart needs enlargement')
    K=6
    z=(Q(0),Q(0))
    def box(x):return (x,x)
    def add(x,y):return (x[0]+y[0],x[1]+y[1])
    def scale(x,m):return (min(x[0]*m,x[1]*m),max(x[0]*m,x[1]*m))
    def mul(x,y):
        v=[i*j for i in x for j in y];return (min(v),max(v))
    def loabs(x):return 0 if x[0]<=0<=x[1] else min(abs(v) for v in x)
    def maxabs(x):return max(abs(v) for v in x)
    def trig_parity(first):
        polys=sum((-1)**j*alpha**(2*j+first)/factorial(2*j+first) for j in range(10))
        e=abs(alpha)**(20+first)/factorial(20+first)
        return (polys-e,polys+e)
    co=add(trig_parity(0),box(-1));si=trig_parity(1)
    # A material profile uses numpy.linspace(0,1,11); preserve every literal binary knot.
    import numpy as np
    knots=list(map(rat,np.r_[np.zeros(6),np.linspace(0.,1.,11)[1:-1],np.ones(6)]))
    def phi(x):
        v=[Q(int(knots[i]<=x<knots[i+1])) for i in range(len(knots)-1)]
        for k in range(1,6):
            v=[(v[i]*(x-knots[i])/(knots[i+k]-knots[i]) if knots[i+k]>knots[i] else 0)
               +(v[i+1]*(knots[i+k+1]-x)/(knots[i+k+1]-knots[i+1]) if knots[i+k+1]>knots[i+1] else 0)
               for i in range(len(v)-1)]
        return v[3:-3]
    def phase_half(t):return ((1-t*t)/(1+t*t),2*t/(1+t*t))
    def cmul(x,y):return (x[0]*y[0]-x[1]*y[1],x[0]*y[1]+x[1]*y[0])
    pp=phase_half(p);qq=phase_half(q)
    phis=[pp,cmul(pp,(qq[0],-qq[1]))]
    powtab=[]
    for ph in phis:
        v=(1,0);pw=[]
        for m in range(2*K+3):
            pw.append(v);v=cmul(v,ph)
        powtab.append(pw)
    labels=[(k,typ) for k in range(K+1) for typ in range(3) if (k,typ)!=(0,1)]
    best=Q(0);where=None
    for j in range(1,32):
        x=Q(j,32);r=a+(b-a)*x;s=phi(x)
        y=min(1,max(0,(r-a)/(rat(float(.69))-a)));chi=1-y**3*(10-15*y+6*y*y)
        A={1:box(r)};B={}
        def inc(tab,i,v):tab[i]=add(tab.get(i,z),v)
        for sign in (-1,1):
            inc(A,sign,scale(co,chi*r/2));inc(B,sign,scale(si,-chi*r/2))
        for i,(k,typ) in enumerate(labels):
            v=sum(u*w for u,w in zip(s,coef[i*9:i*9+9]))/2
            if typ==2:
                inc(B,k,box(v));inc(B,-k,box(v))
            else:
                inc(A,1+k,box(v));inc(A,1-k,box(v if typ==0 else -v))
        E=[]
        for m in range(2*K+3):
            u=z
            for tab in (A,B):
                for l,c in tab.items():
                    if l-m in tab:u=add(u,scale(mul(c,tab[l-m]),l*(l-m)))
            E.append(u)
        for cap,pw in enumerate(powtab):
            num=2*sum((pw[m][1]*loabs(E[m]))**2 for m in range(1,len(E)))
            den=maxabs(E[0])**2+2*sum((pw[m][0]*maxabs(E[m]))**2 for m in range(1,len(E)))
            if den>0 and num>best*den:best=num/den;where=(j,cap)
    den=10**18
    return Q(isqrt((best.numerator*den**2)//best.denominator),den),where

def main(paths):
    import json, math, sys
    import numpy as np
    from pathlib import Path
    from scipy.interpolate import BSpline
    import importlib.util
    def read(path,name):
        sp=importlib.util.spec_from_file_location(name,path)
        mod=importlib.util.module_from_spec(sp);sp.loader.exec_module(mod)
        return mod
    finite,p,primitive,lobe,driver,art,parent,out=paths
    F,P,C,B,D=[read(x,n) for x,n in zip((finite,p,primitive,lobe,driver),('actual_f','actual_p','actual_c','actual_b','actual_d'))]
    rad=D.reference(F,P,C,B,art)
    info=next(parent.rglob('attained-shared-mean-hu-worlds.json'))
    states=json.loads(info.read_text())
    ids=[i for i,v in enumerate(states) if np.linalg.norm(np.load(info.parent/v['file'])['coefficient'])>0]
    if not ids:raise ValueError('the supplied run contains no changed physical world')
    indices=sorted({ids[0],ids[len(ids)//2],ids[-1]})
    out.mkdir(exist_ok=True,parents=True)
    times=np.array([0.,1.]);radii=np.array([.012,.04,.10,.175,.25,.33,.405,.475,.53,.608,.705,.80,.90,1.,1.06])
    angle=np.arange(24)*2*np.pi/24
    waist=np.c_[float(P.R)*np.cos(angle),float(P.R)*np.sin(angle),np.full_like(angle,.315)]
    stationary=np.vstack((waist,-waist))
    normalized=np.r_[np.zeros(6),np.linspace(0.,1.,11)[1:-1],np.ones(6)]
    a,b=rat(rad.a),rat(rad.b)
    knots=[a+(b-a)*rat(x) for x in normalized]
    labels=[(k,typ) for k in range(7) for typ in range(3) if (k,typ)!=(0,1)]
    def bound(c,exp):
        co=[rat(x)/2**exp for x in c]
        modes=[(k+int(typ!=2),[0]*3+co[i*9:i*9+9]+[0]*3) for i,(k,typ) in enumerate(labels)]
        # Conservative port derivative bounds use the same flat-ramp cutoff as the radial theorem.
        # All scalar parameters in the following bounds are exact rationals.
        V=displacement_bounds(*co[-3:],modes,knots,5,a,a,rat(float(.69)),Q(14,5),90,Q(68,100))
        geom=geometric_price(*V,Q(86,25),90,Q(29,100),Q(315,1000),Q(106,100),Q(985,1000),Q(29,10))
        return co,V,geom
    def sampler(c):
        A=c[:-3].reshape(len(labels),9);alpha,dx,dz=c[-3:]
        def eval(r,u):
            hval={float(q):rad.wh(float(q))[2] for q in np.unique(r)}
            h=np.array([hval[float(q)] for q in r]);co,si=np.cos(u),np.sin(u)
            x=r*co;y=r*si
            profile=BSpline(normalized,np.eye(15),5)(np.clip((r-rad.a)/(rad.b-rad.a),0,1))[:,3:-3]
            profile*=((r>rad.a)&(r<rad.b))[:,None]
            vals=profile@A.T
            X=x.copy();Y=y.copy();Z=h.copy()
            for i,(k,typ) in enumerate(labels):
                if typ==0:
                    v=vals[:,i]*np.cos(k*u);X+=v*co;Y+=v*si
                elif typ==1:
                    v=vals[:,i]*np.sin(k*u);X-=v*si;Y+=v*co
                else:Z+=vals[:,i]*np.cos(k*u)
            chi=F.switch(r,rad.a,.69)[0];z=h-rad.h0
            X+=chi*((np.cos(alpha)-1)*x+np.sin(alpha)*z+dx)
            Z+=chi*(-np.sin(alpha)*x+(np.cos(alpha)-1)*z+dz)
            return np.c_[X,Y,.315-Z]
        return eval
    result=[]
    for idx in indices:
        c=np.load(info.parent/states[idx]['file'])['coefficient']
        if c.shape!=(9*len(labels)+3,):raise ValueError('different frozen physical basis')
        choices={'original':0}
        for exponent in range(67):
            co,V,g=bound(c,exponent)
            if g is not None:
                if g['cap_diameter']:choices.setdefault('graph_and_diameter',exponent)
                if g['cap_diameter'] and g['full_tube']:
                    choices.setdefault('complete_tube',exponent)
                    if g['induced_initial_eps'] is not None and g['induced_initial_eps']<Q(1,10**6):
                        choices.setdefault('complete_tube_and_full_one_ppm',exponent)
                        break
        if 'complete_tube_and_full_one_ppm' not in choices:raise ArithmeticError('small-scale geometry did not close')
        for exp in sorted(set(choices.values())):
            co,V,g=bound(c,exp);scaled=np.ldexp(c,-exp);ev=sampler(scaled)
            base=angular_world(ev,radii,angle,0.,0,stationary)
            best=None
            for p in (Q(0),Q(1,3),Q(2,3),Q(1),Q(3,2)):
                for q in (Q(1,4),Q(1,2),Q(1),Q(2)):
                    gap=4*math.atan(float(q));u=4*math.atan(float(p))
                    dest=angular_world(ev,radii,angle,gap,1,stationary,u-gap/2)
                    rows=optimize_signed_marks(base,dest,steps=6)
                    value=min(x['rms_lower'] for x in rows.values())
                    if best is None or value>best[0]:
                        best=(value,p,q,dest,rows)
            _,p,q,dest,_=best
            rows=optimize_signed_marks(base,dest,steps=40)
            # The rotation uses h0 at the first strong point, while the inner
            # flat plate lies at most 10^-40 in height from that reference.
            alpha,dx,dz=co[-3:];be=abs(alpha)/10**40
            cert={'unmarked_lower':noncentrality(alpha,abs(dx)+be,q,Q(1,25),Q(315,1000),V[0])} if g and g['cap_diameter'] and g['upper_z_lower']>0 else {}
            floor,address=angular_energy_floor(co,a,b,p,q)
            cert['any_common_target_registered_floor']=floor
            if g and g['cap_diameter'] and g['upper_z_lower']>0:cert['marked_lower']=pole_to_side_mark(max(0,abs(dx)-be),p,q,Q(106,100),Q(29,10))
            path='outward-paired-'+str(idx)+'-'+str(exp)+'.npz'
            np.savez_compressed(out/path,coefficient=scaled,initial_marks=base,terminal_marks=dest,
                    positive_weights=rows[1]['weights'],negative_weights=rows[-1]['weights'])
            row={'source':states[idx]['file'],'scale_power_of_two':-exp,'candidate':path,
                 'certified_tags':[k for k,v in choices.items() if v==exp],
                 'source_working_values':states[idx]['values'],'angular_floor_radial_numerator_and_hemisphere':address,'phase_parameters':[str(p),str(q)],
                 'bounds':report_intervals({**(g or {}),**cert}),
                 'signed_sample_rms':{str(k):v['rms_lower'] for k,v in rows.items()},
                 'signed_sample_upper':{str(k):v['sample_upper'] for k,v in rows.items()}}
            result.append(row)
            (out/'outward-complete-phases.json').write_text(json.dumps(result,indent=2))
            print('ACTUAL PAIRED OUTWARD WORLD',idx,-exp,row['certified_tags'],row['signed_sample_rms'],row['bounds'],flush=True)

if __name__=='__main__':
    from pathlib import Path
    import sys
    main(list(map(Path,sys.argv[1:])))
