"""Fit a complete orbit mixture and a bounded material angular diffeomorphism on one returned sphere."""
import argparse
import hashlib
import json
import time
import traceback
from fractions import Fraction
from pathlib import Path

import numpy as np
from scipy.interpolate import BSpline
from scipy.optimize import least_squares
from scipy.sparse import csr_matrix, eye, vstack

END = .30912791102249393 + 1.62
R = .306
AXIS = np.array([1., 1., .23])
FIELDS = ('X', 'Xt', 'Xu', 'Xtt', 'Xtu', 'Xuu')


def dot(a, b):
    return np.einsum('...i,...i->...', a, b)


def norm(a):
    return np.sqrt(dot(a, a))


def metadata(path):
    return dict(name=path.name, bytes=path.stat().st_size,
                sha256=hashlib.sha256(path.read_bytes()).hexdigest())


def checked(folder, ref):
    path = folder/ref['name']
    if metadata(path) != ref:
        raise ValueError('Changed input '+ref['name'])
    return path


def record(path, **fields):
    tmp = path.with_suffix('.tmp.npz')
    np.savez_compressed(tmp, **fields)
    tmp.replace(path)
    return metadata(path)


def serial(x):
    if isinstance(x, np.ndarray):
        return x.tolist()
    if isinstance(x, np.generic):
        return x.item()
    raise TypeError(type(x).__name__)


class Basis:
    def __init__(self, cfg):
        self.cut = cfg['cut']
        self.end = END
        self.donors = np.asarray(cfg['orbit_indices'], dtype=int)
        self.freq = 2*np.arange(1, cfg['label_modes']+1)
        self.per = len(self.donors)+len(self.freq)
        self.knots = np.r_[[self.cut]*4, cfg['breaks'], [END]*4]
        self.size = len(self.knots)-4
        self.channels = np.eye(self.size)
        # Zero on the first open interval and constant on the final open interval.
        # Four repeated equal end controls make this an actual open collar.
        self.active = self.size-7
        self.mapping = np.zeros((self.size, self.active))
        self.mapping[4:self.size-3] = np.eye(self.active)
        self.mapping[-3:, -1] = 1.
        self.B = BSpline(self.knots, self.mapping, 3, extrapolate=False)
        self.greville = np.array([self.knots[i+1:i+4].mean()
                                  for i in range(4, self.size-3)])
        if not (0<cfg['label_bound'] and len(self.freq)*cfg['label_bound']<1):
            raise ValueError('No continuous global orientation bound for the angular material')
        self.n = self.active*self.per-len(self.freq)

    def parameters(self, c):
        v = np.r_[np.asarray(c), np.zeros(len(self.freq))].reshape(self.active, self.per)
        f = v[:, :len(self.donors)]
        # Exact simplex coefficients. At s_k=0,1 the representation includes faces.
        rem = np.cumprod(1-f, axis=1)
        weights = f*np.c_[np.ones(self.active), rem[:, :-1]]
        labels = v[:, len(self.donors):].copy()
        labels[-1] = 0.
        return weights, labels

    def bounds(self, cfg):
        return (np.tile(np.r_[np.zeros(len(self.donors)),
                              np.full(len(self.freq), -cfg['label_bound'])], self.active)[:self.n],
                np.tile(np.r_[np.ones(len(self.donors)),
                              np.full(len(self.freq), cfg['label_bound'])], self.active)[:self.n])


class Orbit:
    def __init__(self, d, basis, take=None, angles=None):
        self.b = basis
        self.u = d['u'] if angles is None else d['u'][angles]
        self.n0 = len(d['u'])
        if self.n0 % 96 or not np.allclose(d['u'], np.arange(self.n0)*2*np.pi/self.n0, atol=1e-13, rtol=0):
            raise ValueError('Source angles have changed')
        take = slice(None) if take is None else take
        keep = slice(None) if angles is None else angles
        self.t, self.p = d['t'][take], d['p'].ravel()[take]
        if self.t.min()<basis.cut-1e-12 or self.t.max()>=END or self.p.min()<=0:
            raise ValueError('Unrecognized nonpolar material interval')
        tt = np.maximum(self.t, basis.cut)
        self.B = np.array([basis.B(tt, nu=i) for i in range(3)])
        self.jets = np.stack([d[name][take][:, keep] for name in FIELDS])
        self.pole = d['pole']
        self.ps = d['pole_cartesian_stretches'].ravel()
        self.pk = d['pole_shape'].ravel()
        self.rad = np.stack([np.cos(self.u), np.sin(self.u), np.zeros_like(self.u)], axis=-1)
        self.tan = np.stack([-np.sin(self.u), np.cos(self.u), np.zeros_like(self.u)], axis=-1)
        self.mer = []
        for j in basis.donors:
            ids = (np.array([j, -j, 48+j, 48-j])*self.n0//96) % self.n0
            alpha = d['u'][ids]
            er = np.stack((np.cos(alpha), np.sin(alpha)), axis=-1)
            vals = []
            for name in ('X', 'Xt', 'Xtt'):
                v = d[name][take][:, ids]
                rho = (v[..., 0]*er[:, 0]+v[..., 1]*er[:, 1]).mean(axis=1)
                vals.append(np.stack((rho, v[..., 2].mean(axis=1)), axis=-1))
            self.mer.append(vals)
        self.mer = np.asarray(self.mer)  # donor, derivative order, time, radius/height
        a = self.u[:, None]*basis.freq
        self.harm = (np.sin(a)/basis.freq, np.cos(a), -basis.freq*np.sin(a))

    def shape(self, c, full=False):
        w, h = self.b.parameters(c)
        w, h = self.B@w, self.B@h
        left = 1-w[0].sum(1)
        X, Xt, Xu, Xtt, Xtu, Xuu = self.jets
        rz = np.einsum('tj,jstc->stc',w[0],self.mer)
        rz1 = np.einsum('tj,jstc->stc',w[1],self.mer)
        rz2 = np.einsum('tj,jstc->stc',w[2],self.mer)
        def lift(v):
            a = v[:, 0, None, None]*self.rad
            a[..., 2] = v[:, 1, None]
            return a
        def mul(v, y):
            return v[:, None, None]*y
        wd = -w[1].sum(1)
        X = mul(left,X)+lift(rz[0])
        Yt = mul(left,Xt)+mul(wd,self.jets[0])+lift(rz[1]+rz1[0])
        Yu = mul(left,Xu)+mul(rz[0,:,0],self.tan[None])
        Ytt = (mul(left,Xtt)+mul(2*wd,Xt)-mul(w[2].sum(1),self.jets[0])
               +lift(rz[2]+2*rz1[1]+rz2[0]))
        Ytu = mul(left,Xtu)+mul(wd,Xu)+mul(rz[1,:,0]+rz1[0,:,0],self.tan[None])
        Yuu = mul(left,Xuu)-mul(rz[0,:,0],self.rad[None])
        # At these original sample labels theta is generally nonuniform.
        # The inverse function theorem gives derivatives at fixed new material theta.
        sh,ch,dd = self.harm
        theta = self.u+h[0]@sh.T
        at = h[1]@sh.T
        au = 1+h[0]@ch.T
        att = h[2]@sh.T
        atu = h[1]@ch.T
        auu = h[0]@dd.T
        if au.min()<=0:
            raise ValueError('Angular diffeomorphism lost')
        v = -at/au
        U = Yu/au[...,None]
        T = Yt+v[...,None]*Yu
        # Curvature/support are invariant under angular relabelling. Use the native
        # physical tensors during optimization, and explicitly export all six new jets.
        Nt = np.cross(Yu,Yt)
        area = norm(Nt)
        if area.min()<1.e-13:
            raise ValueError('Nonpolar implementation encountered a singular chart')
        N = Nt/area[...,None]
        e,f,g = dot(T,T),dot(T,U)/self.p[:,None],dot(U,U)/self.p[:,None]**2
        I00,I01,I11 = dot(Yt,Yt),dot(Yt,Yu),dot(Yu,Yu)
        b00,b01,b11 = dot(N,Ytt),dot(N,Ytu),dot(N,Yuu)
        det = area**2
        H = (I00*b11+I11*b00-2*I01*b01)/(2*det)
        K = (b00*b11-b01**2)/det
        peak = abs(H)+np.sqrt(np.maximum(0,H*H-K))
        support = dot((X-R*N)*AXIS,N)
        out = dict(e=e, f=f, g=g, k=peak, flow=support, theta=theta, area=area/au,
                   Dminus=2*norm(X), austr=au, left=left, signed_angular_curvature=-b11/I11)
        if full:
            UU = (Yuu-auu[...,None]*U)/(au**2)[...,None]
            TU = (Ytu+v[...,None]*Yuu-(atu+v*auu)[...,None]*U)/au[...,None]
            TT = Ytt+2*v[...,None]*Ytu+(v*v)[...,None]*Yuu-(att+2*v*atu+v*v*auu)[...,None]*U
            out['jets'] = [X,T,U,TT,TU,UU]
            out['I'] = np.stack([I00,I01,I11],axis=-1)
            out['II'] = np.stack([b00,b01,b11],axis=-1)
            # This native angular normal curvature is unaffected by any change
            # to w'' at fixed (w,w'). The native material acceleration coefficient
            # for each donor is computed separately without spatial differentiation.
            out['angular_principal_gate'] = R*abs(b11)/I11
            out['wpp_coeff'] = np.stack([dot(lift(d[0])-self.jets[0],N) for d in self.mer],axis=-1)
        return out

    def pole_read(self,c):
        w,_ = self.b.parameters(c)
        w = w[-1]
        th = self.b.donors*(2*np.pi/96)
        s = self.ps
        second = self.pk*s**2
        weights = np.stack([np.cos(th)**2,np.sin(th)**2],axis=-1)
        new_s = (1-w.sum())*s+w@(weights@s)
        new_second = (1-w.sum())*second+w@(weights@second)
        if min(new_s)<=0:
            raise ValueError('Singular polar Cartesian jet')
        k = new_second/new_s**2
        ratio = (max(new_s)/min(new_s))**2
        return dict(stretch=new_s, k=k, phase=ratio-1, common=(ratio-1)/(ratio+1),
                    flow=.23*(float(self.pole[2])-R), Dminus=2*norm(self.pole))

def common_ring(e,f,g):
    # The two eigenvalues are with respect to diag(exp(z),exp(-z)).
    det = e*g-f*f
    if det.min()<=0:
        raise ValueError('A common clock meets a nonpositive metric')
    axial = .5*np.log(e/g)
    lo,hi = axial.min(),axial.max()
    for _ in range(45):
        z = (lo+hi)/2
        a,b = e*np.exp(-z),g*np.exp(z)
        d = np.hypot(a-b,2*f)
        upper = (a+b+d)/2
        i,j = upper.argmax(),(upper/det).argmax()
        v = np.divide(b-a,d,out=np.zeros_like(d),where=d>1e-14*(a+b))
        if v[i]+v[j] < 0:
            lo=z
        else:
            hi=z
    z = (lo+hi)/2
    a,b = e*np.exp(-z),g*np.exp(z)
    hi = (a+b+np.hypot(a-b,2*f))/2
    top,bot = hi.max(),(det/hi).min()
    scale = (top+bot)/2
    return (top-bot)/(top+bot), scale*np.exp(z),scale*np.exp(-z)


def ordered(e,f,g):
    det = e*g-f*f
    winner = (-np.inf,0,0)
    for start in range(0,len(e),80):
        sel = slice(start,start+80)
        tr = (g[sel,None]*e+e[sel,None]*g-2*f[sel,None]*f)/det[sel,None]
        rat = det[None,:]/det[sel,None]
        v = .5*(tr+np.sqrt(np.maximum(0,tr*tr-4*rat)))-1
        i,j = np.unravel_index(v.argmax(),v.shape)
        if v[i,j]>winner[0]:
            winner = (float(v[i,j]),int(start+i),int(j))
    return winner


def read_all(models,c,ref,emit=None):
    rows = {}
    overall_k = (ref['protected_sample_k'],['protected'])
    flow = (np.inf,[])
    D = (0.,[])
    min_area = np.inf
    pole,cm,phase = None,(ref['protected_common'],['protected']),(ref['protected_phase'],['protected'])
    details = []
    for i,m in enumerate(models):
        y = m.shape(c, full=emit is not None)
        p = m.pole_read(c)
        if pole is not None and (np.max(abs(pole['stretch']-p['stretch']))>1e-9 or
                                 np.max(abs(pole['k']-p['k']))>1e-8):
            raise ValueError('Inconsistent Cartesian pole across layouts')
        pole = p
        for tag,var,choose in [('curv','k',np.argmax),('flow','flow',np.argmin),('Dminus','Dminus',np.argmax)]:
            v = y[var]; q,u = np.unravel_index(choose(v),v.shape)
            pp = (float(v[q,u]),[i,float(m.t[q]),float(m.u[u]),float(y['theta'][q,u])])
            if var=='k' and pp[0]>overall_k[0]: overall_k=pp
            if var=='flow' and pp[0]<flow[0]: flow=pp
            if var=='Dminus' and pp[0]>D[0]: D=pp
        min_area = min(min_area, float(y['area'].min()))
        for q,t in enumerate(m.t):
            rows.setdefault(float(t),[]).append((i,y['e'][q],y['f'][q],y['g'][q],m.u,y['theta'][q]))
        item = dict(layout=[len(m.t),len(m.u)],min_theta_u=y['austr'].min(),remaining_old_weight=y['left'].min(),
                    max_k=y['k'].max(),min_flow=y['flow'].min(),D_sample=y['Dminus'].max())
        signed=y['signed_angular_curvature']
        lo,hi=signed.min(1),signed.max(1)
        for name,irow,col in [('minimum',*np.unravel_index(signed.argmin(),signed.shape)),
                              ('maximum',*np.unravel_index(signed.argmax(),signed.shape))]:
            item['signed_angular_'+name]=[float(signed[irow,col]),float(m.t[irow]),float(m.u[col])]
        item['opposite_signs_on_one_circle']=int(np.sum((lo<0)&(hi>0)))
        item['sampled_near_zero_station_count']=int(np.sum(np.min(abs(signed),axis=1)<1e-6))
        rt=y['left']<1e-13
        item['near_rotational_station_count']=int(rt.sum())
        if rt.any():
            item['near_rotational_signed_angular_range']=[float(lo[rt].min()),float(hi[rt].max())]
        if emit is not None:
            item['file']=record(emit/f'orbit-position-{i}.npz',t=m.t,source_u=m.u,material_theta=y['theta'],
                p=m.p,signed_angular_curvature=signed,**dict(zip(FIELDS,y['jets'],strict=True)),pole=m.pole,
                pole_shape=p['k'],pole_cartesian_stretches=p['stretch'])
            item['angular_curvature_budget_max']=float(y['angular_principal_gate'].max())
            if i==3:
                item['accel']=record(emit/'curvature-and-orbit-acceleration.npz',t=m.t,u=m.u,
                    I=y['I'],II=y['II'],N_dot_orbit_displacement=y['wpp_coeff'])
        details.append(item)
    if max(abs(pole['k']))>overall_k[0]:overall_k=(float(max(abs(pole['k']))),['pole'])
    if pole['phase']>phase[0]:phase=(float(pole['phase']),['pole'])
    if pole['common']>cm[0]:cm=(float(pole['common']),['pole'])
    if pole['Dminus']>D[0]:D=(float(pole['Dminus']),['pole'])
    if pole['flow']<flow[0]:flow=(float(pole['flow']),['pole'])
    clocks=[]
    for t,group in sorted(rows.items()):
        # Sampled source azimuths coincide exactly between nested layouts; the
        # resulting material angles also coincide up to roundoff. Keep every
        # layout's tensor, even at a repeated label.
        vv = [np.concatenate([q[k] for q in group]) for k in (1,2,3)]
        er,a,b = common_ring(*vv)
        if er>cm[0]: cm=(float(er),[t])
        clocks.append([t,a,b])
        val,i,j = ordered(*vv)
        if val>phase[0]:
            tags = np.concatenate([q[-1] for q in group])
            phase=(val,[t,float(tags[i]),float(tags[j])])
    if emit is not None:
        record(emit/'common-physical-clock.npz',rows=np.array(clocks))
    return dict(common=cm[0],common_at=cm[1],phase=phase[0],phase_at=phase[1],
                k=overall_k[0],k_at=overall_k[1],focal=R*overall_k[0]-1,
                free_flow=flow[0],flow_at=flow[1],D_sample_lower=D[0],D_at=D[1],
                min_area=min_area,layouts=details,pole=pole)


def features(z, m, cfg):
    yy = m.shape(z)
    e,f,g,k = (yy[n] for n in ('e','f','g','k'))
    # Mirror symmetry gives a diagonal common reference. For training keep the
    # original quadrature weights in the original material coordinate; once the
    # new angle is used the two means merely define a trial positive clock.
    a,b=e.mean(1)[:,None],g.mean(1)[:,None]
    x=e/a-1; y=f/np.sqrt(a*b); h=g/b-1
    common=(abs(x+h)+np.hypot(x-h,2*y))/2
    limit=cfg['work_targets']
    # Paired work directions are measured in the clock-scaled tangent plane.
    # The independent physical acceptance reads all ordered material tensors.
    gaps=[]
    for phi in np.arange(cfg['work_rays'])*np.pi/cfg['work_rays']:
        co,si=np.cos(phi),np.sin(phi)
        v=(x+1)*co*co+2*y*co*si+(h+1)*si*si
        gaps.append(v.max(1)/v.min(1)-1)
    pp=np.stack(gaps,axis=1)
    one=lambda v,lim:np.maximum(0.,v/lim-1.)
    pc=one(common,limit[0]);pk=one(R*k,1.0);pf=np.maximum(0.,(cfg['flow_floor']-yy['flow'])/.1)
    # Retain each ring maximum to avoid hiding narrow angular peaks in an RMS.
    # The smooth angular tails also measure points that can become newly active.
    return np.column_stack((pc.max(1),np.mean(pc**2,1)**.5,
            one(pp.max(1),limit[1]),one(pp,limit[1]).mean(1),
            pk.max(1)/limit[2],np.mean(pk**2,1)**.5/limit[2],pf.max(1),pf.mean(1)))


def field_ids(model):
    b=model.b
    hit = np.any(abs(model.B)>0,axis=0)
    return np.repeat(np.repeat(hit,8,axis=0),b.per,axis=1)[:,:b.n]


def training(raw,b,cfg):
    # Every high-resolution angular landmark participates; the independent
    # intermediate full layout and most finest radial stations remain held out.
    base,fine,extra=raw[0],raw[2],raw[3]
    idx=np.unique(np.r_[np.arange(0,len(base['t']),cfg['train_stride']),len(base['t'])-1])
    # Original 96,384,768 donor sites stay available in each source. Training
    # observes complete circles, the high layout additionally contributes all
    # 768 at the actual two-peak and metric-peak stations.
    return [Orbit(base,b,idx),
            Orbit(fine,b,np.arange(cfg['train_fine_offset'],len(fine['t']),cfg['train_fine_stride']),
                  np.arange(0,len(fine['u']),2)),
            Orbit(extra,b)]


def acceleration_test(m,c,i,target):
    """Necessary and sufficient finite-ring curvature at fixed w,w' and free w''."""
    from scipy.optimize import linprog
    y=m.shape(c,full=True)
    u,v,s=y['I'][i].T
    l,h,n=y['II'][i].T
    coef=y['wpp_coeff'][i]
    # Delta acceleration around this physical curve. Angular curvatures and the
    # two mixed entries do not change when only this station's accelerations vary.
    A=[];rhs=[];pivots=[];unresolved=0;negative=0
    for sign in (-1.,1.):
        pv=target*s-sign*n;mx=target*v-sign*h
        sc=max(float(np.max(abs(target*s))),float(np.max(abs(n))),1e-14)
        pos=pv>1e-10*sc
        negative+=int(np.sum(pv< -1e-10*sc))
        unresolved+=int(np.sum(abs(pv)<=1e-10*sc))
        pivots.append(float(pv.min()))
        A.extend(sign*coef[pos]);rhs.extend((target*u[pos]-sign*l[pos])-mx[pos]**2/pv[pos])
    out=dict(t=m.t[i],source_angles=len(m.u),target=target,minimum_pivots=pivots,
             definite_negative_pivots=negative,near_zero_pivots=unresolved)
    if not negative and not unresolved:
        # Minimize the infinity norm of the station acceleration change.
        # Extra columns are physical donor weights at this station, independent
        # of the stick chart. End or discrete restrictions can only reduce them.
        M=np.asarray(A);nvar=M.shape[1];eye=np.eye(nvar)
        mat=np.r_[np.c_[M,np.zeros(len(M))],np.c_[eye,-np.ones(nvar)],np.c_[-eye,-np.ones(nvar)]]
        bound=np.r_[rhs,np.zeros(2*nvar)]
        sol=linprog(np.r_[np.zeros(nvar),1.],A_ub=mat,b_ub=bound,
                    bounds=[(None,None)]*nvar+[(0,None)],method='highs')
        out.update(status=int(sol.status),message=sol.message)
        if sol.success:
            out.update(change=sol.x[:-1],change_inf=sol.x[-1],max_violation=(mat@sol.x-bound).max())
    return out


def current_vector(read):
    return np.asarray([read['common'], read['phase'], max(0.,read['focal'])])


def run(args, cfg, doc, save):
    pin=cfg['parent']; rec=json.loads(checked(args.input,pin['summary']).read_bytes())
    if rec['status']!='complete' or rec['accepted']!=0 or rec['source']['sha256']!=cfg['parent_shape'] or rec['state']!=pin['state']:
        raise ValueError('Parent is not the required frozen four-map sphere')
    checked(args.input,pin['state'])
    if [d['file'] for d in rec['held']]!=pin['maps'] or rec['room']['D_upper_exact']!=cfg['D_upper_exact']:
        raise ValueError('Wrong physical maps or origin-ball certificate')
    raw=[]
    for k in pin['maps']:
        with np.load(checked(args.input,k),allow_pickle=False) as z:
            raw.append({name:z[name].copy() for name in [*FIELDS,'u','t','p','pole','pole_shape','pole_cartesian_stretches']})
    b=Basis(cfg); zero=np.zeros(b.n)
    models=[Orbit(v,b) for v in raw]
    work=training(raw,b,cfg)
    lower,upper=b.bounds(cfg)
    protected=cfg['protected']
    baseline=read_all(models,zero,protected)
    old=np.asarray(rec['final'])
    new=current_vector(baseline)
    # The previous receipt bounded cross-layout pairs by an envelope; this run
    # actually observes every ordered pair, including duplicates across layouts.
    if np.max(abs(old[[0,2]]-new[[0,2]]))>4e-8 or new[1]>old[1]+4e-8 or new[1]<max(v['phase'] for v in rec['held'])-4e-8:
        raise ValueError('Physical four-layout baseline not reproduced: '+str(new))
    doc['prior_phase_envelope_minus_full_observation']=old[1]-new[1]
    doc['baseline']=baseline
    doc['D_upper_exact']=cfg['D_upper_exact']
    doc['D_upper_is_inherited_from_convex_orbits']=True
    doc['angle_derivative_lower']=1-len(b.freq)*cfg['label_bound']
    doc['n_variables']=b.n
    doc['training']=[[len(m.t),len(m.u)] for m in work]
    current=zero;winner='baseline';best=baseline
    bestprime=-np.inf
    save()
    basevals=current_vector(baseline)
    def snapshot(tag,z):
        nonlocal bestprime,best,current,winner
        # Save controls before the more expensive complete joint read.
        ident=record(args.out/(tag+'-controls.npz'),controls=z,source=cfg['parent_shape'],
                     breaks=cfg['breaks'],donors=b.donors,label_freq=b.freq)
        row=dict(tag=tag,controls=ident);doc['tested'].append(row);save()
        try:
            y=read_all(models,z,protected)
        except (ValueError, FloatingPointError, np.linalg.LinAlgError) as exc:
            row.update(status='invalid distinct map',error=repr(exc));save();return None
        gain=1.-current_vector(y)/basevals
        row.update(metrics=y,gain=gain)
        admissible=y['free_flow']>=cfg['flow_floor'] and y['min_area']>0
        if admissible and float(gain.min())>bestprime:
            bestprime=float(gain.min());doc['best_distinct']=dict(tag=tag,gain=gain,state=ident);save()
        # Common and phase are kept separately. A favorable maximum over the
        # three physical violations may accept a small loss in a nonactive metric.
        # The curvature gate separately limits the current unmet thickness budget.
        score=lambda q:max(2*q['common'],q['phase'],max(0.,q['focal']))
        row['physical_maximum']=score(y)
        if (admissible and y['focal']<=baseline['focal']+2e-8
                and score(y)<score(best)-cfg['gain_floor']):
            current=z.copy();best=y;winner=tag
        save();return y
    def packed(net):
        return np.asarray(net).reshape(-1)[:b.n].copy()
    tail=np.zeros((b.active,b.per)); mid=len(b.donors)//2
    x=np.clip((b.greville-cfg['tail_start'])/(cfg['tail_end']-cfg['tail_start']),0,1)
    tail[:,mid]=x**3*(10-15*x+6*x*x)
    snapshot('complete-rotational-tail',packed(tail))
    # Start the continuous optimization inside the positive simplex. The
    # separately measured fully rotational tail remains a different finite map.
    z0=packed(tail)*cfg['seed_tail']
    net=z0.reshape(-1).copy()
    net[np.arange(b.n)%b.per<len(b.donors)]+=cfg['interior_seed']
    z0=np.clip(net,lower+1e-10,upper-1e-10)
    sparse_rows=vstack([csr_matrix(field_ids(m)) for m in work]+[eye(b.n,format='csr')],format='csr')
    for stage,exponent in enumerate(cfg['peak_exponents']):
        parts=[features(z0,m,cfg) for m in work]
        weights=[(1+np.maximum(q,0.))**exponent/np.sqrt(len(q)) for q in parts]
        zbase=z0.copy()
        def fun(z):
            return np.r_[np.concatenate([(features(z,m,cfg)*w).ravel() for m,w in zip(work,weights,strict=True)]),
                         cfg['regularization']*(z-zbase)]
        sol=least_squares(fun,zbase,bounds=(lower,upper),jac_sparsity=sparse_rows,
                method='trf',tr_solver='lsmr',diff_step=None,
                x_scale=cfg['parameter_scales'] if isinstance(cfg['parameter_scales'],str) else float(cfg['parameter_scales']),
                max_nfev=cfg['stage_evaluations'][stage],ftol=1e-7,xtol=1e-8,gtol=1e-8)
        doc['stages'].append(dict(stage=stage,status=sol.status,message=sol.message,
             nfev=sol.nfev,njev=sol.njev,initial_norm=float(np.linalg.norm(fun(zbase))),
             final_norm=float(np.linalg.norm(sol.fun)),optimality=sol.optimality));save()
        z0=sol.x.copy()
        snapshot('orbit-stage-'+str(stage),z0)
    doc['winner']=winner
    doc['final']=read_all(models,current,protected,emit=args.out)
    doc['state']=record(args.out/'selected-orbit-and-material.npz',controls=current,source=cfg['parent_shape'],
                        breaks=cfg['breaks'],donors=b.donors,label_freq=b.freq)
    high=models[3]
    for tag,coeff in [('initial',zero),('selected',current)]:
        if tag=='selected' and np.array_equal(current,zero):
            continue
        roots=[int(np.argmin(abs(high.t-t))) for t in cfg['curvature_stations']]
        # Only the two new physical, local acceleration feasibility questions.
        doc.setdefault('station_acceleration',{})[tag]=[acceleration_test(high,coeff,i,1/R) for i in sorted(set(roots))]
        save()
    if winner=='baseline' and doc.get('best_distinct'):
        name=doc['best_distinct']['tag']
        with np.load(args.out/(name+'-controls.npz'),allow_pickle=False) as zz:
            other=args.out/'distinct-material';other.mkdir(exist_ok=True)
            doc['unaccepted_distinct']=read_all(models,zz['controls'],protected,emit=other)
    doc['status']='complete'
    save()


def main():
    p=argparse.ArgumentParser()
    for tag in ('config','input','out'):
        p.add_argument('--'+tag,type=Path,required=True)
    args=p.parse_args();cfg=json.loads(args.config.read_bytes());args.out.mkdir(exist_ok=True,parents=True)
    tick=time.perf_counter_ns()
    doc=dict(status='entered',tested=[],stages=[],prior_fits_repeated=0,new_PDE_runs=0,
             scope='A finite whole-position orbit mixture and a smooth material angular diffeomorphism. Four archived sample layouts; one common clock at equal physical t. Continuous diameter is inherited; whole phase, curvature and tube are not certified.',
             protected_flow='Prior prefix remains the same; free cap and Cartesian pole tested. The whole prefix tube at 0.306 is unproved.')
    def save():
        doc['contained_ns']=time.perf_counter_ns()-tick
        tmp=args.out/'summary.tmp';tmp.write_text(json.dumps(doc,default=serial,allow_nan=False)+'\n')
        tmp.replace(args.out/'summary.json')
    save()
    try:run(args,cfg,doc,save)
    except Exception as exc:
        doc.update(status='partial',error=repr(exc),traceback=traceback.format_exc());save();raise


if __name__=='__main__':
    main()
