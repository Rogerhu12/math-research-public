"""Extend the selected complete cap without changing its attained time interval or initial metric."""
from pathlib import Path
import json
import sys
import numpy as np
from r940_transport_the_macro_waist_at_a_depth_dependent_time_on_the_attained_full_world_with_both_actual_partial_derivatives import DepthContinuation,cap_slice,time_profile
from r940_fit_each_current_orthonormal_tangent_frame_with_integrable_space_time_fields_on_the_clamped_third_jet_movie import Patch,FinalPair,TAU,metrics,price
from r940_install_the_actual_initial_third_waist_jet_on_every_phase_of_the_same_frozen_metric_cap_movie import transported,raw

def source(root,world,registered,ys,us):
    P=Patch(root,world,registered,ys,us,[0.,1.])
    files=list(root.rglob('actual-local-frames-full-cap-movie.json'))
    if len(files)>1:raise ValueError('duplicate local-frame parent')
    meta=json.loads(files[0].read_text()) if files else {'selected':None}
    C=P.zero()
    if meta['selected'] is not None:
        loc,=root.rglob('selected-local-frames-full-cap-movie.npz')
        saved=np.load(loc)
        if not np.array_equal(saved['centers'],P.centers) or not np.array_equal(saved['times'],P.timebasis.t):raise ValueError('changed physical time basis')
        C=saved['coeff']
    base=P.position(1.)+P.add(C,1.)[0]
    control=np.einsum('a,aij->ij',P.weights(1.),C)
    T=P.M.poleL@P.M.pole(P.parent,1.)+P.Wpole@control
    prev=(P.M.end-.00375)/P.M.end
    prior=P.position(prev)+P.add(C,prev)[0]
    cp=np.einsum('a,aij->ij',P.weights(prev),C)
    Tp=P.M.poleL@P.M.pole(P.parent,prev)+P.Wpole@cp
    return P.M,base,(T,Tp),P.window,meta['selected'],prior

def scan(new,poles,t,balls):
    M=new.M
    delta=(t-M.end)/.00375
    X=new.at(t)+new.blend*delta*new.secant
    Tp=poles[0]+new.blend*delta*(poles[0]-poles[1])
    pole=float(abs(np.linalg.eigvalsh(Tp@Tp.T)-1).max())
    summary,e,f=price(np.stack((M.left,X)),M.r,balls)
    i=int(e.argmax())
    summary.update(s=float(t),where=[float(M.y[i]),float(M.u[i])],pole_peak=pole)
    if pole>summary['peak']:summary.update(peak=pole,where=[1.,0.])
    j=int(f[1].argmax());summary['focal_where']=[float(M.y[j]),float(M.u[j])]
    return summary

def admissible(info):
    p,terminal,g=metrics(info)
    return g[0]<1 and g[1]>0 and g[2]<1.000003 and g[3]>.999997

def verify(model,p):
    M=model.M
    ids=model.ids[:]
    take=np.arange(0,len(ids),max(1,len(ids)//90))
    ids=ids[take]
    u=M.u[ids]
    w=[k[ids] for k in M.w]
    src=raw(w,M.left[ids])
    fixed=transported(M,M.left,1.,ids)
    zero=0*u
    const=np.stack((0*u+M.end,zero,zero,zero,zero,zero),axis=1)
    test=cap_slice(p,src,u,const)
    err=float(np.max(abs(fixed-test)))
    if err>3e-8:raise ArithmeticError(('constant depth frame does not recover attained endpoint transport',err))
    return err

def full(root,out):
    out.mkdir(exist_ok=True)
    f,=root.rglob('actual-distributed-global-two-cap-fields.npz')
    w=FinalPair(root,f)
    b,=root.rglob('actual-regular-complete-material-disk-on-the-selected-cap-worlds.npz')
    registered=np.load(b)['chart']
    small,=root.rglob('actual-third-waist-jet-collar-on-the-same-initial-metric.json')
    sm=json.loads(small.read_text())
    if not sm['held_geometry_pass']:raise ValueError('literal collar transition is unresolved')
    common_y=[sm['worst']['where'][0],sm['terminal']['where'][0]]
    common_u=[sm['worst']['where'][1],sm['terminal']['where'][1]]
    def grid(n,m):
        y=np.unique(np.r_[0.,(np.arange(n)+.31)/n,np.arange(0,512,12)/512,1-4e-7,common_y,sm['chosen']])
        y=y[y<1]
        u=np.unique(np.r_[TAU*(np.arange(m)+.208)/m,common_u,0.,np.pi/2])
        return y,u
    ys,us=grid(43,57)
    M,X,pole,window,parent,prior=source(root,w,registered,ys,us)
    def construct(M,X,window,b,prior,blend):
        q=DepthContinuation(M,window[0],b,X)
        q.secant=q.at(M.end-.00375)-prior
        q.blend=blend
        q.cache={}
        bound=q.at
        def memo(t):
            if t not in q.cache:q.cache[t]=bound(t)
            return q.cache[t]
        q.at=memo
        return q
    # Store true zero and positive carries separately. The secant vanishes on the literal inner collar.
    models=[construct(M,X,window,b,prior,blend) for b in (.49,.72,.94) for blend in (0.,.4)]
    checks=[verify(q,M.previous.p) for q in models]
    T=M.end
    fractions=(0.,.25,.5,.75,1.)
    last=np.zeros(len(models))
    tables=[]
    for i,model in enumerate(models):
        # Increase one physical step only while all intervening actual frames pass the working geometry.
        for dt in (.0009375,.001875,.00375,.0075,.015,.03,.06,.12,.24,.48,1-T):
            rr=[scan(model,pole,T+s*dt,True) for s in fractions]
            pk,tip,g=metrics(rr)
            ok=admissible(rr)
            tables.append((i,dt,pk,tip,g,ok,rr[-1]['focal_where']))
            print('ACTUAL CONTINUATION',tables[-1],flush=True)
            if not ok:break
            last[i]=dt
        if last[i]==0:
            for k in range(1,9):
                dt=.0009375*2.**-k
                rr=[scan(model,pole,T+s*dt,True) for s in fractions]
                pk,tip,g=metrics(rr)
                ok=admissible(rr)
                tables.append((i,dt,pk,tip,g,ok,rr[-1]['focal_where']))
                if ok:
                    last[i]=dt
                    break
    for model in models:model.cache.clear()
    YY,UU=grid(103,131)
    fine,start,ep,ww,which,previous=source(root,w,registered,YY,UU)
    if which!=parent:raise ValueError('held entity changed')
    ranked=sorted([(d,i) for i,d in enumerate(last) if d>0],reverse=True)
    keep=None;work=[]
    for dt,i in ranked:
        if keep is not None and dt<keep[0]:break
        model=construct(fine,start,ww,models[i].finish,previous,models[i].blend)
        for step in range(8):
            true=dt/2**step
            if keep is not None and true<keep[0]:break
            actual=[scan(model,ep,T+s*true,True) for s in np.linspace(0,1,13)]
            model.cache.clear()
            flag=admissible(actual)
            val,tip,g=metrics(actual)
            work.append((i,true,val,tip,g,flag))
            print('INDEPENDENT EXTENSION',work[-1],flush=True)
            if flag:
                if keep is None or true>keep[0] or (true==keep[0] and val<keep[1]):
                    keep=(true,val,i,actual)
                    np.savez_compressed(out/'selected-depth-controlled-waist-continuation.npz',old_end=T,end=T+true,inner=ww[0],outer=model.finish,secant_blend=model.blend,spatial_parent=parent if parent is not None else -1)
                break
    report=dict(parent=parent,old_end=T,new_end=T if keep is None else T+keep[0],actual_constant_transport=checks,
        models=[(x.finish,x.blend) for x in models],finite_candidates=tables,held=work,retained=None if keep is None else keep[-1],
        shape_rule='F_T+C_(T+(t-T)k)-C_T plus the indicated linear carry of the previous genuine position minus its transported displacement')
    (out/'actual-depth-dependent-forward-full-cap-world.json').write_text(json.dumps(report))
    print('FINAL FORWARD PHYSICAL WORLD',json.dumps(report),flush=True)
if __name__=='__main__':full(Path(sys.argv[1]),Path(sys.argv[2]))
