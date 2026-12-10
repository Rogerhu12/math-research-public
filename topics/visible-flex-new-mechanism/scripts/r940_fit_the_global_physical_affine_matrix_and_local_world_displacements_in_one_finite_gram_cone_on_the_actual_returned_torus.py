"""Fit an ambient SPD change and a material-dependent physical displacement in the same finite metric cones."""
from pathlib import Path
import json
import numpy as np
from flint import arb,ctx
from scipy.optimize import linprog
from mixed_affine_displacement_metric_cones import (
    active_ray_derivative,audit,covariance_basis,factors,physical_jets,quadratic_cones)
from finite_world_frozen_first_metric import inherited,centered_mark_loss
from protect_tensor_peaks_and_move_actual_marked_periods import (
    DEN,curve,distances,harmonic,jets,report,signed_rows,terminal_budget)
from actual_integrable_bent_cylinder_torus_step import points,sample_disks,unique_rows,period_record
from true_fixed_tensor_on_compact_contact_material_charts import required_marks
from joint_true_first_metric import gram
from finite_cylindrical_world_cones import shape,spectrum
from affine_conformal_rows import Periods
from endpoint_conformal_proof import DEN as WORLD_DEN
from true_compact_disks_and_initial_diameter import displacement
from true_scale_gram_windows import intervals,window_peak

MATS=covariance_basis()


def restore(p,expected_run=48497379316):
    B,saved,_,incoming,check=inherited(p,expected_run=expected_run)
    prev=json.loads((p/'finite_world_cone_exchange_on_the_registered_return_and_its_immutable_first_metric.json').read_text())
    field=np.load(p/'finite_world_cone_controls_relative_to_the_fixed_first_metric.npz')
    i=prev['selected'];g=prev['gains'][i]
    if (prev['origin']['run']!=48488461370 or prev['initial_world']!=11 or incoming!=prev['incoming_registration']
            or i and i not in prev['physically_eligible'] or int(field['denominator'])!=DEN):
        raise ArithmeticError('different integrated physical cone field')
    c=field['centers'];r=float(field['radius']);ts=field['clock'];w=field['ticks'];gi=field['global_gain']
    if i:
        old=B.jets;oldadd=B.added_tangents
        def bump(t,q):return g*(jets(q,c,r)@curve(w,t,ts)+curve(gi,t,ts)*B.global_change(t,q))
        B.jets=lambda t,q:old(t,q)+bump(t,q)
        B.added_tangents=lambda t,q:oldadd(t,q)+bump(t,q)[:,1:3]
    paid_loss=arb(prev['terminal_signed_mark_loss']).upper()
    signed=[str((arb(v).lower()-g*paid_loss/B.cap).lower()) for v in B.endpoint['signed']]
    B.endpoint=dict(B.endpoint,signed=signed,image=prev['world_image_bounds'][i])
    K=B.K[-1];raw=(sum(arb(int(np.max(abs(K[...,j]))))**2 for j in range(3))).sqrt()/WORLD_DEN
    maps=B.g['maps']
    beta=maps['centers'][-1];den=int(maps['denominator'])
    if not np.array_equal(beta,np.rint(beta)) or den<=0:raise ArithmeticError('terminal conformal center')
    bn=sum((arb(int(k))/den)**2 for k in beta).sqrt()
    if not bn*raw<1:raise ArithmeticError('terminal world radius needs a local conformal pole bound')
    radius=raw/(1-bn*raw)*arb(B.proof['physical_s0'][1])*arb(B.proof['relative_scales'][1])
    radius+=sum(displacement(v) for v in saved["selected"])
    broad=np.load(p/'true_global_common_field_coefficients_and_whole_stress_rotation_paths.npz')
    radius+=sum(sum((arb(int(k))/DEN)**2 for k in row).sqrt() for row in broad['ticks'][11])
    if incoming:raise ArithmeticError('additional radius ledger required for this earlier registration')
    radius+=g*(terminal_budget(w[-1],c,r)+arb(prev['global_terminal_loss']))
    return B,saved,prev,radius.upper(),check


def actual_matrix(control):return np.eye(3)+np.tensordot(control,MATS,axes=1)


def columns(Y,b):
    return np.concatenate((np.repeat(b,3,axis=2),*[Y@A/2 for A in MATS]),axis=2)


def groups(rows,n):
    return np.column_stack((rows[:,:3*n],rows[:,3*n:].reshape(len(rows),6,3).sum(2)))


def period_loads(Y,bank,axes,grid):
    T=Y[:,1:3];n=len(T);obj=Periods(T.reshape(*grid,2,3))
    inv=obj.inverse.reshape(n,2,2);rho=obj.density.reshape(n)
    canonical=np.array([[1.,0.],[0.,1.],[.5**.5,.5**.5]])
    forms=np.einsum('pij,kj->pki',obj.D.reshape(n,2,2),canonical)
    field=np.einsum('pij,pkj->pki',inv,forms);energy=np.sum(field*forms,axis=-1)
    load=(.5*energy[:,:,None,None]*inv[:,None]-field[:,:,:,None]*field[:,:,None,:])@T[:,None]
    rows=np.einsum('pkia,pij,ja->kj',load*(2*rho/n)[:,None,None,None],bank[:,1:3],axes,optimize=True)
    la=np.einsum('pia,pij,ja->j',(inv@T)*(rho/rho.sum())[:,None,None],bank[:,1:3],axes,optimize=True)
    return obj.H,rho.mean(),np.stack((rows[0],rows[2]-.5*(rows[0]+rows[1]),rows[1],la))


def period_ray_rows(H,H0,J):
    L=np.linalg.inv(np.linalg.cholesky(H0));e,V=np.linalg.eigh(L@H@L.T)
    u=L.T@V;weighted=np.array([[x*x,2*x*y,y*y] for x,y in u.T])@J[:3]
    logarithms=np.log(e);rows=weighted/e[:,None]
    return np.r_[-logarithms,logarithms],np.vstack((-rows,rows))


def check_period_columns(B,q,b,grid):
    t=.713;Y=B.jets(t,q);n=b.shape[2];axes=np.tile(np.eye(3),(n+6,1))
    _,_,raw=period_loads(Y,columns(Y,b),axes,grid);J=groups(raw,n)
    v=.03*np.sin(.717*np.arange(3*n+6)+.441)
    D=b[:,1:3]@v[:3*n].reshape(n,3)
    def val(h):
        T=physical_jets(Y[:,1:3],h*D,actual_matrix(h*v[-6:]))
        obj=Periods(T.reshape(*grid,2,3));a=obj.H
        return np.array([a[0,0],a[0,1],a[1,1],np.log(obj.density.mean())])
    eps=2**-15
    err=float(np.max(np.abs((val(eps)-val(-eps))/(2*eps)-J@v)))
    if err>3e-6:raise ArithmeticError(('six affine and local marked period derivatives',err))
    return err


def solve(B,t,q,H,b,hq,hb,hg,H0,A0,gq,gb,Hcap):
    n=b.shape[-1];m=3*n+6
    if t==0:return np.zeros((n,3)),np.zeros(6),[0]*5
    Y=B.jets(t,q);L=np.linalg.inv(np.linalg.cholesky(H));U=L@Y[:,1:3];E=L@b[:,1:3]
    axes=np.tile(np.eye(3),(n+6,1));hy=B.jets(t,hq);gy=B.jets(t,gq)
    Ph,area,jh=period_loads(hy,columns(hy,hb),axes,hg);J=groups(jh,n)
    kg,jg=signed_rows(gy,columns(gy,gb),axes,B.g['fun'],float(B.cap)/10,120);G=groups(jg,n)
    hray,hload=period_ray_rows(Ph,H0,J);hp=float(hray.max());mass=float(np.log(area/A0))
    focus=(abs(t-B.ts[328])<1e-13)
    scales=np.r_[np.full(3*n,.01 if focus else .004),np.full(6,.003 if t==1 else (.034 if focus else .016))]
    rows=[np.column_stack((G*scales,np.zeros(len(G))))]
    rhs=[np.maximum(.99935,kg+3e-8)-kg]
    mom=np.vstack((hload,J[3],-J[3]))*scales
    rows.append(np.column_stack((mom,np.zeros(len(mom)))))
    harmonic_delta=(.992*hp-hray) if focus else np.maximum(0.,Hcap-hray)
    rhs.append(np.r_[harmonic_delta+1e-7,max(.0015,abs(mass)+1e-7)-mass,max(.0015,abs(mass)+1e-7)+mass])
    x=np.zeros(m);init=float(spectrum(Y[:,1:3],H)[0].max());best=(init,x.copy());loops=0
    def tensors(x):
        W=(x[:3*n]*scales[:3*n]).reshape(n,3)
        P=actual_matrix(x[3*n:]*scales[3*n:])
        D=E@W
        hi,lo=quadratic_cones(U,D,P)
        l,V=np.linalg.eigh(lo);u,Q=np.linalg.eigh(hi)
        return P,D,np.stack((1-l[:,0],u[:,1]-1),axis=1),np.stack((V[:,:,0],Q[:,:,1]),axis=1)
    for loops in range(10):
        P,D,values,vec=tensors(x);idx=np.argsort(values.ravel())[-110:]
        p,sign=np.unravel_index(idx,values.shape);v=vec[p,sign]
        a=np.einsum('pi,pij->pj',v,U[p]);h=np.einsum('pi,pij->pj',v,D[p])
        zp,zh=active_ray_derivative(a,h,P,sign.astype(bool))
        rowh=(np.einsum('pi,pij->pj',v,E[p])[:,:,None]*zh[:,None,:]).reshape(len(p),-1)
        rowp=np.einsum('pij,kij->pk',zp,MATS)
        row=np.column_stack((rowh,rowp))*scales
        rows.append(np.column_stack((row,-np.ones(len(row)))))
        rhs.append(row@x-values[p,sign])
        lp=linprog(np.r_[np.zeros(m),1.],A_ub=np.vstack(rows),b_ub=np.concatenate(rhs),
                   bounds=[(-1,1)]*m+[(0,init+1e-8)],method='highs')
        if not lp.success:break
        x=lp.x[:m];P,D,err,_=tensors(x);peak=float(err.max())
        if peak<best[0]:best=(peak,x.copy())
        if peak<lp.x[-1]+8e-7:break
    take=best[1]*scales
    return take[:3*n].reshape(n,3),take[3*n:],[init,best[0],hp,mass,loops+1]


def bound_rows(row):
    a,b,c,d,e,f=map(int,row)
    z=max(abs(a)+abs(d)+abs(e),abs(b)+abs(d)+abs(f),abs(c)+abs(e)+abs(f))
    return arb(z)/DEN


def prices(B,q,times,b,clock,ws,ps,gains,certify=False):
    T0=B.jets(0.,q)[:,1:3];H=gram(T0)
    peak=np.zeros((len(gains),2));where=np.zeros((len(gains),2,3))
    window=np.zeros_like(peak)
    if certify:
        a0=B.added_tangents(0.,q)
        initial=intervals(T0-a0,a0,B.true_scales.ratio(0.))
    for t in times:
        if t==0:continue
        base=B.jets(t,q)[:,1:3];dw=b[:,1:3]@curve(ws,t,clock);dp=curve(ps,t,clock)
        if certify:
            add=B.added_tangents(t,q);raw=base-add;pair=B.true_scales.ratio(t)
        for i,g in enumerate(gains):
            A,Ainv=factors(actual_matrix(g*dp));extra=(g*dw)@Ainv
            T=base@A+extra;err=spectrum(T,H)[0]
            for k in range(2):
                j=int(err[:,k].argmax())
                if err[j,k]>peak[i,k]:peak[i,k]=err[j,k];where[i,k]=[t,*q[j]]
            if certify:
                enclosed,_=window_peak(initial,intervals(raw@A,add@A+extra,pair))
                window[i]=np.maximum(window[i],enclosed.max(axis=0))
    return peak,where,window


def main():
    ctx.prec=172
    p=Path('previous');o=Path('world');o.mkdir(exist_ok=True)
    B,data,previous,Rend,oldcheck=restore(p);marks=required_marks(B)
    active=np.asarray(previous['active']).reshape(-1,3)
    centers=unique_rows(np.vstack((points((8,8),.5),np.rint(128*active[:,1:]).astype(np.int64)%128/128)))
    rad=3/16
    q=unique_rows(np.vstack((active[:,1:],points((41,49),.343),data['material_sites'][::5],sample_disks(B.patches,19))))
    hgrid=(35,39);hq=points(hgrid);gq=unique_rows(np.vstack((points((43,47),.617),B.g['q'][::4],sample_disks(B.patches,21))))
    H=gram(B.jets(0.,q)[:,1:3])
    T0=B.jets(0.,hq)[:,1:3];ref=Periods(T0.reshape(*hgrid,2,3))
    b,hb,gb=[jets(x,centers,rad) for x in (q,hq,gq)]
    real=B.jets(1.,q[:80])[:,1:3]
    Pcheck=actual_matrix(np.array([.02,-.017,.012,.009,-.005,.004]))
    Dcheck=.022*np.roll(real,1,axis=2)
    audit_result=audit(real,Dcheck,Pcheck,.4*Dcheck)
    hfd=check_period_columns(B,hq,hb,hgrid)
    hp_cap=float(previous['period_and_area'][str(previous['selected'])][0])
    clock=np.unique(np.r_[B.ts[::9],B.ts[[0,1,2,3,23,77,139,140,144,164,168,191,192,193,194,195,291,327,328,-1]],
                           active[:,0],(np.arange(25)+.349)/25])
    ws=[];ps=[];progress=[]
    for t in clock:
        w,pc,row=solve(B,t,q,H,b,hq,hb,hgrid,ref.H,ref.density.mean(),gq,gb,hp_cap)
        ws.append(np.rint(w*DEN).astype(np.int64));ps.append(np.rint(pc*DEN).astype(np.int64));progress.append(row)
    ws,ps=np.array(ws),np.array(ps)
    norm=max(bound_rows(row).upper() for row in ps)
    if ws[0].any() or ps[0].any() or not norm<arb(1)/8:raise ArithmeticError('positive complete affine coefficient path')
    np.savez_compressed(o/'integrable_affine_and_dual_displacement_controls_for_the_actual_first_metric.npz',
                        clock=clock,world=ws,matrix=ps,centers=centers,radius=rad,denominator=DEN,
                        incoming=int(previous['selected']))
    gains=[0.,1.,.5,.25,.125,.0625]
    work_times=np.unique(np.r_[clock,B.ts[::4],(np.arange(61)+.735)/61])
    work,wat,_=prices(B,q,work_times,b,clock,ws,ps,gains)
    candidates=[0]+[i for i in range(1,len(gains)) if work[i].max()<work[0].max()-1e-8]
    hg=(47,53);hplaces=points(hg);bh=jets(hplaces,centers,rad)
    ref2=Periods(B.jets(0.,hplaces)[:,1:3].reshape(*hg,2,3));ht=np.unique(np.r_[data['period_times'],clock,(np.arange(41)+.731)/41])
    HH=[];area=[]
    for t in ht:
        T=B.jets(t,hplaces)[:,1:3];D=bh[:,1:3]@curve(ws,t,clock);pc=curve(ps,t,clock)
        states=[Periods(physical_jets(T,gains[i]*D,actual_matrix(gains[i]*pc)).reshape(*hg,2,3)) for i in candidates]
        HH.append([a.H for a in states]);area.append([float(a.density.mean()) for a in states])
    vals=np.asarray(HH);area=np.asarray(area)
    harmonic_values={i:[float(distances(vals[:,k],ref2.H).max()),*period_record(vals[:,k],ht,B.ts),
                         float(np.max(abs(np.log(area[:,k]/ref2.density.mean()))))] for k,i in enumerate(candidates)}
    passed=[i for i in candidates if not i or harmonic_values[i][0]<=harmonic_values[0][0]+2e-8]
    if len(passed)>3:passed=[0,*sorted(passed[1:],key=lambda i:work[i].max())[:2]]
    qq=unique_rows(np.vstack((q,data['material_sites'],points((59,67),.261),active[:,1:])))
    tt=np.unique(np.r_[data['reference_times'],clock,(np.arange(97)+.287)/97])
    held,worst,windows=prices(B,qq,tt,jets(qq,centers,rad),clock,ws,ps,[gains[i] for i in passed],True)
    ids=[i for j,i in enumerate(passed) if i and held[j].max()<held[0].max()-1e-8]
    gx=unique_rows(np.vstack((gq,points((57,65),.419),sample_disks(B.patches,41))));basis=jets(gx,centers,rad)
    times=np.unique(np.r_[B.ts,ht,(np.arange(83)+.793)/83]);costs={i:np.zeros(4) for i in [0,*ids]};fail={}
    if ids:
        for t in times:
            Y=B.jets(t,gx);dev=basis@curve(ws,t,clock);pc=curve(ps,t,clock)
            for i in costs:
                if i in fail:continue
                Z=physical_jets(Y,gains[i]*dev,actual_matrix(gains[i]*pc))
                try:v=shape(Z,B.g['fun'],float(B.cap)/10)[0].max(0)
                except (ArithmeticError,np.linalg.LinAlgError) as err:fail[i]=[float(t),str(err)];continue
                if not np.all(np.isfinite(v)):raise ArithmeticError('nonfinite shape maximum')
                costs[i]=np.maximum(costs[i],v)
                if v.max()>=1:fail[i]=[float(t),float(v.max())]
    mark=centered_mark_loss(ws[-1],centers,rad,marks)
    whole=terminal_budget(ws[-1],centers,rad);terminal=bound_rows(ps[-1]).upper()
    signed=[];image=[]
    for gain in gains:
        sep=(1-gain*terminal).sqrt()
        drift=gain*terminal*Rend/(1+sep)
        signed.append([str((arb(a).lower()-(drift+gain*mark/sep)/B.cap).lower()) for a in B.endpoint['signed']])
        image.append(str((arb(B.endpoint['image']).lower()-drift-gain*whole/sep).lower()))
    good=[i for i in ids if i not in fail and costs[i].max()<1 and min(map(arb,signed[i]))>arb(3)/10 and arb(image[i])>0]
    selected=min(good,key=lambda i:(windows[passed.index(i)].max(),held[passed.index(i)].max())) if good else 0
    special=int(np.flatnonzero(ht==B.ts[328])[0])
    L0=np.linalg.inv(np.linalg.cholesky(ref2.H))
    sH={i:np.linalg.eigvalsh(L0@vals[special,j]@L0.T).tolist() for j,i in enumerate(candidates)}
    sample_points=hplaces
    recorded=B.jets(B.ts[328],sample_points)[:,0]
    close=jets(sample_points,centers,rad)[:,0]@curve(ws,B.ts[328],clock)
    matrix=curve(ps,B.ts[328],clock)
    radial={}
    for i in candidates:
        shift=physical_jets(recorded,gains[i]*close,actual_matrix(gains[i]*matrix))-recorded
        radial[i]=float(np.linalg.norm(shift-shift[0],axis=1).max())
    record=dict(knot_328_intent='marked harmonic eigenvalues relative to phase zero on the actual returned images',
                knot_328_generalized_eigenvalues=sH,knot_328_grid_translation_removed_maxima=radial,
                actual_parent=B.bound,incoming_world=previous['selected'],fixed_metric='first induced Gram of world 11',inherited_check=oldcheck,
                schur_and_differential_audit=audit_result,period_shape_adjoint_audit=hfd,control_shape=list(ws.shape),affine_controls=6,affine_spectral_deviation=str(norm),
                immutable_diameter=str(B.cap),terminal_world_radius=str(Rend),signed=signed,image=image,
                working_grid=[len(work_times),len(q)],work=work.tolist(),gains=gains,knot_response=progress,
                marked_periods_and_area=harmonic_values,period_times=len(ht),held_grid=[len(tt),len(qq)],held_gains=passed,
                held=held.tolist(),area_normalization_window=windows.tolist(),worst=worst.tolist(),spectrally_eligible=ids,
                geometry_grid=[len(times),len(gx)] if ids else [0,0],sampled_geometry={i:v.tolist() for i,v in costs.items()} if ids else {},
                failed_geometry=fail,physically_eligible=good,chosen=selected)
    report(o,'physical_affine_and_local_displacement_fields_fitted_together_on_the_fixed_first_metric.json',record)
    print('complete actual affine and local finite Gram cone verdict',record,flush=True)


if __name__=='__main__':main()
