"""Directed continuation comparison against one completed regular mass definition.

All time/angular residuals use the independent interval core. Workers share
the frozen arrays and the once-built material profile after fork. The parent
integrates the three scalar upper equations in physical order and archives
every directed coefficient whether or not a sufficient bootstrap succeeds.
"""
import argparse
import hashlib
import json
import multiprocessing
import time
import traceback
from fractions import Fraction as Q
from pathlib import Path

import numpy as np
from flint import arb,ctx
import r938_outward_space_time_residuals_for_a_frozen_regular_mass_pair as core
dom=core.dom
SHARED=None


def compute(i):
    field,fft,cells=SHARED
    try:
        row=core.estimate(field,fft,cells[i])
        if not all(np.isfinite(v) for v in row.values()):raise ArithmeticError('Nonfinite directed row')
        return dict(number=i,knot=cells[i][0],left=str(cells[i][1]),right=str(cells[i][2]),row=row)
    except Exception as exc:
        return dict(number=i,knot=cells[i][0],left=str(cells[i][1]),right=str(cells[i][2]),
                    error=repr(exc),traceback=traceback.format_exc())


def exact_upper(d):
    return Q(int(d['numerator']))*Q(10)**int(d['power_of_ten'])


def dot(x,y):
    return sum((a*b for a,b in zip(x,y,strict=True)),arb(0))


def exponential(M,h,y):
    # Entries are nonnegative upper bounds. Bound the remainder componentwise
    # by the scalar Taylor-series remainder in the maximum row-sum norm.
    A=[[h*z for z in row] for row in M]
    size=max(sum(row).upper() for row in A)
    degree=36
    while not size<degree/2:
        degree*=2
        if degree>1024:raise ArithmeticError('Large scalar majorant exponential')
    term=list(y);total=list(y)
    for k in range(1,degree+1):
        term=[dot(row,term)/k for row in A]
        total=[a+b for a,b in zip(total,term,strict=True)]
    # Since size/(degree+2)<1/2 all subsequent terms sum to < twice
    # their first omitted norm. The power and factorial are exact Arb operations.
    import math
    rem=2*max(abs(v).upper() for v in y)*size**(degree+1)/math.factorial(degree+1)
    return [(total[i]+rem).upper() for i in range(3)]


def advance(y,r,dt):
    a=lambda v:arb(float(v))
    C=a(r['min_C']);lim=(C*arb(998)/1000).lower()
    if not y[1]<lim:return None,dict(reason='inherited bound exceeds cell density lower bound',
                              limit=dom.base.encoded_upper(lim))
    V=(y[1]*1.20+arb('1e-8')).upper().min(lim)
    lg=(y[2]*1.25).upper().max(arb('0.0001'))
    B=a(r['B']);M0=a(r['M']);Dlow=a(r['D']);rr=a(r['rs_max'])
    rrlo=a(r['rs_min']);mean=a(r['rs_mean'])
    TV=a(r['TV_mean']);G=a(r['grad_sup'])
    for _ in range(48):
        M=M0+V
        prod=2*M0*V+V*V
        avprod=V*a(r['mean_abs_r_plus_s'])+V*V
        # rs might have either sign; positives suffice for these upper norms.
        mu=(2*B*(rr+prod).max(arb(0))+(B*M*M).max(-Dlow)).max(arb(0))
        div=B*(mean-rrlo+avprod+prod).max(arb(0))
        c=a(r['q_over_mass'])*lg.expm1()/lg
        b=arb.pi()*B*M/2
        zero=arb(0)
        matrix=[[mu+div+b*TV,zero,c*TV,a(r['mean_E'])],
                [b*G,mu,c*G,a(r['sup_E'])],
                [B*M,zero,zero,a(r['drift'])],[zero,zero,zero,zero]]
        z=exponential(matrix,dom.ap(dt),[*y,arb(1)])
        if not all(v.is_finite() for v in z):raise ArithmeticError('Nonfinite scalar comparison')
        if z[1]<V and z[2]<lg:return z,None
        if not z[1]<lim and V==lim:
            return None,dict(reason='whole-cell bootstrap insufficient',
                       limit=dom.base.encoded_upper(lim),projected=[dom.base.encoded_upper(v) for v in z])
        V=(3*V/2).max(11*z[1]/10).upper().min(lim)
        lg=lg.max(11*z[2]/10).upper()
        if not lg<2:return None,dict(reason='logmass upper exceeded usable range')
    return None,dict(reason='bootstrap could not be isolated')


def checked(path,meta):
    if path.stat().st_size!=meta['bytes'] or hashlib.sha256(path.read_bytes()).hexdigest()!=meta['sha256']:
        raise ValueError(f'Changed restored artifact member {path.name}')
    return path


def main():
    global SHARED
    ap=argparse.ArgumentParser()
    for k in ('config','parents','out'):ap.add_argument('--'+k,type=Path,required=True)
    args=ap.parse_args();cfg=json.loads(args.config.read_bytes());out=args.out;out.mkdir(exist_ok=True,parents=True)
    folder=args.parents/'0';p=cfg['parents'][0];opt=cfg['certificate'];ctx.prec=opt['bits']
    tic=time.perf_counter_ns();doc=dict(status='entered',old_PDE=0,old_Gram=0,old_initial_proofs=0,
          settings=opt,original_native_prefix=[],completed_cells=0,whole_target_Cauchy_proved=False,
          embedding_for_whole_target_proved=False,full_closed_family_proved=False)
    def save():
        doc['science_ns']=time.perf_counter_ns()-tic
        temp=out/'summary.tmp';temp.write_text(json.dumps(doc,allow_nan=False)+'\n');temp.replace(out/'summary.json')
    save()
    try:
        sm=checked(folder/'summary.json',dict(bytes=p['summary_bytes'],sha256=p['summary_sha256']))
        prev=json.loads(sm.read_bytes());meta=p['files'][0]
        if prev['readings'][0]['frozen_definition']!=meta or prev['readings'][0]['settings']['harmonic_max']!=3072:
            raise ValueError('Wrong completed Cauchy mass pair')
        init=prev['directed_registered_initial']
        if not init['whole_registered_circle'] or init['initial_logmass_exact']!=0:raise ValueError('Missing physical initial proof')
        with np.load(checked(folder/meta['name'],meta),allow_pickle=False) as f:
            d={s:f[s].copy() for s in f.files}
        J=d['field_time_jet'];m=d['mode'];t=d['t']
        if (not np.array_equal(m,np.arange(0,3073,2)) or J.shape!=(len(t),3,2,len(m))
             or np.any(J[:,:,0].imag) or np.any(J[:,:,1].real) or np.any(J[:,:,1,0])
             or np.any(J[0,1:]) or np.any(J[0,0,1]) or J[0,0,0,0]!=1 or np.any(np.diff(t)<=0)
             or not np.all(np.isfinite(J)) or not np.array_equal(d['waist_parameters'],[.31,.21,.15,.01])):
            raise ValueError('Changed finite Fourier parity/time/initial jets')
        native=prev['readings'][0]['rings']
        ends={Q.from_float(float(r['t'])):r['index'] for r in native}
        if len(ends)!=74 or t[0]!=0 or Q.from_float(float(t[-1])) not in ends:raise ValueError('Wrong actual cutoff')
        fft=core.FFT(opt['period_pi_nodes'])
        if fft.n<=6*(len(m)-1):raise ValueError('Cubic residual aliased')
        cells=list(core.metric_cells(d,opt['meridian_degree'],opt['temporal_splits']))
        if not cells or cells[0][1]!=0 or any(x[2]!=y[1] for x,y in zip(cells[:-1],cells[1:],strict=True)):
            raise ValueError('Space-time frontier gap')
        SHARED=(d,fft,cells);doc['cells_expected']=len(cells);doc['frozen_definition']=meta
        y=[dom.ap(exact_upper(init['initial_U'])),dom.ap(exact_upper(init['initial_V'])),arb(0)]
        failure=None;last_good=Q(0);rawfile=out/'directed-cell-coefficients.jsonl'
        with rawfile.open('w') as raw,multiprocessing.get_context('fork').Pool(opt['workers']) as pool:
            for i,rec in enumerate(pool.imap(compute,range(len(cells)),chunksize=1)):
                if rec['number']!=i:raise ValueError('Worker order changed')
                raw.write(json.dumps(rec,allow_nan=False)+'\n');raw.flush()
                if 'error' in rec:raise ArithmeticError(f"Directed cell {i}: {rec['traceback']}")
                l=Q(rec['left']);r=Q(rec['right']);data=rec['row']
                if failure is None:
                    z,bad=advance(y,data,r-l)
                    if bad is None:y=z;last_good=r
                    else:failure=dict(cell=i,t0=rec['left'],t1=rec['right'],detail=bad)
                doc['completed_cells']=i+1
                if r in ends:
                    mark=dict(original_index=ends[r],physical_t=float(r),exact_time=str(r),comparison_active=failure is None,
                       U_V_logmass=[dom.base.encoded_upper(v) for v in y],last_enclosed_time=str(last_good),
                       ending_cell_minimum_reference_C=data['min_C'],ending_cell_sup_E=data['sup_E'],
                       ending_cell_mean_E=data['mean_E'])
                    doc['original_native_prefix'].append(mark)
                    doc['first_inconclusive']=failure;save()
                    if ends[r] in (1,55,68,70,71,72,73,74):print('DIRECTED_EXACT_CAUCHY_FRONTIER',mark,failure,flush=True)
        if doc['completed_cells']!=len(cells) or len(doc['original_native_prefix'])!=74:raise ValueError('Incomplete directed time frontier')
        doc['continuous_Cauchy_through']=str(last_good);doc['whole_target_Cauchy_proved']=(last_good==Q.from_float(float(t[-1])))
        doc['directed_coefficients']=dict(name=rawfile.name,bytes=rawfile.stat().st_size,sha256=hashlib.sha256(rawfile.read_bytes()).hexdigest())
        doc['status']='completed continuous mass-field residual enclosures over the whole restored angular and time domain';save()
    except Exception as exc:
        doc.update(status='partial',error=repr(exc),traceback=traceback.format_exc());save();raise


if __name__=='__main__':main()
