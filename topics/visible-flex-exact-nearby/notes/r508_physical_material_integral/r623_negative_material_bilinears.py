"""Integrate the negative-region material self form on the two literal unshifted field directions."""
import argparse
import ctypes
import json
import math
from pathlib import Path
import numpy as np

from r607_negative_gauss_time import base_angles
from r607_negative_wave_trials import NORTH,SOUTH
from r607_south_physical_dtn import CollarBank,digest
from r623_actual_body_transfer import compression,FIELD_SHA
from r623_adaptive_cap_wave import BANK_SHA
from r623_adaptive_reference_residual import Synthesis
from r623_corrected_positive_row import cosgrid
from r623_correlated_material_tests import UP,SMALL
from r623_positive_material_fields import Material,quadrature,trial_interval
from r623_remote_radial_bubbles import loop_rows,value

DIRECTIONS=('half-forward-plus-reverse','forward-minus-reverse')
PAIRS=((0,0),(0,1),(1,1))

def true_coefficient(raw,hdr,l,r,terms,pulse,shoulder,ordinary):
    a,b=hdr[:2];xx=((l-a)+(r-b))/(b-a);rad=(r-l)/(b-a)
    x0,m0,c0,_,_,_=base_angles(0.)
    if shoulder:x0,m0,c0=max(17.,x0),max(7.,m0),max(8.,c0)
    # The literal fifth positive term k_old*dW divided by a lower bound
    # for |K_b| recovers a true uniform W comparison. The mean of 2kJ and
    # the actual time-only k give that bound independently of the old clock.
    v=raw[3,:,0];mag=abs(np.dot(v,[1,xx,xx*xx,xx**3]))
    margin=(rad*np.dot(abs(v),[0,1,2,3])+1e-12*sum(abs(v))+ordinary[3])*UP+SMALL
    J=.568**-1.5*UP
    Kfloor=max(0.,(mag-margin)/(2*1.726**2*J*UP)-SMALL)
    dJ=2*J
    if Kfloor:dJ=min(dJ,1.5*terms[4]*.568**-2.5/Kfloor*UP)
    # The original Gauss tape multiplies these base values by a larger
    # shoulder constant on its own closed rows. Division by the smaller
    # global values is therefore valid on every clipped subinterval.
    dm=terms[2]/(2*1.145)*UP;dc=terms[1]/8.154*UP
    realF=(1.885e-9+sum(terms))*UP
    dG=(sum(terms[[1,2,4,5]])+1.885e-9)/.242*UP
    dclock=2501.*1.726**2*8.449e-13+1.699863e-7*int(pulse)
    rates=np.array([J*dc+c0*dJ,J*dm+m0*dJ,J*dG+x0*dJ,
                    2*(1.726**2*9.584*dJ+dclock*J)+3*1.726**2*J*realF/.568])
    return (ordinary+rates)*UP+SMALL

def integral(side,fields,models,gauss,library,out):
    traces=[Material(side,fields,name) for name in DIRECTIONS]
    clock=traces[0].clock;L=max(clock[0],SOUTH[1]);R=min(clock[-1],NORTH[0])
    if R<=L:raise ValueError('missing negative-region material fields')
    bank=CollarBank(models,SOUTH[1],NORTH[0])
    if len(bank.rows)!=3930 or set(bank.files.values())!=set(BANK_SHA):raise ValueError('different physical bank')
    if digest(gauss)!=FIELD_SHA:raise ValueError('different actual Gauss comparison')
    with np.load(gauss,allow_pickle=False) as z:
        left=z['left'];right=z['right'];terms=z['terms'][0];pulse=z['physicalSupport']
        if len(left)!=12877 or not np.array_equal(right[:-1],left[1:]):raise ValueError('incomplete physical tape')
    mesh=np.unique(np.r_[L,clock[(clock>L)&(clock<R)],R]);out.mkdir(parents=True,exist_ok=True)
    fft=Synthesis(ctypes.CDLL(str(library.resolve())),4096);x,w,_=quadrature()
    ref=np.zeros((len(mesh)-1,3,4));fee=np.zeros_like(ref);rnd=np.zeros_like(ref)
    shoulder=np.array([4.671418214845624+2.2e-11,6.230920331077979-2.2e-11])
    gates=np.unique(np.r_[left,right[-1],shoulder]);pieces=0
    for i,(a,b) in enumerate(zip(mesh,mesh[1:])):
        for l,r,row in loop_rows(bank,a,b,gates):
            pos=int(np.searchsorted(left,l,'right')-1)
            if not left[pos]<=l<r<=right[pos]:raise ValueError('comparison clock gap')
            raw,_,grid=value(bank,row,l,r,x,fft);D,S,G,V=grid;hdr=bank.rows[row][0]
            delta=true_coefficient(raw,hdr,l,r,terms[pos],pulse[pos],l<shoulder[0] or r>shoulder[1],compression(hdr)[0])
            maximum=2*np.sum(abs(raw),axis=(1,2))*UP+SMALL;dx=r-l
            data=[trial_interval(t,l,r,x,fft,grid) for t in traces]
            for k,(j,h) in enumerate(PAIRS):
                v0,t0,a0,_,_,ev0,et0,ea0=data[j][3];v1,t1,a1,_,_,ev1,et1,ea1=data[h][3]
                p0,q0,z0=data[j][5];p1,q1,z1=data[h][5]
                # Every product has degree <=15 in radial time and complete
                # angular support <=1416 before integration in mean measure.
                f=np.array([(w@np.mean(factor,axis=1)) for factor in
                            (-D*p0*p1,-S*(p0*q1+q0*p1),-G*q0*q1,-V*z0*z1)])
                ref[i,k]+=dx*f
                nm=np.array([t0*t1,t0*a1+t1*a0,a0*a1,v0*v1])
                # L2 integration of a product remains valid when the factors
                # are complex Fourier expansions of real physical functions.
                fee[i,k]+=dx*delta*nm
                e=np.array([t0*et1+t1*et0,t0*ea1+et0*a1+t1*ea0+et1*a0,
                            a0*ea1+a1*ea0,v0*ev1+v1*ev0])
                u0,up0,ua0=data[j][4];u1,up1,ua1=data[h][4]
                amp=np.array([up0*up1,up0*ua1+up1*ua0,ua0*ua1,u0*u1])
                rnd[i,k]+=dx*maximum*(e+7e-10*amp)+SMALL
            pieces+=1
    pad=np.zeros(3)
    if side=='south':lo,hi=SOUTH
    else:lo,hi=NORTH
    fil=[t.select(lo,hi)[8] for t in traces]
    for k,(j,h) in enumerate(PAIRS):
        v0,t0,a0=fil[j][:3];v1,t1,a1=fil[h][:3]
        pad[k]=(hi-lo+5e-14)*(50*t0*t1+22*(t0*a1+t1*a0)+1000*a0*a1+2050*v0*v1)*UP+SMALL
    dest=out/(side+'-material-negative-bilinears.npz')
    np.savez_compressed(dest,first=traces[0].lo,nodes=mesh,orientation='normal',names=DIRECTIONS,pairs=PAIRS,
        center=ref,coefficient=fee*UP+SMALL,arithmetic=rnd*UP+SMALL,pads=pad)
    print('NEGATIVE_MATERIAL_BILINEARS',side,pieces,digest(dest),ref.sum(axis=(0,2)).tolist(),
          fee.sum(axis=(0,2)).tolist(),rnd.sum(axis=(0,2)).tolist(),pad.tolist(),flush=True)

if __name__=='__main__':
    p=argparse.ArgumentParser();p.add_argument('side',choices=['south','north'])
    for n in ('fields','models','gauss','library','out'):p.add_argument(n,type=Path)
    integral(**vars(p.parse_args()))
