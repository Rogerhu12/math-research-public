"""Compare the signed M32 rim traces with exact endpoint arithmetic on the physical quintic and raw annular Hermite field."""
import argparse
import hashlib
import json
import math
from fractions import Fraction as Q
from pathlib import Path

import numpy as np


JOINT = '2ee0ccfc1bd2d7f02f008aac82ca6a9433829a0d317bf9c256fb5f17b3fa7a38'
METRIC = '7dbece97bee21ef7c3c7ea5c340752e391896712bd0edc115d6dd1c910ca077c'
BANDS = [(848074742574,848074742575),(1385592579311,1385592579313),(1462828520752,1462828520754)]


def digest(path):
    with path.open('rb') as f:
        return hashlib.file_digest(f,'sha256').hexdigest()


def read(path):
    return json.loads(path.read_text())


def fq(value):
    return Q.from_float(float(value))


def decimal_end(value, upper):
    scale=10**35
    n=(value*scale).numerator
    d=(value*scale).denominator
    i=-((-n)//d) if upper else n//d
    sign='-' if i<0 else ''
    whole,tail=divmod(abs(i),scale)
    return f'{sign}{whole}.{tail:035d}'


def evaluate(c,u,d):
    degree=len(c)-1
    out=Q(0)
    for j in range(degree,d-1,-1):
        out=out*u+math.prod(range(j-d+1,j+1))*c[degree-j]
    return out


def sqrt_bound(value):
    unit=1<<180
    n=math.isqrt((value.numerator*unit*unit)//value.denominator)
    lo,hi=Q(n,unit),Q(n+1,unit)
    if not lo*lo<=value<hi*hi:raise ArithmeticError('Incorrect square-root enclosure')
    return lo,hi


def sup_errors(first,second,stored1,stored2):
    d1=[max(abs(a-s),abs(b-s)) for (a,b),s in zip(first,stored1,strict=True)]
    d2=[abs(a-s) for a,s in zip(second,stored2,strict=True)]
    return [sum(d1),sum(2*j*v for j,v in enumerate(d1)),sum(d2)]


def report(errors):
    result={}
    for name,err,(lo,hi) in zip(('slope','mixed','second'),errors,BANDS,strict=True):
        result[name]={'coefficient_error_sup_upper':decimal_end(err,True),
                      'continuous_sup_lower':decimal_end(max(Q(0),Q(lo,10**15)-err),False),
                      'continuous_sup_upper':decimal_end(Q(hi,10**15)+err,True)}
    return result


def main():
    parser=argparse.ArgumentParser(description=__doc__)
    parser.add_argument('--joint-artifact',required=True,type=Path)
    parser.add_argument('--out',required=True,type=Path)
    a=parser.parse_args();root=a.joint_artifact;ann=root/'ring-target-002'
    shoulder=root/'coupled-target-002';p=shoulder/'dirichlet-001';jp=shoulder/'joint-readback.json'
    if digest(jp)!=JOINT:raise ValueError('Different joint return')
    j=read(jp);rf=read(ann/'final.json');meta=read(p/'summary.json')
    field=ann/rf['field'];geo=ann/rf['geometry'];geom=read(geo);manifest=read(root/'joint-sha256.json')
    for z in (field,geo,ann/'final.json',p/'state.npz',p/'physical.npz',p/'summary.json',jp):
        if manifest[str(z.relative_to(root))]!=digest(z):raise ValueError(f'Invalid source {z}')
    if not (digest(p/'state.npz')==meta['raw_sha256']==j['new_shoulder']
            and digest(p/'physical.npz')==meta['quintic_sha256']==j['new_physical']
            and digest(field)==rf['field_sha256']==j['annular_field']
            and digest(geo)==rf['geometry_file_sha256']==j['annular_geometry_file']
            and rf['fixed_full_geometry']==rf['metric']==j['complete_metric']==METRIC
            and all(Q(row[2])<=Q(285,1000) for row in geom['macro_affine']['windows'])):
        raise ValueError('The original physical field, macro support or raw shoulder differs')
    m=32
    with np.load(field) as cap,np.load(p/'physical.npz') as physical,np.load(p/'state.npz') as raw:
        if not (np.array_equal(physical['p'],raw['p']) and float(cap['R'])==.295
                and float(cap['W'])==.06395095586840946 and cap['geometry'].item()==METRIC
                and physical['coeff'].shape==(6,len(physical['s'])-1,3*m+1)):
            raise ValueError('Different quintic layout, radial germ or control vector')
        R,W=fq(cap['R']),fq(cap['W']);E=1+W*W;lo,hi=sqrt_bound(E)
        h=fq(physical['s'][-1])-fq(physical['s'][-2]);q=fq(meta['requested_q'])
        g=fq(cap['x'][-1])-fq(cap['x'][-2])
        if not h>0 or not g>0:raise ValueError('Invalid last physical cell')
        y,dy=cap['y'],cap['dy'];target=[fq(x) for x in cap['Hphysical']]
        if not np.array_equal(cap['Hphysical'],meta['imposed_height']):raise ValueError('Different imposed H')
        stored1=list(map(fq,j['slope_gap_fourier']));stored2=list(map(fq,j['second_gap_fourier']))
        mean1=fq(meta['physical_slope'][0])-W*fq(y[m,-1])
        mean2=fq(meta['physical_second'][0])-(W/R)*fq(dy[m,-1])
        pfirst=[(mean1,mean1)];psecond=[mean2];ufirst=pfirst.copy();usecond=psecond.copy()
        shoulderH=[];annularH=[];u_endpoint_defect=[];u_second_defect=[]
        for k in range(m):
            c=[fq(v) for v in physical['coeff'][:,-1,2*m+1+k]]
            height=-q*evaluate(c,h,0)
            amp=q*evaluate(c,h,1);second=-E*q*evaluate(c,h,2)
            shoulderH.append(height-target[k])
            first=sorted((amp*lo,amp*hi))
            P=fq(y[m+1+k,-1]);Px=fq(dy[m+1+k,-1])
            sl=W*P;sec=(W/R)*Px
            pfirst.append((first[0]-sl,first[1]-sl));psecond.append(second-sec)
            Ua,U=(fq(z) for z in y[k,-2:]);Da,Du=(fq(z) for z in dy[k,-2:])
            Uxx=6*(Ua-U)/(g*g)+(2*Da+4*Du)/g
            us=W*(U+Du);uss=(W/R)*(Du+Uxx)
            ufirst.append((first[0]-us,first[1]-us));usecond.append(second-uss)
            annularH.append(R*W*U-target[k])
            u_endpoint_defect.append(us-sl);u_second_defect.append(uss-sec)
    def height_jet(values):
        return {key:decimal_end(sum((2*(i+1))**order*abs(v) for i,v in enumerate(values)),True)
                for order,key in enumerate(('height','theta','theta_theta'))}
    res={'joint_sha256':JOINT,'metric':METRIC,'shoulder':j['new_shoulder'],'physical':j['new_physical'],
         'annular_field':j['annular_field'],'gauge':meta['requested_q'],'modes':m,
         'fixed_mean_definition':'The two recorded shoulder correction means are held as exact binary64 constants. The cap mean uses the original P0 and its endpoint x derivative.',
         'integrated_P_collar':report(sup_errors(pfirst,psecond,stored1,stored2)),
         'literal_U_Hermite_collar':report(sup_errors(ufirst,usecond,stored1,stored2)),
         'physical_quintic_height_minus_common_H':height_jet(shoulderH),
         'literal_U_height_minus_common_H':height_jet(annularH),
         'literal_U_minus_P_trace_sum_abs':{'first':decimal_end(sum(map(abs,u_endpoint_defect)),True),
                                            'second':decimal_end(sum(map(abs,u_second_defect)),True)},
         'scope':'Rim scalar endpoint traces for the stated finite representations. Angular winding, averaged Frenet velocity, and the full Cartesian seam require separate estimates.'}
    a.out.parent.mkdir(exist_ok=True,parents=True)
    a.out.write_text(json.dumps(res,indent=2,allow_nan=False)+'\n')
    print(json.dumps(res,allow_nan=False))


if __name__=='__main__':
    main()
