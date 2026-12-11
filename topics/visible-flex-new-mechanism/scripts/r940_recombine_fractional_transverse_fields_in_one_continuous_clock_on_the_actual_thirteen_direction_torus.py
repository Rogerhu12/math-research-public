"""Price the saved transverse fields at small gains and mix their true coefficients along one material clock."""
import json
import inspect
from pathlib import Path
import numpy as np
from flint import arb
import actual_transverse_world_shear as single
import true_two_component_transverse_shear as sh
from selected_returned_shear_bank_for_small_physical_steps import ID,ZIP

OUT='a_true_time_continuous_mix_of_the_48_returned_transverse_world_fields.json'
PAR=single.PAR
GAINS=np.array([0.,1/64,1/32,1/16,1/8,1/4,1/2])


def response(T,z,w):
    # For a rank-one perturbation each cross product is affine, so both the
    # trace and determinant of the two-row world Gram are quadratic in the gain.
    base=np.cross(T[:,0],T[:,1])
    dw=np.cross(z[:,0,None]*w,T[:,1])+np.cross(T[:,0],z[:,1,None]*w)
    e=z[:,:,None]*w[:,None,:]
    return np.stack(((T*T).sum((1,2)),2*(T*e).sum((1,2)),(e*e).sum((1,2)),
                     (base*base).sum(1),2*(base*dw).sum(1),(dw*dw).sum(1)))


def bounds(poly,h):
    tr=poly[0]+h*(poly[1]+h*poly[2]);det=poly[3]+h*(poly[4]+h*poly[5])
    gap=np.sqrt(np.maximum(0.,tr*tr-4*det));hi=(tr+gap)/2
    low=det/np.maximum(hi,1.e-290)
    return [float(1-low.min()),float(hi.max()-1)]


def run(d):
    prev=d.read(single.OUT);header=d.read('bound_complete_physical_parent.json')
    if header['run']!=ID or header['sha256']!=ZIP or not prev['finished'] or prev['selected'] is not None:
        raise ArithmeticError('different physical transverse parent')
    if np.any(d.ridge_initial>0):
        raise ArithmeticError('initial ridge must obey the proved nonexpansion condition')
    with np.load(d.previous/'all_actual_tested_shear_coefficients.npz') as z:
        coeff=z['fields'].copy();frames=z['frames'].copy()
        if (int(z['denominator'])!=single.DEN or not np.array_equal(z['knots'],d.knots) or
                not np.array_equal(frames,[a['frame'] for a in prev['trials'] if 'coefficients' in a])):
            raise ArithmeticError('wrong saved array of transverse directions')
    earlier=d.previous/'new_positive_static_material_tensors_and_true_affine_worlds_on_the_continuously_covered_torus.json'
    if earlier.is_file():
        partial=json.loads(earlier.read_text())
        print('actual recovered alternate common tensor checkpoint', {k:partial.get(k) for k in
              ('times','sites','old_world_on_old_fixed_g','seeds','finished','selected')},
              'stages',[(r.get('shape'),r.get('round'),r.get('stage'),r.get('rough'),r.get('new_world_new_tensor')) for r in partial.get('trials',[])],flush=True)
    allj=np.arange(len(d.times));alli=np.arange(len(d.q));base=np.asarray(prev['baseline'])
    maxbase=max(base);knots=np.array([np.argmin(abs(d.times-v)) for v in d.knots])
    workj=np.unique(np.r_[allj[::9],knots,*[v[1] for v in d.cuts]])
    worki=np.unique(np.r_[alli[::8],*[v[2] for v in d.cuts]])
    S=dict(source=prev['source'],held=prev['held'],baseline=base.tolist(),signed_baseline=prev['baseline_marks'],
        baseline_period_ranges=prev['baseline_period_ranges'],full_gain_proposals=len(coeff),
        gains=GAINS.tolist(),rank_one_fd=[],selections=[],priced=[],selected=None,finished=False)
    def save():d.fit.report(d.output,OUT,S)
    plans=[]
    for frame in np.unique(frames):
        ids=np.flatnonzero(frames==frame);num,den=sh.FRAMES[frame];axis=num[0]/den;axes=num[1:]/den
        rough=np.zeros((len(ids),len(GAINS),2));per=np.zeros((len(workj),len(ids),len(GAINS)))
        for jix,j in enumerate(workj):
            x=d.pos[j,worki];T=d.tang[j,worki];z=T@axis
            B=sh.basis(x@axis,1);wn=d.parent.interpolate(float(d.times[j]),d.knots)
            for k,ii in enumerate(ids):
                C=sum(w*coeff[ii,h] for h,w in wn)/single.DEN;w=(B@C.T)@axes
                P=response(T,z,w)
                if jix==len(workj)//2 and k==0:
                    J=T+.125*z[:,:,None]*w[:,None,:]
                    e=np.linalg.eigvalsh(J@J.swapaxes(-1,-2))
                    err=float(np.max(abs(np.array(bounds(P,.125))-[1-e[:,0].min(),e[:,1].max()-1])))
                    if err>3.e-11:raise ArithmeticError('rank-one finite polynomial mismatch')
                    S['rank_one_fd'].append([int(frame),err])
                for h,gain in enumerate(GAINS):
                    m=bounds(P,gain);rough[k,h]=np.maximum(rough[k,h],m);per[jix,k,h]=max(m)
        rank=np.argsort(rough[:,1:].max(2).ravel())
        for ix in rank[:3]:
            k,h=np.unravel_index(ix,(len(ids),len(GAINS)-1));gain=GAINS[h+1]
            C=np.rint(gain*coeff[ids[k]]).astype(np.int64)
            plans.append((float(max(rough[k,h+1])),int(frame),C,dict(source=int(ids[k]),gain=float(gain))))
        # A frame defines one global ambient shear even when its coefficients
        # interpolate between different returned spatial profiles.
        C=np.zeros_like(coeff[0]);seq=[]
        for k,j in enumerate(knots):
            i=int(np.searchsorted(workj,j));a,b=np.unravel_index(np.argmin(per[i]),per[i].shape)
            C[k]=np.rint(GAINS[b]*coeff[ids[a],k]);seq.append([int(ids[a]),float(GAINS[b])])
        plans.append((maxbase,int(frame),C,dict(clock=seq)))
        S['selections'].append(dict(frame=int(frame),fractional_sides=rough.tolist(),source=ids.tolist(),clock=seq));save()
    # Screen the assembled, rounded field with complete inter-knot interpolation.
    tested=[]
    def eval_field(frame,C,jj,ii,limit=np.inf,record=False):
        axis=sh.FRAMES[frame][0][0]/sh.FRAMES[frame][1]
        peak=np.zeros(2);feet=[None,None];done=0
        for j in jj:
            t=d.times[j];T=np.asarray(d.tang[j])[ii];X=np.asarray(d.pos[j])[ii]
            g=sum(v*C[k] for k,v in d.parent.interpolate(float(t),d.knots))/single.DEN
            w=sh.values(frame,X,g,1);J=T+(T@axis)[:,:,None]*w[:,None,:]
            v=np.linalg.eigvalsh(J@J.swapaxes(-1,-2))
            a=(np.argmin(v[:,0]),np.argmax(v[:,1]));err=np.array([1-v[a[0],0],v[a[1],1]-1])
            for k in range(2):
                if err[k]>peak[k]:
                    peak[k]=err[k];feet[k]=[float(t),*map(float,d.q[ii[a[k]]])]
            done+=1
            if max(peak)>limit:break
        return peak,feet,done
    for _,frame,C,where in plans:
        if not np.any(C):continue
        pp,_,_=eval_field(frame,C,workj,worki)
        tested.append((max(pp),frame,C,where,pp))
    ordering=sorted(tested,key=lambda v:v[0]);best=float(maxbase);seen=set()
    dates=np.unique(np.r_[workj,allj[::3]]);sites=np.unique(np.r_[worki,alli[::3]])
    for rough,frame,C,where,pp in ordering:
        key=(frame,C.tobytes())
        if key in seen:continue
        seen.add(key)
        # The original extrema are among the working stations. A strict excess
        # on this subset excludes this exact object on the full price grid.
        row=dict(frame=frame,rough=pp.tolist(),choice=where);S['priced'].append(row)
        if rough>=best-1.e-9:continue
        mark=d.motion(C,frame);row['marks']=mark
        if not mark['valid']:continue
        p1,f1,n1=eval_field(frame,C,dates,sites,best);row.update(mid=p1.tolist(),mid_times=n1)
        if max(p1)>=best-1.e-9:continue
        full,feet,n=eval_field(frame,C,allj,alli,best);row.update(held=full.tolist(),sites=feet,held_times=n);save()
        if n!=len(allj) or max(full)>=best-1.e-9:continue
        geo=np.zeros(3);r=float(arb(mark['initial_upper']).upper())/10
        for it,t in enumerate(d.geoT):
            f,s=d.field(t,d.gb);g=sum(v*C[k] for k,v in d.parent.interpolate(float(t),d.knots))/single.DEN
            geo=np.maximum(geo,d.area.contact_price(s*sh.jets(frame,f,g),r))
            if max(geo)>=1.:break
        row.update(geometry=geo.tolist(),geometry_times=it+1);save()
        if it+1!=len(d.geoT) or max(geo)>=1:continue
        H=[]
        for t,(T,X,_) in zip(d.ht,d.hdata):
            a=sh.FRAMES[frame][0][0]/sh.FRAMES[frame][1];g=sum(v*C[k] for k,v in d.parent.interpolate(float(t),d.knots))/single.DEN
            w=sh.values(frame,X,g,1)
            H.append(d.parent.parent.coordinates(d.parent.aff.Periods(T+(T@a)[...,None]*w[...,None,:]).H))
        row['actual_period_ranges']=np.ptp(H,axis=0).tolist()
        best=float(max(full));S['selected']=len(S['priced'])-1
        np.savez_compressed(d.output/PAR,frame=frame,knots=d.knots,denominator=single.DEN,
            coefficients=C,parent=prev['source'],ridge=prev['prior_nonlinear_selection'],target=d.view['reference_sha'])
        save()
    S.update(finished=True,source_arc=ZIP,counts=[len(workj),len(worki),len(allj),len(alli),len(d.geoT)],trials=S['priced'])
    save();print('actual small transverse steps on the returned thirteen-direction torus',
        {k:S[k] for k in ('counts','baseline','selected','rank_one_fd')},
        S['priced'][S['selected']] if S['selected'] is not None else None,flush=True)


if __name__=='__main__':
    src=inspect.getsource(single.main);needle='labels=labels, ep=ep, hg=hg, fit=fit'
    if src.count(needle)!=1:raise ArithmeticError('different transverse context')
    src=src.replace(needle,'motion=motion, cuts=cuts, ridge_initial=(priorC[0] if priorC is not None else zeros[0]), '+needle)
    env={**single.__dict__,'ID':ID,'ZIP':ZIP}
    exec(compile(src,'returned-physical-shear-bank','exec'),env);env['main'](joint=run)
