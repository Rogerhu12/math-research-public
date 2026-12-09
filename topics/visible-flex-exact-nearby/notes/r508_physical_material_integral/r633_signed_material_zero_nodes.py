"""The original scalar seven moments and the derivative-Riesz representative on every physical element."""
import argparse
import bisect
import ctypes
import hashlib
import json
from fractions import Fraction as Q
from pathlib import Path

import numpy as np

from r607_south_physical_dtn import CollarBank,digest
from r623_adaptive_cap_wave import BANK_SHA
from r623_adaptive_reference_residual import Synthesis
from r623_native_reference_material_defects import (MASS,MODE,WEIGHTS,bank_slice,gauss,ld,leg,
                                                    momnorm,moments,native_coeff,only,packed_phi)
from r633_closed_material_flux_frames import frames

LD=np.longdouble
UP=LD('1.0000006')
TINY=LD('1e-90')
EPS=LD('3e-9')
ANGULAR=np.sqrt(LD(709))


def product(c,z):
    d,s,g,v=c
    return np.array((d*z[0]+s*z[1],s*z[0]+g*z[1],v*z[2]))


class Coefficients:
    def __init__(self,bank,fft,x):
        self.bank,self.fft,self.x=bank,fft,x
        self.index=-1

    def at(self,j,l,r):
        if self.index!=j:
            self.grid,self.amplitude=native_coeff(self.fft,self.bank,j)
            self.index=j
        start,end=map(Q,self.bank.rows[j][0][:2])
        t=ld((2*l-end-start)/(end-start))+ld(2*(r-l)/(end-start))*self.x
        v=np.stack((np.ones_like(t),t,t*t,t**3),axis=1).astype(float)
        return np.einsum('cpa,qp->cqa',self.grid,v,optimize=True),self.amplitude


def stress(fft,coeff,rad,ang,val):
    D,S,G,V=coeff
    g=moments(fft,-D*rad-S*ang,False)
    A=moments(fft,-S*rad-G*ang,True)
    v=moments(fft,-V*val,False)
    return g,v-MODE*A


def bound(z):
    return np.asarray(z*UP+TINY,dtype=float)


def prices():
    return dict(fieldRows=np.zeros((4119,7,355)),rieszRows=np.zeros((4119,7,355)),
                fieldSlotErrorSquared=np.zeros((4119,3)),rieszSlotErrorSquared=np.zeros((4119,3)),
                rieszNormCenter=np.zeros(4119),rieszNormRadius=np.zeros(4119),
                fittedDerivativeNormSquared=np.zeros((4119,355)),cellPanelCount=np.zeros(4119,dtype=int))


def measure_cell(i,data,mesh,bank,fft,native,gauss_data,out):
    # Only one material element is buffered, including when the negative wave
    # was read in reverse time. Reorder its *entire* positive/bridge/negative
    # collection before taking the primitive. No turning atom is inserted.
    data.sort(key=lambda z:z[0])
    a,b=mesh[i:i+2]
    if data[0][0]!=a or data[-1][1]!=b or any(x[1]!=y[0] for x,y in zip(data,data[1:])):
        raise ValueError(('uncovered material element',i))
    if len(data)>8192:raise ArithmeticError('unpriced number of extended additions')
    h=ld(b-a);x,w,anti=gauss_data
    p5=np.zeros((6,355),dtype=LD)
    summed=np.zeros(355,dtype=LD)
    highrow=np.zeros((7,355),dtype=LD)
    zrow=np.zeros_like(highrow)
    maxerr=np.zeros(3,dtype=LD)
    magnitude=np.zeros(3,dtype=LD)
    highfee=np.zeros(3,dtype=LD);zfee=highfee.copy()
    panels=[]
    for l,r,j,g,q,cost,amp in data:
        dx=ld(r-l);ph,dp,T=packed_phi(a,b,l,r,x)
        weight=w*dx
        highrow+=dp.T@(weight[:,None]*g)+ph.T@(weight[:,None]*q)
        phi=g-summed[None]-dx*(anti@q)
        p5+=(2*np.arange(6)+1)[:,None]*(T.T@((weight/h)[:,None]*phi))
        summed+=weight@q
        highfee+=dx*cost**2
        maxerr=np.maximum(maxerr,cost)
        magnitude=np.maximum(magnitude,amp)
        panels.append((l,r,j,phi))
    # cost already uses the moment inverse angular mass. The row norm of the
    # partial 12-node integral is <4 and all full weights are positive.
    # The six exact P5 projection multipliers have total 1+3+5+7+9+11=36.
    # Gaussian evaluation errors and extended sums also cover the fitted P5.
    scale=magnitude[0]+4*h*(1062*magnitude[1]+magnitude[2])
    pmax=np.sum(momnorm(p5))
    ephi=(maxerr[0]+4*h*(1062*maxerr[1]+maxerr[2])+LD('3e-12')*scale)*UP+TINY
    eder=(37*ephi+LD('3e-12')*(scale+pmax))*UP+TINY
    evalerr=(4*h*eder+LD('3e-12')*h*(scale+pmax))*UP+TINY
    primitive=np.zeros(355,dtype=LD)
    sq=np.zeros(355,dtype=LD)
    for l,r,j,phi in panels:
        dx=ld(r-l);ph,dp,T=packed_phi(a,b,l,r,x);weight=w*dx
        deriv=(phi-T@p5)/MASS
        value=primitive[None]+dx*(anti@deriv)
        primitive+=weight@deriv
        sq+=MASS*(weight@(deriv*deriv))
        coeff,amp=native.at(j,l,r)
        # Ordinary cosine coefficients. The sine of the physical angular
        # derivative is -3j times the same value coefficient.
        gf,qf=stress(fft,coeff,fft.grid(deriv.astype(float),0),fft.grid((-MODE*value).astype(float),1),
                      fft.grid(value.astype(float),0))
        zrow+=dp.T@(weight[:,None]*gf)+ph.T@(weight[:,None]*qf)
        ordinary=np.array([np.max(np.sum(abs(deriv),axis=1)),np.max(np.sum(abs(value)*MODE,axis=1)),
                           np.max(np.sum(abs(value),axis=1))])
        # The first term is the physical L2 operator acting on the rigorous
        # Riesz vector error. FFT and element arithmetic are charged separately
        # with the complete upper conversion from individual moments to L2.
        fee=product(amp,np.array([eder,1062*evalerr,evalerr]))+ANGULAR*EPS*product(amp,ordinary)
        zfee+=dx*(fee*UP+TINY)**2
    if np.sqrt(np.sum(primitive**2*MASS))>h*(4*eder+LD('1e-10')*(scale+pmax))+TINY:
        raise ArithmeticError(('Riesz endpoint identity failed',i))
    # Binary64 storage of a covector is charged componentwise to a separate
    # radius in the contraction reader. The per-slot arrays cover assembly
    # and Fourier quadrature errors *before* projection onto the seven shapes.
    out['fieldRows'][i]=highrow
    out['rieszRows'][i]=zrow
    out['fieldSlotErrorSquared'][i]=bound(highfee)
    out['rieszSlotErrorSquared'][i]=bound(zfee)
    out['rieszNormCenter'][i]=float(np.sqrt(np.sum(sq)))
    out['rieszNormRadius'][i]=float((np.sqrt(h)*eder+LD('2e-12')*np.sqrt(np.sum(sq)))*UP+TINY)
    out['fittedDerivativeNormSquared'][i]=bound(sq)
    out['cellPanelCount'][i]=len(data)


def process(direction,root,lib,out):
    if np.finfo(LD).nmant<63:raise ArithmeticError('80-bit accumulator required')
    with np.load(only(root/'mesh','installed-weights.npz',WEIGHTS)) as f:nodes=f['nodes']
    mesh=list(map(Q,nodes))
    if len(mesh)!=4120:raise ValueError('incorrect material node count')
    bank=CollarBank(root/'model',float(mesh[0]),float(mesh[-1]))
    if len(bank.files)!=24 or set(bank.files.values())!=set(BANK_SHA):raise ValueError('wrong signed reference array')
    fft=Synthesis(ctypes.CDLL(str(lib.resolve())),4096)
    gx=gauss();x,w,_=gx;native=Coefficients(bank,fft,x)
    arrays=prices();info={};prev=None;data=[]
    for left,right,components in frames(root,direction,info):
        lo=bisect.bisect_right(mesh,left);hi=bisect.bisect_left(mesh,right)
        points=[left]+mesh[lo:hi]+[right]
        pairs=list(zip(points,points[1:]))
        if direction=='ns':pairs.reverse()
        for L,R in pairs:
            e=bisect.bisect_right(mesh,L)-1
            if not 0<=e<4119 or not mesh[e]<=L<R<=mesh[e+1]:raise ValueError('unaligned material test')
            if prev!=e and data:
                measure_cell(prev,data,mesh,bank,fft,native,gx,arrays)
                if prev%400==0:print('CLOSED_FLUX_ELEMENT',direction,prev,flush=True)
                data=[]
            prev=e
            sub=list(bank_slice(bank,L,R))
            for j,l,r in sub:
                coeff,amp=native.at(j,l,r)
                grid=sum(c.sample(fft,l,r,x) for c in components)
                g,q=stress(fft,coeff,*grid)
                sup=sum(c.sup for c in components);arith=sum(c.error for c in components)
                mag=product(amp,sup)
                # Dyadic cubic and field synthesis, normalized physical moment
                # analysis, derivative indices and Gaussian abscissae. All 709
                # independent component allowances are present in this branch.
                cost=ANGULAR*(product(amp,arith)+EPS*mag)*UP+TINY
                data.append((l,r,j,g,q,cost,mag*UP+TINY))
    if data:measure_cell(prev,data,mesh,bank,fft,native,gx,arrays)
    if np.min(arrays['cellPanelCount'])<=0 or not all(np.isfinite(v).all() for v in arrays.values()):
        raise ValueError('incomplete native/full-wing computation')
    out.mkdir(exist_ok=True,parents=True)
    dest=out/(direction+'-closed-material-flux.npz')
    np.savez_compressed(dest,nodes=nodes,**arrays)
    n=arrays['rieszNormCenter'];rad=arrays['rieszNormRadius']
    records=[json.loads(line) for p in sorted((root/'rules').glob('*.jsonl')) for line in p.read_text().splitlines()]
    if not records:raise ValueError('missing actual pull receipts')
    summary=dict(direction=direction,memberSHA=digest(dest),panels=int(np.sum(arrays['cellPanelCount'])),
                 maximumPanels=int(np.max(arrays['cellPanelCount'])),fieldSlotError=np.sqrt(arrays['fieldSlotErrorSquared'].sum(axis=0)).tolist(),
                 rieszSlotError=np.sqrt(arrays['rieszSlotErrorSquared'].sum(axis=0)).tolist(),
                 derivativeNorm=[float(np.linalg.norm(np.maximum(0,n-rad))*(1-1e-10)),float(np.linalg.norm(n+rad)*(1+1e-10))],
                 maximumNodalMoment=float(np.max(abs(arrays['fieldRows'][:,:2]))),rules=records,
                 scope='Exact closed field on the complete signed cubic model, including the fixed-face bridges. Derivative seminorm on the zero-node P5-orthogonal complement, independent true coefficient comparison and polar map.',**info)
    (out/(direction+'-closed-material-flux.json')).write_text(json.dumps(summary,sort_keys=True)+'\n')
    print('CLOSED_MATERIAL_FLUX',json.dumps(summary,sort_keys=True),flush=True)


if __name__=='__main__':
    p=argparse.ArgumentParser()
    p.add_argument('direction',choices=('sn','ns'))
    for name in ('root','lib','out'):p.add_argument(name,type=Path)
    args=p.parse_args()
    process(**vars(args))
