"""Read the same two closed physical fields in physical order on every reference slab."""
import hashlib
import json
from fractions import Fraction as Q

import numpy as np

from r607_negative_wave_reference_residual import bernstein
from r623_native_reference_material_defects import ld,only
from r633_coalesced_negative_waves import POSITIVE,groups,shared
from r633_conforming_negative_waves import LD,ROUND,TINY,padded
from r633_joined_positive_turn_forms import polynomial
from r633_physical_turn_jet_choices import ROOT
from r633_turn_collar_negative_forms import LABEL,SHA,TARGETS,targets

HEAD=1063             # 354+708, inclusive
WIDTH=Q(LABEL)
UP=LD('1.0000003')


class Frame:
    def __init__(self,a,b,y,er,p=None,ep=None,limit=HEAD):
        if b<=a:raise ValueError('zero physical time step')
        self.a,self.b=a,b
        h=ld(b-a)
        v=np.asarray(y[:,:limit],dtype=LD)
        e=np.asarray(er[:,:limit],dtype=LD)
        if p is None:
            d=7*np.diff(v,axis=0)/h
            ed=(7/h)*(e[:-1]+e[1:])+LD('1e-15')*abs(d)+TINY
        else:
            d=np.asarray(p[:,:limit],dtype=LD)
            ed=np.asarray(ep[:,:limit],dtype=LD)
        fr=3*np.arange(v.shape[-1],dtype=LD)
        basis=np.full(len(fr),LD('1.414213562373096'));basis[0]=1
        ab=np.max(abs(v),axis=0);ad=np.max(abs(d),axis=0)
        ev=np.max(e,axis=0);et=np.max(ed,axis=0)
        self.sup=(np.array([ad@basis,(fr*ab)@basis,ab@basis])*UP+TINY)
        self.error=(np.array([et@basis,(fr*ev)@basis,ev@basis])+LD('3e-11')*self.sup)*UP+TINY
        self.v=(v*basis).astype(float);self.d=(d*basis).astype(float)
        # The chosen decimal exceeds sqrt(2) by less than 1e-15. The synthesis,
        # Gauss points, conversion and evaluation allowances above include this.
        self.fr=np.asarray(fr,dtype=float)

    def sample(self,fft,l,r,x):
        t=np.asarray(ld((l-self.a)/(self.b-self.a))+ld((r-l)/(self.b-self.a))*x,dtype=float)
        y=bernstein(7,t)@self.v
        p=bernstein(6,t)@self.d
        return np.stack((fft.grid(p,0),fft.grid(-self.fr*y,1),fft.grid(y,0)))


def negative(base,direction,info,limit=HEAD):
    inc=direction=='sn';idx=int(not inc)
    certificate=json.loads(only(base/'cert',direction+'-coalesced-negative.json').read_text())
    if certificate['endJetSHA']!=SHA[idx]:raise ValueError('wrong original closed field')
    pins=json.loads((base/'pins.json').read_text())[direction]
    work=base/'negative-cache';work.mkdir(exist_ok=True)
    token=hashlib.sha256();last=None;count=0

    def frame(g):
        token.update(str(g.c0).encode()+b'|'+str(g.c1).encode()+b'|')
        token.update(np.asarray(g.b,dtype='<f8').tobytes())
        h=g.b[:,:limit].astype(LD)+g.db[:,:limit]
        e=g.dr[:,:limit]+ROUND*(abs(g.b[:,:limit])+abs(g.db[:,:limit]))+TINY
        if not inc:h,e=h[::-1],e[::-1]
        return Frame(min(g.c0,g.c1),max(g.c0,g.c1),h,e,limit=limit)

    for nxt in groups(pins,work,inc):
        if last is not None:
            shared(last,nxt,token)
            yield frame(last)
            count+=1
        last=nxt
    if last is None:raise ValueError('missing negative wave')
    yield frame(last)
    count+=1
    if count!=certificate['groups'] or token.hexdigest()!=certificate['routeSHA']:
        raise ValueError('changed shared binary jets or coalescence')
    info['originalGroups']=count;info['routeSHA']=token.hexdigest()


def wing(base,side,col,limit=HEAD):
    si=int(side=='north');at=0 if si else -1
    with np.load(only(base/'positive',side+'-quintic-wing-node-jets.npz',POSITIVE[side])) as f:
        t=list(map(Q,f['nodes']));jets=f['physicalJets'].copy()
    with np.load(only(base/'trial',side+'-physical-turn-targets.npz',TARGETS[side])) as f:
        p=f['positiveFaceJets'];bp,bn=Q(float(f['edges'][1])),Q(float(f['edges'][0]))
    if t[at]!=bp or np.any(jets[at,1:]) or not np.array_equal(p[0],jets[at,0]):
        raise ValueError('wrong literal positive turning data')
    if jets.ndim!=4 or jets.shape[1]!=3 or jets.shape[-1]!=2:raise ValueError('wrong Fourier or high field axis')
    jets[at]=p
    frames=[]
    for j,(a,b) in enumerate(zip(t,t[1:])):
        n=jets.shape[2] if limit is None else limit
        y,e=polynomial(jets[j:j+2,:,:limit,:],a,b,n)
        frames.append(Frame(a,b,y[:,col],e[:,col],limit=limit))
    extra=[]
    for one,edge in [(0,bn),(1,bp)]:
        y,e,_,height,u,v=targets(side,base,WIDTH,one)
        sign=(1 if side=='south' else -1)*(-1 if one else 1)
        if sign<0:y,e=y[::-1],e[::-1]
        f=Frame(min(edge,edge+sign*WIDTH),max(edge,edge+sign*WIDTH),y[:,col],e[:,col],limit=limit)
        extra.append(f)
    a,b=sorted((bp,bn))
    if (side=='south' and bp>bn) or (side=='north' and bn>bp):
        raise ValueError('overlapping positive and negative fixed faces')
    bridge=None
    if a<b:
        lo,hi=map(Q,ROOT[side]);mid=(lo+hi)/2
        dist=ld((hi-lo)/2)+LD('1e-25')
        start=ld(a-mid);h=ld(b-a)
        hv=height[col].astype(LD);d=u[col].astype(LD);acc=v[col].astype(LD)
        # Independent derivative controls avoid dividing the root-bracket radius
        # by the gap between the two fixed faces.
        y=[];e=[];p=[];ep=[]
        for j in range(8):
            j0=start+j*h/7
            j1=start*start/2+start*h*j/7+h*h*j*(j-1)/84
            y.append(hv+j0*d+j1*acc)
            e.append(dist*(abs(d)+(abs(start)+h+dist)*abs(acc))+LD('1e-15')*(abs(hv)+abs(j0*d)+abs(j1*acc))+TINY)
        for j in range(7):
            j0=start+h*j/6
            p.append(d+j0*acc);ep.append(dist*abs(acc)+LD('1e-15')*(abs(d)+abs(j0*acc))+TINY)
        bridge=Frame(a,b,np.array(y),np.array(e),np.array(p),np.array(ep),limit=limit)
    return frames,extra,bridge


def frames(base,direction,info,limit=HEAD):
    """Pass limit=None for all physical coefficients of each adaptive field."""
    inc=direction=='sn';col=int(not inc)
    pos={};extras=[];bridges={}
    for side in ('south','north'):
        pos[side],local,bridges[side]=wing(base,side,col,limit)
        extras.extend(local)
    order=('south','north') if inc else ('north','south')
    def part(side):
        items=pos[side]+([bridges[side]] if bridges[side] is not None else [])
        items.sort(key=lambda x:x.a,reverse=not inc)
        yield from items
    def regions():
        yield from part(order[0])
        yield from negative(base,direction,info,limit)
        yield from part(order[1])
    last=None
    for f in regions():
        if last is not None and (f.a if inc else f.b)!=last:
            raise ValueError(('gap between physical frames',str(last),str(f.a),str(f.b)))
        last=f.b if inc else f.a
        cuts=sorted({f.a,f.b,*[z for e in extras for z in (e.a,e.b) if f.a<z<f.b]})
        pieces=list(zip(cuts,cuts[1:]))
        for a,b in (pieces if inc else pieces[::-1]):
            yield a,b,[f]+[e for e in extras if e.a<=a and b<=e.b]
