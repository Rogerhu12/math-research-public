"""Read the paid ring-50 surface, then change its reciprocal radius on the original registered metric."""
import argparse,hashlib,json,time,traceback
import r938_prescribe_a_new_physical_height_speed_on_each_wide_material_meridian_and_invert_the_actual_complete_world as clock
import r938_release_the_excluded_material_height_and_azimuth_by_one_ordered_three_component_wide_deformation as move
import r938_control_both_material_stretches_of_an_affine_wide_radius_under_spatial_bending_and_contact_constraints as cone
import r938_bound_the_full_ambient_hessian_on_cross_height_chords_of_the_registered_wide_annulus as level
from pathlib import Path
import numpy as np
from flint import ctx
import r938_change_the_full_horizontal_curvature_numerator_and_the_two_true_spatial_bends_of_the_same_ring_fifty_wide_annulus as polar
avg=polar.paid
P=avg.parent;old=P.old;build=P.build;G=P.G

def main():
    ap=argparse.ArgumentParser()
    for k in ('config','input','out'):ap.add_argument('--'+k,type=Path,required=True)
    a=ap.parse_args();cfg=json.loads(a.config.read_bytes());o=cfg['operator'];out=a.out;out.mkdir(exist_ok=True);ctx.prec=108
    start=time.perf_counter_ns();rec=dict(status='identifying the existing actual world and its metric',steps=[],final=[],old_heading_screens=0,old_metric_LPs=0)
    def save():
        rec['inner_ns']=time.perf_counter_ns()-start;old.old.geom.write_json(out/'summary.json',rec)
    def load(slot,key):
        pin=cfg[slot][key];p=a.input/slot/pin['name'];b=p.read_bytes()
        if len(b)!=pin['bytes'] or hashlib.sha256(b).hexdigest()!=pin['sha256']:raise ValueError('The archived '+slot+'/'+key+' changed')
        if p.suffix=='.json':return json.loads(b)
        with np.load(p,allow_pickle=False) as z:return {k:z[k] for k in z.files}
    def file(name,**data):
        p=out/name;np.savez_compressed(p,**data);b=p.read_bytes();return dict(name=name,bytes=len(b),sha256=hashlib.sha256(b).hexdigest())
    save()
    try:
        pre=load('native','samples');de=load('native','definition');before=load('turn','field')
        sr=load('turn','summary');v=load('turn','controls');sel=sr['selected']
        measured=load('changed','field');saved=load('changed','controls');prior=load('changed','summary')
        if (prior['status']!='complete' or len(prior['steps'])!=6 or not np.array_equal(saved['c'],measured['c']) or
            not np.array_equal(saved['metric'],v['metric'])):raise ValueError('The measured transverse body changed')
        j=int(v['cut']);cap=list(map(float,v['cap']));S,H,cut,h,axis,L=cap;cap[4]=int(axis)
        knots=v['knots'];state=v['metric'];recipe=list(v['recipe'])
        if (j!=sel['ring'] or cap[:-1]!=sel['cap'] or not np.array_equal(v['cap'],before['cap']) or
            not np.array_equal(before['metric'],state) or recipe!=sel['recipe'] or
            not np.array_equal(pre['t'],de['t'])):raise ValueError('The paid turning parameters disagree')
        lo,hi=map(float,knots[[0,-1]])
        src,_=build.trace_table(pre,L,j,lo);p=G.Port(src,lo);q=G.Port(None,hi,cap)
        n,B,margin,lim,smooth,center,extra=recipe
        w=P.turn.Sections(p,q,int(n),B,margin,lim,smooth,center,o['order'],extra)
        paid=cfg['recovered_identity']
        if (paid['parent_sha256']!=cfg['turn']['field']['sha256'] or paid['six']!=[0.0]*6 or
            paid['failed_run']!=47403944069):raise ValueError('The saved six-derivative identity receipt changed')
        rec['old_physical_six']=paid['six'];rec['recovered_run']=paid['failed_run']
        edges=build.Edges(de['controls'],build.Fraction(float(pre['t'][j]))-build.Fraction(float(L))*build.Fraction(float(lo)),L,S,cut)
        prof=build.Profiles(edges,knots,o['metric_K']);cert=prof.certify(state)
        if not cert['passed']:raise ValueError('The saved target metric failed its radial certificate')
        jj=pre['jets'][:j+1,:,::o['hard_stride']];F=np.moveaxis(jj,1,0).reshape(6,-1,3)
        N,_,_,k0,_=P.diam.fit.W.geometry(F);k0=max(float(abs(k0).max()),1/(S*h*np.cos((cut+L*lo/S)/h)))
        z=F[0,:jj.shape[2]].copy();z[:,2]=0
        tt,uu=np.meshgrid(np.linspace(0,cut+(1-hi)*L/S,o['hard_rings']),np.arange(o['hard_angles'])*2*np.pi/o['hard_angles'],indexing='ij')
        xp,npole=old.old.actual_disk(S,H,h,axis,tt,uu)
        hard=(np.vstack((F[0],z,xp.reshape(-1,3))),np.vstack((N,N[:len(z)],npole.reshape(-1,3))))
        latest=load('numerator','controls');nf=load('numerator','field');ns=load('numerator','summary')
        if (ns['status']!='complete' or len(ns['steps'])!=7 or len(latest['c'])!=117 or not np.array_equal(latest['c'],nf['c'])
            or not np.array_equal(latest['metric'],state) or not np.array_equal(nf['parent_c'],saved['c'])):
            raise ValueError('The selected 117-control field changed')
        original=avg.Average(w,o);num=polar.Adjustment(original,saved['c'],o);fit=level.LevelSurface(num,latest['c'],o)
        hess=load('hessian','controls');baseworld=load('hessian','field');base_summary=load('hessian','summary')
        if (base_summary['status']!='complete' or len(base_summary['steps'])!=5 or len(hess['c'])!=101
            or not np.array_equal(hess['c'],baseworld['c']) or not np.array_equal(baseworld['parent_c'],latest['c'])
            or not np.array_equal(hess['metric'],state) or not np.array_equal(hess['cap'],latest['cap'])):
            raise ValueError('The last actual cross-height annulus changed')
        fit=cone.Radius(fit,hess['c'],o)
        sv=load('stretch','controls');sm=load('stretch','summary');lastworld=load('stretch','field');proof=load('height','summary')
        if (sm['status']!='complete' or len(sm['steps'])!=5 or proof['status']!='complete'
            or proof['result']['witness']['lower_hundredths']<142 or proof['reference_sha256']!=cfg['stretch']['controls']['sha256']
            or not np.array_equal(sv['metric'],state) or not np.array_equal(sv['c'],lastworld['c'])
            or not np.array_equal(lastworld['parent_c'],hess['c'])):raise ValueError('The previous shape or height proof changed')
        fit=move.Deformation(fit,sv['c'],o);rec['excluded_material_height_witness']=proof['result']['witness']
        c=np.zeros(fit.size);measured=lastworld;rec['old_shape_directions_repeated']=0;rec['old_amplitudes_repeated']=0
        this=load('released','controls');rr=load('released','summary');held=[load('released','field0'),load('released','field')]
        if (rr['status']!='complete' or len(rr['steps'])!=6 or not np.array_equal(this['metric'],state)
            or not all(np.array_equal(this['c'],qf['c']) and np.array_equal(qf['parent_c'],sv['c']) for qf in held)):
            raise ValueError('The released three-component field changed')
        c=this['c'];fit.certificate(c);rec.update(status='selecting the two actual material boundary speeds',
                                   old_optimization_directions=0,old_amplitude_trials=0,registrations=[],final=[])
        save()
        travel=clock.Travel(prof,state,o['travel_order']);fine=clock.Travel(prof,state,2*o['travel_order'])
        if abs(travel.prefix[-1]-fine.prefix[-1])>1e-10:raise ValueError('Independent radial arclength integration failed convergence')
        rec['reference_arclength']=[float(travel.prefix[-1]),float(fine.prefix[-1])]
        def measurement(ts,us,reg,widths):
            labels=clock.Labels(fit,c,reg,us);surface=[];maps=[];errors=[];minsource=[];minspeed=[];cent=[];mjac=[]
            for x in ts:
                t=np.full_like(us,x);tau,want,info=labels.register(t,widths,o['open_label_fraction'])
                src=labels.source(tau[0],us,c);u0=np.zeros_like(tau);u0[0]=us;u0[2]=1
                F=P.pull(src,tau,u0);surface.append(F);maps.append(tau)
                errors.append(np.max(abs(F[:,:,2]-want),axis=1))
                minsource.append(info['minimum_source_speed']);minspeed.append(info['minimum_target_speed'])
                mjac.append(info['minimum_radial_jacobian']);cent.append(info['central_speed_range'])
            F=np.stack(surface,axis=1);maps=np.stack(maps,axis=1)
            al,pv=prof.read(ts,state);zsq=al[:,None]*F[1,:,:,2]**2+(F[2,:,:,2]/pv[:,None])**2
            i,j=np.unravel_index(zsq.argmax(),zsq.shape)
            metrics=P.metric(F,ts,prof,state);errs=np.max(errors,axis=0)
            if errs[0]>3e-9 or max(errs[1:3])>1e-7 or max(errs[3:])>1e-4:
                raise ValueError('Prescribed height and true composed position disagree: '+str(errs))
            detail=dict(material=metrics,maximum_height_speed_squared=float(zsq[i,j]),at=[float(ts[i]),float(us[j])],
                        six_height_errors=errs.tolist(),radial_jacobian=float(min(mjac)),minimum_source_speed=float(min(minsource)),
                        minimum_target_speed=float(min(minspeed)),minimum_source_all_radii_at_test_angles=labels.source_order(),
                        central_speed_range=[float(np.min(cent)),float(np.max(cent))],widths=list(widths))
            if min(minspeed)<=0 or min(mjac)<=0:raise ValueError('A tested material radial label reverses')
            return detail,F,maps
        n0,n1=o['height_label_mesh'];ts=lo+(hi-lo)*(1-np.cos(np.linspace(0,np.pi,n0)))/2
        us=2*np.pi*(np.arange(n1)+.193)/n1
        selected=None
        for widths in o['height_widths']:
            try:
                info,_,_=measurement(ts,us,travel,widths);metric=info['material']
                score=metric['relative']+.35*metric['rms']+.5*max(0,info['maximum_height_speed_squared']-1)
                rec['registrations'].append(dict(valid=True,score=score,**info))
                if selected is None or score<selected[0]:selected=(score,widths)
            except (ArithmeticError,ValueError) as ex:rec['registrations'].append(dict(valid=False,widths=widths,error=repr(ex)))
            save()
        if selected is None:
            rec.update(status='complete',selected=None,scope='All tested new material height registrations failed their guards.');save();return
        rec['selected']=selected[1]
        for i,body in enumerate(held):
            ts=body['t'];us=body['u'];detail,F,maps=measurement(ts,us,fine,selected[1])
            # The open material gate is zero near both edges. Recheck both edges against the saved physical map.
            detail.update(original_world_file=rr['final'][i]['file'],physical=rr['final'][i]['physical'],
                old_material=rr['final'][i]['material'],first_six=np.max(abs(F[:,0]-body['material'][:,0]),axis=(1,2)).tolist(),
                last_six=np.max(abs(F[:,-1]-body['material'][:,-1]),axis=(1,2)).tolist(),
                file=file('physical-wide-body-with-prescribed-material-height-%d.npz'%i,physical=body['physical'],x=body['x'],
                          phi=body['phi'],material=F,t=ts,u=us,radial_map=maps,metric=state,c=c,cap=cap,recipe=recipe,ring=j,
                          height_widths=selected[1],label_lock=o['open_label_fraction']))
            rec['final'].append(detail);save();w.clear()
        rec.update(status='complete',scope='The physical image, principal curvatures and contacts are the identified saved fields. Only the material coordinate changes. The two independent layouts re-evaluate all six material derivatives on the original physical field. The final source-order bound covers the whole radial interval at the stated angles; no continuous all-angle spectral or metric certificate is inferred.');save()
    except BaseException as ex:rec.update(status='partial',error=repr(ex),trace=traceback.format_exc());save();raise
if __name__=='__main__':main()
