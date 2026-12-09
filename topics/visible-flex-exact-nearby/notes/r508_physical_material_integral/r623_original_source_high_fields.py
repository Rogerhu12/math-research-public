"""Price the complete original R607 raw source on the two R623 high fields.

The literal positive representatives use the original constant true-root
pads. Their zero-turn errors are tested through a finite physical projection;
the untested angular tail is bounded from the original analytic Gauss density.
"""
import argparse
import ctypes
import json
import math
from pathlib import Path

import numpy as np

from r607_south_physical_dtn import CollarBank, digest
from r623_adaptive_cap_wave import BANK_SHA
from r623_adaptive_reference_residual import Synthesis
from r623_complete_high_material_pair import NorthernHigh, MODELS
from r623_corrected_positive_row import geometry, quadrature
from r623_native_reference_material_defects import only
from r623_remote_positive_ports import PADS, real_geometry
from r623_remote_positive_trials import FACE, CUT
from r623_zero_turn_physical_pairings import Primal

UP=1.000006
TINY=1.e-95
CUTOFF=4096
RAYS=np.array([[1.,0.],[0.,1.],[33/64,1.],[1.,-5/8]])
BUDGET='2665de1c565d8b67d38f5e8fe5cdd495b0a51f492702e46425d0862cd7266259'


def norm(x):
    return np.linalg.norm(x,axis=-1)*UP+TINY


def projective_bound(base,side,lib):
    # Derivative/angle/value map on the full zero-turn test space. In the
    # very short end interval differentiate P_K(c e), and charge c_theta e.
    # Outside that interval the full angular energy gives an L2 derivative.
    face=FACE[side]
    lo,hi=sorted([face,CUT[side]])
    bank=CollarBank(base/'model',lo,hi)
    if len(bank.files)!=24 or set(bank.files.values())!=set(BANK_SHA):
        raise ValueError('original bank differs')
    change=real_geometry(base/'geometry',side)
    zeta=1.276 if side=='south' else 3.043
    mass=.00275 if side=='south' else .00277
    sgn=1 if side=='south' else -1
    gate=8.e-6
    gates=np.r_[face-sgn*np.array([gate,.005997,.06249]),4.29,7.11]
    knots=np.unique(np.r_[lo,hi,bank.starts[(lo<bank.starts)&(bank.starts<hi)],
                          gates[(lo<gates)&(gates<hi)]])
    fft=Synthesis(lib,4096)
    upper=np.zeros(3)
    for left,right in zip(knots[:-1],knots[1:]):
        if abs(face-(left+right)/2)<gate:continue
        row=bank.starts.searchsorted(left,'right')-1
        hdr=bank.rows[row][0];raw=bank.coeff(row)[:,:,:709]
        if not hdr[0]<=left<right<=hdr[1]:raise ValueError('bank cover gap')
        near=max(abs(face-left),abs(face-right))<=.062491
        # The sharper single-root coefficient box is certified on the
        # 0.06249 collar. At its outer face always use the full-wing box.
        near=near and max(abs(face-left),abs(face-right)) < .06249-1e-12
        _,d,c,ell,_,_=geometry(fft,raw,hdr,left,right,side,change,near)
        if min(d,ell)<=0:raise ValueError(('lost true positive ellipticity',side,left,right,d,ell))
        value=1/math.sqrt(mass*d);angle=1/math.sqrt(ell)
        radial=math.sqrt(1/d+(c*angle)**2+(zeta*value)**2)
        upper=np.maximum(upper,[radial,angle,value])
    extent=(gate+PADS[side]+3.e-12)*UP
    if extent>=1.e-5:raise ValueError('end trace outside its proved collar')
    beta=1.2*extent/math.sqrt(.10)*UP
    angle=3*CUTOFF*beta
    radial=1/math.sqrt(.05)+(zeta+2.e4+3*CUTOFF*.451/.05)*beta
    # Near L2(e) uses the energy of the entire true wing. Do not take
    # max(near,far), since the end trace bound can use global energy again.
    total=np.hypot(upper,[radial,angle,beta])*UP+TINY
    return total,dict(far=upper.tolist(),near=[radial,angle,beta],gate=gate,rows=len(knots)-1)


def literal(base,side):
    if side=='north':
        fields=[NorthernHigh(base,False),NorthernHigh(base,True)]
    else:
        fields=[Primal(side,local,base/'model',base/'geometry',
                     only(base/'base','remote-positive-trial.npz'),
                     only(base/kind,MODELS[side][idx]))
                for idx,(local,kind) in enumerate([(True,'incident'),(False,'remote')])]
    cut=sorted([FACE[side],CUT[side]])
    knots=np.unique(np.concatenate([cut]+[f.nodes for f in fields]))
    if not np.array_equal(knots[[0,-1]],cut):raise ValueError('literal coverage gap')
    gx,gw,_=quadrature()
    out=np.zeros((4,3))
    for l,r in zip(knots[:-1],knots[1:]):
        samples=[f.evaluate(l,r,gx) for f in fields]
        n=max([1]+[s[0].shape[-1] for s in samples if s is not None])
        freq=3*np.arange(n);v=np.zeros((2,len(gx),n));p=np.zeros_like(v)
        ev=np.zeros((2,n));ep=np.zeros_like(ev)
        for k,s in enumerate(samples):
            if s is None:continue
            h,t,hm,tm,eh,et=s;count=h.shape[-1]
            v[k,:,:count]=h;p[k,:,:count]=t
            ev[k,:count]=eh+8.e-13*hm+TINY;ep[k,:count]=et+8.e-13*tm+TINY
        for i,w in enumerate(RAYS):
            y=w[0]*v[0]+w[1]*v[1];t=w[0]*p[0]+w[1]*p[1]
            e=abs(w)@ev;b=abs(w)@ep
            bound=np.array([norm(t)+norm(b),norm(y*freq)+norm(e*freq),norm(y)+norm(e)])
            out[i]+=(r-l)*(bound**2@gw)*UP+TINY
    for i,w in enumerate(RAYS):
        # Triggered only on the short interval between fixed face and true turn.
        rs=[norm(f.root) for f in fields]
        ang=[norm(f.root*3*np.arange(len(f.root))) for f in fields]
        out[i]+=PADS[side]*np.array([0.,abs(w)@ang,abs(w)@rs])**2*UP+TINY
    return np.sqrt(out)*UP+TINY,np.array([f.energy for f in fields]),fields


def main(base,library,out):
    lib=ctypes.CDLL(str(library.resolve()))
    p=only(base/'previous','original-source-low-pairings.json',BUDGET)
    old=json.loads(p.read_text())
    neg=abs(RAYS)@np.array(old['negativeP7Norm'])
    nrad=neg**2
    comparison=np.zeros(4)
    tail=np.zeros(4);rows={}
    for side in ('south','north'):
        gain,geo=projective_bound(base,side,lib)
        jets,errors,fields=literal(base,side)
        e=abs(RAYS)@errors
        pos=jets+e[:,None]*gain
        nrad+=pos**2
        # Re/Im X=+/-0.015, X=3theta, positive and negative frequencies.
        angle_tail=math.sqrt(2)*.79*math.exp(-.015*(CUTOFF+1))
        mass=.00275 if side=='south' else .00277
        tail+=math.sqrt(abs(FACE[side]-CUT[side])+PADS[side])*angle_tail*e/math.sqrt(mass*.05)*UP
        robin=1.719 if side=='south' else 1.399
        root=abs(RAYS)@np.array([norm(f.root) for f in fields])
        cuts=abs(RAYS)@np.array([norm(f.cut*(1+(3*np.arange(len(f.cut)))**2)**.25) for f in fields])
        # The lifted form a+robin*turn^2 is positive on arbitrary heights.
        # The true solution minimizes a for its prescribed turn. Bound its
        # energy by the explicitly stored trial with the genuine polar disk.
        aH=np.sqrt(160*norm(jets)**2+2*cuts**2+robin*root**2)*UP
        # For any material H1 trial the two physical end traces into H1/2
        # have norm <=2 on each wing (length >1, scalar Fourier trace).
        ax=math.sqrt(160+8+4*robin)
        comparison+=1.444e-19*(aH*ax+2*robin*root)*UP
        rows[side]=dict(geometry=geo,projection=gain.tolist(),h1Jets=jets.tolist(),error=e.tolist(),
                        highH1Projected=pos.tolist(),energyTrial=aH.tolist())
    # Inside the negative band, d has zero root traces; its positive
    # action, the two polar Cauchy lifts and e_U vanish by the true equation.
    # On the full real annulus |D|<26, |S|<3.1, |G|<24, |V|<130.
    comparison+=160*norm(neg)*(1.444e-19+4.989246e-19)*UP
    parameter=np.array([[.00008548550,.00003268784],[.00006777758,.00004013333]])
    acts=abs(RAYS)@parameter
    comparison+=1.444e-19*norm(acts)+7.223e-20*acts[:,1]
    raw=1.220e-15*np.sqrt(nrad.sum(axis=1))*UP+tail
    low=np.array([q['total'] for q in old['rows']])
    reduced=(raw[2:]+comparison[2:]+low)*UP+TINY
    inverse=abs(np.linalg.inv(RAYS[2:]))
    direct=np.linalg.norm(raw[:2]+comparison[:2])+np.linalg.norm(inverse@low)
    fromrays=np.linalg.norm(inverse@reduced)
    force=min(direct,fromrays)*UP+TINY
    bare=5.356319e-9
    y=14584*(force+8.88866e-8*bare)*UP
    pulse=(bare+4.49232*y/.0054792144706)*UP
    result=dict(rays=RAYS.tolist(),positive=rows,negativeJets=neg.tolist(),tail=tail.tolist(),
               raw=raw.tolist(),comparison=comparison.tolist(),lowCorrection=low.tolist(),
               reducedRays=reduced.tolist(),originalCoordinates=force,twoWaveResponse=y,
               enrichedPulse=pulse,scope='Original raw R607, both gauges and zero original phase; old unshifted meridian held comparison and complete two physical fields.')
    out.mkdir(parents=True,exist_ok=True)
    f=out/'original-source-two-high-weak-actions.json'
    f.write_text(json.dumps(result,sort_keys=True))
    print('ORIGINAL_RAW_SOURCE_ON_TWO_HIGH_FIELDS',json.dumps(result,sort_keys=True),digest(f),flush=True)


if __name__=='__main__':
    parser=argparse.ArgumentParser()
    parser.add_argument('base',type=Path);parser.add_argument('library',type=Path);parser.add_argument('out',type=Path)
    a=parser.parse_args();main(a.base,a.library,a.out)
