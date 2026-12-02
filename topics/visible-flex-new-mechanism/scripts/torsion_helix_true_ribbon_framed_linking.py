"""Certify the spatial linking of the two genuine Frenet ribbon edges from their addressed integer cloud."""
import argparse
from fractions import Fraction as Q
from hashlib import sha256
import json
from math import isqrt
from pathlib import Path
import time
import numpy as np
from flint import arb

CLOUD='2d41d7d918d4fde56076d3cf0e2777ba607b1da60c10bd403883f9b371706732'
CORE='58e42bef4b9727835b7eabe0c9f78967de39a24ecfcdd227b35b7e9a4a7b40ad'

def sha(p):return sha256(Path(p).read_bytes()).hexdigest()
def lowroot(v):
    k=1<<46
    return Q(isqrt((v.numerator*k*k)//v.denominator),k)
def uproot(v):
    k=1<<46;a=lowroot(v)
    return a+int(a*a<v)*Q(1,k)
def cross(a,b):return a[0]*b[1]-a[1]*b[0]
def sign(v):return int(v>0)-int(v<0)
def rd(a,d):return (a+d//2)//d

def crossing(loop0,loop1,direction):
    P,Q0,D=direction;lines=[];n=len(loop0)
    for h,loop in enumerate((loop0,loop1)):
        xy=[(D*int(a)-P*int(c),D*int(b)-Q0*int(c),int(c)) for a,b,c in loop]
        for i,v in enumerate(xy):
            w=xy[(i+1)%n];a=(w[0]-v[0],w[1]-v[1])
            if not any(a):return None,'edge projects to one point'
            lines.append((min(v[0],w[0]),max(v[0],w[0]),min(v[1],w[1]),max(v[1],w[1]),h,i,v,a,w[2]-v[2]))
    lines.sort(key=lambda x:(x[0],x[2],x[4],x[5]));active=[];locations=set();sw=0;selfc=inter=0;witness=[]
    for cur in lines:
        xmin,xmax,ymin,ymax,h,i,a,u,dz=cur
        active=[q for q in active if q[1]>=xmin]
        for old in active:
            if old[3]<ymin or ymax<old[2]:continue
            _,_,_,_,g,j,b,v,ez=old
            den=cross(u,v);adj=(h==g and (i-j)%n in (1,n-1))
            if adj:
                if not den:return None,'adjacent segments are collinear in the projected diagram'
                continue
            gap=(b[0]-a[0],b[1]-a[1]);h1=cross(gap,v);h2=cross(gap,u)
            if not den:
                if not h2:return None,'collinear projected segments with overlapping coordinate boxes'
                continue
            ds=sign(den);d=ds*den;t=ds*h1;z=ds*h2
            if min(t,z)<0 or max(t,z)>d:continue
            if not 0<t<d or not 0<z<d:return None,'nonneighboring projection hits an endpoint'
            key=(Q(a[0]*d+t*u[0],d),Q(a[1]*d+t*u[1],d))
            if key in locations:return None,'three or more projected branches meet'
            locations.add(key)
            depth=d*(a[2]-b[2])+t*dz-z*ez
            if not depth:return None,'two projected branches meet at the same spatial depth'
            if h==g:selfc+=1;continue
            # Exchanging the order of both strands reverses both signs.
            term=ds*sign(depth);sw+=term;inter+=1
            if len(witness)<12:witness.append([h,i,g,j,term])
        active.append(cur)
    if sw%2:raise ArithmeticError('Regular closed oriented diagram has an odd signed intercomponent count')
    return dict(direction=list(direction),signed_intercomponent_count=sw,absolute_linking_number=abs(sw)//2,
        intercomponent_crossings=inter,self_crossings=selfc,all_double_points=len(locations),example_crossing_signs=witness),None

def main():
    ap=argparse.ArgumentParser(description=__doc__)
    for k in ('cloud','core-return','output'):ap.add_argument('--'+k,required=True)
    ap.add_argument('--stride',type=int,default=4);o=ap.parse_args();out=Path(o.output);out.mkdir(parents=True,exist_ok=True)
    start=time.perf_counter_ns();ret=dict()
    def save():
        ret['science_ns']=time.perf_counter_ns()-start
        (out/'return.json').write_text(json.dumps(ret,sort_keys=True,separators=(',',':'))+'\n')
    try:
        if sha(o.cloud)!=CLOUD or sha(o.core_return)!=CORE:raise ArithmeticError('Expected the addressed genuine rank-four ribbon and certified root')
        core=json.loads(Path(o.core_return).read_text());K=Q(4)
        if not core['true_band_embedding']['embedded_ribbon_proved'] or not arb(core['true_band_embedding']['kappa_abs_upper'])<4:raise ArithmeticError('The required K<4 core certificate is absent')
        with np.load(o.cloud,allow_pickle=False) as v:
            ns=int(v['ns']);nu=int(v['nu']);U=int(v['grid_denominator']);L=4*Q.from_float(float(v['quarter_length']))
            r=Q.from_float(float(v['support_radius']));w=Q(*map(int,v['halfwidth_fraction']))
            d=int(v['error_denominator']);ec=Q(int(v['center_node_error_numerator']),d);en=Q(int(v['normal_node_error_numerator']),d)
            if str(v['core_summary_sha256'])!=CORE or o.stride<1 or ns%o.stride or ns//o.stride<240:raise ArithmeticError('Invalid addressed stride or source')
            C=v['centers_grid'].reshape(ns,nu,3)[::o.stride][:,[0,-1]]
            N=v['normals_grid'].reshape(ns,nu,3)[::o.stride][:,[0,-1]]
        k=1<<24;rh=round(r*k)
        if U>1<<28 or np.max(abs(N))>2*U or np.max(abs(C))>3*U:raise ArithmeticError('Unsafe integer scale for edge reconstruction')
        polygon=C+rd(rh*N,k);m=len(polygon);ds=L/m;speed=uproot(1+w*w)
        nodeerr=ec+r*en+abs(r-Q(rh,k))*(1+en)+Q(1,U)
        curveerr=nodeerr+(K*speed+w)*ds**2/8
        gamma=rd(polygon[:,0]+polygon[:,1],2);eg=nodeerr+Q(1,U)
        extent=max(map(int,np.ptp(gamma,axis=0)))
        if 3*extent**2>=2**63:raise ArithmeticError('Overflow in the true core far-pair distance')
        a=Q(1,4);t=(a-ds)/ds;first=max(1,-((-t.numerator)//t.denominator));far=None;arg=None
        for step in range(first,m//2+1):
            dx=gamma-np.roll(gamma,-step,axis=0);sq=np.sum(dx*dx,axis=1);j=int(np.argmin(sq));p=int(sq[j])
            if far is None or p<far:far=p;arg=[j,(j+step)%m]
        fartrue=lowroot(Q(far,U*U))-2*eg-ds
        sep=min(2*w-speed*w/2,(w/2)*(1-K*K*a*a/6-w),fartrue-2*w)
        if sep<=2*curveerr:raise ArithmeticError('The true edges are not separated throughout the straight polygon homotopy')
        ret.update(cloud_sha256=CLOUD,core_return_sha256=CORE,vertices_per_edge=m,halfwidth=str(w),
            true_pair_separation_lower=str(sep),polygon_approximation_each_edge_upper=str(curveerr),
            homotopy_intercomponent_separation_lower=str(sep-2*curveerr),far_center_lower=str(fartrue),far_grid_pair=arg,
            checked_projection_failures=[])
        save()
        slopes=[(0,0,1),(1,0,1),(0,1,1),(1,2,3),(-2,3,5),(3,4,7),(7,-3,11),(5,9,13)]
        slopes.extend((i*i-2*i+3,3*i+1,i*i+2*i+9) for i in range(2,65))
        for d in slopes:
            ans,why=crossing(polygon[:,0],polygon[:,1],d)
            if ans is not None:
                ret.update(regular_diagram=ans,essential_core_proved_for_every_oriented_torus_containing_this_ribbon=ans['absolute_linking_number']>0,
                    scope='The linking number is rigorous for the actual two Frenet edges. A zero value is inconclusive for whether their longitude is essential on a particular surface.')
                save();print('TRUE_FRAMED_RIBBON_LINKING_RETURN '+json.dumps(ret,sort_keys=True),flush=True);break
            ret['checked_projection_failures'].append([list(d),why])
        else:save();raise ArithmeticError('All tested rational projection directions were degenerate')
    finally:print('TRUE_FRAMED_RIBBON_LINKING_SCIENCE_NS',time.perf_counter_ns()-start,flush=True)

if __name__=='__main__':main()
