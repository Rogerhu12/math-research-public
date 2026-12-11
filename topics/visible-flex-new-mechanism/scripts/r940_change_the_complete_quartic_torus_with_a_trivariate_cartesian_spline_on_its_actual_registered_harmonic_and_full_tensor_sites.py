"""Fit a genuine whole spatial world field on the attained quartic torus with a choice of two fixed metrics."""
from pathlib import Path
import json
import numpy as np
from harmonic_world import grid
from density_mob import data
import fit_harmonic_chart_and_real_periods_to_the_local_first_jet_quartic_world as prior
import full_volume_cubic_ambient_fields_for_the_actual_quartic_torus as volume
from true_first_jet_torus_after_the_anchored_harmonic_transfer import ID,ZIP

stage=prior.stage;old=prior.old;op=prior.op;mat=prior.mat
OUT='registered_fixed_and_induced_full_tensors_of_new_trivariate_physical_fields_on_the_quartic_torus.json'
PAR='complete_trivariate_cubic_physical_fields_and_true_harmonic_material_clock_on_the_quartic_torus.npz'


def read(p):
    sid,sha=prior.ID,prior.ZIP
    try:
        prior.ID,prior.ZIP=ID,ZIP
        values,kn,bank,c,selected,ep=prior.load(p)
    finally:prior.ID,prior.ZIP=sid,sha
    r=json.loads((p/prior.OUT).read_text())
    if not r['finished'] or (r['parent'],r['source_zip'],r['old_jet'])!=(sid,sha,selected) or r['choice'] is not None:raise ArithmeticError('different attained harmonic-transfer result')
    with np.load(p/prior.PAR,allow_pickle=False) as z:
        if z['source']!=sid or z['old_jet']!=selected or z['material_den']!=mat.DEN:raise ArithmeticError('wrong positive harmonic charts')
        mc=z['material_fields'];ct=z['clock'];shape=tuple(int(v) for v in z['material_shape']);labels=z['labels']
    ok=[i for i,x in enumerate(mc) if np.any(x) and min(r['material_jacobian'][i])>0 and r['proof'][i] and r['proof'][i]['valid']]
    j=min(ok,key=lambda i:max(r['maxima'][i][:2]),default=0)
    return values,kn,bank,c,selected,ep,ct,mc[j],shape,labels,j,r


def pack(A,q,mk,ctrl):
    if ctrl is None:x=q;B=None
    else:x,B=mk.warp(q,ctrl)
    X,J,_=A.registered(x);J=J if B is None else B@J
    return np.concatenate((X[:,:1],J@X[:,1:3]),axis=1)


def mix(t,kn,c):return stage.joint.interp(t,kn,c)


def run():
    p=Path('previous');o=Path('world');o.mkdir(exist_ok=True)
    values,kn,bank,coeff,selected,ep,ct,clks,shape,labels,chart_id,earlier=read(p)
    T,C,controls,fam,clock,W,M,ci,mk0,_,_,_=values
    mk=mat.FixedMarks(labels,shape);jac=mk.certify(clks)
    if min(jac)<=0 or not np.allclose(jac,earlier['material_jacobian'][chart_id],rtol=0.,atol=1e-12):raise ArithmeticError('retained chart positivity mismatch')
    names=[('historical',False,.00024),('induced',False,.00024),('induced',True,.00016)]
    if not np.any(clks):names=names[:2]
    sh=(37,43);q=np.vstack((grid(33,37,.197).reshape(-1,2),grid(27,31,.783).reshape(-1,2),mk.q))
    knots=np.unique(np.r_[T,kn,ct]);reference=None;start=None;penalty=volume.penalties();fields=[[] for _ in names];fits=[[] for _ in names]
    def outer(t,on):
        return (4*t*(1-t)*mix(t,ct,clks)/mat.DEN) if on and t not in (0.,1.) else None
    def actual(s,b,sp):
        return prior.Actual(s,b,ci,reference,clock,mk0,M,W,sp,kn,bank,coeff)
    def true_initial(sites):
        Z=pack(start,sites,mk,None)[:,1:3];return Z@Z.swapaxes(1,2)
    for s,b in old.frames(fam,controls,T,C,knots,sh):
        a=actual(s,b,sh)
        if reference is None:
            reference=a.base.refx
            # The exact first world is evaluated by the same stages. Varying the new ambient field never changes it.
            start=a
            L={'historical':np.linalg.cholesky(reference(q)),'induced':np.linalg.cholesky(true_initial(q))}
        for h,(target,moved,smooth) in enumerate(names):
            X=pack(a,q,mk,outer(s.t,moved));c,err=volume.fit(X,L[target],s.t,smooth,penalty);fields[h].append(c);fits[h].append(err)
    fields=np.asarray(fields,np.int64)
    # Both reference tensors are fixed across all candidate physical worlds and material times.
    choices=[(-1,0,False)]
    if len(names)>2:choices.append((-1,0,True))
    for h,setup in enumerate(names):choices.extend((h,a,setup[1]) for a in (16,8,4,2,1))
    cp=[np.zeros_like(fields[0]) if h<0 else np.rint(a*fields[h]/16).astype(np.int64) for h,a,b in choices]
    cert=[volume.bound(x,ep) for x in cp]
    valid=[i for i,c in enumerate(cert) if c is not None and c['valid']];rad=np.nextafter(ep['D_upper']/10,np.inf)
    if 0 not in valid or np.any(fields[:,0]):raise ArithmeticError('initial world or signed amplitude changed without a record')
    np.savez_compressed(o/PAR,fields=fields,knots=knots,den=volume.DEN,clock=ct,material=clks,harmonic_case=chart_id,old=selected,source=ID)
    S=dict(finished=False,parent=ID,zip=ZIP,jet_parent=selected,harmonic_case=chart_id,shape=volume.N,
        clock_positive=jac,original_harmonic_programs=earlier['programs'],original_harmonic_peaks=[r[:2] for r in earlier['maxima']],
        fit=names,statistics=np.max(fits,axis=1).tolist(),choices=choices,proof=cert,selected=[None,None])
    save=lambda:(o/OUT).write_text(json.dumps(S))
    save()
    dims=(53,59);qv=np.vstack((grid(65,71,.415).reshape(-1,2),q,grid(31,37,.517).reshape(-1,2)))
    angle=2*np.pi*(np.arange(9)+.133)/9;circle=np.column_stack((np.cos(angle),np.sin(angle)))
    qv=np.vstack((qv,*((p+mk.h*w*circle)%1 for p in mk.q for w in (.22,.45,.68,.91))))
    fine=np.unique(np.r_[knots,(knots[:-1]+knots[1:])/2,(np.arange(101)+.411)/101,(np.arange(67)+.319)/67])
    prices=np.zeros((len(cp),2,2));geom=np.zeros((len(cp),3));intrinsic=np.zeros((len(cp),6));initial=None
    S['grid']=[len(fine),len(qv),*dims]
    hold=None
    # First attain the two physical baselines and all complete metric thresholds before expensive ordered-foot pricing.
    for j,(s,b) in enumerate(old.frames(fam,controls,T,C,fine,dims)):
        a=actual(s,b,dims)
        if hold is None:
            if s.t!=0:raise ArithmeticError('physical initial reference not first')
            Z=pack(a,qv,mk,None)[:,1:3];G0=Z@Z.swapaxes(1,2)
            hold=[np.linalg.inv(np.linalg.cholesky(reference(qv))),np.linalg.inv(np.linalg.cholesky(G0))]
            other=hold[1]@true_initial(qv)@hold[1].swapaxes(1,2)
            S['initial_area_rule_comparison']=float(np.max(abs(other-np.eye(2))))
        for on in [False,True]:
            ix=[i for i in valid if bool(choices[i][2])==on]
            if not ix:continue
            X=pack(a,qv,mk,outer(s.t,on));tr=volume.Trace(X)
            for i in ix:
                F=tr.add(X,mix(s.t,knots,cp[i])/volume.DEN)[:,1:3] if choices[i][0]>=0 else X[:,1:3]
                for k,A in enumerate(hold):
                    V=A@F;ev=np.linalg.eigvalsh(V@V.swapaxes(1,2))
                    prices[i,k]=np.maximum(prices[i,k],[1-ev[:,0].min(),ev[:,1].max()-1])
        if (j+1)%18==0:S['spectral_progress']=j+1;S['prices']=prices.tolist();save()
    eligible=[i for i in valid if i==0 or (prices[i].max(1)<prices[0].max(1)-1e-9).any()]
    S['priced_geometry_indices']=eligible;save()
    gridh=np.unique(np.r_[knots,(knots[:-1]+knots[1:])/2,(np.arange(111)+.653)/111,(np.arange(89)+.193)/89])
    for j,(s,b) in enumerate(old.frames(fam,controls,T,C,gridh,dims)):
        a=actual(s,b,dims);tr=volume.Trace(a.raw);vals=np.zeros((len(cp),6))
        for i in eligible:
            f=tr.add(a.raw,mix(s.t,knots,cp[i])/volume.DEN) if choices[i][0]>=0 else a.raw
            ar,n,G,k,_=data(f);h=op.extrema(f[:,0],n,k).max(0)
            geom[i]=np.maximum(geom[i],np.r_[rad*abs(k).max(),rad*h])
            vals[i]=np.r_[op.moments_and_loads(f,dims,False)[0],np.log(ar.mean())]
        if initial is None:initial=vals.copy()
        intrinsic=np.maximum(intrinsic,abs(vals-initial))
        if (j+1)%18==0:S.update(geometry_progress=j+1,geometry=geom.tolist());save()
    choices_out=[]
    for k in range(2):
        ok=[i for i in eligible if choices[i][0]>=0 and max(geom[i])<1 and max(prices[i,k])<max(prices[0,k])-1.e-9]
        choices_out.append(min(ok,key=lambda i:max(prices[i,k]),default=None))
    S.update(finished=True,selected=choices_out,prices=prices.tolist(),geometry=geom.tolist(),intrinsic=intrinsic.tolist(),
        endpoint_intrinsic=abs(vals-initial).tolist(),geometry_times=len(gridh));save()
    print('trivariate world spline on the actual registered first-jet quartic',S['grid'],len(gridh),chart_id,'old reference and exact initial reference',
        prices[0].tolist(),geom[0].tolist(),choices_out,[[prices[i].tolist(),geom[i].tolist(),intrinsic[i].tolist(),cert[i]] if i is not None else None for i in choices_out],flush=True)


if __name__=='__main__':run()
