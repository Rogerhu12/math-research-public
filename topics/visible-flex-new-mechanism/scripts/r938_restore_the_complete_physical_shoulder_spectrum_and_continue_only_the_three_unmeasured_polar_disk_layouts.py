"""Resume the resolved physical-frequency disk after the first complete layout was already archived."""
import json
import sys
import time
import traceback
from pathlib import Path
import numpy as np
import r938_measure_the_physical_frequency_continuation_and_attribute_the_previous_whole_disk_curvature_peak_to_its_true_rim_components as initial

modal=initial.modal
parent=initial.parent
former=initial.former
sp=initial.sp
measure=initial.measure
hard_cloud=initial.hard_cloud
axes=initial.axes
quarter_orbits=initial.quarter_orbits


def main():
    cfg=json.loads(Path(sys.argv[1]).read_text());tmp,out=map(Path,sys.argv[2:4]);out.mkdir(exist_ok=True)
    o=cfg['operator'];start=time.perf_counter_ns();doc=dict(status='entered',worlds=[],old_world_evaluations=0,previous_radial_constructions=0,previous_8192_point_transforms=0,previous_world_layouts_remeasured=0)
    def save():
        doc['inner_ns']=time.perf_counter_ns()-start;p=out/'summary.tmp'
        p.write_text(json.dumps(sp.plain(doc),allow_nan=False)+'\n');p.replace(out/'summary.json')
    def emit(k,d):print(k,json.dumps(sp.plain(d),allow_nan=False),flush=True)
    def read(key):
        item=cfg['input_objects'][key];p=tmp/item['name']
        check=sp.info(p)
        if 'from_receipt' in item:
            old=json.loads((tmp/cfg['input_objects']['partial']['name']).read_bytes())
            for member in item['from_receipt']:old=old[member]
            if check!=old:raise ValueError('Archived file differs from its directed checkpoint '+key)
        elif check['sha256']!=item['sha256'] or ('bytes' in item and check['bytes']!=item['bytes']):raise ValueError('Changed input '+key)
        if p.suffix=='.json':return json.loads(p.read_bytes())
        with np.load(p,allow_pickle=False) as z:return {k:z[k].copy() for k in z.files}
    def arch(name,**args):
        p=out/name;np.savez_compressed(p,**args);return sp.info(p)
    try:
        save()
        raw=read('root');held=read('held');proof=read('proof');canon=read('canonical');previous=read('partial')
        if previous['status']!='partial' or len(previous['worlds'])!=1 or len(previous['worlds'][0]['layouts'])!=1:raise ValueError('Changed physical checkpoint')
        if 'multiple values' not in previous['error']:raise ValueError(previous['error'])
        doc['former_peak_decomposition']=previous['former_peak_decomposition'];doc['common_spectrum_file']=previous['common_spectrum_file']
        retained=read('paid_grid');del retained
        emit('RECOVERED_PHYSICAL_FREQUENCY_FIRST_LAYOUT',previous['worlds'][0]['layouts'][0]);save()
        mer=parent.Meridians(raw,proof)
        if not np.array_equal(mer.coeff,canon['corrected_turning_density']):raise ValueError('Physical meridians changed')
        radius=modal.RestoredRadius(mer,raw,canon);jm=sp.NativeRuling.restore(read('state'));hard=hard_cloud(jm,read('native'),o)
        seed=read('first_definition');bank=read('spectrum')
        S=None
        for j,d in enumerate(o['designs']):
            if j==0:
                surf=modal.Surface.__new__(modal.Surface);surf.mer=mer;surf.radius=radius;surf.ruling=jm;surf.R=mer.R;surf.H=mer.H
                surf.ell=raw['ell'];surf.angles=mer.angles;surf.B=1/mer.r;surf.mir=np.arange(4)*np.pi/2;surf.axis_side=np.array([0,1,0,1])
                surf.intvel=[lambda s,i=i:mer.values(s)[0][0,:,i] for i in range(2)]
                surf.hard_distance=o['true_seam_distance'];surf.width=float(seed['physical_outer_width']);surf.rate=float(seed['decay'])
                surf.y=seed['log_rho_knots'];surf.dtab=seed['angular_acceleration']
                surf.forces=modal.PchipInterpolator(surf.y,surf.dtab,axis=0,extrapolate=False)
                surf.F=surf.forces.antiderivative(2);surf.F1=surf.F.derivative()
                S=modal.Spectrum.__new__(modal.Spectrum);S.mer=mer;S.radius=radius;S.ruling=jm;S.R=mer.R;S.mir=surf.mir;S.distance=surf.hard_distance
                S.cache={};S.low=surf.low;S.k=bank['k'];S.coeff=bank['coefficients'];S.axis=S.residual(S.mir)[:,:2]
                surf.spec=S;model=surf
                rec=previous['worlds'][0];doc['worlds'].append(rec);save()
            else:
                model=modal.Surface(mer,radius,jm,raw,held,canon,o,d,spectrum=S)
                rec=dict(design=d,layouts=[],mirrors=axes(model,held,d['scale'],d['cap']));doc['worlds'].append(rec);save()
                rec['definition']=arch('individually-propagated-world-definition-'+str(j)+'.npz',log_rho_knots=model.y,angular_acceleration=model.dtab,
                    decay=model.rate,physical_outer_width=model.width,scale=d['scale'],cap=d['cap'],R=mer.R,H=mer.H,r=mer.r,
                    original_spectrum=doc['common_spectrum_file']['sha256'],previous_clock_definition=cfg['input_objects']['canonical']['sha256'])
                emit('FREQUENCY_CONTINUATION_AXES',dict(design=j,mirrors=rec['mirrors'],definition=rec['definition']));save()
            for l,(ns,na,shift) in enumerate(o['layouts']):
                if j==0 and l==0:continue
                s=mer.R*np.unique(np.r_[(np.arange(ns)+shift)/ns,np.geomspace(.000034,.0045,5),1-np.geomspace(6e-6,.17,39),1.,
                         np.array([1.6959320595500875,.9751606652967504,1.6908174130964453])/mer.R])
                s[-1]=mer.R
                ring=(np.arange(na)+shift)*2*np.pi/na
                u=np.unique(np.r_[ring,model.mir,3.7207396492921903,5.7683848610069655,5.717574619297098,
                   np.mod(model.mir[:,None]+np.array([-.019,-.006,-.0019,.0019,.006,.019]),2*np.pi).ravel()])
                p,v,k=radius.evaluate(s);W=model.evaluate(s,u,d['scale'],d['cap']);rep,N,I,shape=measure.summarize(W,p,s,u,mer.H)
                jj=np.searchsorted(u,ring);assert np.array_equal(u[jj],ring)
                marks=quarter_orbits(W[0][:,jj],s,ring);geo=measure.cloud_check(W,N,hard,mer.r,o['ball_radial'],o['ball_angular'],mer.H)
                J=jm.rectangle(o['true_seam_distance'],u)[0];err=[np.max(abs(W[i,-1]-(-1)**a*J[a,b])) for i,(a,b) in enumerate(former.ORD)]
                f=arch('physical-disk-frequency-continuation-'+str(j)+'-'+str(l)+'.npz',rho=s,u=u,P=p,P_rho=v,K=k,six_physical_jets=W,physical_normal=N)
                rec['layouts'].append(dict(index=l,actual=rep,marks=marks,geometry=geo,hard_six_errors=err,object=f))
                save();emit('FREQUENCY_CONTINUATION_WHOLE',dict(design_index=j,**rec['layouts'][-1]))
        doc['status']='complete';save()
    except BaseException as exc:
        doc.update(status='partial',error=repr(exc),traceback=traceback.format_exc());save();raise
    finally:emit('FREQUENCY_CONTINUATION_FINAL',dict(status=doc['status'],inner_ns=doc['inner_ns'],error=doc.get('error')))

if __name__=='__main__':main()
