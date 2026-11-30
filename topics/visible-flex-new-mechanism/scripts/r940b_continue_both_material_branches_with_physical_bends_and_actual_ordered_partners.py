"""Continue the two actual B11 descendants on their own fixed metrics with a global bend and spatial correction."""
import argparse
import json
from pathlib import Path
import numpy as np
from scipy import sparse
from r940b_the_eleven_update_source_and_spatio_temporal_cartesian_fields_on_the_full_sphere import (
    Fields,Samples,actual,ID,MATERIAL)
from r940b_true_phase_material_correspondence_and_rolling_on_the_B11_sphere import read,phase_indices,spectra
from r940b_true_phase_dependent_material_alignment_and_metric_spatial_directions import Model
from r940b_whole_sphere_unit_speed_bends_and_phase_dependent_cartesian_recovery import (
    Parent,Bent,axis_frame,signed_bend)
from r940_material_labeled_rigid_alignment_for_closed_shell_positions import registration
from r940_three_gram_components_and_true_all_phase_reach_on_the_large_rounded_shell import measured,SCIENCE,listify

BASE='r940b-eleven-source-two-distinct-materials-and-spatial-time-fields.npz'


def compact(r):
    return {k:v for k,v in r.items() if k not in ('alignment','phases')}


def pairs_from(obs):
    p=[]
    for z in obs['phases']:
        best=max(z['ordered_pairs'],key=lambda v:v['defect'])
        for a in z['ordered_pairs']:
            if a['defect']>1.e-8 or a is best:
                p.append(dict(turn=z['turn'],**a))
    return p


def extrema(obs):
    return dict(eta=max(obs['phases'],key=lambda q:q['eta'])['metric_point'],
                worst_pair=max(pairs_from(obs),key=lambda q:q['defect']),
                sampled_phase_maximum_of_finite_alignment_upper=max(
                    (q['finite_rigid_upper'] for q in obs['phases'] if 'finite_rigid_upper' in q),default=None))


@measured('R940B_remeasure_prior_104_angle_ordered_labels_on_the_actual_space_time_trial')
def carried(grid,pairs,fields,rate):
    g=grid;out=[];v=g.parts(fields)
    for rec in pairs:
        j,n=rec['turn']
        if n!=g.angles:raise RuntimeError('prior ordered partner uses another angular rule')
        i,l=rec['source'],rec['target'];ix=np.array([i,l],int)
        for prev,k in zip(['source_label','target_label'],ix,strict=True):
            nm,t,p=rec[prev]
            if str(g.names[k])!=nm or not np.array_equal(g.material[k],[t,p]):
                raise RuntimeError('prior physical partner changed its material labels')
        Y=g.world(g.value(v,ix,j,False),ix,j)
        N=g.orientation[i]*np.cross(Y[0,1],Y[0,2]);N/=np.linalg.norm(N)
        d=Y[1,0]-Y[0,0];s=rec['sign']
        out.append({**rec,'previous_defect':rec['defect'],'defect':float(2*s*rate*(N@d)-d@d)})
    return out


def strength(x):
    return x['eta']+4.*max(0.,.30-x['material_ratio'])+2.0*max(0.,x['curvature_ratio']-.985)+8.*max(0.,x['ball_defect'])


def keep(a,b):
    if not np.isfinite([b[k] for k in ('eta','material_ratio','curvature_ratio','ball_defect')]).all():return False
    if b['curvature_ratio']>max(1.,a['curvature_ratio']+.0001):return False
    if b['ball_defect']>max(3e-8,a['ball_defect']+1e-10):return False
    if a['ball_defect']>3e-8 and b['ball_defect']>=a['ball_defect']-min(1e-7,.01*a['ball_defect']):return False
    return strength(b)<strength(a)-1e-5


@measured('R940B_both_component_material_and_complete_metric_broad_bend_offers')
def screen(par,setup,co,new,D):
    g=par.g;ix=np.arange(0,g.n,max(1,g.n//580));scores=[];P0=par.local(0)[:,0];ix0=np.arange(g.n)
    for angle in (0.,np.pi/2):
        for phase in ('half','sine'):
            for rate in (-.46,-.29,-.16,-.075,-.025,.025,.075,.16,.29,.46):
                w=Bent(par,setup,rate,angle,phase);parts=w.parts(co);em=0.;km=0.;dl=0.
                try:
                    for j in phase_indices(w,8):
                        y=w.value(parts,ix,j,new);E,K,_,_,_=spectra(y,w.target(ix,j,new))
                        em=max(em,float(np.max(abs(E))));km=max(km,float(.1*D*np.max(abs(K))))
                        if j:
                            X=w.world(y[:,0],ix,j);fixed=w.shift(ix,j)
                            dl=max(dl,registration(P0[fixed],X,9)['lower']/D)
                    scores.append(dict(rate=rate,angle=angle,phase=phase,eta=em,ktau=km,ratio=dl))
                except (ValueError,ArithmeticError,np.linalg.LinAlgError) as exc:
                    scores.append(dict(rate=rate,angle=angle,phase=phase,error=str(exc)))
    return scores


def offers(scores):
    good=[s for s in scores if 'eta' in s]
    allids=[]
    # Include a genuine large-amplitude finite shape as well as metric/curvature tradeoffs.
    for objective in (lambda z:z['eta']+4*max(0.,.30-z['ratio'])+4*max(0.,z['ktau']-.98),
                      lambda z:-z['ratio']+2*max(0.,z['ktau']-1)+.12*z['eta'],
                      lambda z:z['eta']+7*max(0.,z['ktau']-.98)-.4*z['ratio']):
        selected=sorted(good,key=objective)
        if selected and selected[0] not in allids:allids.append(selected[0])
    return [dict(rate=0.,angle=0.,phase='half')]+allids


@measured('R940B_actual_both_signed_fine_partner_rows_and_complete_spatial_model')
def field_model(grid,co,new,initial,precise,pairs,tau):
    model=Model(grid,co,new,initial)
    aux=Model.__new__(Model);aux.d=precise;aux.co=co;aux.parts=precise.parts(co)
    aux.new=new;aux.D=10*tau;aux.dD=sparse.csr_matrix((1,co.size))
    # Retain both old source/target labels even when their new nearest partners change.
    # Use the stable signed defect derivative, including arbitrarily short nonzero chords.
    for q in pairs:
        j=q['turn'][0];i,l=q['source'],q['target'];ix=np.array([i,l]);s=q['sign']
        Z=precise.world(precise.value(aux.parts,ix,j,new),ix,j)
        n=precise.orientation[i]*np.cross(Z[0,1],Z[0,2]);n/=np.linalg.norm(n)
        x=Z[1,0]-Z[0,0]
        if np.linalg.norm(x)==0:continue
        defect=2*s*tau*n@x-x@x
        if defect<-.01:continue
        e=(2*s*tau*n-2*x)[None]
        row=aux.position(ix[1:],j,e)-aux.position(ix[:1],j,e)+2*s*tau*aux.normal(i,j,x)
        model.ball.append(row);model.br.append(min(0.,-.00015-defect))
    return model


@measured('R940B_large_amplitude_and_three_Gram_spatial_recovery_solve')
def direction(model,args):
    return model.directions(*args)


def main(donor,continuation,out):
    out.mkdir(parents=True,exist_ok=True);arr={};st=dict(source_run=46494160368,complete=False,branches={})
    def save():
        st['exclusive_scientific_ns']=sum(z['exclusive_ns'] for z in SCIENCE.values());st['science']=SCIENCE
        f=out/'summary.partial';f.write_text(json.dumps(st,default=listify,allow_nan=False,separators=(',',':'))+'\n');f.replace(out/'summary.json')
        f=out/'states.part.npz';np.savez_compressed(f,**arr);f.replace(out/'unit-speed-bends-and-spatial-fields.npz')
    try:
        states=next(continuation.rglob(BASE));prior=json.loads(states.with_name('summary.json').read_text())
        if not prior['complete'] or prior['once_frozen_material']!=ID or prior['prior_material']!=MATERIAL:raise ValueError('wrong previous fixed metrics')
        w,_=actual(donor);basis=Fields()
        grids=[Samples(w,basis,n,k,o) for n,k,o in ((22,40,.367),(59,104,.681))]
        for name,new in (('once_frozen_F0',True),('original_B',False)):
            r=prior['branches'][name];base=np.load(states)[name+'_coefficients']
            old=r['held_out'];bad=pairs_from(old);start=compact(old);D=old['diameter']
            par=[Parent(g,base,new) for g in grids];P0=par[1].local(0)[:,0];pair=old['diameter_pair']
            setup=lambda azimuth:axis_frame(P0,pair,azimuth)
            co=np.zeros((3*basis.count,3))
            branch=dict(target=ID if new else MATERIAL,prior_updates=r['updates'],initial=start,
                        prior_geometry=extrema(old),prior_ordered_pairs=bad,proposals=[],updates=[])
            st['branches'][name]=branch;save()
            sc=screen(par[0],setup,co,new,D);branch['broad_trials']=sc
            best=None
            for mode in offers(sc):
                args=(setup,mode['rate'],mode['angle'],mode['phase'])
                work,fine=[Bent(p,*args) for p in par]
                rec=dict(bend=mode,trials=[]);branch['proposals'].append(rec)
                try:
                    tr=read(work,co,new,8,peak_data=True)
                    rec['bend_six_check']=signed_bend(work)
                    if max(min(z[1]+z[2] for z in zz) for zz in rec['bend_six_check'])>2e-4:
                        rec['stop']='unresolved bend six-jet directional check';continue
                    M=field_model(work,co,new,tr,fine,bad,.1*D)
                    chk=M.signed();rec['signed_fields']=chk
                    if max(chk.values())>.001 or not np.isfinite(list(chk.values())).all():
                        rec['stop']='unresolved spatial derivative';continue
                    candidates=[(co,-1,0.)] if mode['rate'] else []
                    for ix,(pk,cv,am,sm,da) in enumerate([(3,1.6,2.,.011,.0016),(6,2.4,6.,.012,.002),(4,.8,11.,.018,.0025)]):
                        delta,info=direction(M,(pk,cv,am,sm,da));rec.setdefault('model',[]).append(info)
                        for step in (.004,.012,.035,.09,.23,.55):
                            candidates.append((co+step*delta,ix,step))
                    shortlist=[]
                    for trial,ii,step in candidates:
                        q=read(work,trial,new,8)
                        cp=carried(fine,bad,trial,.1*D)
                        mx=max(x['defect'] for x in cp)
                        rec['trials'].append(dict(system=ii,step=step,coarse=compact(q),carried_max=mx))
                        # Dense-grid defects must be repaired on their actual labels.
                        if q['curvature_ratio']<=max(1.012,start['curvature_ratio']+.012) and mx<=max(start['ball_defect'],3e-8):
                            shortlist.append((strength(q)+8*max(0.,mx),len(rec['trials'])-1,trial))
                    for _,nn,trial in sorted(shortlist,key=lambda v:v[0])[:3]:
                        q=read(fine,trial,new,26);rec['trials'][nn]['fine']=compact(q)
                        rec['trials'][nn]['fine_extrema']=extrema(q)
                        if keep(start,q) and (best is None or strength(q)<best[0]):
                            best=(strength(q),mode,trial.copy(),q)
                except (ValueError,ArithmeticError,np.linalg.LinAlgError) as exc:
                    rec['stop']=type(exc).__name__+': '+str(exc)
                finally:save()
            if best is None:
                branch['stop']='no new global physical bend and correction passed the finer signed-ball and metric-amplitude comparisons'
                branch['last']=start
            else:
                _,mode,trial,q=best
                branch['updates'].append(dict(bend=mode,spatial=True,pure_map=False,phase_zero_fixed=True,
                                              diameter_axis=list(pair),axis_endpoints=P0[np.asarray(pair)]))
                branch['last']=compact(q);branch['phases']=q['phases'];branch['alignment']=q['alignment']
                branch['extrema']=extrema(q)
                arr[name+'_cartesian_time_correction']=trial
            save()
        st['complete']=True
    except Exception as exc:st['error']=type(exc).__name__+': '+str(exc);raise
    finally:
        save()
        print(json.dumps({**{k:st.get(k) for k in ('complete','error','exclusive_scientific_ns')},'branches':{
            n:{k:q.get(k) for k in ('updates','last','prior_geometry','extrema','stop')} for n,q in st['branches'].items()}},
            default=listify,allow_nan=False,separators=(',',':')),flush=True)


if __name__=='__main__':
    p=argparse.ArgumentParser();p.add_argument('source',type=Path);p.add_argument('continuation',type=Path);p.add_argument('out',type=Path)
    a=p.parse_args();main(a.source,a.continuation,a.out)
