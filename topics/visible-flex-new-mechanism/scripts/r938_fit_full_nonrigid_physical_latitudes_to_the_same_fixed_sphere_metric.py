"""Fit physical Cartesian changes to entire latitude curves against one fixed metric."""
import argparse
import json
import time
import traceback
from pathlib import Path
from fractions import Fraction

import numpy as np
from scipy.interpolate import BSpline
from scipy.optimize import linprog

import r938_move_the_actual_complete_latitude_rings_and_measure_all_physical_pose_velocities as poses

base = poses.base
orders = ((0, 0), (1, 0), (0, 1), (2, 0), (1, 1), (0, 2))
dot = poses.dot


class Space:
    """Add a true C² Cartesian vector to the registered full position at (s,theta)."""
    def __init__(self, total, opt):
        self.lo = opt['support_left']
        self.hi = total * opt['support_right_fraction']
        self.nr = opt['radial_modes']
        self.nt = opt['modes_per_axis']
        self.size = 3 * self.nr * self.nt
        self.knots = np.r_[np.full(3, self.lo),
                           np.linspace(self.lo, self.hi, self.nr + 4),
                           np.full(3, self.hi)]
        self.spline = BSpline(self.knots, np.eye(self.nr + 6)[:, 3:-3], 3,
                              extrapolate=False)
        self.frequencies = [2 * np.arange(self.nt) + shift for shift in (1, 1, 0)]

    def radial(self, s, order):
        s = np.asarray(s)
        return self.spline(np.clip(s, self.lo, self.hi), nu=order) * (
            (s >= self.lo) & (s <= self.hi))[..., None]

    def angular(self, theta, axis, order):
        k = self.frequencies[axis]
        arg = theta[..., None] * k + order * np.pi / 2
        return k**order * (np.sin(arg) if axis == 1 else np.cos(arg))

    def apply(self, c, s, theta):
        s, theta = np.broadcast_arrays(s, theta)
        co = c.reshape(3, self.nr, self.nt)
        rad = [self.radial(s, i) for i in range(3)]
        out = np.empty((6, *s.shape, 3))
        for axis in range(3):
            rr = [R @ co[axis] for R in rad]
            aa = [self.angular(theta, axis, j) for j in range(3)]
            for m, (i, j) in enumerate(orders):
                out[m, ..., axis] = dot(rr[i], aa[j])
        return out

    def rows(self, s, theta, gradients):
        """Pull row functionals on six Cartesian jets back to all coefficients."""
        n = len(s)
        radial = [self.radial(s, i) for i in range(3)]
        out = np.zeros((n, 3, self.nr, self.nt))
        for axis in range(3):
            angular = [self.angular(theta, axis, j) for j in range(3)]
            for m, (i, j) in enumerate(orders):
                out[:, axis] += ((gradients[:, m, axis, None] * radial[i])[:, :, None]
                                 * angular[j][:, None, :])
        return out.reshape(n, self.size)


def load_charts(o, cfg):
    oldcfg = json.loads(o.capacity_config.read_bytes())
    donorcfg = json.loads(o.donor_config.read_bytes())
    basecfg = json.loads(o.base_config.read_bytes())
    options = json.loads(o.fifteen_config.read_bytes())['candidates'][3]
    with np.load(o.state, allow_pickle=False) as f:
        state = {k: f[k] for k in ('r_nodes','green_regular_nodes','phase_periodic_nodes','controls')}
    D = base.donor.base.Donors(o, donorcfg)
    material = base.donor.g.Complete(D, state['controls'], donorcfg)
    with np.load(o.prior_frozen, allow_pickle=False) as f:
        z, total, window, clock0 = f['controls'], float(f['meridian']), f['window'], f['inherited_clock']
    with np.load(o.coarse, allow_pickle=False) as f:
        clock = f['controls']
    with np.load(o.failed, allow_pickle=False) as f:
        failed = f['controls']
    with np.load(o.capacity_working, allow_pickle=False) as f:
        direction = f['coefficients']
    S = base.parent.WaistSpace(total, basecfg, clock, failed, material, state,
                               base.donor.OriginalWaist(96), options)
    S.window = window
    if abs(material.total-total)>1e-13 or not np.array_equal(S.clock0, clock0):
        raise ValueError('different original material sphere')
    family = base.PhysicalFamily(S, z, oldcfg['design'])
    data = []
    for key in ('coarse', 'fine', 'old_field', 'prior_field', 'capacity_field'):
        with np.load(getattr(o,key), allow_pickle=False) as f:
            k = 'position_jets_in_original_labels' if key in ('coarse','fine') else 'original_position_jets'
            data.append((f['original_t'], f['original_u'], f[k]))
    return family, direction, data


def coordinates(family, direction, data, amount):
    result = []
    for t, u, raw in data:
        tt = t if t.ndim==2 else t[:,None]
        _, g = family.material(raw,tt,u[None,:],amount*direction)
        result.append((g['s'],g['clock'],g['Y'],g['ref']))
    return result



def pole_certificate(family):
    """Rational Taylor bounds for the old finite pole using its own Bernstein cell."""
    Q=Fraction.from_float
    S=family.S; mat=S.mat
    spline=mat.disk.s
    cell=np.asarray(spline.c[:,-1])
    width=Q(float(spline.x[-1]))-Q(float(spline.x[-2]))
    if width<=0 or len(cell)!=6:raise ValueError('bad last scalar cell')
    if any(np.any(cell[-j,1:]!=0) for j in (1,2)) or cell[-1,0]!=cell[-2,0]:
        raise ValueError('pole is not a common zero angular and radial trace')
    if np.any(cell[-3,4::2]!=0):
        raise ValueError('non-quadratic even angular pole jet')
    R2=2*Q(float(cell[-1,0].real))
    if not Fraction(1259,1000)**2<R2<Fraction(1261,1000)**2:
        raise ValueError('different physical pole height')
    g=S.state['green_regular_nodes'][0]
    if np.ptp(g)!=0:raise ValueError('nonconstant stored pole regular field')
    x=2*Q(float(g[0]));T=Q(float(mat.total))
    if abs(x)>8:raise ValueError('pole exponential bound needs a longer tail')
    term=Fraction(1);lo=term
    for n in range(1,96):
        term=term*x/n;lo+=term
    hi=lo+3**8*abs(term*x/96)
    alpha=[4*R2*v/T**2 for v in (lo,hi)]
    if not Fraction(103,100)<alpha[0]<=alpha[1]<Fraction(104,100):
        raise ValueError('wrong physical slope scale at the old pole')
    def trace(j):
        return 20*(Q(float(cell[-1,j].real))-2*Q(float(cell[-2,j].real))+
                   Q(float(cell[-3,j].real)))/width**2
    c0,c2=trace(0),trace(2)
    # Real two-mirror projection cancels sin(2u) and all odd harmonics.
    wx,wy=c0+c2,c0-c2
    if max(wx,wy)>=alpha[0]:raise ValueError('old positive pole not certified')
    bounds=[]
    for wt in (wx,wy):
        vals=[(1-wt/a)/H for a in alpha for H in (Fraction(1259,1000),Fraction(1261,1000))]
        bounds.append([min(vals),max(vals)])
    small,large=min(bounds[0][0],bounds[1][0]),max(bounds[0][0],bounds[1][0])
    if not small>Fraction(21,100) or not large>2:
        raise ValueError('old pole positive-curvature margins were not reproduced')
    if bounds[0][0]>bounds[1][1]:strong=0
    elif bounds[1][0]>bounds[0][1]:strong=1
    else:raise ValueError('old Cartesian strong axis not distinguishable')
    # Choose an exact dyadic for the new cylinder. Its curvature is independent of
    # the old radius interpolation and stays within the physically observed pole range.
    k=2.;H=float(mat.z[-1])
    if not 1.25<H<1.27:raise ValueError('different cap height')
    return dict(old_scalar_cell_width_dyadic=str(width),old_pole_R_squared=str(R2),
        old_original_G0_dyadic=str(x/2),old_angular_wtt_axes=list(map(str,(wx,wy))),
        alpha_between=['1.03','1.04'],principal_lower_bounds=['.21','2'],
        principal_bounds_display=[[float(a),float(b)] for a,b in bounds],
        old_K_lower='21/50',strong_axis=strong,cylinder_k_exact=2,cylinder_height=H)


from decimal import Decimal, localcontext


class Enclosure:
    """Closed decimal interval, with an extra outward ulp after every operation."""
    def __init__(self,lo,hi=None):
        self.lo=lo
        self.hi=lo if hi is None else hi

    @classmethod
    def of(cls,x):
        if isinstance(x,cls):return x
        if isinstance(x,Fraction):
            d=Decimal(x.numerator)/Decimal(x.denominator)
            return cls(d.next_minus(),d.next_plus())
        if isinstance(x,(np.floating,float)):return cls(Decimal.from_float(float(x)))
        return cls(Decimal(x))

    def __add__(self,other):
        b=self.of(other)
        return Enclosure((self.lo+b.lo).next_minus(),(self.hi+b.hi).next_plus())
    __radd__=__add__

    def __neg__(self):return Enclosure(self.hi.copy_negate(),self.lo.copy_negate())

    def __sub__(self,other):return self+(-self.of(other))

    def __rsub__(self,other):return self.of(other)+(-self)

    def __mul__(self,other):
        b=self.of(other);v=[i*j for i in (self.lo,self.hi) for j in (b.lo,b.hi)]
        return Enclosure(min(v).next_minus(),max(v).next_plus())
    __rmul__=__mul__

    def __truediv__(self,other):
        b=self.of(other)
        if b.lo<=0<=b.hi:raise ValueError('interval divisor contains zero')
        return self*Enclosure((Decimal(1)/b.hi).next_minus(),(Decimal(1)/b.lo).next_plus())

    def __rtruediv__(self,other):return self.of(other)/self

    def exp(self):return Enclosure(self.lo.exp().next_minus(),self.hi.exp().next_plus())

    def log(self):return Enclosure(self.lo.ln().next_minus(),self.hi.ln().next_plus())

    def magnitude(self):return max(self.lo.copy_abs(),self.hi.copy_abs())

    def pair(self):return [str(self.lo),str(self.hi)]


def metric_spline(knots,co):
    fields=[];k=list(knots);v=list(co)
    for degree in (3,2,1):
        fields.append((degree,k,v))
        if degree>1:
            v=[degree*(v[i+1]-v[i])/(k[i+degree+1]-k[i+1]) for i in range(len(v)-1)]
            k=k[1:-1]
    return fields


def metric_spline_read(fields,span,x,j):
    d,k,c=fields[j];m=span-j
    w=[Enclosure.of(c[m-d+i]) for i in range(d+1)]
    for h in range(1,d+1):
        for i in range(d,h-1,-1):
            ix=m-d+i
            alpha=(x-Enclosure.of(k[ix]))/(k[ix+d-h+1]-k[ix])
            w[i]=w[i-1]+alpha*(w[i]-w[i-1])
    return w[d]


def intrinsic_screen(family,cert):
    Q=Fraction.from_float;S=family.S;T=Q(float(S.T));left=Q(float(S.left))
    right=Q(float(S.right));width=right-left
    knots=[Q(float(t)) for t in S.knots]
    a,b=S.split(family.z)[-2:]
    spl=[metric_spline(knots,[Fraction(0)]*3+[Q(float(v)) for v in z]+[Fraction(0)]*3)
         for z in (a,b)]
    if any(len(v[0][2])!=len(knots)-4 for v in spl):raise ValueError('reference coefficient count')
    with localcontext() as ctx:
        ctx.prec=56
        log0=Enclosure.of(float(S.pole)).log()
        log_np=Decimal.from_float(float(np.log(S.pole)))
        lg=Enclosure(min(log0.lo,log_np),max(log0.hi,log_np))
        T0=Enclosure.of(T);sq=Enclosure.of(width)
        # Both exact proposed poles have positions ±H*ez in every surviving carrier.
        H=Q(float(cert['cylinder_height']))
        B=Enclosure.of(5/H);B2=B*B
        def values(x,m):
            w=x*x*x*(10+x*(-15+6*x))
            wd=30*x*x*(1-x)*(1-x)/sq
            wdd=60*x*(1-x)*(1-2*x)/(sq*sq)
            s=left+sq*x
            h=1+w*(T0-s-1);hd=wd*(T0-s-1)-w;hdd=wdd*(T0-s-1)-2*wd
            A=lg*w+metric_spline_read(spl[0],m,x,0)
            Ad=lg*wd+metric_spline_read(spl[0],m,x,1)/sq
            Z=lg*w+metric_spline_read(spl[1],m,x,0)
            Zd=lg*wd+metric_spline_read(spl[1],m,x,1)/sq
            Zdd=lg*wdd+metric_spline_read(spl[1],m,x,2)/(sq*sq)
            f=(Z/2).exp();p=h*f;ps=f*(hd+h*Zd/2)
            K=(-A).exp()*(-hdd/h-(Zd-Ad/2)*hd/h-Zdd/2-Zd*(Zd-Ad)/4)
            return s,p,ps,K
        TV=Enclosure.of(0);probes=[];cells=0;maxabs=Decimal(0)
        bounds={'minimum':None,'maximum':None}
        for m,(l,r) in enumerate(zip(knots[:-1],knots[1:])):
            if l==r:continue
            n=64
            for j in range(n):
                x0=l+(r-l)*j/n;x1=l+(r-l)*(j+1)/n
                probe=(x0+x1)/2
                box=Enclosure(Enclosure.of(x0).lo,Enclosure.of(x1).hi)
                _,_,ps_all,k_all=values(box,m)
                TV=TV+Enclosure.of(width*(x1-x0))*Enclosure(ps_all.magnitude())
                maxabs=max(maxabs,k_all.magnitude())
                s,p,_,K=values(Enclosure.of(probe),m)
                point=dict(x=str(probe),s=s.pair(),K=K.pair(),p=p.pair(),total_variation_upper=str(TV.hi))
                if bounds['minimum'] is None or K.hi<Decimal(bounds['minimum']['K'][1]):bounds['minimum']=point
                if bounds['maximum'] is None or K.lo>Decimal(bounds['maximum']['K'][0]):bounds['maximum']=point
                # J(waist)=1 for the actual unit-speed convex retained waist
                # with exterior horizontal normal. Tag this sharper assumption
                # separately from the radius-only Gaussian test.
                absfail=K.lo>B2.hi or K.hi < -B2.hi
                avgleft=p*K;avgright=B*(1+B*TV)
                avgfail=K.lo>0 and avgleft.lo>avgright.hi
                if absfail or avgfail:
                    probes.append(dict(**point,pole_radius_only_exclusion=absfail,
                        waist_mean_exclusion=avgfail,p_K=avgleft.pair(),mean_ceiling=avgright.pair()))
                cells+=1
        scope=('The radius-only test uses the two actual poles to bound D from below. '
               'The optional Codazzi gate uses the signed unit-turning waist normal. '
               'Finite point violations are directed. A lack of point violations does not prove existence.')
        return dict(decided_radius_only=any(q['pole_radius_only_exclusion'] for q in probes),
            signed_waist_mean_witnesses=sum(q['waist_mean_exclusion'] for q in probes),
            D_lower_two_poles=str(2*H),B_upper=B.pair(),B_squared_upper=B2.pair(),
            covered_active_cells=cells,extrema_points=bounds,whole_active_abs_K_upper=str(maxabs),
            outside_active_K=0,total_variation_active_upper=str(TV.hi),witness_count=len(probes),
            first_two_witnesses=probes[:2],first_radius_only=next((q for q in probes if q['pole_radius_only_exclusion']),None),
            first_waist_mean=next((q for q in probes if q['waist_mean_exclusion']),None),scope=scope)


def receiver(s,u,total,ref_scale,certificate):
    """The complete flat-metric cylinder disk and all its true material derivatives."""
    s,u=np.broadcast_arrays(s,u)
    root=np.sqrt(ref_scale);r=root*(total-s)
    co,si=np.cos(u),np.sin(u)
    rs=np.full_like(s,-root)
    x=[r*co,rs*co,-r*si,np.zeros_like(s),-rs*si,-r*co]
    y=[r*si,rs*si,r*co,np.zeros_like(s),rs*co,-r*si]
    curved=certificate['strong_axis'];flat=1-curved
    v=(x,y)[curved];a=(x,y)[flat]
    k=certificate['cylinder_k_exact'];h=certificate['cylinder_height']
    cv,sv=np.cos(k*v[0]),np.sin(k*v[0])
    ret=np.zeros((6,*s.shape,3))
    ret[...,flat]=np.stack(a);ret[0,...,curved]=sv/k
    ret[0,...,2]=h-2*np.sin(k*v[0]/2)**2/k
    for m in (1,2):
        ret[m,...,curved]=cv*v[m];ret[m,...,2]=-sv*v[m]
    for m,i,j in ((3,1,1),(4,1,2),(5,2,2)):
        ret[m,...,curved]=cv*v[m]-k*sv*v[i]*v[j]
        ret[m,...,2]=-sv*v[m]-k*cv*v[i]*v[j]
    return ret


def cylinder_join(layout,total,ref_scale,certificate,start,end):
    s,u,Y,ref=layout
    a,b=start*total,end*total
    W=receiver(s,u,total,ref_scale,certificate)
    x=np.clip((s-a)/(b-a),0.,1.)
    q=x**3*(10+x*(-15+6*x))
    v=30*x**2*(1-x)**2/(b-a)
    acc=60*x*(1-x)*(1-2*x)/(b-a)**2
    G=W-Y
    J=Y+q[None,...,None]*G
    J[1]+=v[...,None]*G[0]
    J[3]+=2*v[...,None]*G[1]+acc[...,None]*G[0]
    J[4]+=v[...,None]*G[2]
    inside=s>=b;J[:,inside]=W[:,inside]
    return (s,u,J,ref)


def pole_read(layout,total,end):
    s,u,W,ref=layout
    M,e,k,h,r=poses.geometry(W,ref)
    sel=s>=end*total
    if not sel.any():raise ValueError('no independent true polar stations')
    idx=np.unravel_index(np.argmax(np.where(sel,e,-np.inf)),e.shape)
    return dict(absolute_max_fixed_error=float(e[idx]),s_theta=[float(s[idx]),float(u[idx])],
        count=int(sel.sum()),max_abs_curvature=float(np.max(k[sel])),
        min_support=float(np.min(h[sel])),max_radius=float(np.max(r[sel])))


def geometric_defect(p):
    return max(0.,p['curvature_budget'],-p['support_margin']/.30)


def receiver_choice(space,layouts,total,ref_scale,cert,opt):
    trials=[];options=[]
    for start in opt['receiver_transition_starts']:
        new=[cylinder_join(q,total,ref_scale,cert,start,opt['support_right_fraction']) for q in layouts]
        initial,pool,_=measured(space,np.zeros(space.size),new,1.)
        err=pool['maximum_sample_fixed_metric'];bad=geometric_defect(pool)
        trials.append(dict(start_fraction=start,five=pool,defect=bad))
        options.append(((bad>0,bad if bad>0 else err,err),start))
    _,start=min(options)
    new=[cylinder_join(q,total,ref_scale,cert,start,opt['support_right_fraction']) for q in layouts]
    return start,new,trials


def spectral(jet, ref):
    X,T,U,A,B,C = jet
    nraw = np.cross(U,T)
    area = np.linalg.norm(nraw,axis=-1)
    if np.min(area)<1e-13:
        raise ValueError('singular sampled surface')
    N = nraw/area[...,None]
    shape = T.shape[:-1]+(2,2)
    G = np.stack((dot(T,T),dot(T,U),dot(T,U),dot(U,U)),axis=-1).reshape(shape)
    II = np.stack((dot(N,A),dot(N,B),dot(N,B),dot(N,C)),axis=-1).reshape(shape)
    Cinv = np.linalg.inv(np.linalg.cholesky(G))
    k, vv = np.linalg.eigh(Cinv @ II @ np.swapaxes(Cinv,-1,-2))
    kv = np.swapaxes(Cinv,-1,-2) @ vv
    invref = np.moveaxis(1/np.sqrt(ref),0,-1)
    err, ev = np.linalg.eigh(G*invref[...,None,:]*invref[..., :,None]-np.eye(2))
    ev = invref[..., :,None]*ev
    rad = np.linalg.norm(X,axis=-1)
    return dict(metric=err, ev=ev, curvature=k, kv=kv, norm=N, area=area,
                radius=rad, support=dot(X,N))


def row_data(jet, ref, rho, kind, index, pack):
    # Coordinates are flattened only after the actual six jets have been evaluated.
    X,T,U,A,B,C = (r.reshape(-1,3)[index] for r in jet)
    N = pack['norm'].reshape(-1,3)[index]
    area = pack['area'].ravel()[index]
    grad = np.zeros((len(index),6,3))
    if kind in ('radius','support'):
        if kind=='radius':
            value = .2*pack['radius'].ravel()[index]/rho-1
            grad[:,0] = .2/rho * X/np.linalg.norm(X,axis=-1)[:,None]
        else:
            value = 1 - pack['support'].ravel()[index]/rho
            grad[:,0] = -N/rho
            h = -(X-dot(X,N)[:,None]*N)/(rho*area[:,None])
            grad[:,1] = np.cross(h,U)
            grad[:,2] = np.cross(T,h)
        return value,grad
    band = 'metric' if kind.startswith('m') else 'curvature'
    j = int(kind[-1])
    val = pack[band].reshape(-1,2)[index,j]
    q = pack['ev' if band=='metric' else 'kv'].reshape(-1,2,2)[index,:,j]
    a,b = q[:,0,None],q[:,1,None]
    tangent = a*T+b*U
    if band=='metric':
        grad[:,1] = 2*a*tangent
        grad[:,2] = 2*b*tangent
        factor = np.where(val>=0,1.,-1.)
        return abs(val),grad*factor[:,None,None]
    sec = a*a*A+2*a*b*B+b*b*C
    h = (sec-dot(N,sec)[:,None]*N)/area[:,None]
    grad[:,1] = np.cross(h,U)-2*(val[:,None]*a)*tangent
    grad[:,2] = np.cross(T,h)-2*(val[:,None]*b)*tangent
    grad[:,3] = a*a*N
    grad[:,4] = 2*a*b*N
    grad[:,5] = b*b*N
    factor = rho*np.where(val>=0,1.,-1.)
    return rho*abs(val)-1,grad*factor[:,None,None]


def extrema(pack, rho):
    return dict(m0=abs(pack['metric'][...,0]),m1=abs(pack['metric'][...,1]),
                k0=rho*abs(pack['curvature'][...,0])-1,k1=rho*abs(pack['curvature'][...,1])-1,
                radius=.2*pack['radius']/rho-1,support=1-pack['support']/rho)


def witness_stations(path, expected):
    with np.load(path,allow_pickle=False) as f:
        s,A,b,table = (f[k] for k in ('rings','mixed_matrices','mixed_rhs','station_table'))
    if not np.array_equal(s,table[:,0]) or A.shape!=(*b.shape,7) or len(s)!=len(b):
        raise ValueError('bad three-dimensional mixed system')
    if abs(table[:,7].max()-expected)>1e-10:
        raise ValueError('parent mixed dual is not the filed value')
    # Read only the precomputed witness strengths to choose extra radial stations.
    picks=np.argsort(table[:,7])[-8:][::-1]
    return s[picks],table[picks,7]

def sample_indices(values,s,theta,witness,opt):
    # Take the global extrema, angularly diverse regional extrema, and maxima
    # on the previously observed rigid-ring witness stations.
    flat=values.ravel()
    take=min(opt['active_peak_count'],flat.size)
    chosen=list(np.argpartition(flat,-take)[-take:])
    ss,uu=s.ravel(),theta.ravel()
    si=np.minimum(opt['radial_bins']-1,((ss-ss.min())/(np.ptp(ss)+1e-15)*opt['radial_bins']).astype(int))
    ui=np.minimum(opt['angular_bins']-1,((uu%(2*np.pi))/(2*np.pi)*opt['angular_bins']).astype(int))
    group=si*opt['angular_bins']+ui
    for k in np.unique(group):
        ids=np.flatnonzero(group==k)
        chosen.append(ids[np.argmax(flat[ids])])
    near=opt['witness_halfwidth']
    for mid in witness:
        ids=np.flatnonzero(abs(ss-mid)<near)
        if ids.size: chosen.append(ids[np.argmax(flat[ids])])
    return np.unique(chosen)


def measured(space,c,layouts,rho,with_state=False):
    rows=[];sets=[]
    for s,u,W,ref in layouts:
        J=W+space.apply(c,s,u)
        val=extrema(spectral(J,ref),rho)
        on=(s<space.lo)|(s>space.hi)
        row,arrays=poses.compact(J,ref,s,u,on,W)
        row['fixed_rho_signed']=dict((k,float(v.max())) for k,v in val.items() if k[0]!='m')
        rows.append(row)
        if with_state: sets.append((s,u,J,ref))
    return rows,poses.pool(rows),sets


def build_rows(space,c,layouts,rho,witness,opt):
    jac=[];values=[];metric=[];counts={};cache=[]
    for s,u,W,ref in layouts:
        jet=W+space.apply(c,s,u)
        pack=spectral(jet,ref)
        vals=extrema(pack,rho)
        cache.append((s,u,jet,ref,pack,vals))
        for kind,v in vals.items():
            ids=sample_indices(v,s,u,witness,opt)
            if kind[0]!='m':ids=ids[v.ravel()[ids]>-opt['geometry_activation']]
            if not len(ids):continue
            v0,grad=row_data(jet,ref,rho,kind,ids,pack)
            mat=space.rows(s.ravel()[ids],u.ravel()[ids],grad)
            jac.append(mat);values.extend(v0);metric.extend([kind[0]=='m']*len(ids))
            counts[kind]=counts.get(kind,0)+len(ids)
    return (np.vstack(jac),np.asarray(values),np.asarray(metric)),cache,counts


def separated(space,cache,rho,direction,level,limit,geometry_limit=0.):
    # Re-evaluate every stored point and both signs of the 2x2 metric/shape
    # pencils in the linearized six-jet model. Eigenvector crossings need
    # new Rayleigh directions at the old base even when old eigenvalues tie.
    added=[]; worst=0.;bykind={}
    for s,u,J,ref,pack,vals in cache:
        K=space.apply(direction,s,u)
        X,T,U,A,B,C=J;Y,V,W,E,F,G=K
        N=pack['norm'];ar=pack['area'];dc=np.cross(W,T)+np.cross(U,V)
        dN=(dc-dot(N,dc)[...,None]*N)/ar[...,None]
        DD=np.stack((2*dot(T,V),dot(T,W)+dot(U,V),dot(T,W)+dot(U,V),2*dot(U,W)),-1)
        size=s.shape+(2,2)
        DD=DD.reshape(size)
        I=np.stack((dot(T,T),dot(T,U),dot(T,U),dot(U,U)),-1).reshape(size)
        ii=np.stack((dot(N,A),dot(N,B),dot(N,B),dot(N,C)),-1).reshape(size)
        dii=np.stack((dot(N,E)+dot(dN,A),dot(N,F)+dot(dN,B),
                       dot(N,F)+dot(dN,B),dot(N,G)+dot(dN,C)),-1).reshape(size)
        d=1/np.sqrt(np.moveaxis(ref,0,-1))
        mats=[('metric',((I+DD)*d[...,None,:]*d[..., :,None]-np.eye(2)))]
        # For |k|<=1/rho the equivalent PSD inequalities are I ±rho II >=0.
        # Normalize each using the original I, which stays fixed in this linearization.
        inv=np.linalg.inv(np.linalg.cholesky(I))
        for sign in (-1.,1.):
            Bmat=inv@(sign*rho*(ii+dii)-I-DD)@np.swapaxes(inv,-1,-2)
            mats.append(('shape'+str(int(sign)),Bmat))
        for kind,mat in mats:
            lam,vec=np.linalg.eigh(mat)
            for j in ((0,1) if kind=='metric' else (1,)):
                value=lam[...,j]
                crit=abs(value)-level if kind=='metric' else value-geometry_limit
                ids=np.flatnonzero(crit.ravel()>2e-5)
                if not ids.size:continue
                ids=ids[np.argsort(crit.ravel()[ids])[-limit:]]
                worst=max(worst,float(crit.ravel()[ids].max()))
                bykind[kind]=max(bykind.get(kind,0.),float(crit.ravel()[ids].max()))
                s0,u0=s.ravel()[ids],u.ravel()[ids]
                take=lambda v:v.reshape(-1,3)[ids]
                n=take(N);q=vec[..., :,j].reshape(-1,2)[ids]
                if kind=='metric':
                    q=q*d.reshape(-1,2)[ids]
                    sign=np.sign(value.ravel()[ids])
                else:
                    q=np.einsum('nij,nj->ni',np.swapaxes(inv,-1,-2).reshape(-1,2,2)[ids],q)
                    sign=float(int(kind[5:]))
                a,b=q[:,0,None],q[:,1,None]
                tang=a*take(T)+b*take(U);grad=np.zeros((len(ids),6,3))
                if kind=='metric':
                    grad[:,1]=2*sign[:,None]*a*tang;grad[:,2]=2*sign[:,None]*b*tang
                    v0=sign*(dot(tang,tang)-1)
                else:
                    sec=a*a*take(A)+2*a*b*take(B)+b*b*take(C)
                    pre=(sec-dot(sec,n)[:,None]*n)/ar.ravel()[ids,None]
                    grad[:,1]=sign*rho*np.cross(pre,take(U))-2*a*tang
                    grad[:,2]=sign*rho*np.cross(take(T),pre)-2*b*tang
                    grad[:,3]=sign*rho*a*a*n;grad[:,4]=2*sign*rho*a*b*n;grad[:,5]=sign*rho*b*b*n
                    v0=sign*rho*dot(n,sec)-dot(tang,tang)
                added.append((space.rows(s0,u0,grad),v0,np.full(len(ids),kind=='metric')))
        rad=pack['radius']
        for kind,val in [('radius',.2*(rad+dot(X,Y)/rad)/rho-1),
                         ('support',1-(pack['support']+dot(N,Y)+dot(X,dN))/rho)]:
            ids=np.flatnonzero(val.ravel()>geometry_limit+2e-5)
            if not ids.size:continue
            ids=ids[np.argsort(val.ravel()[ids])[-limit:]]
            excess=float(val.ravel()[ids].max())-geometry_limit;worst=max(worst,excess);bykind[kind]=max(bykind.get(kind,0.),excess)
            v0,grad=row_data(J,ref,rho,kind,ids,pack)
            added.append((space.rows(s.ravel()[ids],u.ravel()[ids],grad),v0,np.zeros(len(ids),bool)))
    return added,worst,bykind


def step(space,c,layouts,rho,witness,opt,trust,restore,metric_ceiling):
    (mat,v,met),cache,counts=build_rows(space,c,layouts,rho,witness,opt)
    floors=np.asarray(opt['coefficient_scales'])[None,:]
    scale=np.broadcast_to(floors,(3*space.nr,space.nt)).ravel()*trust
    history=[];last=None
    for iteration in range(opt['cut_iterations']):
        active=(~met) if restore else met
        lhs=np.where(met,metric_ceiling,0.) if restore else 0.
        A=np.column_stack((mat*scale[None,:],-active.astype(float)))
        sol=linprog(np.r_[np.zeros(space.size),1.],A_ub=A,b_ub=lhs-v,
                    bounds=[(-1.,1.)]*space.size+[(0.,None)],method='highs')
        if not sol.success:
            return None,dict(success=False,reason=sol.message,cuts=history,counts=counts)
        direction=scale*sol.x[:-1];level=float(sol.x[-1])
        added,missing,worst=separated(space,cache,rho,direction,metric_ceiling if restore else level,
            opt['add_per_kind_layout'],level if restore else 0.)
        history.append(dict(lp_objective=level,missing=missing,worst=worst,rows=len(v)))
        last=direction
        if not added:break
        if iteration+1<opt['cut_iterations']:
            mat=np.vstack([mat]+[q[0] for q in added]);v=np.r_[v,np.concatenate([q[1] for q in added])]
            met=np.r_[met,np.concatenate([q[2] for q in added])]
    return last,dict(success=True,cuts=history,counts=counts,first_direction_linf=float(np.max(abs(last))))


def store_field(path,space,c,layout,rho):
    s,u,W,ref=layout;Y=W+space.apply(c,s,u)
    basis,err,k,h,r=poses.geometry(Y,ref)
    return base.old.record(path,material_s=s,longitude=u,new_physical_jets=Y,frozen_reference=ref,
                           radius=r,curvature=k,support=h,relative_metric_error=err,metric=basis,
                           correction=c,reference_radius=rho)


def main():
    ap=argparse.ArgumentParser()
    required=('config','out','capacity-config','capacity-working','capacity-field','old-field',
              'prior-frozen','prior-field','coarse','fine','failed','shoulder','disk','state','donor-config',
              'fifteen-config','base-config','pose-return','original-projection','blend-projection')
    for k in required:ap.add_argument('--'+k,type=Path,required=True)
    o=ap.parse_args();cfg=json.loads(o.config.read_bytes());opt=cfg['design'];out=o.out
    out.mkdir(exist_ok=True,parents=True);tic=time.perf_counter_ns()
    rep=dict(status='entered',old_shape_fits=0,old_ring_velocity_solves=0,old_Green_solves=0,
             old_donor_ODEs=0,families={})
    def save():
        rep['science_ns']=time.perf_counter_ns()-tic
        tmp=out/'summary.tmp';tmp.write_text(json.dumps(rep,allow_nan=False)+'\n');tmp.replace(out/'summary.json')
    save()
    try:
        for key,sha in cfg['inputs'].items():
            if base.old.digest(getattr(o,key))!=sha:raise ValueError('different input '+key)
        past=json.loads(o.pose_return.read_bytes())
        if past['selected_safe_axis_blend']!=.25 or past['status']!='complete':raise ValueError('different actual parent')
        family,direction,data=load_charts(o,cfg);space=Space(family.S.T,opt)
        cert=pole_certificate(family);rep['old_and_new_exact_polar_data']=cert
        T,scale2=family.S.T,family.S.pole
        tail=opt['support_right_fraction'];qrad=np.sqrt(scale2)*T*(1-tail)
        if abs(tail*T-family.S.right)>3e-14 or not 0<qrad<.25:
            raise ValueError('receiver does not start at the frozen flat target disk')
        rep['entire_cylinder_disk']=dict(material_radius=qrad,global_absolute_curvature=2.,
            normal_offset_open_radius=.5,support_lower=cert['cylinder_height']*np.cos(2*qrad),
            origin_radius_upper=np.hypot(cert['cylinder_height'],qrad),
            intrinsic_metric='Exactly dx^2+dy^2; both full polar disks, in the same frozen coordinates.')
        sc=intrinsic_screen(family,cert)
        rep['intrinsic_preflight']=sc
        ra,rb=family.S.split(family.z)[-2:]
        rep['frozen_reference_source']=base.old.record(out/'fixed-reference-for-directed-screen.npz',
            knots=family.S.knots,coefficient_a=ra,coefficient_b=rb,active=[family.S.left,family.S.right],
            meridian=T,polar_scale_squared=scale2,poles=[-cert['cylinder_height'],cert['cylinder_height']])
        save()
        if sc['decided_radius_only'] or sc['signed_waist_mean_witnesses']:
            rep.update(status='complete',outcome='fixed reference excluded before the nonrigid shape fits',
                new_LP_solves=0,processed_cartesian_candidates=0)
            save();print('NONRIGID_LATITUDE_RETURN',json.dumps(rep),flush=True);return
        if not space.lo>family.S.opt['t0']+2e-4:raise ValueError('new controls touch a protected waist collar')
        # At the new independent original-angle/radial layout restore the actual
        # donor functions and actual inverse label, without interpolating old XYZ.
        fresh,inverse_error=base.fresh_layout(family.S,family.z,opt['held_radii'],opt['held_angles'])
        rep['new_inverse_error']=inverse_error
        for tag,amt,path in [('eighteen',0.,o.original_projection),('positive-blend',.25,o.blend_projection)]:
            parent=past['families'][tag]
            if parent['held_projection']['sha256']!=base.old.digest(path):raise ValueError('projection digest')
            ws,strength=witness_stations(path,parent['held_mixed_capacity']['peak_bounded_mixed_dual'])
            layouts=coordinates(family,direction,data,amt)
            one_old=coordinates(family,direction,[fresh],amt)[0]
            zero=np.zeros(space.size)
            _,oldpool,_=measured(space,zero,layouts,1.)
            filed=parent['states']['unchanged']['five_grid_geometry']
            if max(abs(oldpool[k]-filed[k]) for k in filed)>2e-9:raise ValueError('original five-grid replay failed')
            old_polar=[pole_read(z,T,tail) for z in layouts+[one_old]]
            joinstart,layouts,receivers=receiver_choice(space,layouts,T,scale2,cert,opt)
            one=cylinder_join(one_old,T,scale2,cert,joinstart,tail)
            new_polar=[pole_read(z,T,tail) for z in layouts+[one]]
            _,seedpool,_=measured(space,zero,layouts,1.)
            R=.2*seedpool['maximum_sample_radius']
            cap=min(1/seedpool['maximum_sample_curvature'],seedpool['minimum_sample_support'])
            rho=np.sqrt(R*cap) if cap>0 else R
            c=zero.copy()
            st=dict(amount=amt,rho=rho,hot_radii=ws.tolist(),actual_mixed_residuals=strength.tolist(),
                    replayed_geometry=oldpool,old_fixed_polar_footprint=old_polar,
                    new_exact_cylinder_grid_footprint=new_polar,cylinder_join_trials=receivers,
                    picked_join_start=joinstart,new_seed_geometry=seedpool,iterations=[])
            rep['families'][tag]=st;save()
            for it,trust in enumerate(opt['trust_sizes']):
                rows,before,_=measured(space,c,layouts,rho)
                oldbad=max(max(row['fixed_rho_signed'].values()) for row in rows)
                restore=oldbad>0;ceiling=before['maximum_sample_fixed_metric']+opt['restoration_metric_allowance']
                direction2,report=step(space,c,layouts,rho,ws,opt,trust,restore,ceiling)
                log=dict(step=it,trust=trust,linear=report,trials=[],objective=('geometry' if restore else 'fixed metric'),
                    previous_geometry_defect=oldbad)
                st['iterations'].append(log)
                if direction2 is None:save();continue
                log['direction']=base.old.record(out/f'{tag}-direction-{it}.npz',original=c,direction=direction2,
                    radial_knots=space.knots,frequencies=np.array(space.frequencies),rho=rho)
                save();candidates=[]
                for frac in opt['fractions']:
                    z=c+frac*direction2;rs,ms,_=measured(space,z,layouts,rho)
                    gmax=max(max(j['fixed_rho_signed'].values()) for j in rs)
                    passed=(gmax<oldbad-2e-8 and ms['maximum_sample_fixed_metric']<=ceiling) if restore else (
                        gmax<=0 and ms['maximum_sample_fixed_metric']<before['maximum_sample_fixed_metric']-2e-8)
                    log['trials'].append(dict(fraction=frac,pooled=ms,worst_fixed_geometry=gmax,accepted_by_gate=passed))
                    if passed:candidates.append(((gmax if restore else ms['maximum_sample_fixed_metric']),frac,z))
                if candidates:
                    _,log['selected_fraction'],c=min(candidates,key=lambda v:v[0])
                else:log['selected_fraction']=0.
                log['checkpoint']=base.old.record(out/f'{tag}-accepted-{it}.npz',coefficient=c,
                     radial_knots=space.knots,frequencies=np.array(space.frequencies),rho=rho)
                save()
            old_new,_,_=measured(space,zero,[one],rho)
            rs,ms,_=measured(space,c,layouts,rho)
            new,newpool,sets=measured(space,c,[one],rho,True)
            s,u,Y,ref=sets[0]
            st['final']=dict(five=ms,five_layouts=rs,independent_before=old_new[0],independent_after=new[0],
                independent_curvature_budget=newpool['curvature_budget'],
                independent_phase=poses.phase_pairs(poses.geometry(Y,ref)[0],u),
                field=store_field(out/f'{tag}-new-independent-physical-field.npz',space,c,one,rho),
                definition=base.old.record(out/f'{tag}-true-physical-definition.npz',
                   c=c,nineteenth_amount=amt,nineteenth_original=direction,eighteenth_controls=family.z,
                   selected_join=[joinstart,tail],receiver_curvature=2.,receiver_axis=cert['strong_axis'],
                   receiver_height=cert['cylinder_height'],reference_pole_scale_squared=scale2,meridian=T,
                   radial_knots=space.knots,frequencies=np.array(space.frequencies),rho=rho))
            save()
        rep['status']='complete';save();print('NONRIGID_LATITUDE_RETURN',json.dumps(rep),flush=True)
    except Exception as ex:
        rep.update(status='partial',error=repr(ex),traceback=traceback.format_exc());save();raise


if __name__=='__main__':
    main()
