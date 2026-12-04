"""Fit a new complete spatial collar and certify retained-point length obstructions on the admitted reference."""
import argparse,hashlib,json,time,traceback
from fractions import Fraction as Q
from pathlib import Path
import numpy as np
from flint import ctx
import r938_move_a_wide_lower_collar_and_the_shortest_complete_rim_chains_under_the_new_global_material_length as ridge
P=ridge.P;old=P.old

def main():
    ap=argparse.ArgumentParser()
    for k in ('config','input','out'):ap.add_argument('--'+k,type=Path,required=True)
    args=ap.parse_args();cfg=json.loads(args.config.read_bytes());o=cfg['chain'];out=args.out;out.mkdir(exist_ok=True);ctx.prec=140
    rec=dict(status='recovering both spatial and forward-material fields',old_directions=0);start=time.perf_counter_ns()
    def save():
        rec['inner_ns']=time.perf_counter_ns()-start;old.old.geom.write_json(out/'summary.json',rec)
    def get(slot,key):
        pin=cfg[slot][key];p=args.input/slot/pin['name'];b=p.read_bytes()
        if len(b)!=pin['bytes'] or hashlib.sha256(b).hexdigest()!=pin['sha256']:raise ValueError('A source file changed')
        if p.suffix=='.json':return json.loads(b)
        with np.load(p,allow_pickle=False) as z:return {k:z[k] for k in z.files}
    def file(name,**data):
        dst=out/name;np.savez_compressed(dst,**data);b=dst.read_bytes()
        return dict(name=name,sha256=hashlib.sha256(b).hexdigest(),bytes=len(b))
    save()
    try:
        n=get('native','samples');de=get('native','definition');v=get('new_lapse','controls');paid=get('true_sections','summary')
        oldmaps=[get('principal',k) for k in ('field0','field1')];fields=[get('true_sections',k) for k in ('field0','field1')]
        cap=v['cap'];S,H,cut,h,axis,L=cap;ring=int(v['ring']);knots=v['knots'];lo,hi=map(float,knots[[0,-1]]);state=v['base_metric']
        if (paid['status']!='complete' or len(paid['steps'])!=5 or not np.array_equal(v['gamma'],[3,16]) or not all(
            np.array_equal(f['parent_c'],m['c']) and np.array_equal(v['cap'],f['cap']) and np.array_equal(m['u'],f['u'])
            and np.array_equal(m['t'],f['t']) for f,m in zip(fields,oldmaps))):raise ValueError('A measured reference or position differs')
        if float(H)<=.277*5:raise ValueError('The two true poles do not pay the reach constant')
        e=P.build.Edges(de['controls'],Q(float(n['t'][ring]))-Q(float(L))*Q(float(lo)),L,S,cut)
        profile=ridge.joint.Profile(P.build.Profiles(e,knots,cfg['phase']['K']),v)
        fit=ridge.Collar(o);c=np.zeros(fit.size);captheta=cut+(1-hi)*L/S
        jj=n['jets'][:ring+1,:,::o['hard_stride']];F=np.moveaxis(jj,1,0).reshape(6,-1,3)
        N,_,_,k0,_=P.diam.fit.W.geometry(F);k0=max(float(abs(k0).max()),1/(S*h*np.cos(captheta/h)))
        z=F[0,:jj.shape[2]].copy();z[:,2]=0
        th,u=np.meshgrid(np.linspace(0,captheta,o['hard_rings']),np.arange(o['hard_angles'])*2*np.pi/o['hard_angles'],indexing='ij')
        X,Np=old.old.actual_disk(S,H,h,int(axis),th,u);hard=(np.vstack((F[0],z,X.reshape(-1,3))),np.vstack((N,N[:len(z)],Np.reshape(-1,3))))
        def site(i,st,material):
            f=fields[i];x,u=('t','u') if material else ('x','phi')
            axes=[np.unique(np.r_[np.arange(0,len(f[k]),st),len(f[k])-1]) for k in (x,u)]
            if not material:
                # Include the two shoulder-side x and angle extrema identified on the actual last body.
                near=[paid['final'][j]['physical']['at'] for j in range(2)]
                axes=[np.unique(np.r_[ix,[np.argmin(abs(f[k]-z[a])) for z in near]]) for a,(k,ix) in enumerate(zip((x,u),axes))]
            return ridge.Site(fit,f,oldmaps[i],axes,material)
        def measures(pair,c):
            A,M=pair;p=old.stats(A,c,hard,k0)[0];m=old.metric(M,c,profile,state)[0];ch=ridge.chains(A,c,o['levels'],.277)[0][0]
            return p,m,ch
        def merit(item,weights):
            p,m,ch=item
            return old.score(p,m,weights[:3])+weights[3]*max(0.,1-ch/1.374)
        rec.update(status='measuring the original continuous-reach constraint',old_chain=[],candidates=[],steps=[],final=[],columns=fit.size)
        for i in range(2):
            src=site(i,1,False);rec['old_chain'].append(ridge.exact_chain(src,c,o['levels']));del src;save()
        w=site(0,o['train_stride'],False),site(0,o['train_stride'],True)
        val=site(1,o['validation_stride'],False),site(1,o['validation_stride'],True)
        m0=measures(w,c);m1=measures(val,c)
        # Broad explicitly new interior physical rivals can increase actual chord paths before local bending steps.
        g=np.array([fit.B.t[j+1:j+6].mean() for j in range(3,len(fit.B.c)-3)]);best=(0.,c.copy())
        for center,width,amp in o['broad']:
            b=amp*np.exp(-.5*((g-center)/width)**2)
            trial=np.repeat(b[:,None],fit.nu,axis=1).ravel()
            v0=measures(w,trial);v1=measures(val,trial);weights=o['broad_weights']
            gain=[merit(m0,weights)-merit(v0,weights),merit(m1,weights)-merit(v1,weights)]
            rec['candidates'].append(dict(parameters=[center,width,amp],gains=gain,work=v0,validation=v1))
            if min(gain)>0 and sum(gain)>best[0]:best=sum(gain),trial
        c=best[1];rec['broad_selected']=bool(best[0]>0);save()
        for i,stage in enumerate(o['stages']):
            v0,v1=measures(w,c),measures(val,c);ds,info=ridge.direction(*w,c,hard,k0,profile,state,stage,o['levels'])
            row=dict(index=i,direction=info,accepted=False,work_before=v0,validation_before=v1,trials=[],
                     file=file('wide-chain-direction-%d.npz'%i,c=c,ds=ds));rec['steps'].append(row);save();pick=None
            for amp in o['amplitudes']:
                trial=c+amp*ds;a0=measures(w,trial);a1=measures(val,trial)
                gains=[merit(v0,stage['weights'])-merit(a0,stage['weights']),merit(v1,stage['weights'])-merit(a1,stage['weights'])]
                row['trials'].append(dict(amp=amp,gains=gains,work=a0,validation=a1))
                if min(gains)>0 and (pick is None or sum(gains)>pick[0]):pick=sum(gains),amp,trial
            if pick:_,amp,c=pick;row.update(accepted=True,amp=amp)
            save()
        rec['selected']=file('wide-chain-and-collar-radial-coefficients.npz',c=c,radial=fit.B.t,angular=fit.A.t,parent_c=fields[0]['c'],
              cap=cap,gamma=v['gamma'],rise=v['rise'],knots=knots)
        for i,f in enumerate(fields):
            A=site(i,1,False);actual=A.field(c);p=P.physical(actual,A.ts,A.angles,hard,k0);ch=ridge.exact_chain(A,c,o['levels'])
            M=site(i,1,True);U=M.field(c);m=old.metric(M,c,profile,state)[0]
            rec['final'].append(dict(physical=p,material=m,chain=ch,
                first_six=np.max(abs(U[:,0]-f['material'][:,0]),axis=(1,2)).tolist(),last_six=np.max(abs(U[:,-1]-f['material'][:,-1]),axis=(1,2)).tolist(),
                maximum_spatial_change=float(np.max(np.linalg.norm(actual[0]-f['physical'][0],axis=-1))),radius_ratio_lower=float(1-abs(c).max()),
                file=file('complete-wide-collar-and-path-return-%d.npz'%i,physical=actual,material=U,t=f['t'],u=f['u'],x=f['x'],phi=f['phi'],
                    material_angle=f['material_angle'],c=c,parent_c=f['c'],cap=cap,gamma=v['gamma'],rise=v['rise'],knots=knots)));save()
            del A,M,actual,U
        rec.update(status='complete',scope='Actual radial space changes at fixed world height and azimuth; positive partition keeps the radius positive and leaves two open hard collars fixed. The short-chain necessary bound is conditional on the specified sample balls with the two endpoints on their respective registered hard rims. It allows arbitrary interior relabeling and arbitrary interior motion away from these sample balls. Close measured peak and radius are only finite diagnostics.');save()
    except BaseException as ex:rec.update(status='partial',error=repr(ex),trace=traceback.format_exc());save();raise
if __name__=='__main__':main()
