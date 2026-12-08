"""Enclose complete physical weak residuals of one archived adaptive P7 packet."""
import argparse
import ctypes
import hashlib
import json
import math
from fractions import Fraction
from pathlib import Path

import numpy as np

from r607_negative_wave_reference_residual import bernstein, gauss, power_bernstein
from r607_negative_wave_trials import NORTH, SOUTH
from r607_south_physical_dtn import CollarBank, digest
from r623_adaptive_cap_wave import BANK_SHA

ENDPOINT = {
    "south-to-north": "2b6fb61cb17d592cc0b36c8c91004f53b8ae9cc9022c8a152a7aa23123a8e46d",
    "north-to-south": "be50f63f7960b9ee43b1cebfca7bf9b00b450d081dcc51d7f4a43753a653ecf3",
}
PI_UP = 3.141592653589794
UP = 1.000000002
TINY = 1e-100


class Synthesis:
    def __init__(self, lib, n):
        self.n = n
        self.lib = lib
        arr = np.ctypeslib.ndpointer(dtype=np.float64, flags=('C_CONTIGUOUS',))
        tag = np.ctypeslib.ndpointer(dtype=np.int32, flags=('C_CONTIGUOUS',))
        self.fun = lib.cap_synthesis
        self.fun.argtypes = [ctypes.c_int,ctypes.c_int,ctypes.c_int,arr,tag,arr]
        self.fun.restype = ctypes.c_int

    def grid(self, coeff, parity):
        coeff = np.asarray(coeff,dtype=float)
        shape = coeff.shape[:-1]
        lines = np.ascontiguousarray(coeff.reshape(-1,coeff.shape[-1]))
        tags = np.ascontiguousarray(np.broadcast_to(parity,shape).ravel(),dtype=np.int32)
        out = np.empty((len(lines),self.n))
        code = self.fun(self.n, lines.shape[1], len(lines), lines, tags, out)
        if code: raise ValueError('unsupported signed Fourier dimensions')
        return out.reshape(*shape,self.n)


class Cubic:
    def __init__(self, bank, i, fft):
        self.ab = bank.rows[i][0][:2]
        c = bank.coeff(i).transpose(1,0,2)
        # Original coefficients: c0 plus twice positive signed cosine/sine.
        frequency = 3*np.arange(c.shape[-1],dtype=float)
        cp = c.copy()
        cp[:,:,1:] *= 2.
        amp = np.concatenate((cp, cp[:,:3,:]*frequency*np.array([-1,1,-1])[None,:,None]),axis=1)
        self.maximum = UP*np.sum(np.abs(amp),axis=(0,2))+TINY
        self.physical = fft.grid(amp,[0,1,0,0,1,0,1])
        # Convex hull of the true cubic in material time for each grid angle.
        bctrl = power_bernstein(self.physical[:,0])
        angular2 = UP*np.sum(abs(cp[:,0,:])*frequency**2)+TINY
        self.floor = (float(np.min(-bctrl))-1e-11*self.maximum[0]-
                      .500001*angular2*(PI_UP/(3*fft.n))**2)/UP-TINY
        if not self.floor>0:
            raise ValueError(('unresolved model radial coefficient',i,self.floor))
        amp_b = power_bernstein(amp)
        maximum = UP*np.max(np.sum(abs(amp_b),axis=2),axis=0)+1e-11*self.maximum+TINY
        self.transport = UP*maximum[1]/self.floor
        self.transport_theta = UP*(maximum[5]+self.transport*maximum[4])/self.floor
        self.recip_theta = UP*maximum[4]/self.floor**2
        self.coefficient_norm = np.array([self.floor,self.transport,self.transport_theta,self.recip_theta])

    def at(self, left, right, nodes):
        a,b = map(Fraction, self.ab)
        if not a<=left<right<=b: raise ValueError('wrong native coefficient')
        z0,z1 = (2*(v-a)/(b-a)-1 for v in (left,right))
        z = float(z0)+(float(z1)-float(z0))*nodes
        powers = np.stack((np.ones_like(z),z,z*z,z*z*z),axis=1)
        return np.einsum('qp,pcn->cqn',powers,self.physical,optimize=True)


def measures(block, left, right, native, fft, cubic, nodes, weights, basis, slope):
    width = float(right-left)
    B = block[:,:,0,:]
    # Evaluate time derivatives from differences in coefficient space, before synthesis.
    rate = 7*np.diff(B,axis=0)/width
    freq = 3*np.arange(B.shape[1],dtype=float)
    cos_scale = np.ones(B.shape[1]); cos_scale[1:] = np.sqrt(2.)
    hf = np.einsum('qa,ans->qns',basis,B,optimize=True)*cos_scale[None,:,None]
    df = np.einsum('qa,ans->qns',slope,rate,optimize=True)*cos_scale[None,:,None]
    h,p = hf[:,:,0],hf[:,:,1]
    ht,pt = df[:,:,0],df[:,:,1]
    ac = np.stack((h,p,ht,pt,-freq*h,-freq*p,-freq*ht,-freq**2*h),axis=1)
    hp,pp,ht,pt,ha,pa,hta,haa = fft.grid(ac,[0,0,0,0,1,1,1,0]).transpose(1,0,2)

    # Uniform coefficient envelopes include the exact quadrature nodes of order 11.
    bm = 1.415*UP*np.max(abs(B),axis=0)
    rm = 1.415*UP*np.max(abs(rate),axis=0)
    hh,pp0 = np.sum(bm,axis=0)
    ht0,pt0 = np.sum(rm,axis=0)
    ha0,pa0 = np.sum(bm*freq[:,None],axis=0)
    hta0 = np.sum(rm[:,0]*freq)
    haa0 = np.sum(bm[:,0]*freq**2)
    D,S,G,V,Da,Sa,Ga = cubic.at(left,right,nodes)
    d,s,k,v,da,sa,ka = cubic.maximum
    g = pp+D*ht+S*ha
    ga = pa+Da*ht+D*hta+Sa*ha+S*haa
    r = pt-Sa*ht-S*hta-Ga*ha-G*haa+V*hp
    amplitude = np.array([pp0+d*ht0+s*ha0,
        pa0+da*ht0+d*hta0+sa*ha0+s*haa0,
        pt0+sa*ht0+s*hta0+ka*ha0+k*haa0+v*hh])
    # Every exact quadrature/grid sample lies in center +/- rounding. Products
    # are degree <=10 in time. Angular order <=K+708, N>2*(K+708).
    rounding = 2e-11*amplitude+TINY
    raw = np.array([math.sqrt(float(weights @ np.mean(q*q,axis=1))) for q in (g,ga,r)])
    norms = UP*(raw+rounding)+TINY
    g0,gtheta,r0 = norms
    upper1 = math.hypot(g0,gtheta)/cubic.floor+cubic.recip_theta*g0
    upper2 = r0+cubic.transport*gtheta+cubic.transport_theta*g0
    # Reusable genuine L2 bounds for physical fields when replacing the cubic coefficients.
    def rms(q):
        energy = np.sum(q*q,axis=1)
        return math.sqrt(float(weights @ energy))
    # These are orthonormal angular coefficients, without the synthesis sqrt(2).
    fields = [hf[:,:,0]/cos_scale,hf[:,:,1]/cos_scale,df[:,:,0]/cos_scale,
              df[:,:,1]/cos_scale,hf[:,:,0]*freq/cos_scale,
              df[:,:,0]*freq/cos_scale,hf[:,:,0]*freq**2/cos_scale]
    caps = np.array([hh,pp0,ht0,pt0,ha0,hta0,haa0])
    fn = UP*(np.array(list(map(rms,fields)))+1e-11*caps)+TINY
    if not np.all(np.isfinite(np.r_[raw,norms,fn])):
        raise ArithmeticError('nonfinite field or residual')
    return np.r_[native,float(left),float(right),np.nextafter(width,np.inf),
                 norms, UP*math.hypot(upper1,upper2), rounding, fn, cubic.coefficient_norm]


def reference(archive,tape,checkpoint,lib,out):
    ck = json.loads(checkpoint.read_text())
    direction = ck['identity']['direction']
    if ck['endpointSHA256']!=ENDPOINT[direction] or ck['end']!=3930:
        raise ValueError('wrong complete physical column')
    name = tape/'blocks.json'
    m = json.loads(name.read_text())
    if m['identity']!=ck['identity']:
        raise ValueError('packet did not come from the complete archived trial')
    ledger = [x for x in ck['ledger'] if (x['first'],x['end'])==(m['first'],m['end'])]
    if len(ledger)!=1 or ledger[0]['manifestSHA256']!=digest(name):
        raise ValueError('unregistered packet')
    bank = CollarBank(archive,SOUTH[1],NORTH[0])
    if bank.files!=ck['identity']['bank'] or len(bank.rows)!=3930 or set(bank.files.values())!=set(BANK_SHA):
        raise ValueError('incomplete physical coefficients')
    nodes,weights = gauss(11); basis=bernstein(7,nodes); slope=bernstein(6,nodes)
    collected=[]; previous=None; first_state=None
    current=None; order=0; cpp=ctypes.CDLL(str(lib.resolve()))
    for entry in m['blocks']:
        f=tape/entry['name']
        if digest(f)!=entry['sha256']: raise ValueError('bad immutable P7 coefficients')
        n=entry['K']; samples=entry['samples']
        if samples<=2*(n+708) or samples>65536:raise ValueError('aliased angular grid')
        if order!=n:
            current=None;order=n;fft=Synthesis(cpp,samples)
        with np.load(f) as z:
            for i,tt,local,B in zip(z['native'],z['interval'],z['local'],z['bernstein']):
                i=int(i)
                if B.shape!=(8,n+1,1,2):raise ValueError('unexpected P7 dimensions')
                t0,t1=map(Fraction,tt)
                left,right=(t0+(t1-t0)*Fraction(x) for x in local)
                if direction=='south-to-north':
                    start,end,state0,state1=left,right,B[0],B[-1]
                else:
                    start,end,state0,state1=right,left,B[-1],B[0]
                if previous is None: first_state=signature(start,state0)
                elif previous!=signature(start,state0):raise ValueError('jump at polynomial seam')
                previous=signature(end,state1)
                if i!=current: cubic=Cubic(bank,i,fft);current=i
                collected.append(measures(B,left,right,i,fft,cubic,nodes,weights,basis,slope))
    ep=checkpoint.with_name('endpoints.npz')
    if digest(ep)!=ENDPOINT[direction]:
        raise ValueError('changed literal endpoints')
    with np.load(ep) as z:
        start,end=map(Fraction,(SOUTH[1],NORTH[0]))
        if direction=='north-to-south':start,end=end,start
        if m['first']==0 and signature(start,z['initial'])!=first_state:
            raise ValueError('wrong physical launch')
        if m['end']==3930 and signature(end,z['terminal'])!=previous:
            raise ValueError('wrong physical terminal')
    out.mkdir(exist_ok=True,parents=True)
    rows=np.asarray(collected)
    if np.any(rows[:,3]<=0): raise ValueError('invalid time orientation')
    nan=np.isnan(rows).any()
    if nan or not np.isfinite(rows).all(): raise ArithmeticError('invalid interval total')
    file=out/('rows-%04d-%04d.npz'%(m['first'],m['end']))
    np.savez_compressed(file,rows=rows,first=m['first'],end=m['end'],direction=direction)
    W=rows[:,3]
    value=dict(scope="certified full weak residual of the 709-mode reference cubic with directed evaluation error",
        direction=direction,first=m['first'],end=m['end'],piece=m['piece'],cells=len(rows),
        firstData=first_state,endData=previous,input=ledger[0],output=digest(file),
        beta=float(UP*(W@rows[:,7])+TINY),
        integratedGTheta=float(UP*(W@rows[:,5])+TINY),
        integratedR=float(UP*(W@rows[:,6])+TINY),
        timeL2R=float(UP*math.sqrt(W@(rows[:,6]**2))+TINY))
    file.with_suffix('.json').write_text(json.dumps(value,sort_keys=True)+'\n')
    print('CERTIFIED_CUBIC_PACKET',json.dumps(value,sort_keys=True),flush=True)


def signature(t,state):
    a=state[:,0,:]
    # A newly enlarged Fourier vector may append exact zeros.
    pos=np.flatnonzero(np.any(a!=0,axis=1))
    n=int(pos[-1])+1 if len(pos) else 0
    if np.any(~np.isfinite(a)): raise ValueError('nonfinite physical trace')
    d=np.array(a[:n],dtype='<f8',copy=True); d[d==0]=0.
    return [str(t),hashlib.sha256(d.tobytes()).hexdigest()]


if __name__=='__main__':
    p=argparse.ArgumentParser(description=__doc__)
    for k in ('archive','tape','checkpoint','lib','out'):p.add_argument(k,type=Path)
    args=p.parse_args()
    reference(args.archive,args.tape,args.checkpoint,args.lib,args.out)
