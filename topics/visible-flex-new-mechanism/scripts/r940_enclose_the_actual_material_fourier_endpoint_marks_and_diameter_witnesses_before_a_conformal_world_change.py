"""A posteriori motion and pole bounds for a conformal change of the accepted 180-coordinate physical movie."""
from pathlib import Path
from fractions import Fraction
import json
import numpy as np
from flint import arb
import endpoint_conformal_proof as ep
from signed_directed_quaternion_support import quadratic
import joint_symplectic_world_on_the_180_coordinate_torus as sw

def aq(x):
    x=Fraction(x);return arb(x.numerator)/x.denominator

def hull(a,b):
    return arb((a+b)/2,(b-a)/2)

def norm(v):
    return sum((x*x for x in v),arb(0)).sqrt()

def coefficient_bounds(a):
    # Every exact time interpolation is a convex combination of adjacent rows.
    m=np.max(np.abs(a),axis=0)
    return [arb(sum(int(x)**2 for x in v)).sqrt() for v in m]

def amplitude(c,waves,absolute=False):
    k=np.tile((waves**2).sum(1),2)
    return sum(((c[i] if absolute else norm(c[i]))/int(h) for i,h in enumerate(k)),arb(0))/(4*arb.pi()**2)

def series(q,c,waves):
    x=np.array([arb(0)]*3,object)
    for i,(u,v) in enumerate(waves):
        phase=2*arb.pi()*(int(u)*arb(float(q[0]))+int(v)*arb(float(q[1])))
        d=4*arb.pi()**2*int(u*u+v*v)
        x+=(phase.cos()*c[i]+phase.sin()*c[i+len(waves)])/d
    return x

def mob(x,b):
    xx=x@x;w=1-2*(x@b)+(b@b)*xx
    if not w>0:raise ArithmeticError('enclosed pole at endpoint')
    return (x-xx*b)/w

class Ends:
    def __init__(self,W,ar,af,source):
        g=W.movie.g;self.orig=W.raw[5];origin=g['maps'];p=Path('previous')
        read=lambda n:json.loads((p/n).read_text())
        mix=sw.mix;prior=sw.prior
        if prior.KIND!='mix':raise ArithmeticError('different finite field representation')
        r=read(mix.OUT);old=read(sw.saved.OUT);pr=W.rec
        with np.load(p/sw.saved.PAR) as z:
            base=z['integer_fields'][int(z['selected'])].copy();bank=z['integer_fields'][[1,4]].copy();d0=int(z['denominator'])
        with np.load(p/mix.PAR) as z:
            wt=z['weights'].copy();dw=int(z['weight_denominator']);gain=Fraction(r['accepted_scales'][int(z['selected'])])
        with np.load(p/prior.PAR) as z:
            idx,gq=pr['choices'][pr['selected']];z1=z['fields'][idx].copy();d1=int(z['denominator'])
        with np.load(p/af.PAR) as z:
            idx,gp=ar['choices'][ar['selected']];z2=z['fields'][idx].copy();d2=int(z['denominator'])
        if d0!=mix.fields.CDEN or d1!=prior.DEN or d2!=af.DEN or source!=ar['source']:raise ArithmeticError('coefficient conventions')
        wmax=np.max(abs(wt),axis=0);cb=coefficient_bounds(base)
        for n in range(2):
            for j,t in enumerate(coefficient_bounds(bank[n])):cb[j]+=aq(gain)*int(wmax[n])*t/dw
        lim0=amplitude([v/d0 for v in cb],mix.fields.WAVES,True)
        lim1=amplitude([aq(gq)*a/d1+aq(gp)*b/d2 for a,b in zip(coefficient_bounds(z1),coefficient_bounds(z2))],prior.WAVES,True)
        self.U=(lim0+lim1).upper()
        raw=norm([arb(int(np.max(abs(W.movie.K[...,j]))))/ep.DEN for j in range(3)])
        pole=norm([arb(int(np.max(abs(origin['centers'][:,j]))))/int(origin['denominator']) for j in range(3)])
        if not raw*pole<1:raise ArithmeticError('raw world bounding box meets old pole')
        self.R=max(raw/(1-raw*pole),self.U).upper()
        self.D=arb(ar['ends'][ar['selected']]['D']).upper()
        self.base=ar['ends'][ar['selected']]
        labels=sorted({i for d in self.orig['signed'] for i in d['labels']})
        if not set(labels).issubset(g['locks'].labels):raise ArithmeticError('unprotected true marks')
        self.labels=labels;q=ep.points((25,29))[labels];self.z=[]
        self.scale=[hull(*map(arb,self.orig['physical_s0']))]
        self.scale.append(self.scale[0]*hull(*map(arb,self.orig['relative_scales'])))
        self.material=[]
        for e,k in enumerate((0,-1)):
            ca=base[k].astype(object)
            cg=[arb(int(v))/d0 for v in ca.flat];cc=np.array(cg,object).reshape(ca.shape)
            for n in range(2):
                for ij in np.ndindex(cc.shape):cc[ij]+=aq(gain)*int(wt[k,n])*int(bank[n][k][ij])/(dw*d0)
            cd=np.array([aq(gq)*int(a)/d1+aq(gp)*int(b)/d2 for a,b in zip(z1[k].flat,z2[k].flat)],object).reshape(z1[k].shape)
            if np.max(abs(np.array(cc,float)-W.old(float(e))))>2e-13:raise ArithmeticError('old real Fourier mixture endpoint')
            if np.max(abs(np.array(cd,float)-W.field(float(e))))>2e-13:raise ArithmeticError('actual combined next endpoint')
            self.material.append((cc,cd))
            chart=g['chart'];C=g['c'];mats=[y[k] for y in chart['layers']]+[C['chart'][g['ix']][k]]
            den=[int(chart['denominator'])]*len(chart['layers'])+[int(C['chart_denominator'])]
            basepole=np.array([arb(int(v))/int(origin['denominator']) for v in origin['centers'][k]],object)
            coords=[]
            for a in q:
                raw=ep.transformed(ep.mapped_endpoint(W.movie.K[k],a,mats,den,g['f']['registered_shift'][k]),basepole)
                coords.append(self.scale[e]*np.array(raw,object)+series(a,cc,mix.fields.WAVES)+series(a,cd,prior.WAVES))
            self.z.append(np.array(coords,object))
        self.chord=[self.scale[-1]*np.array(ep.transformed(ep.at(W.movie.K[-1],x,ep.DEN),basepole),object) for x in self.orig['terminal_chord_labels']]
        cc,cd=self.material[-1];self.terminalU=amplitude(cc,mix.fields.WAVES)+amplitude(cd,prior.WAVES)

    def price(self,tick,den):
        beta=np.array([arb(int(x))/den for x in tick[:3]],object);s=1+arb(int(tick[3]))/den
        b=beta/(1+self.scale[-1])
        if not (s>0 and norm(beta)*self.R<1):return dict(valid=False)
        final=np.array([s*mob(y,b) for y in self.z[-1]],object)
        marks=[]
        for v,sgn in zip(self.orig['signed'],(1,-1)):
            i=[self.labels.index(j) for j in v['labels']]
            A,B,T=quadratic(self.z[0][i].tolist(),final[i].tolist(),dict(sign=sgn,weights=v['weights'],labels=list(range(len(i)))))
            dis=A+B-2*T;marks.append((dis.sqrt()/self.D).lower() if dis>0 else arb(0))
        c,d=self.chord;v=self.terminalU;bb=b@b
        highs=[(1-2*(x@b)+bb*(x@x)+2*v*(norm(b)+bb*norm(x))+bb*v*v).upper() for x in (c,d)]
        lower=(s*(norm(c-d)-2*v)/(highs[0]*highs[1]).sqrt()-self.D)/2
        if np.all(tick==0):
            marks=[max(z,arb(a).lower()) for z,a in zip(marks,self.base['signed'])]
            lower=max(lower,arb(self.base['image']).lower())
        return dict(valid=bool(min(marks)>arb(3)/10 and lower>0),signed=list(map(str,marks)),image=str(lower.lower()),D=str(self.D))
