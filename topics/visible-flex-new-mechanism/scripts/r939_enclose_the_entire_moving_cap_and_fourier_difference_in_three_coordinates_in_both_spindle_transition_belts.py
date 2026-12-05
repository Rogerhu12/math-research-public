"""Directed whole-cell spatial jets of the actual transition between the Fourier body and the spindle disk."""
from fractions import Fraction
from itertools import groupby
from pathlib import Path
import json
import sys

from flint import arb, ctx
import numpy as np

import r939_enclose_the_actual_cap_to_body_mismatch_on_both_spindle_rims_and_prove_two_complete_open_mixed_collar_strips as rim
import r939_restrict_the_boundary_crossing_fourier_cells_to_the_exact_core_and_test_their_true_compact_corrections as clip

ref = rim.ref
c = ref.c
a = ref.a
F = Fraction


def vec(x):
    return np.array(list(x), dtype=object)


def normbox(q):
    return arb(0, abs(q).upper())


def hull(x, y):
    return x.union(y)


def limits(q):
    lo = np.nextafter(float(q.lower()), -np.inf)
    hi = np.nextafter(float(q.upper()), np.inf)
    if not (q > arb(lo) and q < arb(hi)):
        raise ArithmeticError('binary conversion did not enclose the Arb interval')
    return lo, hi


def arbs_to_box(rows):
    pairs = np.asarray([[limits(w) for w in row] for row in rows])
    return pairs[..., 0], pairs[..., 1]


def hpose(Q, par, tlo, thi):
    qu = rim.arange(Q)
    h, k, yaw = rim.arange(par)
    dt = thi - tlo
    qp = rim.arange(3 * (Q[1:] - Q[:-1]) / dt)
    hp, kp, yp = rim.arange(3 * (par[1:] - par[:-1]) / dt)
    R = rim.rotation(qu, k + yaw)
    q, qd = vec(qu[:3]), vec(qp[:3])
    raw = 2 * (qu[3] * qd - qp[3] * q - np.cross(q, qd)) / sum(w*w for w in qu)
    angle = k + yaw
    rot = vec([angle.cos()*raw[0]+angle.sin()*raw[1], -angle.sin()*raw[0]+angle.cos()*raw[1],raw[2]+kp+yp])
    return h, k, R, hp, kp, rot


def apply(R,v):
    return vec(rim.product(R,v))


def elliptic_position(x, h, n):
    """Midpoint rule with a uniform true second derivative error in v on [0,1]."""
    # Even powers are signed squares in ball arithmetic.
    x2, hx2 = x**2, (h*x)**2
    d, dh = (1-x2).sqrt(), (1-hx2).sqrt()
    if not (d > 0 and dh > 0):
        raise ValueError('cap graph is outside its analytic chart')
    second = abs(1-h**2)*x2/(d**3*dh)*(1+3*x2/d**2+hx2/dh**2)
    g = arb(0)
    for j in range(n):
        v = arb(2*j+1)/(2*n)
        g += ((1-hx2*v**2)/(1-x2*v**2)).sqrt()
    return x*(g/n+normbox(second/(24*n*n)))


def cap(pose, S, theta, angle, side, n, need_jets):
    h, k, R, hp, kp, omega = pose
    sn, co = theta.sin(), theta.cos()
    beta = side*angle-k
    sb, cb = beta.sin(), beta.cos()
    x = sn*cb
    d = (1-x**2).sqrt()
    dh = (1-(h*x)**2).sqrt()
    psi = (sn*sb/co).atan()/h
    sp, cp = psi.sin(), psi.cos()
    fx = dh/d
    # All first-coordinate integrals in this routine are measured relative to the true moving pole.
    if not need_jets:
        f = elliptic_position(x,h,n)
        return apply(R, vec((S*f, S*h*d*sp, S*h*(d*cp-1))))
    xs, xu = -side*co*cb/S, -side*sn*sb
    ps, pu = -side*sb/(S*h*d**2), side*sn*co*cb/(h*d**2)
    def derivative(z, phase):
        dz = -x*z/d
        return apply(R, [S*fx*z,S*h*(dz*sp+d*cp*phase),S*h*(dz*cp-d*sp*phase)])
    js, ju = derivative(xs,ps), derivative(xu,pu)
    normal = apply(R, [h*x,dh*sp,dh*cp])
    eta_k, psi_k = h*d/(S*dh), dh/(S*h*d)
    def ii(xi, xj, pi, pj):
        return -S**2 * (eta_k*xi*xj/d**2 + psi_k*(h*d)**2*pi*pj)
    P, Ps = S*sn, -side*co
    ss = ii(xs,xs,ps,ps)*normal
    su = (Ps/P)*ju + ii(xs,xu,ps,pu)*normal
    uu = -P*Ps*js + ii(xu,xu,pu,pu)*normal
    # Bounds for F and F_h on a full cell use monotonicity in v of the two radicals.
    f = x*hull(arb(1),fx)
    fh = -h*x**3*hull(arb(1),1/(d*dh))/3
    xt = sn*sb*kp
    pt = -kp*sn*co*cb/(h*d**2)-hp*psi/h
    dt = -x*xt/d
    loc = vec([S*f,S*h*d*sp,S*h*(d*cp-1)])
    loc_t = vec([S*(fx*xt+fh*hp),
                 S*(hp*d*sp+h*(dt*sp+d*cp*pt)),
                 S*(hp*(d*cp-1)+h*(dt*cp-d*sp*pt))])
    time = apply(R,np.cross(omega,loc)+loc_t)
    return [js, ju, ss, su, uu],time


def center_hull(v):
    q = v.copy()
    while len(q)>1:
        q=(q[:-1]+q[1:])/2
    return v[:1]*0+q[0]


def midpoint_integer(v,axis):
    """Return a singleton Bernstein control enclosing the midpoint, before adding rounding."""
    x=np.moveaxis(v,axis,0)
    while len(x)>1:
        x=(x[:-1]+x[1:])//2
    return np.moveaxis(x,0,axis)


def boxvec(z,j):
    return vec(rim.box(x,y) for x,y in zip(z[0][j],z[1][j]))


def run(cfg,out):
    ctx.prec=112
    with np.load('input/movie-0.npz') as z:
        pole,scale,inner,outer=map(a.frac,[z['pole'],z['S'],z['inner'],z['outer']])
        T=a.spline_controls(z['times'])
        poses=[tuple(T@a.fractions(z[f'{k}_{j}']) for k in ['C','quat','h_phase_yaw']) for j in range(2)]
    with np.load('atlas/time-radial-fourier-enclosures.npz') as z:
        raw=[z[f'field_{j}'] for j in range(3)]
        errors=[z[f'error_{j}'] for j in range(3)]
        ix=z['radial_indices'];ss=list(map(a.frac,z['source_radial']));ts=list(map(a.frac,z['source_times']))
    with np.load('repaired/normal-fields.npz') as z:
        rows=z['rows'];amplitudes=z['coefficients']
    grid=[];fields=[];errs=[]
    for side,pad in [(-1,F(69,10000)),(1,F(257,40000))]:
        ends=sorted([side*(pole-(inner+pad)*scale),side*(pole-outer*scale)])
        for i,si in enumerate(ix):
            sa,sb=ss[si:si+2]
            low,high=max(sa,ends[0]),min(sb,ends[1])
            if low>=high:continue
            chart=[];eps=[]
            for j,field in enumerate(raw):
                q,e=clip.restricted_coefficients(field[:,:,i],errors[j],(low-sa)/(sb-sa),(high-sa)/(sb-sa))
                if j==0:
                    ctr=poses[(side+1)//2][0]
                    v=np.array([int(w*a.Q) for w in ctr.flat],np.int64).reshape(ctr.shape)
                    q[:,:,:,0,:,0]-=v[:,:,None,:]
                    e=e.copy();e[0,:,0]+=1
                chart.append(q);eps.append(e)
            grid.append((side,low,high,int(si)));fields.append(chart);errs.append(eps)
    report=dict(source_run=47495688726,cells=[[d,str(s),str(e),j] for d,s,e,j in grid],rounds=[],threshold=cfg['threshold'])
    def save():(out/'summary.json').write_text(json.dumps(report,indent=2)+'\n')
    save()
    n0=cfg['base_sectors'];scale_a=a.av(scale);w=outer-inner
    B=cfg['threshold'];assert a.frac(B)<F('1.3875')
    coef=[(a.frac(v),tuple(map(a.frac,[r[0],r[3],r[2],r[5]]))) for v,r in zip(amplitudes,rows)]
    pending=np.array([(ep,0,i,0,j) for ep in range(len(ts)-1) for i in range(len(grid)) for j in range(n0)],np.int32)
    for level in range(cfg['levels']+1):
        if level:
            children=[]
            for tbit in (0,1):
                for sbit in (0,1):
                    for ubit in (0,1):
                        z=pending.copy()
                        for j,b in ((1,tbit),(3,sbit),(4,ubit)):z[:,j]=2*z[:,j]+b
                        children.append(z)
            pending=np.vstack(children)
        n=n0*(2**level)
        table=c.lookup(n,raw[0].shape[-3])
        trigs=[ref.sine_cosine(n,r) for r in rows]
        angles=[arb.pi()*(2*j+1)/n for j in range(n)]
        half_angle=arb.pi()/n
        order=np.lexsort(tuple(pending[:,j] for j in [4,3,2,1,0]))
        remain=[];good=0;total=0;measure=0.;side_counts=[0,0];largest=0.
        for (ep,ti,i,si),group in groupby(pending[order],key=lambda z:tuple(z[:4])):
            ids=np.array([z[4] for z in group],int)
            side,lo,hi,_=grid[i];k=(side+1)//2
            ta,tb=ref.restrict(ts,ep,ti,level)
            sa,sb=ref.restrict((lo,hi),0,si,level)
            th0=(pole-side*(sa+sb)/2)/scale
            theta=arb(a.av(th0),a.av((sb-sa)/(2*scale)))
            z=(theta-a.av(inner))/a.av(w);ds=-side/(scale_a*a.av(w))
            weight=z**3*(10-15*z+6*z**2)
            ws=30*z**2*(1-z)**2*ds;wss=60*z*(1-z)*(1-2*z)*ds**2
            C,quat,par=poses[k]
            q= [ref.subpieces(ref.subpieces(v[ep],ti,level,0),si,level,1) for v in fields[i]]
            er=[e+(3+5-j)*level for j,e in enumerate(errs[i])]
            bjets=[*ref.jets(q[1],er[1],[0],table,n,ids),
                   *ref.jets(q[0],er[0],[1],table,n,ids),
                   *ref.jets(q[2],er[2],[0],table,n,ids),
                   *ref.jets(q[1],er[1],[1],table,n,ids),
                   *ref.jets(q[0],er[0],[2],table,n,ids)]
            # Use the coupled angular midpoint at one t,s. Cell-variation coefficients
            # below bound the derivative of the *difference*, not the separate positions.
            at=midpoint_integer(midpoint_integer(q[0],0),1)
            tab=[v[:,ids] for v in table]
            bp=c.angular(at,er[0]+8,0,tab,len(ids))
            bt0=ref.jets(3*np.diff(q[0],axis=0),6*er[0],[0],table,n,ids)[0]
            bt=c.mul(bt0,ref.exact_box(1/(tb-ta),1/(tb-ta)))
            qu=rim.restrict(quat[ep],ti,level);pa=rim.restrict(par[ep],ti,level)
            pose=hpose(qu,pa,ta,tb)
            # The point pose has zero derivative arguments, unused by its position evaluation.
            qm=center_hull(qu);pm=center_hull(pa)
            pose0=hpose(np.repeat(qm,4,axis=0),np.repeat(pm,4,axis=0),ta,tb)
            corrected=[[] for _ in range(5)]
            for j,idx in enumerate(ids):
                angle=angles[idx];allangle=arb(angle,half_angle)
                cj,ct=cap(pose,scale_a,theta,allangle,side,cfg['midpoint_quadrature'],True)
                pos=cap(pose0,scale_a,a.av(th0),angle,side,cfg['midpoint_quadrature'],False)
                D=[boxvec(v,j)-q0 for v,q0 in zip(bjets,cj)]
                D0=boxvec(bp,j)-pos
                slopes=zip(boxvec(bt,j)-ct,D[0],D[1])
                delta=vec(normbox(a.av((tb-ta)/2)*abs(z1)+a.av((sb-sa)/2)*abs(z2)+half_angle*abs(z3)) for z1,z2,z3 in slopes)
                D0+=delta
                y=[cj[0]+weight*D[0]+ws*D0,cj[1]+weight*D[1],
                   cj[2]+weight*D[2]+2*ws*D[0]+wss*D0,
                   cj[3]+weight*D[3]+ws*D[1],cj[4]+weight*D[4]]
                for dest,row in zip(corrected,y):dest.append(row)
            J=[arbs_to_box(y) for y in corrected]
            for h,(amp,(cs,ww,ct,wt)) in enumerate(coef):
                if not amp or sa>=cs+ww or sb<=cs-ww or ta>=ct+wt or tb<=ct-wt:continue
                sn,co=trigs[h]
                act=ref.bump(ref.exact_box(ta,tb),ref.exact_box(sa,sb),
                             ((sn[0,ids],sn[1,ids]),(co[0,ids],co[1,ids])),rows[h])
                if act is not None:
                    J=[c.add(z,ref.add_vector(v,rows[h,8:11],amplitudes[h])) for z,v in zip(J,act)]
            middle=[(q0+q1)/2 for q0,q1 in J]
            passed=c.curv(*J,B)
            try:
                eig,axes=clip.sub.principal(middle)
                largest=max(largest,float(np.max(abs(eig))))
                passed |= clip.sub.choose_basis(J,axes,B)
            except (AssertionError, ValueError, FloatingPointError, np.linalg.LinAlgError):
                pass
            count=int(sum(passed));good+=count;total+=len(ids);side_counts[k]+=count
            measure+=count*float((tb-ta)*(sb-sa))/n
            remain.extend((ep,ti,i,si,j) for j in ids[~passed])
        pending=np.asarray(remain,np.int32).reshape(-1,5)
        np.savez_compressed(out/f'mixed-pending-{level}.npz',boxes=pending,n=n)
        report['rounds'].append(dict(level=level,tested=total,certified=good,remaining=len(pending),
              signed_counts=side_counts,certified_parameter_measure_over_2pi=measure,interval_midpoint_diagnostic=largest))
        save();print('TRUE_MIXED_SPINDLE_BOXES',json.dumps(report['rounds'][-1]),flush=True)
        if len(pending)==0:break


if __name__=='__main__':
    run(json.loads(Path(sys.argv[1]).read_text()),Path(sys.argv[2]))
