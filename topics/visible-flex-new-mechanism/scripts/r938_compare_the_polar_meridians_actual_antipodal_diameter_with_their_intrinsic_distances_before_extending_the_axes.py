"""Read the conserved-radius meridians themselves against their attained diameter, curvature and intrinsic distance."""
from fractions import Fraction as Q
from math import isqrt
import hashlib,json,sys,time,traceback
from pathlib import Path
import numpy as np
def rat(x):return Q.from_float(float(x))
def floor_sqrt(x):
    unit=2**62
    return Q(isqrt((x.numerator*unit**2)//x.denominator),unit)
def sin_lower(x):
    return x*(1+x*x*(-Q(1,6)+x*x*(Q(1,120)-x*x/Q(5040))))
def main():
    cfg=json.loads(Path(sys.argv[1]).read_text());tmp,out=map(Path,sys.argv[2:4]);out.mkdir(exist_ok=True)
    start=time.perf_counter_ns();doc=dict(status='entered',old_clock_fits=0,old_axis_fits=0,old_world_fields=0,cases=[])
    def emit(k,r):print(k,json.dumps(r,allow_nan=False),flush=True)
    def save():
        doc['inner_ns']=time.perf_counter_ns()-start;(out/'summary.json').write_text(json.dumps(doc,allow_nan=False)+'\n')
    try:
        save();eps=Q(1,10**6);stretch=floor_sqrt(1-eps)
        for case in cfg['cases']:
            def read(k):
                v=cfg['input_objects'][k];p=tmp/v['name']
                with p.open('rb') as f:
                    if p.stat().st_size!=v['bytes'] or hashlib.file_digest(f,'sha256').hexdigest()!=v['sha256']:raise ValueError('Changed polar archive')
                return np.load(p)
            with read(case[0]) as f:H=float(f['H']);B=float(f['B'])
            with read(case[1]) as f:s=f['s'];p=f['pos'];n=f['n'];ell=f['ell']
            z=H-p[:,:,1];radii=np.hypot(p[:,:,0],z);i,axis=np.unravel_index(np.argmax(radii),radii.shape)
            rv=rat(p[i,axis,0]);zv=rat(H)-rat(p[i,axis,1]);Dlow=2*floor_sqrt(rv*rv+zv*zv);r=Dlow/10
            kr=np.maximum(n,ell);ii,ka=np.unravel_index(np.argmax(kr),kr.shape)
            rec=dict(held_source=case[1],diameter_lower_rational=str(Dlow),diameter_lower=float(Dlow),diameter_witness=[int(axis),int(i),float(s[i]),float(rv),float(zv)],
                permitted_curvature_max=10/float(Dlow),measured_curvature=float(kr[ii,ka]),actual_n_peaks=n.max(axis=0).tolist(),
                curvature_witness=[int(ka),int(ii),float(s[ii]),float(n[ii,ka]),float(ell[ii,ka])],
                diameter_times_curvature=float(Dlow)*float(kr[ii,ka]),hard_chord_paths=[])
            delta=(s[None,:]-s[:,None])*float(stretch);r0=float(r)
            for j in (0,1):
                dd=p[None,:,j,:]-p[:,None,j,:];dist=np.linalg.norm(dd,axis=-1)
                valid=(delta>0)&(delta<3.0*r0)
                diff=np.where(valid,2*r0*np.sin(delta/(2*r0))-dist,-np.inf)
                ia,ib=np.unravel_index(np.argmax(diff),diff.shape)
                ds=rat(s[ib])-rat(s[ia]);dx=[rat(w)-rat(v) for v,w in zip(p[ia,j],p[ib,j])]
                cs=sum(t*t for t in dx);cupper=floor_sqrt(cs)+Q(1,2**62)
                def excess(tol):
                    rr=r-tol/5
                    if rr<=0:return -Q(1)
                    t=stretch*ds/(2*rr)
                    if not 0<t<Q(39,25):return -Q(1)
                    return 2*rr*sin_lower(t)-cupper-2*tol
                g=excess(Q(0));lo=Q(0);hi=Q(1,64)
                if g>0:
                    for k in range(32):
                        m=(lo+hi)/2
                        if excess(m)>0:lo=m
                        else:hi=m
                rr=dict(axis=j,stations=[int(ia),int(ib)],physical_stations=[float(s[ia]),float(s[ib])],length=float(ds),
                    chord_upper=float(cupper),necessary_chord_gap_lower=float(g),strict_gap_fraction=str(g),
                    simultaneous_world_position_error_allowed=float(lo),tolerance_fraction=str(lo),excludes_one_ppm=bool(g>0),
                    point_coordinates=[[float(v) for v in p[k,j]] for k in (ia,ib)])
                rec['hard_chord_paths'].append(rr)
            doc['cases'].append(rec);emit('SAVED_POLAR_DIAMETER_DISTANCE',rec);save()
        doc['status']='complete';save()
    except BaseException as e:
        doc.update(status='partial',error=repr(e),traceback=traceback.format_exc());save();raise
    finally:emit('SAVED_POLAR_DIAMETER_FINAL',dict(status=doc['status'],inner_ns=doc['inner_ns']))
if __name__=='__main__':main()
