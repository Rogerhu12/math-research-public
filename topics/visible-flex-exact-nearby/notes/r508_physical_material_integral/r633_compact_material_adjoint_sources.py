"""Full original material adjoint on zero-outer-height local tests, with radial jumps assembled."""
import argparse
import ctypes
import json
from fractions import Fraction
from pathlib import Path

import numpy as np

from r623_native_reference_material_defects import (
    BANK_SHA, CollarBank, LD, MASS, MODE, Synthesis, cell, gauss, momnorm)
from r628_complete_original_source_tests import NODE, RAW, arr, digest, one, parts
from r628_full_cauchy_response import load_input
from r633_meridional_harmonic_couplings import changes

UP=1.000001
SMALL=1e-90
WINDOWS=((3031,3040),(3076,3085))


def upper(x):
    return np.asarray(x,dtype=LD)*LD(UP)+LD(SMALL)


def width_norm(x):
    return upper(np.sqrt(np.sum(np.asarray(x,dtype=LD)**2,axis=0)))


def closed_derivative_price(edges,bubble,shape_errors,zero_squares,nodes):
    # w and C_a w have zero outer height, degree at most 354 in the material
    # angle. Only those two boundary moments disappear. Every interior conormal
    # jump occurs in the sum of the adjacent endpoint moments.
    h=np.diff(nodes.astype(LD))
    count=len(h)
    internal=edges[1:-1]
    prefix=np.zeros((count,2,355),dtype=LD)
    if count>1:
        prefix[:-1]=np.cumsum(internal[::-1],axis=0)[::-1]
    # This common vector can be any dyadic number. Its pairing with w' is zero.
    center=np.asarray(np.einsum('i,iqj->qj',h,prefix)/h.sum(),dtype=float)
    centered=prefix-center[None]
    eps=np.zeros((count,2),dtype=LD)
    if count>1:
        er=shape_errors[:-1,1]+shape_errors[1:,0]
        eps[:-1]=np.cumsum(er[::-1],axis=0)[::-1]
    eps+=LD('1e-13')*(np.sum(momnorm(internal),axis=0)+momnorm(center)+SMALL)
    # Arithmetic in the signed endpoint/bubble sum precedes the angular dual norm.
    e=upper(momnorm(centered)+eps)
    b=upper(momnorm(bubble)+shape_errors[:,2:]+LD('1e-14')*momnorm(bubble))
    retained=upper(np.sum(h[:,None]*e**2,axis=0)+np.einsum(
        'i,k,ikq->q',h,np.arange(3,12,2,dtype=LD)/4,b*b))
    complement=upper(np.sum(zero_squares,axis=0))
    return retained,complement,upper(np.sqrt(retained+complement))


def charge(slot_squares,length):
    # Ordinary H1, and the separate purely radial derivative dual on this
    # zero-outer-height patch. The coefficients carry physical angular mass.
    p,a,v=upper(np.sqrt(np.sum(slot_squares,axis=0)))
    gradonly=upper(p+LD(length)/LD('3.1415926535897')*(1062*a+v))
    ordinary=upper(np.sqrt(p*p+a*a+v*v))
    return ordinary,gradonly


def pack(root,library,out):
    geom_nodes,_,rows=load_input(one(root/'geometry','all-material-real-jets.npz'),
                                 one(root/'geometry','full-material-coefficient-budgets.json.gz'))
    n=arr(one(root/'waves','nodes.npy'),NODE)
    trace=arr(one(root/'waves','values.npy'),RAW)
    summaries=parts((p for p in (root/'waves').rglob('summary.json') if p.with_name('interiors.npy').is_file()),
                    'interiorSha256',8)
    receipt=Path(__file__).resolve().parents[1]/'2026-12-08-e68bc6c3-R602-c2-meridian-frames-receipt.json'
    frozen=json.loads(receipt.read_text())['inputs']['interiors']
    if [(a,b,digest(Path(z.filename))) for a,b,z in summaries]!=[(v['first'],v['end'],v['sha256']) for v in frozen]:
        raise ValueError('different original five bubbles')
    if not np.array_equal(n,geom_nodes) or np.finfo(LD).nmant<63:raise ValueError('different material arithmetic')
    bank=CollarBank(root/'bank',float(n[WINDOWS[0][0]]),float(n[WINDOWS[-1][1]]))
    if len(bank.files)!=24 or set(bank.files.values())!=set(BANK_SHA):raise ValueError('different 709-mode bank')
    fft=Synthesis(ctypes.CDLL(str(library.resolve())),2048);gw=gauss();cache={'j':-1}
    out.mkdir(parents=True,exist_ok=True)
    report=[];pieces={}
    for start,stop in WINDOWS:
        nn=stop-start
        rr=np.zeros((nn,7,2,355),dtype=LD);radii=np.zeros((nn,7,2),dtype=LD)
        zz=np.zeros((nn,2),dtype=LD);er=np.zeros((nn,3,2),dtype=LD);real=np.zeros_like(er)
        raw=np.zeros_like(er);potential=np.zeros_like(er);diffe=np.zeros((nn,4),dtype=LD)
        for loc,e in enumerate(range(start,stop)):
            blocks=[(a,z) for a,b,z in summaries if a<=e<b]
            if len(blocks)!=1:raise ValueError('incomplete original P6 field')
            a,z=blocks[0]
            w=np.concatenate((trace[e:e+2],z[e-a]),axis=0).transpose(0,2,1)
            basis=np.asarray(w[:,[1,3,1,3]],dtype=LD)
            x,jj,round2,zsq,en,be,_,_=cell(e,Fraction(n[e]),Fraction(n[e+1]),basis,abs(basis),bank,fft,gw,None,cache)
            rr[loc]=x[:,:2];radii[loc]=upper(jj[:,:2]+LD('1e-14')*momnorm(x[:,:2]))
            zz[loc]=zsq[0,:2];er[loc]=upper((np.sqrt(round2[:,:2])+np.sqrt(be[:,:2]))**2)
            extra,_=changes(rows[e],n[e],n[e+1])
            if len(extra)!=4 or min(extra)<0:raise ValueError('invalid full physical material comparison')
            d,s,g,v=np.asarray(extra,dtype=LD);diffe[loc]=extra
            val,rt,az=upper(np.sqrt(en[:,:2]))
            real[loc]=upper(np.stack((d*rt+s*az,s*rt+g*az,v*val))**2)
            # The raw angular differential differs from the typed one by chi*F*J/C.
            # The whole interval lies in chi=1 and the original real bound -C>.242.
            extra_f=rows[e]['F'][1]*rows[e]['G']['J']/.242
            raw[loc,1]=upper(extra_f*az)**2
            # A direct alternate bound for |V_A q| in -L_Aq.
            G=rows[e]['G']
            V=G['w']**2*G['J']*(2*G['K']+3*rows[e]['F'][1]/G['W'])
            potential[loc,2]=upper(V*val)**2
        pieces[f'rows_{start}']=rr.astype(float);pieces[f'rowRadius_{start}']=upper(
            radii+LD('2e-15')*momnorm(rr)).astype(float)
        pieces[f'zeroDerivative_{start}']=zz.astype(float);pieces[f'physicalDifferences_{start}']=diffe.astype(float)
        pieces[f'slotErrorSquared_{start}']=np.stack((er,real,raw,potential)).astype(float)
        for l,r in [(start,stop),(start+4,start+5)]:
            ids=slice(l-start,r-start);nod=n[l:r+1];length=upper(LD(nod[-1])-LD(nod[0]))
            endpoints=np.zeros((r-l+1,2,355),dtype=LD)
            endpoints[:-1]+=rr[ids,0];endpoints[1:]+=rr[ids,1]
            retained,zero,c0=closed_derivative_price(endpoints,rr[ids,2:],radii[ids],zz[ids],nod)
            ar,ar_t=charge(er[ids],length);delta,delta_t=charge(real[ids],length)
            rawfee,raw_t=charge(raw[ids],length);vfee,v_t=charge(potential[ids],length)
            native=upper(c0+np.minimum(ar,ar_t))
            typed=upper(native+np.minimum(delta,delta_t))
            result=dict(first=l,end=r,zeroOuterHeight=True,retainedSquare=retained,
                        zeroDerivativeSquare=zero,nominalDerivativeRoot=c0,native=native,
                        modelAndArithmetic=np.minimum(ar,ar_t),rawTyped=np.minimum(rawfee,raw_t),
                        physicalComparison=np.minimum(delta,delta_t),potential=np.minimum(vfee,v_t),
                        typedPhysicalDual=typed,rawPhysicalDual=upper(typed+np.minimum(rawfee,raw_t)),
                        typedDerivativeDual=upper(c0+ar_t+delta_t),rawDerivativeDual=upper(c0+ar_t+delta_t+raw_t))
            report.append({k:np.asarray(v,dtype=float).tolist() if isinstance(v,np.ndarray) else v for k,v in result.items()})
    p=out/'signed-original-adjoint-local-rows.npz';np.savez_compressed(p,nodes=n,**pieces)
    summary=dict(rows=report,mesh=NODE,waves=RAW,interiors=[v['sha256'] for v in frozen],nativeBank=sorted(BANK_SHA),
                 signedMember=digest(p),note='The observed functions have zero height at both outer nodes of each indicated patch.')
    (out/'local-adjoint-source-prices.json').write_text(json.dumps(summary,indent=2,allow_nan=False)+'\n')
    print('LOCAL_R633_TWO_TRUE_ADJOINT_SOURCES',json.dumps(summary,sort_keys=True),flush=True)


if __name__=='__main__':
    p=argparse.ArgumentParser();p.add_argument('root',type=Path);p.add_argument('library',type=Path)
    p.add_argument('out',type=Path);args=vars(p.parse_args());pack(**args)
