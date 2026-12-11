"""Use the nine stored post-affinity fields at new signed fractions, with a direct common-scale elimination."""
import json
from pathlib import Path
import numpy as np
from flint import arb,ctx

import directed_equal_area_post_affinities as aff
import reopen_the_true_two_world_quarter_and_certify_its_five_periods_and_tube as quarter
from selected_nine_full_post_affinities_on_the_actual_two_world_torus import ID,ZIP

parent=aff.positive;fit=aff.fit;reg=aff.reg
OUT='new_signed_fractional_equal_area_world_affinities_and_the_best_shared_scale.json'
PAR='retained_signed_fractional_affinity_on_the_actual_combined_quarter_torus.npz'
BASE=128


def cofactor(D):
    return np.stack((np.cross(D[1],D[2]),np.cross(D[2],D[0]),np.cross(D[0],D[1])))


def extrema(G,Q,k,theta):
    m=G[:,0]+k*Q[:,0]
    r=np.hypot(G[:,1]+k*Q[:,1],G[:,2]+k*Q[:,2])
    i=int(np.argmin(m-r));j=int(np.argmax(m+r))
    return (m[i]-r[i])/theta,(m[j]+r[j])/theta,i,j


def pack(G):
    return np.stack(((G[:,0,0]+G[:,1,1])/2,(G[:,0,0]-G[:,1,1])/2,(G[:,0,1]+G[:,1,0])/2),axis=-1)


def main():
    ctx.prec=186;p=Path('previous');o=Path('world');o.mkdir(exist_ok=True)
    read=lambda n:json.loads((p/n).read_text())
    bind=read('bound_complete_physical_parent.json');s=read(aff.OUT);qrow=read(quarter.OUT);cross=read(quarter.REPORT)
    if bind['run']!=ID or bind['sha256']!=ZIP or not s['finished'] or s['selected'] is not None or not qrow['finished']:
        raise ArithmeticError('the actual completed fraction-free parent is required')
    model,view=parent.portable.load(p/quarter.PAR);ts=model.ts;q=view['price_material'];W=np.linalg.inv(np.linalg.cholesky(view['held_reference_tensor']))
    if fit.digest(model.K)!=s['world'] or s['target']!=view['reference_sha'] or cross['changed']!=s['world']:raise ArithmeticError('physical source')
    proof=cross['endpoint'];marks=aff.endpoints(model,proof)
    with np.load(p/'all_area_normalized_affine_proposals_with_their_physical_coefficients.npz') as z:
        ticks=z['weights'].copy();knots=z['knots'].copy();den=int(z['denominator']);DI=z['dictionary'].copy()
        if str(z['world'])!=s['world'] or not np.array_equal(DI,aff.DI) or np.any(ticks[:,0]) or len(ticks)!=len(s['steps']) or len(ticks)!=9:
            raise ArithmeticError('candidate bank')
    times=np.unique(np.r_[view['price_times'],view['geometry_times'],ts,(ts[:-1]+ts[1:])/2,(np.arange(119)+.316)/119])
    times2=np.unique(np.r_[(np.arange(211)+.4129)/211,(3*ts[1:]+ts[:-1])/4,(ts[1:]+3*ts[:-1])/4])
    sh=(97,109);area=reg.Basis(fit.points(sh,.437),*reg.SH,1)
    gains=np.array([-128,-64,-32,-16,-8,-4,-2,-1,1,2,4,8,16,32,64],int)
    D=np.einsum('bkq,qij->bkij',ticks/den,DI/16)
    # Each distinct direction is part of the actual returned integer field.
    rows=[];seen=set()
    for i,M in enumerate(ticks):
        if M.tobytes() not in seen:rows.append(i);seen.add(M.tobytes())
    candidates=[(-1,0)]+[(i,int(k)) for i in rows for k in gains
        if np.min(np.linalg.eigvalsh(np.eye(3)+k/BASE*D[i]))>.25]
    S=dict(world=s['world'],target=s['target'],original_full_side=s['starting_sides'],unique_saved_directions=rows,
           primary_size=[len(times),len(q)],independent_size=[len(times2),len(q)],candidates=[],selected=None,finished=False)
    save=lambda:fit.report(o,OUT,S)
    def scan(when,batch):
        lo=np.full(len(batch),np.inf);hi=np.zeros(len(batch));foot=np.zeros((len(batch),2,3))
        by={}
        for n,(i,k) in enumerate(batch):by.setdefault(i,[]).append((n,k/BASE))
        for t in when:
            env,P,b,m=model.state(float(t));T=W@model.jets(float(t),q,(env,P,b,m),1);G=pack(T@T.swapaxes(1,2))
            Z=reg.rational_jets(area.jets(P),b)[:,1:3];normal=np.cross(Z[:,0],Z[:,1]);w=np.linalg.norm(normal,axis=1)
            normal/=w[:,None];w/=sum(w)
            for i,vals in by.items():
                if i<0:Eg=np.zeros_like(G);a1=np.zeros(len(w));a2=a1
                else:
                    E=sum(b1*D[i,j] for j,b1 in parent.interpolate(float(t),knots))
                    Eg=pack(T@E@T.swapaxes(1,2))
                    a1=np.trace(E)-np.einsum('ni,ij,nj->n',normal,E,normal);a2=np.einsum('ni,ij,nj->n',normal,cofactor(E),normal)
                for j,k in vals:
                    ar=w@np.sqrt(1+k*a1+k*k*a2);a,b0,l,u=extrema(G,Eg,k,ar)
                    if a<lo[j]:lo[j]=a;foot[j,0]=[t,*q[l]]
                    if b0>hi[j]:hi[j]=b0;foot[j,1]=[t,*q[u]]
        return lo,hi,foot
    lo,hi,ft=scan(times,candidates);betas=2/(lo+hi);err=(hi-lo)/(hi+lo)
    # b is one global physical squared scale, fixed for each whole candidate.
    bden=2**42;btick=np.rint(bden*betas).astype(np.int64);betas=btick/bden
    err=np.maximum(1-betas*lo,betas*hi-1);rank=np.argsort(err)
    S.update(scale_only_error=float(err[0]),scale_only_square=float(betas[0]),scale_only_extremes=[float(lo[0]),float(hi[0])])
    for j,(i,k) in enumerate(candidates):S['candidates'].append(dict(source=i,numerator=k,divisor=BASE,error=float(err[j]),beta=float(betas[j]),sites=ft[j].tolist()))
    save();aff.DEN=den*BASE
    rg=float(arb(proof['initial_physical_diameter']))/10
    geo=np.unique(np.r_[view['geometry_times'],ts,(np.arange(163)+.351)/163]);qg=fit.unique_rows(np.vstack((model.g['BG'].x,fit.points((47,53),.719),fit.points((61,67),.435))))
    gb=reg.Basis(qg,*reg.SH,2)
    ll,uu,_=scan(times2,[(-1,0)]);baseref=max(1-betas[0]*ll[0],betas[0]*uu[0]-1)
    S['independent_scale_only_error']=float(baseref);save()
    for j in rank:
        i,k=candidates[j]
        if i<0 or err[j]>=err[0]-1e-8:continue
        rec=S['candidates'][j];field=k*ticks[i];beta=arb(int(btick[j]))/bden
        mark=aff.motion(field[-1],beta,proof,marks);rec['marks']=mark;save()
        if not mark['valid']:continue
        ll,uu,f2=scan(times2,[(i,k)]);cost=max(1-betas[j]*ll[0],betas[j]*uu[0]-1)
        rec.update(independent_error=float(cost),independent_sites=f2.tolist());save()
        if max(cost,err[j])>=max(baseref,err[0])-1e-8:continue
        mm=lambda t:np.eye(3)+k/BASE*sum(w*D[i,l] for l,w in parent.interpolate(float(t),knots))
        price=np.zeros(3);count=0
        for t in geo:
            env,P,b,scale=model.state(float(t));Z=reg.rational_jets(area.jets(P),b)[:,1:3]
            normal=np.cross(Z[:,0],Z[:,1]);w=np.linalg.norm(normal,axis=1);normal/=w[:,None];w/=sum(w)
            L=mm(t);F=reg.rational_jets(gb.jets(P),b)@parent.root(L)
            price=np.maximum(price,aff.contact_price(scale*F/np.sqrt(aff.theta(L,normal,w)),rg));count+=1
            if max(price)>=1:break
        rec.update(contact=price.tolist(),contact_times=count,contact_sites=len(qg));save()
        if count!=len(geo) or max(price)>=1:continue
        hb=reg.Basis(fit.points((39,43)),*reg.SH,1);h=[[],[]]
        for t in ts:
            _,P,b,_=model.state(float(t));F=reg.rational_jets(hb.jets(P),b)[:,1:3].reshape(39,43,2,3)
            for z,L in enumerate((np.eye(3),parent.root(mm(t)))):h[z].append(parent.parent.coordinates(parent.aff.Periods(F@L).H))
        rec['actual_period_ranges']=[np.ptp(x,axis=0).tolist() for x in h];S['selected']=int(j)
        np.savez_compressed(o/PAR,source=s['world'],knots=knots,coefficients=field,denominator=den*BASE,
            atom_deltas_times_sixteen=DI,initial_squared_scale=betas[j],target=s['target'],initial_squared_numerator=btick[j],initial_squared_denominator=bden)
        save();break
    S['finished']=True;save()
    print('signed fractional affine fields with one exact global scale',dict(baseline=S['scale_only_error'],independent_baseline=baseref,
        count=len(candidates),smallest_positive_fraction=min(float(err[j]) for j,(i,k) in enumerate(candidates) if i>=0 and k>0),
        best_full_shapes=sorted((float(err[j]),i,k) for j,(i,k) in enumerate(candidates) if i>=0)[:7],
        selected=S['selected'],selected_row=S['candidates'][S['selected']] if S['selected'] is not None else None),flush=True)


if __name__=='__main__':main()
