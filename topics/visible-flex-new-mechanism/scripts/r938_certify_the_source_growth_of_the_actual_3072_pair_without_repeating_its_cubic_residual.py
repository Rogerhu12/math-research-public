"""Refine the source-growth part of the old 891-cell continuation proof.

First use scalar identities for the logarithmic derivative of the negative
meridian curvature. Only if the bootstrap still stops, rank individual
returned cells by their measured source-growth cost, recompute the two
linear reference fields there, then intersect their ranges with the old
certificate. No old PDE, frame, initial proof, or cubic residual is repeated.
"""
import argparse
import hashlib
import json
import math
import time
import traceback
from fractions import Fraction as Q
from pathlib import Path

import numpy as np
from flint import arb,ctx

import r938_certify_the_true_periodic_Cauchy_development_against_the_returned_3072_mode_pair as cert

core=cert.core
dom=core.dom
ap=dom.ap


def metadata(path):
    return dict(name=path.name,bytes=path.stat().st_size,sha256=hashlib.sha256(path.read_bytes()).hexdigest())


def checked(folder,p):
    z=folder/'summary.json'
    if metadata(z)!=dict(name='summary.json',bytes=p['summary_bytes'],sha256=p['summary_sha256']):
        raise ValueError('Changed public parent summary')
    for m in p['files']:
        if metadata(folder/m['name'])!=m:raise ValueError('Changed recorded member '+m['name'])
    return json.loads(z.read_bytes()),folder/p['files'][0]['name']


def interval(left,right):
    return dom.box(left,right)


def profile(mer,idx,left,right,pbox):
    """Real p,v,p'', and D=3v/(2p)+p'''/(2p'') on one exact cell."""
    v,pp=mer.vdd(left,right)
    if idx==0:
        q1=(ap(3*Q(21,100)*mer.peak/(12*Q(45,1000)**2*mer.unit*mer.T**3))).sqrt()
        t=interval(ap(left),ap(right))
        pp=q1**2*t**2
        # D=3v/(2p)+1/t for t>0; at zero the comparison drops damping.
        D=arb(0) if not left else 1/ap(right)+3*v/(2*pbox)
        return v,pp,D,q1
    if not pp>0:raise ArithmeticError('Meridian exits the strictly hyperbolic region')
    d=mer.ds[idx]*mer.T
    za=(left-mer.joins[idx])/d;zb=(right-mer.joins[idx])/d
    if not 0<=za<=zb<=1:raise ValueError('Crossed a material join')
    z=interval(ap(za),ap(zb));ivd=1/ap(d)
    alph=ap(mer.peak/(mer.unit*mer.T))
    def ang(y):
        return mer.peak*(mer.sums[idx]+mer.ds[idx]*dom.base.at(mer.prims[idx],y))/mer.unit
    def smooth(y):
        return y**4*(35+y*(-84+y*(70-20*y)))
    A=interval(ap(ang(za)),ap(ang(zb)))
    if not (A>=0 and A<arb.pi()/2):raise ArithmeticError('Unverified angle branch')
    if idx==1:
        S=interval(ap(smooth(za)),ap(smooth(zb)))
        g1=140*z**3*(1-z)**3*ivd
        g2=420*z**2*(1-z)**2*(1-2*z)*ivd**2
        f=(1+z)**2/4
        fp=(1+z)*ivd/2
        At=alph*(f+(1-f)*S)
        Att=alph*(fp*(1-S)+(1-f)*g1)
        # For A>=0 the integral defect A-sin(A) is increasing.
        A0=ap(ang(za));A1=ap(ang(zb))
        diff=interval(A0-A0.sin(),A1-A1.sin())
        omcos=2*(A/2).sin()**2
        third=ap(Q(21,100))*(Att*(1-S*omcos)-2*g1*omcos*At-S*A.sin()*At**2-g2*diff)
        D=3*v/(2*pbox)+third/(2*pp)
    else:
        law=arb(1);der=arb(0)
        if idx==3:
            # 1-S(z)=(1-z)^4(1+4z+10z^2+20z^3).
            P=1+z*(4+z*(10+20*z))
            law=(1-z)**4*P
            der=-140*z**3*ivd/((1-z)*P)
        # v''/v' = -tan(A)*A' + A''/A', without differentiating a
        # high-cancellation power basis on the full interval.
        D=3*v/(2*pbox)+(-A.tan()*alph*law+der)/2
    return v,pp,D,None


def scalars(mer,records,splits):
    p0=arb(1);target=[]
    for rec in records:
        left=Q(rec['left']);right=Q(rec['right']);mid=(left+right)/2
        idx=next(i for i in range(4) if mer.joins[i]<=mid<=mer.joins[i+1])
        if not mer.joins[idx]<=left<right<=mer.joins[idx+1]:raise ValueError('Unsplittable archived cell')
        pieces=[];sub=splits if idx in (1,3) else 1
        for i in range(sub):
            a=left+(right-left)*Q(i,sub);b=left+(right-left)*Q(i+1,sub)
            v,_=mer.vdd(a,b);p=p0+interval(arb(0),ap(b-a)*v)
            v,pp,D,q1=profile(mer,idx,a,b,p)
            if not a:mix=1/(p*p*(q1/p.sqrt()))
            else:mix=1/(p*p*(pp/p).sqrt())
            row=dict(B=core.scalar_up(v*pp),D=core.scalar_low(D),
                     mix=(core.scalar_low(mix),core.scalar_up(mix)))
            if not all(math.isfinite(v) for v in (row['B'],row['D'],*row['mix'])):
                raise ArithmeticError('Nonfinite scalar range')
            pieces.append(row);p0+=ap(b-a)*v
        target.append(dict(B=max(r['B'] for r in pieces),D=min(r['D'] for r in pieces),
                           mix=(min(r['mix'][0] for r in pieces),max(r['mix'][1] for r in pieces))))
    return target


def two_derivatives(grid,w):
    # Uniform bound for the first and second angular derivatives of each
    # finite Hermite trigonometric field. Form the six weighted coefficients
    # first; taking their separate L1 norms would lose the true cancellations.
    freq=2*np.arange(grid.shape[-1]);scales=(freq,freq**2)
    old=[[core.major(2*core.amount(s*np.abs(g))) for g in grid] for s in scales]
    totals=[0.,0.]
    for power in w:
        out=np.zeros_like(grid[0]);errors=[0.,0.]
        for j,W in enumerate(power):
            f=float(W);ef=float(core.up(float(abs(Q.from_float(f)-W))))
            out+=f*grid[j]
            for n in (0,1):errors[n]+=old[n][j]*(ef+48*core.U*abs(f))
        for n in (0,1):
            totals[n]=core.major(totals[n]+core.major(2*core.amount(scales[n]*out))+core.major(errors[n]))
    return totals


def square_range(lo,hi):
    return (np.maximum(0.,core.down(np.where((lo<=0)&(hi>=0),0.,np.minimum(lo*lo,hi*hi)))),
            core.up(np.maximum(lo*lo,hi*hi)))


def sharpen(d,fft,r,p):
    i=r['knot'];a=Q(r['left']);b=Q(r['right']);t=list(map(dom.base.asq,d['t'][i:i+2]))
    old=d['field_time_jet'][i:i+2].reshape(6,2,-1)
    weights=core.weights(*t,a,b)
    yweights=core.weights(*t,a,b,divide_t=True) if a==0 else weights
    c=core.envelope(core.position_table(fft,old[:,0].real,weights,False))
    y=core.envelope(core.position_table(fft,old[:,1].imag,yweights,True))
    c1,c2=two_derivatives(old[:,0].real,weights)
    y1,y2=two_derivatives(old[:,1].imag,yweights)
    ml,mh=p['mix']
    if ml<0:raise ArithmeticError('Nonpositive physical angular scale')
    z=core.mul_range(*y,ml,mh)
    rp=(core.down(c[0]+z[0]),core.up(c[1]+z[1]))
    sm=(core.down(c[0]-z[1]),core.up(c[1]-z[0]))
    d1=core.major(c1+mh*y1);d2=core.major(c2+mh*y2)
    step=core.scalar_up((arb.pi()/fft.n)**2/8)
    e=core.major(step*d2)
    lo=float(core.down(min(np.min(rp[0]),np.min(sm[0]))-e))
    hi=float(core.up(max(np.max(rp[1]),np.max(sm[1]))+e))
    M=core.major(max(abs(lo),abs(hi)))
    cc=square_range(*c);zz=square_range(*z)
    prod=(core.down(cc[0]-zz[1]),core.up(cc[1]-zz[0]))
    # Interpolatory angle errors for rs and C. Exact arithmetic gives
    # ||(rs)''|| <= 2M*d2+2*d1^2 and pointwise chord error <= step*bound.
    e2=core.major(step*core.major(2*M*d2+2*d1*d1))
    out=dict(M=M,rs_min=float(core.down(float(np.min(prod[0]))-e2)),
             rs_max=float(core.up(float(np.max(prod[1]))+e2)),rs_mean=core.mean_range(*prod)[1],
             min_C=float(core.down(float(np.min(c[0]))-core.major(step*c2))),
             smallest_square=max(0.,float(core.down(lo*lo))) if lo>0 else 0.)
    if lo>=0:
        # |r|+|s|=2C. The grid average of C is its exact zero Fourier mode.
        out['mean_abs_r_plus_s']=core.major(2*core.mean_range(*c)[1])
    if not all(math.isfinite(v) for v in out.values()):raise ArithmeticError('Nonfinite corrected source extrema')
    return out


LOW={'D','rs_min','min_C','smallest_square'}


def merge(row,new):
    for k,v in new.items():
        if k=='mix':continue
        row[k]=(max if k in LOW else min)(row[k],v)


def budget(init,src,rows,ends):
    y=[dom.ap(cert.exact_upper(init['initial_U'])),dom.ap(cert.exact_upper(init['initial_V'])),arb(0)]
    last=Q(0);failure=None;native=[];enc=dom.base.encoded_upper
    for i,(r,row) in enumerate(zip(src,rows,strict=True)):
        l=Q(r['left']);h=Q(r['right'])
        if l!=last:raise ArithmeticError('Noncontiguous certified frontier')
        z,bad=cert.advance(y,row,h-l)
        if bad:
            failure=dict(index=i,left=str(l),right=str(h),detail=bad);break
        y=z;last=h
        if h in ends:native.append(dict(index=ends[h],time=str(h),U_V_logmass=[enc(v) for v in y]))
    return dict(through=str(last),whole=last==Q(src[-1]['right']),first_insufficient=failure,
                final_U_V_logmass=[enc(v) for v in y],native=native)


def main():
    pa=argparse.ArgumentParser()
    for key in ('config','parents','out'):pa.add_argument('--'+key,type=Path,required=True)
    args=pa.parse_args();cfg=json.loads(args.config.read_bytes());out=args.out;out.mkdir(exist_ok=True,parents=True)
    tic=time.perf_counter_ns();doc=dict(status='entered',PDE=0,repeated_residual_FFT=0,initial_proofs=0,
                 scientific_outputs_are_continuous_bounds=True,embedded_closed_family_proved=False,stages=[])
    def save():
        doc['science_ns']=time.perf_counter_ns()-tic;f=out/'summary.tmp';f.write_text(json.dumps(doc,allow_nan=False)+'\n');f.replace(out/'summary.json')
    try:
        ctx.prec=cfg['bits'];smeta,fpath=checked(args.parents/'0',cfg['parents'][0])
        ometa,opath=checked(args.parents/'1',cfg['parents'][1]);cause,match=checked(args.parents/'2',cfg['parents'][2])
        if (smeta['readings'][0]['frozen_definition']!=cfg['parents'][0]['files'][0] or
            ometa['directed_coefficients']!=cfg['parents'][1]['files'][0] or
            cause['complete_matched_rows']!=cfg['parents'][2]['files'][0] or ometa['completed_cells']!=891):
            raise ValueError('Missing original certificate identities')
        src=[json.loads(s) for s in opath.read_text().splitlines()];matched=[json.loads(s) for s in match.read_text().splitlines()]
        if len(src)!=891 or len(matched)!=891:raise ValueError('Incomplete original coefficient arrays')
        with np.load(fpath,allow_pickle=False) as f:d={k:f[k] for k in ('controls','t','mode','waist_parameters','field_time_jet')}
        if not (np.array_equal(d['mode'],np.arange(0,3073,2)) and np.array_equal(d['waist_parameters'],[.31,.21,.15,.01])):
            raise ValueError('Changed normalized mass field')
        ends={Q(r['exact_time']):r['original_index'] for r in ometa['original_native_prefix']}
        old=[dict(r['row']) for r in src];rows=[r.copy() for r in old];initial=smeta['directed_registered_initial']
        pl=scalars(dom.base.ExactMeridian(*d['controls']),src,cfg['scalar_subcells'])
        for row,p in zip(rows,pl,strict=True):merge(row,p)
        best=budget(initial,src,rows,ends)
        ids=sorted(range(len(rows)),key=lambda i:float(Q(src[i]['right'])-Q(src[i]['left']))*(max(0.,-old[i]['D'])-max(0.,-rows[i]['D'])),reverse=True)
        doc['largest_logarithmic_growth_savings']=[dict(cell=i,time=[src[i]['left'],src[i]['right']],
             old_D=old[i]['D'],new_D=rows[i]['D'],old_B=old[i]['B'],new_B=rows[i]['B']) for i in ids[:10]]
        doc['old_frontier']=ometa['continuous_Cauchy_through'];doc['stages'].append(dict(method='exact meridian only',angular_cells=0,certificate=best));save()
        print('SCALAR_LOG_CURVATURE',best['whole'],best['through'],best['first_insufficient'],flush=True)
        # The sampled score proposes a work order only. Every replacement is
        # proved separately and intersected with its original directed bounds.
        def score(i):
            r=rows[i];s=matched[i]['sampled'];dt=float(Q(src[i]['right'])-Q(src[i]['left']))
            return dt*(abs(r['M']-s['M'])*(1+r['B']*2*r['M'])+
                r['B']*(2*max(0.,r['rs_max']-s['rs_max'])+max(0.,s['rs_min']-r['rs_min'])))
        order=sorted(range(len(rows)),key=score,reverse=True);done=0
        fft=None
        for count in cfg['maximum_selected_cells']:
            if best['whole']:break
            if fft is None:fft=core.FFT(cfg['period_pi_nodes'])
            if fft.n<=4*(len(d['mode'])-1):raise ValueError('Quadratic moment would alias')
            for i in order[done:count]:merge(rows[i],sharpen(d,fft,src[i],pl[i]))
            done=min(count,len(order))
            best=budget(initial,src,rows,ends)
            doc['stages'].append(dict(method='selected low degree source moments',angular_cells=done,certificate=best));save()
            print('SOURCE_ONLY_ANGULAR_CELLS',done,best['whole'],best['through'],best['first_insufficient'],flush=True)
        raw=out/'intersected-source-coefficients.jsonl'
        with raw.open('w') as fp:
            for i,r in enumerate(rows):fp.write(json.dumps(dict(number=i,left=src[i]['left'],right=src[i]['right'],row=r),allow_nan=False)+'\n')
        doc['changed_scalar_cells']=sum(r['D']!=s['D'] or r['B']!=s['B'] for r,s in zip(rows,old))
        doc['source_selection']=order[:done];doc['coefficients']=metadata(raw)
        doc['whole_original_exact_Cauchy']=best['whole'];doc['new_continuous_frontier']=best['through'];doc['status']='completed';save()
    except Exception as exc:
        doc.update(status='partial',error=repr(exc),traceback=traceback.format_exc());save();raise


if __name__=='__main__':main()
