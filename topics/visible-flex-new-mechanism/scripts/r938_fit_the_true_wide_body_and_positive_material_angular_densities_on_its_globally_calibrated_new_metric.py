"""Read the two saved actual wide annuli, then vary physical position and a common positive angular marking."""
import argparse,hashlib,json,time,traceback
from pathlib import Path
from fractions import Fraction as Q
import numpy as np
from flint import ctx
import r938_couple_positive_angular_material_densities_and_true_horizontal_and_vertical_deformations_on_the_new_wide_lapse as J
P=J.P;old=P.old

def main():
    ap=argparse.ArgumentParser()
    for k in ('config','input','out'):ap.add_argument('--'+k,type=Path,required=True)
    args=ap.parse_args();cfg=json.loads(args.config.read_bytes());o=cfg['joint'];out=args.out;out.mkdir(exist_ok=True);ctx.prec=120
    start=time.perf_counter_ns();rec=dict(status='restoring the admitted new metric and two complete prior fields',old_LPs=0,old_shapes=0)
    def file(name,**data):
        dst=out/name;np.savez_compressed(dst,**data);b=dst.read_bytes()
        return dict(name=name,bytes=len(b),sha256=hashlib.sha256(b).hexdigest())
    def get(slot,key):
        pin=cfg[slot][key];p=args.input/slot/pin['name'];b=p.read_bytes()
        if len(b)!=pin['bytes'] or hashlib.sha256(b).hexdigest()!=pin['sha256']:raise ValueError('The actual input changed: '+str(p))
        if p.suffix=='.json':return json.loads(b)
        with np.load(p,allow_pickle=False) as z:return {k:z[k] for k in z.files}
    def save():
        rec['inner_ns']=time.perf_counter_ns()-start;old.old.geom.write_json(out/'summary.json',rec)
    save()
    try:
        n=get('native','samples');de=get('native','definition');v=get('new_lapse','controls');r=get('new_lapse','summary')
        fields=[get('principal',i) for i in ('field0','field1')]
        cap=v['cap'];S,H,cut,h,axis,L=cap;ring=int(v['ring']);knots=v['knots'];lo,hi=map(float,knots[[0,-1]]);state=v['base_metric']
        if (r['status']!='complete' or not np.array_equal(v['gamma'],[3,16]) or not np.array_equal(v['rise'],[1,5]) or
            not all(np.array_equal(f['metric'],state) and np.array_equal(f['c'],v['physical_controls']) and np.array_equal(f['cap'],cap) for f in fields)):
            raise ValueError('The original fields and newly admitted profile are not registered')
        edges=P.build.Edges(de['controls'],Q(float(n['t'][ring]))-Q(float(L))*Q(float(lo)),L,S,cut)
        base=P.build.Profiles(edges,knots,cfg['phase']['K'])
        profile=J.Profile(base,v);zlo,zhi=o['height_support']
        captheta=cut+(1-hi)*L/S
        if not (zlo>.01+n['t'][ring] and zhi<H-S*h*(1-np.cos(captheta/h)) and 0<captheta<h*np.pi/2):
            raise ValueError('A selected hard piece intersects the physical motion support')
        fit=J.Body(fields[0],o,zlo,zhi);c=np.zeros(fit.size)
        jj=n['jets'][:ring+1,:,::o['hard_stride']];F=np.moveaxis(jj,1,0).reshape(6,-1,3)
        N,_,_,k0,_=P.diam.fit.W.geometry(F);k0=max(float(abs(k0).max()),1/(S*h*np.cos(captheta/h)))
        z=F[0,:jj.shape[2]].copy();z[:,2]=0
        th,u=np.meshgrid(np.linspace(0,captheta,o['hard_rings']),np.arange(o['hard_angles'])*2*np.pi/o['hard_angles'],indexing='ij')
        X,Np=old.old.actual_disk(S,H,h,int(axis),th,u);hard=(np.vstack((F[0],z,X.reshape(-1,3))),np.vstack((N,N[:len(z)],Np.reshape(-1,3))))
        def sites(idx,stride):
            b=fields[idx]
            def axes(name):
                n0=len(b[name]);return np.unique(np.r_[np.arange(0,n0,stride),n0-1])
            x,phi,t,u=map(axes,('x','phi','t','u'))
            return (J.Site(fit,b['x'][x],b['phi'][phi],b['physical'][:,x][:,:,phi]),
                    J.Site(fit,b['t'][t],b['u'][u],b['material'][:,t][:,:,u],True))
        def measure(pair,c):
            A,M=pair;p=old.stats(A,c,hard,k0)[0];m=old.metric(M,c,profile,state)[0]
            return p,m
        w=sites(0,o['train_stride']);val=sites(1,o['validation_stride'])
        rec.update(status='solving new physical and angular directions',columns=fit.size,physical_columns=3*fit.n,
                   material_columns=fit.na,base_spectral_peaks=[x['relative'] for x in r['selected']['material']],
                   density_minimum=fit.source_min,steps=[],final=[]);save()
        for index,stage in enumerate(o['stages']):
            p0,m0=measure(w,c);q0,b0=measure(val,c);sol,info=J.direction(*w,c,hard,k0,profile,state,stage)
            row=dict(index=index,direction=info,work_before=p0,validation_before=q0,metric_before=[m0,b0],accepted=False,trials=[],
                     file=file('new-wide-space-and-angular-direction-%d.npz'%index,c=c,ds=sol))
            rec['steps'].append(row);save();winner=None
            for amp in o['amplitudes']:
                trial=c+amp*sol;bound=fit.bounds(trial)
                if min(bound.values())<=0:raise ValueError('The continuous ordering safeguard failed')
                p,m=measure(w,trial);q,b=measure(val,trial)
                g0=old.score(p0,m0,stage['weights'])-old.score(p,m,stage['weights'])
                g1=old.score(q0,b0,stage['weights'])-old.score(q,b,stage['weights'])
                row['trials'].append(dict(amplitude=amp,gains=[g0,g1],work=p,validation=q,metric=[m,b],bounds=bound))
                if g0>0 and g1>0 and (winner is None or g0+g1>winner[0]):winner=g0+g1,amp,trial
            if winner:_,amp,c=winner;row.update(accepted=True,amplitude=amp)
            save()
        rec['selected_controls']=file('wide-physical-section-and-angular-density-controls.npz',c=c,physical_knots=fit.B.t,
                      label_knots=fit.C.t,modes=fit.modes,frequencies=fit.k,greville=fit.greville,
                      height_support=[zlo,zhi],parent_c=v['physical_controls'],gamma=v['gamma'],rise=v['rise'],cap=cap,knots=knots)
        for i,b in enumerate(fields):
            A,M=sites(i,1);zero=np.zeros_like(c)
            mp=old.metric(M,zero,profile,state)[0]
            if abs(mp['peak']-rec['base_spectral_peaks'][i])>1e-9:raise ValueError('The frozen field changed before the new step')
            F=A.field(c);U=M.field(c);u1=M.labels(c).reshape((6,)+M.shape)
            p=P.physical(F,A.ts,A.angles,hard,k0);m=old.metric(M,c,profile,state)[0]
            shape_only=c.copy();shape_only[3*fit.n:]=0
            label_only=c.copy();label_only[:3*fit.n]=0
            rec['final'].append(dict(physical=p,material=m,shape_only_metric=old.metric(M,shape_only,profile,state)[0],
                        label_only_metric=old.metric(M,label_only,profile,state)[0],continuous_ordering=fit.bounds(c),
                        first_six=np.max(abs(U[:,0]-b['material'][:,0]),axis=(1,2)).tolist(),
                        last_six=np.max(abs(U[:,-1]-b['material'][:,-1]),axis=(1,2)).tolist(),
                        largest_displacement=float(np.max(np.linalg.norm(F[0]-b['physical'][0],axis=-1))),
                        angular_shift=float(np.max(abs(u1[0]-M.angles[None,:]))),
                        file=file('actual-wide-lapse-space-and-material-field-%d.npz'%i,x=A.ts,phi=A.angles,t=M.ts,u=M.angles,
                            physical=F,material=U,material_angle=u1,c=c,parent_c=v['physical_controls'],cap=cap,knots=knots,
                            old_metric=state,gamma=v['gamma'],rise=v['rise'])))
            save();del A,M,F,U
        rec.update(status='complete',scope='Both physical and forward material fields use one coefficient state. World extrema and ordered contacts use the two archived physical parameter layouts. The changed material derivative rows are in (t,U) at the actual forward labels. The admitted two-ended metric and all hard jets stay fixed. Curvature and reach extrema on finite layouts remain diagnostics.');save()
    except BaseException as ex:rec.update(status='partial',error=repr(ex),trace=traceback.format_exc());save();raise
if __name__=='__main__':main()
