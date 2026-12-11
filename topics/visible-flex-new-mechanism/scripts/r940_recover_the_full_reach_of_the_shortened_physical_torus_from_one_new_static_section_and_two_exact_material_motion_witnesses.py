"""Close a larger initial-diameter tube with one static section and a rigorously sufficient body scale."""
import json
from pathlib import Path

import numpy as np
from flint import arb,ctx
from scipy.optimize import minimize

import true_physical_subinterval_with_both_material_ports as window
import conformal_weighted_area as conformal
import cover_released_conformal as tube
from selected_measured_physical_subinterval import ID,ZIP

end=window.end
reg=window.reg
fit=window.fit
curved=window.curved
OUT='one_static_enlarged_radius_and_two_reoptimized_signed_witnesses_on_the_shortened_true_torus_movie.json'
PAR='the_proposed_initial_physical_section_with_signed_mark_weights_and_body_and_terminal_similarities.npz'
DEN=2**30
WDEN=2**26


def rigid(a,b,weights,sign):
    ca=weights@a;cb=weights@b;x=a-ca;y=b-cb
    U,s,Vh=np.linalg.svd((weights[:,None]*x).T@y)
    correction=np.array([1.,1.,sign*np.linalg.det(U@Vh)])
    R=(U*correction)@Vh
    costs=np.sum((x@R-y)**2,axis=1)
    return float(weights@costs),costs


def best_weights(a,b,sign,seed):
    def fun(w):
        v,d=rigid(a,b,w,sign);return -v,-d
    starts=[seed,np.full(len(a),1/len(a))]
    best=(rigid(a,b,seed,sign)[0],seed)
    for x in starts:
        op=minimize(fun,x,jac=True,method='SLSQP',bounds=[(0.,1.)]*len(a),
            constraints=[dict(type='eq',fun=lambda v:v.sum()-1.,jac=lambda v:np.ones_like(v))],
            options=dict(maxiter=190,ftol=1.e-13))
        if not np.isfinite(op.x).all():continue
        w=np.maximum(op.x,0);w/=w.sum();val=rigid(a,b,w,sign)[0]
        if val>best[0]:best=(val,w)
    w=best[1];v=np.maximum(0,np.rint(WDEN*w)).astype(np.int64)
    v[np.argmax(v)]+=WDEN-int(v.sum())
    if v.min()<0 or v.sum()!=WDEN:raise ArithmeticError('material witness weights')
    return v


def main():
    ctx.prec=190;p=Path('previous');out=Path('world');out.mkdir(exist_ok=True)
    read=lambda n:json.loads((p/n).read_text())
    bind=read('bound_complete_physical_parent.json');wr=read(window.OUT)
    if bind['run']!=ID or bind['sha256']!=ZIP or not wr['finished'] or wr['selected'] is not None:
        raise ArithmeticError('different priced subinterval')
    sub=next(v for v in wr['trials'] if [v['start'],v['stop']]==[1,332]);i,j=1,332
    original=read(window.EP)['unchanged_endpoint_proof'];report=read(window.REC)
    model,view=curved.load(p/window.PRE);K,ts,g=model.K,model.ts,model.g
    if fit.digest(K)!=wr['source'] or report['trials'][report['selected']]['all_tube_slabs']!=332:
        raise ArithmeticError('different complete covered world')
    D=arb(sub['raw_cap']);ai,aj=[list(map(arb,v)) for v in sub['raw_areas']]
    Dphys=arb(sub['initial_diameter'])
    tr=original['diameter_tree']
    d0=(arb(int(tr['sq'])).sqrt()/2**24-2*arb(float(tr['rounding']))).lower()
    if not d0>0:raise ArithmeticError('nonpositive first physical diameter witness')
    required=(D/d0*(arb(original['raw_area'][0][1])/ai[0]).sqrt()).upper()
    alpha=max(DEN,int(np.ceil(float(required)*DEN))+2)
    if arb(alpha)/DEN<required:raise ArithmeticError('body similarity rounded inward')
    b0,box=window.exact_pole(ts[i],g['maps']);b1,_=window.exact_pole(ts[j],g['maps'])
    chart=g['chart'];C=g['c'];mats=[[v[k] for v in chart['layers']]+[C['chart'][g['ix']][k]] for k in (0,-1)]
    dens=[int(chart['denominator'])]*len(chart['layers'])+[int(C['chart_denominator'])]
    q=end.points((25,29));labels=g['locks'].labels
    marks=[]
    for k,side,b in ((i,0,b0),(j,1,b1)):
        stop=0 if side==0 else -1
        marks.append([end.transformed(end.mapped_endpoint(K[k],q[z],mats[side],dens,g['f']['registered_shift'][stop]),b)
                      for z in labels])
    numeric=[np.array([[float(v.mid()) for v in a] for a in group]) for group in marks]
    signed_seed=[]
    for v in original['signed']:
        w=np.zeros(len(labels));w[[labels.index(z) for z in v['labels']]]=v['weights'];signed_seed.append(w/w.sum())
    S=dict(source=wr['source'],window=[i,j],prior_diameter=str(Dphys),old_initial_raw_chord=str(d0),
        required_body_scale=str(required),body_ticks=alpha,scale_denominator=DEN,trials=[],selected=None,finished=False)
    def save():fit.report(out,OUT,S)
    save()
    beta_options=sorted(set([DEN,alpha,*[alpha+DEN//v for v in (512,256,128,64,32,16)]]))
    sl=(ai[0]/aj[1]).sqrt().lower();su=(ai[1]/aj[0]).sqrt().upper()
    for beta in beta_options:
        frac=arb(beta)/DEN;sig=[];weights=[]
        for idx,sign in enumerate((1,-1)):
            ticks=best_weights(numeric[0],numeric[1]*float((frac*(sl+su)/2).mid()),sign,signed_seed[idx]);weights.append(ticks.tolist())
            nz=np.flatnonzero(ticks)
            A,B,T=end.quadratic([marks[0][v] for v in nz],[marks[1][v] for v in nz],
                    dict(labels=list(range(len(nz))),weights=(ticks[nz]/WDEN).tolist(),sign=sign))
            if not B>0:raise ArithmeticError('zero weighted terminal variance')
            x=frac*sl;y=frac*su;val=A-T*T/B
            if T/B<x:val=A+B*x*x-2*T*x
            if T/B>y:val=A+B*y*y-2*T*y
            sig.append((val.sqrt()/D).lower() if val>0 else arb(0))
        image=(frac*arb(sub['image'])).lower()
        S['trials'].append(dict(beta_ticks=beta,signed=list(map(str,sig)),image=str(image),label_weights=weights,
            macro=bool(min(sig)>arb(3)/10 and image>0),all_noninitial_tube=bool(beta>=alpha)))
    save()
    eligible=[v for v in S['trials'] if v['macro'] and v['all_noninitial_tube']]
    if not eligible:
        S['finished']=True;save();print('no scaled terminal passed both protected signed motions',S,flush=True);return
    best=eligible[0];beta=best['beta_ticks'];aa=arb(alpha)/DEN;bb=arb(beta)/DEN
    # Only this one stationary surface requires a new directed tube proof. During
    # the initial scale ramp its reach can only increase. The old complete tube
    # covers the physical subpath at scale alpha and any larger terminal scale.
    mesh=np.stack([K[i],K[i]]);mp=g['maps'];clock=np.array([0.,1.]);pole=np.array(
        [float(v.mid()) for v in b0])
    slo=np.array([int(np.floor(float(z.lower())*2**45))-2 for z in b0],np.int64)
    shi=np.array([int(np.ceil(float(z.upper())*2**45))+2 for z in b0],np.int64)
    for k,z in enumerate(b0):
        if not arb(int(slo[k]))/2**45<z or not z<arb(int(shi[k]))/2**45:raise ArithmeticError('static pole enclosure')
    conformal.b_slab=lambda *args:(slo,shi,conformal.I(slo.astype(float)/2**45,shi.astype(float)/2**45))
    tube.actual=lambda:(mesh,clock,mp,dict(original,raw_diameter=str(D),raw_area=[list(map(str,ai)),list(map(str,ai))]))
    orig_report=tube.report
    def capture(directory,name,result):
        S['static_tube']=result
        S['all_time_tube']=result['focal_remaining']==0 and result['pair_remaining']==0
        orig_report(directory,name,result);save()
    tube.report=capture;tube.main()
    S['selected']=beta
    S['area_necessary_common_error']=str(((bb*bb-1)/(bb*bb+1)).lower())
    # Scalar motion leaves both marked periods invariant. Only the new initial
    # matrix is missing; the middle knots were already certified on this same raw world.
    previously=report['common_three_measures'];late=report['trials'][report['selected']]['terminal_measure']
    new,counts=window.directed.integrate([K[i]],out)
    S['marked_sites']=[i,315,327,332];S['new_initial_matrix']=list(map(str,new[0]))
    S['marked']=window.four.simultaneous([new[0],*[list(map(arb,v)) for v in (previously[1],previously[2],late)]])
    S['initial_marked_work']=counts;save()
    q=view['price_material'];L=np.linalg.inv(np.linalg.cholesky(view['held_reference_tensor']))
    def jets(t):
        tau=ts[i]+t*(ts[j]-ts[i]);_,P,b,f=model.state(float(tau))
        c=fit.context_at(g,ts,t,model.layers);z,J,_=model.material(q,t,c)
        return f*(J@reg.rational_jets(reg.Basis(z,*reg.SH,1).jets(P),b)[:,1:3])
    F=jets(0.);W=np.linalg.inv(np.linalg.cholesky(F@F.swapaxes(1,2)))
    def sides(T):return np.stack((curved.saved.spectral(T,L)[0],curved.saved.spectral(T,W)[0]))
    vv=sides(F);tt=np.unique(np.r_[view['price_times'],np.linspace(0.,1.,153),(ts[i:j+1]-ts[i])/(ts[j]-ts[i])])
    for k,t in enumerate(tt):
        T=jets(float(t));vv=np.maximum(vv,sides(float(aa)*T))
        if k+1==len(tt):vv=np.maximum(vv,sides(float(bb)*T))
        if (k+1)%128==0:S['checked_metric_times']=k+1;S['held_sides']=vv.tolist();save()
    S.update(finished=True,held_sides=vv.tolist(),checked_metric_times=len(tt),held_material=len(q))
    save();np.savez_compressed(out/PAR,source=wr['source'],original_clock=ts,physical_indices=[i,j],
        body_ticks=alpha,end_ticks=beta,denominator=DEN,labels=labels,weights=np.asarray(best['label_weights']),
        witness_denominator=WDEN,static_pole_lower=slo,static_pole_upper=shi)
    print('one static initial certificate controls the complete scaled physical subpath',
          {k:S[k] for k in ('body_ticks','selected','all_time_tube','held_sides','area_necessary_common_error','marked')},
          best['signed'],best['image'],S['static_tube'],flush=True)


if __name__=='__main__':main()
