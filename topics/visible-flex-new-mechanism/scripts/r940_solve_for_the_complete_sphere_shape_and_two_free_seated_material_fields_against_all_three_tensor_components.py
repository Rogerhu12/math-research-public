"""Couple a freely registered whole polar metric to actual physical focal and shape variations."""
from pathlib import Path
import json
import sys
import numpy as np
from scipy.integrate import cumulative_trapezoid
from scipy.linalg import solve

from registered_full_jacobian import cap_tape,dtheta
from independent_material_fields import MaterialDisk,contact,material_columns,report
from fixed_registration_shape import solve_shape
from relative_area_registration import evaluate as relative_area
from registered_seat import Register
from whole_ray_connector import Ring,trace
from joined_material import member
from geodesic_step import sphere_controls
from focal_exchange import bank,focal_rows


def shape_columns(R,cap,ann,reg,z):
    y,cl,clp,cu,cup,ell,ew,bw,j,jp,J,k,P,U,V,Q=z
    av,bv,bpv,hv,done,a,b,bp=cap_tape(R.W,cap,ell)
    ss=ann['states'];ls=ss[:,:,2];js=ss[:,:,3];jps=ss[:,:,4]
    h=js[0,:,None]*bp-jps[0,:,None]*b;b0=b/js[0,:,None]
    mi=cumulative_trapezoid(1/js**2,x=ls,axis=0,initial=0)
    for u in range(len(a)):
        ii=np.flatnonzero(~done[:,u])
        if not len(ii):continue
        e=ell[ii,u]
        if min(e)<ls[0,u]-1e-9 or max(e)>ls[-1,u]+1e-9:raise ValueError('query outside traced physical hemisphere')
        jv,jd,iv=[np.interp(e,ls[:,u],v[:,u])[:,None] for v in (js,jps,mi)]
        ratio=b0[u]+iv*h[u];av[ii,u]=a[u];bv[ii,u]=jv*ratio;bpv[ii,u]=jd*ratio+h[u]/jv
    end=b0+h*mi[-1,:,None];be=js[-1,:,None]*end;bpe=jps[-1,:,None]*end+h/js[-1,:,None]
    s=reg.si[:,None];c=reg.co[:,None];dL=-a+s/c*be;dbeta=be/(R.R*c);di=c*bpe
    ig=s*di/c**3;tg=di/c**3;add=lambda v:v[...,None]
    d=dL-add(y)*ig;e=dbeta-dbeta.mean(axis=0)-add(y)*tg/R.R
    de=add(cl)*d;dex=add(clp)*d+add(cl)*ig;dew=add(cl)*(dtheta(dL)-add(y)*dtheta(ig))
    dbx=add(cup)*e+add(cu)*tg/R.R;dbw=add(cu)*(dtheta(dbeta)-add(y)*dtheta(tg)/R.R)
    bomega=dtheta(bv,axis=1)-bpv*add(ew)
    dj=add(j)*hv+bomega+(av+de)*add(jp)
    dk=(dbx-add(k)*dbw)/add(bw);p=dex-add(k)*dew-add(ew)*dk
    u=(dew-add(ew/bw)*dbw)/add(J*bw);v=-add(k)*dj-add(j)*dk;q=(dj-add(j/bw)*dbw)/add(J*bw)
    dG=np.stack([2*(add(P)*p+add(V)*v),np.sqrt(2)*(add(U)*p+add(P)*u+add(Q)*v+add(V)*q),
                 2*(add(U)*u+add(Q)*q)],axis=2)
    if not np.isfinite(dG).all():raise ValueError('nonfinite registered tensor differential')
    return dG



def independent_area(R,reg):
    from numpy.polynomial.legendre import leggauss
    def integral(edges,order,fun):
        gx,gw=leggauss(order);total=0.
        for lo,hi in zip(edges,edges[1:]):
            if hi<=lo:continue
            for v,weight in zip((lo+hi)/2+(hi-lo)*gx/2,gw):
                total+=float(fun(v))*weight*(hi-lo)/2
        return total
    W=R.W
    def world(n,order):
        u=2*np.pi*np.arange(n)/n
        def cap(r):
            Fr,Fu,*_=W.jets(r,u)
            return r*np.linalg.norm(np.cross(Fr,Fu),axis=1).mean()
        def side(v):
            _,Fu,Fv,*_=R.chart(v,u)
            return np.linalg.norm(np.cross(Fu,Fv),axis=1).mean()
        disk=integral(np.unique(np.r_[0.,W.breaks,1.]),order,cap)
        ring=integral(np.unique(np.r_[np.linspace(0,R.w,9),R.w-np.geomspace(1e-7,.03,12)]),order,side)
        return np.array([disk,ring,R.R*R.h])*2*np.pi
    a=world(384,5);b=world(768,8)
    cap=integral(np.linspace(0,W.target_length,33),8,W.target_j)
    side=integral(np.linspace(0,R.w,13),8,lambda v:R.R*R.j(v)[0])
    target_parts=2*np.pi*np.array([cap,side,R.R*R.h])
    ray=2*np.pi*np.mean([f.integrate(0,L)*t for f,L,t in zip(reg.functions,reg.L,reg.thetap)])
    # Protect the entire literal flat band; it has zero area defect in every admissible registration.
    soft_target=target_parts[:2].sum()
    return dict(physical_parts=b.tolist(),lower_order_world=a.tolist(),target_parts=target_parts.tolist(),
                physical_hemisphere_area=float(b.sum()),target_hemisphere_area=float(target_parts.sum()),
                independent_ray_area=float(ray),ray_minus_world=float(ray-b.sum()),
                protected_waist_area=float(target_parts[2]),
                necessary_soft_relative_area=float((b.sum()-target_parts.sum())/soft_target))


def main():
    cfg=json.loads(Path(sys.argv[1]).read_text())
    root,out=map(Path,sys.argv[2:4]);out.mkdir(exist_ok=True)
    folder=root/str(cfg['parent_archive'])
    def read(name):
        with np.load(member(folder,name)) as f:
            return {key:f[key] for key in f}
    data=read(cfg['parent_member'])
    cap=read('new-physical-disk-complete-geodesic-jacobi-fields.npz')
    ann=read('complete-polar-to-equatorial-rays-in-the-actual-annulus-192.npz')
    with np.load(member(root/str(cfg['registration_archive']),'registered-polar-metric-and-seated-longitude.npz')) as f:
        starts=f['starts']
    R=Ring(data,root,4096);R.initialize_chart(root);W=R.W
    flow=np.asarray(cfg['actual_support_diagonal'])
    reg=Register(R,cap,ann,1031)
    chart=MaterialDisk(reg.join,spans=12,harmonic=8)
    if cfg.get('material_checkpoint'):
        with np.load(member(folder,'independent-soft-polar-material-parameters.npz')) as f:
            chart.coeff[:]=f['material_coefficients']
    x=np.unique(np.r_[np.linspace(.105,5.89,47),np.linspace(3.4,5.45,21),6.,6.1,6.3,6.5])
    def computational_grid():
        return np.unique(np.r_[x,np.arange(.3,5.65,.087),np.linspace(reg.join-.25,reg.join+.06,24)])
    def trace_chart(n,steps,rs,grid):
        state,cf=W.trace(n,steps)
        if state['complete']!=n:raise ArithmeticError('incomplete physical polar exponential')
        entrance,af=trace(R,cf,rs,1)
        trial=Register(R,cf,af,grid)
        return report(R,trial,trial.x,starts,chart),cf,af,trial
    def save_chart():
        np.savez_compressed(out/'independent-soft-polar-material-parameters.npz',material_coefficients=chart.coeff,
                            material_starts=starts,spans=chart.spans,harmonic=chart.harmonic)
    def save_world():
        data['new_ray_world_coefficients']=W.delta.copy()
        np.savez_compressed(out/cfg['parent_member'],**data)
        np.savez_compressed(out/'new-physical-disk-complete-geodesic-jacobi-fields.npz',**cap)
        np.savez_compressed(out/'complete-polar-to-equatorial-rays-in-the-actual-annulus-192.npz',**ann)
    ms=chart.geometric_scales(R.R).ravel()
    contacts,geo=bank(W,data,4096,flow)
    base=report(R,reg,reg.x,starts,chart)
    print('INDEPENDENT_FULL_MATERIAL_AND_RAY_AREA_ON_THE_SAME_WORLD',json.dumps(independent_area(R,reg)),flush=True)
    print('NEW_INDEPENDENT_REGISTRATION_BASE',json.dumps(dict(metric=base,geometry=geo,material_columns=len(ms))),flush=True)
    for width in (.10,.22):
        try:
            area_report,area_fields=relative_area(R,reg,1250,width)
        except ArithmeticError as exc:
            print('RELATIVE_AREA_REGISTRATION_TRANSITION',width,repr(exc),flush=True)
            continue
        print('GENUINE_FULL_POLAR_MASS_REGISTRATION',json.dumps(area_report),flush=True)
        np.savez_compressed(out/('literal-relative-area-registration-'+str(width)+'.npz'),**area_fields)
    chart_history=[];world_history=[];attempts=[]
    # Solve first for registration on the already traced, immutable physical parent.
    # These steps have zero physical displacement and require no new geodesic integration.
    for it in range(cfg['material_iterations']):
        grid=computational_grid()
        g,z,_=contact(R,reg,grid,starts,chart)
        D=material_columns(reg,grid,chart,z);c0=chart.coeff.copy()
        if it==0:
            d=np.random.default_rng(1806).normal(size=len(ms))*ms
            d/=np.linalg.norm(d);sample=[]
            for sign in (1,-1):
                chart.coeff=c0+sign*1e-6*d.reshape(chart.shape)
                sample.append(contact(R,reg,grid,starts,chart)[0])
            chart.coeff=c0.copy()
            fd=(sample[0]-sample[1])/2e-6
            print('INDEPENDENT_MATERIAL_FIELD_THREE_TENSOR_FD',json.dumps(dict(rms=float(np.mean((fd-D@d)**2)**.5),
                  peak=float(abs(fd-D@d).max()),true_scale=float(abs(fd).max()))),flush=True)
        sol=solve_shape(ms,g,D,np.zeros((1,len(ms))),np.array([-1.]),.1)
        if sol is None:break
        v=sol[0].ravel().reshape(chart.shape)
        accepted=False
        for factor in (1.,.5,.25,.125,.0625,.03125):
            chart.coeff=c0+factor*v
            try:item=report(R,reg,reg.x,starts,chart)
            except ValueError:continue
            if item['log']<base['log']-1e-7 and item['rms']<base['rms']:
                base=item;chart_history.append(dict(factor=factor,metric=item))
                print('FIXED_PHYSICAL_WORLD_NEW_SOFT_REGISTRATION',json.dumps(chart_history[-1]),flush=True)
                accepted=True;save_chart();break
        del D,g,z
        if not accepted:chart.coeff=c0;break
    # A full checkpoint is kept even when only the coordinate representation changed.
    save_world();save_chart()
    for it in range(cfg['iterations']):
        mask0=chart.coeff.copy();world0=W.delta.copy()
        g,z,_=contact(R,reg,x,starts,chart)
        shape=shape_columns(R,cap,ann,reg,z)
        mat=material_columns(reg,x,chart,z);D=np.concatenate([shape,mat],axis=-1);del shape,mat
        _,_,sc=sphere_controls(W,data)
        all_sc=np.r_[sc,ms];A,e=focal_rows(W,contacts)
        A=np.c_[A,np.zeros((len(A),len(ms)))]
        cand=[];seen=[]
        for weight in (1.4,7.,25.):
            sol=solve_shape(all_sc,g,D,A,e,weight)
            if sol is None:
                seen.append(dict(weight=weight,reason='no certified finite cone direction'))
                continue
            v=sol[0].ravel();vF=v[:len(sc)].reshape(world0.shape);vM=v[len(sc):].reshape(chart.shape)
            for factor in (.8,.4,.2,.1,.05):
                chart.coeff=mask0+factor*vM;W.delta=world0+factor*vF
                _,gg=bank(W,data,256,flow)
                if gg['curvature']>=geo['curvature']+.007 or gg['support'][0]<.008 or gg['twice_radius']>=9.61 or gg['area_min']<.35:
                    seen.append(dict(weight=weight,factor=factor,geometry=gg,reason='physical screen'));continue
                try:st,_,_,_=trace_chart(96,384,96,220)
                except (ValueError,ArithmeticError):
                    seen.append(dict(weight=weight,factor=factor,reason='ray or material screen'));continue
                row=dict(weight=weight,factor=factor,metric=st,curvature=gg['curvature'],cone=sol[1])
                seen.append(row)
                if st['log']>=base['log']+.007:continue
                score=st['log']/base['log']+.7*max(0.,.955*gg['curvature']-1)/max(.025,.955*geo['curvature']-1.)
                cand.append((score,W.delta.copy(),chart.coeff.copy(),row))
        del D,g,z
        attempts.append(seen)
        print('COUPLED_FULL_WORLD_AND_MATERIAL_TRIALS',it+1,json.dumps(seen),flush=True)
        accepted=False
        for _,zz,qq,row in sorted(cand,key=lambda v:v[0])[:8]:
            W.delta=zz;chart.coeff=qq
            contacts1,gg=bank(W,data,4096,flow)
            if gg['curvature']>=geo['curvature'] or gg['twice_radius']>=9.61 or gg['support'][0]<.008 or gg['area_min']<.35:continue
            try:item,cc,aa,rr=trace_chart(192,768,256,1031)
            except (ValueError,ArithmeticError):continue
            if item['log']>=base['log'] or item['rms']>=base['rms']:continue
            result=dict(metric=item,physical=gg,world_step_L2=float(np.linalg.norm(zz-world0)),material_step_L2=float(np.linalg.norm(qq-mask0)),choice=row)
            world_history.append(result);print('ACTUAL_NEW_WORLD_WITH_INDEPENDENT_MATERIAL',json.dumps(result),flush=True)
            contacts,geo,base,cap,ann,reg=contacts1,gg,item,cc,aa,rr
            save_world();save_chart();accepted=True;break
        if not accepted:
            W.delta=world0;chart.coeff=mask0
            break
    if chart_history or world_history:
        try:held,_,_,_=trace_chart(320,1152,384,1250)
        except (ValueError,ArithmeticError):held=None
        print('HELD_FULL_REGISTERED_TENSOR_AND_ORIENTATION',json.dumps(held),flush=True)
    (out/'separate-material-registration-and-physical-shape-history.json').write_text(
        json.dumps(dict(material=chart_history,physical=world_history,trials=attempts,final=base)))


if __name__=='__main__':main()
