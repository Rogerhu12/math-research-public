"""Continue the first actual R940 shape and registration on exactly its original material."""
import argparse
import json
from pathlib import Path
from fractions import Fraction as Q
import numpy as np
from scipy.optimize import linprog
from scipy.spatial import cKDTree
from r940_three_gram_components_and_true_all_phase_reach_on_the_large_rounded_shell import (
    SCIENCE,measured,system,propose,pack,improves,score,listify,certificate,chart_floor)
from r940_parallel_superellipse_and_two_complete_marked_open_ports import (
    field,target,plate,cartesian,disk_mesh,MATERIAL,CUTOFF,T0)
from r940_clamped_ambient_fields_and_continuous_one_tenth_diameter_bounds import modes
from r940_bernstein_certificates_for_the_full_convex_shoulder_support import LABELS,check
from r940_true_parallel_shoulder_and_full_support_variations import shape
from r940_positive_meridian_clock_on_the_registered_actual_shell import Clock

support_check=measured('directed_convex_support_cylinder')(check)
RULES=((23,32,.35),(28,48,.19),(35,73,.62))


@measured('true_six_on_physical_core')
def raw(t,p,co,q):
    if np.any(co):return shape(t,p,co,q)
    s=field(t,p)
    return s+modes(s)@q


class Grid:
    def __init__(self,n,m,offset):
        stops=np.unique(np.r_[np.linspace(CUTOFF,1.,n),-.18,-.07,0.,.17,.35,.52,.69,.83,.93])
        stops=np.unique(np.r_[stops,stops[:-1]+offset*np.diff(stops)])
        t,p=np.meshgrid(stops,2*np.pi*(np.arange(m)+offset)/m,indexing='ij')
        self.t=t.ravel();self.p=p.ravel()
        self.L=np.linalg.inv(np.linalg.cholesky(target(self.t)))
        self.saved={}

    def at(self,clock,sigma):
        if sigma not in self.saved:
            z,j,_=clock.map(self.t,self.p,sigma)
            self.saved[sigma]=z,self.L@j.swapaxes(-1,-2)
        return self.saved[sigma]

    @measured('three_registered_gram_components_on_original_material')
    def read(self,clock,sigma,co,q):
        z,frame=self.at(clock,sigma)
        X=raw(z[:,0],z[:,1],co,q)
        T=frame@X[:,1:3]
        h=T@T.swapaxes(1,2);d=np.linalg.eigvalsh(h);peak=np.max(abs(d-1),axis=1)
        i=int(np.argmax(peak));res=pack(h-np.eye(2))
        return dict(eta=float(peak[i]),rms=float(np.sqrt(np.mean(np.sum(res**2,axis=1)))),
            t=float(self.t[i]),phi=float(self.p[i]),raw=z[i],eigenvalues=d[i],sites=len(h)),peak

    @measured('full_support_variations_at_true_metric_peaks_and_across_whole_domain')
    def model(self,clock,sigma,co,q,peak):
        z,F=self.at(clock,sigma)
        bands=np.minimum(13,np.floor(14*(self.t-CUTOFF)/(1-CUTOFF)).astype(int))
        ids=list(np.linspace(0,len(peak)-1,84,dtype=int))
        for i in range(14):
            ix=np.flatnonzero(bands==i)
            ids.extend(ix[np.argsort(-peak[ix])[:6]])
        ids=np.unique(ids);z=z[ids];F=F[ids];Y=raw(z[:,0],z[:,1],co,q)
        T=F@Y[:,1:3];h=T@T.swapaxes(1,2);d,U=np.linalg.eigh(h)
        jac=[]
        for directions in np.array_split(np.eye(len(co)),7,axis=1):
            dd=shape(z[:,0],z[:,1],co,q,directions)
            tv=np.einsum('nab,nbjk->najk',F,dd[:,1:3])
            dh=np.einsum('naj,nbjk->nabk',T,tv)
            jac.append(dh+dh.swapaxes(1,2))
        dh=np.concatenate(jac,axis=-1)
        spec=np.einsum('nav,nabk,nbv->nvk',U,dh,U)
        return pack(dh),pack(h-np.eye(2)),spec,d-1,ids


@measured('signed_two_jet_checks_on_the_actual_clock_and_support')
def signed(clock,sigma,co,q):
    t=np.array([-.103,.253,.409,.543,.718,.827]);p=np.array([.51,1.28,-.24,1.23,3.74,5.27])
    dz=np.array([[.33,-.61],[.26,.59],[.72,-.25],[-.3,.4],[.2,.73],[-.29,-.52]])
    z,j,b=clock.map(t,p,sigma)
    h=2e-5
    zp,jp,_=clock.map(t+h*dz[:,0],p+h*dz[:,1],sigma)
    zm,jm,_=clock.map(t-h*dz[:,0],p-h*dz[:,1],sigma)
    def rel(a,b):return float(np.max(abs(a-b))/max(1.,np.max(abs(a)),np.max(abs(b))))
    err=[rel((zp-zm)/(2*h),np.einsum('nij,nj->ni',j,dz)),
        rel((jp-jm)/(2*h),np.einsum('nijk,nk->nij',b,dz))]
    v=np.cos(np.arange(len(co))+.23);v/=np.linalg.norm(v)
    direct=shape(z[:,0],z[:,1],co,q,v[:,None])[...,0]
    for step in (2e-5,1e-5):
        plus=shape(z[:,0],z[:,1],co+step*v,q);minus=shape(z[:,0],z[:,1],co-step*v,q)
        err.append(rel((plus-minus)/(2*step),direct))
    return dict(errors=err,passed=bool(np.all(np.isfinite(err)) and max(err)<7e-5))


@measured('linearized_two_sided_generalized_spectra')
def chebyshev(J,res):
    rows=J.reshape(-1,J.shape[-1]);values=res.ravel()
    norm=np.maximum(.01,np.max(abs(rows),axis=0))
    a=np.vstack((rows/norm,-rows/norm))
    lp=linprog(np.r_[np.zeros(len(norm)),1.],A_ub=np.c_[a,-np.ones(len(a))],
        b_ub=np.r_[-values,values],bounds=[(-.4,.4)]*len(norm)+[(0,None)],method='highs')
    return (lp.x[:-1]/norm if lp.success else None),lp.message


@measured('thirteen_phase_physical_curvature_and_two_ordered_balls')
def survey(q,co):
    p=2*np.pi*np.arange(61)/61
    t=np.unique(np.r_[np.linspace(T0,0.,15),np.linspace(0.,1.,43)])
    tt,pp=np.meshgrid(t,p,indexing='ij');Y=raw(tt.ravel(),pp.ravel(),co,q)
    rr,ang=np.meshgrid(np.linspace(.305,.35,8)[1:-1],p,indexing='ij')
    Y=np.concatenate((Y,plate(rr.ravel(),ang.ravel())))
    X=Y[:,0];V=Y[:,1:3];n=np.cross(V[:,0],V[:,1]);n/=np.linalg.norm(n,axis=1)[:,None]
    h=V@V.swapaxes(1,2);L=np.linalg.inv(np.linalg.cholesky(h))
    b=np.einsum('ni,nji->nj',n,Y[:,[3,4,4,5]]).reshape(-1,2,2)
    cur=float(np.max(abs(np.linalg.eigvalsh(L@b@L.swapaxes(1,2)))))
    flip=np.array([1.,1.,-1.]);keep=np.arange(len(X))>=len(p)
    moving=np.concatenate((X,X[keep]*flip));norm=np.concatenate((n,n[keep]*flip))
    caps=[];cn=[]
    for sign in (1,-1):
        cloud,_=disk_mesh(p,int(sign),32);caps.append(cloud);cn.append(cartesian(cloud[:,0],cloud[:,1],sign)['normal'])
    caps=np.concatenate(caps);cn=np.concatenate(cn)
    cert=certificate(q);radius=float(Q(cert['global_radius_tested']));answers=[]
    for beta in np.linspace(0.,2*np.pi,13):
        c,s=np.cos(beta),np.sin(beta);rot=np.array([[c,-s,0.],[s,c,0.],[0.,0.,1.]])
        loc=np.vstack((moving@rot,caps));N=np.vstack((norm@rot,cn));tree=cKDTree(loc)
        worst=-np.inf
        for sign in (-1,1):
            dist,ids=tree.query(loc+sign*radius*N,k=2)
            i=np.arange(len(loc));other=np.where(ids[:,0]==i,1,0)
            worst=max(worst,float(np.max(radius**2-dist[i,other]**2)))
        answers.append(dict(phase=float(beta),max_ordered_ball_defect=worst))
    return dict(moving_curvature_times_radius=cur*radius,fixed_cap_curvature_upper=.82,
                sampled_sweeps=answers,continuous=cert)



def actual(parent):
    def unique(name):
        found=list(parent.rglob(name))
        if len(found)!=1:raise ValueError('wrong parent archive layout '+name)
        return found[0]
    with np.load(unique('actual-shape-and-meridian-registration.npz'),allow_pickle=False) as f:
        q,c,ident=f['q'],f['chart'],str(f['material'])
    prior=json.loads(unique('summary.json').read_text())
    if (ident!=MATERIAL or not prior['complete'] or [a['type'] for a in prior['accepted']]!=['chart','cartesian']
            or c.shape!=(6,2) or q.shape!=(66,3) or not np.any(q) or not np.any(c)):
        raise ValueError('expected the two actual R940 updates')
    return q,c,prior


def main(parent,out):
    out.mkdir(exist_ok=True,parents=True)
    state=dict(complete=False,parent_run=46397166024,material=MATERIAL,prior_spatial=1,prior_registration=1,
               accepted=[],rounds=[],continuum_metric_verified=False)
    def save():
        state['science_costs']=SCIENCE
        state['scientific_exclusive_ns']=sum(v['exclusive_ns'] for v in SCIENCE.values())
        tmp=out/'summary.tmp'
        tmp.write_text(json.dumps(state,default=listify,allow_nan=False,separators=(',',':'))+'\n')
        tmp.replace(out/'summary.json')
        if 'active' in carry:
            q,c,clock,sigma,co=carry['active']
            np.savez_compressed(out/'accepted-registered-shoulder.npz',q=q,chart=c,support=co,material=MATERIAL,
                guide_speed=clock.speed,guide_goal=clock.goal,guide_knots=clock.B.t,guide_mask=clock.mask,meridian_gain=sigma)
    carry={}
    try:
        q,c,prior=actual(parent);co=np.zeros(len(LABELS));sigma=0.
        with_cost=measured('actual_fixed_material_and_registration_grids')(lambda:[Grid(*v) for v in RULES])
        grids=with_cost();clock=Clock(q,c);carry['active']=(q,c,clock,sigma,co)
        def read(sig,cf):
            rr=[grid.read(clock,sig,cf,q) for grid in grids]
            return [r[0] for r in rr],[r[1] for r in rr]
        before,peaks=read(sigma,co);state['initial']=before
        if any(abs(r['eta']-u['eta'])>2.e-8 for r,u in zip(before,prior['final'],strict=True)):
            raise ArithmeticError('same-q and same-chart parent replay')
        state['geometry_of_ambient_field']=certificate(q)
        state['base_convexity']=support_check(co)
        if not state['base_convexity']['covered']:raise ArithmeticError('initial support unresolved')
        for kind in ('meridian','support','meridian','support','support'):
            rec=dict(kind=kind,trials=[]);state['rounds'].append(rec);opts=[]
            if kind=='meridian':
                for g in (1.,.8,.6,.4,.25,.12,.06,0.):
                    if g==sigma:continue
                    m,ps=read(g,co);rec['trials'].append(dict(gain=g,metric=m))
                    if improves(m,before):opts.append((score(m),g,co,m,ps,dict(meridian_gain=g)))
            else:
                test=signed(clock,sigma,co,q);rec['derivative_check']=test
                if not test['passed']:save();break
                models=[v.model(clock,sigma,co,q,peak) for v,peak in zip(grids,peaks,strict=True)]
                a=[];b=[]
                for dg,res,_,_,_ in models:
                    weights=np.sqrt(.08+np.max(abs(res),axis=1)**3)[:,None]
                    a.append((dg*weights[:,:,None]).reshape(-1,len(co)));b.append((res*weights).ravel())
                JJ,g,sc,spec=system(a,b);rec['full_singular_values']=spec;rec['model_sites']=[v[-1] for v in models]
                step_lp,msg=chebyshev(np.concatenate([v[2] for v in models]),np.concatenate([v[3] for v in models]))
                rec['linear_program']=msg
                proposals=[('ridge-0.08',propose(JJ,g,sc,.08)),('ridge-0.3',propose(JJ,g,sc,.3))]
                if step_lp is not None:proposals.insert(0,('two-sided-spectral',step_lp))
                for name,delta in proposals:
                    if not np.all(np.isfinite(delta)):raise ArithmeticError('nonfinite support direction')
                    delta*=min(1.,.24/max(np.max(abs(delta)),1.e-30))
                    for gain in (1.,.5,.25,.125,.0625,.03125,.015625):
                        cf=co+gain*delta;row=dict(proposal=name,gain=gain)
                        rec['trials'].append(row)
                        one=grids[0].read(clock,sigma,cf,q)[0];row['work']=one
                        if not improves([one],before[:1]):continue
                        proof=support_check(cf);row['convexity']=proof
                        if not proof['covered']:continue
                        m,ps=read(sigma,cf);row['metric']=m
                        if improves(m,before):
                            opts.append((score(m),sigma,cf,m,ps,dict(proposal=name,gain=gain)));break
            for _,sig,cf,m,ps,which in sorted(opts,key=lambda row:row[0]):
                if kind=='meridian':
                    trial_check=signed(clock,sig,cf,q);rec.setdefault('trial_map_checks',[]).append(trial_check)
                    if not trial_check['passed']:continue
                geo=survey(q,cf) if kind=='support' else None
                if geo and (not np.isfinite(geo['moving_curvature_times_radius']) or
                        geo['moving_curvature_times_radius']>1+5.e-8 or
                        any(not np.isfinite(x['max_ordered_ball_defect']) or x['max_ordered_ball_defect']>5e-8
                            for x in geo['sampled_sweeps'])):
                    rec.setdefault('actual_geometry_conflicts',[]).append(dict(step=which,geometry=geo));continue
                sigma,co,before,peaks=sig,cf,m,ps
                state['accepted'].append(dict(kind=kind,step=which,metric=before,independent_geometry=geo))
                carry['active']=(q,c,clock,sigma,co);save();break
            save()
        state.update(complete=True,final=before,final_support_certificate=support_check(co),
            final_all_phase_geometry=survey(q,co))
    except Exception as exc:
        state['error']=type(exc).__name__+': '+str(exc);raise
    finally:
        save()
        print(json.dumps(dict(complete=state['complete'],error=state.get('error'),initial=state.get('initial'),
            accepted=[(r['kind'],r['step']) for r in state['accepted']],final=state.get('final'),
            derivative_checks=[r.get('derivative_check') for r in state['rounds']],
            continuous=state.get('final_all_phase_geometry',{}).get('continuous'),
            support_covered=state.get('final_support_certificate',{}).get('covered'),
            continuum_metric_verified=False,scientific_exclusive_ns=state['scientific_exclusive_ns']),
            default=listify,allow_nan=False,separators=(',',':')),flush=True)


if __name__=='__main__':
    ap=argparse.ArgumentParser();ap.add_argument('parent',type=Path);ap.add_argument('out',type=Path)
    args=ap.parse_args();main(args.parent,args.out)
