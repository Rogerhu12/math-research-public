"""Full R836 response including the two cosine/sine amplitudes of both true modes on both caps.

The old Decimal interval upper strings remain the values used by actual trials.
This module exposes the associated real envelope's slopes and the older intermediate
zero-amplitude branch jump. The remaining original R836 cap rows are never filled with zeros.
"""
import numpy as np
from r734_true_dyadic_tail import B,L0,I,ONE,ZERO,monotone_trans
from r772_paid_true_ray import RATIOS
from r785_actual_matched_pose_search import arrays
from r809_same_surface_full_position_observer import quadrature,rigid
from r825_native_cartesian_caps_and_full_tail import whole_cap
from r825_paid_cap_and_material_carrier import token,weights
from r836_actual_whole_material_physical_observer import actual_caps
from r854_material_physical_row_variation import row_blocks,raw
from r854_true_support_and_length_rows import Scalar,hypot,maximum,minimum,world_margins,world_barriers,length_rows


def product(a,b):
    return Scalar(a.v*b.v,a.d*b.v+a.v*b.d,a.left*b.v+a.v*b.left,a.right*b.v+a.v*b.right)


def adopt(value,v):
    return Scalar(float(value),v.d,v.left,v.right)


def cell_basis(base,side,depth,book):
    at=max(0,depth-1);original=base.native.bound[str(side)]['accepted']['original_cell_majorants']
    def build():
        # Six per-unit majorants are independent of the other amplitude. These
        # coefficient objects are new unless precisely the same cap was paid.
        columns=[]
        for j in (0,1):
            amp=np.zeros((2,2));amp[j,0]=1.;key=f'r825_actual_bound_{side}_{depth}_'+token(amp)
            h=base.b.once(key,lambda:whole_cap(side,at,weights(amp),original))
            columns.append([[float(v[1]) for v in c['deviation']] for c in h['cells']])
            if not h['last_cell_includes_all_deeper_actual_cells']:raise ValueError('missing true infinite tail')
        rmin=float(RATIOS[side])*(float(B.hi)-float(L0.hi))
        rho=float(RATIOS[side]);b=float(B.hi);L=float(L0.hi)*2.**-np.arange(at,at+len(columns[0]))
        w=8*L**3;wp=w*(10/L+15*b*np.log(1024/L**2)/(4*L**2))/rho
        return dict(table=np.asarray(columns),w=w,wp=wp,rmin=np.array(rmin))
    return arrays(book,f'r854_true_cap_response_coefficients_{side}_{depth}_'+base.parentsig,build)


def cap_slopes(data,amp,damp):
    size=[hypot(*[Scalar(v,d) for v,d in zip(q,dq,strict=True)]) for q,dq in zip(amp,damp,strict=True)]
    rows=[]
    for i,(w,wp) in enumerate(zip(data['w'],data['wp'],strict=True)):
        w,wp=float(w),float(wp)
        dev=[sum((size[j]*float(data['table'][j,i,k]) for j in (0,1)),Scalar(0.)) for k in range(6)]
        pos,dr,dt,drr,drt,dtt=dev
        length=hypot(dr,dt)
        n=2*(dr+(1+w*w/2)*dt+product(dr,dt))
        r=float(data['rmin'])
        shape=max(wp,w/r)+maximum(drr+w*wp*dr,dtt+dr/r)+drt+dt/r
        rows.append((pos,length,n,shape))
    return tuple(maximum(*(v[k] for v in rows)) for k in range(4))


def cap_rows(ev,x,d,coef,dcoef):
    band=ev.band;op=ev.observer;level=ev.level;info=op.info
    amp,z=ev.space.unpack(x);damp,dz=ev.space.unpack(d)
    delta=np.r_[coef[0],z[0]];dc=np.r_[dcoef[0],dz[0]];C=band.C+delta
    caps=actual_caps(ev.b,band,info,level,op.depth,delta,amp)
    states=[];jump=[];alternative=[];directed=[]
    for i,s in enumerate((-1,1)):
        c=caps[i];a=band.amplitude[i]+amp[i];da=damp[i]
        table=cell_basis(band.base,s,op.depth,ev.b)
        pos,length,n,shape=cap_slopes(table,a,da)
        _,inc_length,_,_=cap_slopes(table,amp[i],da)
        off=hypot(Scalar(C[0],dc[0]),Scalar(C[1],dc[1])) if i==0 else Scalar(0.)
        zd=Scalar(C[2],dc[2]) if i==0 else Scalar(0.)
        rad=off+pos;lo=zd-pos;hi=zd+pos
        slew=.845/.29
        keys={'max_radius_upper':rad,'minimum_z_lower':lo,'maximum_z_upper':hi,'principal_curvature_upper':shape,
              'both_plane_normal_lower':-n,'actual_cylinder_tube_margin_lower':-rad,
              'actual_slant_wall_tube_margin_lower':-rad+slew*lo}
        item={k:adopt(c[k],v) for k,v in keys.items()}
        old=Scalar(float(c['actual_source_fixed_upper']))
        now=adopt(c['actual_new_fixed_upper'],product(length,length));bound=maximum(now,(1-level)*old)
        # PSD / Cauchy upper for the same actual metric relative to the same G_lambda.
        # Keep new operator and immutable, occasionally discontinuous source cost separately.
        cross=level*old+2*np.sqrt(old.v)*inc_length+product(inc_length,inc_length)
        # Exact interval arithmetic for a separate continuous enclosure of the
        # very same metric. np.float64 slopes below concern its real formula.
        if level==1.:
            text=c['actual_new_fixed_upper']
            continuous=now
        else:
            inc=ZERO
            if np.any(amp[i]):
                majorants=band.base.native.bound[str(s)]['accepted']['original_cell_majorants']
                increment=band.base.b.once(f'r825_actual_bound_{s}_{op.depth}_'+token(amp[i]),
                    lambda:whole_cap(s,max(0,op.depth-1),weights(amp[i]),majorants))
                if not increment['last_cell_includes_all_deeper_actual_cells']:
                    raise ValueError('incomplete increment bound on the actual infinite cap')
                inc=I(increment['true_all_angular_metric_upper'])
            t=I(float(level));a0=I(c['actual_source_fixed_upper']);an=I(c['actual_new_fixed_upper'])
            cross_upper=t*a0+inc
            if a0.hi and inc.hi:
                cross_upper+=2*monotone_trans(a0*inc,'sqrt')
            independent=max(an.hi,((ONE-t)*a0).hi)
            text=str(min(independent,cross_upper.hi))
            continuous=adopt(text,minimum(bound,cross))
        directed.append(text)
        if not np.any(amp[i]) and level!=1.:
            jump.append(float(bound.v-level*old.v) if np.any(da) else 0.)
            inherited=Scalar(float(c['normalized_metric_operator_upper']))
        else:
            jump.append(0.)
            inherited=adopt(c['normalized_metric_operator_upper'],now if level==1. else bound)
        item['normalized_metric_operator_upper']=inherited
        alternative.append(continuous)
        states.append(item)
    return states,alternative,directed,np.array(jump),C,dc


def r836_column(ev,x,d,coeff,dcoeff,label='work'):
    """dcoeff is a genuine full combination of the original stored reduced horizontal responses."""
    grid=getattr(ev,label);world=grid.position(x,coeff)
    amp,z=ev.space.unpack(d)
    dw=grid.atlas.apply(np.column_stack((dcoeff,z)))+np.einsum('a,adrpc->drpc',amp.ravel(),grid.cap,optimize=True)
    G,lo,K=grid.G,grid.lower,grid.K
    jet=raw(world,dw,G,np.zeros_like(G),lo,np.zeros_like(lo),K,np.zeros_like(K),
            ev.band.theta,ev.cfg['curvature_soft_guard'])
    measure=quadrature(grid.r)[:,None]*np.sqrt(np.linalg.det(G))*2*np.pi/len(grid.phi)
    vals,col,blocks=row_blocks(measure,G,np.zeros_like(G),jet,ev.cfg)
    caps,alt,upper,jump,C,dC=cap_rows(ev,x,d,coeff,dcoeff)
    op=ev.observer;info=op.info;r=grid.r;p=grid.phi;t=ev.band.theta
    ri,ro=info['material']['r'][[0,-1]]
    I=rigid(ri,p,t,C,0.)[0];O=rigid(ro,p,0.,np.zeros(3),0.)[0]
    P=np.concatenate((I[None],world[0],O[None]))
    dP=np.concatenate((np.broadcast_to(dC,I.shape)[None],dw[0],np.zeros_like(O)[None]))
    w=ev.cfg['world_weight']
    margins=world_barriers(world_margins(P,dP,C,dC,t,info['zerr'],caps),w)
    vparts=[vals];dparts=[col]
    if ev.level==1.:
        l,dl=length_rows(info['physical_length']-info['zerr'],0.,C,dC,t,w);vparts.append(l);dparts.append(dl)
    inherited=[c['normalized_metric_operator_upper'] for c in caps]
    def tail(c,k):return w*np.array([getattr(q,k) for q in c])
    vparts.extend((margins['rows'],tail(inherited,'v')));dparts.extend((margins['d'],tail(inherited,'d')))
    return dict(rows=np.concatenate(vparts),column=np.concatenate(dparts),blocks=np.array([z[1] for z in blocks]),
                cap_jump=w*jump,original_jump_absent_in_direction=(jump==0),
                original_cap_common_slope_in_direction=(jump==0)&(tail(inherited,'left')==tail(inherited,'right')),
                world_left=margins['left'],world_right=margins['right'],
                original_cap_left=tail(inherited,'left'),original_cap_right=tail(inherited,'right'),
                continuous_metric_upper_decimal=np.asarray(upper),continuous_alternative_values=tail(alt,'v'),continuous_alternative_direction=tail(alt,'d'),
                continuous_alternative_left=tail(alt,'left'),continuous_alternative_right=tail(alt,'right'))
