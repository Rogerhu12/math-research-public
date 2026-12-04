"""Compare two directed terminal moments with the fixed boundary metric in its original angular label."""
import argparse
from fractions import Fraction as Q
import hashlib,json,time,traceback
from pathlib import Path
import numpy as np
from flint import arb,ctx
import r938_enclose_both_terminal_radius_moments_on_the_true_arclengths_of_the_frozen_wide_bezier_pair as moment

ar,hull=moment.ar,moment.hull


def bounds(x):
    return [moment.old.lower(x),moment.old.upper(x)]


def size(q):return [q.numerator.bit_length(),q.denominator.bit_length()]


def circle(spectrum):
    # Re sum C_k exp(iku) is the actual position. Integer convolution encloses
    # its angular metric uniformly, including any retained Nyquist component.
    c=np.asarray(spectrum)[0];n=len(c)-1
    vec=[[(Q(float(w.real)),Q(float(w.imag))) for w in row] for row in c]
    den=2*max(max(a.denominator,b.denominator) for row in vec for a,b in row)
    g=[[0,0] for _ in range(2*n+1)]
    for axis in range(3):
        active=[]
        for k,row in enumerate(vec[1:],1):
            a,b=row[axis];re=-k*b*den/2;im=k*a*den/2
            if re.denominator!=1 or im.denominator!=1:raise ArithmeticError('Dyadic Fourier conversion failed')
            re,im=re.numerator,im.numerator
            if re or im:active.extend([(k,re,im),(-k,re,-im)])
        for k,x,y in active:
            for l,u,v in active:
                h=k+l
                if h>=0:g[h][0]+=x*u-y*v;g[h][1]+=x*v+y*u
    if g[0][1]:raise ArithmeticError('Nonreal mean metric')
    d=den*den;mean=Q(g[0][0],d)
    tail=Q(2*sum(abs(x)+abs(y) for x,y in g[1:]),d)
    if mean<=tail:raise ArithmeticError('Fourier enclosure includes zero angular speed')
    return ar(mean),hull(ar(mean-tail),ar(mean+tail)),dict(mean=str(mean),oscillation_upper=str(tail),
        exact_mean_bits=size(mean),angular_modes=n,zero_mode_metric_interval=bounds(ar(mean)),
        all_angles_metric_interval=[moment.old.lower(ar(mean-tail)),moment.old.upper(ar(mean+tail))])


def smyth(W,c,P,arc,N):
    if not (W>ar(Q(18,100)) and W<ar(Q(1,5)) and c>ar(Q(57,100)) and c<ar(Q(3,5))):
        raise ValueError('Wrong registered frozen Smyth data')
    w=[W];sh=[W.sinh()];ch=[W.cosh()];E=[(W/2).exp()]
    for n in range(1,N+1):
        w.append(-ar(Q(9,2))*sh[n-1]/(4*n*n))
        sh.append(sum(j*w[j]*ch[n-j] for j in range(1,n+1))/n)
        ch.append(sum(j*w[j]*sh[n-j] for j in range(1,n+1))/n)
        E.append(sum(j*w[j]*E[n-j] for j in range(1,n+1))/(2*n))
    def horner(coeff,y):
        v=arb(0)
        for a in reversed(coeff):v=v*y+a
        return v
    pref=P/(2*c);ee=(ar(Q(3,10))).exp()
    def eval_at(q):
        y=q*q/ar(Q(9,2));U=y.upper()
        if not U<1:raise ArithmeticError('Outside the Wiener disk')
        # The published contraction gives sum |w_j| <= .6 for this range of W.
        # Thus sum |E_j| <= exp(.3). Bounds hold for the entire omitted tail.
        e_tail=ee*U**(N+1);w_tail=ar(Q(3,5))*U**(N+1)
        weighted=ar(Q(3,5))*(N+1)*U**(N+1)/(1-U)**2
        F=horner([a/(2*k+1) for k,a in enumerate(E)],y)+hull(-e_tail,e_tail)
        Wq=horner(w,y)+hull(-w_tail,w_tail)
        inward=-1-horner([k*a for k,a in enumerate(w)],y)+hull(-weighted,weighted)
        return pref*q*F,pref*q*(Wq/2).exp(),inward
    lo,hi=Q(0),Q(9,5)
    if not (eval_at(ar(lo))[0]<arc and eval_at(ar(hi))[0]>arc):
        raise ArithmeticError('The stated true radial cut did not bracket')
    for _ in range(84):
        m=(lo+hi)/2;value=eval_at(ar(m))[0]
        if value<arc:lo=m
        elif value>arc:hi=m
        else:
            # dr/dq >= P exp(-.1)/(2c) by the exact radial energy inequality.
            rate=pref*(-ar(Q(1,10))).exp()
            width=moment.old.upper(abs(arc-value)/rate)
            a,b=m-Q(width),m+Q(width)
            if a>lo or b<hi:
                lo=max(lo,a);hi=min(hi,b)
            break
    q=hull(ar(lo),ar(hi));r,p,v=eval_at(q)
    return p,v,dict(q=bounds(q),radial_distance=bounds(r),p=bounds(p),v_in=bounds(v),
                    normalized_W=bounds(W),c=bounds(c),P=bounds(P),arc=bounds(arc),degree=N)


def compare(g,p):
    return dict(squared_speed_ratio=bounds(g/p**2),
        upper_metric_excess=bounds(g/ar(Q(1000001,1000000))-p**2),
        lower_metric_excess=bounds(p**2-g/ar(Q(999999,1000000))),
        outside=bool(g>ar(Q(1000001,1000000))*p**2 or g<ar(Q(999999,1000000))*p**2))


def main():
    a=argparse.ArgumentParser()
    for name in ('config','input','out'):a.add_argument('--'+name,type=Path,required=True)
    z=a.parse_args();cfg=json.loads(z.config.read_bytes());op=cfg['operator'];ctx.prec=int(op['bits'])
    z.out.mkdir(exist_ok=True);t0=time.perf_counter_ns()
    doc=dict(status='initial',old_profile_cells=0,old_through_rays=0,old_spatial_solves=0)
    def save():
        doc['inner_ns']=time.perf_counter_ns()-t0;tmp=z.out/'moments.tmp'
        tmp.write_text(json.dumps(doc,allow_nan=False)+'\n');tmp.replace(z.out/'summary.json')
    def read(k,v):
        spec=cfg[k][v];path=z.input/k/spec['name']
        if path.stat().st_size!=spec['bytes'] or hashlib.sha256(path.read_bytes()).hexdigest()!=spec['sha256']:raise ValueError('Changed '+v)
        if path.suffix=='.json':return json.loads(path.read_bytes())
        with np.load(path,allow_pickle=False) as f:return {q:f[q] for q in f.files}
    try:
        save();field=read('reference','field');hard=read('hard','field');edge=read('chart','definition')
        definition=edge
        for a,b in [('meridians','controls'),('source_knots','knots'),('W','W'),('Q','Q'),('gate','gate'),('length','length')]:
            if not np.array_equal(edge[a],field[b]):raise ValueError('Changed original integral law '+a)
        if not np.isfinite(hard['hard_right_rotated']).all():raise ValueError('Nonfinite original right trace')
        doc.update(input_metric=cfg['reference']['field'],complete_primaries=cfg['chart']['definition']);save()
        bank=read('origin','field');W=ar(Q(float(bank['w'][0])));c=ar(Q(float(bank['c'])))
        if int(bank['angle_sign'])!=1 or not np.isfinite(float(bank['travel'][-1])):raise ValueError('Wrong marked disk')
        def decimal_and_float(value):
            return hull(ar(Q(value)),ar(Q(float(value))))
        arc=decimal_and_float(op['pole_station'])-decimal_and_float(op['right_station'])
        pd,vd,record=smyth(W,c,decimal_and_float('0.37'),arc,op['degree'])
        doc.update(source={k:cfg[k]['field'] for k in ('reference','hard','origin')},registered_rims=cfg['chart']['definition'],
            analytic_registered_disk=record,old_sampled_endpoint_radius=[float(field['physical'][0,0]),float(field['physical'][-1,0])]);save()
        f0,g0,d0=circle(edge['original_left']);f1,g1,d1=circle(edge['original_right'])
        doc.update(angular_fields=[d0,d1],analytic_right_against_finite_rim=compare(g1,pd));save()
        M=moment.Moments(definition,field,cfg['sign_scale'],cfg['negative_curvature_blend'],op['arc_panels'])
        doc.update(curve_lengths=[bounds(v.total) for v in M.curves],verified_min_parameter_speeds=[
            min(moment.old.lower(s) for s in v.speed_ranges) for v in M.curves]);save()
        p,v=M.integral(op['quadrature_tolerance'],op['max_depth'])
        if not p>0:raise ArithmeticError('No positive terminal radius')
        doc.update(terminal_radius=bounds(p),terminal_slope=bounds(v),analytic_difference_radius=bounds(p-pd),
            analytic_difference_slope=bounds(v-vd),analytical_disk_on_selected_metric=compare(pd**2,p),
            finite_left_rim_on_selected_metric=compare(g0,M.p0),finite_right_rim_on_selected_metric=compare(g1,p),
            mean_right_rim_on_selected_metric=compare(f1,p),mean_left_rim_on_selected_metric=compare(f0,M.p0),
            inverse_sites=[v.inverse_calls for v in M.curves],accepted_fourth_order_and_C2_spans=M.count[:2],
            bisected_panels=M.count[2],at_depth_limit=M.unresolved,
            status='complete',scope='The terminal moment law and the analytic donor use the stored binary64 parameters as exact dyadics. The analytic angular metric is independent of the disk height and quarter turn. The finite Fourier check uses all coefficients of the two stored primary boundaries. Exact shooting roots underlying a different donor require their own parameter enclosure. A ratio outside the closed one-part-per-million interval excludes that specified rigid boundary and metric together.');save()
    except Exception as exc:
        doc.update(status='partial',error=repr(exc),traceback=traceback.format_exc());save();raise


if __name__=='__main__':main()
