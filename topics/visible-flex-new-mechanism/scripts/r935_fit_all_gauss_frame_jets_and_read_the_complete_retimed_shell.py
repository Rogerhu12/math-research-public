"""Fit shared periodic Cartesian jets to local Gauss frames and check each spatial step on the complete shell."""
import argparse
import json
from fractions import Fraction
from pathlib import Path

import numpy as np

from r885_complete_named_scientific_operands import aid,put,raw,sha
from r932_common_closed_phase_flow_and_visible_stationary_caps import rotate
from r935_six_fifths_arclength_radius_and_the_shallow_hard_ports import Material
from r935_direct_public_search_on_the_shared_open_wings import PublicRun,Budget,write_meshes
from r935_solve_the_cross_shoulder_splines_and_opposite_image import grid
from r935_read_the_complete_marked_waist_before_integrated_height_steps import receive
from r935_clamped_single_axis_height_on_the_actual_nonrigid_waist_shell import Mesh
from r935_follow_the_actual_marked_extrema_and_ball_partners import measured
from r935_solve_true_scalar_height_steps_on_both_gram_sheets_and_physical_caps import actual,compact,score
from r935_gauss_principal_pairs_and_joint_cartesian_jet_recovery import Basis,fit,operator


class Shape:
    def __init__(self,parent,basis,q):
        self.parent=parent;self.base=parent.base;self.book=parent.book;self.basis=basis
        self.q=np.asarray(q,float).copy()
        if self.q.shape!=(basis.raw.size,3) or not np.isfinite(self.q).all():raise ValueError('invalid vector spline')
        self._tag=['R935 simultaneous Gauss and frame global spline',parent.tag(),basis.name,aid(self.q)]
        self.port=parent.port;self.modes=parent.modes;self.own_waist_translation=np.zeros(2)
        self.waist_coefficient_offset=None
    def tag(self):return self._tag
    def original(self,*args):return self.parent.original(*args)
    def circle(self,*args):return self.parent.circle(*args)
    def port_summary(self):return self.parent.port_summary()
    def added_displacement(self):
        return self.parent.added_displacement()+float(np.max(np.linalg.norm(self.q,axis=1)))
    def orbit(self,y,p,beta):
        if not np.any(self.q):return self.parent.orbit(y,p,beta)
        y,p=np.broadcast_arrays(np.asarray(y,float),np.asarray(p,float))
        def read():
            v=self.basis.jet(y,p+beta,self.q)
            z=self.parent.orbit(y,p,beta)['six']+rotate(v,float(beta))
            if not np.isfinite(z).all():raise ValueError('nonfinite shared field')
            return dict(six=z)
        return self.book.unit('physical periodic Cartesian displacement with original rotating registration',
                              [self.tag(),aid(y),aid(p),float(beta)],read)


def signed(S,basis,step):
    ys=np.linspace(.001,.999,119);p=np.mod(np.arange(len(ys))*np.sqrt(13),2*np.pi)
    z=np.arange(basis.count).reshape(basis.raw.size,3)
    q=np.sin(z*np.sqrt(5)+.41)+np.cos(z*np.sqrt(11));q/=np.linalg.norm(q)
    center=operator(S,ys,p,basis);err=[]
    zeta=[]
    for sg in (1,-1):
        Y=Shape(S,basis,sg*step*q)
        T,H,*_=operator(Y,ys,p,basis);zeta.append(np.concatenate((T,H),axis=1))
    delta=np.stack([m@q for m in center[3]],axis=1)
    obs=(zeta[0]-zeta[1])/(2*step)
    err.extend(np.max(abs(obs-delta)/np.maximum(1,np.maximum(abs(obs),abs(delta))),axis=(0,2)).tolist())
    for beta in (0.,.833,np.pi):
        up=Shape(S,basis,step*q).orbit(ys,p,beta)['six'];lo=Shape(S,basis,-step*q).orbit(ys,p,beta)['six']
        obs=(up-lo)/(2*step);direct=rotate(basis.jet(ys,p+beta,q),beta)
        err.extend(np.max(abs(obs-direct)/np.maximum(1,np.maximum(abs(obs),abs(direct))),axis=(0,2)).tolist())
    return dict(relative_errors=err,peak=max(err),step=step)


def run(c,files,out):
    out.mkdir(parents=True,exist_ok=True);book=PublicRun(c['seconds'],c['cache_mb']);F=Material(book,c['panels'])
    parent,budget,prior=receive(F,c,*files);h0=prior['held']['peak']
    history=[h0,prior['source']['original_observations']['peak'],prior['source']['previous']['physical'],
             prior['source']['previous']['source']['previous_independent_peaks']]
    history=list({sha(raw(h)):h for h in history}.values())
    s0=c['jet_levels'][0];bb=Basis(s0['breaks'],s0['angles'])
    S=Shape(parent,bb,np.zeros((bb.raw.size,3)))
    screen=dict(c['extra_rows'],active_per_group=c['active_per_group'],diameter_upper=float(Fraction(budget['ten_over_rootK_upper'])))
    state=dict(material=F.tag(),prior_scene=prior['scene'],original_paid_group=prior['waist_accepts'],
               prior_paid_count=c['waist_parent']['charged'],accepted=[],trials=[],rounds=[],held=[],
               continuous_global_certificate=False,whole_qualification=False)
    def save():
        state.update(scene=sha(raw(S.tag())),calls=dict(book.calls),costs=dict(book.work),reuse=dict(book.reuse))
        put(out/'summary.json',state)
    def old_at(Z):
        return [book.unit('reread earlier labelled partners on a new joint jet shape',[Z.tag(),h],
                lambda h=h:measured(Z,h,False,mesh_type=Mesh)[0]) for h in history]
    def replay(Z,gs,ph,full=False):
        v=[actual(Z,g,ph,screen,False,full)[0] for g in gs]
        old=old_at(Z)
        return v,old,[score(t,c['merit'],old) for t in v]
    def check():
        g=grid(F,c['holdout'],'unfitted Gauss jets');ph=np.pi*np.asarray(c['holdout_phases'])
        v,old,ss=replay(S,[g],ph,True);u=v[0]
        state['held'].append(dict(scene=sha(raw(S.tag())),whole=u,history=old,score=ss))
        print('INDEPENDENT_WHOLE_GAUSS_SHELL',len(state['accepted']),compact(u),u['locations'],flush=True)
        save();return g
    end=book.limit;book.limit-=c['terminal_reserve']
    try:
        check()
        for level,rule in enumerate(c['jet_levels']):
            gs=[grid(F,g,'Gauss '+str(level)) for g in rule['grids']];ph=np.pi*np.asarray(rule['phases'])
            basis=Basis(rule['breaks'],rule['angles'])
            for it in range(rule['rounds']):
                vals,old,scores=replay(S,gs,ph)
                chk=book.unit('global weak and strong spline columns at the registered angles of the current shell',
                              [S.tag(),basis.name,c['signed_step']],lambda:signed(S,basis,c['signed_step']))
                rec=dict(level=level,it=it,center=[compact(t) for t in vals],signed=chk,local_models=[])
                state['rounds'].append(rec);save()
                if chk['peak']>c['signed_tolerance']:
                    rec['failure']='signed spline and target Hessian mismatch';break
                samples=[(g.y,np.unique(np.mod(np.concatenate([g.p+b for b in t['phases']]),2*np.pi)))
                         for g,t in zip(gs,vals,strict=True)]
                picked=False
                for rho in rule['length_weights']:
                    tau=.1*max(t['D'] for t in vals)
                    try:
                        q,desc=book.unit('bounded Gauss pairs, proper tangent frames and simultaneous sparse jet solve',
                              [S.tag(),[g.id for g in gs],[t['phases'] for t in vals],basis.name,tau,rho,rule],
                              lambda:fit(S,samples,basis,1/tau,rho,rule['frame_iterations'],rule['regularize'],
                                         rule['trust'],rule['linear_iterations']))
                    except (ValueError,ArithmeticError,np.linalg.LinAlgError) as exc:
                        rec['local_models'].append(dict(rho=rho,error=repr(exc)));save();continue
                    rec['local_models'].append(desc);save()
                    print('BOUNDED_GAUSS_AND_SHARED_CARTESIAN_FIT',level,it,desc,flush=True)
                    best=None
                    for frac in rule['fractions']:
                        try:
                            Y=Shape(S,basis,frac*q);fresh,h,ss=replay(Y,gs,ph)
                            valid=all(t['duplicates']==0 and t['seam']<c['seam_limit'] and
                                      all(n==2 for n in t['topology']) for t in fresh)
                            ok=valid and all(a<b-c['minimum_decrease'] for a,b in zip(ss,scores,strict=True))
                            trial=dict(level=level,it=it,rho=rho,scale=frac,eligible=bool(ok),scores=ss,
                                       actual=[compact(t) for t in fresh],locations=[t['locations'] for t in fresh])
                            if ok and (best is None or max(ss)<best[0]):
                                best=(max(ss),Y,trial)
                            print('ACTUAL_WHOLE_GAUSS_JET_STEP',level,it,rho,frac,ok,ss,
                                  [[t['eta'],t['curvature_ratio'],t['squared_ball_margin'],t['best_phase_separation']]
                                   for t in trial['actual']],flush=True)
                        except (ValueError,ArithmeticError,np.linalg.LinAlgError) as exc:
                            trial=dict(level=level,it=it,rho=rho,scale=frac,error=repr(exc))
                        except Budget:
                            if best is not None:
                                _,S,t=best
                                state['accepted'].append(dict(trial=t,basis=basis.name,coeff=S.q.tolist(),scene=sha(raw(S.tag()))));save()
                            raise
                        state['trials'].append(trial);save()
                    if best is not None:
                        _,S,t=best
                        state['accepted'].append(dict(trial=t,basis=basis.name,coeff=S.q.tolist(),scene=sha(raw(S.tag()))))
                        save();check();picked=True;break
                if not picked:break
        state['status']='complete scheduled coupled local and global jet sweeps'
    except Budget as exc:state.update(status='science budget',pending=str(exc))
    except Exception as exc:state.update(status='scientific exception',error=repr(exc));raise
    finally:
        book.limit=end
        try:
            g=check()
            def mesh_shape(W,y,p,b,order):
                C=Mesh(W,g,b);return dict(complete_six=C.Y,triangles=C.faces)
            state['meshes']=write_meshes(S,g,[0.,np.pi/2,np.pi],out,mesh_shape)
        except (Budget,ValueError,ArithmeticError,np.linalg.LinAlgError) as exc:state['terminal_error']=repr(exc)
        save();print('JOINT_GAUSS_JET_FINAL',state.get('status'),len(state['accepted']),len(state['trials']),
                     sum(book.calls.values()),sum(book.work.values()),flush=True)


if __name__=='__main__':
    p=argparse.ArgumentParser()
    for k in ('config','source','moments','spatial','waist','output'):p.add_argument('--'+k,type=Path,required=True)
    a=p.parse_args();run(json.loads(a.config.read_bytes()),[a.source,a.moments,a.spatial,a.waist],a.output)
