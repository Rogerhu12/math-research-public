"""Coalesce short original P7 cells before selecting shared low-energy nodal jets."""
import argparse
import hashlib
import json
import math
from fractions import Fraction as Q
from pathlib import Path

import numpy as np

from r623_native_reference_material_defects import only,WEIGHTS
from r633_conforming_negative_waves import Cell,JETS,LD,ROUND,TINY,UP,bins,pad_options,padded,tolong

FLOOR=Q(1,1000000)


def inversion():
    a=[[Q(math.comb(7,k))*Q(i,7)**k*(1-Q(i,7))**(7-k) for k in range(8)]+
       [Q(int(i==k)) for k in range(8)] for i in range(8)]
    for k in range(8):
        pick=next(i for i in range(k,8) if a[i][k])
        a[k],a[pick]=a[pick],a[k]
        d=a[k][k];a[k]=[v/d for v in a[k]]
        for i in range(8):
            if i!=k:
                d=a[i][k];a[i]=[v-d*w for v,w in zip(a[i],a[k])]
    return [[float(q) for q in row[8:]] for row in a]


INV=inversion()


def design_value(row,u):
    # Fixed binary64 operations for choosing a polynomial. Its actual action
    # is checked against every original dyadic polynomial after this choice.
    v=row.b.copy()
    t=float(u)
    for _ in range(7):v=(1.-t)*v[:-1]+t*v[1:]
    return v[0]


class Group(Cell):
    def __init__(self,cells):
        self.cells=cells
        first,last=cells[0],cells[-1]
        self.c0,self.c1=first.c0,last.c1
        self.width=abs(self.c1-self.c0);self.h=tolong(self.width)
        self.band=first.band;self.pad=None
        if self.width<FLOOR:raise ValueError('unabsorbed short cell')
        n=max(c.b.shape[-1] for c in cells)
        if len(cells)==1:
            self.b=first.b.copy()
        else:
            edges=[Q(0)]
            for c in cells:edges.append(edges[-1]+c.width/self.width)
            if edges[-1]!=1:raise ValueError('disconnected original packet')
            samples=[];i=0
            for k in range(8):
                t=Q(k,7)
                while edges[i+1]<t:i+=1
                v=design_value(cells[i],(t-edges[i])/(edges[i+1]-edges[i]))
                samples.append(padded(v,n))
            self.b=np.array([sum(w*v for w,v in zip(row,samples)) for row in INV])
            self.b[0]=padded(first.b[0],n);self.b[-1]=padded(last.b[-1],n)
        self.db=np.zeros_like(self.b,dtype=LD);self.dr=self.db.copy()

    def design_jets(self,right):
        y=self.b[-3:][::-1] if right else self.b[:3]
        h=float(self.width)
        return ((-7. if right else 7.)*(y[1]-y[0])/h,
                (42.*((y[2]-2.*y[1])+y[0]))/(h*h))


def metric(h,k,right):
    # Local H1 Gram of a one-sided slope and second-derivative correction.
    # The two signed mixed coefficients use increasing travel coordinate.
    f=1.+(3.*k)**2
    dd=(20./143.)*h+(16./3003.)*(h**3)*f
    da=(h*h/156.+(h**4/3432.)*f)*(-1. if right else 1.)
    aa=h**3/2574.+h**5/60060.*f
    return dd,da,aa


def shared(left,right,digest):
    if left.c1!=right.c0:raise ValueError('noncontiguous merged grid')
    n=max(left.b.shape[-1],right.b.shape[-1])
    left.grow(n);right.grow(n)
    if not np.array_equal(left.b[-1],right.b[0]):raise ValueError('lost endpoint height')
    j=np.arange(n,dtype=float)
    ld,la=left.design_jets(True);rd,ra=right.design_jets(False)
    l0,l1,l2=metric(float(left.width),j,True);r0,r1,r2=metric(float(right.width),j,False)
    d,b,a=l0+r0,l1+r1,l2+r2
    det=d*a-b*b
    if np.any(det<.02*d*a):raise ValueError('unresolved local metric centers')
    dd,da=rd-ld,ra-la
    v=r0*dd+r1*da;w=r1*dd+r2*da
    target=(ld+(a*v-b*w)/det,la+(d*w-b*v)/det)
    for q in target:digest.update(np.asarray(q,dtype='<f8').tobytes())
    for g,end in ((left,True),(right,False)):
        d0,a0,de,ae=g.endpoint(end)
        dv=target[0].astype(LD)-d0;av=target[1].astype(LD)-a0
        g.prescribe(end,dv,av,de+ROUND*(abs(target[0])+abs(d0)),ae+ROUND*(abs(target[1])+abs(a0)))


def split(y,t):
    u=tolong(t);v=tolong(1-t)
    level=y.copy();lo=[level[0]];hi=[level[-1]]
    for _ in range(len(y)-1):
        level=v*level[:-1]+u*level[1:];lo.append(level[0]);hi.append(level[-1])
    return np.asarray(lo),np.asarray(hi[::-1])


def restrict(y,a,b):
    if a!=0:y=split(y,a)[1]
    if b!=1:y=split(y,(b-a)/(1-a))[0]
    return y


def baseline_error(g):
    if len(g.cells)==1:return np.zeros(3,dtype=LD)
    n=g.b.shape[-1];k=3*np.arange(n,dtype=LD)
    y=g.b.astype(LD);dy=np.diff(y,axis=0)*(7/g.h)
    ye=LD('1e-15')*np.max(abs(y),axis=0)+TINY
    de=LD('1e-15')*np.max(abs(dy),axis=0)+ye*14/g.h
    cost=np.zeros(3,dtype=LD);start=Q(0)
    for old in g.cells:
        stop=start+old.width/g.width;x=padded(old.b,n).astype(LD)
        v=abs(restrict(y,start,stop)-x)+ye+ROUND*abs(x)+TINY
        dx=np.diff(x,axis=0)*(7/old.h)
        # Differentiate the merged polynomial on its own scale before
        # restriction. No division of a rounded merged value by a tiny step.
        p=abs(restrict(dy,start,stop)-dx)+de+ROUND*(abs(x[:-1])+abs(x[1:]))*14/old.h+TINY
        cost+=old.h*np.array([np.sum(v*v)/8,np.sum((v*k)**2)/8,np.sum(p*p)/7])*UP
        start=stop
    if start!=1:raise ValueError('incomplete merged-cell comparison')
    return cost*UP+TINY


def groups(pins,work,forward):
    pending=[];width=Q(0);last=None;prior=None;extent=0
    for rec in pins:
        for c in bins(rec,work,forward,extent):
            if prior is not None:
                n=max(len(prior[1]),c.b.shape[1])
                if prior[0]!=c.c0 or not np.array_equal(padded(prior[1],n),padded(c.b[0],n)):
                    raise ValueError('changed original physical trace inside merge')
            prior=c.c1,c.b[-1].copy()
            pending.append(c);width+=c.width
            if width>=FLOOR:
                if last is not None:yield Group(last)
                last=pending;pending=[];width=Q(0)
        extent=int(rec[0].split('-')[4])
        print('ABSORBED_NATIVE_PREFIX',extent,flush=True)
    if extent!=3930 or last is None:raise ValueError('incomplete original negative interval')
    yield Group(last+pending)


SIGMA=(0.,.0009,.005)


def weighted_peaks(g):
    b=g.b.astype(LD)+g.db
    er=g.dr+ROUND*(abs(g.b)+abs(g.db))+TINY
    d=np.diff(b,axis=0)
    em=er[:-1]+er[1:]+ROUND*(abs(b[:-1])+abs(b[1:]))+TINY
    sec=np.diff(d,axis=0)
    err2=em[:-1]+em[1:]+ROUND*(abs(d[:-1])+abs(d[1:]))+TINY
    m0=np.max(abs(b)+er,axis=0)
    m1=np.max(abs(d)+em,axis=0)*7/g.h
    m2=np.max(abs(sec)+err2,axis=0)*42/g.h**2
    freq=3*np.arange(len(m0),dtype=LD)
    mass=np.full(len(freq),LD('1.414213562373096'));mass[0]=1
    result=[]
    for s in SIGMA:
        q=mass*np.cosh(freq*LD(s))*UP
        result.append([np.sum(z*q) for z in (m0,m0*freq,m0*freq**2,m1,m1*freq,m2)])
    return np.asarray(result)*UP+TINY


def physical(peak,t0,t1):
    # |d log w/dtau|<1.003 at R607. The certified actual turning
    # scales exceed .995 and 1.58. Retain either valid clock lower bound.
    nearS=max(abs(t0-4.6714182148455),abs(t1-4.6714182148455))+1e-10
    nearN=max(abs(t0-6.230920331078),abs(t1-6.230920331078))+1e-10
    w=max(.994*math.exp(-1.003*nearS),1.579*math.exp(-1.003*nearN))/float(UP)
    h,th,th2,dt,mixed,dt2=np.asarray(peak).T
    return np.stack((h,dt/w,th/w,(dt2+1.003*dt)/w**2,(mixed+1.003*th)/w**2,
        (th2+1.003*dt)/w**2,dt/w**2,th/w**2),axis=-1)*UP


def put(profile,nodes,t0,t1,values):
    a,b=sorted((float(t0),float(t1)))
    i=max(0,int(np.searchsorted(nodes,np.nextafter(a,-np.inf)))-1)
    j=min(len(nodes)-1,int(np.searchsorted(nodes,np.nextafter(b,np.inf),'right')))
    profile[i:j]=np.maximum(profile[i:j],values)


def run(side,pins,work,out,mesh):
    work.mkdir(exist_ok=True,parents=True);out.mkdir(exist_ok=True,parents=True)
    if np.finfo(LD).nmant<63:raise ArithmeticError('extended precision required')
    ps=json.loads(pins.read_text())[side]
    forward=side=='sn';digest=hashlib.sha256()
    old=None;count=raw=multi=0;smallest=None
    base=np.zeros(3,dtype=LD);join=base.copy();total=base.copy();maxima=np.zeros(6,dtype=LD)
    with np.load(only(mesh,'installed-weights.npz',WEIGHTS)) as f:nodes=f['nodes']
    profile=np.zeros((len(nodes)-1,3,8))
    pad=[];pad_peaks=[];endjets={};largest=[(0.,None) for _ in range(3)]
    def add(g):
        nonlocal count,raw,smallest,multi,base,join,total,maxima
        digest.update(str(g.c0).encode()+b'|'+str(g.c1).encode()+b'|')
        digest.update(np.asarray(g.b,dtype='<f8').tobytes())
        be=baseline_error(g);se,m=g.price()
        put(profile,nodes,g.c0,g.c1,physical(weighted_peaks(g),float(g.c0),float(g.c1)))
        ce=(np.sqrt(be)+np.sqrt(se))**2*UP
        base+=be;join+=se;total+=ce;maxima=np.maximum(maxima,m)
        for j,z in enumerate((np.sum(be),np.sum(se),m[-1])):
            if z>largest[j][0]:largest[j]=(float(z),[str(g.c0),str(g.c1),len(g.cells)])
        count+=1;multi+=len(g.cells)>1;raw+=len(g.cells)
        local=min(c.width for c in g.cells)
        smallest=local if smallest is None else min(local,smallest)

    def end(g,right):
        g.empty_pad(right)
        pad.append(pad_options(g))
        right0,v,a=g.pad
        f=3*np.arange(len(v),dtype=LD)
        vals=[]
        for s in SIGMA:
            u=np.cosh(f*s)*UP;g.pad=right0,v*u,a*u
            vals.append(pad_options(g))
        g.pad=right0,v,a
        pad_peaks.append((float(g.c1 if right else g.c0),vals))
        sign=1 if forward else -1
        d,a=g.design_jets(right)
        key=('north' if forward else 'south') if right else ('south' if forward else 'north')
        endjets[key+'Node']=float(g.c1 if right else g.c0)
        endjets[key+'Height']=g.b[-1 if right else 0].copy()
        endjets[key+'Slope']=sign*d
        endjets[key+'Second']=a
    for g in groups(ps,work,forward):
        if old is None:end(g,False)
        else:
            shared(old,g,digest);add(old)
        old=g
    end(old,True);add(old)
    if np.any(~np.isfinite(profile)):raise ValueError('nonfinite angular norm')
    if raw!={'sn':13291,'ns':18334}[side]:raise ValueError('wrong original accepted-step count')
    union=np.sqrt(np.sum(total)*UP)*UP
    options={}
    for eps in pad[0]:
        dh=math.sqrt(sum(x[eps]['energySquared'] for x in pad))*float(UP)
        options[eps]=dict(padH1=dh,totalH1=float((union+dh)*UP),
            fullJets=[float((v+max(x[eps]['strong'][i] for x in pad))*UP) for i,v in enumerate(maxima)])
    full={}
    for eps in pad[0]:
        q=profile.copy()
        for t,vals in pad_peaks:
            w=vals[0][eps]['width']+8e-12
            pd=physical([v[eps]['strong'] for v in vals],t-w,t+w)
            # Triangle against the internal repair only on elements touching
            # the actual endpoint ramp; retain complete strip and real slots.
            pp=np.zeros_like(q);put(pp,nodes,t-w,t+w,pd);q+=pp
        full[eps]=np.nextafter(q*np.float64(UP),np.inf)
    ep=out/(side+'-coalesced-end-jets.npz')
    np.savez_compressed(ep,nodes=nodes,sigma=SIGMA,unflattened=profile,
                        **{'full'+k:v for k,v in full.items()},**endjets)
    s=dict(side=side,oldCells=raw,groups=count,multiGroups=multi,smallestOldCell=str(smallest),
        leastWidth=str(FLOOR),baselineH1=float(np.sqrt(np.sum(base)*UP)),
        commonJetH1=float(np.sqrt(np.sum(join)*UP)),wholeInternalH1=float(union),
        h1Slots=list(map(float,np.sqrt(total*UP))),jets=dict(zip(JETS,map(float,maxima))),
        largest=largest,flatPad=options,physicalRealAtMicro=full['1e-6'][:,0].max(axis=0).tolist(),
        negativeStripAtMicro=full['1e-6'][:,1].max(axis=0).tolist(),routeSHA=digest.hexdigest(),
        endJetSHA=hashlib.sha256(ep.read_bytes()).hexdigest())
    p=out/(side+'-coalesced-negative.json')
    p.write_text(json.dumps(s,sort_keys=True,allow_nan=False)+'\n')
    print('COALESCED_NEGATIVE_WAVE',json.dumps(s,sort_keys=True),hashlib.sha256(p.read_bytes()).hexdigest(),flush=True)


POSITIVE={
    'south':'f40198b4f5834da4bddcfd2cc7aec9d858b7f6dee473b807e73272fbf31ecc3f',
    'north':'9efd4044da5c9eed7b2271212efd43be0d0d24ac413a303ef31e7d637c2bd6b0'}
OPTIONS=('1e-4','1e-6','1e-8','1e-10','1e-12','1e-14')
SLOTS=('height','tau/w','theta/w','tautau Hessian','tautheta Hessian','thetatheta Hessian','tau/w2','theta/w2')


def check_height(a,b):
    width=max(len(a),len(b))
    if not np.array_equal(padded(a,width),padded(b,width)):
        raise ValueError('mismatch in physical positive/negative Fourier trace')


def positive_frames(base,nodes,ends):
    from r633_quintic_positive_extensions import controls
    frames=np.zeros((len(nodes)-1,len(SIGMA),8,2))
    for side,wanted in POSITIVE.items():
        with np.load(only(base,side+'-quintic-wing-node-jets.npz',wanted)) as f:
            tau=f['nodes']
            modal=f['modes']
            values=f['physicalJets']
        if not np.array_equal(modal,np.arange(len(modal))) or values.shape!=(209,3,len(modal),2):
            raise ValueError('invalid quintic wave')
        cut,face=(0,-1) if side=='south' else (-1,0)
        if np.any(values[cut]) or np.any(values[face,1:]):
            raise ValueError('nonzero outer jet or turning derivatives')
        freq=(3*modal)[:,None].astype(LD)
        scale=np.full_like(freq,LD('1.414213562373096'))
        scale[0]=1
        weights=[scale*np.cosh(freq*LD(sigma))*UP for sigma in SIGMA]
        turn=values[face,0].astype(LD)
        for k,end in enumerate(ends):
            check_height(turn[:,k],end[side+'Height'])
            t0=float(tau[face])
            t1=float(end[side+'Node'])
            if abs(t1-t0)>8e-12:
                raise ValueError('extent of original turning pad')
            mag=abs(turn[:,k:k+1])
            peaks=np.array([[np.sum(q*mag),np.sum(q*mag*freq),np.sum(q*mag*freq**2),0,0,0]
                            for q in weights],dtype=LD)*UP
            put(frames[:,:,:,k],nodes,t0,t1,physical(peaks,t0,t1))
        zero=np.zeros_like(values[0],dtype=LD)
        for i in range(len(tau)-1):
            t0,t1=tau[i:i+2]
            h=LD(t1)-LD(t0)
            b,er=controls(values[i].astype(LD),values[i+1].astype(LD),zero,zero,h)
            dz=np.diff(b,axis=0)
            de=er[1:]+er[:-1]+ROUND*(abs(b[1:])+abs(b[:-1]))+TINY
            m0=np.max(abs(b)+er,axis=0)
            m1=np.max(abs(dz)+de,axis=0)*(5/h)
            m2=np.max(abs(np.diff(dz,axis=0))+de[1:]+de[:-1]+ROUND*(abs(dz[1:])+abs(dz[:-1])),axis=0)*(20/h**2)
            peaks=np.asarray([[np.sum(q*z,axis=0) for z in (m0,m0*freq,m0*freq**2,m1,m1*freq,m2)]
                              for q in weights])*UP
            for k in range(2):
                put(frames[:,:,:,k],nodes,t0,t1,physical(peaks[:,:,k],t0,t1))
    return frames


def join(base,out):
    records=[json.loads(only(base,side+'-coalesced-negative.json').read_text()) for side in ('sn','ns')]
    ends=[]
    native=[]
    nodes=None
    for side,row in zip(('sn','ns'),records):
        with np.load(only(base,side+'-coalesced-end-jets.npz',row['endJetSHA'])) as f:
            if nodes is None:
                nodes=f['nodes']
            if not np.array_equal(f['nodes'],nodes) or not np.array_equal(f['sigma'],SIGMA):
                raise ValueError('incompatible grids')
            ends.append({key:f[key] for key in f.files if key.startswith(('south','north'))})
            native.append({k:f['full'+k] for k in OPTIONS})
    if len(nodes)!=4120:
        raise ValueError('wrong material grid')
    caps=positive_frames(base,nodes,ends)
    out.mkdir(exist_ok=True,parents=True)
    arrays={}
    result={}
    for key in OPTIONS:
        total=np.maximum(caps,np.stack([data[key] for data in native],axis=-1))
        total=np.nextafter(total*np.float64(UP),np.inf)
        if not np.isfinite(total).all():
            raise ArithmeticError('unbounded material price')
        arrays['physical'+key]=total
        joint=np.sqrt(np.sum(total**2,axis=-1))*float(UP)
        # The amplitude condition is conditional on a NEW reduced source
        # calculation. These are standalone unit-field operator envelopes.
        result[key]=dict(byDirection=total.max(axis=0).tolist(),byUnitPair=joint.max(axis=0).tolist(),
                         unitPairPerStrip=joint.max(axis=(0,2)).tolist(),
                         negativeH1Change=[r['flatPad'][key]['totalH1'] for r in records])
    npz=out/'closed-wave-physical-jet-bounds.npz'
    np.savez_compressed(npz,nodes=nodes,sigma=SIGMA,slots=SLOTS,columns=['forward','reverse'],**arrays)
    rules=[json.loads(line) for p in sorted(base.rglob('*.rules.jsonl'))
           for line in p.read_text().splitlines() if line]
    answer=dict(rules=rules,negative=records,positiveSHA=POSITIVE,endpointHeightsEqual=True,
                whole=result,physicalSHA=hashlib.sha256(npz.read_bytes()).hexdigest())
    path=out/'closed-wave-physical-bounds.json'
    path.write_text(json.dumps(answer,sort_keys=True,allow_nan=False)+'\n')
    print('WHOLE_C2_FIELDS',json.dumps(answer,sort_keys=True),hashlib.sha256(path.read_bytes()).hexdigest(),flush=True)


if __name__=='__main__':
    ap=argparse.ArgumentParser()
    sub=ap.add_subparsers(dest='op',required=True)
    w=sub.add_parser('wave')
    w.add_argument('side',choices=('sn','ns'))
    for k in ('pins','work','out','mesh'):
        w.add_argument(k,type=Path)
    j=sub.add_parser('join')
    for k in ('base','out'):
        j.add_argument(k,type=Path)
    kw=vars(ap.parse_args())
    operation=kw.pop('op')
    (run if operation=='wave' else join)(**kw)
