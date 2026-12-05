"""Five complete moving bodies, a common registered tensor, true shoulder and polar collars, and physical shape controls."""
import argparse
import hashlib
import json
import time
from pathlib import Path
import numpy as np
from scipy.interpolate import CubicSpline
from scipy.optimize import least_squares
from flint import ctx
import r939_join_the_quarter_shifted_wide_waists_to_counterrotated_nonround_ruled_caps_by_closed_physical_turns_at_each_world_bearing as fields
import r939_construct_the_three_moving_ruled_cap_bridges_by_two_weighted_harmonic_fields_on_one_designed_cylindrical_metric as energy
prev=fields.prev
g=fields.g


def layouts(L,opt):
    seam=opt['seam']
    out=[]
    for j,(n,m) in enumerate(opt['layouts']):
        s=np.unique(np.r_[L*np.linspace(0.,1.,n),seam*np.arange(1,19)/8,L-seam*np.arange(1,19)/8])
        out.append(np.meshgrid(s,2*np.pi*(np.arange(m)+.297*j)/m,indexing='ij'))
    return out


def finite_field(world,s,u):
    a=s.ravel();b=u.ravel()
    return np.concatenate([world.field(a[i:i+420],b[i:i+420]) for i in range(0,len(a),420)],axis=1).reshape((6,)+s.shape+(3,))


def reference(W):
    forms=np.stack([prev.metric(v) for v in W])
    metric=np.mean(forms,axis=0)
    C=np.linalg.inv(np.linalg.cholesky(metric));relative=C@forms@C.swapaxes(-1,-2)
    return metric,np.linalg.eigvalsh(relative)


def fields_of_variation(W,s,u,L,phase):
    x=g.Jet(s/L,1/L); angle=g.Jet(u+phase*np.pi/2,0.,1.)
    X,Y,Z=[g.Jet.array(W[...,j]) for j in range(3)]
    R=(X*X+Y*Y).power(.5);ex=X/R;ey=Y/R
    polar=fields.smooth(phase)
    rows=[]
    for center,width in ((.28,.24),(.70,.26)):
        y=(x-center)*(1/width);b=(1-y*y).power(3)
        b.a[:,abs(y.a[0])>=1]=0.
        for mode in (1.,(2*angle+.7*polar).cos()):
            d=b*mode
            rows.append(np.stack(((d*ex).a,(d*ey).a,0*d.a),axis=-1))
            rows.append(np.stack((0*d.a,0*d.a,d.a),axis=-1))
    return np.stack(rows)


def move(W,D,c,tau):
    w=fields.smooth(tau);a=np.array((1-w,w,4*w*(1-w)))@c.reshape(3,8)
    v=W+np.tensordot(a,D,axes=1)
    return prev.join.radial_image(v,np.zeros(3),1.488+.57*w,.0105)[0]


def main():
    ap=argparse.ArgumentParser()
    for k in ('config','input','out'):ap.add_argument('--'+k,type=Path,required=True)
    args=ap.parse_args();cfg=json.loads(args.config.read_bytes());o=cfg['quarter_motion'];ctx.prec=128
    L=o['length'];times=o['times'];args.out.mkdir(exist_ok=True)
    start=time.perf_counter_ns();doc=dict(status='restoring genuine moving hard pieces',stages=[],families=[])
    def write():
        doc['elapsed_ns']=time.perf_counter_ns()-start
        (args.out/'summary.json').write_text(json.dumps(doc,allow_nan=False)+'\n')
    def save(name,**arrays):
        p=args.out/name;np.savez_compressed(p,**arrays);b=p.read_bytes()
        return dict(name=name,bytes=len(b),sha256=hashlib.sha256(b).hexdigest())
    def read(slot,k):
        pin=cfg[slot][k];b=args.input/slot/pin['name'];raw=b.read_bytes()
        assert len(raw)==pin['bytes'] and hashlib.sha256(raw).hexdigest()==pin['sha256']
        with np.load(b,allow_pickle=False) as f:return dict(f)
    write()
    try:
        n=read('native','samples');ring=cfg['shifted']['ring'];native_u=np.asarray(n['u'])
        src,_=prev.S.donor.ends.gate.base.build.trace_table(n,1.,ring,1/512)
        u0=native_u[0];J=n['jets'][:ring+1:2]
        interp=CubicSpline(np.r_[native_u,u0+2*np.pi],np.concatenate((J,J[:,:,:1]),axis=2),axis=2,bc_type='periodic')
        del J
        def make_lower(beta):
            def lower(s,u):
                a=s.ravel();b=(u.ravel()+beta)%(2*np.pi)
                return np.concatenate([src(1/512+a[i:i+64],b[i:i+64]) for i in range(0,len(a),64)],axis=1).reshape((6,)+s.shape+(3,))
            return lower
        mark=2*np.pi*np.arange(96)/96;hard=[];ends=[];grid=layouts(L,o);zero=np.zeros(24)
        doc['source_run']=cfg['bridge_return']['run'];doc['initial_diameter_upper']=2.997
        for j,t in enumerate(times):
            old=read('bridge_return','hard'+str(j//2)) if j%2==0 else None
            e=fields.RuledEnd(t,old);ends.append(e)
            rec=dict(t=t,native_reused=old is not None,phase=t*np.pi/2,height=1.30+.57*fields.smooth(t))
            rec['terminal']=save(f'quarter-actual-cap-terminal-{j}.npz',Q=e.final,p0=e.p0,v=e.v,t=t)
            doc['stages'].append(rec);write()
        radial=.2997;selected=o['primary_label_factor']
        for factor in o['label_factors']:
            rec=dict(label_factor=factor,turns=[],layouts=[]);doc['families'].append(rec);hard=[];banks=[[],[]]
            for j,(t,e) in enumerate(zip(times,ends)):
                b=t*np.pi/2;e.phase=b*factor;lo=make_lower(b)
                world=fields.Whole(lo,e.upper,L,o,'hyperbolic')
                trace=[];rec['turns'].append(dict(t=t,**world.info,hard_six_differences=trace))
                S=np.moveaxis(interp(u0+(mark+b-u0)%(2*np.pi)),1,0).reshape(6,-1,3)
                N=prev.S.parent.diam.fit.W.geometry(S)[0];PX,PN=e.sample(mark)
                hard.append((np.vstack((S[0],PX)),np.vstack((N,PN))))
                if factor==selected:
                    rec['turns'][-1]['physical_controls']=save(f'section-coefficients-{j}.npz',z_knots=world.coefficients[0],angle_knots=world.coefficients[1],C=world.coefficients[2])
                    rec['turns'][-1]['marked_hard']=save(f'all-hard-marks-{j}.npz',X=hard[-1][0],N=hard[-1][1])
                for lay,(s,u) in enumerate(grid):
                    W=finite_field(world,s,u);banks[lay].append(W)
                    trace.append([np.max(abs(W[:,0]-lo(s[0],u[0])),axis=(1,2)).tolist(),
                                  np.max(abs(W[:,-1]-e.upper(s[-1],u[-1],L)),axis=(1,2)).tolist()])
                write()
            def measure(Y,level,name,store_full):
                s,u=grid[level];G,eig=reference(Y)
                result=dict(stretches=[[float(v.min()),float(v.max())] for v in eig],peak=float(abs(eig-1).max()),world=[],fields=[])
                for j,(v,h) in enumerate(zip(Y,hard)):
                    row=energy.metrics(v,h,radial);row['peak_parameters']=[float(a.ravel()[row['peak_site']]) for a in (s,u)]
                    result['world'].append(row)
                    if store_full:result['fields'].append(save(f'{name}-{j}-{level}.npz',W=v,s=s,u=u))
                if store_full:result['common_tensor']=save(f'{name}-registered-g-{level}.npz',G=G,s=s,u=u)
                gaps=prev.material_chord_gaps(Y,hard,radial);result['largest_cross_time_gap']=float(gaps.max())
                return result
            for l,surfaces in enumerate(banks):
                Y=[prev.join.radial_image(w,np.zeros(3),1.488+.57*fields.smooth(t),.0105)[0] for w,t in zip(surfaces,times)]
                rec['layouts'].append(measure(Y,l,'quarter-base',factor==selected));write()
            if factor!=selected:continue
            s,u=grid[0];ix=np.unique(np.r_[np.linspace(0,len(s)-1,23).astype(int),np.argmin(abs(s[:,0]/L-.12)),np.argmin(abs(s[:,0]/L-.88))])
            selection=np.ix_(ix,np.arange(0,s.shape[1],5))
            sr=s[selection];ur=u[selection]
            base=[v[:,ix,::5] for v in banks[0]]
            dirs=[fields_of_variation(W,sr,ur,L,t) for W,t in zip(base,times)]
            small=[(X[::7],N[::7]) for X,N in hard]
            def residual(c):
                Y=[move(W,D,c,t) for W,D,t in zip(base,dirs,times)]
                _,es=reference(Y);logs=.5*np.log(np.maximum(es,1e-14))
                rows=[(.035*logs).ravel(),.16*c]
                for v,a,h in zip(Y,logs,small):
                    rows.append(prev.ranked(a))
                    _,_,_,curv,_=prev.S.parent.diam.fit.W.geometry(v.reshape(6,-1,3))
                    rows.append(.55*prev.ranked(np.maximum(radial*abs(curv)-1,0)))
                    rows.append(2*np.asarray(prev.small_balls(v,h,radial)))
                return np.concatenate(rows)
            result=least_squares(residual,zero,bounds=(-.12,.12),max_nfev=o['steps'],ftol=2e-5,xtol=2e-5,gtol=1e-5)
            doc['new_shape']=dict(controls=result.x.tolist(),evaluations=result.nfev,cost=result.cost,
                                     initial_cost=float(np.linalg.norm(residual(zero))**2/2),layouts=[])
            for l,(s,u) in enumerate(grid):
                Y=[]
                for W,t in zip(banks[l],times):Y.append(move(W,fields_of_variation(W,s,u,L,t),result.x,t))
                doc['new_shape']['layouts'].append(measure(Y,l,'quarter-physically-changed',True));write()
        doc['status']='complete'
        doc['scope']='Five full time sections, two original-material layouts and two phase laws. The physical turn, two true hard jets, shared two-dimensional reference, curvatures and ordered normal balls are actual finite readings. The two analytic macroscopic lower bounds use the same pair of endpoints. The practical taper width is .004.'
        write()
    except BaseException as exc:
        doc.update(status='partial',issue=repr(exc));write();raise

if __name__=='__main__':main()
