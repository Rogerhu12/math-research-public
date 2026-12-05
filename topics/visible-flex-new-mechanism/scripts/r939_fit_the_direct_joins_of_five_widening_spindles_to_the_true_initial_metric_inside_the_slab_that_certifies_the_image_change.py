"""Fit actual direct joins on both original material layouts with an induced first-frame metric."""
import argparse
import hashlib
import json
import time
from pathlib import Path
import numpy as np
from scipy.interpolate import CubicSpline
from scipy.optimize import least_squares
from flint import ctx
import r939_build_direct_wide_waist_to_open_spindle_annuli_with_a_true_narrow_initial_width_and_two_fixed_polar_marks as shape
import r939_measure_and_change_five_complete_quarter_shifted_waists_and_counterrotated_ruled_caps_in_one_material_tensor as earlier
import r939_bend_both_complete_polar_joins_toward_oppositely_shifted_caps_and_transport_the_initial_induced_material_metric as pose
g=shape.g;prev=earlier.prev


def field(A,B,s,u,t,L,coef,identity):
    w=earlier.fields.smooth(t);one=1-w;v=1/(1+np.exp(-(one*coef[0]+w*coef[1])))
    Q=(1-v)*A+v*B
    ss=s/L;active=(ss>.015)&(ss<.985)
    x=g.Jet((ss-.015)/.97,1/(.97*L),0.);k=(4*x*(1-x)).power(3);k.a[:,~active]=0.
    angle=g.Jet(u+t*np.pi/2,0.,1.);co=(2*angle).cos();si=(2*angle).sin()
    rad=k*(one*coef[2]+w*coef[3]+(one*coef[4]+w*coef[5])*co)
    ang=k*(one*coef[6]+w*coef[7])*si
    dz=k*(one*coef[8]+w*coef[9]+(one*coef[10]+w*coef[11])*co)
    X,Y,Z=[g.Jet.array(Q[...,i]) for i in range(3)]
    a=(1+rad)*X-ang*Y;b=(1+rad)*Y+ang*X
    return shape.squeeze(np.stack((a.a,b.a,(Z+dz).a),axis=-1),t,identity)


def main():
    ap=argparse.ArgumentParser()
    for k in ('config','input','out'):ap.add_argument('--'+k,type=Path,required=True)
    args=ap.parse_args();cfg=json.loads(args.config.read_bytes());o=cfg['width_motion'];params=cfg['velocity_motion'];ctx.prec=128
    start=time.perf_counter_ns();args.out.mkdir(exist_ok=True);doc=dict(status='checking the original signed shoulder centers',registrations=[])
    def write():
        doc['elapsed_ns']=time.perf_counter_ns()-start;(args.out/'summary.json').write_text(json.dumps(doc,allow_nan=False)+'\n')
    def read(slot,key):
        ref=cfg[slot][key];file=args.input/slot/ref['name'];raw=file.read_bytes()
        assert len(raw)==ref['bytes'] and hashlib.sha256(raw).hexdigest()==ref['sha256']
        with np.load(file,allow_pickle=False) as f:return dict(f)
    def save(name,**kwargs):
        path=args.out/name;np.savez_compressed(path,**kwargs);raw=path.read_bytes()
        return dict(name=name,bytes=len(raw),sha256=hashlib.sha256(raw).hexdigest())
    try:
        ring=cfg['shifted']['ring'];data=read('native','definition')
        doc['initial_rolling_center_gate']=shape.center_bounds(data,ring,o['shoulder_angular_boxes']);write()
        identity=.502 if doc['initial_rolling_center_gate']['fits_identity_width'] else .548
        L=params['length'];r=.2997;n=read('native','samples')
        trace,_=prev.S.donor.ends.gate.base.build.trace_table(n,1.,ring,1/512)
        nu=n['u'];J=n['jets'][:ring+1:2];u0=nu[0]
        interp=CubicSpline(np.r_[nu,u0+2*np.pi],np.concatenate((J,J[:,:,:1]),axis=2),axis=2,bc_type='periodic')
        grids=earlier.layouts(L,params);times=params['times']
        sw,uw=np.meshgrid(L*np.linspace(0.,1.,o['work'][0]),2*np.pi*(np.arange(o['work'][1])+.13)/o['work'][1],indexing='ij')
        def lo_for(t):
            def lower(s,u):
                x=s.ravel();a=(u.ravel()+t*np.pi/2)%(2*np.pi)
                return np.concatenate([trace(1/512+x[i:i+64],a[i:i+64]) for i in range(0,len(x),64)],axis=1).reshape((6,)+s.shape+(3,))
            return lower
        for factor in o['cap_phase']:
            source=[];hard=[];ends=[];family=dict(cap_material_phase_factor=factor,methods=[],layouts=[])
            doc['registrations'].append(family);write()
            for j,t in enumerate(times):
                cp=shape.Cap(t,factor);lo=lo_for(t);ends.append((lo,cp.upper))
                ua=2*np.pi*np.arange(112)/112
                sh=np.moveaxis(interp(u0+(ua+t*np.pi/2-u0)%(2*np.pi)),1,0).reshape(6,-1,3)
                N=pose.previous.geom.geometry(sh)[0];Xc,Nc=cp.cloud(112)
                hard.append((np.vstack((sh[0],Xc)),np.vstack((N,Nc))))
                sec=shape.Section(lo,cp.upper,L,params,o['section_degree'],o['section_bulge'])
                test=dict(phase=t,first='ordered scalar turn',second='direct quintic-jet Bernstein graph')
                try:
                    curved=shape.parent.Whole(lo,cp.upper,L,params)
                    test.update(curved.info)
                except (ValueError,ArithmeticError,np.linalg.LinAlgError) as e:
                    test['first']='independent direct Bernstein graph';test['turn_failure']=str(e)
                    curved=shape.Section(lo,cp.upper,L,params,o['backup_degree'],-.10)
                source.append((curved,sec));family['methods'].append(test);write()
            def generate(s,u):
                return [(earlier.finite_field(aa,s,u),earlier.finite_field(bb,s,u)) for aa,bb in source]
            work=generate(sw,uw);small=[(x[::10],n[::10]) for x,n in hard];calls=0
            def residual(c):
                nonlocal calls
                calls+=1;result=[];G=None
                def tail(v):return np.sort(np.partition(np.ravel(v),-8)[-8:])
                for j,t in enumerate(times):
                    W=field(*work[j],sw,uw,t,L,c,identity)
                    if G is None:G=pose.gram(W)
                    C=np.linalg.inv(np.linalg.cholesky(G));ev=np.linalg.eigvalsh(C@pose.gram(W)@C.swapaxes(-1,-2))
                    if j:
                        ae=abs(np.log(np.maximum(1e-13,ev)))/2
                        result.extend(tail(ae));result.append(float(np.sqrt(np.mean(ae**2))))
                    k=pose.previous.geom.geometry(W.reshape(6,-1,3))[3]
                    result.extend(.66*tail(np.maximum(0.,r*abs(k)-1)))
                    balls=prev.small_balls(W,small[j],r)
                    result.extend(1.1*np.asarray([max(balls[:6]),max(balls[6:])])/r)
                return np.r_[result,.006*c]
            initial=np.zeros(12);first=residual(initial)
            box=np.array([3.,3.,.36,.36,.32,.32,.38,.38,.32,.32,.25,.25])
            fit=least_squares(residual,initial,bounds=(-box,box),max_nfev=o['steps'],diff_step=1e-5,ftol=1e-4,xtol=1e-5)
            family.update(evaluations=fit.nfev,residual_calls=calls,controls=fit.x.tolist(),initial_cost=float(first@first/2),final_cost=fit.cost);write()
            for il,(s,u) in enumerate(grids):
                allfields=generate(s,u);physical=[];G=None;ee=[]
                for j,t in enumerate(times):
                    W=field(*allfields[j],s,u,t,L,fit.x,identity)
                    row=earlier.energy.metrics(W,hard[j],r)
                    row['grid_peak']=[float(v.ravel()[row['peak_site']]) for v in (s,u)]
                    row['hard_trace']=[np.max(abs(W[:,0]-ends[j][0](s[0],u[0])),axis=(1,2)).tolist(),
                                      np.max(abs(W[:,-1]-ends[j][1](s[-1],u[-1],L)),axis=(1,2)).tolist()]
                    row['halfwidth']=float(max(np.max(abs(W[0,...,1])),np.max(abs(hard[j][0][:,1]))))
                    if G is None:G=pose.gram(W)
                    ee.append(pose.relative(G,W));row['field']=save(f'fixed-poles-width-{factor}-{j}-{il}.npz',W=W,s=s,u=u);physical.append(row)
                family['layouts'].append(dict(physical=physical,relative_to_actual_initial=ee,
                         reference=save(f'actual-width-reference-{factor}-{il}.npz',G=G,s=s,u=u)));write()
        doc['status']='complete';doc['scope']='Five finite complete fields in each registration; the reference is the initial induced metric. All hard cap and width claims have a separate continuous proof. Finite shape, metric and signed-ball samples cannot certify a whole moving tube.';write()
    except BaseException as e:
        doc.update(status='partial',issue=repr(e));write();raise

if __name__=='__main__':main()
