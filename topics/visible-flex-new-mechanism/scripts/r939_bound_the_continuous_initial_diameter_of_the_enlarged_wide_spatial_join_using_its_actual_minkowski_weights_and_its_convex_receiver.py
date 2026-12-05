"""Directed full height and bearing support bound, using the exact saved initial coefficient bits."""
import zipfile
import hashlib
import io
import json
import sys
import time
from fractions import Fraction as Q
from math import comb
from pathlib import Path
import numpy as np
from flint import arb,ctx

def A(v):return arb(v.numerator)/v.denominator if isinstance(v,Q) else arb(v)
def B(c,x):return sum(Q(comb(len(c)-1,i))*v*x**i*(1-x)**(len(c)-1-i) for i,v in enumerate(c))
def upper(v,den=10**11):
    return Q(int((v*den).upper().ceil().unique_fmpz()),den)
def square(v):
    return v*v
def blend_weights(co,knots,x,delta):
    n=len(co);p=5;k=next((j for j in range(p,n) if x<knots[j+1]),n-1)
    c=[co[k-p+j][:] for j in range(p+1)]
    for lev in range(1,p+1):
        for j in range(p,lev-1,-1):
            i=k-p+j;al=(x-knots[i])/(knots[i+p+1-lev]-knots[i])
            c[j]=[(1-al)*v+al*w for v,w in zip(c[j-1],c[j])]
    bounds=[max(abs(Q(5)*(co[i+1][j]-co[i][j])/(knots[i+6]-knots[i+1])) for i in range(n-1)) for j in range(5)]
    return [min(Q(1),v+d*delta) for v,d in zip(c[p],bounds)]
def stopped(d,width):
    t=min(Q(1),max(Q(0),d/width))
    return width*(t-t**4*(Q(5,2)+t*(-3+t)))
def main():
    root,conf,out=map(Path,sys.argv[1:4]);cfg=json.loads(conf.read_bytes());out.mkdir(exist_ok=True)
    ctx.prec=118;t0=time.perf_counter_ns();f=cfg['data'];raw=(root/f['path']).read_bytes()
    gsha=hashlib.sha1(b'blob '+str(len(raw)).encode()+b'\0'+raw).hexdigest()
    if gsha!=f['blob']:raise ValueError('The registered artifact manifest changed')
    manifest=json.loads(raw)
    archive=Path('original-wide-rolling.zip')
    with archive.open('rb') as stream:
        digest=hashlib.file_digest(stream,'sha256').hexdigest()
    if archive.stat().st_size!=manifest['artifact']['bytes'] or digest!=manifest['artifact']['sha256']:
        raise ValueError('The original Actions artifact has changed')
    def member(source,entry):
        data=source.read(entry['name'])
        if len(data)!=entry['bytes'] or hashlib.sha256(data).hexdigest()!=entry['sha256']:
            raise ValueError('An input member has changed: '+entry['name'])
        return np.load(io.BytesIO(data),allow_pickle=False)
    h=A(Q(69,100));S=A(Q(11,10));H=A(Q(144,100));r=A(Q(3,10));vg=A(Q(836,1000));O=H-S*h
    g=h*vg.sin();cg=(1-g*g).sqrt();collar=A(Q(45,10000));a=S*h*vg.cos();R=S*cg/(h*vg.cos())
    d1=S*(h*h-1)/(h*vg.cos())**3;d2=-3*S*(h*h-1)*cg/(h*vg.cos())**5
    bulk=(a-collar*(R/2-collar*d1/7+5*d2*collar*collar/168))/(cg-collar/2);bc=bulk-r
    # A lower Riemann sum for the retained meridian axial coordinate.
    nn=384
    Xg=S*vg/nn*sum((1-(h*(vg*i/nn).sin())**2).sqrt() for i in range(1,nn+1))
    center_x_lower=Xg-bulk*g
    receiver=A(Q(1484061,1000000))-r
    with zipfile.ZipFile(archive) as source:
        with member(source,manifest['meridian_splines'][0]) as mirror:
            C=mirror['c'];zz=list(map(Q,map(float,mirror['z'])))
        with member(source,manifest['spatial_anchors'][0]) as anchor:
            cc=[list(map(Q,map(float,row))) for row in anchor['weights']]
    grid=[Q(float(i)) for i in [0]*6+[.065,.16,.29,.44,.60,.75,.89]+[1]*6]
    # The stored weight rows were normalized in floating point. For the mathematical positive
    # partition, take their exact positive rational values divided by their exact row sums.
    mass_error=max(abs(sum(row)-1) for row in cc);cc=[[v/sum(row) for v in row] for row in cc]
    L=zz[-1]-zz[0];stop=Q(float(.038));nang=cfg['quarter_angles']
    angles=[A(j)*arb.pi()/(2*nang) for j in range(nang+1)]
    vec=[(t.cos(),t.sin()) for t in angles]
    half=arb.pi()/(4*nang);sec=1/half.cos()
    c2=1/A(2).sqrt();Rmax=Q(0);point=None;weak=Q(0);rads=[]
    for zi in range(len(zz)-1):
        controls=[[Q(float(v)) for v in C[:,zi,j]] for j in (0,1)]
        rate=[5*max(abs(w-v) for v,w in zip(q,q[1:])) for q in controls]
        width=zz[zi+1]-zz[zi];sub=cfg['height_parts']
        for j in range(sub):
            y=Q(2*j+1,2*sub);eps=Q(1,2*sub)
            A0,B0=[B(d,y)+m*eps for d,m in zip(controls,rate)]
            weak=max(weak,(1+mass_error)*B0+Q(3,10))
            z=zz[zi]+width*y;ze=width*eps
            lo=zz[-1]-stopped(zz[-1]-(z-ze),stop);hi=zz[-1]-stopped(zz[-1]-(z+ze),stop)
            # Both axial supports are attained on the constant center height in the exact bulk cap.
            t=(A(hi)-O)/bc
            if not (0<t and t<cg-collar):raise ArithmeticError('The strong-axis support is outside the spherical tip formula')
            aa=center_x_lower+bc*(1-t*t).sqrt()
            bb=((S*h-r)**2-(A(hi)-O)**2).sqrt()
            cap_horizontal=(receiver**2-A(lo)**2).sqrt()
            coeff=blend_weights(cc,grid,(z-zz[0])/L,ze/L)
            x,y=A(A0),A(B0);great=Q(0);bearing=0
            for i,(ca,sa) in enumerate(vec):
                X=x*ca;Y=y*sa
                box=X+Y;rounded=cap_horizontal*((X/aa)**2+(Y/bb)**2).sqrt()
                h1=min(upper(box),upper(rounded));q0=upper(box);q2=upper((X**2+Y**2).sqrt())
                d=A(Q(float(.27)));q3=upper(((X**2+(d*Y)**2).sqrt()+((d*X)**2+Y**2).sqrt())/(1+d))
                d=A(Q(float(.29)));v=c2*(X+Y);u=c2*(Y-X);norm=(2*(1+d*d)).sqrt()
                q4=upper(((v*v+d*d*u*u).sqrt()+(u*u+d*d*v*v).sqrt())/norm)
                remain=Q(1);s=Q(0)
                for v,lim in sorted(zip([q0,h1,q2,q3,q4],coeff),reverse=True):
                    w=min(remain,lim);s+=w*v;remain-=w
                if remain:raise ArithmeticError('Lost a positive-partition control')
                if s>great:great=s;bearing=i
            value=upper(((A((1+mass_error)*great)*sec)**2+A(z+ze)**2).sqrt()+r)
            if value>Rmax:Rmax=value;point=[zi,j,bearing,float(z),float(z+ze),float(great)]
        rads.append(float(Rmax))
    result=dict(free_outer_origin_radius_upper=str(Rmax),free_outer_diameter_upper=str(2*Rmax),
        radius=float(Rmax),diameter=float(2*Rmax),weak=float(weak),site=point,
        max_weight_normalization_error=str(mass_error),receiver_radius=1.484061,
        elapsed_ns=time.perf_counter_ns()-t0,running_upper=rads)
    (out/'summary.json').write_text(json.dumps(result)+'\n');print('INITIAL_WIDE_SECTION_RADIUS_ENCLOSURE '+json.dumps(result))
if __name__=='__main__':main()
