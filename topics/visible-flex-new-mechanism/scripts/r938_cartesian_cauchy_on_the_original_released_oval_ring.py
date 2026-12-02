#!/usr/bin/env python3
"""Fixed-input Cartesian Cauchy evolution on the actual R938 released-oval ring.

Run: OPENBLAS_NUM_THREADS=1 python path/to/this_script.py --output report.json
Requires numpy and scipy. All diagnostics are floating samples, not certificates.
For material arclength r and circumference factor j=1+b(z), set X_r=V,
V_r=k*n, n=(X_u cross V)/|X_u cross V|. Differentiating |X_u|^2/2 a
second time gives |V_u|^2-k*(n dot X_uu); the k in geometry matches this
to (j*j_r)_r. The spatial ODE also preserves |V|=1 and X_u dot V=0 in
the continuum. In marching coordinate z, dr/dz=sqrt(1+b_z^2).
The initial straight belt/collar is exact; z starts at the entrance to the
macroscopic ring. We do not continue through a zero of the normal curvature
denominator or claim that the far edge closes a cap.
"""
import argparse
import hashlib
import json
import math
import time

import numpy as np
from scipy.optimize import brentq
from scipy.signal import resample
from scipy.spatial.distance import cdist
from scipy.special import ellipe, ellipeinc


PI = math.pi
LENGTH, BULGE = 0.47, 0.018
OVAL_ROUND, ELLIPSE_MINOR = 0.24, 0.035
H, D_STRAIGHT, R = 0.01, 0.0005, 0.235
ELLIPTIC_M = 1 - ELLIPSE_MINOR**2
QUARTER = float(ellipe(ELLIPTIC_M))
ELLIPSE_SCALE = 2*PI*(1-OVAL_ROUND)/(4*QUARTER)
FRACTION_DEN = 24
CHECK_N = 128
L_FLOOR, GRAM_GUARD = 1e-7, 0.2


def profile(z):
    a = PI/LENGTH
    sn, cs = np.sin(a*z), np.cos(a*z)
    b = BULGE*sn**4
    bp = 4*BULGE*a*sn**3*cs
    bpp = 4*BULGE*a*a*(3*sn**2*cs**2-sn**4)
    speed = math.hypot(1., bp)
    j = 1+b
    target = (bp/speed)**2 + j*bpp/speed**4
    return b, bp, speed, j, target


def oval(s, n):
    """Exact arclength labels and exact first two derivatives of the boundary."""
    u = np.arange(n)*2*PI/n
    disk = 1-s+s*OVAL_ROUND
    ellipse = s*ELLIPSE_SCALE
    def arc(phi):
        if phi <= 0:
            return 0.
        if phi >= 2*PI:
            return 2*PI
        alpha = math.atan2(ELLIPSE_MINOR*math.sin(phi), math.cos(phi)) % (2*PI)
        return disk*phi + ellipse*(ellipeinc(alpha-PI/2, ELLIPTIC_M)+QUARTER)

    phi = (u.copy() if s == 0 else
           np.asarray([brentq(lambda x: arc(x)-v, 0., 2*PI,
                              xtol=1e-14, rtol=4*np.finfo(float).eps)
                       for v in u]))
    c, t = np.cos(phi), np.sin(phi)
    eh = np.hypot(c, ELLIPSE_MINOR*t)
    rho = disk+ellipse*ELLIPSE_MINOR**2/eh**3
    zero = np.zeros(n)
    normal = np.column_stack((c, t, zero))
    du = np.column_stack((-t, c, zero))
    pos = np.column_stack((disk*c+ellipse*c/eh,
                           disk*t+ellipse*ELLIPSE_MINOR**2*t/eh,
                           np.full(n,H+D_STRAIGHT)))
    residual = max(abs(arc(float(p))-v) for p,v in zip(phi,u))
    return pos, du, -normal/rho[:,None], normal, float(residual)


def spectral(n):
    k = np.fft.rfftfreq(n, d=1/n)
    first = (1j*k)[:,None]
    if n % 2 == 0:
        first[-1] = 0  # derivative of the real Nyquist cosine at the grid
    return first, (-k*k)[:,None]


class Guard(Exception):
    def __init__(self, reason, z, value, angle=None):
        super().__init__(reason)
        self.reason, self.z, self.value = reason, float(z), float(value)
        self.angle = angle


def dot(v, w):
    return np.einsum('ij,ij->i',v,w)


def geometry(z, state, base, multipliers):
    """Return true material derivatives of the current trigonometric position."""
    y, v = state
    d1, d2 = multipliers
    fy = np.fft.rfft(y,axis=0)
    fv = np.fft.rfft(v,axis=0)
    back = lambda a: np.fft.irfft(a,n=len(y),axis=0)
    xu = base[1]+back(d1*fy)
    xuu = base[2]+back(d2*fy)
    vu = back(d1*fv)
    nc = np.cross(xu,v)
    area = np.linalg.norm(nc,axis=1)
    amin = float(np.min(area))
    if not np.isfinite(amin) or amin < 1e-8:
        raise Guard("rank_or_nonfinite",z,amin)
    norm = nc/area[:,None]
    den = dot(norm,xuu)
    mind = float(np.min(-den))  # initially L_uu<0 along the complete oval
    if not np.isfinite(mind) or mind <= L_FLOOR:
        raise Guard("signed_L_reached_floor_or_changed_sign",z,mind,
                    int(np.argmin(-den))*2*PI/len(den))
    _, _, speed, j, target = profile(z)
    k = (dot(vu,vu)-target)/den
    a, b, c = dot(xu,xu)/j**2-1, dot(xu,v)/j, dot(v,v)-1
    gram = float(np.max((np.abs(a+c)+np.hypot(a-c,2*b))/2))
    if not np.isfinite(gram) or gram > GRAM_GUARD:
        raise Guard("numerical_relative_Gram_guard",z,gram)
    return xu, vu, norm, den, k, speed, gram


def sample(z,state,base,mult,s):
    xu,vu,norm,den,k,_,gram = geometry(z,state,base,mult)
    x,v = base[0]+state[0], state[1]
    E,F,G = dot(xu,xu),dot(xu,v),dot(v,v)
    detg = E*G-F*F
    mixed = dot(norm,vu)
    tr = (G*den-2*F*mixed+E*k)/detg
    detshape = (den*k-mixed*mixed)/detg
    disc = np.sqrt(np.maximum(0.,tr*tr-4*detshape))
    kappa = (np.abs(tr)+disc)/2
    ik, il = int(np.argmax(kappa)), int(np.argmin(-den))
    metrics = dict(z=float(z), radial_fraction=float(z/LENGTH), gram=gram,
                   min_signed_margin_L=float(-den[il]), L_angle=il*2*PI/len(x),
                   max_abs_principal_curvature=float(kappa[ik]),
                   curvature_angle=ik*2*PI/len(x))
    if s == 0:
        b,bp,sp,_,_ = profile(z)
        exact_x = base[0]+b*base[3]+np.array([0,0,z])
        exact_v = (bp*base[3]+np.array([0,0,1]))/sp
        metrics["circle_position_error"] = float(np.max(np.linalg.norm(x-exact_x,axis=1)))
        metrics["circle_velocity_error"] = float(np.max(np.linalg.norm(v-exact_v,axis=1)))
    return metrics,x,v,norm


def secants(rows):
    """Ordered normal/chord pairs on retained physical latitudes, including belt."""
    points = np.concatenate([row[1] for row in rows])
    normals = np.concatenate([row[2] for row in rows])
    n = len(rows[0][1])
    best, partner, duplicates = math.inf, None, 0
    for lo in range(0,len(points),128):
        P,N = points[lo:lo+128],normals[lo:lo+128]
        squared = cdist(P,points,'sqeuclidean')
        twice = 2*np.abs(N@points.T-dot(N,P)[:,None])
        ii = np.arange(len(P))
        squared[ii,lo+ii] = np.inf
        different = np.isfinite(squared)
        dup = different & (squared<=1e-26)
        duplicates += int(np.sum(dup))
        ratio = np.full_like(squared,np.inf)
        np.divide(squared,twice,out=ratio,where=(twice>1e-15)&different)
        ratio[dup] = 0.
        i,j = np.unravel_index(np.argmin(ratio),ratio.shape)
        if ratio[i,j] < best:
            best = float(ratio[i,j])
            a,b = lo+int(i),int(j)
            partner = [[rows[a//n][0],(a%n)*2*PI/n],
                       [rows[b//n][0],(b%n)*2*PI/n]]
    return dict(ordered_secant_radius_sample=best, partner_height_angle=partner,
                coincident_distinct_ordered_samples=duplicates,latitudes=len(rows),
                angles=n)


def run(s,n,steps):
    start=time.perf_counter()
    base, dense, fixed = oval(s,n),oval(s,2*n),oval(s,CHECK_N)
    mult, densemult=spectral(n),spectral(2*n)
    v=np.zeros((n,3)); v[:,2]=1
    state=np.stack([np.zeros_like(v),v])
    dz=LENGTH/steps
    counters=dict(accepted=0,rhs=0)
    extrema=dict(max_sample_gram=0.,min_sample_signed_L=math.inf,
                 max_sample_abs_kappa=0.,circle_position_error=0.,
                 circle_velocity_error=0.)
    anchors, comparison, rows=[],{},[]
    angular_stride=max(1,(2*n)//128)
    selected=np.arange(0,2*n,angular_stride)
    for zz in (-H,0.,H):
        P=dense[0].copy(); P[:,2]=zz
        rows.append((float(zz),P[selected],dense[3][selected]))
    def rhs(z,st):
        counters['rhs']+=1
        _,_,normal,_,k,speed,_=geometry(z,st,base,mult)
        return speed*np.stack((st[1],k[:,None]*normal))
    def observe(i,st):
        z=LENGTH*i/steps
        data=resample(st,2*n,axis=1)
        item,x,vv,normal=sample(z,data,dense,densemult,s)
        extrema["max_sample_gram"]=max(extrema["max_sample_gram"],item["gram"])
        extrema["min_sample_signed_L"]=min(extrema["min_sample_signed_L"],item["min_signed_margin_L"])
        extrema["max_sample_abs_kappa"]=max(extrema["max_sample_abs_kappa"],item["max_abs_principal_curvature"])
        if s==0:
            for key in ("circle_position_error","circle_velocity_error"):
                extrema[key]=max(extrema[key],item[key])
        return item,x,normal
    def remember(i,item,x,normal,st,anchor=False):
        if anchor:
            anchors.append(item)
            comparison[i*384//steps]=(
                fixed[0]+resample(st[0],CHECK_N,axis=0),
                resample(st[1],CHECK_N,axis=0))
        z=LENGTH*i/steps
        Z=H+D_STRAIGHT+z  # source z label, actual xyz kept in x
        if not rows or rows[-1][0] != Z:
            rows.append((Z,x[selected],normal[selected]))
    item,x,normal=observe(0,state)
    remember(0,item,x,normal,state,True)
    stop=None
    first_curvature={}
    for i in range(1,steps+1):
        z=(i-1)*dz
        try:
            a=rhs(z,state)
            b=rhs(z+dz/2,state+dz*a/2)
            c=rhs(z+dz/2,state+dz*b/2)
            d=rhs(z+dz,state+dz*c)
            proposal=state+dz*(a+2*b+2*c+d)/6
            current,xnew,nnew=observe(i,proposal)
        except Guard as err:
            stop=dict(reason=err.reason,attempted_source_z=err.z,
                      last_accepted_source_z=z,
                      guard_value=err.value if math.isfinite(err.value) else None,
                      guard_angle=err.angle)
            break
        state=proposal
        item,x,normal=current,xnew,nnew
        counters["accepted"]=i
        for key,threshold in (("construction_R",1/R),("diameter_upper_test",1/.228),
                              ("diameter_lower_test",5.)):
            if key not in first_curvature and item['max_abs_principal_curvature']>threshold:
                first_curvature[key]=[item['z'],item['curvature_angle'],
                                      item['max_abs_principal_curvature']]
        early = (i*384)%steps==0 and i*384//steps in (1,2,4,8)
        if (i*FRACTION_DEN)%steps==0 or early:
            remember(i,item,x,normal,state,True)
    last=counters["accepted"]
    remember(last,item,x,normal,state,False)
    chord=secants(rows)
    if s != 0:
        del extrema['circle_position_error'],extrema['circle_velocity_error']
    report=dict(oval_time=s,angles=n,radial_steps=steps,diagnostic_angles=2*n,
                circle_arc_inverse_residual=max(base[4],dense[4],fixed[4]),
                finished_ring=(last==steps),stop=stop,counts=counters,
                extrema=extrema,first_curvature_threshold_samples=first_curvature,
                terminal=item,anchors=anchors,secants=chord,
                curvature_radius_sample=1/extrema['max_sample_abs_kappa'],
                elapsed_seconds=time.perf_counter()-start)
    if s==0:
        report["circle_consistent"]=(last==steps and
            extrema['circle_position_error']<1e-6 and
            extrema['circle_velocity_error']<1e-5 and extrema['max_sample_gram']<1e-5)
    return report,comparison


def main():
    parser=argparse.ArgumentParser(description=__doc__)
    parser.add_argument('--shapes',type=float,nargs='+',default=[0.,.02,.25,.5,1.])
    parser.add_argument('--levels',nargs='+',default=['32:384','48:768','64:1536','96:3072'])
    parser.add_argument('--output')
    args=parser.parse_args()
    levels=[tuple(map(int,x.split(':'))) for x in args.levels]
    if (not levels or any(len(x)!=2 or x[0]<8 or x[0]%2 or x[1]<=0 or
                          x[1]%FRACTION_DEN for x in levels) or
            any(a>=c or b>=d for (a,b),(c,d) in zip(levels,levels[1:]))):
        parser.error('levels must jointly increase, have even angles >=8 and positive steps divisible by 24')
    if not args.shapes or any(not 0<=x<=1 for x in args.shapes) or 0 not in args.shapes:
        parser.error('include the circle 0 and use shape fractions in [0,1]')
    runs=[]
    for s in args.shapes:
        prev=None
        for n,steps in levels:
            item,cmp=run(s,n,steps)
            if prev is not None:
                values=[]
                for key in sorted(prev.keys()&cmp.keys()):
                    values.append(dict(ring_fraction=key/384,
                        max_delta_position=float(np.max(np.linalg.norm(prev[key][0]-cmp[key][0],axis=1))),
                        max_delta_velocity=float(np.max(np.linalg.norm(prev[key][1]-cmp[key][1],axis=1)))))
                item['previous_level_common_anchors']=values
            prev=cmp
            runs.append(item)
            print(json.dumps(dict(s=s,n=n,radial=steps,accepted=item['counts']['accepted'],
                    end=item['terminal'],stop=item['stop']),allow_nan=False),flush=True)
    out=dict(method='Cartesian Cauchy, analytic oval split, Fourier angles, unfiltered RK4 in source z',
             parameters=dict(l=LENGTH,B=BULGE,r=OVAL_ROUND,b_e=ELLIPSE_MINOR,h=H,
                             d=D_STRAIGHT,R=R,c=ELLIPSE_SCALE,L_floor=L_FLOOR,
                             relative_Gram_guard=GRAM_GUARD),
             source='R938-released-three-dimensional-caps-with-the-original-pole-to-seam-distance-and-area-form.md',
             diagnostic_scope='Floating samples up to last accepted state on belt and original ring. Ordered normal/chord and curvature values are necessary indicators; no continuous normal tube, exact continuation, time uniformity, or cap closure certificate.',
             secant_labels='signed initial material height and arclength angle for both partners',
             circle_all_levels=all(x['circle_consistent'] for x in runs if x['oval_time']==0),
             runs=runs)
    stable=json.loads(json.dumps(out,allow_nan=False))
    for x in stable['runs']:
        x.pop('elapsed_seconds')
    out['numeric_sha256']=hashlib.sha256(json.dumps(stable,sort_keys=True,separators=(',',':'),
                                                     allow_nan=False).encode()).hexdigest()
    if args.output:
        from pathlib import Path
        Path(args.output).write_text(json.dumps(out,indent=2,allow_nan=False)+'\n',encoding='utf-8')
    print(json.dumps(dict(circle_all_levels=out['circle_all_levels'],
                          numeric_sha256=out['numeric_sha256'])),flush=True)


if __name__=='__main__':
    main()
