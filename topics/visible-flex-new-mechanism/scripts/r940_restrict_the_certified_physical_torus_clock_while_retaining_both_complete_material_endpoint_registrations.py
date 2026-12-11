"""Use a true subinterval of the certified physical movie with the complete positive material clock."""
import json
from fractions import Fraction
from functools import lru_cache
from pathlib import Path

import numpy as np
from flint import arb,ctx

import cubic_pole_registered_torus as curved
import endpoint_conformal_proof as end
import directed_energy_pairs as directed
import four_true_torus_periods as four
from affine_conformal_rows import Periods
from selected_joined_integer_world import ID,ZIP

fit=curved.saved.fit
reg=curved.reg
REC='two_complete_joined_tori_with_early_tensor_and_both_late_marked_period_improvements.json'
PRE='the_selected_complete_time_path_with_both_changed_late_harmonic_classes.npz'
EP='a_physical_change_at_the_separated_marked_class_of_the_original_second_torus_spline.json'
OUT='the_true_physical_subinterval_and_complete_registered_time_of_the_certified_joined_torus.json'
PAR='the_selected_physical_subinterval_with_both_material_end_clocks_and_its_static_target_scale.npz'


def exact_pole(t,mp):
    nodes=list(map(lambda v:Fraction(float(v)),mp['knots']));t=Fraction(float(t))
    j=min(len(nodes)-2,max(0,int(np.searchsorted(mp['knots'],float(t),side='right')-1)))
    a=(t-nodes[j])/(nodes[j+1]-nodes[j]);d=int(mp['denominator'])
    p=[((1-a)*int(x)+a*int(y))/d for x,y in zip(mp['centers'][j],mp['centers'][j+1])]
    v=np.array(list(map(float,p)))
    return [arb(x.numerator)/x.denominator for x in p],end.I(np.nextafter(v,-np.inf),np.nextafter(v,np.inf))


def chord(pts):
    far=0.;pair=(0,0)
    for i in np.linspace(0,len(pts)-1,7,dtype=int):
        for _ in range(4):
            ds=np.sum((pts-pts[i])**2,axis=1);j=int(np.argmax(ds))
            if ds[j]>far:far=ds[j];pair=(int(i),j)
            i=j
    return np.sqrt(far),pair


def marked_rms(a,b,w,sign):
    a=a-np.sum(w[:,None]*a,axis=0);b=b-np.sum(w[:,None]*b,axis=0)
    cross=(w[:,None]*a).T@b
    s=np.linalg.svd(cross,compute_uv=False)
    cov=s.sum()-(2*s[-1] if sign*np.linalg.det(cross)<0 else 0.)
    return np.sqrt(max(0.,np.sum(w*(np.sum(a*a,axis=1)+np.sum(b*b,axis=1)))-2*cov))


def main():
    ctx.prec=187
    p=Path('previous');o=Path('world');o.mkdir(exist_ok=True)
    read=lambda n:json.loads((p/n).read_text())
    parent=read(REC);original=read(EP)['unchanged_endpoint_proof']
    receipt=read('bound_complete_physical_parent.json')
    if receipt['run']!=ID or receipt['sha256']!=ZIP:raise ArithmeticError('different certified joined physical movie')
    model,view=curved.load(p/PRE);K,ts,g=model.K,model.ts,model.g
    s=parent['trials'][parent['selected']]
    if fit.digest(K)!=s['world'] or s['all_tube_slabs']!=332 or model.extra_pole is not None:
        raise ArithmeticError('different selected full torus')
    qmarks=end.points((25,29));signed=original['signed']
    labels=np.unique(np.concatenate([v['labels'] for v in signed])).astype(int)
    if set(labels)-set(g['locks'].labels):raise ArithmeticError('endpoint labels not protected by all later material layers')
    idx=[np.searchsorted(labels,np.array(v['labels'],dtype=int)) for v in signed]
    wt=[np.array(v['weights'],dtype=float) for v in signed];wt=[a/a.sum() for a in wt]
    states=lru_cache(maxsize=28)(model.state)
    zm=[model.material(qmarks[labels],t,states(t)[0])[0] for t in (0.,1.)]
    grid=(25,29);qh=fit.points(grid);hb=reg.Basis(qh,*reg.SH,1)
    qq=fit.points((47,53),.417);bq=reg.Basis(qq,*reg.SH,1);bm=[reg.Basis(z,*reg.SH,1) for z in zm]
    mpos=[[],[]];md=[];hpp=[];dq=[]
    for k,t in enumerate(ts):
        _,P,b,scale=states(float(t))
        hpp.append(Periods(hb.jets(P)[:,1:3].reshape(*grid,2,3)).H)
        for z,B in enumerate(bm):mpos[z].append(scale*reg.rational_jets(B.jets(P),b)[:,0])
        delta,ext=chord(scale*reg.rational_jets(bq.jets(P),b)[:,0]);md.append(delta);dq.append(ext)
    hpp=np.array(hpp);hpp/=np.sqrt(np.linalg.det(hpp))[:,None,None]
    cp=np.einsum('iab,jba->ij',np.linalg.inv(hpp),hpp)/2
    dist=np.arccosh(np.maximum(cp,1.))
    ranges=np.zeros_like(dist)
    for i in range(len(ts)):
        for j in range(i+1,len(ts)):
            ranges[i,j]=max(ranges[i,j-1],dist[j,i:j].max())
    # First screen the two genuine weighted material rigid-motion components. The
    # sampled diameter and shape distances here are used only to nominate endpoints.
    answers=[]
    for i in range(len(ts)):
        for j in range(len(ts)):
            if i==j or (i==0 and j==len(ts)-1) or md[j]<=md[i]+.002:continue
            signs=[marked_rms(mpos[0][i][z],mpos[1][j][z],w,sg)/md[i] for z,w,sg in zip(idx,wt,(1,-1))]
            if min(signs)>.298:
                answers.append((ranges[min(i,j),max(i,j)],i,j,signs))
    low=arb(read('prior_true_initial_cage_for_the_second_torus.json')['raw_cap'])
    aa0=list(map(arb,original['raw_area'][0]));s0=list(map(arb,original['physical_s0']))
    astar=[(aa0[0]*s0[0]**2).lower(),(aa0[1]*s0[1]**2).upper()]
    chart=g['chart'];C=g['c']
    mats=[[v[k] for v in chart['layers']]+[C['chart'][g['ix']][k]] for k in (0,-1)]
    dens=[int(chart['denominator'])]*len(chart['layers'])+[int(C['chart_denominator'])]
    bounds={};caps={};true_marks={}
    def data(i):
        if i not in bounds:
            B,box=exact_pole(ts[i],g['maps'])
            aa=aa0 if i==0 else end.endpoint_area(K[i],box)
            bounds[i]=(B,box,aa)
        return bounds[i]
    def cap(i):
        if i not in caps:
            caps[i]=low if i==0 else end.initial_cap(K[i],data(i)[1])[0]
        return caps[i]
    def exact_positions(k,side):
        if (k,side) not in true_marks:
            b=data(k)[0];stop=0 if side==0 else -1
            true_marks[k,side]=[end.transformed(end.mapped_endpoint(K[k],qmarks[z],mats[side],dens,g['f']['registered_shift'][stop]),b) for z in labels]
        return true_marks[k,side]
    def proof(i,j):
        D=cap(i);B,_,ai=data(i);E,_,aj=data(j)
        left=exact_positions(i,0);right=exact_positions(j,1)
        sl=(ai[0]/aj[1]).sqrt().lower();su=(ai[1]/aj[0]).sqrt().upper()
        signed_ratios=[]
        for pos,row,sg in zip(idx,signed,(1,-1)):
            A,Bb,T=end.quadratic([left[k] for k in pos],[right[k] for k in pos],
                dict(labels=list(range(len(pos))),weights=row['weights'],sign=sg))
            if not Bb>0:raise ArithmeticError('zero material witness variance')
            u=A-T*T/Bb
            if T/Bb<sl:u=A+Bb*sl**2-2*T*sl
            if T/Bb>su:u=A+Bb*su**2-2*T*su
            signed_ratios.append((u.sqrt()/D).lower() if u>0 else arb(0))
        v0=(astar[0]/ai[1]).sqrt().lower();v1=(astar[1]/ai[0]).sqrt().upper()
        a,b=dq[j];d=np.array(end.transformed(end.at(K[j],qq[a],reg.DEN),E),object)-np.array(
            end.transformed(end.at(K[j],qq[b],reg.DEN),E),object)
        image=(v0*(sl*(d@d).sqrt()-D)/2).lower()
        # The original all-time tube was proved with the explicit raw initial cage,
        # not only the unknown physical diameter. Both sides contain the same sqrt(A*).
        transfer=i==0 or D/(ai[0].sqrt())<=low/(aa0[1].sqrt())
        return dict(start=i,stop=j,signed=list(map(str,signed_ratios)),image=str(image),
            initial_diameter=str((D*v1).upper()),raw_cap=str(D),raw_areas=[list(map(str,ai)),list(map(str,aj))],
            inherited_entire_tube=bool(transfer),macro_proved=bool(min(signed_ratios)>arb(3)/10 and image>0))
    S=dict(source=s['world'],target=view['reference_sha'],nominated=len(answers),trials=[],selected=None,finished=False)
    def save():fit.report(o,OUT,S)
    save();chosen=[]
    for item in sorted(answers,key=lambda x:(x[0],-min(x[-1]))):
        _,i,j,_=item
        if any(abs(i-a)+abs(j-b)<10 for a,b in chosen):continue
        chosen.append((i,j))
        if len(chosen)>=9:break
    for edge in (0,len(ts)-1):
        pool=[v for v in answers if v[1]==0] if edge==0 else [v for v in answers if v[2]==edge]
        count=0
        for _,i,j,_ in sorted(pool,key=lambda x:(x[0],-min(x[-1]))):
            if any(abs(i-a)+abs(j-b)<6 for a,b in chosen):continue
            chosen.append((i,j));count+=1
            if count>=3:break
    q=view['price_material'];L=np.linalg.inv(np.linalg.cholesky(view['held_reference_tensor']))
    possible=[]
    for i,j in chosen:
        r=proof(i,j);r['sampled_marked_diameter']=float(ranges[min(i,j),max(i,j)])
        S['trials'].append(r);save()
        if r['macro_proved'] and r['inherited_entire_tube']:possible.append((r['sampled_marked_diameter'],i,j,r))
    if not possible:
        S.update(finished=True);save();print('true arc endpoints on the complete material clock',S,flush=True);return
    # Retain the different t clocks: every section is an actual old image, at t=0,1
    # the original complete material endpoint maps still apply to the new sections.
    for _,i,j,r in sorted(possible)[:3]:
        tt=np.unique(np.r_[np.linspace(0.,1.,129),view['price_times'],(ts[min(i,j):max(i,j)+1]-ts[i])/(ts[j]-ts[i])])
        def tangent(t):
            tau=float(np.clip(ts[i]+t*(ts[j]-ts[i]),0.,1.));c=fit.context_at(g,ts,t,model.layers)
            z,J,_=model.material(q,t,c);_,P,b,f=states(tau)
            return f*(J@reg.rational_jets(reg.Basis(z,*reg.SH,1).jets(P),b)[:,1:3])
        base=tangent(0.);W0=np.linalg.inv(np.linalg.cholesky(base@base.swapaxes(1,2)))
        vals=np.zeros((2,2));hit=[]
        for t in tt:
            U=tangent(float(t));v=np.array([curved.saved.spectral(U,L)[0],curved.saved.spectral(U,W0)[0]])
            vals=np.maximum(vals,v)
        lo=1-vals[0,0];hi=1+vals[0,1];scale=(hi+lo)/2
        r.update(fixed_and_induced=vals.tolist(),best_common_scalar=scale,balanced_held=(hi-lo)/(hi+lo),
            price_grid=[len(tt),len(q)])
        save()
    paid=[a for a in S['trials'] if 'balanced_held' in a]
    win=min(paid,key=lambda a:(a['balanced_held'],a['sampled_marked_diameter']))
    i,j=win['start'],win['stop'];sites=[i,j]
    # Take the worst sampled pair inside that very physical subinterval as a directed test.
    lo,hi=sorted((i,j));pair=np.unravel_index(np.argmax(dist[lo:hi+1,lo:hi+1]),(hi-lo+1,hi-lo+1))
    sites=list(dict.fromkeys([*sites,*[lo+int(k) for k in pair]]))
    known=dict(zip(parent['four_marked_knots'],[*parent['common_three_measures'],s['terminal_measure']]))
    ms={k:list(map(arb,v)) for k,v in known.items() if k in sites}
    missing=[k for k in sites if k not in ms]
    if missing:
        boxes,counts=directed.integrate([K[k] for k in missing],o);ms.update(zip(missing,boxes))
        win['new_energy_work']=counts
    win['directed_sites']=sites
    win['marked_center']=four.simultaneous([ms[k] for k in sites])
    win['matrices']={str(k):list(map(str,v)) for k,v in ms.items()}
    S.update(selected=[i,j],finished=True);save()
    np.savez_compressed(o/PAR,source=s['world'],original_clock=ts,physical_indices=np.array([i,j]),
        reference_sha=view['reference_sha'],scalar=win['best_common_scalar'])
    print('true arc endpoints on the complete material clock',S,flush=True)


if __name__=='__main__':main()
