"""Resume one saved regular polar disk and test bounded hard-trace transport with convex shape corrections."""
import json,sys,time,traceback
from pathlib import Path
import numpy as np
import r938_register_the_actual_single_shoulder_input_and_compute_the_complete_free_polar_disk as paid
import r938_transport_the_three_true_shoulder_scalar_traces_with_a_bounded_hessian_on_the_frozen_polar_disk as wave
d=paid.d
TAU=d.TAU

def main():
    cfg=json.loads(Path(sys.argv[1]).read_text());tmp,out=map(Path,sys.argv[2:4]);out.mkdir(exist_ok=True)
    start=time.perf_counter_ns();doc=dict(status='entered',old_poisson=0,old_disk_lp=0,old_amplitudes=0,
        new_convex_lp=0,new_amplitudes=0,new_acceptances=0,transports=[],history=[])
    plain=d.old.spatial.plain
    def save():
        doc['inner_ns']=time.perf_counter_ns()-start;p=out/'summary.tmp'
        p.write_text(json.dumps(plain(doc),allow_nan=False)+'\n');p.replace(out/'summary.json')
    def report(tag,ob):print(tag,json.dumps(plain(ob),allow_nan=False),flush=True)
    try:
        save();paths={k:tmp/v['name'] for k,v in cfg['input_objects'].items()}
        for key,p in paths.items():
            if paid.info(p)!=cfg['input_objects'][key]:raise ValueError('Changed source '+key)
        with np.load(paths['native'],allow_pickle=False) as z:cloud=(z['X'][::72],z['N'][::72]);P0=float(z['P'])
        with np.load(paths['state'],allow_pickle=False) as z:ruling=paid.NativeRuling.restore(z)
        with np.load(paths['selected'],allow_pickle=False) as z:
            F=d.Disk(ruling,cfg['disk'],z);c=z['parameters'].copy();R=float(z['R'])
            if not np.array_equal(z['k'],F.coeff(c)) or abs(F.clock(c,[0])[0]-R)>2e-12:raise ValueError('Changed frozen radius')
        if abs(P0-ruling.p0-ruling.v*F.d)>1e-12:raise ValueError('The original shoulder has moved')
        o=cfg['new_trial'];doc['frozen_clock']=paid.exact_clock(F,c);doc['frozen_pole']=F.pole(c)
        doc['source_hessian']=[]
        for x,u in o['previous_witnesses']:
            g=wave.OriginalSamples(F,np.array([x]),np.array([u]));part=wave.legacy_parts(g,c)
            doc['source_hessian'].append(dict(x=x,u=u,columns=['f_ss','f_su','f_uu','cov_ee','cov_es','cov_ss'],
                components={k:(v.reshape(-1).tolist() if isinstance(v,np.ndarray) else v) for k,v in part.items()}))
        report('POLAR_WAVE_SOURCE',doc['source_hessian']);save()
        spectrum=wave.archive_spectrum(F,o['source_angles']);p=out/'native-scalar-three-primary-spectra.npz'
        np.savez_compressed(p,rim=spectrum,n=o['source_angles'],origin=F.O,distance=F.d+F.collar);doc['spectrum']=paid.info(p)
        ucheck=TAU*(np.arange(239)+.371)/239
        real=d.scalar_rim(F.true(F.collar,ucheck),F.O)
        doc['residual_spectral_differences']=[]
        for j in range(3):
            approx=wave.matrix_samples(spectrum*(1j*np.arange(spectrum.shape[-1]))**j,ucheck)
            doc['residual_spectral_differences'].append(np.max(abs(approx-real[:,j]),axis=1))
        def points(r,peaks):
            n,m,h=r;x=d.radial_grid(np.r_[np.sqrt(np.unique(F.knots)),(np.arange(n)+h)/n,
                1-np.geomspace(.00008,.14,23),o['radial_knots']])
            u=TAU*(np.arange(m)+h)/m
            if peaks:
                x=np.unique(np.r_[x,[v[0] for v in o['previous_witnesses']]])
                # Keep the large evenly spaced grid for Fourier folding. The original witnesses are also read at their exact labels separately.
            return x,u,F.true(F.collar,u)
        workpoints=[points(r,True) for r in o['work']]
        for x,u in o['previous_witnesses']:
            xx=np.unique(np.clip(x+np.array([-.0021,-.00037,0.,.00037,.0021]),0,1))
            uu=(u+np.array([-.016,-.0047,0.,.0047,.016]))%TAU;workpoints.append((xx,uu,F.true(F.collar,uu)))
        def setup(choice):
            opt=dict(o);opt.update(choice);F.transport=wave.Extension(F,c,spectrum,opt)
            return [wave.TransportSamples(F,*p) for p in workpoints]
        def read(gs):return [wave.read(g,c) for g in gs]
        def merit(rows):return sum(max(0.,max(row[k] for row in rows)) for k in ['upper_cone','lower_cone'])
        chosen=None;best=np.inf
        for i,choice in enumerate(o['choices']):
            gs=setup(choice);rows=read(gs);val=merit(rows)
            rec=dict(index=i,choice=choice,merit=val,fields=rows);doc['transports'].append(rec)
            report('POLAR_WAVE_TRANSPORT',rec);save()
            if val<best:best=val;chosen=i
        gs=setup(o['choices'][chosen]);mod=F.transport;doc['chosen']=chosen
        def state(name):
            p=out/name
            np.savez_compressed(p,parameters=c,controls=mod.control,rim_spectrum=F.spec,
                transported_spectrum=mod.spectrum,radius=R,k=F.coeff(c),origin=F.O,
                layout=json.dumps(mod.config),source_sha256=cfg['input_objects']['selected']['sha256'])
            return paid.info(p)
        def checkpoint(mod):return mod.control.copy()
        doc['initial']=state('initial-bounded-wave-polar-disk.npz');save()
        for i in range(o['iterations']):
            dz,info=wave.direction(gs,c,o['step_trust']);doc['new_convex_lp']+=1
            rec=dict(index=i,linear=info,base=best,trials=[]);doc['history'].append(rec);save()
            if dz is None:break
            old=checkpoint(mod);name=out/('bounded-convex-direction-%02d.npz'%i)
            np.savez_compressed(name,base=old,delta=dz);rec['direction']=paid.info(name);picked=None
            for rate in o['rates']:
                mod.control=old+rate*dz;rows=read(gs);val=merit(rows);doc['new_amplitudes']+=1
                rec['trials'].append(dict(rate=rate,merit=val,upper=max(z['upper_cone'] for z in rows),lower=max(z['lower_cone'] for z in rows)))
                if val<best-o['gain']:best=val;picked=(rate,mod.control.copy(),rows)
            if picked is None:
                mod.control=old;rec['accepted']=False
            else:
                rec['rate'],mod.control,rec['fields']=picked;rec['accepted']=True;doc['new_acceptances']+=1
                rec['state']=state('bounded-convex-polar-disk-%02d.npz'%i)
            report('POLAR_WAVE_STEP',{k:v for k,v in rec.items() if k!='fields'});save()
            if picked is None:break
        doc['selected']=state('selected-bounded-wave-polar-disk.npz');doc['held']=[]
        for r in o['held']:
            g=wave.TransportSamples(F,*points(r,False));doc['held'].append(wave.read(g,c))
        report('POLAR_WAVE_HELD',dict(held=doc['held'],selected=doc['selected'],spectral=doc['residual_spectral_differences']));save()
        # Same native open collar and polar frame. The scalar and all physical columns now come from this selected extension.
        previous=d.Samples;d.Samples=wave.TransportSamples
        try:
            doc['world']=[]
            for index,r in enumerate(o['world']):
                rec,fields=paid.dev.measure(F,c,*r,cloud);p=out/('complete-bounded-wave-world-%02d.npz'%index)
                np.savez_compressed(p,**fields);rec['field']=paid.info(p);doc['world'].append(rec)
                report('POLAR_WAVE_WORLD',rec);save()
        finally:d.Samples=previous
        doc.update(status='complete',scope='One frozen positive disk metric and regular polar Hessian. The classical dyadic native shoulder is read at its original labels, with a separately measured Fourier transfer and an exact residual in the scalar collar. Both nonlinear cone residuals are finite witness-grid tests. The full reflected world still requires actual physical metric, curvature, signed support and ordered-ball tests.');save()
    except BaseException as exc:
        doc.update(status='partial',error=repr(exc),traceback=traceback.format_exc());save();raise
    finally:report('POLAR_WAVE_FINAL',{k:doc[k] for k in ['status','new_convex_lp','new_amplitudes','new_acceptances','selected','inner_ns'] if k in doc})
if __name__=='__main__':main()
