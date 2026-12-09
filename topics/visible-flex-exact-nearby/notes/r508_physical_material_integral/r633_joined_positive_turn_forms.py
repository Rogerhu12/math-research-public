"""Measure the changed positive root collar against the actual closed positive pair."""
import argparse
import ctypes
import hashlib
import json
from fractions import Fraction as Q
from decimal import Decimal,localcontext,ROUND_FLOOR
from pathlib import Path

import numpy as np

from r607_south_physical_dtn import CollarBank
from r623_adaptive_cap_wave import BANK_SHA
from r623_adaptive_reference_residual import Synthesis
from r623_native_reference_material_defects import WEIGHTS,bank_slice,gauss,ld,moments,native_coeff,only,packed_phi
from r623_remote_equilibrated_residuals import TAIL
from r623_remote_positive_ports import real_geometry
from r633_closed_positive_material_forms import FREQ,NORM,UP,slot_product
from r633_coalesced_negative_waves import POSITIVE,physical,put
from r633_conforming_negative_waves import LD,ROUND,TINY,padded
from r633_physical_turn_jet_choices import ROOT
from r633_quintic_positive_extensions import controls
from r633_turn_collar_negative_forms import (CHOICE,LABEL,SIGMA,TARGETS,bridge,bridge_peaks,fields,modal,targets)


def angular_lower(h):
    with localcontext() as c:
        c.prec=60;c.rounding=ROUND_FLOOR
        result={}
        for sig in SIGMA:
            tot=Decimal(0)
            for j in np.flatnonzero(h[356:])+356:
                n=Decimal(int(3*j));a=2*n*Decimal(str(sig))
                co=(c.exp(a).next_minus()+c.exp(-a).next_minus())/2
                v=abs(Decimal.from_float(float(h[j])))
                tot+=v*v*n**4*co
            result[str(sig)]=str(tot.sqrt().next_minus())
        return result


def elevated(b,r):
    """Degree-elevate a Bernstein quintic to degree seven with absolute radii."""
    for step in (6,7):
        h=np.arange(1,step,dtype=LD)[:,None,None]/step
        v=(1-h)*b[1:]+h*b[:-1]
        e=(1-h)*r[1:]+h*r[:-1]+ROUND*(abs(b[1:])+abs(b[:-1]))+TINY
        b=np.concatenate((b[:1],v,b[-1:]))
        r=np.concatenate((r[:1],e*UP,r[-1:]))
    return b,r


def polynomial(jets,l,r,n):
    zero=np.zeros_like(jets[0],dtype=LD)
    q,err=controls(jets[0].astype(LD),jets[1].astype(LD),zero,zero,ld(r-l))
    q,err=elevated(padded(q.transpose(0,2,1),n),padded(err.transpose(0,2,1),n))
    return q,err


def leg(q,err,h,sign):
    der,l2,sup,er,peaks,energy=modal(q,err,h,sign)
    return (q,der,l2,sup,er,peaks,energy)


def value(fft,shape,x):
    return fields(fft,shape[0],shape[1],np.asarray(x,dtype=float))


def measure(side,base,lib,out):
    if np.finfo(LD).nmant<63:raise ArithmeticError('extended precision required')
    with np.load(only(base/'mesh','installed-weights.npz',WEIGHTS)) as f:
        nodes=f['nodes'];qmesh=list(map(Q,nodes))
    with np.load(only(base/'positive',side+'-quintic-wing-node-jets.npz',POSITIVE[side])) as f:
        t=f['nodes'];jets=f['physicalJets']
    with np.load(only(base/'trial',side+'-physical-turn-targets.npz',TARGETS[side])) as f:
        pface=f['positiveFaceJets']
    face=-1 if side=='south' else 0
    sign=-1 if side=='south' else 1
    facecell=len(t)-2 if face<0 else 0
    edge=Q(float(t[face]))
    w=Q(LABEL)
    end=edge+sign*w
    quad,er,fr,height,root_d,root_a=targets(side,base,w,1)
    qt=list(map(Q,t))
    n=len(fr)
    if n<jets.shape[2] or np.any(jets[face,1:]) or not np.array_equal(jets[face,0],pface[0]):
        raise ValueError('incompatible original turning height')
    ll=min(qt[facecell],edge,end);rr=max(qt[facecell+1],edge,end)
    bank=CollarBank(base/'model',float(ll)-1e-11,float(rr)+1e-11)
    if len(bank.files)!=24 or set(bank.files.values())!=set(BANK_SHA):raise ValueError('physical coefficient identity')
    geom=real_geometry(base/'geometry',side)
    fft=Synthesis(ctypes.CDLL(str(lib.resolve())),1<<(2*(n+710)).bit_length())
    x,wx,_=gauss()
    shoulder=leg(quad,er,ld(w),sign)
    zeros=np.zeros_like(jets[0])
    unflat=np.stack((zeros,pface.copy())) if face<0 else np.stack((pface.copy(),zeros))
    unflat[1 if face<0 else 0,0]=0
    b0,re=polynomial(unflat,qt[facecell],qt[facecell+1],n)
    extra=leg(b0,re,ld(qt[facecell+1]-qt[facecell]),1)
    ids=np.flatnonzero((nodes[:-1]<float(rr)+1e-12)&(nodes[1:]>float(ll)-1e-12))
    body=np.zeros((len(ids),7,2,355),dtype=LD)
    round7=np.zeros((len(ids),7,2),dtype=LD)
    coeff2=np.zeros((len(ids),3,2),dtype=LD)
    zparts=np.zeros((len(ids),2,2),dtype=LD)
    delta2=np.zeros((3,2),dtype=LD)
    strong=np.zeros((2,len(SIGMA),8),dtype=LD)
    pair=np.zeros((2,4),dtype=LD);prad=np.zeros_like(pair)
    panels=0
    for k,(lo,hi) in enumerate(zip(qt,qt[1:])):
        if hi<=ll or lo>=rr:continue
        raw,r0=polynomial(jets[k:k+2],lo,hi,n)
        original=leg(raw,r0,ld(hi-lo),1)
        for ir,a,b in bank_slice(bank,max(ll,lo),min(rr,hi)):
            hdr=bank.rows[ir][0]
            start,stop=map(Q,hdr[:2])
            model,amp=native_coeff(fft,bank,ir)
            bd=sorted({a,b,*[v for v in qmesh if a<v<b],*[v for v in (end,edge) if a<v<b]})
            for l,r in zip(bd[:-1],bd[1:]):
                im=int(np.searchsorted(nodes,float((l+r)/2),'right'))-1
                if not qmesh[im]<=l<r<=qmesh[im+1]:raise ValueError('material split')
                ix=int(np.searchsorted(ids,im))
                xx=ld((l-lo)/(hi-lo))+ld((r-l)/(hi-lo))*x
                count=[]
                if k==facecell:count.append((extra,xx))
                if min(edge,end)<=l<r<=max(edge,end):
                    count.append((shoulder,sign*(ld((l-edge)/w)+ld((r-l)/w)*x)))
                if not count:continue
                added=sum(value(fft,c,u) for c,u in count)
                old=value(fft,original,xx)
                tf=np.concatenate((old,added),axis=2)
                p=ld((2*l-stop-start)/(stop-start))+ld(2*(r-l)/(stop-start))*x
                pw=np.stack((np.ones_like(p),p,p*p,p**3),axis=1).astype(float)
                D,S,G,V=np.einsum('cpn,qp->cqn',model,pw,optimize=True)
                dr,da,dh=added
                stress=np.stack((-(D[:,None]*dr+S[:,None]*da),
                                 -(S[:,None]*dr+G[:,None]*da),-V[:,None]*dh))
                dx=ld(r-l);wr=wx*dx
                pair+=dx*np.einsum('q,qij->ij',wx,(np.einsum('sqin,sqjn->qij',stress,tf,optimize=True)/fft.n).astype(LD))
                el2,sup,ar=[sum(c[i] for c,u in count)*UP+TINY for i in (2,3,4)]
                peak=sum(c[5] for c,u in count)*UP+TINY
                for i in range(2):strong[i]=np.maximum(strong[i],physical(peak[:,:,i],float(l),float(r)))
                delta2+=dx*el2**2*UP
                if max(abs(float(l-edge)),abs(float(r-edge)))>=.06249-1e-12:raise ValueError('invalid root-collar estimate')
                tiny=np.array([4.77e-9,2.54e-9,1.26e-7,.00749] if side=='south'
                              else [4.99e-10,8.06e-10,4.82e-8,.001026])
                dc=(11*np.asarray(hdr[2:6],dtype=LD)+2*TAIL+np.minimum(tiny,geom))*UP
                truth=slot_product(dc,el2)
                ts=np.concatenate((original[3],sup),axis=1)
                tl=np.concatenate((original[2],el2),axis=1)
                te=np.concatenate((original[4],ar),axis=1)+LD('3e-9')*ts+TINY
                ps=slot_product(amp,sup)
                pe=slot_product(amp,ar+LD('3e-9')*sup)+LD('3e-9')*ps+TINY
                prad+=dx*(pe.T@(ts+te)+ps.T@te+LD('3e-9')*(ps.T@ts)+truth.T@tl)*UP
                mm=[moments(fft,stress[u],u==1) for u in range(3)]
                vv=mm[2]-FREQ*mm[1]
                ph,dp,_=packed_phi(qmesh[im],qmesh[im+1],l,r,x)
                body[ix]+=np.einsum('qs,q,qij->sij',dp,wr,mm[0])+np.einsum('qs,q,qij->sij',ph,wr,vv)
                der=np.array([1,1,2,2,2,2,2],dtype=LD)/ld(qmesh[im+1]-qmesh[im])
                m=pe+LD('3e-10')*ps
                round7[ix]+=dx*(der[:,None]*m[0]+1062*m[1]+m[2])*UP
                coeff2[ix]+=dx*truth**2*UP
                ga=np.sqrt(wx@np.sum(mm[0]**2/NORM,axis=-1))
                gb=np.sqrt(wx@np.sum(vv**2/NORM,axis=-1))
                zparts[ix,0]+=dx*(ga+np.sqrt(LD(709))*m[0])**2*UP
                zparts[ix,1]+=dx*(gb+np.sqrt(LD(709))*(1062*m[1]+m[2]))**2*UP
                panels+=1
    if not panels:raise ValueError('empty true positive change')
    from r633_physical_turn_jet_choices import ROOT
    rootlo,roothi=map(Q,ROOT[side])
    left,right=min(rootlo,edge),max(roothi,edge)
    pad,padub,_=bridge(side,edge,height,root_d,root_a)
    baseub=np.sqrt(np.sum(np.stack((np.zeros_like(height),fr*height,height))**2,axis=-1))*UP+TINY
    cap=np.zeros(4,dtype=LD)
    for ir,l,r in bank_slice(bank,left,right):
        _,amp=native_coeff(fft,bank,ir)
        cap=np.maximum(cap,amp+11*np.asarray(bank.rows[ir][0][2:6],dtype=LD)+2*TAIL+geom)
    if min(cap)<=0:raise ValueError('uncovered positive moving bracket')
    padmat=pad*(slot_product(cap,padub).T@padub+slot_product(cap,baseub).T@baseub)*UP+TINY
    im=int(np.searchsorted(nodes,float(edge),'right'))-1
    if not qmesh[im]<=left<right<=qmesh[im+1]:raise ValueError('moving pad crosses material node')
    ix=int(np.searchsorted(ids,im))
    coeff2[ix]+=pad*slot_product(cap,padub+baseub)**2*UP
    final=pair[:,:2]+pair[:,:2].T+pair[:,2:]
    fees=prad[:,:2]+prad[:,:2].T+prad[:,2:]+padmat+LD('3e-13')*abs(final)+TINY
    z=(np.sqrt(zparts[:,0])+np.diff(nodes)[ids,None]*np.sqrt(zparts[:,1]))**2*UP
    out.mkdir(exist_ok=True,parents=True)
    # Recover the entire wing in its original 4119-element coordinates.
    # At the face use the actual shared P4 one-sided datum before adding
    # the shoulder. Thus flattening and unflattening never enter as two norms.
    wing=np.zeros((len(nodes)-1,len(SIGMA),8,2))
    zero=np.zeros_like(jets[0],dtype=LD)
    jetsp=jets.copy();jetsp[face]=pface
    freq=3*np.arange(jets.shape[2],dtype=LD)[:,None]
    weight=np.full_like(freq,LD('1.414213562373096'));weight[0]=1
    for k,(a,b) in enumerate(zip(qt,qt[1:])):
        h=ld(b-a)
        q,re=controls(jetsp[k].astype(LD),jetsp[k+1].astype(LD),zero,zero,h)
        dd=np.diff(q,axis=0)
        ddre=re[:-1]+re[1:]+ROUND*(abs(q[1:])+abs(q[:-1]))+TINY
        u0=np.max(abs(q)+re,axis=0)
        u1=np.max(abs(dd)+ddre,axis=0)*5/h
        u2=np.max(abs(np.diff(dd,axis=0))+ddre[:-1]+ddre[1:]+ROUND*(abs(dd[1:])+abs(dd[:-1])),axis=0)*20/h**2
        peaks=np.asarray([[np.sum(weight*np.cosh(freq*LD(sig))*v,axis=0) for v in
                          (u0,u0*freq,u0*freq**2,u1,u1*freq,u2)] for sig in SIGMA])*UP+TINY
        add=shoulder[5] if max(a,min(end,edge))<min(b,max(end,edge)) else 0
        for i in range(2):put(wing[:,:,:,i],nodes,float(a),float(b),physical((peaks+add)[:,:,i],float(a),float(b)))
    pp=bridge_peaks(height,root_d,root_a,pad)
    for i in range(2):put(wing[:,:,:,i],nodes,float(left),float(right),physical(pp[:,:,i],float(left),float(right)))
    f=out/(side+'-joined-positive-change.npz')
    np.savez_compressed(f,nodes=nodes,cells=ids,wholePositive=wing,body=np.asarray(np.moveaxis(body,2,3),dtype=float),
                        arithmetic=np.asarray((round7+LD('3e-15')*np.max(abs(body),axis=-1))*UP,dtype=float),
                        coefficientL2Squared=np.asarray(coeff2*UP,dtype=float),
                        zeroDerivativeSquared=np.asarray(z*UP,dtype=float))
    result=dict(side=side,choice=CHOICE[side],width=LABEL,count=panels,
                fixedTraceSecondLower=angular_lower(height[0 if side=='north' else 1]),
                gramChange=np.asarray(final,dtype=float).tolist(),radius=np.asarray(fees*UP,dtype=float).tolist(),
                padRadius=np.asarray(padmat*UP,dtype=float).tolist(),fixedH1Slots=np.asarray(np.sqrt(delta2)*UP,dtype=float).tolist(),
                correctionPhysical=np.asarray(strong*UP,dtype=float).tolist(),wholePositiveByStrip=np.max(wing,axis=(0,2)).tolist(),memberSHA=hashlib.sha256(f.read_bytes()).hexdigest())
    doc=out/(side+'-joined-positive-change.json')
    doc.write_text(json.dumps(result,sort_keys=True,allow_nan=False)+'\n')
    print('JOINED_POSITIVE_CHANGE',json.dumps(result,sort_keys=True),hashlib.sha256(doc.read_bytes()).hexdigest())


if __name__=='__main__':
    ap=argparse.ArgumentParser()
    ap.add_argument('side',choices=('south','north'))
    for name in ('base','lib','out'):ap.add_argument(name,type=Path)
    measure(**vars(ap.parse_args()))
