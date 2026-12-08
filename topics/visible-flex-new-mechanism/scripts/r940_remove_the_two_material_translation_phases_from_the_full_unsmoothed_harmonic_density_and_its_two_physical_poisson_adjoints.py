"""Phase-locked harmonic density and its complete world load on a periodic marked torus."""
import itertools
import numpy as np
import exact_periods as hp
from true_density import transpose

def moments(o, wave, offset=None):
    u = o.U if offset is None else o.U + offset
    e = np.exp(2j*np.pi*(u @ wave.T))
    return np.mean(o.density[...,None]*e, axis=(0,1))/o.density.mean(), e

def unimodular_pairs(wave, values):
    bounds=np.min(np.abs(values),axis=0)
    choices=[]
    for i,j in itertools.combinations(range(len(wave)),2):
        a,b=wave[i];c,d=wave[j];det=int(a*d-b*c)
        if abs(det)==1:
            inv=np.array([[d,-b],[-c,a]],float)/det
            size=max(np.linalg.norm(inv,axis=0)/np.maximum(bounds[[i,j]],1e-15))
            choices.append((float(size),i,j))
    return sorted(choices)

class Anchor:
    def __init__(self, waves, base):
        self.waves=np.asarray(waves,int);self.base=np.array(base,complex)
        self.inverse=np.linalg.inv(self.waves)
        if abs(round(np.linalg.det(self.waves)))!=1:raise ValueError('expected a full lattice basis')
    def translation(self,value):
        if np.min(abs(value))<1e-10:raise ArithmeticError('lost harmonic phase chart')
        return self.inverse @ (np.angle(self.base/value)/(2*np.pi))

def price(o, ref, anchor, *, loads=False, beta=7., offset=None):
    J=o.density;A=J.mean();D=o.D;d=np.linalg.det(D)
    if d.min()<=0:raise ArithmeticError('true harmonic degree reversed')
    m,e=moments(o,anchor.waves,offset);shift=anchor.translation(m)
    u=o.U if offset is None else o.U+offset
    rv=ref.eval(u+shift,1)
    w=np.log(J/(d*A))-rv[...,0]
    bp=beta*w;s=np.max(abs(bp))
    plus=np.exp(bp-s);minus=np.exp(-bp-s)
    cs=(plus+minus)/2;sn=(plus-minus)/2
    Z=np.mean(d*cs);a=d*sn/Z
    row=dict(energy=float((s+np.log(Z))/beta),peak=float(np.max(np.abs(w))),
             rms=float(np.sqrt(np.mean(d*w*w))),min_chart=float(d.min()),
             anchor_moduli=np.abs(m).tolist(),shift=shift.tolist())
    if not loads:return row
    vj=a/J-a.mean()/A
    source=-a[...,None]*rv[...,1:3]
    cof=(d*cs/(beta*Z)-a)[...,None,None]*transpose(np.linalg.inv(D))
    # d shift = - inverse(waves) Im(dm/m)/(2 pi). Complex cotangents use Re(h dm).
    cm=-(source.mean((0,1)) @ anchor.inverse)/(2*np.pi)
    h=-1j*cm/m
    potential=(e@h).real
    vj+=(potential-np.mean(J*potential)/A)/A
    vp=np.real((e*(2j*np.pi*h))@anchor.waves)
    source+=J[...,None]*vp/A
    rhs=np.stack([source[:,:,i]+hp.minusdiv(cof[:,:,:,i],o.k,o.l) for i in range(2)],axis=-1)
    grad=np.stack([hp.gradient(o.solve(rhs[:,:,i]),o.k,o.l) for i in range(2)],axis=-1)
    K=grad@transpose(D);K=-.5*(K+transpose(K))
    S=.5*(J*vj+np.sum(K*o.C,axis=(-1,-2)))[...,None,None]*o.inverse-J[...,None,None]*(o.inverse@K@o.inverse)
    row['additive_chart_cotangent']=source.mean((0,1)).tolist()
    return row,S/J.size
