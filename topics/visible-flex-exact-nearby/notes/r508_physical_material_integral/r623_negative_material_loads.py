"""Signed loads of the two R623 heights against the original material P6 space."""
import argparse
import bisect
import ctypes
import hashlib
import io
import json
import math
from fractions import Fraction
from pathlib import Path

import numpy as np

from r607_negative_wave_reference_residual import bernstein, gauss
from r607_negative_wave_trials import NORTH, SOUTH
from r607_south_physical_dtn import CollarBank, digest
from r623_adaptive_cap_wave import BANK_SHA
from r623_adaptive_reference_residual import Cubic, ENDPOINT, Synthesis, signature


MESH_SHA = '83eae39042f0a08171e4d0e31c6af4b79493628e316d13def2788ab99b1109ff'
WEIGHTS_SHA = '3b722cd74c8817af821c1a154a2fd195e2625374f7814d920f07c919e7a15231'
UP = 1.00000001
TINY = 1e-100
ORDER = 355
GRID = 4096
MASS = np.r_[1., .5*np.ones(ORDER-1)]
PARITY = (-1.)**np.arange(ORDER)


def mesh_from(path):
    if digest(path) != WEIGHTS_SHA:
        raise ValueError('different physical weights')
    with np.load(path) as z:
        nodes = z['nodes']
    encoded = io.BytesIO()
    np.save(encoded, nodes)
    if (hashlib.sha256(encoded.getvalue()).hexdigest() != MESH_SHA or
            nodes.shape != (4120,) or not np.all(np.diff(nodes)>0)):
        raise ValueError('wrong material meridian nodes')
    return nodes, [Fraction(v) for v in nodes]


def original_shapes(x, width):
    # Columns are the old endpoints then integrated Legendre degrees 2..6.
    x=np.atleast_1d(x)
    pol=np.polynomial.legendre.legvander(x,6)
    phi=np.column_stack(((1-x)/2,(1+x)/2,
                         *((pol[:,k]-pol[:,k-2])/(2*k-1) for k in range(2,7))))
    dphi=np.column_stack((-np.ones(len(x)),np.ones(len(x)),
                          *(2*pol[:,k-1] for k in range(2,7))))/width
    return phi,dphi


def cuts(nodes, left, right):
    e=bisect.bisect_right(nodes,left)-1
    if e<0 or right>nodes[-1] or not left<right: raise ValueError('bad material interval')
    while left<right:
        stop=min(right,nodes[e+1])
        yield e,left,stop
        left=stop
        e+=1


def cos_moments(values, fft):
    # The same certified cosine synthesis reads the normalized DFT. The
    # midpoint is split out because the synthesis interface excludes Nyquist.
    half=fft.n//2
    plus=values[...,:half].copy()
    plus[...,1:]+=values[...,:half:-1]
    center=fft.grid(plus/fft.n,0)[...,:ORDER]
    return center + values[...,half,None]*PARITY/fft.n


def packet_sample(B, left, right, a, b, el, er, cub, fft, x, weights):
    # Only modes n<=354+708 can reach a test at j<=354 in the cubic bank.
    coef=B[:,:1063,0,:]
    full=float(right-left)
    width=float(b-a)
    ew=float(er-el)
    theta=3*np.arange(coef.shape[1],dtype=float)
    norm=np.full(coef.shape[1],math.sqrt(2.)); norm[0]=1.
    tau=float((a-left)/(right-left))+float((b-a)/(right-left))*x
    z=-1+2*(float((a-el)/(er-el))+float((b-a)/(er-el))*x)
    phi,dphi=original_shapes(z,ew)
    rate=7*np.diff(coef,axis=0)/full
    poly=np.einsum('qa,ans->qns',bernstein(7,tau),coef,optimize=True)*norm[None,:,None]
    deriv=np.einsum('qa,ans->qns',bernstein(6,tau),rate,optimize=True)*norm[None,:,None]
    h,p=poly[:,:,0],poly[:,:,1]
    ht,pt=deriv[:,:,0],deriv[:,:,1]
    fields=np.stack((h,p,ht,pt,-theta*h,-theta*ht,-theta**2*h),axis=1)
    h,p,ht,pt,ha,hta,haa=fft.grid(fields,[0,0,0,0,1,1,0]).transpose(1,0,2)
    D,S,G,V,_,Sa,Ga=cub.at(a,b,x)
    g=p+D*ht+S*ha
    R=pt-Sa*ht-S*hta-Ga*ha-G*haa+V*h
    gd,rd=cos_moments(np.stack((g,R)),fft)
    # Bound actual signed densities at all exact quadrature nodes relative
    # to the stored centers. Include Fourier synthesis and analysis and the
    # non-symmetric material-time split. No cancellation is used to price it.
    bmax=1.415*UP*np.max(abs(coef),axis=0)
    rmax=1.415*UP*np.max(abs(rate),axis=0)
    hb,pb=np.sum(bmax,axis=0)
    htb,ptb=np.sum(rmax,axis=0)
    hab=float(theta@bmax[:,0]); htab=float(theta@rmax[:,0])
    haab=float(theta**2@bmax[:,0])
    d,s,k,v,_,sa,ka=cub.maximum
    amp=np.array([pb+d*htb+s*hab,ptb+sa*htb+s*htab+ka*hab+k*haab+v*hb])
    num=5e-11*amp+TINY
    load=-width*((dphi.T*weights)@gd+(phi.T*weights)@rd)
    # Sup |phi|<=1 and sup |dphi|<=(1,1,2,2,2,2,2)/ew;
    # 5e-11 includes quadrature, basis, contractions and all summation in
    # one cell. Absolute round columns are common upper bounds for each j.
    dmax=np.r_[1.,1.,2*np.ones(5)]/ew
    error=UP*width*(dmax*num[0]+num[1])+TINY
    # Ordinary angular L2 at the Gauss nodes from physical *moments*:
    # the Riesz inverse mu_j is required here. On zero-end bubbles the
    # derivative coefficient is g and h_e R suffices for the value coefficient.
    rms=np.sqrt((np.stack((gd,rd))**2/MASS[None,None,:]).sum(axis=2)@weights)
    rms=UP*(rms+math.sqrt(float(np.sum(1/MASS)))*num)+TINY
    return load,error,UP*width*rms*rms+TINY


def packet(bank_path,tape,checkpoint,lib,weight_path,out):
    nval,nodes=mesh_from(weight_path)
    ck=json.loads(checkpoint.read_text())
    direct=ck['identity']['direction']
    ep=checkpoint.with_name('endpoints.npz')
    if ck['end']!=3930 or digest(ep)!=ENDPOINT[direct] or ck['endpointSHA256']!=ENDPOINT[direct]:
        raise ValueError('wrong completed wave')
    name=tape/'blocks.json'; meta=json.loads(name.read_text())
    if meta['identity']!=ck['identity']:raise ValueError('wrong packet identity')
    pin=[v for v in ck['ledger'] if (v['first'],v['end'])==(meta['first'],meta['end'])]
    if len(pin)!=1 or pin[0]['manifestSHA256']!=digest(name):raise ValueError('wrong packet archive')
    bank=CollarBank(bank_path,SOUTH[1],NORTH[0])
    if len(bank.rows)!=3930 or bank.files!=ck['identity']['bank'] or set(bank.files.values())!=set(BANK_SHA):
        raise ValueError('wrong original bank')
    fft=Synthesis(ctypes.CDLL(str(lib.resolve())),GRID)
    x,weights=gauss(11)
    previous=None;start_data=None;cur=None;cells={};steps=0
    for entry in meta['blocks']:
        f=tape/entry['name']
        if digest(f)!=entry['sha256']:raise ValueError('wrong recorded dyadic coefficients')
        with np.load(f) as z:
            for i,tt,loc,B in zip(z['native'],z['interval'],z['local'],z['bernstein']):
                if B.shape!=(8,entry['K']+1,1,2) or B.shape[1]<1063:
                    raise ValueError('unexpected polynomial or cutoff')
                t0,t1=map(Fraction,tt)
                left,right=(t0+(t1-t0)*Fraction(v) for v in loc)
                if direct=='south-to-north':start,end,h0,h1=left,right,B[0],B[-1]
                else:start,end,h0,h1=right,left,B[-1],B[0]
                sig=signature(start,h0)
                if previous is None:start_data=sig
                elif previous!=sig: raise ValueError('interior trace jump')
                previous=signature(end,h1)
                if cur!=i:cub=Cubic(bank,int(i),fft);cur=i
                for e,a,b in cuts(nodes,left,right):
                    value,err,gr=packet_sample(B,left,right,a,b,nodes[e],nodes[e+1],cub,fft,x,weights)
                    if e not in cells:
                        cells[e]=[np.zeros_like(value),np.zeros(7),np.zeros(2),np.zeros(7)]
                    total=cells[e]
                    total[0]+=value; total[1]+=err; total[2]+=gr
                    total[3]+=np.max(abs(value),axis=1)
                steps+=1
    with np.load(ep) as z:
        a,b=map(Fraction,(SOUTH[1],NORTH[0]))
        if direct=='north-to-south':a,b=b,a
        if meta['first']==0 and start_data!=signature(a,z['initial']): raise ValueError('bad launch')
        if meta['end']==3930 and previous!=signature(b,z['terminal']):raise ValueError('bad terminal')
    ids=sorted(cells)
    center=np.stack([cells[e][0] for e in ids])
    radius=UP*np.stack([cells[e][1]+1e-10*cells[e][3] for e in ids])+TINY
    energy=UP*np.stack([cells[e][2] for e in ids])+TINY
    if not (np.all(np.isfinite(center)) and np.all(np.isfinite(radius)) and np.all(np.isfinite(energy))):
        raise ArithmeticError('nonfinite weak moment')
    out.mkdir(exist_ok=True,parents=True)
    f=out/('loads-%04d-%04d.npz'%(meta['first'],meta['end']))
    np.savez_compressed(f,indices=ids,center=center,radius=radius,energy=energy)
    summary=dict(direction=direct,first=meta['first'],end=meta['end'],firstTrace=start_data,
                 lastTrace=previous,steps=steps,output=digest(f),input=pin[0])
    f.with_suffix('.json').write_text(json.dumps(summary,sort_keys=True)+'\n')
    print('SIGNED_INTERIOR_LOW_PACKET',json.dumps(summary,sort_keys=True),flush=True)

ACTUAL_SHA = {
    'sn':'ee52d7660f37b4e9ed67c7f4e67053eec1bd25bcf267f1dcee58099734ae065a',
    'ns':'e685ed788521d7eed35fbba2684f9d5af9ed90dfc669248fdd3cb7af571fe189',
}


def coefficient_transfer(row, receipt, nv, wt):
    # The column-3/4/5 positive sums contain the same represented w*gn,
    # w*gan, w*rn from the verified packet. These products are subtracted
    # exactly as rationals. No lower bound on a mathematical residual norm
    # is inferred from its upper bound. All encoded products are normal.
    f=Fraction
    a,b=map(float,row[1:3]);w=f(row[3])
    gn,gan,rn=map(f,row[4:7])
    h,ht,ha,hta,haa=map(f,row[[11,13,15,16,17]])
    raw=[f(v) for v in receipt[3:6]]
    if not (w>f(1e-100) and min(h,ht,ha,hta,haa,gn,gan,rn)>f(1e-101)):
        raise ValueError('unverified normal positive products')
    rest=[v-w*u for v,u in zip(raw,(gn,gan,rn))]
    if min(rest)<0:raise ValueError('negative remainder of an original positive sum')
    def full(positive):
        g,ga,r=positive
        s=min(g/ha,ga/haa,r/hta)
        angular=r*ha/haa+max(f(0),ht-ha*hta/haa)*s
        # The sup of each degree <=7 Hilbert-valued field on a P7
        # step is at most 8 times its stored time RMS. Squaring
        # cancels the square root of the original represented width.
        return [64*v*v/w for v in (g,angular,r)]
    price=full(rest)
    coarse=full(raw)
    if any(q>ref for q,ref in zip(price,coarse)): raise ArithmeticError('bad literal decomposition')
    first=max(0,np.searchsorted(nv,a-2e-14,side='right')-1)
    last=min(len(nv)-2,np.searchsorted(nv,b+2e-14,side='left'))
    # For a step crossing a material node, give both intersecting elements
    # its complete L2 cost. No pointwise density is inferred from its integral.
    upper=UP*np.array(list(map(float,price)))+TINY
    for e in range(first,last+1):
        if max(a-2e-14,nv[e])<min(b+2e-14,nv[e+1]):wt[e]+=upper


def turn_port(nodes,t,p):
    e=bisect.bisect_right(nodes,t)-1
    a,b=nodes[e:e+2]; H=float(b-a)
    phi,_=original_shapes([float(2*(t-a)/(b-a)-1)],H)
    # The wave coefficients are in e_j=sqrt(2) cos(3j theta), whereas
    # one material test has value cos(3j theta). Convert once, including j=0.
    physical=p[:ORDER]*np.sqrt(MASS)
    loads=phi[0,:,None]*physical[None,:]
    radius=3e-13*np.max(abs(p[:ORDER]))+TINY
    trace_price=math.sqrt(float((t-a)*(b-t)/(b-a)))
    return e,loads,radius,UP*trace_price*np.linalg.norm(p[:ORDER])+TINY


def checked_packets(base,direction,new):
    found=[]
    for f in base.glob('*/*.json'):
        doc=json.loads(f.read_text())
        if doc.get('direction')!=direction:continue
        if digest(f.with_suffix('.npz'))!=doc['output']:raise ValueError('changed source package')
        found.append((doc,f.with_suffix('.npz')))
    found.sort(key=lambda pair:pair[0]['first'])
    if not found or found[0][0]['first']!=0 or found[-1][0]['end']!=3930:
        raise ValueError('missing full meridian')
    for (a,_),(b,_) in zip(found,found[1:]):
        if a['end']!=b['first'] or (new and a['lastTrace']!=b['firstTrace']):
            raise ValueError('disconnected signed polynomial chain')
    return found


def join(weights,bundles,verified,actual,checkpoints,out):
    nval,nodes=mesh_from(weights)
    state=(4119,7,ORDER,2)
    center=np.zeros(state); turns=np.zeros(state)
    rad=np.zeros((4119,7,2)); abs_sum=np.zeros_like(rad)
    energy=np.zeros((4119,2,2))
    coeff_sq=np.zeros((4119,3,2)); pad_sq=np.zeros_like(coeff_sq)
    turn_zero=np.zeros((4119,2)); report={}; full_traces={}
    for col,(short,dirn) in enumerate([('sn','south-to-north'),('ns','north-to-south')]):
        ck=checkpoints/short/'checkpoint.json';ep=ck.with_name('endpoints.npz')
        ckinfo=json.loads(ck.read_text())
        if digest(ep)!=ENDPOINT[dirn] or ckinfo['end']!=3930 or set(ckinfo['identity']['bank'].values())!=set(BANK_SHA):
            raise ValueError('changed terminal or bank')
        old=checked_packets(verified,dirn,False)
        new=checked_packets(bundles,dirn,True)
        if [(a['first'],a['end']) for a,_ in old]!=[(b['first'],b['end']) for b,_ in new]:
            raise ValueError('reference and signed packets differ')
        positive=actual/(short+'-physical-source.npz')
        if digest(positive)!=ACTUAL_SHA[short]:raise ValueError('wrong original actual transfer receipt')
        with np.load(positive) as z: times=z['times'];fees=z['fees']
        cursor=0
        for (od,op),(nd,npz) in zip(old,new):
            if nd['input']!=od['input'] or nd['steps']!=od['cells']:
                raise ValueError('wave identity differs across measurements')
            with np.load(npz) as z:
                k=z['indices'];q=z['center']
                center[k,:,:,col]+=q
                abs_sum[k,:,col]+=np.max(abs(q),axis=2)
                rad[k,:,col]+=z['radius']
                energy[k,:,col]+=z['energy']
            with np.load(op) as z:
                measured=z['rows'];end=cursor+len(measured)
                if not np.array_equal(measured[:,1:4],times[cursor:end]):raise ValueError('different P7 substeps')
                for row, fee in zip(measured,fees[cursor:end]):coefficient_transfer(row,fee,nval,coeff_sq[:,:,col])
                cursor=end
        if cursor!=len(times) or cursor!=len(fees):raise ValueError('incomplete positive comparison')
        with np.load(ep) as z:
            for name,side in [('initial',short[0]),('terminal',short[1])]:
                span=SOUTH if side=='s' else NORTH
                pos=Fraction(span[1 if side=='s' else 0])
                h,p=z[name][:,0,:].T
                full_traces[short+'_'+side]=np.stack((h,p),axis=1)
                e,port,pr,trace=turn_port(nodes,pos,p)
                turns[e,:,:,col]+=(-1 if side=='s' else 1)*port
                rad[e,:,col]+=pr
                turn_zero[e,col]+=trace
                if e!=bisect.bisect_right(nodes,Fraction(span[0]))-1 or e!=bisect.bisect_right(nodes,Fraction(span[1]))-1:
                    raise ValueError('one true-root bracket crosses an original material node')
                delta=UP*(span[1]-span[0]+5e-15)
                a=UP*np.linalg.norm(3*np.arange(len(h))*h)+TINY
                v=UP*np.linalg.norm(h)+TINY
                # Constant height on the remaining pad: no h_tau and no model
                # pressure is present in the original weak form -a(h,q).
                pad_sq[e,:,col]+=UP*delta*np.square([3*a,750*a,2000*v])+TINY
        H=np.diff(nval)
        zcost=np.sqrt(energy[:,0,col])+H*np.sqrt(energy[:,1,col])
        er=coeff_sq[:,:,col]+pad_sq[:,:,col]
        # The omitted two parts live on disjoint times. The P6 coefficient
        # error is stored separately from this bound on the full H1 transfer.
        report[short]=dict(packets=len(new),steps=sum(d['steps'] for d,_ in new),
            referenceResidualZeroDerivativeNorm=float(UP*np.linalg.norm(zcost)+TINY),
            twoPressurePointZeroDerivativeNorm=float(UP*np.linalg.norm(turn_zero[:,col])+TINY),
            trueCoefficientAndPadsH1Dual=float(UP*math.sqrt(er.sum())+TINY),
            maximumVolumeSignedMoment=float(np.max(abs(center[:,:,:,col]))),
            maximumTurnPressureMoment=float(np.max(abs(turns[:,:,:,col]))),
            physicalCoefficientSlotL2=(UP*np.sqrt(coeff_sq[:,:,col].sum(axis=0))+TINY).tolist(),
            rootPadSlotL2=(UP*np.sqrt(pad_sq[:,:,col].sum(axis=0))+TINY).tolist(),
            registeredInnerTrace=['south-','north+'],actualCutRHS='none in this negative-interval calculation')
    rad=UP*(rad+1e-12*abs_sum)+TINY
    if not all(np.isfinite(v).all() for v in [center,turns,rad,energy,coeff_sq,pad_sq,turn_zero]):
        raise ArithmeticError('nonfinite material comparison')
    out.mkdir(exist_ok=True,parents=True)
    dest=out/'two-negative-material-loads.npz'
    # Separate the near and remote true-graph errors before any subsequent
    # contraction. In particular the recorded inner-turn term is never an
    # original outer cap row. The direct field has no eta/kappa/xi slots.
    np.savez_compressed(dest,nodes=nval,negativeResidual=center,innerPressures=turns,
                        physicalCoefficientSquares=UP*coeff_sq+TINY,rootPadSquares=UP*pad_sq+TINY,
                        coefficientMomentRadius=rad,referenceDensitySquares=UP*energy+TINY,
                        zeroPressureNorm=UP*turn_zero+TINY,**full_traces)
    report['output']=digest(dest)
    report['scope']='Signed 709 reference weak loads, real R607 coefficient and both true root-pad errors; opposite full cap/traces and material borders remain separate.'
    (out/'two-negative-material-loads.json').write_text(json.dumps(report,sort_keys=True)+'\n')
    print('TWO_NEGATIVE_MATERIAL_LOADS',json.dumps(report,sort_keys=True),flush=True)


if __name__=='__main__':
    parser=argparse.ArgumentParser(description=__doc__)
    sub=parser.add_subparsers(dest='command',required=True)
    p=sub.add_parser('packet')
    for name in ('bank','tape','checkpoint','lib','weights','out'):p.add_argument(name,type=Path)
    j=sub.add_parser('join')
    for name in ('weights','bundles','verified','actual','checkpoints','out'):
        j.add_argument(name,type=Path)
    arg=vars(parser.parse_args()); command=arg.pop('command')
    (packet if command=='packet' else join)(*arg.values())
