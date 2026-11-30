"""Compare smooth curvature-limited whole radial materials on the published registered-latitude samples."""
import argparse
import io
import json
from pathlib import Path

import numpy as np
from scipy.interpolate import BSpline
from r937_whole_radial_spectral_cones_and_intrinsic_curvature_controls import Radial,test_family
from r937_finite_registered_latitude_centers_on_the_actual_spatial_iterate import relative_stats
from r937_two_positive_material_maps_and_their_full_frozen_metric_variations import LEFT,RIGHT,SPAN,mesh,target
from r937_transfer_the_swept_geometric_margins_to_seven_accepted_steps import checked,member
from r937_continue_the_five_spatial_repairs_with_clamped_bending_and_positive_gram_cones import save_state,native_json


from functools import lru_cache


@lru_cache(maxsize=256)
def fixed_speed(values):
    arg=np.frombuffer(values,dtype=np.float64)
    _,m,_=target(arg,np.zeros(3))
    return m


class Clock:
    def __init__(self,t,frames,old,amplitude):
        knots=np.unique(np.r_[0.,.002,.005,.012,.024,.045,.08,np.linspace(0.,1.,18),.94,.974,.988,.996,1.])
        self.x=np.r_[[0.]*3,knots,[1.]*3]
        self.curve=BSpline(self.x,np.eye(len(self.x)-4)[:,4:-4],3)
        h=frames
        transverse=h[:,:,0,0]-h[:,:,0,1]**2/h[:,:,1,1]
        if np.any(transverse<=0):raise ValueError('registered finite transverse factor lost positivity')
        desire=np.sqrt((transverse.min(axis=1)+transverse.max(axis=1))/2)
        raw=(t-LEFT)/SPAN;cols=self.curve(raw);ratio=np.log(desire/old)
        regular=.04*np.eye(cols.shape[1])
        fitted=np.linalg.lstsq(np.vstack((cols,regular)),np.r_[ratio,np.zeros(len(regular))],rcond=1e-10)[0]
        self.q=amplitude*np.clip(fitted,-.75,.75)

    def speed(self,t):
        m=fixed_speed(np.ascontiguousarray(t,dtype=np.float64).tobytes())
        return m*np.exp(self.curve(np.clip((t-LEFT)/SPAN,0.,1.))@self.q)

    def cumulative(self,t,gauss):
        cuts=np.unique(np.r_[t,list(map(float,mesh())),LEFT+SPAN*self.x,LEFT,RIGHT])
        cuts=cuts[(cuts>=LEFT)&(cuts<=RIGHT)]
        x,w=np.polynomial.legendre.leggauss(gauss)
        lo,hi=cuts[:-1,None],cuts[1:,None]
        arg=((lo+hi)+(hi-lo)*x[None,:])/2
        z=arg.ravel()
        m=np.concatenate([self.speed(z[i:i+96]) for i in range(0,len(z),96)])
        length=(hi-lo).ravel()/2*(m.reshape(arg.shape)@w)
        integ=np.r_[0.,np.cumsum(length)]
        return integ[np.searchsorted(cuts,t)],float(integ[-1])


def run(args):
    with checked(args.parent,args.sha) as z:
        diag=json.loads(member(z,'final-latitude-centers.json'))
        with np.load(io.BytesIO(member(z,'final-material-latitudes.npz')),allow_pickle=False) as a:
            train=a['48'].copy();hold=a['73'].copy()
    t=np.array(diag['labels']);rows=diag['two_independent_rules'][0]
    old=np.array([x['target'] for x in rows])
    if t[0]!=LEFT or t[-1]!=RIGHT or np.any(np.diff(t)<=0):raise ValueError('wrong material cuts')
    common=[]
    for i,row in enumerate(rows):
        train_center=np.asarray(row['finite_center'])
        common.append(dict(t=float(t[i]),center_from_48_on_73=relative_stats(hold[i],train_center),
                           mean_from_48_on_73=relative_stats(hold[i],train[i].mean(axis=0))))
    m=np.sqrt(old[:,0,0]-old[:,0,1]**2/old[:,1,1])
    radius_weight=np.zeros_like(t);dt=np.diff(t)
    radius_weight[:-1]+=dt/2;radius_weight[1:]+=dt/2
    weight=radius_weight*np.sqrt(np.linalg.det(old));weight/=weight.sum()
    decompositions=[]
    for tab in diag['two_independent_rules']:
        amounts={k:float(weight@np.asarray([x['squared_rms_'+k] for x in tab]))
                 for k in ('total','radial_bias','angular_variance')}
        if abs(amounts['total']-amounts['radial_bias']-amounts['angular_variance'])>1.e-11*max(1.,amounts['total']):
            raise ArithmeticError('angular centering decomposition failed on the stored signed tensors')
        amounts['bias_share']=amounts['radial_bias']/amounts['total'] if amounts['total'] else 0.
        amounts['radial_rule']='trapezoid on all published material radii with original area density'
        decompositions.append(amounts)
    print(json.dumps(dict(sampled_decompositions=decompositions,
          worst_48_center_on_73=max(common,key=lambda d:d['center_from_48_on_73']['eta'])),
          separators=(',',':'),allow_nan=False),flush=True)
    result=dict(complete=False,source=args.sha,coordinates=diag['coordinates'],sampled_decompositions=decompositions,
                spatial_parent=34,inherited_spatial_changes=2,inherited_chart_changes=4,table='final',
                target_selection_phase=True,original_target_still_separate=True,common_centers=common,models=[])
    def save():save_state(args.out/'summary.json',result)
    save()
    try:
        for amplitude in (0.,.5,1.):
            clock=Clock(t,train,m,amplitude);s,L=clock.cumulative(t,16);both,L2=clock.cumulative(t,24)
            speed=clock.speed(t)
            for nw in (12,24):
                knots=np.unique(np.r_[np.linspace(0.,1.,nw+1),
                       .002,.007,.018,.04,.07,.11,.88,.93,.966,.99,.997])
                profile=Radial(both,L2,knots,np.sqrt(old[0,1,1]),np.sqrt(old[-1,1,1]),100.)
                j=(profile.x[1:profile.n+1]+profile.x[2:profile.n+2]+profile.x[3:profile.n+3])/3
                mean=np.mean(train,axis=1)
                D=np.sqrt(mean[:,1,1]);v=mean[:,0,1]/D
                initial_radii,ids=np.unique(both/L2,return_index=True)
                q=np.r_[np.interp(j,initial_radii,D[ids]),np.interp(j,initial_radii,v[ids])]
                for k,(lo,hi) in enumerate(profile.bounds):
                    if lo is not None:q[k]=max(lo,q[k])
                    if hi is not None:q[k]=min(hi,q[k])
                out,doc=test_family(profile,speed,train,hold,q)
                trans=hold[:,:,0,0]-hold[:,:,0,1]**2/hold[:,:,1,1]
                maxmu=trans.max(axis=1);minmu=trans.min(axis=1)
                rec=dict(amplitude=amplitude,knots=nw,meridian_length=L2,
                         independent_quadrature_error=max(abs(L-L2),np.max(abs(s-both))),
                         fixed_foliation_angular_registration_transverse_eta_lower=float(np.max((maxmu-minmu)/(maxmu+minmu))),
                         clock_controls=clock.q,clock_knots=clock.x,comparison=doc)
                if out is not None:
                    rec['radial_controls']=out;rec['radial_knots']=profile.x
                result['models'].append(rec);save()
        result['complete']=True
    except Exception as exc:
        result['error']=str(exc);raise
    finally:
        save()
        print(json.dumps(dict(complete=result['complete'],error=result.get('error'),
              comparisons=[{k:row[k] for k in ('amplitude','knots','fixed_foliation_angular_registration_transverse_eta_lower')}|
                           {k:row['comparison'][k] for k in ('donor','independent','fitted')} for row in result['models']]),
              separators=(',',':'),allow_nan=False,default=native_json),flush=True)


if __name__=='__main__':
    p=argparse.ArgumentParser();p.add_argument('parent',type=Path);p.add_argument('sha');p.add_argument('out',type=Path)
    a=p.parse_args();a.out.mkdir(parents=True,exist_ok=True);run(a)
