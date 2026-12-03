"""Bound all material phases of bf5e using only original-endpoint Laurent words."""
import argparse
import hashlib
import json
import math
import time
from fractions import Fraction as F
from pathlib import Path

import numpy as np
from flint import arb, ctx


def sha(p):
    return hashlib.sha256(p.read_bytes()).hexdigest()


def qr(x):
    q=F(x)
    return arb(q.numerator)/q.denominator


def upper_sqrt_integer(n):
    a=math.isqrt(n)
    return a+int(a*a!=n)


def solve(o,cfg,result,emit):
    path=o.packet
    if sha(path)!=cfg['packet_sha256']:
        raise ValueError('raw authenticated packet hash differs')
    a=json.loads(path.read_bytes())
    if (a['schema']!='HELD10-PAID-SHOULDER-PREVIEW-v1' or a['source_sha256']!=cfg['sampler_sha256']
        or a['retained_angular_order']!=256 or a['angular_rate']!=1 or a['parity']!=[0,1,0]
        or a['original_grid_nodes']!=298 or len(a['rings'])!=12):
        raise ValueError('different original endpoint plan')
    for k,h in cfg['identities'].items():
        if a['identity'][k]!=h:
            raise ValueError('different ancestor '+k)
    chart=a['chart']; freqs=chart['frequencies']; cs=list(map(F,chart['coefficients']))
    if not (0<F(chart['jacobian_lower_exact'])<=1 and 0<len(cs)==len(freqs)<=256 and
            freqs==list(range(2,2*len(cs)+1,2)) and all(abs(z)<8 for z in cs)):
        raise ValueError('different original angular chart')
    ctx.prec=cfg['precision_bits'];N=cfg['raw_angles'];S=1<<24
    if N<64 or N%4:
        raise ValueError('invalid raw angular lattice')
    U=[2*arb.pi()*i/N for i in range(N)]
    co=[v.cos() for v in U];si=[v.sin() for v in U]
    cq=[qr((1-k*k)*z/k) for k,z in zip(freqs,cs)]
    # Rational-to-float error of the packet's generic num() conversion, before q harmonics.
    eq=sum((F(abs(1-k*k),k)*max(F(1),abs(z))/2**47 for k,z in zip(freqs,cs)),F(0))
    angular=[sum((v*si[(k*i)%N] for k,v in zip(freqs,cq)),arb(0)) for i in range(N)]
    cut=F(a['physical_end_exact']);ec=F(a['chart_end_exact'])
    if cut!=F(7182982917234425,4503599627370496) or not 0<ec<cut:
        raise ValueError('wrong true cut or chart support')
    rings=[z for z in a['rings'] if F(z['ell_exact'])!=ec]
    if (len(rings)!=11 or F(rings[0]['ell_exact'])!=0 or F(rings[-1]['ell_exact'])!=cut or
        not all(F(aa['ell_exact'])<F(bb['ell_exact']) for aa,bb in zip(rings,rings[1:]))):
        raise ValueError('the eleven exact original-node rings do not cover both ends')
    last=None;bounds=[]
    for row in rings:
        s=F(row['ell_exact'])
        frac=row['radial_fraction']
        if frac not in (0,1) or not (0<=row['original_cell']<297 and row['trial_subcell'] in (0,1)):
            raise ValueError('an interpolated extra ring was not discarded')
        # Original cell/subcell 0/1 determines the native grid node: sampled plan is exactly
        # [0,32,...,288,297]. No tiny rounded radial fraction is taken as evidence by itself.
        node=row['original_cell']+int(row['trial_subcell']==1 and frac==1)
        if not ((row['trial_subcell']==0 and frac==0) or (row['trial_subcell']==1 and frac==1)):
            raise ValueError('not a whole native cell endpoint')
        if node!=([*range(0,297,32),297][len(result['rings'])]):
            raise ValueError('wrong original cell index: '+str(node))
        xx=min(F(1),s/ec);eta=1-xx**3*(10-15*xx+6*xx**2)
        if not 0<=eta<=1: raise ValueError('bad cutoff')
        eangle=eta*eq
        zerr=row['certified_trial_to_true_position_bound']
        if zerr['scale_bits']!=240:
            raise ValueError('unexpected true frame precision')
        zerr=F(int(zerr['scaled_integer']),2**240)
        if not 0<=zerr<F(1,10**7):
            raise ValueError('different R297 trial-to-true bound')
        coeff=[[F(v) for v in line] for line in row['coefficients']]
        if len(coeff)!=3 or any(len(v)!=257 for v in coeff):
            raise ValueError('missing exact finite Laurent words')
        # Truncate no input spectrum. Positive coefficients correspond to +/- conjugate
        # pairs; the odd y component has -2*sin(k xi) in the producer.
        constants=[qr(coeff[0][0]),arb(0),qr(coeff[2][0])]
        slists=[[(k,qr(((-2) if axis==1 else 2)*w)) for k,w in enumerate(z[1:],1) if w]
                for axis,z in enumerate(coeff)]
        pts=np.empty((N,3),dtype=np.int64)
        for i in range(N):
            xyz=[c+sum((g*(si if d==1 else co)[(k*i)%N] for k,g in lst),arb(0))
                 for d,(c,lst) in enumerate(zip(constants,slists))]
            x,y,z=xyz
            if not x*x+y*y<4:
                raise ArithmeticError('raw horizontal rotation-error multiplier exceeds two')
            u=U[i]+qr(eta)*angular[i]
            cu=u.cos();su=u.sin()
            W=(cu*x+su*y,-su*x+cu*y,z)
            for d,w in enumerate(W):
                # A binary64 midpoint only proposes an integer. Arb checks the resulting
                # enclosure after adding the complete physical-angle conversion error.
                n=round(float(w.mid())*S)
                if abs(n)>2*S or not abs(w-qr(F(n,S)))+qr(2*eangle)<qr(F(1,2**20)):
                    raise ArithmeticError('finite Cartesian vector cannot be enclosed at chosen scale')
                pts[i,d]=n
        maxsq=0;pair=None
        for i in range(0,N,32):
            ds=pts[i:i+32,None]-pts[None,:,:]
            # |integer coordinate| <= 2*S, hence 3*(4*S)**2 < 2**63 for all sums.
            dd=(ds*ds).sum(axis=2,dtype=np.int64)
            pos=np.unravel_index(dd.argmax(),dd.shape);vv=int(dd[pos])
            if vv>maxsq:
                maxsq=vv;pair=[i+int(pos[0]),int(pos[1])]
        up=F(upper_sqrt_integer(maxsq),S)+2*(F(2,2**20)+zerr+F(409,50)*F(22,7*N))
        record=dict(node=node,s=str(s),integer_chord_squared=maxsq,integer_pair=pair,
                    continuous_ring_upper=str(up),upper_numeric=float(up),trial_error=str(zerr))
        result['rings'].append(record)
        if last is not None:
            prev,pu=last
            bound=(pu+up)/2+(1+F(1,10**10))*(s-prev)
            bounds.append(bound)
            result['intervals'].append(dict(left=str(prev),right=str(s),
                full_upper=str(bound),upper_numeric=float(bound)))
        last=(s,up)
        emit('ring',record)
    shoulder=max(bounds)
    total=max(shoulder,F(790,1000));dlow=F(297972755,100000000)
    passed=total<F(3,10)*dlow
    result.update(status='certified same-object all-phase material upper below 30 percent' if passed
        else 'rigorous sufficient upper computed but target separation unresolved',
        rigorously_below_three_tenths=bool(passed),prepaid_cap_cone_bridge_upper='79/100',
        shoulder_all_labels_upper=str(shoulder),whole_family_material_upper=str(total),
        actual_D_lower_used=str(dlow),ratio_upper=str(total/dlow),ratio_upper_numeric=float(total/dlow),
        absolute_strict_margin=str(3*dlow/10-total),material_object='bf5e / 6955, R298 and R300',
        scope='Both fixed marker choices cancel under the same identity registration at every phase. The bound concerns this particular family only.')


def main():
    pp=argparse.ArgumentParser()
    for n in ('config','packet','out'):pp.add_argument('--'+n,type=Path,required=True)
    o=pp.parse_args();cfg=json.loads(o.config.read_bytes());o.out.mkdir(parents=True,exist_ok=True)
    start=time.perf_counter_ns()
    result=dict(status='started',source_sha256=sha(Path(__file__)),config_sha256=sha(o.config),
                rings=[],intervals=[],old_PDE_solves=0,old_frame_integrations=0,mesh_reads=0)
    def emit(stage,row):
        result['science_ns']=time.perf_counter_ns()-start
        data=(json.dumps(result,allow_nan=False,indent=2)+'\n').encode()
        temp=o.out/'summary.tmp';temp.write_bytes(data);temp.replace(o.out/'summary.json')
        print('BF5E_PHASE_UPPER_STAGE',stage,json.dumps(row,allow_nan=False),flush=True)
    try:
        solve(o,cfg,result,emit);emit('conclusion',result['ratio_upper'])
        print('BF5E_PHASE_UPPER_RETURN',json.dumps(result,separators=(',',':'),allow_nan=False),flush=True)
    except Exception as ex:
        result.update(status='failed; earlier certified rings retained',error=repr(ex));emit('error',repr(ex));raise


if __name__=='__main__':
    main()
