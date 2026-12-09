"""Enclose the two compact metric multipliers of the original physical form."""
import argparse
import gzip
import hashlib
import json
import math
import struct
from fractions import Fraction
from pathlib import Path

import numpy as np

from r508_material_scalar import root_table

CLOCK = "279e53c1f37d8317e61f2ac62dfe4720a554c3f44d3c6eeb85e47e3b2662af6a"
BANK = "f7882a2d063c08dc53b0afdee2bca445ad58c709e10eae9a0e1053fa523f3efb"
GEOMETRY = "fa010596c75d6e4fb28e862ee9626a988d7e102b8807f6bfd4534ed38d022bec"
NORTH = Fraction(6.230920331077978)
START = NORTH - Fraction(31, 2048) - Fraction(3,10**14)
STOP = NORTH - Fraction(2, 2048) + Fraction(3,10**14)
BAND = 158
N = 4096
NT = 32
UP = 1.000001
TINY = 1e-80


def checked(path, sha):
    with path.open("rb") as f:
        if hashlib.file_digest(f,"sha256").hexdigest() != sha:
            raise ValueError("different input " + path.name)
    return path


def bank_rows(path):
    raw=checked(path,BANK).read_bytes()
    if raw[:10]!=b"MTERM001\x08\x04":
        raise ValueError("different physical coefficient representation")
    pos=10
    while pos < len(raw):
        header=struct.unpack_from("<10d",raw,pos)
        pos+=80
        records=[]
        for j in range(32):
            count=struct.unpack_from("<H",raw,pos)[0]
            pos+=2
            if count>709:
                raise ValueError("unpriced Fourier order")
            if j<16:
                records.append(np.frombuffer(raw,"<f8",count,pos))
            pos+=8*count
        lo,hi=map(Fraction,header[:2])
        if lo<STOP and hi>START:
            n=max(1,max(map(len,records)))
            c=np.zeros((4,4,n))
            for j,v in enumerate(records):
                c[j//4,j%4,:len(v)]=v
            yield lo,hi,c,np.asarray(header[2:6])
    if pos!=len(raw):
        raise ValueError("truncated physical bank")


class Grid:
    def __init__(self):
        c,s=root_table(N)
        self.c=c.c
        self.s=s.c
        self.e=max(np.max(c.r),np.max(s.r))
        self.phase=np.arange(N)
        self.time=c.c[::N//(2*NT)][:NT+1]
        if self.e>=1e-8:
            raise ArithmeticError("excess twiddle radius")
        self.cache={}

    def basis(self,n,odd=False):
        key=(n,odd)
        if key not in self.cache:
            ix=(np.arange(n)[:,None]*self.phase[None,:])%N
            a=(self.s if odd else self.c)[ix].copy()
            a[1:]*=2
            self.cache[key]=a
        return self.cache[key]


def l1(c):
    return abs(c[...,0])+2*np.abs(c[...,1:]).sum(axis=-1)


def coords(left,right,a,b):
    # Exact affine coefficients of the map between the two physical intervals.
    return float((a+b-left-right)/(right-left)),float((b-a)/(right-left))


def raw_profile(c,grid):
    n=c.shape[-1]
    values=np.stack([c[i]@grid.basis(n,i==1) for i in range(4)])
    magnitude=l1(c).sum(axis=1)*UP+TINY
    return values,magnitude


def at_fraction(x,z):
    return np.polynomial.polynomial.polyval(x,z)


def fit(profile,kc,kk,edge,bounds,grid,head,real,errors,real_bounds):
    # The degree-158 candidates are exact binary64 real Fourier coefficients.
    # Their selection can use an FFT. The inequality below verifies those
    # stored coefficients by certified trigonometric synthesis and direct residual.
    a,b=edge
    zm,zs=coords(*bounds,a,b);km,ks=coords(*kk,a,b)
    c,e=kc
    n=len(c)
    k0=at_fraction(km,c)
    ts=grid.time
    p=zm+zs*ts
    pk=km+ks*ts
    powers=np.column_stack((p**0,p,p*p,p**3))
    angular=np.einsum("ti,cij->ctj",powers,profile,optimize=True)
    k=at_fraction(pk,c)
    r,candidate=real,np.empty((2,BAND+1))
    D,S,G,V=np.einsum("i,cij->cj",np.array([1,zm,zm*zm,zm**3]),profile)
    if np.min(abs(D))<.05 or abs(k0)<.0001:
        raise ArithmeticError("singular design sample")
    for i,row in enumerate(((G-S*S/D)/k0,V/k0)):
        candidate[i]=np.fft.rfft(row).real[:BAND+1]/N
    A,B=candidate@grid.basis(BAND+1)
    mag=l1(candidate)*UP+TINY
    ktax=(np.sum(e)+(grid.e+1e-12)*sum((j+1)*abs(x) for j,x in enumerate(c)))*UP+TINY
    kmax=(abs(k0)+ks*sum(j*abs(x) for j,x in enumerate(c))+ktax)*UP+TINY
    kmin=(abs(k0)-ks*sum(j*abs(x) for j,x in enumerate(c))-ktax)/UP-TINY
    if kmin<=0:
        raise ArithmeticError("support approaches curvature zero")
    d,s,g,v=angular
    # Each sampling grid is a tensor product. At a maximum of the modulus
    # of a real trigonometric polynomial its derivative vanishes. Bernstein's
    # second derivative bound and the nearest theta/time grid points give
    # the reciprocal factors below. In time use tau=mid+half*cos(t).
    mspace=max(2*(head-1),head-1+BAND)
    mtime=max(6,n-1+3)
    inflate=1/((1-.5*(mspace*3.141593/N)**2)*(1-.5*(mtime*3.141593/(2*NT))**2))
    if mspace>1500 or mtime>12 or inflate<=1:
        raise ValueError("unpriced sampling degrees")
    Dm,Sm,Gm,Vm=r
    # All centered cubic, signed root-table synthesis and time evaluation errors
    # have common bound (6*twiddleRadius+2e-11)*sum of input magnitudes.
    # This covers each 709-product binary64 dot, the affine maps and degree <=10.
    eps=(6*grid.e+2e-11)*UP
    center_scale=(Dm*Gm+Sm**2+kmax*Dm*mag[0]+Vm+kmax*mag[1]+1)*UP
    da,ds,dg,dv=errors
    zeta=(inflate*np.max(abs(d*g-s*s-k[:,None]*d*A))+
          inflate*eps*center_scale+
          (Dm+da)*(dg+ktax*mag[0])+da*(Gm+kmax*mag[0])+ds*(2*Sm+ds))
    zpot=(inflate*np.max(abs(v-k[:,None]*B))+
          inflate*eps*center_scale+dv+ktax*mag[1])
    # F_b is the full physical raw determinant before exterior scaling.
    # det(D,S,G) = k_b D_b a_true + F_b J_b^2.
    dmin,jmax=real_bounds
    widths=np.array([(zeta+1.885e-9*jmax**2)/(kmin*dmin),zpot/kmin])*UP+TINY
    return candidate,widths,mag


def run(bank,clock,geo,out):
    rows=list(bank_rows(bank));clockrows=[json.loads(x) for x in checked(clock,CLOCK).read_text().splitlines()]
    data=json.loads(gzip.decompress(checked(geo,GEOMETRY).read_bytes()))
    nodes=data["nodes"];grid=Grid()
    edges={float(START),float(STOP)}
    for l,r,c,h in rows:edges.update((float(l),float(r)))
    for row in clockrows:
        if row["l"]<STOP and row["r"]>START:edges.update((row["l"],row["r"]))
    edges.update(nodes[3142:3161])
    # Use outward literal endpoints, then subdivide; the remaining meridian
    # is outside the true smooth compact profile.
    left=np.nextafter(float(START),-np.inf);right=np.nextafter(float(STOP),np.inf)
    edges.update((left,right))
    edges=sorted(x for x in edges if left<=x<=right)
    ends=[edges[0]]
    for l,r in zip(edges,edges[1:]):
        m=max(1,int(math.ceil((r-l)*2**16)))
        ends.extend(l+(r-l)*j/m for j in range(1,m))
        ends.append(r)
    be=[float(t[0]) for t in rows];ce=[row["l"] for row in clockrows]
    current=-1;outdata=[];width=[];norms=[]
    tail=2*260*math.exp(-.07158*709)/(1-math.exp(-.07158))*UP
    for a,b in zip(ends,ends[1:]):
        i=np.searchsorted(be,a,"right")-1;j=np.searchsorted(ce,a,"right")-1
        e=np.searchsorted(nodes,a,"right")-1
        L,R,c,hdr=rows[i];k=clockrows[j]
        if not (L<=a<b<=R and k["l"]<=a<b<=k["r"] and nodes[e]<=a<b<=nodes[e+1]):
            raise ValueError("coefficient clock differs from physical mesh")
        if current!=i:
            prepared,mag=raw_profile(c,grid);current=i
        costs=11*hdr+2*tail
        kc=np.asarray(k["k"]);kc0=kc.mean(axis=1);ke=np.max(abs(kc-kc0[:,None]),axis=1)
        ke[0]+=k["remainder"][1]
        real_bounds=(data["rows"][e]["B"]["Amin"]/UP,data["rows"][e]["B"]["J"]*UP)
        q,w,m=fit(prepared,(kc0,ke),tuple(map(Fraction,(k["l"],k["r"]))),
                  tuple(map(Fraction,(a,b))),(L,R),grid,c.shape[-1],mag,costs*UP+TINY,real_bounds)
        outdata.append(q);width.append(w);norms.append(m)
    out.parent.mkdir(exist_ok=True,parents=True)
    np.savez_compressed(out,edges=ends,coefficient=outdata,radius=width,l1=norms)
    report=dict(panels=len(width),bankRows=len(rows),maximumRadius=np.max(width,axis=0).tolist(),
                maximumCandidateL1=np.max(norms,axis=0).tolist(),gridTwiddle=grid.e,
                sha=hashlib.file_digest(out.open("rb"),"sha256").hexdigest())
    print("COMPACT_PRINCIPAL_KERNEL",json.dumps(report,sort_keys=True),flush=True)


if __name__=="__main__":
    p=argparse.ArgumentParser()
    for name in ("bank","clock","geo","out"):p.add_argument(name,type=Path)
    run(**vars(p.parse_args()))
