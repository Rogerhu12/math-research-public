"""Exact piece packet for the actual 7add shoulder, retaining the archived rolled-cap law."""
import argparse
import hashlib
import json
from fractions import Fraction as Q
from math import comb
from pathlib import Path
import mpmath as mp
import numpy as np
from c9e73f4a_curvature_packet import powers,emit
from c9e73f4a_mobile_embedding import inputs,Spline
from c9e73f4a_native_collar import pull

STATE='7addae3eecd1a0d6fa033758b23a2681160986cc4c9f67b028336207b2468243'
HARD='10f7c47a9aa767fee2e32ff3d6d15bbb9ca6daa513f2af03a38dff38cdfc136f'


def read(path,want):
    data=path.read_bytes()
    if hashlib.sha256(data).hexdigest()!=want:raise ValueError('source identity')
    return json.loads(data)


def cubic(l,r,k,a):
    # The whole interval is on one side of k. Powers in s=(t-l)/(r-l).
    if r<=k:return np.zeros(4,dtype=object)
    if l<k:raise ArithmeticError('unpartitioned truncated cubic')
    return np.array([a*comb(3,j)*(l-k)**(3-j)*(r-l)**j for j in range(4)],dtype=object)


def modes(out,arr):
    # arr[power,frequency]. Exact zeros carry no angular truncation error.
    ks=[k for k in range(arr.shape[1]) if np.any(arr[:,k])]
    out.write(f'{len(ks)}\n')
    for k in ks:
        out.write(f'{k} {len(arr)-1}\n');emit(out,arr[:,k])


def coordinates(path):
    with np.load(path,allow_pickle=False) as f:
        data=np.asarray(f['coefficients']);bands=np.asarray(f['bands']);nm=int(f['modes']);parent=str(f['parent']);scale=Q(f['scale'].item()) if 'scale' in f else Q(.0015)
    if bands.ndim!=2 or bands.shape[1]!=2 or nm<1 or nm>64 or data.size!=3*len(bands)*nm:
        raise ValueError('invalid Cartesian input')
    bs=[tuple(map(Q,v)) for v in bands]
    if any(not 0<a<b<1 for a,b in bs):raise ValueError('Cartesian band')
    return bs,np.vectorize(Q,otypes=[object])(data.reshape(3,len(bs),nm)),parent,scale

def physical_tail(out,grid,bs,co,scale):
    out.write('CARTESIAN3\n')
    nm=co.shape[-1]
    for l,r in zip(grid,grid[1:]):
        p=np.full((3,7,2*nm),Q(0),dtype=object)
        for j,(a,b) in enumerate(bs):
            if r<=a or l>=b:continue
            if l<a or r>b:raise ArithmeticError('unpartitioned compact Cartesian mode')
            x=(2*l-a-b)/(b-a);d=2*(r-l)/(b-a);poly=np.array([1-x*x,-2*x*d,-d*d],dtype=object)
            poly=scale*np.convolve(np.convolve(poly,poly),poly)
            for axis in range(3):p[axis,:,int(axis!=0)::2]+=poly[:,None]*co[axis,j]
        for axis in p:modes(out,axis)

def packet(src,warm,collar,final,output,profile=None,physical=None,*,extra_edges=(),cartesian_tail=physical_tail):
    s,raw,mult,edges,_,_=inputs(src,warm);d=read(final,STATE if profile is None else profile.state_sha)
    edges.extend(extra_edges)
    if physical is not None:
        bs,co,parent,scale=coordinates(physical)
        if profile is None or parent!=profile.state_sha:raise ValueError('Cartesian parent identity')
        edges+=[v for band in bs for v in band]
    blocks=read(collar,HARD)['pieces'];fq=np.vectorize(Q,otypes=[object])
    blocks=[(Q(b['left']),Q(b['right']),fq(b['coefficients'])) for b in blocks]
    W,H=blocks[0][1],blocks[-1][1]
    if d['physical_collar']!=HARD or Q(d['collar_native'])!=W or Q(d['return_native'])!=H:
        raise ValueError('wrong physical hard collar')
    knots=np.array(d['shape_knots'],float);n=len(knots)-4;nm=d['shape_modes']+1
    z=list(map(Q,d['shape']));q=list(map(Q,knots));wide=(knots[4:]-knots[:-4])[3:-3]
    gain=np.minimum(1.,(wide/.035)**2)
    if n<6 or nm!=14 or len(z)!=(n-6)*nm+3 or q[:4]!=[W]*4 or q[-4:]!=[Q(1)]*4:
        raise ValueError('wrong true shoulder representation')
    C=np.full((n,nm),Q(0),dtype=object)
    C[3:-3]=np.array(list(map(Q,gain)),dtype=object)[:,None]*np.array(z[:-3],dtype=object).reshape(-1,nm)
    outer=Spline(q,C);contacts=[]
    h=Q(.0009);fc=fq(d['patch_fourier'])
    for j,(c,ratio) in enumerate(zip((1/35,22/35,3/35),(4.,16.,6.))):
        center=Q(c);width=Q(.0009*ratio);u=z[-3+j]*fc[j]
        contacts.append((center,width,u))
        edges+=list(center+x for x in (-width,-h,Q(0),h,width))
    L=Q(s['meridian_scale']);rho=Q(s['flat_radius']);cap=s['cylindrical_cap']
    if cap!={'eta':.017,'ramp':.02975,'curvature':.58,'width':.38,'radial_stop':.08}:raise ValueError('roll')
    roll=1-Q(cap['width'])/L
    # Unchanged developed cap and three transported graphs on its true plane.
    # The analytic angle bound is .031, and the marker slope is <.0000271.
    Rlim=Q('.2569235');Dlim=Q('2.56923');Clim=Q('3.8922');p=Q(s['pole_x'])
    if profile is not None:
        Dlim,Clim,Rlim=map(Q,(profile.diameter,profile.curvature,profile.reach))
        Dlo=Q(profile.lower_diameter);cell=Q(profile.witness_cell)
        if not 0<Dlo<Dlim or not 0<cell<256:raise ValueError('diameter witness or geometry budgets')
    beta=Q('.031');ax=Q(float.fromhex('0x1.398cfc3eb92fcp-2'));tau=Q('.0000271')
    height=Q(1,10**8)
    if not Q('.3062')<ax<Q('.3063'):raise ValueError('unexpected support matrix')
    if Q(cap['curvature'])*(rho-Q(cap['eta'])-Q(cap['ramp'])/2)>=beta:raise ValueError('cap angle')
    cap_support=ax*(1-beta**2/2)*(p-rho*beta-Rlim)-rho*beta-Rlim*beta**2
    mark_support=Q('.3062')*(p-height)*(1-tau**2)-Q('.01')*tau-Rlim*(Q('.3063')+tau**2)
    cap_radius=(p+rho*beta)**2+rho**2;mark_radius=(p+height)**2+Q('.01')**2
    if not (min(cap_support,mark_support)>0 and max(cap_radius,mark_radius)<(Dlim/2)**2
            and max(Q(cap['curvature']),Q('.139'))<Clim and Clim*Rlim<1 and 10*Rlim>Dlim):
        raise ArithmeticError('polar or combined geometric budget')
    edges=sorted(set(edges+q+[b for a,b,_ in blocks]+[roll,1-Q(cap['width'])/(4*L),1-rho/(8*L)]))
    N=256;K=26;M=11;maxfreq=max(2*(fc.shape[1]-1),blocks[0][2].shape[-1]-1)
    assert maxfreq==128 and K==s['angular_order'] and M==mult.tables[0][1].shape[-1]-1
    sample=Q('.3694848783204563') if profile is None else Q(profile.witness_t)
    wi=next(i for i,(l,r) in enumerate(zip(edges,edges[1:])) if l<=sample<r)
    with output.open('w') as out:
        out.write(f'{len(edges)-1} {K} {M} {N} {maxfreq} {wi}\n')
        emit(out,[(sample-edges[wi])/(edges[wi+1]-edges[wi])])
        emit(out,[L,rho,cap['eta'],cap['ramp'],cap['curvature'],cap['width'],cap['radial_stop']])
        for l,r in zip(edges,edges[1:]):
            emit(out,[l,r,r-l]);out.write(f'{int(r<=H)} {int(r>roll)}\n')
            if r<=H:
                a,b,p=next(piece for piece in blocks if piece[0]<=l<r<=piece[1])
                rec=np.asarray(pull(p,(l-a)/(b-a),(r-l)/(b-a)))
                for axis in range(3):modes(out,rec[:,axis])
            else:
                emit(out,powers(raw,l,r));emit(out,powers(mult,l,r))
            F=np.full((4,maxfreq+1),Q(0),dtype=object);F[0,0]=1
            if r>W:F[:,0:2*nm:2]+=powers(outer,l,r)
            for center,width,u in contacts:
                if r<=center-width or l>=center+width:continue
                def D(y):
                    return cubic(l,r,center-y,Q(1,2))+cubic(l,r,center+y,Q(1,2))-cubic(l,r,center,Q(1))
                poly=D(h)-(h/width)**2*D(width)
                F[:,::2]+=poly[:,None]*u
            modes(out,F)
        mp.iv.dps=38
        for a in range(N):
            u=mp.iv.pi*(2*a+1)/(4*N)
            for k in range(maxfreq+1):
                for v in (mp.iv.cos(k*u),mp.iv.sin(k*u)):
                    out.write(f'{np.nextafter(float(v.a),-np.inf):.17g} {np.nextafter(float(v.b),np.inf):.17g}\n')
        if profile is not None:
            out.write('GEOMETRY1\n')
            emit(out,[Dlo,Dlim,Clim,Rlim,cell])
            if physical is not None:cartesian_tail(out,edges,bs,co,scale)
    extra={} if profile is None else dict(state_sha256=profile.state_sha,
        lower_diameter=profile.lower_diameter,diameter=profile.diameter,curvature=profile.curvature,
        reach=profile.reach,witness_t=profile.witness_t,witness_cell=profile.witness_cell)
    if physical is not None:extra['cartesian_sha256']=hashlib.sha256(physical.read_bytes()).hexdigest()
    print(json.dumps(dict(**extra,pieces=len(edges)-1,angular=N,frequency=maxfreq,applied_scales=len(gain),
                          cap_support_lower=str(cap_support),marker_support_lower=str(mark_support),reach_over_tenth_margin=str(Rlim-Dlim/10),
                          packet_bytes=output.stat().st_size,sha256=hashlib.sha256(output.read_bytes()).hexdigest())))


if __name__=='__main__':
    p=argparse.ArgumentParser(description=__doc__)
    for k in ('source','warm','collar','state','packet'):p.add_argument(k,type=Path)
    for k in ('state-sha','lower-diameter','diameter','curvature','reach','witness-t','witness-cell'):
        p.add_argument('--'+k)
    p.add_argument('--physical',type=Path)
    a=p.parse_args();values=[a.state_sha,a.lower_diameter,a.diameter,a.curvature,a.reach,a.witness_t,a.witness_cell]
    if any(values) and not all(values):p.error('custom geometry requires a complete source, budget and witness')
    packet(a.source,a.warm,a.collar,a.state,a.packet,a if all(values) else None,a.physical)
