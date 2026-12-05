"""Use both actual meridian normal-coordinate inverses for a new finite physical spindle motion."""
import json
import sys
from pathlib import Path

import numpy as np

import r939_transport_the_actual_initial_displacement_by_a_full_helicoidal_donor_frame_and_solve_finite_spindle_metric_bands as dom


rim,wide,Jet=dom.rim,dom.wide,dom.Jet
screw=dom.screw


def phase(y,x):
    center=np.arctan2(y.a[0],x.a[0])
    c,s=Jet(np.cos(center)),Jet(np.sin(center))
    return Jet(center)+((c*y-s*x)/(c*x+s*y)).atan()


def meridian(x,S,h):
    shape=np.asarray(x).shape
    sn=np.sin(x)
    cs=np.cos(x)
    d=np.sqrt(1-(h*sn)**2)
    q=np.asarray(x)[...,None]*(screw.nodes+1)/2
    Z=S*x*np.sum(np.sqrt(1-(h*np.sin(q))**2)*screw.weights,axis=-1)/2
    if not np.all(np.isfinite(d)):
        raise ValueError("the initial meridian left its selected real sheet")
    dp=-h*h*sn*cs/d
    dpp=(-h*h*np.cos(2*x)-dp*dp)/d
    return sn,cs,Z,d,dp,dpp


def invert(old,pole,R,S,h,continue_from):
    native=old.copy()
    native[0]-=pole
    native=native@R
    axial,yy,zz=[Jet.array(native[:,:,j]) for j in range(3)]
    zz=zz+S*h
    rho=rim.sqrt_jet(yy*yy+zz*zz)
    if np.min(rho.a[0])<.10*S:
        raise ValueError("the physical meridian projection approaches its axis")
    a= axial.a[0]
    radius=rho.a[0]
    lim=min(1.39,float(np.arcsin(min(.999999,.973/h))))
    grid=np.linspace(-lim,lim,91)
    sn,cs,Z,d,_,_=meridian(grid,S,h)
    tested=(a[:,None]-Z)*d-(radius[:,None]-S*h*cs)*h*sn
    boxes=(tested[:,:-1]>=0)&(tested[:,1:]<=0)
    if np.min(np.sum(boxes,axis=1))<1:
        raise ValueError("missing a continuous meridian inverse root")
    offset=(grid[:-1]+grid[1:])/2
    target=np.argmin(np.where(boxes,abs(offset[None,:]-continue_from[:,None]),np.inf),axis=1)
    left=grid[target].copy()
    right=grid[target+1].copy()
    for it in range(43):
        x=(left+right)/2
        sn,cs,Z,d,dp,dpp=meridian(x,S,h)
        f=(a-Z)*d-(radius-S*h*cs)*h*sn
        left=np.where(f>0,x,left)
        right=np.where(f>0,right,x)
    x=(left+right)/2
    sn,cs,Z,d,dp,dpp=meridian(x,S,h)
    F=(a-Z)*d-(radius-S*h*cs)*h*sn
    slope=-S+(a-Z)*dp-(radius-S*h*cs)*h*cs
    curve=(a-Z)*dpp+(radius-S*h*cs)*h*sn
    if not np.all(slope < -.14*S):
        raise ValueError("the chosen normal projection reaches a focal critical point")
    dx=np.zeros_like(axial.a)
    dx[0]=x
    for i in (1,2):
        dx[i]=-(d*axial.a[i]-h*sn*rho.a[i])/slope
    for k,i,j in ((3,1,1),(4,1,2),(5,2,2)):
        dx[k]=-(d*axial.a[k]-h*sn*rho.a[k]+curve*dx[i]*dx[j]+
                (dp*axial.a[i]-h*cs*rho.a[i])*dx[j]+(dp*axial.a[j]-h*cs*rho.a[j])*dx[i])/slope
    eta=Jet.array(dx)
    v=h*phase(yy,zz)
    wx,wy,wz=eta.sin(),eta.cos()*v.sin(),eta.cos()*v.cos()
    theta=phase(rim.sqrt_jet(wx*wx+wy*wy),wz)
    ang=phase(wy,wx)
    if min(wz.a[0])<.15 or min(theta.a[0])<.12:
        raise ValueError("the projected material points leave the common single donor chart")
    info=dict(max_equation_residual=float(abs(F).max()),root_slope_margin=float(min(-slope/S)),
              multiple_brackets=int(np.count_nonzero(np.sum(boxes,axis=1)>1)),
              min_original_horizontal_radius=float(min(radius)),max_projected_material_radius=float(max(theta.a[0])))
    return theta,ang,info


def dotjet(a,b):
    return dom.product(a,b,lambda x,y:np.sum(x*y,axis=-1))


def normal_field(z,donor,coef,cfg,width,store_at,iz):
    out=np.zeros_like(z['jets'])
    scales=[]
    for side in range(2):
        sg=2*side-1
        S=donor.cap.S
        theta=(donor.cap.pole-sg*z['s'])/S
        distance=S*(theta-donor.verified)
        ids=np.flatnonzero((distance>=0)&(distance<width))
        if not len(ids):
            raise ValueError("new normal collar contains no material sample")
        old=z['jets'][0][:,ids]
        args=(donor,cfg['h_targets'][0],coef,cfg['screw_plans'][3],side)
        h,R=donor.parameters(0.)[side]
        start=np.arcsin(np.sin(theta[ids])*np.cos(sg*z['u'][ids]-donor.cap.phase[side]))
        th,az,info=invert(old,z['poles'][0,side],R,S,h,start)
        H0,E0,_=rim.analytic_donor_fields(*args,0.,th,az,z['poles'][0,side])
        N0=E0[:,:,:,-1]
        d=dotjet(old-H0,N0)
        dN0=screw.caps.polar.multiply(d,N0)
        mis=np.max(np.abs(H0+dN0-old),axis=(1,2))
        if not np.isfinite(mis).all() or max(mis)>3.e-7:
            raise ValueError("normal coordinates failed to reconstruct the actual initial two-jet "+str(mis))
        info.update(initial_sixjet_defect=mis.tolist(),max_distance=float(abs(d[0]).max()),count=len(ids))
        gate=wide.smooth_cut(Jet(distance[ids],-sg,0.),width*.32,width).a
        def tangent(j):return j[1:3].transpose(1,2,0)
        def gram(a,b):return dom.tr(a)@b
        W=z['whiten'][ids]
        def normal_metric(H,N):
            P,T=tangent(H)@W,tangent(N)@W
            return gram(P,T)+gram(T,P),gram(T,T)
        II,III=normal_metric(H0,N0)
        old_metric=gram(tangent(old)@W,tangent(old)@W)
        ident=0.
        peak=0.
        for it,t in enumerate(z['times']):
            if it==0:
                continue
            H,E,_=rim.analytic_donor_fields(*args,t,th,az,z['poles'][it,side])
            N=E[:,:,:,-1]
            Y=H+screw.caps.polar.multiply(d,N)
            out[it][:,ids]=screw.caps.polar.multiply(gate,Y-z['jets'][it][:,ids])
            a,b=normal_metric(H,N)
            delta=d[0,:,None,None]*(a-II)+d[0,:,None,None]**2*(b-III)
            T=tangent(Y)@W
            measured=gram(T,T)-old_metric
            ident=max(ident,float(abs(measured-delta).max()))
            peak=max(peak,float(abs(np.linalg.eigvalsh(measured)).max()))
        info.update(transport_identity=ident,unweighted_whole_strip_metric_peak=peak)
        if not np.isfinite(ident) or ident>3.e-7:
            raise ArithmeticError("the full normal-offset metric difference failed its identity")
        scales.append(info)
        np.savez_compressed(store_at/f'normal-parameters-{iz}-{width}-{side}.npz',idx=ids,
                            theta=th.a,azimuth=az.a,signed_distance=d,gate=gate)
    return out,scales


def run(cfg,out):
    donor=screw.offsets.Donors(cfg)
    with np.load('before/offset-world-1/new-spindle-0.npz') as f:
        coef=f['coef'].copy()
    worlds=[screw.space.des.arrays(f'frames/full-frame-domain-spindle-{i}.npz') for i in range(5)]
    for z in worlds:z['whiten']=screw.space.des.whiten(z['jets'][0])
    report={'parent':47561066773,'base':[wide.geometry(z,cfg) for z in worlds],'projections':[],'trials':[]}
    def save():
        (out/'summary.json').write_text(json.dumps(report,indent=2)+'\n')
    save()
    if abs(max(v['e'] for v in report['base'])-.19916245156067502)>5.e-10:
        raise ValueError("the complete selected nonround world was not recovered")
    full=[[] for z in worlds]
    for width in cfg['normal_widths']:
        candidate=[]
        records=[]
        for i,z in enumerate(worlds):
            try:
                field,rec=normal_field(z,donor,coef,cfg,width,out,i)
            except (ValueError,FloatingPointError,ArithmeticError) as exc:
                records.append({'layout':i,'error':str(exc)})
                break
            candidate.append(field)
            records.append({'layout':i,'ends':rec})
            np.savez_compressed(out/f'normal-motion-{i}-{width}.npz',delta=field)
        ok=len(candidate)==len(worlds)
        if ok:
            for item,rows in zip(candidate,full):rows.append(item)
        report['projections'].append({'width':width,'complete':ok,'fields':records})
        save()
        print('REAL_NORMAL_SLEEVE',width,ok,json.dumps(records),flush=True)
    if not full[0]:
        return
    edge=donor.cap.pole-donor.cap.S*(donor.verified+.0004)
    marks,hard=dom.material.locate(worlds,edge,cfg)
    report['marks']=marks
    report['hard_measured_peaks']=hard
    save()
    x,result=dom.fit(worlds,full,marks,edge,cfg,out)
    report['model']=result
    save()
    print('NORMAL_SPINDLE_MODEL',json.dumps(result),flush=True)
    if result['status'] not in ('Solved','AlmostSolved'):
        return
    motions=[]
    for z,fields in zip(worlds,full):
        moves=[]
        for it,t in enumerate(z['times']):
            cols=dom.columns(z,it,fields,marks,edge)
            moves.append(np.einsum('knjc,j->knc',cols,x))
        motions.append(np.stack(moves))
    def peaks(vals):return [max(v[key] for v in vals) for key in ('e','k','ball')]
    def merit(vals):return np.dot(peaks(vals),[1.,cfg['domain_bend_weight'],cfg['domain_ball_weight']])
    best=merit(report['base'])
    for scale in cfg['domain_scales']:
        trial=[{**z,'jets':z['jets']+scale*d} for z,d in zip(worlds,motions)]
        vals=[wide.geometry(z,cfg) for z in trial]
        score=merit(vals)
        report['trials'].append(dict(scale=scale,score=float(score),layouts=vals))
        if score<best:
            best=score
            report['selected']=dict(scale=scale,layouts=vals,peaks=peaks(vals))
            for i,z in enumerate(trial):
                np.savez_compressed(out/f'normal-coordinate-spindle-{i}.npz',
                    **{key:z[key] for key in ('s','u','times','jets','G','poles','pole_normals')})
        save()
        print('NORMAL_SPINDLE_TRIAL',scale,json.dumps(peaks(vals)),flush=True)
    print('NORMAL_SPINDLE_FINAL',json.dumps(report.get('selected')),flush=True)


if __name__=='__main__':
    run(json.loads(Path(sys.argv[1]).read_text()),Path(sys.argv[2]))
