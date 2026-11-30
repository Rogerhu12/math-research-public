"""Use the accepted 43-step R937 shell on the original five material grids."""
import argparse
import io
import json
from pathlib import Path
from fractions import Fraction as Q
import numpy as np
from r937_harmonic_material_flow_and_affine_curvature_steps_from_forty_one_accepted_updates import (
    receive as receive41,PARENT,SIZES,Grid,DualTest,Frozen,checked,member,costs,measure,TAU2,merit,closed,
    TerminalObserver,PhysicalSurvey,fixed_labels,band_labels,CURVATURE,near_peak,geometry_ok,strict_geometry,
    actual_contact_rows,proposal,Bundle,save_state,native_json)
from r937_apply_a_raw_harmonic_flow_to_the_retained_material_registration import fixed_latitudes
from r937_two_positive_material_maps_and_their_full_frozen_metric_variations import pack
from r937_normalized_harmonic_area_moments_and_two_spatial_adjoints import sample,value_and_direction
from r937_positive_meridian_arclength_maps_on_the_actual_material_labels import Meridian,Family,fit,map_check

CHILD='0b4147df5c4b9b19ba914e32e1fc03dfc6805b02c33f3acb6a96864dca81f8a8'


def restore43(a):
    W,S,C,base,old,_,_=receive41(a)
    with checked(a.latest,CHILD) as z:
        doc=json.loads(member(z,'summary.json'))
        if not doc['complete'] or doc.get('error') or doc['parent']!=PARENT or doc['base_spatial_steps']!=41:
            raise ValueError('incorrect 41 to 43 physical branch')
        if [v['type'] for v in doc['accepted']]!=['spatial','spatial']:
            raise ValueError('this receiver requires the actual two Cartesian increments with unchanged registration')
        with np.load(io.BytesIO(member(z,'current-cartesian-and-phase-map.npz')),allow_pickle=False) as f:
            if not (float(f['flow_amount'])==0. and str(f['flow_source'])=='identity'
                    and np.array_equal(C.q,f['original_chart']) and np.array_equal(base,f['retained_spline'])
                    and np.array_equal(f['extra_knots'],S.b.x) and f['extra_cartesian'].shape==S.q.shape):
                raise ValueError('changed chart, layer or cubic knot identity')
            S=S.with_q(f['extra_cartesian'].copy())
    return W,S,C,base,old,doc


class Sites:
    def __init__(self,grid,C,M,step=1):
        self.ordinary=not hasattr(grid,'material_r')
        if self.ordinary:self.x=C.field(grid.t,grid.p)[0][::step]
        else:self.x=np.column_stack((grid.material_r,grid.material_p))[::step]
        self.w=grid.w[::step].copy();self.w/=self.w.sum()
        self.g=M.matrix(self.x[:,0],True)[0]
        self.L=np.linalg.inv(np.linalg.cholesky(self.g))
        self.rule=getattr(grid,'rule',None)

    def at(self,S,C,warp,columns):
        dst,J,_=warp.at(*self.x.T)
        if np.any(C.q):
            raw=[];mats=[]
            for i in range(0,len(dst),96):
                y,p=dst[i:i+96].T
                t,z=C.inverse(y,p);back,A=C.field(t,z)
                if np.max(abs(back-np.column_stack((y,p))))>1.e-9:raise ValueError('wrong meridian preimage')
                raw.append(np.column_stack((t,z)));mats.append(np.linalg.solve(A,J[i:i+96]))
            raw=np.concatenate(raw);J=np.concatenate(mats)
        else:raw=dst
        t,p=raw.T;T=[];Z=[]
        for i in range(0,len(t),192):
            sl=slice(i,i+192)
            T.append(J[sl].swapaxes(1,2)@S.field(t[sl],p[sl])[:,1:3])
            if columns:
                d=np.stack([S.columns(t[sl],p[sl],k) for k in (1,2)],axis=1)
                Z.append(J[sl].swapaxes(1,2)@d)
        R=Record();R.T=np.concatenate(T);R.d=np.concatenate(Z) if columns else None;R.sites=self
        return R


class Record:
    def score(self,v=None):
        S=self.sites;T=self.T if v is None else self.T+self.d@v
        h=T@T.swapaxes(1,2);eta,res=pack(h,S.g);j=int(np.argmax(eta))
        row=dict(eta=float(eta[j]),rms=float(np.sqrt(S.w@(res*res).sum(axis=1))),material_location=S.x[j],
                 rule=S.rule,points=len(eta))
        if v is None:
            ev,axes=np.linalg.eigh(S.L[j]@h[j]@S.L[j].T)
            k=int(np.argmax(abs(ev-1.)));ray=S.L[j].T@axes[:,k]
            row.update(principal_ratios=ev,material_tangent_direction=ray,
                       radial_ratio=float(h[j,0,0]/S.g[j,0,0]),angular_ratio=float(h[j,1,1]/S.g[j,1,1]))
        return row

    def bundle(self):
        S=self.sites;B=S.L@self.T;d=S.L@self.d
        ev,V=np.linalg.eigh(B@B.swapaxes(1,2));values=[];rows=[]
        for j,sign in ((0,-1),(1,1)):
            x=sign*(ev[:,j]-1);radial=S.x[:,0];angles=S.x[:,1]%(2*np.pi)
            rank=np.searchsorted(np.quantile(radial,np.linspace(0,1,13)[1:-1]),radial)
            group=12*rank+np.minimum(11,(12*angles/(2*np.pi)).astype(int))
            take=[v[np.argmax(x[v])] for g in np.unique(group) if len(v:=np.flatnonzero(group==g))]
            ids=np.unique(np.r_[np.argsort(x)[-64:],take]);v=V[ids,:,j]
            f=np.einsum('ni,nib->nb',v,B[ids]);df=np.einsum('ni,nik->nk',v,d[ids])
            values.extend(x[ids]);rows.extend((2*sign*df[:,:,None]*f[:,None,:]).reshape(len(ids),-1))
        return Bundle(np.array(values),np.array(rows),'fixed_metric',float(np.max(abs(ev-1.))))


def phase_metric(S,C,M,warp):
    # Follow the same marked material labels through the full period. The rigid
    # rotation and the mirrored half preserve the two tangent inner products.
    family=Family(S,C,warp)
    from r937_two_positive_material_maps_and_their_full_frozen_metric_variations import LEFT,SPAN
    r=np.unique(np.r_[LEFT+SPAN*np.array([.003,.007,.012,.024,.043,.08,.15,.30,.53,.74,.94,.989]),.051875])
    t=np.repeat(r,23);p=np.tile(2*np.pi*(np.arange(23)+.27)/23,len(r));G=M.matrix(t,True)[0]
    out=[]
    for b in (0.,np.pi/4,np.pi/2,3*np.pi/4,np.pi,5*np.pi/4,3*np.pi/2,7*np.pi/4,2*np.pi):
        T=family.field(t,p+b)[:,1:3];eta,d=pack(T@T.swapaxes(1,2),G);j=int(np.argmax(eta))
        out.append(dict(beta=float(b),eta=float(eta[j]),rms=float(np.sqrt((d*d).sum(axis=1).mean())),
                        material_label=[float(t[j]),float(p[j])]))
    return out


def phase_ok(new,old):
    return all(x['eta']<=y['eta']+.002 and x['rms']<=y['rms']+.0006 for x,y in zip(new,old,strict=True))


def physical(S,C,warp,observers):
    x,_=S.collapsed();base,b0=measure(x,observers,np.linspace(0.,np.pi,11))
    out,b1=measure(Family(x,C,warp),observers,np.linspace(0.,np.pi,11))
    return costs(base+out),b0+b1,max(np.sqrt(float(TAU2)),max(z['tau'] for z in b0+b1))


def main(a):
    W,S,C,base,old,doc=restore43(a);M=Frozen();dual=DualTest(a.thomson_archive,a.thomson_sha)
    orig=[Grid(S,dual,*spec) for spec in SIZES]
    lat=fixed_latitudes(S,C,M,old['final_actual'])
    sites=[Sites(g,C,M) for g in orig+lat];cheap=[Sites(g,C,M,4 if i<3 else 3) for i,g in enumerate(orig+lat)]
    st=dict(complete=False,base_spatial_steps=43,parent_sha256=CHILD,accepted=[],meridian_proposals=[],cartesian=[],
            held_set='both stationary disks',continuous_metric=False,continuous_reach=False)
    def save():save_state(a.out/'summary.json',st)
    def operand():
        np.savez_compressed(a.out/'actual-current-registered-shape.npz',retained_spline=base,original_chart=C.q,
             extra_cartesian=S.q,extra_knots=S.b.x,meridian_endpoints=[warp.left,warp.right],
             meridian_knots=warp.knots,meridian_coefficients=warp.co)
    try:
        lengths=[.105,.27,1.]
        fits=[fit(S,C,M,f) for f in lengths]
        a0,b0,kn,c,_=fits[0];warp=Meridian(a0,b0,kn,0*c)
        last=[g.at(S,C,warp,False).score() for g in sites]
        if any(abs(u[k]-v[k])>1.e-7 for u,v in zip(last,doc['final'],strict=True) for k in ('rms','eta')):
            raise ArithmeticError('five fixed material grids do not reproduce the 43-step parent')
        st['initial_five']=last;phases=phase_metric(S,C,M,warp);st['initial_metric_phases']=phases;operand();save()
        # The parent NPZ was measured at 41. Here both potentials and their
        # stationarity are computed for the different metric of shape 43.
        w=sample(S,16,27,.41)
        np.savez_compressed(a.out/'true-43-harmonic-pair.npz',r=w['r'],theta=w['theta'],constant=w['corrections'][:,0],
                            angle_radians=w['corrections'][:,1],energies=w['energy'])
        moments=[value_and_direction(S,w,n,k,False)[0] for n in (1,2,3,4) for k in ('one','first','second')]
        selected=sorted(moments,key=lambda row:-row['absolute_moment'])
        z=selected[0];v=next(item for item in selected if item['frequency']!=z['frequency'])
        records=[z,v];derivs=[value_and_direction(S,w,j['frequency'],j['radial_profile'])[1] for j in records]
        st['true_43_moments']=moments;checks=[]
        for seed in (9374303,9374309):
            d=np.random.default_rng(seed).normal(size=S.q.shape);d/=np.linalg.norm(d)
            g=np.array([l@d.ravel() for l in derivs]);err=[]
            for h in (1.e-6,2.5e-7):
                values=[]
                for sign in (-1.,1.):
                    Y=S.with_q(S.q+sign*h*d);current=sample(Y,16,27,.41)
                    values.append([value_and_direction(Y,current,j['frequency'],j['radial_profile'],False)[0]['squared_objective'] for j in records])
                grad=(np.array(values[1])-values[0])/(2*h);err.append(float(np.linalg.norm(g-grad)/max(np.linalg.norm(g),1.e-5)))
            checks.append(dict(seed=seed,relative=err,passed=min(err)<7.e-4))
        st['signed_43_moments']=checks;save()
        observers=[TerminalObserver(8,37,False,W.end),TerminalObserver(10,47,True,W.end)]
        start,sweep,r,_=closed(S,C,observers)
        cheap0=[g.at(S,C,warp,False).score() for g in cheap]
        pool=[]
        for l,rgt,k,c,description in fits:
            for s in (.7,.35,.15,.06,.025,-.06):
                row=dict(fit=description,scale=s);st['meridian_proposals'].append(row)
                try:
                    trial=Meridian(l,rgt,k,c*s)
                    row['positive_radial_floor']=str(trial.floor)
                    new=[g.at(S,C,trial,False).score() for g in cheap];row['coarse']=new
                    if all(q['eta']<=p['eta']+.025 for q,p in zip(new,cheap0,strict=True)):
                        pool.append((max(z['eta'] for z in new)+.15*sum(z['rms'] for z in new),trial,row))
                except (ValueError,ArithmeticError,np.linalg.LinAlgError) as ex:row['rejected']=str(ex)
            save()
        fixed=[]
        for cost,trial,row in sorted(pool,key=lambda z:z[0])[:8]:
            new=[g.at(S,C,trial,False).score() for g in sites];row['actual_five']=new
            if merit(new,last) and all(x['eta']<=y['eta']+.00001 for x,y in zip(new,last,strict=True)):
                fixed.append((max(z['eta'] for z in new)+.15*sum(z['rms'] for z in new),trial,row,new))
        for cost,trial,row,new in sorted(fixed,key=lambda z:z[0]):
            ch=map_check(S,C,trial);row['signed_two_jet']=ch
            if not all(c['passed'] for c in ch):continue
            pp,sw,rr=physical(S,C,trial,observers)
            if not geometry_ok(pp,sw,start,sweep):continue
            proposed=phase_metric(S,C,M,trial);row['full_period_labels']=proposed
            if not phase_ok(proposed,phases):continue
            phases=proposed;warp,last,start,sweep,r=trial,new,pp,sw,rr
            st['accepted'].append(dict(type='material registration',physical_shape_changed=False,metric=new,
                                       radial_derivative_lower=str(warp.floor),scale=row['scale']))
            operand();save();break
        with checked(a.true_peaks,CURVATURE) as arc:hist=json.loads(member(arc,'summary.json'))
        fixedpairs=[(Q(v['label'][0]),Q(v['label'][1]),np.array([float(Q(k)) for k in v['tangent']]))
               for b in hist['radial_bands'] for v in b['localized_real_kappa']['fixed_point_certificate'] if v['reject']]
        labels=fixed_labels(W.parent.base.edges,12,128);ix={x:j for j,x in enumerate(labels)}
        six=[(ix[tuple(map(Q,z['source']))],ix[tuple(map(Q,z['target']))],z['reflected'],z['sign'],0.) for z in W.radius_already_tested if z['reject']]
        surveys=[PhysicalSurvey(S,x) for x in (labels,band_labels(hist,22,111,Q(1,3)),band_labels(hist,31,131,Q(2,5)))]
        dense=[d.dense(S,r) for d in surveys];strict=doc['final_strict']
        for iteration in range(3):
            grids=[g.at(S,C,warp,True) for g in sites];rows=[g.bundle() for g in grids];phys=[]
            for j,dd in enumerate(dense):
                constraints,ch,_=actual_contact_rows(S,dd,six if j==0 else [],0);phys+=constraints
                if not all(x['passes'] for x in ch):raise ArithmeticError('physical shell direction failed')
            choices=[]
            for step in (.0006,.0012,.002,.004):
                for policy in ('strain','both'):
                    v,info=proposal(rows+phys,0,step,step,policy)
                    if v is not None:choices.append((policy+'-'+str(step),v))
            if iteration==0 and all(c['passed'] for c in checks):
                for j,(z,g) in enumerate(zip(records,derivs,strict=True)):
                    norm=np.max(abs(g))
                    if norm>0:
                        choices.append(('moment-'+str(j),-.002*g/norm))
                        A=Bundle(np.array([z['squared_objective']]),g[None,:],'fixed_metric',z['squared_objective'])
                        v,info=proposal(rows+phys+[A],0,.002,.002,'both')
                        if v is not None:choices.append(('coupled-moment-'+str(j),v))
            candidate=[];seen=set();attempt=dict(iteration=iteration,trial=[]);st['cartesian'].append(attempt)
            for method,v in choices:
                for s in (1.,.5,.25,.125,.0625,.03125,.015625):
                    delta=s*v.reshape(S.q.shape);key=delta.tobytes()
                    if key in seen:continue
                    seen.add(key);read=[g.score(delta) for g in grids]
                    if merit(read,last) and all(x['eta']<=y['eta']+.00001 for x,y in zip(read,last,strict=True)):
                        val=max(x['eta'] for x in read)+.15*sum(x['rms'] for x in read)
                        candidate.append((val,method,s,delta,read))
            gained=False
            for _,method,s,delta,read in sorted(candidate,key=lambda x:x[0])[:10]:
                ns=S.with_q(S.q+delta);rr=[g.at(ns,C,warp,False).score() for g in sites]
                row=dict(method=method,scale=s,full_five=rr);attempt['trial'].append(row);save()
                if max(abs(x[k]-y[k]) for x,y in zip(rr,read,strict=True) for k in ('rms','eta'))>3.e-8:
                    raise ArithmeticError('affine Cartesian update disagrees with actual fixed material replay')
                pp,sw,rad=physical(ns,C,warp,observers)
                if not geometry_ok(pp,sw,start,sweep):continue
                proposed=phase_metric(ns,C,M,warp);row['full_period_labels']=proposed
                if not phase_ok(proposed,phases):continue
                ds=[d.dense(ns,rad) for d in surveys]
                if any(x.stats[k]>max(bar,y.stats[k])+.00005 for x,y in zip(ds,dense,strict=True)
                       for k,bar in (('curvature',1.),('ball_defect',0.))):continue
                ex=strict_geometry(ns,surveys,ds,six,fixedpairs);row['directed']=ex;save()
                if any(Q(z['tau2_kappa2'][1])>=1 for z in ex['original_twenty']) or any(Q(z['defect'][1])>=0 for z in ex['original_six']):continue
                if any(ex[k] and not strict[k] for k in ('strict_curvature','strict_pair')):continue
                if 'moment' in method:
                    fresh=sample(ns,16,27,.41)
                    measured=[value_and_direction(ns,fresh,z['frequency'],z['radial_profile'],False)[0] for z in records]
                    row['moments_after']=measured
                    if sum(z['squared_objective'] for z in measured)>=sum(z['squared_objective'] for z in records):continue
                st['accepted'].append(dict(type='spatial',physical_shape_changed=True,method=method,scale=s,
                                           metric=rr,previous_peak=near_peak(dense),new_peak=near_peak(ds)))
                phases=proposed;S,last,start,sweep,r,dense,strict=ns,rr,pp,sw,rad,ds,ex;gained=True;operand();save();break
            if not gained:break
        st.update(complete=True,final_five=last,final_strict=strict,final_closed_physical=start,phase_observations=sweep,final_metric_phases=phases)
    except Exception as exc:
        st['error']=type(exc).__name__+': '+str(exc);raise
    finally:
        save();print(json.dumps(dict(complete=st['complete'],error=st.get('error'),accepted=st['accepted'],
              five=st.get('final_five'),start=st.get('initial_five')),default=native_json,allow_nan=False,separators=(',',':')),flush=True)


if __name__=='__main__':
    p=argparse.ArgumentParser()
    for k in ('previous_params','original','accepted_contact','six','arclength','twelve','seventeen','twenty','twenty_four',
              'radius_run','radius_sha','true_peaks','parent','thomson_archive','thomson_sha','current','latest','out'):
        p.add_argument(k,type=str if k.endswith('_sha') else Path)
    a=p.parse_args();a.out.mkdir(parents=True,exist_ok=True);main(a)
