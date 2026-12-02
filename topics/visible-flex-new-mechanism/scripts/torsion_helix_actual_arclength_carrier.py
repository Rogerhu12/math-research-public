"""Resume one actual physical half-turn carrier in its full leafwise material arclength gauge."""
import argparse
from fractions import Fraction as Q
from pathlib import Path
import json
import time
import numpy as np
from scipy.interpolate import CubicSpline
from scipy.optimize import minimize,LinearConstraint
from torsion_helix_physical_halfturn_carrier_fit import Core,Base,Chart,DERS,Guards,linearize,scales,sha,TAU,dot
from torsion_full_torus_periodic_fit import relative_eigen_error,mesh_contacts


def fields(chart,x):
    f=chart.vel(x)
    for k in DERS:f[k]+=chart.initial[k]
    z=f[0,0];s=f[1,0]+chart.omega(z);s[:,0]+=1;v=f[0,1]
    ss=f[2,0]+2*chart.omega(f[1,0])+chart.omega(chart.omega(z))
    ss[:,0]-=chart.dk*z[:,1];ss[:,1]+=chart.k+chart.dk*z[:,0]
    sv=f[1,1]+chart.omega(v);e=dot(s,s);m=np.sqrt(e);q=dot(s,v)/m;b=q*m
    W=v-(b/e)[:,None]*s;h=np.sqrt(dot(W,W));kg=dot(ss,W)/(e*h)
    return dict(s=s,v=v,ss=ss,sv=sv,e=e,m=m,b=b,q=q,W=W,h=h,kg=kg,mv=dot(s,sv)/m)


def leafres(chart,out,scale):
    a=np.stack((out['h'],out['h']*out['kg']),axis=1).reshape(chart.ns,chart.nv,2)
    return ((a-a.mean(axis=0))*scale).ravel()


def leafjac(chart,out,scale):
    N=len(out['m']);R=chart.nd;sl=np.cumsum([0]+chart.sz);zz={}
    for der in ((0,0),(1,0),(0,1),(2,0)):
        z=np.zeros((N,R,3))
        for i in range(3):z[:,sl[i]:sl[i+1],i]=chart.B[i][der]
        zz[der]=z
    def om(t):return np.stack((-chart.k[:,None]*t[:,:,1],chart.k[:,None]*t[:,:,0]-t[:,:,2],t[:,:,1]),axis=-1)
    def dc(a,b):return np.einsum('nki,ni->nk',a,b)
    z=zz[0,0];ds=zz[1,0]+om(z);dv=zz[0,1];dss=zz[2,0]+2*om(zz[1,0])+om(om(z))
    dss[:,:,0]-=chart.dk[:,None]*z[:,:,1];dss[:,:,1]+=chart.dk[:,None]*z[:,:,0]
    s,v,ss,e,b,W,h,kg=(out[t] for t in ('s','v','ss','e','b','W','h','kg'))
    de=2*dc(ds,s);db=dc(ds,v)+dc(dv,s)
    dq=db/e[:,None]-(b/e**2)[:,None]*de
    dW=dv-(b/e)[:,None,None]*ds-dq[:,:,None]*s[:,None,:]
    dh=dc(dW,W)/h[:,None]
    dk=(dc(dss,W)+dc(dW,ss)-kg[:,None]*(h[:,None]*de+e[:,None]*dh))/(e*h)[:,None]
    j=np.stack((dh,h[:,None]*dk+kg[:,None]*dh),axis=1).reshape(chart.ns,chart.nv,2,R)
    return ((j-j.mean(axis=0))*scale[None,:,:,None]).reshape(-1,R)


def material_chart(core,base,x,ns,nv,ms,mv):
    chart=Chart(core,base,ns,nv,ms,mv);f=fields(chart,x);L=core.L
    labels=np.arange(ns)*L/ns;grid=np.r_[labels,L]
    m,vm,q,h,kg=(f[k].reshape(ns,nv) for k in ('m','mv','q','h','kg'))
    g0=np.empty((ns,nv,3));g1=g0.copy();ge=g0.copy();max_inverse=0.;max_slide=0.;min_m=float(m.min())
    hvar=float(np.max(np.ptp(h,axis=0)));kvar=float(np.max(np.ptp(kg,axis=0)));ell=[]
    for j in range(nv):
        vals=np.stack((m[:,j],vm[:,j],q[:,j],h[:,j]),axis=1)
        sp=CubicSpline(grid,np.vstack((vals,vals[0])),axis=0,bc_type='periodic');I=sp.antiderivative()
        a,ap=I(L)[:2]/L;ell.append(float(a*L));pkn=I(grid)[:,0]/a
        if np.min(np.diff(pkn))<=0:raise ArithmeticError('Sampled leaf arclength inverse lost monotonicity')
        max_slide=max(max_slide,float(abs(pkn-grid).max()))
        for target,arr in ((labels,g0),((labels+core.phase)%L,g1),(labels,ge)):
            # ge uses native s as a separate full spatial audit of the averaged
            # invariant matrix; the first two use the same actual p labels.
            if arr is ge:
                s=labels;pa=pkn[:-1]
            else:
                pa=target;s=np.interp(pa,pkn,grid)
                for _ in range(4):s=np.clip(s-(I(s)[:,0]-a*pa)/sp(s)[:,0],0,L)
                max_inverse=max(max_inverse,float(abs(I(s)[:,0]/a-pa).max()))
            local=sp(s);pv=I(s)[:,1]/a-pa*ap/a
            cross=local[:,2]-a*pv
            arr[:,j,0]=a*a;arr[:,j,1]=a*cross;arr[:,j,2]=local[:,3]**2+cross**2
    mean=np.broadcast_to(g0.mean(axis=0),g0.shape)
    osc_h=np.ptp(h,axis=0);osc_hk=np.ptp(h*kg,axis=0);ell=np.asarray(ell)
    d=np.sqrt(osc_h**2+(ell*osc_hk/4)**2)/np.min(h,axis=0)
    fraction=(core.phase/L)%1;dm=np.sqrt(osc_h**2+(ell*fraction*(1-fraction)*osc_hk)**2)/np.min(h,axis=0)
    return dict(ns=ns,nv=nv,normalized_probability_grid=True,min_longitudinal_speed=min_m,
        sampled_full_phase_scalar_Gram_envelope=float(np.max(2*d+d*d)),
        sampled_chosen_phase_scalar_Gram_envelope=float(np.max(2*dm+dm*dm)),
        largest_leaf_h_times_curvature_oscillation=float(osc_hk.max()),
        max_leaf_h_oscillation=hvar,max_leaf_geodesic_curvature_oscillation=kvar,
        arclength_chart_material_phase_Gram=relative_eigen_error(g0.reshape(-1,3),g1.reshape(-1,3)),
        arclength_chart_all_angular_mean_Gram=relative_eigen_error(mean.reshape(-1,3),g0.reshape(-1,3)),
        native_label_to_uniform_arclength_max_shift=max_slide,max_inverse_arclength_defect=max_inverse,
        integral_formula_entries_finite=bool(np.isfinite(ge).all()))


def main():
    ap=argparse.ArgumentParser(description=__doc__)
    for k in ('cloud','finite-archive','core-return','spec','support-return','material-return','resume-state','output'):
        ap.add_argument('--'+k,required=True)
    ap.add_argument('--ns',type=int,default=32);ap.add_argument('--nv',type=int,default=40)
    ap.add_argument('--report-ns',type=int,nargs='+',default=[96,192]);ap.add_argument('--report-nv',type=int,default=64)
    ap.add_argument('--stages',type=int,default=4);ap.add_argument('--trust',type=float,default=.1)
    o=ap.parse_args();start=time.perf_counter_ns();folder=Path(o.output);folder.mkdir(parents=True,exist_ok=True)
    try:
        core=Core(o)
        with np.load(o.resume_state,allow_pickle=False) as d:
            if json.loads(str(d['source_hashes']))!=core.addr:raise ArithmeticError('The supplied physical state addresses another ribbon or repaired skin')
            rr=d['radii'];x=d['coefficients'].copy();ms=int(d['s_order']);mv=int(d['v_order']);blur=float(d['blur']);ri=str(d['ray_report'])
        parent=sha(o.resume_state);base=Base(core,rr,blur);model=Chart(core,base,o.ns,o.nv,ms,mv)
        if model.nd!=len(x):raise ArithmeticError('Saved coefficient vector has changed size')
        def save(y,history):
            np.savez_compressed(folder/'actual_halfturn_arclength.npz',radii=rr,coefficients=y,source_hashes=json.dumps(core.addr),
                ray_report=ri,s_order=ms,v_order=mv,blur=blur,parent_sha256=parent,history=json.dumps(history))
        before=material_chart(core,base,x,o.report_ns[0],o.report_nv,ms,mv)
        print('PHYSICAL_LEAF_BASELINE '+json.dumps(before),flush=True);history=[];save(x,history)
        init=fields(model,x);mean_h=init['h'].reshape(o.ns,o.nv).mean(axis=0)
        lengths=core.L*init['m'].reshape(o.ns,o.nv).mean(axis=0)
        scale=np.stack((1/np.maximum(.25*core.r,mean_h),lengths/(4*np.maximum(.25*core.r,mean_h))),axis=1)
        gscale=scales(model,x)
        for stage in range(o.stages):
            b=model.components(x);guard=Guards(model,b);out=fields(model,x)
            if guard.singular:
                history.append(dict(stage=stage,status='singular_physical_chart',base=guard.report(b)));save(x,history);break
            g=guard.values(b);r=leafres(model,out,scale);J=leafjac(model,out,scale)
            _,A=linearize(model,x,gscale,guard)
            err=None
            if stage==0:
                direction=np.cos(np.arange(model.nd)+.3);direction/=np.linalg.norm(direction);h0=2.e-6
                measured=(leafres(model,fields(model,x+h0*direction),scale)-leafres(model,fields(model,x-h0*direction),scale))/(2*h0)
                err=float(abs(J@direction-measured).max())
            viol=max(0.,-float(g.min()));weight=4.;M=J.T@J/len(r)+.003*np.eye(model.nd);p=J.T@r/len(r)
            def fun(y):
                d=y[:-1];sl=y[-1];return .5*(d@M@d)+p@d+weight*(sl+.5*sl**2),np.r_[M@d+p,weight*(1+sl)]
            B=np.column_stack((A,np.ones(len(g))))
            opt=minimize(fun,np.r_[np.zeros(model.nd),viol+1.e-6],method='SLSQP',jac=True,
                constraints=[LinearConstraint(B,-g,np.inf)],bounds=[(-o.trust,o.trust)]*model.nd+[(0,2*viol+2)],
                options=dict(maxiter=95,ftol=2.e-9,disp=False))
            cost=.5*np.mean(r*r)+weight*(viol+.5*viol**2);tries=[];accepted=False
            for h0 in (1.,.5,.25,.125,.0625):
                y=x+h0*opt.x[:-1];bt=model.components(y);gt=Guards(model,bt)
                rt=leafres(model,fields(model,y),scale);v=max(0.,-float(gt.values(bt).min()))
                val=.5*np.mean(rt*rt)+weight*(v+.5*v**2)
                ok=(gt.singular==0 and v<=viol+1.e-8 and val<cost-1.e-9)
                tries.append(dict(h=h0,native_geometry_guard=-v,leaf_RMS=float(np.sqrt(np.mean(rt*rt))),accepted=bool(ok)))
                if ok:x=y;accepted=True;break
            row=dict(stage=stage,actual_base=guard.report(b),leaf_RMS=float(np.sqrt(np.mean(r*r))),leaf_Linf=float(abs(r).max()),
                directional_residual_check=err,qp_status=str(opt.message),attempts=tries)
            history.append(row);save(x,history);print('PHYSICAL_LEAF_STEP '+json.dumps(row),flush=True)
            if not accepted:break
        final=[material_chart(core,base,x,n,o.report_nv,ms,mv) for n in o.report_ns]
        fine=Chart(core,base,max(64,o.ns),o.report_nv,ms,mv);bb=fine.components(x);gg=Guards(fine,bb)
        geom=gg.report(bb);geom['triangle_contacts']=mesh_contacts(bb['y'],fine.ns,fine.nv)
        result=dict(parent_physical_state_sha256=parent,source_hashes=core.addr,
            returned_state_sha256=sha(folder/'actual_halfturn_arclength.npz'),initial_closed_material_chart=before,
            genuine_same_shape_final_chart_grids=final,actual_spatial_geometry=geom,steps=history,
            science_ns=time.perf_counter_ns()-start,
            scope='Leaf arclength preserves the original core identifiers. Numeric metric, regularity and geometry readings on one fixed physical parametrization are separate from a continuum isometry certificate.')
        (folder/'return.json').write_text(json.dumps(result,sort_keys=True,separators=(',',':'),allow_nan=False)+'\n')
        print('PHYSICAL_LEAF_RETURN '+json.dumps(result,sort_keys=True,allow_nan=False),flush=True)
    finally:print('PHYSICAL_LEAF_SCIENCE_NS',time.perf_counter_ns()-start,flush=True)


if __name__=='__main__':main()
