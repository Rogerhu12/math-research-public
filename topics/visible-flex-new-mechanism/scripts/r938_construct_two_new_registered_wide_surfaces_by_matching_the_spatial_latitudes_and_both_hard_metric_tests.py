"""Read the old fixed-target chord obstructions once. Select two different physical caps and solve their complete original-material annuli."""
import argparse
import hashlib
import json
import time
import traceback
from fractions import Fraction as Q
from pathlib import Path
import numpy as np
from flint import arb,ctx
from scipy.interpolate import BPoly
import r938_fit_the_true_radial_speed_and_the_curvature_vector_of_every_spatial_latitude_on_a_registered_wide_annulus as rings
import r938_design_the_wide_meridian_radius_from_the_two_mean_shape_fluxes_and_the_original_hard_metric_jets as ref
import r938_choose_the_actual_nonround_cap_height_and_cut_from_bounded_turning_fields_on_an_earlier_wide_shoulder as prior

gate=ref.phase.gate

def old_paths(data):
    result=[]
    for row in data['caps']:
        L=gate.a(float(row['length']));r=gate.a(float(row['cap'][1]))/5
        pts=row['held'][-1]['physical_chain']['points']
        d=[gate.norm([gate.a(Q(float(yy))-Q(float(xx))) for xx,yy in zip(X,Y)]) for X,Y in zip(pts,pts[1:])]
        def length(delta):
            ratio=[(v+2*gate.a(delta))/(2*r) for v in d]
            if any(not n<1 for n in ratio):return None
            return sum((2*r*n.asin() for n in ratio),arb(0)).upper()
        target=(L*(1-gate.a(Q(1,1000000))).sqrt()).lower()
        low,hi=Q(0),Q(1,16)
        if not length(low)<target:raise ValueError('No fixed-target obstruction at this stored chain')
        for _ in range(32):
            mid=(hi+low)/2;bound=length(mid)
            if bound is not None and bound<target:low=mid
            else:hi=mid
        result.append(dict(radius=str(r),upper=str(length(Q(0))),fixed_reference_epsilon=str((1-(length(Q(0))/L)**2).lower()),
            point_neighborhood=str(low),gap=str((target-length(low)).lower()),points=pts))
    return result

def main():
    ap=argparse.ArgumentParser()
    for k in ('config','input','out'):ap.add_argument('--'+k,required=True,type=Path)
    args=ap.parse_args();out=args.out;out.mkdir(exist_ok=True);cfg=json.loads(args.config.read_bytes());o=cfg['latitudes']
    start=time.perf_counter_ns();doc=dict(status='reading the two preceding spatial chains',old_heading_fits=0,old_clocks=0,caps=[])
    def read(slot,k):
        pin=cfg[slot][k];f=args.input/slot/pin['name'];v=f.read_bytes()
        if len(v)!=pin['bytes'] or hashlib.sha256(v).hexdigest()!=pin['sha256']:raise ValueError('Input identity changed')
        if f.suffix=='.json':return json.loads(v)
        with np.load(f,allow_pickle=False) as a:return {k:a[k] for k in a.files}
    def save():
        doc['inner_ns']=time.perf_counter_ns()-start;(out/'summary.json').write_text(json.dumps(doc,allow_nan=False)+'\n')
    def archive(name,**fields):
        f=out/name;np.savez_compressed(f,**fields);b=f.read_bytes()
        return dict(name=name,bytes=len(b),sha256=hashlib.sha256(b).hexdigest())
    save()
    try:
        ctx.prec=132;doc['prior_fixed_metric']=old_paths(read('bounded','summary'));save()
        n=read('native','samples');definition=read('native','definition');ring=50;lo=1/512
        src,_=ref.build.trace_table(n,1.,ring,lo)
        raw=n['jets'][:ring+1,:,::o['hard_stride']];G=np.moveaxis(raw,1,0).reshape(6,-1,3);LN,_,_,lk,_=prior.diam.fit.W.geometry(G)
        belt=G[0,:raw.shape[2]].copy();belt[:,2]=0.
        def axes(nr,na,shift):
            y=(1-np.cos(np.linspace(0,np.pi,nr)))/2;u=2*np.pi*(np.arange(na)+shift)/na
            return y,u
        for j,cap in enumerate(o['caps']):
            cap=list(map(float,cap));S,H,theta,h,axis,_=cap
            M=o['phase_cells'];rawcost,den,coverage=ref.phase.geom_envelope(n,cap,ring,lo,1.,M)
            item=dict(cap=cap,lengths=[],steps=[],final=[],envelope=archive(f'spatial-latitude-cap-{j}-hard-phase.npz',raw=rawcost,den=den,cap=cap))
            doc['caps'].append(item);take=None
            for L in o['lengths']:
                profile,st,design=ref.design(definition['controls'],n['t'][ring],cap,L)
                a=dict(L=L,design=design);item['lengths'].append(a)
                if design['actual_signed_mean']['strict']:save();continue
                tab=ref.phase.cells(profile,st,5,Q(1,5));ok,margin,_=ref.phase.certificate(tab,Q(0),Q(1042,100))
                a.update(full_K=ok,curvature_gap=margin)
                if not ok:save();continue
                phase,gap,ix=ref.lower_by_phase(tab,profile.bounds[1][1][0],M,rawcost,den,49)
                a.update(full_phase=phase,phase_gap=gap,offset=ix);save()
                if phase:take=(L,profile,st);break
            if take is None:continue
            L,profile,st=take;item.update(length=L,metric=archive(f'spatial-latitude-cap-{j}-metric.npz',cap=cap,length=L,metric=st,knots=profile.x))
            law=BPoly(np.array([v@st[1] for v in profile.B]).T,profile.x)
            field=rings.Field(src,cap,L,o['inner_knots'],o['modes'])
            tt,uu=np.meshgrid(np.linspace(0,theta,o['cap_rows']),np.arange(o['cap_angles'])*2*np.pi/o['cap_angles'],indexing='ij')
            Xd,Nd=prior.old.old.actual_disk(S,H,h,int(axis),tt,uu)
            fixed=(np.vstack((G[0],belt,Xd.reshape(-1,3))),np.vstack((LN,LN[:len(belt)],Nd.reshape(-1,3))))
            small=(fixed[0][::o['work_hard_stride']],fixed[1][::o['work_hard_stride']])
            kh=max(float(abs(lk).max()),float(np.sqrt(1-h*h*np.sin(theta)**2)/(S*h*np.cos(theta))))
            def make(spec):
                y,u=axes(*spec);return rings.Layout(field,y,u,law(y),law(y,1)/L,small,o['physical_B'])
            models=[make(s) for s in o['work']]
            c=np.zeros(field.size);item['dimension']=field.size
            def assess(v):
                results=[rings.quality(m.measure(v)[0]) for m in models]
                return max(el[0] for el in results),[dict(score=s,components=h) for s,h in results]
            best,det=assess(c);item['initial']=det;save()
            D0,_,J=models[0].measure(c,True);rng=np.random.default_rng(9891)
            f=rng.standard_normal(len(c));f/=np.linalg.norm(f);dt=2e-7
            plus=models[0].measure(c+dt*f)[0];minus=models[0].measure(c-dt*f)[0]
            item['directional_derivative_errors']={}
            for k in ('latitude','shear','speed','angular_shear_rate','radius','curv','metric'):
                observed=(plus[k]-minus[k])/(2*dt);prediction=J[k]@f
                item['directional_derivative_errors'][k]=[float(np.median(abs(observed-prediction))),float(max(abs(observed-prediction)))]
            del D0,J,plus,minus
            for it in range(o['steps']):
                layout=models[it%len(models)];d,stats=rings.step(layout,c,o['coef_trust']*(1-.025*it),o['row_cap'])
                record=dict(iteration=it,work=it%len(models),direction=stats,trials=[]);item['steps'].append(record)
                trial=[]
                for amp in o['amplitudes']:
                    try:
                        score,detail=assess(c+amp*d);record['trials'].append(dict(amplitude=amp,score=score,detail=detail))
                        trial.append((score,float(amp),detail))
                    except (ArithmeticError,np.linalg.LinAlgError) as e:record['trials'].append(dict(amplitude=amp,issue=str(e)))
                if trial:
                    score,amp,detail=min(trial,key=lambda e:e[0])
                    if score<best-1e-8:
                        c=c+amp*d;best=score;record['accepted']=amp
                record['controls']=archive(f'spatial-latitude-{j}-controls-{it}.npz',controls=c,cap=cap,knots=o['inner_knots'],modes=o['modes'],length=L)
                save()
            for l,layout in enumerate(o['held']):
                y,u=axes(*layout);W=field.evaluate(y,u,c);E,F,GG,kk,trans,orient=rings.geom.measurements(W)
                py=law(y)[:,None];e=W[2]/np.sqrt(GG)[:,:,None]
                cur=(W[5]-e*rings.inner(W[5],e)[:,:,None])/GG[:,:,None];shear=rings.inner(W[1],e)
                b=law(y,1)[:,None]/(L*py)+rings.inner(W[1],cur)
                drift=rings.inner(e,W[4])/np.sqrt(GG)-law(y,1)[:,None]/(L*py)
                aa_r=drift+b
                seam=[]
                for ix,hard in ((0,rings.geom.left_traces(src,lo,u,1.)),(-1,rings.geom.right_traces(cap,1.,u))):
                    goal=np.stack([hard[a,b] for a,b in ((0,0),(1,0),(0,1),(2,0),(1,1),(0,2))])
                    seam.append(abs(W[:,ix]-goal).max(axis=(1,2)).tolist())
                rec=dict(actual=prior.physical(W,y,u,fixed,kh),relative=float(rings.geom.spectral(E,F,GG,py[:,0]).max()),
                    minimum_transverse=float(trans.min()),height_azimuth_orientation=float(orient.min()),meridian_speed=float(abs(np.sqrt(E)-1).max()),
                    shear=float(abs(shear).max()),latitude=float(abs(b).max()),angular_shear_rate=float(abs(aa_r).max()),
                    log_radius_integral=np.max(np.abs(np.trapezoid(drift,y*L,axis=0))).item(),
                    maximum_log_radius=float(abs(np.log(np.sqrt(GG)/py)).max()),chain=rings.geom.chains(W[0],H/5),six=seam,
                    field=archive(f'new-wide-spatial-latitude-transport-{j}-{l}.npz',y=y,u=u,world=W,controls=c,
                                     metric=st,metric_knots=profile.x,cap=cap,length=L))
                item['final'].append(rec);save()
        doc.update(status='complete',scope='The stored nine-point bounds exclude the preceding bounded-turn worlds on their respective length-1.54 metrics. Each new spatial donor and reference undergoes a separate directed two-ended mean and full boundary phase comparison before shape development. The subsequent amplitudes, full six-field geometry, curvature, contact and latitude transport are finite original-material readings, with no inverse material map.');save()
    except BaseException as e:
        doc.update(status='partial',error=repr(e),trace=traceback.format_exc());save();raise
if __name__=='__main__':main()
