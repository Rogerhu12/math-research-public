"""Fixed endpoint quartic temporal corrections for the material Fourier wave."""
import argparse
import hashlib
import json
from pathlib import Path
import numpy as np
from r508_material_scalar import Ball,ballstack,dot_matrix
from r508_material_field import centered
from r508_material_taylor import poly
from material_mobius_wave_design import PolynomialWave
from verified_material_wave_panels import WaveAngular
from moderate_wave_geometry import dz

def design(data,wave,bubbles,m=268):
    P=PolynomialWave(data,data/'metric6.json',1536,0.)
    raw=np.memmap(wave,dtype='<f8',mode='r').reshape((-1,1+4*(m+1)))
    if raw[0,0]>raw[-1,0]: raw=raw[::-1]
    out=np.lib.format.open_memmap(bubbles,mode='w+',dtype='<f8',shape=(len(raw)-1,2,m+1))
    fac=np.ones(m+1);fac[1:]=.5
    def spatial(z):return np.fft.irfft(P.N*z*fac,n=P.N,axis=-1)
    def coeff(z):
        cf=np.fft.rfft(z,axis=-1)[...,:m+1].real/P.N
        cf[...,1:]*=2
        return cf
    def rhs(z,K):
        h,p=z;M,negC,kTC,ta,tb,pot=K[:6]
        dh=P.angle(h);flux=kTC*dh-M*p
        return np.stack([M*dh+negC*p,-P.angle(flux)+ta*flux+tb*p+pot*h])
    for i in range(len(out)):
        t,r=raw[i,0],raw[i+1,0];dt=r-t
        if dt<=0:raise ValueError('unexpected wave clock')
        if dt<1e-10:
            out[i]=0.
            continue
        a=raw[i,1:].reshape(4,m+1);b=raw[i+1,1:].reshape(4,m+1)
        y,v=a[:2],b[:2];qa,qb=a[2:],b[2:];s=(v-y)/dt
        err=[]
        for f in (.25,.75):
            xx=y+dt*(f*(1-f)**2*qa+f*f*(3-2*f)*s-f*f*(1-f)*qb)
            dx=(1-4*f+3*f*f)*qa+6*f*(1-f)*s+f*(3*f-2)*qb
            K=P.coefficients(t+f*dt)[0]
            err.append(dx-coeff(rhs(spatial(xx),K)))
        out[i]=(8./3*dt)*(err[1]-err[0])
    out.flush()
    if not np.all(np.isfinite(out)):raise ValueError('nonfinite angle polynomial')
    return hashlib.sha256(bubbles.read_bytes()).hexdigest()

class BubbleWave(WaveAngular):
    def __init__(self,path,m,N,cs,bubbles):
        super().__init__(path,m,N,cs)
        self.bubble=np.load(bubbles,mmap_mode='r')
        if self.bubble.shape!=(len(self.time)-1,2,m+1):raise ValueError('wrong bubble shape')
    def base(self,i):
        if i==self.last:return self.model
        cubic=super().base(i);both=[]
        for z,field in enumerate(cubic):
            cf=Ball(self.bubble[i,z]);parts=[]
            for fun,mat in zip(field,self.b[:3-z]):
                d=dot_matrix(cf,mat)
                parts.append(ballstack([fun.at(0),fun.at(1),fun.at(2)+d,fun.at(3)-2*d,d]))
            both.append(parts)
        self.model=both
        return both
    def at(self,i,l,r):
        dt=Ball(self.time[i+1])-Ball(self.time[i])
        x=centered(l,r,Ball(self.time[i]))/dt
        out=[]
        for field in self.base(i):
            values=[];rates=[]
            for f in field:
                a=[f.at(k) for k in range(5)]
                values.append(poly(a,x));rates.append(poly([a[k]*k/dt for k in range(1,5)],x))
            out.append((values,rates))
        return out

def geometry_addition(bubbles):
    data=np.load(bubbles,mmap_mode='r');maxima=np.zeros(5)
    for i in range(0,len(data),128):
        a=Ball(data[i:i+128,0]);p=Ball(data[i:i+128,1]);da=dz(a,False)
        vals=[]
        for f in [a,da,dz(da,True),p,dz(p,False)]:
            h=Ball(f.mag());n2=h.at((...,0))*h.at((...,0))
            n2+=(h.at((...,slice(1,None)))*h.at((...,slice(1,None)))).sum(axis=-1)/2
            # 2.51 bounds dtheta/dy in normalized material integration.
            # The bubble vanishes with one derivative on both endpoints;
            # the tiny root-time extension stays inside this same envelope.
            v=(Ball(2.51)*n2+1.e-250).sqrt()*.06251
            vals.append(float(np.nextafter(np.max(v.mag()),np.inf)))
        maxima=np.maximum(maxima,vals)
    d=Ball(maxima[0])*3.89;e=Ball(maxima[3])*2.01
    return dict(zip(['h','h_theta','h_thetatheta','P','P_theta'],maxima.tolist())),float((d*d+e*e/.65+1e-250).sqrt().mag())

if __name__=='__main__':
    ap=argparse.ArgumentParser()
    ap.add_argument('data',type=Path);ap.add_argument('wave',type=Path);ap.add_argument('bubbles',type=Path)
    q=ap.parse_args()
    digest=design(q.data,q.wave,q.bubbles)
    adds,dual=geometry_addition(q.bubbles)
    print(json.dumps(dict(bubbleHash=digest,geometryAdd=adds,dualTestAdd=dual)),flush=True)
