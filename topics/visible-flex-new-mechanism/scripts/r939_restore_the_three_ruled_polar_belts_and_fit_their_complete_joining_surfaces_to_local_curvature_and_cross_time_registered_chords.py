"""Recover the paid polar fields and fit a complete higher-pole family under local and cross-time chord constraints."""
import argparse
import hashlib
import json
import time
from pathlib import Path
import numpy as np
from flint import ctx
from scipy.optimize import least_squares
from scipy.spatial import cKDTree
import r939_fit_one_complete_curved_annulus_to_each_genuinely_moving_ruled_polar_disk_and_measure_the_same_material_metric_and_all_ordered_balls as preceding
donor,join,previous,S=preceding.donor,preceding.join,preceding.previous,preceding.S
metric,deform,small_balls,ranked,spectral_world=preceding.metric,preceding.deform,preceding.small_balls,preceding.ranked,preceding.spectral_world

def material_chord_gaps(worlds,hard,r):
    arrays=[]
    for W,(X,N) in zip(worlds,hard):
        points=np.vstack((W[0].reshape(-1,3),X))
        arrays.append(np.vstack((points,points*[1,1,-1])))
    rows=[]
    for i,x in enumerate(arrays):
        dist,idx=cKDTree(x).query(x,k=10)
        base=np.broadcast_to(np.arange(len(x))[:,None],idx.shape)
        for j,y in enumerate(arrays):
            if i==j:continue
            long=np.linalg.norm(y[base]-y[idx],axis=-1)/np.sqrt((1+1e-6)/(1-1e-6))
            required=2*r*np.sin(np.minimum(np.pi/2,long/(2*r)))
            rows.extend(ranked(np.maximum(0.,required-dist)))
    return np.asarray(rows)

def main():
    ap=argparse.ArgumentParser()
    for k in ('config','input','out'):ap.add_argument('--'+k,type=Path,required=True)
    args=ap.parse_args();cfg=json.loads(args.config.read_bytes());plan=cfg['ruled_motion'];ctx.prec=128
    args.out.mkdir(exist_ok=True);start=time.perf_counter_ns();doc=dict(status='enclosing all phases of the compensated spherical cap',stages=[])
    def write():
        doc['elapsed_ns']=time.perf_counter_ns()-start;(args.out/'summary.json').write_text(json.dumps(doc,allow_nan=False)+'\n')
    def save(name,**arrays):
        p=args.out/name;np.savez_compressed(p,**arrays);data=p.read_bytes()
        return dict(name=name,bytes=len(data),sha256=hashlib.sha256(data).hexdigest())
    def read(k):
        pin=cfg['native'][k];p=args.input/'native'/pin['name'];d=p.read_bytes()
        if len(d)!=pin['bytes'] or hashlib.sha256(d).hexdigest()!=pin['sha256']:raise ValueError('Changed hard shoulder')
        with np.load(p,allow_pickle=False) as z:return dict(z)
    write()
    try:
        ret=cfg['ruled_return'];parent_dir=args.input/'ruled_return'
        paid=json.loads((parent_dir/'summary.json').read_bytes())
        doc['source_run']=ret['run'];doc['entire_shape']=paid['entire_shape'];doc['restored_fields']=[]
        write()
        n=read('samples');ring=cfg['shifted']['ring'];src,_=S.donor.ends.gate.base.build.trace_table(n,1.,ring,1/512)
        doc['ring23_arclength']=float(n['t'][ring])
        def lower(s,u):
            z=s.ravel();v=u.ravel()
            return np.concatenate([src(1/512+z[i:i+64],v[i:i+64]) for i in range(0,len(z),64)],axis=1).reshape((6,)+s.shape+(3,))
        width,flat=plan['width'],plan['flat'];L=plan['free_length'];opts=plan['options']
        uu=np.arange(420)*2*np.pi/420
        old=np.moveaxis(n['jets'][:ring+1:2,:,::max(1,len(n['u'])//92)],1,0).reshape(6,-1,3)
        oldN=S.parent.diam.fit.W.geometry(old)[0];tc=plan['times']
        full=[];fine=[];hard=[];coarse=[]
        for j,t in enumerate(tc):
            rec=dict(t=t,resolutions=[]);doc['stages'].append(rec)
            item=paid['stages'][j];pin=item['hard_field'];zz=parent_dir/pin['name']
            if hashlib.sha256(zz.read_bytes()).hexdigest()!=pin['sha256']:raise ValueError('Wrong archived moving hard piece')
            with np.load(zz,allow_pickle=False) as ar:
                X,N,U,angles=(ar[k].copy() for k in ('X','N','S_outer','angles'))
            # The returned 137-point rim lacks the 384 native taper coefficients required by its open collar.
            # Restore only the fine terminal frame once, then store its entire Fourier state for later exact evaluations.
            nf,steps=plan['resolutions'][-1];native=donor.Shell(t,nf,steps,width)
            probe=native.point(width+flat,angles)
            if not np.allclose(probe,U,atol=8e-13,rtol=0.):raise ValueError('Archived physical rim recovery failed')
            Hshift=plan['height_shift'];X[:,2]+=Hshift
            class Moved:
                def point(self,s,u):
                    w=native.point(s,u).copy();w[0,:,2]+=Hshift;return w
            shell=Moved();h=(np.vstack((old[0],X)),np.vstack((oldN,N)));hard.append(h)
            rec['restored_shape_max']=float(np.max(abs(probe-U)))
            rec['hard_field']=save(f'complete-fine-terminal-ruled-field-{j}.npz',X=X,N=N,
                angles=native.uniform,Q=native.final,p0=native.p0,v=native.v,Hshift=Hshift,flat=flat)
            doc['restored_fields'].append(pin);write()
            for l,(ns,na) in enumerate(plan['layouts']):
                W,s,u,ends,positive=spectral_world(shell,lower,uu,L,width,flat,opts,ns,na,.29*l)
                rec.setdefault('base_fields',[]).append(save(f'base-single-bridge-{j}-{l}.npz',W=W,s=s,u=u))
                if l==0:full.append((W,s,u));coarse.append((W[:,::3,::4].copy(),s[::3,::4],u[::3,::4]))
                else:fine.append((W,s,u))
                rec.setdefault('interface_jets',[]).append(ends);rec['ordered_graph']=positive
            write()
        # Fully physical perturbations at three times use one tensor at each original material mark.
        # The compact radial map is included whenever it is active at an endpoint.
        def real(pr,data):
            out=[]
            for j,(W,s,u) in enumerate(data):
                V=deform(W,s,u,L,pr.reshape(len(tc),6)[j])
                if j==0:V,_=join.radial_image(V,np.zeros(3),1.488,.0105)
                out.append(V)
            return out
        def read_geom(Y,ds,allpairs):
            ret=[]
            for W,h in zip(Y,hard):
                F=W.reshape(6,-1,3);B=S.parent.diam.Budget(F,None,h,0)
                meas=dict(**B.identity(),actual_balls_at_shared_initial_radius=B.balls(rad)[0],
                          initial_radius_used=rad,maximum_absolute_curvature=float(abs(B.k).max()),
                          curvature_times_initial_radius=float(rad*abs(B.k).max()))
                ret.append(meas)
            return ret
        reduced=[(h[0][::5],h[1][::5]) for h in hard];rad=.2997
        def residual(pr):
            Y=real(pr,coarse);mom=[metric(q) for q in Y];G=(mom[0]+mom[-1])/2
            C=np.linalg.inv(np.linalg.cholesky(G+1e-13*np.eye(2)))
            rows=[]
            for W,h,gm in zip(Y,reduced,mom):
                vals=np.linalg.eigvalsh(C@gm@np.swapaxes(C,-1,-2));v=.5*np.log(np.maximum(vals,1e-10))
                rows.extend((v*.035).ravel());rows.extend(ranked(v))
                _,_,_,curv,_=S.parent.diam.fit.W.geometry(W.reshape(6,-1,3))
                rows.extend(.09*ranked(np.maximum(0,abs(curv)*rad-1)))
                rows.extend(2.4*np.asarray(small_balls(W,h,rad)))
            rows.extend(2.6*material_chord_gaps(Y,reduced,rad));rows.extend(.14*pr)
            return np.asarray(rows)
        zero=np.zeros(6*len(tc));sol=least_squares(residual,zero,bounds=(-plan['control_bound'],plan['control_bound']),
             max_nfev=plan['steps'],ftol=1e-5,xtol=1.5e-5,gtol=1e-5)
        doc['fit']=dict(evaluations=int(sol.nfev),cost=float(sol.cost),parameters=sol.x.reshape(len(tc),6).tolist(),
             initial_cost=float(np.linalg.norm(residual(zero))**2/2));write()
        for key,x in [('original',zero),('changed',sol.x)]:
            result=[];doc[key]=result
            for l,data in enumerate((full,fine)):
                Y=real(x,data)
                row=dict(common=previous.spectrum(Y),physical=read_geom(Y,data,True),fields=[],material_chord_excess=material_chord_gaps(Y,hard,rad).tolist())
                for j,(W,(_,s,u)) in enumerate(zip(Y,data)):
                    row['fields'].append(save(f'{key}-one-curved-join-{j}-{l}.npz',W=W,s=s,u=u))
                result.append(row);write()
        doc['status']='complete';doc['scope']='The all-time spindle rim inequality is interval certified. Full ruled-disk continuation for a sufficiently short fixed positive taper follows from the separately stated analytic existence and rolling support argument. The explicit numerical taper, optimized free join, common tensor, and geodesic/normal-ball grids are finite measurements.';write()
    except BaseException as exc:
        doc.update(status='partial',issue=repr(exc));write();raise

if __name__=='__main__':main()
