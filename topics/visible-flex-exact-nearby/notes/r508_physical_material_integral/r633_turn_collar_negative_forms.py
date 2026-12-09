"""Physical radial endpoint corrections across original group boundaries."""
import argparse
import ctypes
import hashlib
import json
import math
from fractions import Fraction as Q
from pathlib import Path

import numpy as np

from r607_negative_wave_reference_residual import bernstein
from r607_south_physical_dtn import CollarBank
from r623_adaptive_cap_wave import BANK_SHA
from r623_adaptive_reference_residual import Synthesis
from r623_native_reference_material_defects import (WEIGHTS,gauss,ld,moments,native_coeff,
                                                     only,packed_phi)
from r623_physical_correction_and_passive_differences import ALLOW,CAND,coefficients,scalar_jets
from r623_remote_equilibrated_residuals import TAIL
from r633_closed_positive_material_forms import FREQ,NORM,UP,slot_product
from r633_coalesced_negative_waves import physical,put
from r633_conforming_negative_waves import LD,TINY,bins,padded

SIGMA=(0.,.0009,.00114,.0012,.005)

SIDES=('sn','ns')
SHA=('a9fe6c0323a146c83a795e515939aacac6290b8e7e0c0199a451fdfcf216b7a3',
     '9a2f5e5cbcc1171c00b91a607d015076eb2e1cefe69785d5fcc04aca908a4b3b')
LABEL='3e-5'
WIDTHS=(LABEL,)
CHOICE={'south':'gram','north':'gram'}
TARGETS={'south':'67c7e6d5f22d8d8b6bfe54a719f764084b0865bac4363b4ccbae0cb776a8633d','north':'32939170a0972e854c350f0bfb73582522c3cbbb495d89d3f0d76e6e2d2ffe79'}
ROUND=LD('5e-17')


def read_ends(base):
    ends=[]
    for k,side in enumerate(SIDES):
        with np.load(only(base/'closed',side+'-coalesced-end-jets.npz',SHA[k])) as f:
            ends.append({key:f[key] for key in f.files if key.startswith(('north','south'))})
    return ends


def targets(side,base,width,one):
    from r633_physical_turn_jet_choices import ROOT,endpoint_controls
    nm=side+'-physical-turn-targets.npz'
    with np.load(only(base/'trial',nm,TARGETS[side])) as f:
        v,a=f['v'][one],f['a'][one]
        ev,ea=f['vr'][one],f['ar'][one]
        hl=f['negativeHeight']
        d,c=f[CHOICE[side]+str(LABEL)]
        edge=Q(float(f['edges'][one]))
    lo,hi=map(Q,ROOT[side])
    # The two fixed latitude values use the same physical turn and the same
    # signed angular quadratic. The entire bracket is included in the errors.
    tau=ld(edge-(lo+hi)/2)
    rad=ld((hi-lo)/2)+LD('1e-27')
    u=d.astype(LD);acc=c.astype(LD)
    h0=tau*u+tau*tau*acc/2
    e0=(abs(u)+abs(tau)*abs(acc))*rad+rad*rad*abs(acc)/2+ROUND*(abs(tau*u)+tau*tau*abs(acc))+TINY
    slope=u+tau*acc-v
    es=ev+abs(acc)*rad+ROUND*(abs(u)+abs(tau*acc)+abs(v))+TINY
    curve=acc-a
    ec=ea+ROUND*(abs(acc)+abs(a))+TINY
    orient=(1 if side=='south' else -1)*(-1 if one else 1)
    b,er=endpoint_controls(h0,slope,curve,e0,es,ec,ld(width),orient)
    return b,er,3*np.arange(b.shape[-1],dtype=LD),hl,u,acc


def bridge(side,edge,height,u,acc):
    from r633_physical_turn_jet_choices import ROOT
    lo,hi=map(Q,ROOT[side])
    dist=ld(max(abs(edge-lo),abs(edge-hi)))+LD('1e-26')
    f=3*np.arange(height.shape[-1],dtype=LD)
    h=abs(height)+dist*abs(u)+dist**2*abs(acc)/2
    v=abs(u)+dist*abs(acc)
    upper=np.sqrt(np.sum(np.stack((v,f*h,h))**2,axis=-1))*UP+TINY
    add=np.stack((dist*abs(u)+dist**2*abs(acc)/2,v,abs(acc)))
    return dist,upper,np.asarray(add)


def bridge_peaks(height,u,acc,dist):
    freq=3*np.arange(height.shape[-1],dtype=LD)
    h=abs(height)+dist*abs(u)+dist*dist*abs(acc)/2
    d=abs(u)+dist*abs(acc)
    m=np.full(len(freq),LD('1.414213562373096'));m[0]=1
    return np.asarray([[np.sum(m*np.cosh(freq*LD(sig))*v,axis=-1) for v in
            (h,freq*h,freq*freq*h,d,freq*d,abs(acc))] for sig in SIGMA])*UP+TINY


def modal(y,er,h,orientation):
    diff=np.diff(y,axis=0)
    first=diff*LD(7*orientation)/h
    # The subtraction acts on the literal extended centers. Its own error is
    # relative to the result, including cancellation; the input radii remain.
    rfirst=(er[:-1]+er[1:]+ROUND*abs(diff)+TINY)*7/h*UP+TINY
    second=(abs(np.diff(first,axis=0))*(1+ROUND)+rfirst[:-1]+rfirst[1:]+TINY)*6/h*UP+TINY
    top=np.max(abs(y)+er,axis=0)
    rate=np.max(abs(first)+rfirst,axis=0)
    freq=3*np.arange(y.shape[-1],dtype=LD)
    angle=freq*top
    L2=np.sqrt(np.sum(np.stack((rate,angle,top))**2,axis=-1))*UP+TINY
    triangle=LD('1.415')*np.sum(np.stack((rate,angle,top)),axis=-1)*UP+TINY
    error=LD('1.415')*np.sum(np.stack((np.max(rfirst,axis=0),
            freq*np.max(er,axis=0),np.max(er,axis=0))),axis=-1)*UP+TINY
    peak=[]
    mass=np.full(len(freq),LD('1.414213562373096')); mass[0]=1
    for sig in SIGMA:
        w=mass*np.cosh(freq*LD(sig))*UP
        peak.append(np.stack([np.sum(w*v,axis=-1) for v in
            (top,angle,freq*angle,rate,freq*rate,np.max(second,axis=0))],axis=0))
    # Bernstein Jensen for the entire correction, with its actual signed
    # first and second controls. The supports of opposite ends are disjoint.
    energy=(h/8*np.sum(((abs(y)+er)**2)*(1+freq**2),axis=(0,2))+
            h/7*np.sum((abs(first)+rfirst)**2,axis=(0,2)))*UP+TINY
    return first,L2,triangle,error,np.array(peak)*UP,energy


def fields(fft,y,der,points):
    k=y.shape[-1]
    norm=np.full(k,math.sqrt(2.)); norm[0]=1
    freq=3*np.arange(k,dtype=float)
    hm=np.einsum('qa,akn->qkn',bernstein(7,points),np.asarray(y,dtype=float),optimize=True)
    tm=np.einsum('qa,akn->qkn',bernstein(6,points),np.asarray(der,dtype=float),optimize=True)
    return np.stack((fft.grid(tm*norm,0),fft.grid(-hm*norm*freq,1),fft.grid(hm*norm,0)))


def old_packets(base,pins,side,root,maxw):
    work=base/'native-temp'
    work.mkdir(exist_ok=True)
    outputs=[]
    for direction in SIDES:
        allrec=pins[direction]
        first=(side=='south')==(direction=='sn')
        rec=allrec[0 if first else -1]
        expected=0 if first else int(allrec[-2][0].split('-')[4])
        rows=[]
        for c in bins(rec,work,direction=='sn',expected):
            a,b=sorted((c.c0,c.c1))
            if max(a,root-maxw)<min(b,root+maxw):
                z=c.b if direction=='sn' else c.b[::-1]
                rows.append((a,b,z.copy()))
            elif first and rows:break
        rows.sort(key=lambda r:r[0])
        if not rows or any(a[1]!=b[0] for a,b in zip(rows,rows[1:])):
            raise ValueError('missing original negative data near the turn')
        outputs.append(rows)
    return outputs


def sample_old(fft,row,l,r,x):
    a,b,z=row
    q=ld((l-a)/(b-a))+ld((r-l)/(b-a))*x
    y=z.astype(LD)[:,None,:]
    h=ld(b-a)
    er=np.zeros_like(y)
    der,l2,sup,error,_,_=modal(y,er,h,1)
    return fields(fft,y,der,np.array(q,dtype=float)),l2,sup,error


def run(side,base,library,pins,out):
    if np.finfo(LD).nmant<63:raise ArithmeticError('extended precision')
    ends=read_ends(base)
    root=Q(float(ends[0][side+'Node']))
    if Q(float(ends[1][side+'Node']))!=root:raise ValueError('different original turn nodes')
    orient=1 if side=='south' else -1
    with np.load(only(base/'mesh','installed-weights.npz',WEIGHTS)) as f:
        nodes=f['nodes']
    with np.load(only(base/'candidate','candidate-slot-comparison.npz',CAND)) as f:
        if not np.array_equal(nodes,f['nodes']):raise ValueError('wrong coefficient mesh')
        ratio=f['ratio']
    allows=np.asarray(json.loads(only(base/'candidate','jet-allowance.json',ALLOW).read_text()),dtype=LD)
    widths=list(map(Q,WIDTHS))
    pin_rows=json.loads(pins.read_text())
    packets=old_packets(base,pin_rows,side,root,max(widths))
    maxk=max(p[2].shape[-1] for rows in packets for p in rows)
    maxk=max(maxk,len(targets(side,base,max(widths),0)[2]))
    fft=Synthesis(ctypes.CDLL(str(library.resolve())),1<<(2*(maxk+710)).bit_length())
    l0,r0=sorted((root,root+orient*max(widths)))
    bank=CollarBank(base/'model',float(l0)-1e-11,float(r0)+1e-11)
    if len(bank.files)!=24 or set(bank.files.values())!=set(BANK_SHA):
        raise ValueError('different physical reference bank')
    breaks={l0,r0,root}
    for rows in packets:
        for a,b,_ in rows:
            breaks.update((a,b))
    qnodes=list(map(Q,nodes))
    breaks.update(qnodes)
    breaks.update(map(Q,bank.starts))
    for h in widths:breaks.add(root+orient*h)
    breaks=sorted(k for k in breaks if l0<=k<=r0)
    qx,qw,_=gauss()
    result={}
    arrays={}
    out.mkdir(exist_ok=True,parents=True)
    nearp=np.flatnonzero((nodes[:-1]<float(r0)+1e-14)&(nodes[1:]>float(l0)-1e-14))
    for label,width in zip(WIDTHS,widths):
        y,rad,freq,height,root_slope,root_acc=targets(side,base,width,0)
        first,l2,sup,err,peaks,energy=modal(y,rad,ld(width),orient)
        lo,hi=sorted((root,root+orient*width))
        body=np.zeros((len(nearp),7,2,355),dtype=LD)
        mrad=np.zeros((len(nearp),7,2),dtype=LD)
        coeff=np.zeros((len(nearp),3,2),dtype=LD)
        zparts=np.zeros((len(nearp),2,2),dtype=LD)
        dots=np.zeros((2,4),dtype=LD)
        fees=np.zeros_like(dots)
        oldeng=np.zeros((3,2),dtype=LD)
        count=0
        pidx=[0,0]
        prior=-1
        rates={}
        for l,r in zip(breaks[:-1],breaks[1:]):
            if l<lo or r>hi:continue
            mid=(l+r)/2
            ind=next(ii for ii in nearp if qnodes[ii]<=l<r<=qnodes[ii+1])
            ei=int(np.searchsorted(nearp,ind))
            if ind not in rates:
                if not (4.54<nodes[ind]<nodes[ind+1]<6.86) or (nodes[ind]<6.2300 and nodes[ind+1]>6.2157):
                    raise ValueError('compact metric or cutoff at an unsupported turn')
                rates[ind],_=coefficients(scalar_jets(nodes,ind,allows,ratio))
            j=int(np.searchsorted(bank.starts,float(mid),'right'))-1
            if j!=prior:
                view,amp=native_coeff(fft,bank,j)
                prior=j
            hdr=bank.rows[j][0]
            a,b=map(Q,hdr[:2])
            if not a<=l<r<=b:raise ValueError('different native split')
            arg=ld((2*l-a-b)/(b-a))+ld(2*(r-l)/(b-a))*qx
            pw=np.stack((np.ones_like(arg),arg,arg*arg,arg**3),axis=-1).astype(float)
            D,S,G,V=np.einsum('cjn,qj->cqn',view,pw,optimize=True)
            u=orient*(ld((l-root)/width)+ld((r-l)/width)*qx)
            B=fields(fft,y,first,np.asarray(u,dtype=float))
            T,A,H=B
            P=np.stack((-(D[:,None]*T+S[:,None]*A),
                        -(S[:,None]*T+G[:,None]*A),-V[:,None]*H))
            starts=[];l2all=[];supall=[];errall=[]
            for i,rows in enumerate(packets):
                while rows[pidx[i]][1]<=l:pidx[i]+=1
                rr=rows[pidx[i]]
                if not rr[0]<=l<r<=rr[1]:raise ValueError('changed old wave interval')
                oh,on,ot,oe=sample_old(fft,rr,l,r,qx)
                starts.append(oh);l2all.append(on);supall.append(ot);errall.append(oe)
            starts+= [B];l2all.append(l2);supall.append(sup);errall.append(err)
            Z=np.concatenate(starts,axis=2)
            sz=np.concatenate(supall,axis=1)
            lz=np.concatenate(l2all,axis=1)
            ez=np.concatenate(errall,axis=1)+LD('2e-9')*sz+TINY
            dx=ld(r-l)
            oldeng+=dx*lz[:,:2]**2*UP
            dots+=dx*np.einsum('q,qij->ij',qw,(np.einsum('sqin,sqjn->qij',P,Z,optimize=True)/fft.n).astype(LD))
            pm=slot_product(amp,sup)
            pe=slot_product(amp,err+LD('2e-9')*sup)+LD('2e-9')*pm+TINY
            delta=(11*np.asarray(hdr[2:6])+2*TAIL+rates[ind])*UP+TINY
            # The scalar residual potential 3 w²FJ/W is separate from the
            # material metric potential. On these true negative cells R608
            # pointwise gives |w²FJ|<.79 and W>.612, including both roots.
            delta[3]+=LD('3')*LD('.79')/LD('.612')*UP
            dc=slot_product(delta,l2)
            fees+=dx*((pe.T@(sz+ez))+(pm.T@ez)+LD('2e-9')*(pm.T@sz)+dc.T@lz)*UP
            mm=[moments(fft,P[k],k==1) for k in range(3)]
            q=mm[2]-FREQ*mm[1]
            ph,dp,_=packed_phi(qnodes[ind],qnodes[ind+1],l,r,qx)
            wr=qw*dx
            body[ei]+=np.einsum('qs,q,qij->sij',dp,wr,mm[0])+np.einsum('qs,q,qij->sij',ph,wr,q)
            hh=ld(qnodes[ind+1]-qnodes[ind]);dm=np.array([1,1,2,2,2,2,2])/hh
            me=pe+LD('3e-10')*pm
            mrad[ei]+=dx*(dm[:,None]*me[0]+1062*me[1]+me[2])*UP
            coeff[ei]+=dx*dc**2*UP
            gz=np.sqrt(qw@np.sum(mm[0]**2/NORM,axis=-1))
            qz=np.sqrt(qw@np.sum(q**2/NORM,axis=-1))
            zparts[ei,0]+=dx*(gz+np.sqrt(LD(709))*me[0])**2*UP
            zparts[ei,1]+=dx*(qz+np.sqrt(LD(709))*(me[2]+1062*me[1]))**2*UP
            count+=1
        if not count:raise ValueError('empty endpoint correction')
        primal=dots[:,:2]+dots[:,:2].T+dots[:,2:]
        price=fees[:,:2]+fees[:,:2].T+fees[:,2:]+LD('3e-13')*abs(primal)+TINY
        truez=(np.sqrt(zparts[:,0])+np.diff(nodes)[nearp,None]*np.sqrt(zparts[:,1]))**2*UP
        correction=np.array([physical(peaks[:,:,i],float(lo),float(hi)) for i in range(2)])
        mrad+=LD('3e-15')*np.max(abs(body),axis=-1)+TINY
        arrays['body'+label]=np.asarray(np.moveaxis(body,2,3),dtype=float)
        arrays['radius'+label]=np.asarray(mrad*UP,dtype=float)
        arrays['geometry'+label]=np.asarray(coeff*UP,dtype=float)
        arrays['referenceZ2'+label]=np.asarray(truez,dtype=float)
        result[label]=dict(panels=count,fee=np.asarray(price*UP,dtype=float).tolist(),
            singleAndMixedForm=np.asarray(primal,dtype=float).tolist(),
            oldFieldAndRamp=np.asarray(dots,dtype=float).tolist(),oldGeometryAndRound=np.asarray(fees*UP,dtype=float).tolist(),
            physicalUpper=np.asarray(correction*UP,dtype=float).tolist(),
            h1Squared=np.asarray(energy*UP,dtype=float).tolist(),shoulderSlotSquared=np.asarray(ld(width)*l2**2*UP,dtype=float).tolist(),nearOriginalEnergy=np.asarray(oldeng*UP,dtype=float).tolist())
    p=out/(side+'-cross-group-endpoint-forms.npz')
    report=dict(side=side,actualNegativeFace=float(root),widths=result,
                packetArchive=[pin_rows[s][0 if (side=='south')==(s=='sn') else -1] for s in SIDES],
                note='The physical cut-to-turn bridge uses one root and common Fourier jets on both sides.')
    d,ub,delta=bridge(side,root,height,root_slope,root_acc)
    # Include both the old constant extension and the changed quadratic on the
    # full unknown negative slice. These are scalar material form prices and
    # original weak load prices, separate from comparison with the P7 core.
    # The sharp A,B,G,V come from the same R608 full real rectangle.
    ix=int(np.searchsorted(nodes,float(root))-1)
    from r633_physical_turn_jet_choices import ROOT
    ll,rr=map(Q,ROOT[side])
    left,right=min(ll,root),max(rr,root)
    if not Q(nodes[ix])<=left<right<=Q(nodes[ix+1]):raise ValueError('unexpected material node at true root')
    true_delta,_=coefficients(scalar_jets(nodes,ix,allows,ratio))
    from r623_native_reference_material_defects import bank_slice
    co=np.zeros(4,dtype=LD)
    for ir,sl,sr in bank_slice(bank,left,right):
        _,amp=native_coeff(fft,bank,ir)
        co=np.maximum(co,np.asarray(amp,dtype=LD)+11*np.asarray(bank.rows[ir][0][2:6],dtype=LD)+2*TAIL+true_delta)
    if min(co)<=0:raise ValueError('uncovered true root')
    co[3]+=LD('3')*LD('.79')/LD('.612')
    oldub=np.sqrt(np.sum(np.stack((np.zeros_like(height),freq*height,height))**2,axis=-1))*UP+TINY
    formpad=d*(slot_product(co,ub).T@ub+slot_product(co,oldub).T@oldub)*UP+TINY
    sourcepad=d*slot_product(co,ub+oldub)**2*UP+TINY
    report['negativePadSignedCenter']=0
    report['negativePadRadius']=np.asarray(formpad*UP,dtype=float).tolist()
    report['negativePadSourceSquared']=np.asarray(sourcepad*UP,dtype=float).tolist()
    report['negativePadMaterialCell']=ix
    allcore=np.zeros((len(nodes)-1,len(SIGMA),8,2))
    for k,direction in enumerate(SIDES):
        with np.load(only(base/'closed',direction+'-coalesced-end-jets.npz',SHA[k])) as f:
            if not np.array_equal(nodes,f['nodes']):raise ValueError('different physical core grid')
            data=f['unflattened'].astype(LD)
            if not np.array_equal(f['sigma'],[0.,.0009,.005]):raise ValueError('wrong original physical strips')
            allcore[:,0,: ,k]=data[:,0];allcore[:,1,:,k]=data[:,1];allcore[:,4,:,k]=data[:,2]
            # Three lines applies to each physical jet on each material element.
            # The time-only frame factors stay fixed throughout the angular strip.
            a=np.maximum(data[:,1],LD('1e-200'));b=np.maximum(data[:,2],LD('1e-200'))
            for z,t in ((2,LD(12)/205),(3,LD(3)/41)):
                allcore[:,z,:,k]=np.exp((1-t)*np.log(a)+t*np.log(b))*UP+TINY
        add=np.zeros_like(allcore[:,:,:,k])
        put(add,nodes,float(lo),float(hi),correction[k])
        allcore[:,:,:,k]=(allcore[:,:,:,k]+add)*float(UP)
    pp=bridge_peaks(height,root_slope,root_acc,d)
    for k in range(2):
        put(allcore[:,:,:,k],nodes,float(left),float(right),physical(pp[:,:,k],float(left),float(right)))
    np.savez_compressed(p,cells=nearp,nodes=nodes,wholeNegativeWithThisEnd=allcore,**arrays)
    report['memberSHA']=hashlib.sha256(p.read_bytes()).hexdigest()
    report['negativeCorrByStrip']=np.max(allcore,axis=(0,2)).tolist()
    doc=out/(side+'-cross-group-endpoint-forms.json')
    doc.write_text(json.dumps(report,sort_keys=True,allow_nan=False)+'\n')
    print('TRUE_CROSS_GROUP_RAMP',json.dumps(report,sort_keys=True),hashlib.sha256(doc.read_bytes()).hexdigest())


if __name__=='__main__':
    ap=argparse.ArgumentParser()
    ap.add_argument('side',choices=('south','north'))
    for k in ('base','library','pins','out'):
        ap.add_argument(k,type=Path)
    run(**vars(ap.parse_args()))
