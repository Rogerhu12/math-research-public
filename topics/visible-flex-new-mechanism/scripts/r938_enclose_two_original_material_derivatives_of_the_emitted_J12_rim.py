"""Whole-circle derivative errors for the identical 1025 physical J12 coefficients.

Use the true mass-strip bound, the stored displaced-contour heights of the
finite mass primitive, and the true real-axis error. No Fourier samples,
evolution, repeated contour transforms or frame integration are needed.
"""
import argparse
import json
import math
import time
import traceback
from fractions import Fraction
from pathlib import Path

from flint import arb, ctx
import r938_bound_the_true_J12_outlet_in_its_own_local_material_coordinate as local


rim = local.rim
upper = local.upper
ZERO = arb(0)
ONE = arb(1)
DEGREE = 1024


def strip_sup(series, width):
    # Each stored positive mode is one bilateral coefficient. Both fields
    # are real on the axis, hence the pair is bounded by 2 |c_j| cosh(2js).
    return upper(sum((2 * abs(c) * (2 * j * width).cosh()
                      for j, c in enumerate(series[1:], 1)), abs(series[0])))


def decay_moments(b, first):
    """Sum of (2j)^h exp(-2jb) for j>=first and h=0..3."""
    e = (-2 * b).exp()
    d = -(-2 * b).expm1()
    powers = (1 / d, e / d**2, e * (1 + e) / d**3, e * (1 + 4 * e + e**2) / d**4)
    initial = (-2 * first * b).exp()
    return [upper(initial * 2**h * sum(math.comb(h, i) * first**(h-i) * powers[i]
                                      for i in range(h+1))) for h in range(4)]


def compare(cfg, parent_dir, out, doc, save):
    old, field, end, last = local.load(parent_dir, cfg['parent'])
    selected = cfg['localized']
    localized_path = parent_dir / 'localized-summary.json'
    if local.metadata(localized_path) != dict(name=localized_path.name, bytes=selected['summary_bytes'],
                                              sha256=selected['summary_sha256']):
        raise ValueError('Different registered true-error certificate')
    loc = json.loads(localized_path.read_bytes())
    if (loc['certified_quarter_cells'] != 2048 or loc['original_fourier_release'] != old['registered_Fourier_file']
            or Fraction(loc['target_t']) != end or len(loc['intersection_uniform_error']) != 3):
        raise ValueError('Different physical rim or field ordering')
    lat = rim.Latitude(field, end, 0)
    data = last['upper']
    V, d, du = (local.receipt_upper(data[k]) for k in ('V', 'logmass', 'du'))
    eps = list(map(local.receipt_upper, loc['intersection_uniform_error']))
    if not V > 0 or not d >= 0 or not du >= 0 or not all(e > 0 for e in eps):
        raise ValueError('Expected strictly positive issued comparison and errors')
    coset, ys = lat.hat
    scale = lat.p**2 * lat.q
    zset = [v / scale for v in ys]
    fields = (coset, zset)
    wide = rim.ap(Fraction(92, 1000))
    # The analytic theorem gives each TRUE H=C,Z a supremum <=61 at wide.
    rates = [((61 + strip_sup(series, wide)) / V).log() / wide for series in fields]
    if not all(rate > 0 for rate in rates):
        raise ArithmeticError('Unexpected three-lines slope')
    round_alias = [local.receipt_upper(row['coefficient_error_including_rounding'])
                   + local.receipt_upper(row['interpolation_alias']) for row in old['three_trace_error']]
    if [row['quantity'] for row in old['three_trace_error']] != ['l', 'm', 'n']:
        raise ValueError('Changed released component order')

    contours = []
    for row in old['contours']:
        if not row['positive']:
            continue
        s = rim.ap(Fraction(row['shift']))
        nominal_height = arb(float(row['lower_display']))
        if not (0 < s and s < wide and nominal_height > 0):
            raise ValueError('Unexpected stored contour')
        c, z = (strip_sup(series, s) for series in fields)
        ec, ez = (upper(V * (rate*s).exp()) for rate in rates)
        integral_ec = V * (rates[0]*s).expm1() / rates[0]
        height_loss = upper((d.exp()*integral_ec + d.expm1()*s*c) / lat.J)
        b = local.finite(nominal_height - height_loss).lower()
        m = [upper(x / lat.J) for x in (1/lat.p, lat.q*z, lat.pp*(z*z+c*c))]
        inc = (ZERO, lat.q * ez, lat.pp * (ez*(2*z+ez)+ec*(2*c+ec)))
        eg = [upper(d.expm1()*nom+d.exp()*delta/lat.J) for nom, delta in zip(m,inc,strict=True)]
        contours.append(dict(s=row['shift'], b=b, nominal_height=nominal_height, M=m, E=eg,
                             displacement=upper(du + height_loss)))
    active = [row for row in contours if row['b'] > 0]
    if not active:
        raise ArithmeticError('No positive genuine contour height')
    doc.update(source=old['registered_Fourier_file'], source_localized_sha256=selected['summary_sha256'],
               target_t=str(end), real_C0=[rim.enc(v) for v in eps],
               available_contours=[dict(s=c['s'],nominal_lower=rim.low(c['nominal_height']),
                                        true_lower=rim.low(c['b'])) for c in contours])
    winners = [[None]*2 for _ in eps]
    best_values = [[None]*2 for _ in eps]

    def candidate(k,h,err,kind,parameters):
        value=upper(err)
        if best_values[k][h-1] is None or value < best_values[k][h-1]:
            best_values[k][h-1]=value
            winners[k][h-1]=dict(method=kind,parameters=parameters,upper=rim.enc(value))

    for row in active:
        b=row['b']
        for part in cfg['strip_fractions']:
            r=(b*rim.ap(Fraction(part))).lower()
            if not (r>0 and r<b):
                raise ArithmeticError('Invalid physical strip')
            a=(-2*(b-r)).exp()
            den=-(-2*(b-r)).expm1()
            for k in range(3):
                old_tail=min(upper(2*c['M'][k]*(-2*(DEGREE+1)*(c['nominal_height']-r)).exp()
                                   /(-(-2*(c['nominal_height']-r)).expm1()))
                             for c in contours if c['nominal_height']>r)
                bound = upper(row['E'][k]*(1+a)/den + 4*row['M'][k]*row['displacement']*a/den**2
                              + round_alias[k]*(2*DEGREE*r).exp()+old_tail).max(eps[k])
                logarithm=(bound/eps[k]).log()
                for h in (1,2):
                    y=(r*(h/logarithm).min(arb(999)/1000)).lower() if logarithm>0 else (r/2).lower()
                    if not (y>0 and y<r):
                        raise ArithmeticError('Invalid interior Cauchy disk')
                    val=math.factorial(h)*eps[k]*(logarithm*y/r).exp()/y**h
                    candidate(k,h,val,'Cauchy',dict(mass_shift=row['s'],r=rim.low(r),y=rim.low(y)))

    for split in cfg['splitting_indices']:
        if type(split) is not int or split<1:
            raise ValueError('A real Fourier splitting index must be positive')
        high=max(DEGREE,split)+1
        true_tails=[decay_moments(c['b'],split+1) for c in active]
        nominal_tails=[decay_moments(c['nominal_height'],high) for c in contours]
        for k in range(3):
            tail=[]
            for h in range(3):
                # Gaps in the two contours and both sides of the real Fourier
                # spectrum are paid explicitly. The release has no alias-free assumption.
                true_part=min(upper(2*(c['E'][k]*mom[h] + c['M'][k]*c['displacement']*mom[h+1]))
                              for c,mom in zip(active,true_tails,strict=True))
                nom_part=min(upper(2*c['M'][k]*mom[h]) for c,mom in zip(contours,nominal_tails,strict=True))
                if split<DEGREE:
                    nom_part+=round_alias[k]*(2*DEGREE)**h
                tail.append(upper(true_part+nom_part))
            for h in (1,2):
                candidate(k,h,(2*split)**h*(eps[k]+tail[0])+tail[h],
                          'real Bernstein',dict(splitting_index=split))
    if any(v is None for pair in best_values for v in pair):
        raise ArithmeticError('Incomplete component or order')
    doc['status']='complete same-polynomial angular-derivative certificate'
    doc['component_order']=['l','m','n']
    doc['first_and_second_derivative']=winners
    doc['upper_by_order']=[[rim.enc(v[h]) for v in best_values] for h in range(2)]
    save()
    print('J12_SAME_POLYNOMIAL_ANGULAR_DERIVATIVES',doc['upper_by_order'],flush=True)


def main():
    parser=argparse.ArgumentParser()
    for name in ('config','parent','out'):
        parser.add_argument('--'+name,type=Path,required=True)
    args=parser.parse_args()
    cfg=json.loads(args.config.read_bytes())
    ctx.prec=cfg['bits']
    args.out.mkdir(parents=True,exist_ok=True)
    start=time.perf_counter_ns()
    doc=dict(status='entered',prior_PDE_steps=0,old_residual_boxes=0,old_label_boxes=0,
             Fourier_transforms=0,Cartesian_frame_steps=0)
    def save():
        doc['science_ns']=time.perf_counter_ns()-start
        pending=args.out/'summary.tmp'
        pending.write_text(json.dumps(doc,allow_nan=False)+'\n')
        pending.replace(args.out/'summary.json')
    save()
    try:
        compare(cfg,args.parent,args.out,doc,save)
    except Exception as exc:
        doc.update(status='partial',error=repr(exc),traceback=traceback.format_exc())
        save()
        raise


if __name__=='__main__':
    main()
