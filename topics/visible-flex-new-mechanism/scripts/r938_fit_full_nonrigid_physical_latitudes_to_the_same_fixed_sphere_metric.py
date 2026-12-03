"""Fit physical Cartesian changes to entire latitude curves against one fixed metric."""
import argparse
import json
import time
import traceback
from pathlib import Path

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


def separated(space,cache,rho,direction,level,limit):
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
                crit=abs(value)-level if kind=='metric' else value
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
            ids=np.flatnonzero(val.ravel()>2e-5)
            if not ids.size:continue
            ids=ids[np.argsort(val.ravel()[ids])[-limit:]]
            excess=float(val.ravel()[ids].max());worst=max(worst,excess);bykind[kind]=max(bykind.get(kind,0.),excess)
            v0,grad=row_data(J,ref,rho,kind,ids,pack)
            added.append((space.rows(s.ravel()[ids],u.ravel()[ids],grad),v0,np.zeros(len(ids),bool)))
    return added,worst,bykind


def step(space,c,layouts,rho,witness,opt,trust):
    (mat,v,met),cache,counts=build_rows(space,c,layouts,rho,witness,opt)
    floors=np.asarray(opt['coefficient_scales'])[None,:]
    scale=np.broadcast_to(floors,(3*space.nr,space.nt)).ravel()*trust
    history=[];last=None
    for iteration in range(opt['cut_iterations']):
        A=np.column_stack((mat*scale[None,:],-met.astype(float)))
        sol=linprog(np.r_[np.zeros(space.size),1.],A_ub=A,b_ub=-v,
                    bounds=[(-1.,1.)]*space.size+[(0.,None)],method='highs')
        if not sol.success:
            return None,dict(success=False,reason=sol.message,cuts=history,counts=counts)
        direction=scale*sol.x[:-1];level=float(sol.x[-1])
        added,missing,worst=separated(space,cache,rho,direction,level,opt['add_per_kind_layout'])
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
            one=coordinates(family,direction,[fresh],amt)[0]
            zero=np.zeros(space.size)
            _,oldpool,_=measured(space,zero,layouts,1.)
            filed=parent['states']['unchanged']['five_grid_geometry']
            if max(abs(oldpool[k]-filed[k]) for k in filed)>2e-9:raise ValueError('original five-grid replay failed')
            R=.2*oldpool['maximum_sample_radius']
            cap=min(1/oldpool['maximum_sample_curvature'],oldpool['minimum_sample_support'])
            rho=(R+cap)/2
            if rho<=R or rho>=cap:raise ValueError('no strictly feasible sampled constant radius')
            c=zero.copy()
            st=dict(amount=amt,rho=rho,hot_radii=ws.tolist(),actual_mixed_residuals=strength.tolist(),
                    replayed_geometry=oldpool,iterations=[])
            rep['families'][tag]=st;save()
            for it,trust in enumerate(opt['trust_sizes']):
                rows,before,_=measured(space,c,layouts,rho)
                direction2,report=step(space,c,layouts,rho,ws,opt,trust)
                log=dict(step=it,trust=trust,linear=report,trials=[])
                st['iterations'].append(log)
                if direction2 is None:save();continue
                log['direction']=base.old.record(out/f'{tag}-direction-{it}.npz',original=c,direction=direction2,
                    radial_knots=space.knots,frequencies=np.array(space.frequencies),rho=rho)
                save();candidates=[]
                for frac in opt['fractions']:
                    z=c+frac*direction2;rs,ms,_=measured(space,z,layouts,rho)
                    gmax=max(max(j['fixed_rho_signed'].values()) for j in rs)
                    passed=gmax<=0 and ms['maximum_sample_fixed_metric']<before['maximum_sample_fixed_metric']-2e-8
                    log['trials'].append(dict(fraction=frac,pooled=ms,worst_fixed_geometry=gmax,accepted_by_gate=passed))
                    if passed:candidates.append((ms['maximum_sample_fixed_metric'],frac,z))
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
                   radial_knots=space.knots,frequencies=np.array(space.frequencies),rho=rho))
            save()
        rep['status']='complete';save();print('NONRIGID_LATITUDE_RETURN',json.dumps(rep),flush=True)
    except Exception as ex:
        rep.update(status='partial',error=repr(ex),traceback=traceback.format_exc());save();raise


if __name__=='__main__':
    main()
