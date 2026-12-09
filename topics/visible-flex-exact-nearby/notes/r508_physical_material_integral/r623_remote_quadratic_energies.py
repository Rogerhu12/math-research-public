"""Recover the true quadratic remote DtN energies from the two certified P2 fields."""
import argparse
import ctypes
import json
import math
from fractions import Fraction
from pathlib import Path
import numpy as np
from r607_south_physical_dtn import digest
from r623_adaptive_reference_residual import Synthesis
from r623_corrected_positive_row import cosgrid,quadrature
from r623_remote_positive_trials import CAP,FACE
from r623_remote_positive_ports import PADS,CUT_ERROR
from r623_remote_equilibrated_residuals import read_trial,bound_coeff
from r623_remote_radial_bubbles import loop_rows,value
from r623_zero_turn_physical_pairings import Primal,REMOTE
from r623_adaptive_terminal_matrix import ENDPOINT
U=1.0000003
TINY=1.e-100

def measure(side,model,base,extra,geometry,prior,library,out):
    actual,nodes,st,ct,field,root,cut,bank,transfer=read_trial(model,base,geometry)
    if side!=actual:raise ValueError('different incident direction')
    pr=Primal(side,False,model,geometry,base,extra)
    if digest(extra)!=REMOTE[side][1]:raise ValueError('uncertified P2 witness')
    old=json.loads((prior/(side+'.json')).read_text())
    if old['trialEndpoint']!=ENDPOINT[side]:raise ValueError('different opposite trace')
    lib=ctypes.CDLL(str(library.resolve()));x,w,_=quadrature();fft_cache={}
    center=[];cost=[];ar=[];absolute=[];steps=0;face=FACE[side]
    gates=np.unique(np.r_[4.29,7.11,face+(-1 if side=='south' else 1)*.06249])
    for i,(a,b) in enumerate(zip(nodes,nodes[1:])):
        k=max(ct[i:i+2]);n=max(2048,1<<int(2*k+710).bit_length())
        if n not in fft_cache:fft_cache[n]=Synthesis(lib,n)
        fft=fft_cache[n];hz=3*np.arange(k)
        for l,r,j in loop_rows(bank,a,b,gates):
            f,p,s0,stau,fe,pe=pr.evaluate(l,r,x)
            if len(s0)!=k:raise ValueError('P2 clock mismatch')
            H=cosgrid(fft,f);P=cosgrid(fft,p);A=cosgrid(fft,-f*hz,True)
            raw,_,(D,S,G,V)=value(bank,j,l,r,x,fft)
            val=np.mean(-D*P*P-2*S*P*A-G*A*A-V*H*H,axis=1);dx=r-l
            center.append(dx*float(w@val))
            rawsize=2*np.sum(abs(raw),axis=(1,2))*U+TINY
            six=(s0,stau,hz*s0,fe,pe,hz*fe)
            v,t,ang,ev,et,ea=[np.linalg.norm(z)*U+TINY for z in six]
            nv,nt,na=[sum(z)*1.415*U+TINY for z in six[:3]]
            nd,ns,ng,nvcoef=rawsize
            # Evaluation of p in Fourier coefficients precedes its transform.
            # The P2 evaluator's pe includes cancellation of the two endpoint
            # coefficients divided by the actual physical cell width.
            absolute.append(dx*(nd*nt**2+2*ns*nt*na+ng*na**2+nvcoef*nv**2))
            ar.append(dx*(2*nd*et*t+2*ns*(et*ang+t*ea)+2*ng*ea*ang+2*nvcoef*ev*v))
            near=max(abs(face-l),abs(face-r))+PADS[side]<.06249
            dd,ds,dg,dv=bound_coeff(raw,bank.rows[j][0],l,r,near,side,transfer)[0]
            cost.append(dx*(dd*t*t+2*ds*t*ang+dg*ang*ang+dv*v*v))
            steps+=1
    h=pr.cut;hz=3*np.arange(len(h));cap=float(CAP[side]*np.dot(h*h,hz))
    capfee=(CUT_ERROR[side]+1e-12)*np.dot(h*h,np.sqrt(1+hz*hz))*U+TINY
    order=3*np.arange(len(pr.root));pad=PADS[side]*(3*np.dot(order*pr.root,order*pr.root)+66*np.dot(pr.root,pr.root))*U+TINY
    mid=math.fsum(center)+cap
    geom=math.fsum(cost)*U+TINY
    rnd=(math.fsum(ar)+6e-10*math.fsum(absolute)+4e-12*(abs(cap)+abs(mid)))*U+TINY
    whole=(geom+rnd+capfee+pad)*U+TINY;rnorm=REMOTE[side][0]
    qlo=math.nextafter(mid-whole-(rnorm*rnorm)*U,-math.inf);qhi=math.nextafter(mid+whole,math.inf)
    # The old specified diagonal used exactly these same printed rational
    # endpoints, with its corresponding sign, before its final outward round.
    # Removing the identical input from that expression keeps its rounding.
    tr=old['quadraticTrace'];ol,oh=map(Fraction,tr['specifiedGalerkinDiagonal'])
    zl,zh=(Fraction(tr['completeOppositeQuadratic'][s]) for s in ('lower','upper'))
    il=max(ol,ol-zl+Fraction(qlo));iu=min(oh,oh-zh+Fraction(qhi))
    if il>iu:raise ArithmeticError('different genuine signed diagonals')
    result=dict(side=side,physicalTrials=steps,trialSHA=digest(extra),originalAction=digest(prior/(side+'.json')),
        positiveTrialCenter=mid,arithmetic=rnd,coefficients=geom,actualPolar=capfee,constantRootPad=pad,
        trialEnergyError=rnorm,capLower=qlo,capUpper=qhi,
        genuineGalerkinDiagonal=[math.nextafter(float(il),-math.inf),math.nextafter(float(iu),math.inf)])
    out.mkdir(parents=True,exist_ok=True);(out/(side+'-tightened-remote-quadratic-energy.json')).write_text(json.dumps(result,sort_keys=True)+'\n')
    print('COMPLETE_REMOTE_QUADRATIC_ENERGY',json.dumps(result,sort_keys=True),flush=True)

if __name__=='__main__':
    p=argparse.ArgumentParser();p.add_argument('side',choices=['south','north'])
    for k in ('model','base','extra','geometry','prior','library','out'):p.add_argument(k,type=Path)
    measure(**vars(p.parse_args()))
