"""Prove positivity, endpoint circumference and the all-isometry material bound after equator scaling."""
from fractions import Fraction as Q
from hashlib import sha256
from importlib import import_module
from pathlib import Path
import argparse
import json
import numpy as np

A=import_module('3f95_strong_waist_exact_foot_equator_material')
L=import_module('3f95_strong_waist_exact_foot_equator_lengths')
S=import_module('3f95_strong_waist_exact_foot_equator_scale')
W=A.W


def major(rows):
    modes=(len(rows)-1)//2
    p=W.sqrtbox(W.Box(sum(v*v for v in rows[0]))).h
    d=Q(0)
    for k in range(1,modes+1):
        a=W.sqrtbox(W.Box(sum(v*v for row in (rows[k],rows[modes+k]) for v in row))).h
        p+=a
        d+=k*a
    return np.array([p,d],dtype=object)


def cardinal(n):
    # Solve exactly for the nodal second derivatives of cardinal not-a-knot
    # cubics on uniform abscissae 0,...,n-1. Each ordinate is an exact basis vector.
    I=np.array([[Q(int(i==j)) for j in range(n)] for i in range(n)],dtype=object)
    M=I*0;R=I*0
    M[0,:3]=[Q(1),Q(-2),Q(1)];M[-1,-3:]=[Q(1),Q(-2),Q(1)]
    for i in range(1,n-1):
        M[i,i-1:i+2]=[Q(1),Q(4),Q(1)]
        R[i]=6*(I[i-1]-2*I[i]+I[i+1])
    block=np.column_stack((M,R))
    for i in range(n):
        j=next(j for j in range(i,n) if block[j,i])
        block[[i,j]]=block[[j,i]]
        block[i]=block[i]/block[i,i]
        for j in range(n):
            if i!=j:
                block[j]-=block[j,i]*block[i]
    second=block[:,n:]
    result=[]
    for i in range(n-1):
        dy=I[i+1]-I[i]
        p0=I[i]+(dy-(2*second[i]+second[i+1])/6)/3
        p1=I[i+1]-(dy+(second[i]+2*second[i+1])/6)/3
        result.extend([I[i], p0, p1,I[i+1]])
    return np.array(result)


def certify(ext,files):
    original=A.compute(ext,files)
    circles=L.compute(ext,files)
    if len(files)!=2 or original['physical']!=A.IDS[-1][2]:
        raise ValueError('both registered overlays are required')
    with np.load(ext,allow_pickle=False) as e:
        n=int(e['spans']);m=len(e['ks']);mult=int(e['equator_multiplicity'])
        total=major(W.half_controls(e['c'].reshape(n+mult-2,1+2*m,3),n,mult))
    for f in files:
        with np.load(f,allow_pickle=False) as e:
            n=int(e['spans']);m=int(e['modes'])
            data=e['c'].reshape(-1,n-1,2*m+1,3)
            bounds=np.stack([major(W.half_controls(c,n,1)) for c in data])
            total+=np.max(abs(cardinal(len(data)))@bounds,axis=0)
    rlo=Q('1.4816970305')
    speed=rlo-total[1]
    if speed<=0:
        raise ArithmeticError('the all-time finite quadrature denominator is uncertified')
    Pmax=Q('1.5858113')+total[0]
    # On the bare equator |P|^2=(r-3b cos 3u)^2+b^2 sin^2 3u.
    # This convex quadratic in cos 3u is largest at an endpoint.
    factor=[]
    H=Q('0.003301')
    tail=2*H**11/(1-H)
    for a in circles['phases']:
        lo,hi=[Q(z) for z in a['normalized_circumference']]
        factor.append((1/(hi+tail),1/(lo-tail)))
    r0,r1=factor
    lower=r1[0]*Q(original['proper_and_improper_lower'])-max(abs(r1[1]-r0[0]),abs(r0[1]-r1[0]))*Pmax
    # RMS radius about a triangle's centroid is bounded by its max world norm.
    # A single positive scale multiplies all three radii at that time.
    err=tail*max(a[1] for a in factor)
    if lower<=Q('.1855') or err>=Q('1e-25'):
        raise ArithmeticError('endpoint normalized circle or material lower bound')
    return dict(parent=original['physical'],metric=A.G,strength=1,nodes=384,entire_time_speed_lower=str(speed),
        equator_entire_norm_upper=str(Pmax),endpoint_normalized_length_minus_one_upper=str(err),
        all_euclidean_material_lower=str(lower),decimal_bounds=dict(speed_lower=float(speed)-1e-12,
        equator_norm_upper=float(Pmax)+1e-12,relative_circumference=float(err)*(1+1e-14),
        material_lower=float(lower)-1e-14),scale_source=sha256(Path(S.__file__).read_bytes()).hexdigest())


if __name__=='__main__':
    p=argparse.ArgumentParser();p.add_argument('exterior',type=Path);p.add_argument('files',type=Path,nargs=2)
    a=p.parse_args();print(json.dumps(certify(a.exterior,a.files)))
