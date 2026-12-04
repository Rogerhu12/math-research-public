"""Use the two already closed larger-waist mirror pairs to restore signed latitude geometry on each true turning span."""
import hashlib
import json
import sys
import time
import traceback
from pathlib import Path

import numpy as np
from scipy.interpolate import BSpline
from r938_construct_both_signed_mirror_meridians_and_their_common_signed_gauss_radius_for_the_larger_marked_waist import gauss, quarter
from r938_isolate_both_sides_of_each_actual_meridian_turn_before_the_signed_clock_reaches_its_hard_opening import Radius


def plain(o):
    if isinstance(o,dict):return {k:plain(v) for k,v in o.items()}
    if isinstance(o,(list,tuple)):return [plain(v) for v in o]
    if isinstance(o,np.ndarray):return o.tolist()
    if isinstance(o,np.generic):return o.item()
    return o


def geometry(clock,x,order):
    u,w=gauss(order);mesh=np.unique(np.r_[x,clock.micro]);a=mesh[:-1,None];h=np.diff(mesh)[:,None]
    y=a+h*u;th=np.stack([f(y)-f(0.) for f in clock.theta],axis=2)
    mat=np.stack((np.cos(th),np.sin(th)),axis=3)
    integ=clock.L*np.einsum('sjia,sj->sia',mat,h*w)
    cum=np.concatenate((np.zeros_like(integ[:1]),np.cumsum(integ,axis=0)))
    return dict(pos=cum[np.searchsorted(mesh,x)],theta=np.stack([f(x)-f(0.) for f in clock.theta],axis=1))


def diagnostic(C,A,q,w,slack):
    P=A['P'];rho=A['rho'];r=C.r;weights=np.array([1,r,1,r])[:,None]
    x=A['x'];pp=P[1:]/rho[1:];actual=r*max(np.max(abs(A['n'])),np.max(abs(A['ell'])))-1
    K=A['K'];prod=np.prod(A['n'],axis=1);bad=(prod<0)&(K>0)
    e=(A['ell']*A['n']-K[:,None])
    truepeak=np.max(weights*q,axis=1)
    # Separate the hemisphere-wide B budget at all K from the sharper signed elliptic center.
    free=quarter(dict(A,K=np.zeros_like(K)),r)
    return dict(merit=float(max(np.max(truepeak),actual,0)),quarter_max=q.max(axis=1),quarter_x=x[1:][np.argmax(q,axis=1)],
        maximum_frame_excess_with_unrestricted_shape=free.max(axis=1),worst_open_positive_K=float(np.max(K[bad])) if np.any(bad) else 0.,
        actual_radius_end=[P[-1]-C.Pj,A['v'][-1]+C.vj],minimum_P_over_rho=float(np.min(pp)),
        shape_excess=actual,meridian_bernstein_excess=C.meridian_bernstein_excess,
        bernstein_shape_slack_length=slack,bernstein_shape_residual=float(np.max(C.shape@np.r_[w,1.])),
        bernstein_radius_residual=float(np.max(C.domain@np.r_[w,1.])),maximum_gauss_product_error=float(np.max(abs(e))),
        signed_K_range=[float(K.min()),float(K.max())],signed_ell_range=[A['ell'].min(axis=0),A['ell'].max(axis=0)])


def rootsites(C,w):
    ratio=[]
    for a,b,l,h in zip(C.knots[:-1],C.knots[1:],w[:-1],w[1:]):
        if l*h<0:ratio.append(a+(b-a)*l/(l-h))
    edges=np.unique(np.r_[0,1,C.micro,ratio]);delta=np.diff(edges)
    return np.unique(np.r_[edges,edges[:-1]+.0003*delta,edges[1:]-.0003*delta,(edges[1:]+edges[:-1])/2])


def main():
    cfg=json.loads(Path(sys.argv[1]).read_text());d=cfg['operator'];source=Path(sys.argv[2]);out=Path(sys.argv[3]);out.mkdir(exist_ok=True)
    start=time.perf_counter_ns();doc=dict(status='entered',cases=[])
    def save():
        doc['inner_ns']=time.perf_counter_ns()-start;t=out/'next.json'
        t.write_text(json.dumps(plain(doc),allow_nan=False)+'\n');t.replace(out/'summary.json')
    def log(k,v):print('TURNING_SPAN_POLAR_RADIUS',k,json.dumps(plain(v),allow_nan=False),flush=True)
    def arc(name,**kw):
        f=out/name;np.savez_compressed(f,**kw)
        with f.open('rb') as g:sha=hashlib.file_digest(g,'sha256').hexdigest()
        return dict(name=f.name,bytes=f.stat().st_size,sha256=sha)
    try:
        save();ret=[]
        for filename,sha,which in d['saved_fits']:
            path=source/filename
            with path.open('rb') as io:assert hashlib.file_digest(io,'sha256').hexdigest()==sha
            with np.load(path) as a:raw={k:a[k] for k in a.files}
            nw=len(raw['omega_controls']);origin=BSpline(np.r_[np.zeros(3),np.linspace(0,1,nw-2),np.ones(3)],raw['omega_controls'],3)
            for band in d['negative_intervals'][str(which)]:
                index=len(doc['cases']);row=dict(index=index,source=which,negative_band=band);doc['cases'].append(row)
                C=Radius(raw,d['controls'],d['subdivide'],band)
                got=C.fit(origin(C.knots))
                row.update(fit_status=C.fit_status,root_stations=C.turn_roots,near_end_knots=C.knots[-8:],near_end_bounds=C.bounds[-8:],last_sign_cells=C.sign_cells[-8:])
                if got is None:
                    row.update(status='no_feasible_clock');log('failed',row);save();continue
                w,slack=got;row['fit_object']=arc(f'joint-polar-span-fit-{index:02}.npz',w=w,knots=C.knots,turn_controls=raw['turn_controls'],
                    R=C.L,H=C.H,r=C.r,source_parameters=raw['parameters'],source_index=which,negative_band=band)
                x=np.unique(np.r_[np.linspace(0,1,d['work_points']),rootsites(C,w)])
                g=geometry(C,x,12);A,q=C.physical(x,w,g);info=diagnostic(C,A,q,w,slack);row['first']=info;row['steps']=[];save()
                for it,tr in enumerate(d['trust']):
                    dw,obj=C.quarter_step(x,g,w,slack,tr,d['shape_reserve'])
                    step=dict(trust=tr,linear=obj,amplitudes=[]);row['steps'].append(step)
                    step['direction_file']=arc(f'joint-polar-span-direction-{index:02}-{it}.npz',w=w,direction=dw,knots=C.knots)
                    if obj is None or max(abs(dw))<1e-9:break
                    accepted=False
                    for f in d['amplitudes']:
                        cand=w+f*dw
                        # Every actual crossing of the new piecewise-linear omega joins the new field read.
                        xt=np.unique(np.r_[x,rootsites(C,cand)]);geom=geometry(C,xt,12);AA,qq=C.physical(xt,cand,geom)
                        outm=diagnostic(C,AA,qq,cand,slack)
                        step['amplitudes'].append(dict(factor=f,measured=outm['merit'],quarters=outm['quarter_max']))
                        if outm['merit']<info['merit']-2e-7:
                            w=cand;x=xt;g=geom;info=outm;accepted=True;break
                    if not accepted:break
                row['status']='returned';row['last']=info
                xt=np.unique(np.r_[0.,1.,(np.arange(d['held_points'])+.371)/d['held_points'],rootsites(C,w)])
                geom=geometry(C,xt,19);A,q=C.physical(xt,w,geom);he=diagnostic(C,A,q,w,slack)
                E=np.column_stack((A['pos'][-1,:,0],C.H-A['pos'][-1,:,1]))-raw['hard_X']
                he.update(endpoint_position_residual=E,hard_ell_residual=A['ell'][-1]-raw['hard_ell'],
                    shape_control_count=C.count,microcells=len(C.micro)-1,full_two_moment_residual=C.E@w-C.e,
                    exact_zero_segments=int(np.sum((w[:-1]==0)&(w[1:]==0))))
                row['held']=he
                row['returned']=arc(f'joint-polar-span-held-{index:02}.npz',w=w,knots=C.knots,turn_controls=raw['turn_controls'],r=C.r,
                    R=C.L,H=C.H,source_parameters=raw['parameters'],hard_X=raw['hard_X'],hard_n=raw['hard_n'],hard_ell=raw['hard_ell'],
                    hard_metric=raw['hard_metric'],negative_band=band,quarter=q,**A)
                ret.append((he['merit'],index));save()
                log('held',dict(index=index,source=which,band=band,**he,object=row['returned']))
        doc['status']='complete';doc['ranked']=sorted(ret);save()
        log('counts',dict(total=len(doc['cases']),returned=len(ret),best=sorted(ret)[:3]))
    except BaseException as e:
        doc.update(status='partial',error=repr(e),traceback=traceback.format_exc());save();raise


if __name__=='__main__':
    main()
