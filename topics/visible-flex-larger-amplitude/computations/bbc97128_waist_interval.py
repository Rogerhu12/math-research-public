"""Outward-rounded Gauss/waist compatibility test for the verified unmodified wide reference."""
import argparse
import hashlib
import json
import math
from fractions import Fraction as Q
from pathlib import Path
from flint import arb,ctx

EXPECTED='7172666242cbf7cc4c3c5e029d1b0a74fb4d48bb66b0046eb042a5c005c75dcd'
def ball(q):return arb(q.numerator)/q.denominator

def inputs(data):
    j=data['radial_intervals'];order=data['angular_order'];a={}
    if not float(Q(data['meridian_scale']))>data['cylindrical_cap']['width']:raise ValueError('cap would overlap the waist')
    for row in data['rows']:
        c,k=row['component'],row['frequency'];p=list(map(Q,row['coefficients'][:3]))
        z,v,w=p[0],3*j*(p[1]-p[0]),3*j*j*(p[2]-3*p[1]+2*p[0])
        if (c==0 and (z or w)) or (c and v):raise ValueError('incorrect exact reflection jets')
        if k%2!=int(c>0):raise ValueError('incorrect angular parity')
        a[c,k]=(z,v,w)
    # value, component, t derivative, u derivative
    keys=[(0,1,0),(0,1,1),(1,0,1),(2,0,1),(1,2,1),(2,2,1),(1,0,2),(2,0,2)]
    terms=[[] for _ in keys]
    for i,(c,t,d) in enumerate(keys):
        for k in range(order+1):
            q=a.get((c,k),(0,0,0))[t]*k**d
            if not q:continue
            sign=(1,1,-1,-1)[d%4] if c==1 else (1,-1,-1,1)[d%4]
            sine=(c==1)^(d%2==1)
            terms[i].append((k,sine,Q(q)*sign))
    z=sum(q[0] for (c,k),q in a.items() if c==2)
    y=sum(q[0]*(0,1,0,-1)[k%4] for (c,k),q in a.items() if c==1)
    return terms,2*max(abs(z),abs(y)),abs(abs(z)-abs(y))

def evaluation(terms,ang,using_arb,all_fields):
    us={};fields=[]
    for row in terms[:8 if all_fields else 6]:
        out=0
        for k,sine,q in row:
            key=(k,sine)
            if key not in us:
                a=k*ang
                us[key]=(a.sin() if sine else a.cos()) if using_arb else (math.sin(a) if sine else math.cos(a))
            out+=q*us[key]
        fields.append(out)
    return fields

def signed_curvature(fields):
    _,_,y,z,_,_,yy,zz=fields
    return (y*zz-z*yy)/(y*y+z*z)**1.5

def main():
    p=argparse.ArgumentParser(description=__doc__);p.add_argument('source');d=p.parse_args()
    raw=Path(d.source).read_bytes()
    if hashlib.sha256(raw).hexdigest()!=EXPECTED:raise ValueError('incorrect fixed reference')
    ctx.prec=112;terms,D,gap=inputs(json.loads(raw))
    fp=[[(k,s,float(q)) for k,s,q in row] for row in terms]
    num_angles=512
    ix=min(range(num_angles+1),key=lambda i:abs(signed_curvature(evaluation(fp,math.pi*i/(2*num_angles),False,True))))
    bt=[[(k,s,ball(q)) for k,s,q in row] for row in terms]
    pi=arb.pi();angle=pi*ix/(2*num_angles);v=evaluation(bt,angle,True,True)
    _,_,y,z,_,_,yy,zz=v;w=(y*y+z*z).sqrt();kappa=(y*zz-z*yy)/(w*w*w)
    if not abs(kappa).abs_lower()>0 or not abs(kappa).abs_upper()<arb(1)/5:raise ArithmeticError('waist witness unresolved')
    for n in (256,1024,4096,16384,65536):
        top=arb(0);bottom=arb(0);wtotal=arb(0);ok=True
        for i in range(n):
            angle=(pi*i/(2*n)).union(pi*(i+1)/(2*n))
            x,xtu,y,z,ytt,ztt=evaluation(bt,angle,True,False)
            w=(y*y+z*z).sqrt()
            if not w>0:ok=False;break
            top+=(xtu*xtu+y*ytt+z*ztt)/w;bottom+=x*x*w;wtotal+=w
        if not ok or not bottom>0:continue
        K=-top/bottom;curv=abs(K)/abs(kappa);bound=curv*ball(D)
        if K<-2 and bound>10:
            print(json.dumps(dict(source_sha256=EXPECTED,precision=ctx.prec,quadrant_cells=n,
                  tested_angle_pi_multiple=str(Q(ix,2*num_angles)),Gauss_interval=K.str(18),
                  waist_curvature_interval=kappa.str(18),circumference_radius_interval=(wtotal/n).str(18),required_meridional_curvature=curv.str(18),
                  exact_diameter_lower=str(D),diameter_lower_decimal=float(D),exact_waist_axis_gap=str(gap),
                  required_kappa_times_diameter_lower=bound.lower().str(18),K_is_below_minus_two=True,
                  abs_point_curvature_below_one_fifth=True,incompatible_with_one_tenth_reach=True)),flush=True);return
    raise ArithmeticError('interval criterion not resolved at the configured grid cap')
if __name__=='__main__':main()
