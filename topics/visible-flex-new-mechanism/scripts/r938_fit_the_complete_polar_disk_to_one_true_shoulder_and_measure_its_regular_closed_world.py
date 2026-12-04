"""Fit an entire regular polar disk to one true shoulder and evaluate its physical position to both sides of the waist."""
import json,sys,time,traceback,hashlib
from pathlib import Path
from fractions import Fraction
from math import comb
import numpy as np
import r938_replace_the_entire_receiving_core_by_one_free_smooth_polar_scalar_and_a_regular_rotational_disk as d
import r938_develop_one_complete_free_polar_disk_from_its_cartesian_pole_and_join_the_true_ruled_shoulder_collar as dev
from r938_continue_the_complete_native_shoulder_spectrum_and_evaluate_all_mixed_ruling_jets_at_original_labels import NativeRuling

def info(p):
    with p.open('rb') as f:h=hashlib.file_digest(f,'sha256').hexdigest()
    return dict(name=p.name,bytes=p.stat().st_size,sha256=h)
def Q(x):return Fraction.from_float(float(x))
def exact_clock(D,c):
    q=D.degree;k=[Q(y) for y in D.coeff(c)];v=Q(D.v);k[0]=2*(q+1)*(1+v)-sum(k[1:])
    a=[sum(k[i]*(comb(q,i)*comb(q-i,j-i)*(-1)**(j-i)) for i in range(j+1)) for j in range(q+1)]
    pj=Q(D.ruling.p0)+v*(Q(D.d)+Q(D.collar));moment=sum(a[j]/(2*j+3) for j in range(q+1))
    R=pj/(moment-v);slope=1-sum(a[j]/(2*j+2) for j in range(q+1))
    if slope!=-v or min(k)<0 or k[-1]!=0 or R<=0:raise ValueError('The exact positive disk clock or common shoulder slope failed')
    pr=R*(1-sum(a[j]/((2*j+2)*(2*j+3)) for j in range(q+1)))
    if pr!=pj:raise ValueError('The radial integral did not close the actual shoulder')
    bound=max(k)/(R*pj)
    return dict(positive_k0=k[0]>0,nonnegative_controls=all(x>=0 for x in k),curvature_zero_at_open_collar=True,
        exact_end_radius=True,exact_end_slope=True,finite_native_endpoint_convention=True,R_fraction=str(R),K_at_pole_fraction=str(k[0]/R**2),
        K_upper_fraction=str(bound),K_upper_out=float(np.nextafter(float(bound),np.inf)),radius_at_join_fraction=str(pj))
def main():
    cfg=json.loads(Path(sys.argv[1]).read_bytes());tmp,out=map(Path,sys.argv[2:4]);out.mkdir(exist_ok=True);o=cfg['disk']
    start=time.perf_counter_ns();doc=dict(status='entered',old_two_ended_poisson=0,old_two_ended_fits=0,old_polar_disk_sources=0,
        old_developments=0,new_poisson=0,new_disk_lp=0,new_trial_amplitudes=0,new_acceptances=0,history=[])
    def save():
        doc['inner_ns']=time.perf_counter_ns()-start;p=out/'summary.tmp';p.write_text(json.dumps(d.old.spatial.plain(doc),allow_nan=False)+'\n');p.replace(out/'summary.json')
    try:
        save();paths={k:tmp[v['name']] for k,v in cfg['input_objects'].items()}
        for k,p in paths.items():
            if info(p)!=cfg['input_objects'][k]:raise ValueError('Changed true shoulder data '+k)
        with np.load(paths['native'],allow_pickle=False) as z:cloud=(z['X'][::72],z['N'][::72]);P0=float(z['P'])
        with np.load(paths['state'],allow_pickle=False) as z:ruling=NativeRuling.restore(z)
        if abs(P0-ruling.p0-ruling.v*o['flat_distance'])>1e-13:raise ValueError('Different registered physical cut')
        F=d.Disk(ruling,o);c=np.zeros(F.nc)
        endpoints=[F.d,F.d+F.collar+o['physical_blend_width']]
        # At fixed native angle, z/r=(1-a/r)/(1+beta²) is monotone in physical distance.
        # The extrema at these two distances therefore cover the distance interval at each listed native label.
        jac=[]
        theta=2*np.pi*(np.arange(1024)+.379)/1024
        for ds in endpoints:
            _,jj=ruling.base_map(ds,theta);jac.append(float(jj.min()))
        if min(jac)<=0:raise ValueError('The original material ruling folds on the chosen true collar')
        doc['further_ruled_range']=dict(physical_endpoints=endpoints,native_angles=1024,sampled_endpoint_jacobian_min=jac)
        def layout(r):
            nr,nu,h=r;x=d.radial_grid(np.r_[np.sqrt(np.unique(F.knots)),(np.arange(nr)+h)/nr,1-np.geomspace(.0002,.08,13)])
            return d.Samples(F,x,d.TAU*(np.arange(nu)+h)/nu)
        work=[layout(a) for a in o['work']];reports=lambda z:[d.evaluate(g,z) for g in work]
        def state(z,name):
            p=out/name;F.save(p,z);return info(p)
        before=reports(c);doc.update(first=before,basis=[F.nr,len(F.modes),F.degree-1,2],origin=F.O,
            initial_clock=exact_clock(F,c),initial_state=state(c,'initial-one-shoulder-and-free-regular-pole.npz'))
        gr=work[0];data=gr.physical(c);eps=1e-20;ex=[]
        for i in range(F.na,F.nc):
            z=c.astype(complex);z[i]+=1j*eps;D=gr.raw(z)
            ex.append({k:D[k].imag/eps for k in ('h2','L','M','N','K')})
        ix=np.linspace(0,len(gr.x)-1,17).round().astype(int);iu=(ix*13+1)%len(gr.u)
        jac=d.rows(gr,c,data,ex,ix,iu);rng=np.random.default_rng(o['derivative_seed']);vec=rng.normal(size=F.nc);vec/=np.linalg.norm(vec)
        plus=gr.physical(c+1e-6*vec);minus=gr.physical(c-1e-6*vec)
        doc['jacobian_check']={}
        for i,k in enumerate(('E','h2','small','large','K')):
            cols=np.zeros_like(iu) if k=='K' else iu
            hit=(plus[k][ix,cols]-minus[k][ix,cols])/(2e-6)
            if k in ('small','large'):
                good=abs(data['large'][ix,iu]-data['small'][ix,iu])>1e-6
            else:good=np.ones(len(ix),bool)
            doc['jacobian_check'][k]=float(np.max(abs(hit-jac[i]@vec)[good])) if any(good) else None
        v=d.poisson(gr,c);po=dict(trials=[]);doc['new_poisson']=1;best=d.old.score(before);pick=None
        p=out/'first-free-disk-weak-poisson-direction.npz';np.savez_compressed(p,base=c,delta=v);po['direction']=info(p)
        for a in o['poisson_factors']:
            z=c+a*v;rr=reports(z);v0=d.old.score(rr);po['trials'].append(dict(rate=a,merit=v0))
            if v0<best-o['gain']:best=v0;pick=(a,z)
        if pick:po['rate'],c=pick
        po['state']=state(c,'accepted-free-pole-poisson-input.npz');doc['poisson']=po;save()
        print('FREE_POLAR_DISK_INITIAL',json.dumps(d.old.spatial.plain({k:doc[k] for k in ('first','basis','initial_clock','jacobian_check','poisson')})),flush=True)
        for i in range(o['iterations']):
            v,rec=d.direction(F,work,c);doc['new_disk_lp']+=1;row=dict(step=i,linear=rec,trials=[]);doc['history'].append(row);save()
            if v is None:break
            p=out/('free-pole-and-radius-direction-%02d.npz'%i);np.savez_compressed(p,base=c,delta=v);row['direction']=info(p)
            base=best=d.old.score(rec['base']);which=None
            for a in o['factors']:
                z=c+a*v;doc['new_trial_amplitudes']+=1
                if np.min(F.coeff(z))<0:row['trials'].append(dict(rate=a,positive_clock=False));save();continue
                rr=reports(z);val=d.old.score(rr);row['trials'].append(dict(rate=a,merit=val,metrics=rr))
                if val<best-o['gain']:which=(a,z,rr);best=val
                save()
            if which:
                a,c,rr=which;row.update(accepted=True,rate=a,state=state(c,'accepted-free-pole-disk-%02d.npz'%i));doc['new_acceptances']+=1
            else:row['accepted']=False
            print('FREE_POLAR_DISK_STEP',json.dumps(d.old.spatial.plain(dict(index=i,rate=row.get('rate'),base=base,score=best,fields=which[2] if which else rec['base']))),flush=True);save()
            if not which:break
        doc.update(selected=state(c,'selected-entire-one-shoulder-free-polar-disk.npz'),selected_clock=exact_clock(F,c),scalar_held=[],world=[])
        for r in o['scalar_held']:doc['scalar_held'].append(d.evaluate(layout(r),c))
        print('FREE_POLAR_DISK_SELECTED',json.dumps(d.old.spatial.plain({k:doc[k] for k in ('selected','selected_clock','scalar_held')})),flush=True);save()
        for i,r in enumerate(o['world_layouts']):
            report,fields=dev.measure(F,c,*r,cloud);p=out/('entire-regular-scalar-polar-world-%d.npz'%i)
            np.savez_compressed(p,**fields);report['field']=info(p);doc['world'].append(report);save()
            print('FREE_POLAR_DISK_WORLD',json.dumps(d.old.spatial.plain(report)),flush=True)
        doc.update(status='complete',scope='The only original physical donor is the ruled shoulder and its open continuation. The new disk has one common smooth Cartesian pole, an independently variable polar curvature and height, a complete positive rotational metric and all ordered normal-ball samples on its reflected spatial pair. No old upper cap, upper Cauchy data or old upper pose was used. Formula-level smoothness at the pole and literal collar identity are distinct from finite quadrature of the world, comparison of its target metric, ray curvature and full reach.');save()
    except BaseException as e:
        doc.update(status='partial',error=repr(e),traceback=traceback.format_exc());save();raise
    finally:print('FREE_POLAR_DISK_FINAL',json.dumps(d.old.spatial.plain({k:doc[k] for k in ('status','new_poisson','new_disk_lp','new_trial_amplitudes','new_acceptances','selected','inner_ns') if k in doc})),flush=True)
if __name__=='__main__':main()
