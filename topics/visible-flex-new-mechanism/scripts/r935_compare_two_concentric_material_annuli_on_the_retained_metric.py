"""Compare two genuine annular volumes on the already selected material.

The public job reports its floating survey and directed finite-coefficient
certificate separately. The current physical controls do not define a new g.
"""
import argparse
import hashlib
import json
import time
from fractions import Fraction as Q
from pathlib import Path

import numpy as np
from mpmath import iv
from scipy.integrate import cumulative_simpson
from r935_free_rotational_profile_on_an_annulus_between_two_actual_planar_ports import signature
from r935_move_oblique_middle_lines_on_the_retained_rounded_annulus import restore
from r935_bound_the_retained_metric_area_and_radial_distance_per_cell import Profile, Box, down, up


def rank_windows(length, area, pole, eta, tau, pad, widths, gaps):
    s=pole+np.r_[0.,np.cumsum(length)]
    v=np.r_[0.,np.cumsum(area)]
    km,kp=np.sqrt(1-eta),np.sqrt(1+eta)
    candidates=[]
    for ei in widths:
        for li in widths:
            for gap in gaps:
                count=len(s)-ei-li-gap
                if count<1:continue
                i=np.arange(count);k=i+ei;j=k+gap;l=j+li
                a=kp*(s[i]+pad);b=km*s[k];c=km*s[j];d=kp*(s[l]+pad)
                dt=(c+d-a-b)/(2*tau)
                with np.errstate(over='ignore',invalid='ignore',divide='ignore'):
                    model=(np.cosh(dt)+np.sinh(dt)/np.tanh((a+b)/(2*tau)))*np.sinh((d-c)/(2*tau))/np.sinh((b-a)/(2*tau))
                    score=(1-eta)*(v[l]-v[j])/((1+eta)*(v[k]-v[i])*model)
                good=(b>a)&(d>c)&np.isfinite(score)
                if not np.any(good):continue
                h=int(np.argmax(np.where(good,score,-np.inf)))
                candidates.append((float(score[h]),int(i[h]),int(k[h]),int(j[h]),int(l[h])))
    return sorted(candidates,reverse=True)


def I(x):
    x=Q(x)
    return iv.mpf(x.numerator)/x.denominator


def outward(x):
    # The endpoints printed here are outward dyadics; all ratios are positive.
    return [str(Q.from_float(float(down(float(x.a))))),str(Q.from_float(float(up(float(x.b)))))]


def interval_sum(z,i,j):
    lower=sum((Q.from_float(float(v)) for v in z.lo[i:j]),Q(0))
    upper=sum((Q.from_float(float(v)) for v in z.hi[i:j]),Q(0))
    return iv.mpf([I(lower).a,I(upper).b])


def witness(stations,L,A,ix,pole,eta,tau,pad):
    _,i,k,j,l=ix
    km=iv.sqrt(1-I(eta));kp=iv.sqrt(1+I(eta));t=I(tau);pad=I(pad)
    S=I(pole)+interval_sum(L,0,i)
    u=interval_sum(L,i,k);v=interval_sum(L,k,j);w=interval_sum(L,j,l)
    early=interval_sum(A,i,k);late=interval_sum(A,j,l)
    # Keep the common pole distance correlated. In a width it is only
    # multiplied by k_plus-k_minus. In the difference of means it cancels.
    we=km*u-(kp-km)*S-kp*pad
    wl=kp*w+(kp-km)*(S+u+v)+kp*pad
    base=((kp+km)*S+km*u+kp*pad)/(2*t)
    offset=(kp*u+(kp+km)*v+kp*w)/(2*t)
    rec=dict(indices=[i,k,j,l],material_y_approx=stations[[i,k,j,l]].tolist(),
             early_width=outward(we),pole_distance=outward(S),early_area_divided_by_2pi=outward(early),
             late_area_divided_by_2pi=outward(late),u_v_w=[outward(x) for x in (u,v,w)])
    if float(we.a)<=0 or float(early.a)<=0 or float(base.a)<=0:
        return {**rec,'strict_reversal':False}
    def sinh(x):return (iv.exp(x)-iv.exp(-x))/2
    def cosh(x):return (iv.exp(x)+iv.exp(-x))/2
    # Monotonic coth, evaluated at separate endpoints of its one argument.
    def coth(x):
        return 1+2/(iv.exp(2*x)-1)
    cb=iv.mpf([coth(base.b).a,coth(base.a).b])
    ratio=(cosh(offset)+cb*sinh(offset))*sinh(wl/(2*t))/sinh(we/(2*t))
    margin=(1-I(eta))*late-(1+I(eta))*early*ratio
    return {**rec,'model_late_over_early':outward(ratio),'excess_area_divided_by_2pi':outward(margin),
            'strict_reversal':bool(float(margin.a)>0)}


def floating_profile(P,fixed,ny):
    y=np.linspace(0,1,ny+1)
    M=np.concatenate([P.frozen(seg,fixed) for seg in np.array_split(y,(ny+24)//24)])
    d=np.sqrt(M[:,1,1]);m=np.sqrt(M[:,0,0]-M[:,0,1]**2/M[:,1,1])
    s=cumulative_simpson(m,x=y,initial=0.);v=cumulative_simpson(m*d,x=y,initial=0.)
    return y,np.diff(s),np.diff(v)


def run(cfg,root,out):
    t0=time.perf_counter_ns()
    def write():
        (out/'summary.json').write_text(json.dumps(doc,sort_keys=True,allow_nan=False,indent=2)+'\n')
    prev=json.loads((root/'summary.json').read_text());routes=json.loads((root/'routes.json').read_text())['routes']
    desc=prev['reference']['descriptor'];tag=prev['reference']['sha256']
    if prev['identity']!=cfg['parent_identity'] or signature(desc)!=tag or tag!=cfg['target']:
        raise ValueError('wrong original frozen descriptor')
    q=np.array([float.fromhex(v) for v in desc['coefficients_hex']]);P=restore(desc['body'],routes)
    if P.cfg['route']!='bearing':raise ValueError('unexpected retained physical model')
    doc=dict(identity=cfg['identity'],fixed_descriptor=desc,original_target=tag,certificate_target='reconstructed literal finite Bernstein/Fourier coefficients plus the reported componentwise envelope',
             absolute_half_width_per_real_or_imaginary_coefficient=cfg['absolute_half_width_per_real_or_imaginary_coefficient'],
             pre_interpolation_meridian_exclusion=False,original_parent_table_hash_was_archived=False,
             original_parent_bitwise_reconstruction_verified=False,
             table_sha256=hashlib.sha256(np.ascontiguousarray(P.table.poly.c).tobytes()).hexdigest(),
             radial_knots_sha256=hashlib.sha256(np.ascontiguousarray(P.table.poly.x).tobytes()).hexdigest(),
             floating_survey=[],directed_levels=[],any_finite_model_exclusion=False,complete_flex_qualification=False)
    eta=Q(cfg['tolerance']);tau=Q(cfg['reach_lower']);pad=2*sum((Q.from_float(float(v[3])) for v in P.cfg['marks']),Q(0))
    sides=[('inner',Q.from_float(float(P.a)),Q(0)),('outer',Q.from_float(float(P.b))+Q.from_float(float(P.cfg['side_arclength'])),pad)]
    edges,ls,areas=floating_profile(P,q,cfg['screen_cells'])
    for side,p0,ep in sides:
        sl=slice(None) if side=='inner' else slice(None,None,-1)
        ranked=rank_windows(ls[sl],areas[sl],float(p0),float(eta),float(tau),float(ep),cfg['screen_widths'],cfg['screen_gaps'])
        best=ranked[0]
        rec=dict(pole=side,best_ratio=best[0],material_y=edges[sl][list(best[1:])].tolist(),
                 bridge_length=float(sum(ls)),bridge_area_divided_by_2pi=float(sum(areas)))
        doc['floating_survey'].append(rec);print('floating',rec,flush=True)
    write()
    bounds=Profile(P,q,float(cfg['absolute_half_width_per_real_or_imaginary_coefficient']))
    for depth in cfg['depths']:
        stamp=time.perf_counter_ns();entry=dict(depth=depth,poles=[])
        try:
            edges,lb,ab=bounds.cells(depth)
        except ArithmeticError as exc:
            entry['unresolved']=str(exc);doc['directed_levels'].append(entry);write();continue
        if np.any(lb.lo<=0) or np.any(ab.lo<=0):raise ArithmeticError('positive radial or area density lost')
        scale=(1<<depth)
        widths=sorted(set([1,2,3]+[i*scale for i in cfg['base_widths']]))
        gaps=sorted(set([0,1]+[i*scale for i in cfg['base_gaps']]))
        for side,p0,ep in sides:
            sl=slice(None) if side=='inner' else slice(None,None,-1)
            L=lb[sl];A=ab[sl];Y=edges[sl]
            ranked=rank_windows((L.lo+L.hi)/2,(A.lo+A.hi)/2,float(p0),float(eta),float(tau),float(ep),widths,gaps)
            # Seed with the independent frozen-metric survey and with the
            # interval-midpoint survey. Directed comparisons pick the winner.
            from_survey=next(v for v in doc['floating_survey'] if v['pole']==side)
            idx=[int(np.argmin(abs(Y-z))) for z in from_survey['material_y']]
            seeds=([(0.,*idx)] if idx[0]<idx[1]<=idx[2]<idx[3] else [])+ranked[:cfg['enclosed_windows_per_pole']]
            seen=set();best=None;score=float('-inf')
            for candidate in seeds:
                if candidate[1:] in seen:continue
                seen.add(candidate[1:]);rec=witness(Y,L,A,candidate,p0,eta,tau,ep)
                if 'excess_area_divided_by_2pi' not in rec:continue
                val=float(Q(rec['excess_area_divided_by_2pi'][0]))
                if val>score:score=val;best=rec
                if rec['strict_reversal']:break
            entry['poles'].append(dict(pole=side,best=best,windows_checked=len(seen)))
            if best and best['strict_reversal']:doc['any_finite_model_exclusion']=True
        entry['exclusive_enclosure_ns']=time.perf_counter_ns()-stamp
        doc['directed_levels'].append(entry);doc['total_science_ns']=time.perf_counter_ns()-t0;write()
        print('directed',depth,[(r['pole'],None if r['best'] is None else (r['best']['strict_reversal'],r['best']['material_y_approx'],r['best']['excess_area_divided_by_2pi'])) for r in entry['poles']],flush=True)
        if doc['any_finite_model_exclusion']:break
    doc['total_science_ns']=time.perf_counter_ns()-t0;write()
    print('final',doc['original_target'],doc['table_sha256'],doc['any_finite_model_exclusion'],doc['total_science_ns'],flush=True)


if __name__=='__main__':
    parser=argparse.ArgumentParser()
    for name in ('config','parent','output'):parser.add_argument('--'+name,type=Path,required=True)
    args=parser.parse_args();args.output.mkdir(parents=True,exist_ok=True)
    run(json.loads(args.config.read_text()),args.parent,args.output)
