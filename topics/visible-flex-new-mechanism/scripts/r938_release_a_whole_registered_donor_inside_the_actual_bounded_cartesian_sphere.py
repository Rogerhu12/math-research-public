"""Advance the signed physical shape and shared metric of the last bounded control sphere."""
import argparse
import json
import math
import time
import traceback
from pathlib import Path
from fractions import Fraction

import numpy as np

import r938_fit_one_bounded_control_surface_after_the_five_physical_Cartesian_trials as prior
import r938_mix_a_true_spatial_donor_into_a_convex_cartesian_control_net as core
import r938_separate_actual_ordered_angle_chords_and_shared_metric_rays_on_a_control_net as sep

net,direct,cart,old=prior.net,prior.direct,prior.cart,prior.old


class Frozen:
    def __init__(self,m):
        self.a,self.b,self.width=m.a,m.b,m.width
        self.radius,self.L,self.r0=m.radius,m.L,m.r0

    def evaluate(self,c,t,theta):return 0.
    def design(self,t,theta):return None


def grade(v,r):
    comp=[math.log(max(1.,r*v['k'][0])),math.log1p(v['phase'][0]),
          2*np.arctanh(min(.99999999,v['common'][0]))]
    violation=max(0.,.015-v['flow'][0])/.12
    return float(max(comp)+.18*sum(comp)+math.log1p(violation))


def assess(groups,fields,m,disk,cfg,out=None):
    v=direct.assess(groups,fields,Frozen(m),None,disk,cfg,out)
    if v['clipped_position_sites'] or v['raw_radius_max']>m.L+1e-10:
        raise ValueError('Observed position outside certified ball')
    v['actual_merit']=grade(v,m.radius)
    return v


def digest(folder,ref):
    return old.checked(folder,ref)


def prepared(cfg,root,doc):
    groups,disk=direct.previous(cfg['previous'],root,doc)
    folder=root/'bounded';pin=cfg['bounded'];saved=json.loads(digest(folder,pin['summary']).read_bytes())
    if saved['status']!='complete' or saved['accepted']!=5 or saved['state']!=pin['state'] or saved['final']['files']!=pin['maps']:
        raise ValueError('Unexpected bounded-net receipt or physical fields')
    m=net.ControlNet(cfg['design'])
    with np.load(digest(folder,pin['state']),allow_pickle=False) as f:
        if not np.array_equal(f['radial_knots'],m.knots) or f['angular_quarter']!=m.m:
            raise ValueError('Changed original tensor nodes')
        if list(f['collars'])!=[m.lw,m.rw] or f['left']!=m.a or f['right']!=m.b or f['ball']!=m.R or f['reach']!=m.radius:
            raise ValueError('Changed certified physical field')
        c=f['controls'].copy()
    par=saved['continuous_radius_proof'];expected=max(Fraction(cfg['previous']['old_D_upper'])/2,
        Fraction(par['right_disk']),Fraction.from_float(m.R))
    if 2*expected!=Fraction(par['whole_diameter']) or expected>5*Fraction.from_float(m.radius):
        raise ValueError('Perspective field has no common certified ball')
    if par['disk_covered_through']<cfg['design']['pole_time']-m.b+m.rw:raise ValueError('Short polar domain')
    doc['continuous_D']=str(2*expected)
    donor=core.Donor(m,c);base=[m.boundary(g,disk,cfg['design']['pole_time']) for g in groups]
    y=donor.start(c);fields=donor.maps(y,groups,base);errors=[]
    for i,(g,J,ref) in enumerate(zip(groups,fields,pin['maps'],strict=True)):
        with np.load(digest(folder,ref),allow_pickle=False) as f:
            if not np.array_equal(g.t,f['t']) or not np.array_equal(g.th,f['material_theta']):
                raise ValueError('Mismatched registered parent layout')
            errors.append([float(np.max(abs(x-f[k]))) for x,k in zip(J,cart.FIELDS,strict=True)])
    if np.max(errors)>2e-9:raise ValueError('B225 reconstruction differs from five paid surfaces')
    v=assess(groups,fields,m,disk,cfg)
    for k in ('common','phase','k','flow','D_sample_lower'):
        if abs(v[k][0]-saved['final'][k][0])>2e-8:raise ValueError('B225 read differs from its official receipt')
    doc['zero_parent']=v;doc['five_parent_jet_errors']=errors
    return groups,disk,m,donor,base,y,c


def endpoints(root,word,y,donor):
    return old.record(root/(word+'.npz'),spatial_weights=y[:donor.nb],donor_weights=y[donor.nb:],
        C_anchor=donor.C,left=donor.net.a,right=donor.net.b)


def collar_read(groups,fields,disk,donor,y,pole):
    m=donor.net;zones=[('left_join',m.a,m.a+m.lw),('middle',m.a+m.lw,m.b-m.rw),('right_join',m.b-m.rw,m.b)]
    output={};oldmax=[0.,None]
    for name,lo,hi in zones:
        best=None
        for ig,(g,field) in enumerate(zip(groups,fields,strict=True)):
            ix=np.flatnonzero((g.t>=lo)&(g.t<=hi))
            if not len(ix):continue
            j=field[:,ix];N,area,G,ev,V=cart.shape(j)
            a,b,k=np.unravel_index(np.argmax(abs(ev)),ev.shape);v=float(ev[a,b,k])
            if best is None or abs(v)>abs(best[0]):best=(v,ig,int(ix[a]),int(b),N[a,b].copy(),V[a,b,:,k].copy())
            if name=='left_join':
                pk=cart.shape(g.P[:,ix])[3];ai,bi,ci=np.unravel_index(np.argmax(abs(pk)),pk.shape)
                vv=float(abs(pk[ai,bi,ci]))
                if vv>oldmax[0]:oldmax=[vv,[float(g.t[ix[ai]]),float(g.th[ix[ai],bi])]]
        if best is None:continue
        k,ig,it,iu,N,v=best;g=groups[ig];t=g.t[it:it+1];th=g.th[it:it+1,iu:iu+1];P=g.P[:,it,iu]
        bvec,alpha=donor.coefficients(y);wL,wR,wF=m.weights(t)
        A=donor.scalar(alpha,t,th)[:,0,0]
        def scalar_weight(w):return np.array([w[0][0],w[1][0],0.,w[2][0],0.,0.])
        def pieces(F,W):
            t0,u0=v;V=t0*F[1]+u0*F[2];d=t0*W[1]+u0*W[2]
            dd=t0*t0*W[3]+2*t0*u0*W[4]+u0*u0*W[5]
            sec=t0*t0*F[3]+2*t0*u0*F[4]+u0*u0*F[5]
            return [float(W[0]*(N@sec)),float(2*d*(N@V)),float(dd*(N@F[0]))]
        full=[]
        for ax,C in enumerate(m.split(y[:donor.nb])):
            full.append([float(((m.radial(t,i,bare=True)@C)@m.angular(th,ax,j)[0,0])[0])
                         for i,j in cart.ORDERS])
        raw_net=np.array(full).T
        dparts=[0.,0.,0.]
        if t[0]>m.b-m.rw:
            d=np.stack(disk.eval(t,th,pole,1.))[:,0,0]
            dparts=pieces(d,scalar_weight(wR))
        pieces_by_donor=dict(registered_old=pieces(P,scalar_weight(wL)+A),hard_disk=dparts,
                             absolute_controls=pieces(raw_net,scalar_weight(wF)))
        total=sum(sum(p) for p in pieces_by_donor.values())
        if abs(k-total)>3e-7*(1+abs(k)):raise ValueError('Incorrect attribution of the physical curvature')
        output[name]=dict(signed_curvature=k,layout=ig,t=float(t[0]),u=float(th[0,0]),unit_material_direction=v.tolist(),
               principal_curvatures_of_P_at_same_site=cart.shape(P[:,None,:])[3][0].tolist(),
               original_weight=float(wL[0][0]+A[0]),curvature_terms=pieces_by_donor,
               signed_sum=total)
    output['unmodified_P_left_maximum']=oldmax
    output['terms']='On the actual changed unit principal ray and its actual N: weight times donor Hessian, twice derivative weight times first derivative, second derivative weight times position.'
    return output


def data_for_step(groups,fields,m,opt,v,donor):
    combo=[np.concatenate([J,g.P],axis=0) for g,J in zip(groups,fields,strict=True)]
    raw,t,u,s,_=direct.work(groups,combo,Frozen(m),opt,prior.interest(v,m.a,m.b))
    return raw[:6],core.Rows(donor,t,u,raw[6:]),s,t,u


def seed_weight(m,left,right,peak):
    # Cubic Greville abscissae in the original physical meridian.
    t=m.a+m.width*np.array([m.knots[i+1:i+4].mean() for i in range(m.nr)])
    y=np.clip((right-t)/(right-left),0.,1.)
    return np.broadcast_to((peak*(10*y**3-15*y**4+6*y**5))[:,None],(m.nr,m.m+1)).copy()


def finite_witnesses(X0,X,t,u,tests,r,opt):
    high=0.;near=0.;raw=-1.;details=None
    for obs in tests:
        ids=obs['work_indices']
        if [[float(t[h]),float(u[h])] for h in ids]!=obs['labels']:
            raise ValueError('Changed a registered working witness')
        i,j,k,l=ids
        e0=X0[k]-X0[l];f0=X0[i]-X0[j];e=X[k]-X[l];f=X[i]-X[j]
        h0=np.linalg.norm(e0);h=np.linalg.norm(e);F0=2*r*np.arcsin(h0/(2*r))
        q=opt['witness_ratio'];slope=e0/h0/np.sqrt(1-(h0/(2*r))**2)
        allow=max(0.,np.linalg.norm(f0)-q*F0)
        high=max(high,float(np.linalg.norm(f)-q*(F0+slope@(e-e0))-allow))
        near=max(near,float(h/(2*r)))
        if h<2*r:
            z=float(np.linalg.norm(f)/(2*r*np.arcsin(h/(2*r)))) if h>0 else float('inf')
            if z>raw:raw=z;details=obs['labels']
    return dict(max_affine_support_excess=high,max_near_d_over_2r=near,
                worst_actual_ratio=raw if np.isfinite(raw) else None,actual_labels=details)


def main():
    ap=argparse.ArgumentParser()
    for k in ('config','input','out'):ap.add_argument('--'+k,type=Path,required=True)
    args=ap.parse_args();cfg=json.loads(args.config.read_bytes());opt=cfg['design'];out=args.out
    out.mkdir(exist_ok=True,parents=True);tic=time.perf_counter_ns()
    doc=dict(status='entered',old_fits=0,old_PDE=0,old_source_disk_solves=0,seeds=[],steps=[],accepted=0)
    def save():
        doc['science_ns']=time.perf_counter_ns()-tic
        p=out/'summary.tmp';p.write_text(json.dumps(doc,default=old.serial,allow_nan=False)+'\n');p.replace(out/'summary.json')
    save()
    try:
        groups,disk,m,donor,base,y,c=prepared(cfg,args.input,doc)
        v=doc['zero_parent'];best=v['actual_merit'];selected=-1;save()
        for i,(l,r,peak) in enumerate(opt['whole_donor_seeds']):
            z=donor.embedded(c,seed_weight(m,l,r,peak))
            rec=dict(left=l,right=r,amplitude=peak,state=endpoints(out,'whole-donor-seed-'+str(i),z,donor),
                     certificate=donor.certificate(z))
            doc['seeds'].append(rec);save()
            try:vv=assess(groups,donor.maps(z,groups,base),m,disk,cfg)
            except (np.linalg.LinAlgError,ValueError) as err:rec['failed']=repr(err);save();continue
            rec['metrics']=vv
            if vv['actual_merit']<best and vv['k'][0]<=doc['zero_parent']['k'][0]:
                y=z;v=vv;best=vv['actual_merit'];selected=i
            save()
        doc['selected_physical_seed']=selected;doc['seed_curvature_split']=collar_read(groups,donor.maps(y,groups,base),disk,donor,y,opt['pole_time']);save();attempted=[]
        for it,priority in enumerate(opt['priorities']):
            if any(pr==priority and np.array_equal(yy,y) for pr,yy in attempted):continue
            attempted.append((priority,y.copy()))
            fields=donor.maps(y,groups,base);J,rows,s,t,u=data_for_step(groups,fields,m,opt,v,donor)
            dx,info=sep.solve(J,rows,s,t,u,y,opt,v,m,old,priority)
            rec=dict(stage=it,priority=priority,baseline=v,linear=info,trials=[],accepted=None)
            doc['steps'].append(rec);save()
            if dx is None:continue
            dy=donor.increment(dx);dJ=rows.action(dx)
            plan=old.record(out/('whole-affine-plan-'+str(it)+'.npz'),absolute_parent=y,absolute_step=dy,
                centered_step=dx,work_t=t,work_angle=u,physical_six_max=np.linalg.norm(dJ,axis=-1).max(axis=1))
            rec['plan']=plan;save()
            if it==0:
                checks=[]
                for h in (2e-5,1e-5):
                    vals=[]
                    for sign in (-1.,1.):
                        f=donor.maps(y+sign*h*dy,groups,base)
                        raw,tt,uu,_,_=direct.work(groups,f,Frozen(m),opt,prior.interest(v,m.a,m.b))
                        if not np.array_equal(tt,t) or not np.array_equal(uu,u):raise ValueError('Changed derivative test labels')
                        vals.append(raw)
                    # This compares the full spatial evaluator to sparse derivative pullbacks.
                    diff=(vals[1]-vals[0])/(2*h)
                    rel=np.max(np.linalg.norm(diff-dJ,axis=-1)/(1+np.linalg.norm(dJ,axis=-1)),axis=1)
                    test=np.sin(np.arange(J.shape[1]*18)*.23).reshape(J.shape[1],6,3)
                    g=rows.jac(test,np.arange(J.shape[1]))@dx
                    gr=np.einsum('ina,nia->n',diff,test)
                    checks.append([h,rel.tolist(),float(np.max(abs(g-gr)/(1+abs(gr))))])
                rec['finite_differences']=checks;save()
            accepted=[]
            for j,frac in enumerate(opt['fractions']):
                z,proj=donor.project(y+frac*dy)
                actual=z-y
                da=actual[donor.nb:].reshape(donor.shape)
                center=np.r_[actual[:donor.nb]+m.join_controls(da[...,None]*donor.C),da.ravel()]
                test=finite_witnesses(J[0],J[0]+rows.action(center)[0],t,u,info['witnesses'],m.radius,opt)
                rr=dict(fraction=frac,projected=proj,finite_chords=test,
                    state=endpoints(out,f'whole-affine-trial-{it}-{j}',z,donor),certificate=donor.certificate(z))
                rec['trials'].append(rr);save()
                try:vv=assess(groups,donor.maps(z,groups,base),m,disk,cfg)
                except (np.linalg.LinAlgError,ValueError) as err:rr['failed']=repr(err);save();continue
                rr['metrics']=vv;save()
                # Finite cuts are newly chosen per stage. Decline candidates outside
                # those finite inner bounds and independently guard the full peak.
                if (test['max_affine_support_excess']<3e-8 and test['max_near_d_over_2r']<=opt['near_ceiling']+1e-8
                    and vv['flow'][0]>.002 and vv['k'][0]<=v['k'][0]+1e-8 and vv['actual_merit']<v['actual_merit']-1e-6):
                    accepted.append((vv['actual_merit'],j,z,vv))
            if accepted:
                _,rec['accepted'],y,v=min(accepted,key=lambda obj:obj[0]);doc['accepted']+=1
            save()
        doc['final_state']=endpoints(out,'complete-registered-donor-spatial-sphere',y,donor)
        doc['final_certificate']=donor.certificate(y);save()
        final_fields=donor.maps(y,groups,base)
        doc['final']=assess(groups,final_fields,m,disk,cfg,out)
        doc['final_curvature_split']=collar_read(groups,final_fields,disk,donor,y,opt['pole_time'])
        doc['scope']='Five finite comparisons on a single C2 physical field; exact radius from perspective controls. The clock, tilt, curvature and chord selections are sampled.'
        doc['status']='complete';save()
    except Exception as err:
        doc.update(status='partial',error=repr(err),traceback=traceback.format_exc());save();raise


if __name__=='__main__':main()
