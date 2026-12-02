"""Integrate the two actual cap symmetry rays and test the varying Hermite repair against the original shoulder metric."""
import argparse
from fractions import Fraction as Q
import json
from math import comb
from pathlib import Path
import sys
import mpmath as mp
import numpy as np

HERE=Path(__file__).resolve().parent
sys.path.extend([str(HERE.parent),str(HERE.parent/'resume_a1252693/geometry')])
from affine_macro_cartan import field_data
from affine_macro_polynomials import atoms,background,restricted,scalar_range
from affine_macro_model import SUPPORT
from annulus_lobatto import fl
from bernstein_laurent import Poly,mean_slope
from cartesian_rim_collar_budget import atlas_check,down,up,sha,read

UNIT=1<<150

def floor(x):return Q(x*UNIT//1,UNIT)
def ceil(x):return -floor(-x)
def iv(x):
    x=Q(x);return mp.iv.mpf(x.numerator)/x.denominator

def pair(x):return [down(float(x.a)),up(float(x.b))]
def asiv(x):return mp.iv.mpf([iv(x[0]).a,iv(x[1]).b])


def node_height(jets,i,signs):
    return [sum(Q(v)*s for v,s in zip(a[i],signs,strict=True)) for a in jets]


def quintic(left,right,width):
    y,d,dd=left;z,e,ee=right
    b=width*d;c=width*width*dd/2;A=z-y-b-c;B=width*e-b-2*c;C=width*width*ee-2*c
    return (y,b,c,10*A-4*B+C/2,-15*A+7*B-C,6*A-3*B+C/2)


def derivative(c,x,width):
    return sum(j*c[j]*x**(j-1) for j in range(1,len(c)))/width


def integrate_axis(r,jets,means,control,capdir,signs):
    cur=read(capdir/'curvature.json');splice=read(capdir/'repaired-first-span.json')
    first=next(i for i,v in enumerate(r) if Q(v)>=Q(1,100000));r1=Q(r[1]);rf=Q(r[first]);R=Q(r[-1])
    assert Q(splice['frame_radius'])==r1 and rf<Q('0.000011')
    assert rf<min(Q(lo) for _,lo,hi in SUPPORT)
    # In the true inner common frame |u(r1)-r1|<=|u(r1)|+r1. Up to rf the unchanged
    # log background satisfies |w|<=3r, and the certified height perturbation slope <= C r.
    C=Q(cur['fr_correction_over_r']);micro=Q(splice['horizontal_radius_support'])+r1+(6*C+C*C)*rf**3/3
    lo=-micro;hi=micro;coeffs=[];coef=Q(1)
    for j in range(1,5):
        coef*=Q(1,2)-j+1;coef/=j;coeffs.append(coef)
    height=[node_height(jets,i,signs) for i in range(first,len(r))];max_z=Q(0);count=0
    for i in range(first,len(r)-1):
        l,u=Q(r[i]),Q(r[i+1]);d=u-l
        h=Poly.rational([[v] for v in quintic(height[i-first],height[i-first+1],d)])
        v=mean_slope(means,i,d)+h.radial_derivative(d)
        for a,b in atoms(l,u):
            width=b-a;vv=restricted(v,(a-l)/d,width/d);w,_=background(a,b,fl.K,R,control)
            z=vv*(w*(-2)+vv*(-1));zl,zh=scalar_range(z);mx=max(abs(zl),abs(zh));max_z=max(mx,max_z);assert mx<Q(1,4)
            # Local power coefficients are rounded to dyadics with an L1 bound for the variance z.
            # The derivative of sqrt(1+z) is <1 on this enlarged local range.
            true=[Q(v0[0],z.den) for v0 in z.a];words=[v0*UNIT//1 for v0 in true]
            e=sum(v0-Q(v1,UNIT) for v0,v1 in zip(true,words));bound=mx+e;assert bound<Q(1,4)
            p0=np.asarray(words,dtype=object);power=np.array([1],dtype=object);den=1;middle=Q(0)
            for cj in coeffs:
                power=np.convolve(power,p0);den*=UNIT
                middle+=cj*sum(Q(int(v0),den*(j+1)) for j,v0 in enumerate(power))
            error=e+bound**5/(1-bound)
            lo=floor(lo+width*(middle-error));hi=ceil(hi+width*(middle+error));count+=1
    return asiv((R+lo,R+hi)),dict(regular_atoms=count,max_abs_radicand_change=up(max_z),micro_position_error=up(micro),regular_start=str(rf))


def shoulder_node(jets,odd,even,axis,index):
    n=len(odd);iz=2*n
    sign_xy=[1 if axis==0 else (-1)**((int(k)-1)//2) for k in odd]
    sign_z=[1 if axis==0 else (-1)**(int(k)//2) for k in even]
    shift=axis*n
    return ([sum(Q(v)*s for s,v in zip(sign_xy,row[shift:shift+n,index],strict=True)) for row in jets],
            [Q(row[iz,index])+sum(Q(v)*s for s,v in zip(sign_z,row[iz+1:,index],strict=True)) for row in jets])


def main():
    p=argparse.ArgumentParser(description=__doc__)
    for n in ('field','geometry','cap','registration','shoulder-dir','out'):p.add_argument('--'+n,type=Path,required=True)
    a=p.parse_args();mp.iv.dps=75;s=a.shoulder_dir;reg=read(a.registration);cap=read(a.cap/'cap.json');physical=read(s/'physical.json')
    assert sha(a.cap/'cap.json')==reg['cap'] and sha(a.field)==reg['field']==cap['field'] and sha(a.geometry)==cap['geometry']
    assert sha(s/'tensor.npz')==reg['tensor'] and read(s/'geometry.json')['data_sha256']==reg['tensor']
    assert sha(a.cap/'curvature.json')==cap['curvature'] and sha(a.cap/'repaired-first-span.json')==cap['splice']
    R,E,rs,atlas=atlas_check(s/'tensor.npz',s/'physical.json',s/'fixed-target.json');W=Q(read(s/'fixed-target.json')['physical_cut']['backgroundSlope'])
    f,cells,controls,r,jets,means,hsha=field_data(a.field,a.geometry);assert hsha==reg['physical_height_jets'] and Q(r[-1])==R
    # The micro log and polynomial continuation bound used for the short omitted piece.
    assert max(abs(coef) for _,_,cc in cells for coef in cc)<3 and fl.K<3
    with np.load(s/'tensor.npz') as tensor:
        tj=tensor['jets'];odd=tensor['odd'];even=tensor['even'];knots=list(map(Q,tensor['knots']));lift=Q(float(tensor['lift_width']))
    sx=knots[-1];axes=[];gscale=physical['profile']['coordinate_derivative_interval'];gss=asiv(list(map(Q,gscale)))**2
    B=(list(map(Q,(0,0,0,10,-15,6))),list(map(Q,(0,0,0,-4,7,-3))),[Q(0),Q(0),Q(0),Q(1,2),Q(-1),Q(1,2)])
    for axis in (0,1):
        signs=[1 if axis==0 else (-1)**(j+1) for j in range(len(even))]; sh=[shoulder_node(tj,odd,even,axis,i) for i in range(len(knots))]
        hh,stats=integrate_axis(r,jets,means,controls,a.cap,signs);v=node_height(jets,-1,signs)
        pz=W+Q(means[0][-1])+v[1];pr=Q(means[1][-1])+v[2];speed=mp.iv.sqrt(iv(E-pz*pz));dxa=iv(-pz*pr)/speed
        horiz,vert=sh[-1];z0=-v[0]-(vert[0]-Q(tj[0,2*len(odd),-1]))
        dsxy=[hh-iv(horiz[0]),iv(rs)*speed-iv(horiz[1]),iv(rs**2)*dxa-iv(horiz[2])]
        dsz=[iv(z0),iv(-rs*pz-vert[1]),iv(-rs**2*pr-vert[2])]
        tr, tz=iv(horiz[1]/rs),iv(vert[1]/rs);norm=mp.iv.sqrt(tr**2+tz**2)
        tan=(dsxy[0]*tr+dsz[0]*tz)/norm;nr=(-dsxy[0]*tz+dsz[0]*tr)/norm
        samples=[]
        for count in (1,2,4,8,16,32,48,64,96,128,160,196):
            start=knots[-1-count];width=sx-start;assert start>lift
            box=[]
            for j in range(1,16):
                t=Q(j,16);x=start+width*t;k=int(np.searchsorted(knots,x,side='right'))-1
                dd=knots[k+1]-knots[k];local=(x-knots[k])/dd
                vv=[]
                for n,delta in enumerate((dsxy,dsz)):
                    base=derivative(quintic(sh[k][n],sh[k+1][n],dd),local,dd)
                    corr=sum(iv(width**k1*derivative(bj,t,width))*dv for k1,(bj,dv) in enumerate(zip(B,delta)))
                    vv.append(iv(base)+corr)
                defect=(vv[0]**2+vv[1]**2)/gss-1
                box.append((max(0.,down(max(float(defect.a),-float(defect.b)))),j,pair(defect)))
            lower,index,worst=max(box)
            samples.append(dict(last_spans=count,width=up(width),width_exact=str(width),fraction=f'{index}/16',radial_metric_defect_interval=worst,absolute_relative_defect_lower=lower))
        axes.append(dict(angle='0' if axis==0 else 'pi/2',cap_horizontal_coordinate=pair(hh),shoulder_horizontal_coordinate=str(horiz[0]),
            delta_xy_axis=pair(dsxy[0]),delta_height_mean_aligned=pair(dsz[0]),delta_position_shoulder_tangent=pair(tan),delta_position_shoulder_normal=pair(nr),
            integration=stats,quintic_collar_observations=samples))
    record=dict(field=reg['field'],cap=reg['cap'],geometry=reg['geometry'],tensor=reg['tensor'],registration=sha(a.registration),
        physical_metric=sha(s/'physical.json'),source=sha(Path(__file__)),symmetry_axes=axes,
        scope='Signed measurements for the two material symmetry rays and genuine interior radial-metric observations for the specified quintic shoulder repairs. A bound at a single ray and radius can exclude a repair; it cannot certify the full strip.')
    a.out.parent.mkdir(parents=True,exist_ok=True);a.out.write_text(json.dumps(record,indent=2,allow_nan=False)+'\n')
    for row in axes:print(row['angle'],row['delta_xy_axis'],row['delta_position_shoulder_tangent'],[(q['last_spans'],q['absolute_relative_defect_lower']) for q in row['quintic_collar_observations']],flush=True)


if __name__=='__main__':main()
