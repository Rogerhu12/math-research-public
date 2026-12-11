"""Reconstruct the retained world in one explicit dyadic atlas and vary all its Cartesian spline controls."""
from pathlib import Path
import json
import numpy as np
from flint import arb,ctx
import spline
from project_actual_world_sheets_through_a_full_scalar_periodic_material_field import SheetBlend
import geometry as geom
import carried_true_metric_and_focal_world as accepted
import finite_quartic_torus_diameter_and_endpoints as cert
from selected_jackson_jet_bank_before_dyadic_world_reconstruction import ID,ZIP

old=accepted.old
SH=cert.SH
DEN=2**28
OUT='actual_explicit_quintic_reconstruction_and_physical_gradient_steps_on_the_second_torus.json'
PAR='selected_dyadic_biquintic_movie_after_all_coordinate_gradient_steps_on_the_second_torus.npz'


def recover(p):
    source,sha=accepted.ID,accepted.ZIP
    try:
        accepted.ID,accepted.ZIP=ID,ZIP
        W,original,labels,fields,clock,paths,current,earlier=accepted.reopen(p)
    finally:accepted.ID,accepted.ZIP=source,sha
    r=json.loads((p/accepted.OUT).read_text())
    if not r['finished'] or r['parent']!=source or r['old_selected']!=current:raise ArithmeticError('different physical two-jet search')
    if r['selected'] is not None:ix,k=r['selected']
    elif r['geometric_fallback'] is not None:_,ix,k=r['geometric_fallback']
    else:ix=current;k=0
    branches={b['path']:b for b in r['branches']}
    if ix not in branches and k!=0:raise ArithmeticError('saved physical branch is missing')
    branch=branches[ix] if ix in branches else r['branches'][0]
    with np.load(p/('priced_focal_impulses_for_path_%d.npz'%branch['path']),allow_pickle=False) as z:
        if int(z['denominator'])!=accepted.patch.MOTION_DEN or not np.array_equal(z['base_weights'],paths[branch['path']]):raise ArithmeticError('different physical hot-site impulses')
        cfg=z['config'].copy();field=(z['fields'][k].copy() if ix==branch['path'] else np.zeros(len(cfg),int))
    def sampled(q):
        b0=old.op.basis(q,labels);b1=old.op.basis(q,[]);P=accepted.patch.basis(q,cfg)
        def at(t):
            weight=old.at(clock,paths[ix],t)/old.DEN
            f=old.at(clock,fields.swapaxes(0,1),t)/old.parent.DEN
            c=np.einsum('k,kij->ij',weight,f)
            B=b0 if t in (0.,1.) else b1+(t**6+(1-t)**6)*(b0-b1)
            x=original(t,q)+B@c
            return x+P@(accepted.patch.factors(t,cfg)*(field/accepted.patch.MOTION_DEN)[:,None])
        return at
    return W,sampled,clock,ix,k,cfg,old.parent.ep.ep.points((25,29))


def points(sh,offset=0.):
    return np.stack(np.meshgrid((np.arange(sh[0])+offset)/sh[0],(np.arange(sh[1])+offset)/sh[1],indexing='ij'),axis=-1).reshape(-1,2)


def directions(K,t,B,L,first,frame,blend):
    raw=B.jets(K.astype(float)/DEN);T=raw[:,1:3]
    z=np.linalg.solve(L,T);e,v=np.linalg.eigh(z@z.swapaxes(1,2))
    rot=(v*(1/np.sqrt(e))[:,None,:])@v.swapaxes(1,2);ideal=L@(rot@z)
    deficit=np.max(abs(e-1),axis=1);den=max(.05,float(max(deficit)))
    modes=[]
    # The spatially varying preferred frame is integrated back to actual periodic world coordinates.
    # Our FFT convention differentiates by positive imaginary frequency.
    k=2*np.pi*np.fft.fftfreq(SH[0],1/SH[0])[:,None];l=2*np.pi*np.fft.fftfreq(SH[1],1/SH[1])[None]
    w2=k*k+l*l;u=w2.copy();u[0,0]=1.
    for freq,weight,frozen in [(4.,np.ones(len(z)),True),(8.,.18+1.5*(deficit/den)**3,False)]:
        delta=(weight[:,None,None]*(ideal-T)).reshape(*SH,2,3)
        a=np.fft.fft2(delta,axes=(0,1))
        f=(-1j*k[...,None]*a[:,:,0]-1j*l[...,None]*a[:,:,1])/(u*(1+w2/(2*np.pi*freq)**2)**2)[:,:,None]
        f[0,0]=0.;y=np.fft.ifft2(f,axes=(0,1)).real
        alpha=min(1.,8*t) if frozen else 1.
        modes.append(np.rint(DEN*alpha*spline.filter_sites(y)).astype(np.int64))
    # A time-dependent world scale explicitly competes with the full three-coordinate directions on this same fixed g.
    factor=np.sqrt(2./(e[:,0].min()+e[:,1].max()))-1.
    modes.append(np.rint(min(1.,8*t)*factor*K.astype(float)).astype(np.int64))
    stats=[]
    for metric in (L,frame):
        if t==0.:
            modes.append(np.zeros_like(K,dtype=np.int64));stats.append(None)
        else:
            value,price=blend.step(raw,first,metric);stats.append(price)
            modes.append(np.rint(DEN*spline.filter_sites(value.reshape(*SH,3))).astype(np.int64))
    if t==0.:
        modes.append(np.zeros_like(K,dtype=np.int64));stats.append(None)
    else:
        value,price=blend.two_fields(raw,first,frame);stats.append(price)
        modes.append(np.rint(DEN*spline.filter_sites(value.reshape(*SH,3))).astype(np.int64))
    return modes,stats


def least_eigenvalue(T):
    a=(T[:,0]*T[:,0]).sum(-1);b=(T[:,0]*T[:,1]).sum(-1);c=(T[:,1]*T[:,1]).sum(-1)
    return .5*(a+c-np.hypot(a-c,2*b))


def whole_edge_lower(A,B,attained,tolerance=2e-8):
    # Jensen's exact quadratic Gram difference bounds every time, at each of these material sites.
    # Maintain a separately attained upper bound on the least eigenvalue over this and all earlier visited edges.
    stack=[(A,B,0)];lower=np.inf;vis=0
    while stack:
        a,b,level=stack.pop();u=b-a;ga=least_eigenvalue(a);gb=least_eigenvalue(b);vis+=len(a)
        a0=(u[:,0]**2).sum(-1);a1=(u[:,1]**2).sum(-1);a2=(u[:,0]*u[:,1]).sum(-1)
        c=.5*(a0+a1+np.hypot(a0-a1,2*a2))
        v=np.clip(.5+(ga-gb)/(2*np.maximum(c,1e-30)),0.,1.)
        bound=(1-v)*ga+v*gb-v*(1-v)*c
        w=least_eigenvalue(a+v[:,None,None]*u)
        attained=min(attained,float(min(ga.min(),gb.min(),w.min())))
        split=(bound<attained-tolerance) if level<17 else np.zeros(len(a),bool)
        if (~split).any():lower=min(lower,float(bound[~split].min()))
        if split.any():
            aa=a[split];bb=b[split];mid=.5*(aa+bb)
            stack.extend(((aa,mid,level+1),(mid,bb,level+1)))
    return lower,attained,vis


def main():
    ctx.prec=185;p=Path('previous');o=Path('world');o.mkdir(exist_ok=True)
    W,sampled,clock,ix,k,cfg,marks=recover(p)
    fit=old.parent.aff.mob.sw.fit;g=W.raw[2];ref=W.raw[4]
    tk=np.unique(np.r_[W.raw[1],clock,cfg[:,0],np.clip(cfg[:,0]-cfg[:,4],0,1),np.clip(cfg[:,0]+cfg[:,4],0,1)])
    q=points(SH);base=sampled(q);B=geom.Basis(q,*SH,2);L=np.linalg.cholesky(ref.at(q))
    shape=(len(tk),*SH,3);basefile=Path('work_quintic_coefficients.i4');K=np.memmap(basefile,mode='w+',dtype='<i4',shape=shape)
    V=np.memmap('work_quintic_primitive_fields.i4',mode='w+',dtype='<i4',shape=(6,*shape))
    blend=SheetBlend(SH);sheet_stats=[]
    for j,t in enumerate(tk):
        X=base(float(t))[:,0].reshape(*SH,3)
        fil=np.rint(DEN*spline.filter_sites(X)).astype(np.int64)
        if abs(fil).max()>=2**31:raise ArithmeticError('world coefficient range')
        K[j]=fil
        if j==0:
            first=B.jets(K[j].astype(float)/DEN);fr=first[:,1:3];frame=np.linalg.cholesky(fr@fr.swapaxes(1,2))
        mode,detail=directions(K[j],float(t),B,L,first,frame,blend);sheet_stats.append(detail)
        for a,u in enumerate(mode):
            if abs(u).max()>=2**31:raise ArithmeticError('world increment range')
            V[a,j]=u
    K.flush();V.flush();cert.DEN=16*DEN
    choices=[(-1,0)]+[(a,h) for a in range(3) for h in (16,8,4,2,1)]+[(a,h) for a in (3,4,5) for h in (12,4,1)]
    def coef(stage,j):
        a,h=choices[stage];v=16*K[j].astype(np.int64)
        return v if a<0 else v+h*V[a,j].astype(np.int64)
    cert.prepare();s0={};lows={};ends=[];rads=[];usable=[]
    for j,(a,h) in enumerate(choices):
        code=(1,h) if a==1 else (0,0)
        if code not in s0:
            init=coef(j,0);s0[code]=cert.diameter(init);lows[code]=cert.diameter_lower(init)
        ep=cert.endpoints(coef(j,0),coef(j,-1),marks,W.raw[5]['signed'],s0[code])
        dlo,pair=lows[code];ep['D_lower_rational']=[dlo.numerator,dlo.denominator];ep['D_lower_witness']=pair
        ends.append(ep);rads.append(np.nextafter(float(s0[code])/10,np.inf))
        if j==0 or ep['valid']:usable.append(j)
    # Preserve the new exact baseline even if a refined geometry screen finds a violation.
    np.savez_compressed(o/'unoptimized_explicit_second_torus_reference_coefficients.npz',controls=np.asarray(K),times=tk,denominator=DEN,source=ID,selected=[ix,k])
    S=dict(finished=False,parent=ID,source_zip=ZIP,input=[ix,k],ref=ref.sha,choices=choices,rank_one_programs=sheet_stats,ends=ends,grids={},selected=None)
    write=lambda:(o/OUT).write_text(json.dumps(S))
    write()
    qs=fit.unique_rows(np.vstack((W.raw[6][::2],W.raw[9][:,1:3],points((43,49),.397),points((35,41),.781))))
    qg=fit.unique_rows(np.vstack((g['BG'].x,W.raw[9][:,1:3],cfg[:,1:3],points((41,47),.628),points((37,43),.281))))
    bw=geom.Basis(qs,*SH,1);bg=geom.Basis(qg,*SH,2);wh=np.linalg.inv(np.linalg.cholesky(ref.at(qs)))
    times=np.unique(np.r_[tk,(tk[1:]+tk[:-1])/2,W.raw[7][::4],(np.arange(91)+.73)/91])
    geo=np.unique(np.r_[tk,(tk[1:]+tk[:-1])/2,W.raw[8][::3],(np.arange(101)+.283)/101])
    S['grids']=dict(spectrum=[len(times),len(qs)],geometry=[len(geo),len(qg)])
    cache={}
    def bases(t,basis):
        j=int(np.clip(np.searchsorted(tk,t,side='right')-1,0,len(tk)-2));w=(t-tk[j])/(tk[j+1]-tk[j])
        rows=cache.setdefault(id(basis),{})
        for l in list(rows):
            if l not in (j,j+1):del rows[l]
        for l in (j,j+1):
            if l not in rows:
                rows[l]=[basis.jets(A[l].astype(float)/DEN) for A in (K,*V)]
        mixed=[(1-w)*x+w*y for x,y in zip(rows[j],rows[j+1])]
        return mixed[0],mixed[1:]
    scores=np.zeros((len(choices),2));gs=np.zeros((len(choices),3));geom_peaks=np.zeros_like(gs)
    induced=np.zeros_like(scores);initial_frames={}
    for i in usable:
        unscaled=bw.jets(coef(i,0).astype(float)/(16*DEN))[:,1:3]
        initial_frames[i]=np.linalg.inv(np.linalg.cholesky(unscaled@unscaled.swapaxes(1,2)))
    # Keep all endpoint-protected physical trials for the fixed tensor. Price the original and every improving
    # trial against both signed contact banks; a candidate rejected by the metric cannot be accepted.
    node_values=set(tk);previous_frames={};time_bound=np.ones(len(choices));found=np.full(len(choices),np.inf);vis=np.zeros(len(choices),np.int64)
    own_prev={};own_bound=np.ones(len(choices));own_found=np.full(len(choices),np.inf);own_vis=np.zeros(len(choices),np.int64)
    for j,t in enumerate(times):
        Z,D=bases(float(t),bw)
        for i in usable:
            a,h=choices[i];T=Z[:,1:3] if a<0 else Z[:,1:3]+h/16*D[a][:,1:3]
            Y=wh@T;e=np.linalg.eigvalsh(Y@Y.swapaxes(1,2))
            scores[i]=np.maximum(scores[i],[1-e[:,0].min(),e[:,1].max()-1])
            R=initial_frames[i]@T;v=np.linalg.eigvalsh(R@R.swapaxes(1,2))
            induced[i]=np.maximum(induced[i],[1-v[:,0].min(),v[:,1].max()-1])
            found[i]=min(found[i],float(e[:,0].min()));own_found[i]=min(own_found[i],float(v[:,0].min()))
            if t in node_values:
                if i in previous_frames:
                    edge,found[i],count=whole_edge_lower(previous_frames[i],Y,found[i]);time_bound[i]=min(time_bound[i],edge);vis[i]+=count
                previous_frames[i]=Y.copy()
                if i in own_prev:
                    edge,own_found[i],count=whole_edge_lower(own_prev[i],R,own_found[i]);own_bound[i]=min(own_bound[i],edge);own_vis[i]+=count
                own_prev[i]=R.copy()
        if (j+1)%100==0:S['spectral_progress']=[j+1,scores.tolist()];write()
    sampled=scores.copy();scores[:,0]=np.maximum(scores[:,0],1-time_bound)
    S['sampled_spectrum']=sampled.tolist()
    S['whole_time_on_held_sites']=dict(maximum_deficit_majorants=(1-time_bound).tolist(),attained_deficits=[float(1-found[i]) if i in usable else None for i in range(len(choices))],interval_rows=vis.tolist())
    induced_sample=induced.copy();induced[:,0]=np.maximum(induced[:,0],1-own_bound)
    S['own_initial_whole_time_on_held_sites']=dict(deficit_majorants=(1-own_bound).tolist(),
        attained_deficits=[float(1-own_found[i]) if i in usable else None for i in range(len(choices))],interval_rows=own_vis.tolist())
    fixed_better=[i for i in usable if i and max(scores[i])<max(sampled[0])-1e-9]
    initial_better=[i for i in usable if i and choices[i][0]!=1 and max(induced[i])<max(induced_sample[0])-1e-9]
    better=sorted(set([0]+fixed_better+initial_better))
    live=set(better);overloads={}
    for j,t in enumerate(geo):
        Z,D=bases(float(t),bg)
        for i in list(live):
            a,h=choices[i];X=Z if a<0 else Z+h/16*D[a]
            cur=old.op.geometry_rows(X,None,rads[i],g['fun'],0)[1]
            geom_peaks[i]=np.where(np.asarray(cur)>gs[i],float(t),geom_peaks[i]);gs[i]=np.maximum(gs[i],cur)
            if max(cur)>=1. and str(i) not in overloads:
                from fractions import Fraction as R
                node=int(np.clip(np.searchsorted(tk,t,side='right')-1,0,len(tk)-2))
                tf=(R(float(t))-R(float(tk[node])))/(R(float(tk[node+1]))-R(float(tk[node])))
                share=(coef(i,node),coef(i,node+1),tf);target=R(*ends[i]['D_rational'])/10
                required=R(*ends[i]['D_lower_rational'])/10;kind=int(np.argmax(cur))
                if kind==0:
                    _,a,vec,_=accepted.patch.contact(X,rads[i])
                    args=(qg[a],vec.tolist());extra={};witness=dict(kind='focal',q=qg[a].tolist(),direction=vec.tolist())
                else:
                    N=np.cross(X[:,1],X[:,2]);N/=np.linalg.norm(N,axis=1,keepdims=True)
                    hit=np.empty((len(X),2));ixx=np.empty(hit.shape,np.int32)
                    g['fun'](len(X),np.ascontiguousarray(X[:,0]),np.ascontiguousarray(N),hit,ixx)
                    delta=X[ixx,0]-X[:,None,0];rr=2*np.einsum('nid,nd->ni',delta,N)/(delta*delta).sum(-1)
                    sg=(-1 if kind==1 else 1);a,b=np.unravel_index((sg*rr).argmax(),rr.shape)
                    args=(qg[a],[]);extra=dict(other=qg[ixx[a,b]],sign=sg)
                    witness=dict(kind='normal chord',q=qg[a].tolist(),other=extra['other'].tolist(),sign=sg)
                witness.update(time=float(t),knot=node,at_working_cap=cert.certify_overload(*share,*args,target,**extra),
                               at_true_diameter_lower=cert.certify_overload(*share,*args,required,**extra))
                overloads[str(i)]=witness
            if i and max(gs[i])>=1:live.remove(i)
        if (j+1)%80==0:S['geometry_progress']=[j+1,sorted(live),gs.tolist()];write()
    wanted=[i for i in live if i in fixed_better and ends[i]['valid']]
    sel_initial=min((i for i in live if i in initial_better and ends[i]['valid']),key=lambda i:max(induced[i]),default=None)
    sel=min(wanted,key=lambda i:max(scores[i]),default=None)
    best_changed=min((i for i in better if i),key=lambda i:(max(gs[i])>=1,max(scores[i])),default=None)
    saved=0 if sel is None else sel
    out=np.lib.format.open_memmap('selected_quintic_control_array.npy',mode='w+',dtype='<i8',shape=shape)
    for j in range(len(tk)):out[j]=coef(saved,j)
    out.flush();np.savez_compressed(o/PAR,controls=out,times=tk,denominator=16*DEN,choice=saved,ref=ref.sha,source=ID)
    if sel_initial is not None and sel_initial!=saved:
        a,h=choices[sel_initial];np.savez_compressed(o/'independently_accepted_world_against_the_same_exact_initial_metric.npz',
            increment=np.asarray(V[a]),numerator=h,gain_denominator=16,denominator=DEN,source=ID,choice=sel_initial)
    if best_changed is not None and best_changed!=saved:
        with (o/'other_true_bounded_quintic_world_direction.npz').open('wb') as f:
            a,h=choices[best_changed];np.savez_compressed(f,increment=np.asarray(V[a]),numerator=h,gain_denominator=16,denominator=DEN,source=ID,choice=best_changed)
    sf=(35,39);qh=points(sf);bh=geom.Basis(qh,*SH,1)
    target=old.op.Distribution(old.parent.aff.mob.af.fake(ref,qh,sf))
    compare=old.JacksonChart(7,64);target_mom=compare.moments(target)
    base_H=old.parent.aff.op.coords(target.p.H)
    law_times=np.unique(np.r_[tk[::8],tk[-1],(np.arange(73)+.318)/73])
    laws={str(i):np.zeros(5) for i in set([0,saved]+([] if best_changed is None else [best_changed]))}
    for t in law_times:
        Z,D=bases(float(t),bh)
        for key,value in laws.items():
            i=int(key);amplitude,h=choices[i]
            X=Z if amplitude<0 else Z+h/16*D[amplitude]
            dist=old.op.Distribution(X[:,1:3].reshape(*sf,2,3))
            lower,upper,_,_=compare.residual(dist,target_mom)
            price=np.r_[abs(old.parent.aff.op.coords(dist.p.H)-base_H),abs(dist.affinity-target.affinity),lower,upper]
            value[:]=np.maximum(value,price)
    S['candidate_own_initial_tensor_sides']=induced.tolist()
    S['own_initial_sampled_spectrum']=induced_sample.tolist();S['same_initial_candidates']=initial_better
    S['independently_accepted_against_the_same_physical_initial_metric']=sel_initial
    S['rational_overloads']=overloads;S['peak_geometry_times']=geom_peaks.tolist()
    S['harmonic_grid']=[len(law_times),*sf]
    S['fixed_reference_harmonic_affinity_and_registered_jackson']={k:v.tolist() for k,v in laws.items()}
    S.update(finished=True,selected=sel,best_changed=best_changed,spectrum=scores.tolist(),geometry=gs.tolist(),complete_geometry=sorted(live));write()
    print('explicit initial and full time dyadic physical second torus',SH,len(tk),S['grids'],ix,k,'base',ends[0],scores[0].tolist(),gs[0].tolist(),
        'selected',sel,None if sel is None else [choices[sel],ends[sel],scores[sel].tolist(),gs[sel].tolist()],
        'best changed',best_changed,None if best_changed is None else [choices[best_changed],scores[best_changed].tolist(),gs[best_changed].tolist()],
        'initial induced tensor',induced[0].tolist(),induced[saved].tolist(),'own fixed initial selection',sel_initial,None if sel_initial is None else [choices[sel_initial],induced[sel_initial].tolist(),gs[sel_initial].tolist()],'exact overloads',overloads,flush=True)


if __name__=='__main__':main()
