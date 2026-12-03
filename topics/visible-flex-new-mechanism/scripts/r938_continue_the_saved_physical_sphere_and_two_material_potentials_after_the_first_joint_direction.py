"""Continue the saved Ritz controls and first actual joint LP from run 47194256917."""
import argparse
import json
import time
import traceback
from pathlib import Path

import numpy as np
from scipy.optimize import linprog

import r938_jointly_change_the_actual_material_levels_and_cartesian_latitudes_of_the_two_cylinder_capped_spheres as original
from r938_jointly_change_the_actual_material_levels_and_cartesian_latitudes_of_the_two_cylinder_capped_spheres import (
    prev, base, FrozenMetric, Labels, Problem, reference_layout, pair_audit, ritz, transform)


class LevelGrid(original.LevelGrid):
    def single(self,r,phi,z):
        # Two actual target labels held fixed; used for the true phase Rayleigh check.
        S=self.family.S;h,clock=S.split(self.family.z)[1:3]
        q=np.array([r,phi])
        for _ in range(25):
            F=self.labels.functions(q[:1],q[1:],z)[:,:,0]
            res=q+F[:,0]-[r,phi]
            if np.linalg.norm(res,np.inf)<2e-14:break
            q=q-np.linalg.solve(np.eye(2)+F[:,1:],res)
        s,theta=q;u=theta;t=s
        for _ in range(40):
            Q=S.jet(clock,np.array([s]),np.array([u]),'clock',1).reshape(3)
            err=u+Q[0]-theta
            if abs(err)<3e-14:break
            u-=err/(1+Q[2])
        lo,hi=0.,S.T
        for _ in range(55):
            H=S.jet(h,np.array([t]),np.array([u]),'level',1).reshape(3)
            err=t+H[0]-s
            if abs(err)<3e-14:break
            if err>0:hi=t
            else:lo=t
            v=t-err/(1+H[1]);t=v if lo<v<hi else .5*(lo+hi)
        orig=np.asarray(u).reshape(1);tt=np.asarray(t).reshape(1)
        if not np.all(np.isfinite(tt)):raise ValueError('Nonfinite single original material radius')
        W,_=base.prev.original_column(S.mat,S.state,S.waist,tt,u,S.opt)
        return reference_layout(self.family,self.direction,self.spec,self.cert,self.old_space,tt,orig,W[:,:,None,:])


def restored_prediction(prob,c,z,record,dc,dz):
    # Reconstruct only the single fixed-label row required by the saved audit.
    # The original working systems and the first LP are not reassembled.
    _,_,_,level,left,right,ray=record;e=np.asarray(ray)
    energies=[];variations=[]
    for angle in (left,right):
        s,u,W,_=prob.grid.single(level,angle,z)
        W=W+prob.space.apply(c,s,u)
        _,_,Y,_=transform(prob.labels,prob.metric,z,s,u,W)
        D=prob.labels.functions(s,u,z)[:,:,0,0]
        w=np.linalg.solve(np.eye(2)+D[:,1:],e)
        y=Y[:,0,0]
        tangent=e[0]*y[1]+e[1]*y[2]
        V=prob.space.apply(dc,s,u)[:,0,0]
        displacement=w[0]*V[1]+w[1]*V[2]
        H=prob.labels.functions(s,u,dz)[:,:,0,0]
        for i in range(2):
            displacement-=(e[0]*y[3+i]+e[1]*y[4+i])*H[i,0]+y[i+1]*(H[i,1:]@w)
        energies.append(float(tangent@tangent));variations.append(2*float(tangent@displacement))
    a,b=energies;da,db=variations
    return 2*(a*db-b*da)/(a+b)**2


def main():
    ap=argparse.ArgumentParser()
    required=('config','out','capacity-config','capacity-working','capacity-field','old-field',
              'prior-frozen','prior-field','coarse','fine','failed','shoulder','disk','state','donor-config',
              'fifteen-config','base-config','pose-return','original-projection','blend-projection',
              'interrupted-summary','parent-config','parent-return','original-definition','blend-definition','original-field','blend-field')
    for name in required:ap.add_argument('--'+name,type=Path,required=True)
    o=ap.parse_args();cfg=json.loads(o.config.read_bytes());opt=cfg['design']
    out=o.out;out.mkdir(exist_ok=True,parents=True);tic=time.perf_counter_ns()
    rep=dict(status='entered',old_shape_fits=0,old_Green_solves=0,old_donor_ODEs=0,old_pose_solves=0,families={})
    def save():
        rep['science_ns']=time.perf_counter_ns()-tic
        f=out/'summary.tmp';f.write_text(json.dumps(rep,allow_nan=False)+'\n');f.replace(out/'summary.json')
    save()
    try:
        for k,sha in cfg['inputs'].items():
            if base.old.digest(getattr(o,k))!=sha:raise ValueError('Different registered input '+k)
        oldcfg=json.loads(o.parent_config.read_bytes());old=oldcfg['design']
        interrupted=json.loads(o.interrupted_summary.read_bytes())
        if (interrupted['status']!='partial' or set(interrupted['families'])!={'eighteen'}
            or 'bridge_eta' not in interrupted['traceback'] or 'pair_audit' not in interrupted['traceback']):
            raise ValueError('Expected the saved first actual material phase derivative failure')
        recovered=interrupted['families']['eighteen']
        if (len(recovered['steps'])!=1 or recovered['steps'][0]['trials'] or not recovered['steps'][0]['success']
            or recovered['steps'][0]['step']!=0 or 'direction' not in recovered['steps'][0]):
            raise ValueError('Unexpected paid frontier')
        rep['restored_parent_run']=47194256917;rep['source_paid_inner_ns']=interrupted['science_ns']
        rep['old_ritz_systems_repeated']=0;rep['old_joint_LPs_repeated']=0
        rep0=json.loads(o.parent_return.read_bytes())
        if rep0['status']!='complete' or len(rep0['families'])!=2:raise ValueError('Incomplete source position')
        family,orig,donors=prev.load_charts(o,cfg)
        T=family.S.T;metric=FrozenMetric(family);cert=rep0['old_and_new_exact_polar_data']
        old_space=prev.Space(T,old);shape=prev.Space(T,opt);labels=Labels(T,opt,family)
        zero_c=np.zeros(shape.size);zero_z=np.zeros(2*labels.n)
        if shape.lo!=labels.lo or shape.hi!=labels.hi or abs(shape.hi-family.S.right)>1e-12:
            raise ValueError('New spaces must preserve the actual waist and both cylinder disks')
        fresh,inv=base.fresh_layout(family.S,family.z,old['held_radii'],old['held_angles'])
        for tag,df,ff in [('eighteen',o.original_definition,o.original_field),
                          ('positive-blend',o.blend_definition,o.blend_field)]:
            parent=rep0['families'][tag];actual=parent['final']
            if actual['definition']['sha256']!=base.old.digest(df) or actual['field']['sha256']!=base.old.digest(ff):
                raise ValueError('Source field and definition do not belong to the same returned position')
            with np.load(df,allow_pickle=False) as f:spec={k:f[k] for k in f.files}
            if (not np.array_equal(spec['nineteenth_original'],orig) or not np.array_equal(spec['eighteenth_controls'],family.z)
                or not np.array_equal(spec['radial_knots'],old_space.knots) or not np.array_equal(spec['frequencies'],old_space.frequencies)
                or spec['meridian']!=T or spec['receiver_axis']!=cert['strong_axis'] or spec['receiver_curvature']!=2.
                or spec['receiver_height']!=cert['cylinder_height'] or spec['reference_pole_scale_squared']!=family.S.pole):
                raise ValueError('Incompatible physical parameterization')
            def restore(Y):
                return reference_layout(family,orig,spec,cert,old_space,*Y)
            ls=[restore(Y) for Y in donors];hold0=restore(fresh)
            with np.load(ff,allow_pickle=False) as f:
                discrepancies=[float(np.max(abs(x-f[k]))) for x,k in zip(hold0,('material_s','longitude','new_physical_jets','frozen_reference'),strict=True)]
            if max(discrepancies)>3e-9:raise ValueError('Restored source sphere differs from its saved independently evaluated jets')
            v=actual['five']
            lo=.2*v['maximum_sample_radius'];hi=min(1/v['maximum_sample_curvature'],v['minimum_sample_support'])
            if not lo<hi:raise ValueError('No sampled geometric budget in the parent')
            rho=.5*(lo+hi)
            n=opt['work_rings'];ang=(np.arange(opt['work_angles'])+.413)*2*np.pi/opt['work_angles']
            rr=np.unique(np.r_[.012,(np.arange(n)+.391)*T/n,T*(1-1.93e-4),
                     np.array(parent['hot_radii']),actual['independent_after']['relative_peak'][0],
                     actual['independent_after']['curvature_peak'][0]])
            grid=LevelGrid(family,orig,spec,cert,old_space,labels,rr,ang)
            prob=Problem(family.S,labels,shape,metric,ls,grid,rho,opt)
            def checkpoint(word,c,z):
                return base.old.record(out/(tag+'-'+word+'.npz'),cartesian=c,new_label_coefficients=z,
                    cartesian_knots=shape.knots,cartesian_modes=np.array(shape.frequencies),label_knots=labels.knots,
                    label_shape=np.array([labels.nr,labels.nt]),frozen_radius=rho,
                    true_parent_git_input_sha256=actual['definition']['sha256'])
            st=dict(source_definition=actual['definition'],source_field=actual['field'],source_replay=discrepancies,
                    source_radial_inverse_error=inv,rho=rho,chart_trials=[],steps=[])
            rep['families'][tag]=st;save()
            c=zero_c.copy();z=zero_z.copy()
            w=opt['phase_weight']
            def merit(v,h):return max(v['metric'],w*h['phase']['necessary_lower'])+.12*v['metric']+.12*w*h['phase']['necessary_lower']

            def unpack(meta):
                src=o.interrupted_summary.parent/meta['file']
                if src.stat().st_size!=meta['bytes'] or base.old.digest(src)!=meta['sha256']:
                    raise ValueError('Changed archived physical control file')
                dst=out/src.name;dst.write_bytes(src.read_bytes())
                with np.load(dst,allow_pickle=False) as h:
                    if (float(h['frozen_radius'])!=rho or str(h['true_parent_git_input_sha256'])!=actual['definition']['sha256']
                        or not np.array_equal(h['cartesian_knots'],shape.knots)
                        or not np.array_equal(h['label_knots'],labels.knots)):
                        raise ValueError('Different saved control chart')
                    return h['cartesian'].copy(),h['new_label_coefficients'].copy()
            if tag=='eighteen':
                st=recovered;rep['families'][tag]=st
                if (st['source_definition']!=actual['definition'] or st['source_field']!=actual['field']
                    or st['rho']!=rho):raise ValueError('Saved controls point to a different parent')
                _,zr=unpack(st['ritz']['full_direction']);c,z=unpack(st['starting_state'])
                prior_five=st['original']['five'] if np.all(z==0) else None
                for q in st['chart_trials']:
                    if np.array_equal(z,q['fraction']*zr):prior_five=q['five'];break
                if prior_five is None:raise ValueError('Cannot identify the saved selected Ritz chart')
                prior_delta=unpack(st['steps'][0]['direction'])
                st['recovered_actual_arrays']=[st['ritz']['full_direction'],st['starting_state'],st['steps'][0]['direction']];save()
            else:
                v0=prob.summary(c,z);h0=prob.level(c,z,grid)[0]
                st['original']=dict(five=v0,new_work_levels=h0)
                zritz,ri=ritz(labels,metric,*hold0[:3],opt)
                st['ritz']=dict(iterations=ri,full_direction=checkpoint('full-Dirichlet-material-direction',c,zritz))
                best=merit(v0,h0)
                for f in opt['fractions']:
                    zz=f*zritz;chart=labels.global_chart(zz)
                    if chart['acceptance_lower']<opt['det_min']:continue
                    v=prob.summary(c,zz);ph=prob.level(c,zz,grid)[0];score=merit(v,ph)
                    st['chart_trials'].append(dict(fraction=f,five=v,phase=ph,merit=score))
                    if score<best:best=score;z=zz
                    save()
                st['starting_state']=checkpoint('selected-material-chart',c,z);save()
            step_sizes=np.r_[np.tile(np.tile(np.asarray(opt['shape_scale']),shape.nr),3),
                np.tile(np.asarray(opt['radial_label_scale']),labels.nr),np.tile(np.asarray(opt['angle_label_scale']),labels.nr)]
            for it,trust in enumerate(opt['trust_sizes']):
                if tag=='eighteen' and it==0:
                    rec=st['steps'][0];dc,dz=prior_delta
                    g=prior_five;before=rec['before'];addresses=rec['phase_addresses']
                    prediction=restored_prediction(prob,c,z,addresses[0],dc,dz)
                    rec['fixed_two_label_derivative']=pair_audit(prob,c,z,addresses[0],dc,dz,prediction)
                    rec['restored_same_direction_without_LP']=True;save()
                else:
                    rows,rhs,moving,ph,addresses=prob.cut_rows(c,z)
                    g=prob.summary(c,z);before=merit(g,ph)
                    scales=trust*step_sizes
                    ans=linprog(np.r_[np.zeros(prob.n),1.],A_ub=np.c_[rows*scales,-moving],
                                b_ub=-rhs,bounds=[(-1.,1.)]*prob.n+[(0,None)],method='highs')
                    rec=dict(step=it,trust=trust,success=bool(ans.success),message=ans.message,
                             phase_addresses=addresses,rows=int(len(rhs)),before=before,trials=[])
                    st['steps'].append(rec);save()
                    if not ans.success:continue
                    dc,dz=np.split(ans.x[:-1]*scales,[shape.size]);rec['model_epigraph']=float(ans.x[-1])
                    rec['direction']=checkpoint('joint-direction-'+str(it),dc,dz);save()
                    if it==0:
                        rec['fixed_two_label_derivative']=pair_audit(prob,c,z,addresses[0],dc,dz,
                            rows[-len(addresses)]@np.r_[dc,dz]/w)
                        save()
                cand=[]
                for f in opt['fractions']:
                    cc,zz=c+f*dc,z+f*dz;chart=labels.global_chart(zz)
                    tr=dict(fraction=f,chart=chart);rec['trials'].append(tr)
                    if chart['acceptance_lower']<opt['det_min']:continue
                    v=prob.summary(cc,zz);tr['five']=v
                    if v['geometry']>0 or v['metric']>g['metric']+opt['metric_trade']:continue
                    h=prob.level(cc,zz,grid)[0];score=merit(v,h)
                    tr.update(levels=h,merit=score)
                    if score<before-1e-8:cand.append((score,f,cc,zz))
                    save()
                if cand:
                    _,rec['selected_fraction'],c,z=min(cand,key=lambda e:e[0])
                else:rec['selected_fraction']=0
                rec['frozen_state']=checkpoint('accepted-'+str(it),c,z);save()
            st['final_definition']=checkpoint('final-definition',c,z);save()
            off=opt['held_rings'];m=opt['held_angles']
            rv=np.unique(np.r_[0.,(np.arange(off)+.73)*T/off,np.linspace(.06,.20,11),
                      T*(1-1.27e-4),np.array(parent['hot_radii'])+.000317])
            finalgrid=LevelGrid(family,orig,spec,cert,old_space,labels,rv,(np.arange(m)+.231)*2*np.pi/m)
            final,values=prob.level(c,z,finalgrid)
            r,phi,Y,ref,M=values
            protection=r<family.S.opt['t0']-2e-6
            origJ=finalgrid.cached[2]
            st['final']=dict(five=prob.summary(c,z),held=final,global_chart=labels.global_chart(z),
                sampled_protected_waist_sixjet_change=float(abs(Y[:,protection]-origJ[:,protection]).max()),
                sampled_cylinder_sixjet_change=float(abs(Y[:,r>=family.S.right]-origJ[:,r>=family.S.right]).max()),
                field=base.old.record(out/(tag+'-independent-actual-levels.npz'),new_radial=r,new_angle=phi,
                    old_radial=finalgrid.cached[0],old_angle=finalgrid.cached[1],physical_six_jets=Y,
                    frozen_reference=ref,first_form=M))
            save()
        rep['status']='complete';save();print('JOINT_MATERIAL_POSITION_RETURN',json.dumps(rep),flush=True)
    except Exception as ex:
        rep.update(status='partial',error=repr(ex),traceback=traceback.format_exc());save();raise


if __name__=='__main__':
    main()
