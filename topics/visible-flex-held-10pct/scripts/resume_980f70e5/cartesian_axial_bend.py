"""Certify a variable bending of the two material symmetry meridians to their complete cap two-jets."""
import argparse
from fractions import Fraction as Q
import hashlib
import json
from pathlib import Path
import numpy as np

from cartesian_axis_collar import field_data,quintic,shoulder_node
from cartesian_rim_registration import iv,number,vmax

one=iv.exact(1.);zero=iv.exact(0.)


def sha(p):return hashlib.sha256(p.read_bytes()).hexdigest()
def read(p):return json.loads(p.read_bytes())
def dot(u,v):return iv.add(iv.mul(u[0],v[0]),iv.mul(u[1],v[1]))
def cross(u,v):return iv.sub(iv.mul(u[0],v[1]),iv.mul(u[1],v[0]))
def cmul(u,v):return iv.sub(iv.mul(u[0],v[0]),iv.mul(u[1],v[1])),iv.add(iv.mul(u[1],v[0]),iv.mul(u[0],v[1]))
def qarray(xs):
    return (np.asarray([number(x)[0] for x in xs]),np.asarray([number(x)[1] for x in xs]))


def model(knots,coords,idx,sub,terminal):
    lo=knots[idx];w=number(knots[-1]-lo);kn=knots[idx:];N=len(kn)-1
    local=np.arange(sub,dtype=float)/sub,np.arange(1,sub+1,dtype=float)/sub
    def expand(a):return tuple(np.repeat(np.asarray(z)[:,None],sub,axis=1) for z in a)
    h=expand(qarray([v-u for u,v in zip(kn,kn[1:])]))
    s=iv.div(iv.add(expand(qarray([v-lo for v in kn[:-1]])),iv.mul(h,local)),w)
    scale=iv.scale(h,1/sub);omt=iv.sub(one,s);t2=iv.square(s);a=iv.mul(t2,iv.square(omt))
    fre=iv.sub(iv.scale(s,2.),one);b=iv.mul(a,fre)
    H=iv.mul(t2,iv.sub(iv.exact(3.),iv.scale(s,2.)));L=iv.neg(iv.mul(t2,omt))
    Hs=iv.div(iv.scale(iv.mul(s,omt),6.),w);Ls=iv.mul(s,iv.sub(iv.scale(s,3.),iv.exact(2.)))
    As=iv.div(iv.scale(iv.mul(iv.mul(s,omt),iv.neg(fre)),2.),w)
    Bs=iv.add(iv.mul(As,fre),iv.div(iv.scale(a,2.),w))
    f=[]
    for d in range(2):
        cc=[]
        for j in range(N):
            width=kn[j+1]-kn[j];c=quintic(coords[idx+j][d],coords[idx+j+1][d],width)
            cc.append([i*c[i]/width for i in range(1,6)])
        ca=[expand(qarray([row[i] for row in cc])) for i in range(5)]
        p=ca[-1]
        for v in ca[-2::-1]:p=iv.add(iv.mul(p,local),v)
        f.append(p)
    V,acc=terminal
    T=[number(coords[-1][d][1]) for d in (0,1)];dd=[number(coords[-1][d][2]) for d in (0,1)]
    a2=dot(V,V);b2=dot(T,T);va=iv.sqrt(a2);vb=iv.sqrt(b2)
    lam=iv.div(va,vb)
    ld=iv.mul(lam,iv.sub(iv.div(dot(V,acc),a2),iv.div(dot(T,dd),b2)))
    qe=iv.div(cross(T,V),iv.add(iv.mul(va,vb),dot(T,V)))
    qd=iv.scale(iv.mul(iv.add(one,iv.square(qe)),iv.sub(iv.div(cross(V,acc),a2),iv.div(cross(T,dd),b2))),.5)
    ldiff=iv.add(iv.mul(iv.sub(lam,one),H),iv.mul(iv.mul(ld,w),L))
    start=iv.add(iv.mul(qe,H),iv.mul(iv.mul(qd,w),L))
    start_s=iv.add(iv.mul(qe,Hs),iv.mul(qd,Ls))
    def integral(arr):
        h=iv.mul(arr,scale)
        return iv.interval_sum_terms((h[0].ravel(),h[1].ravel()),0)
    def eval_rows(u,need_J=False):
        q=iv.add(start,iv.add(iv.mul(u[0],a),iv.mul(u[1],b)))
        q2=iv.square(q);den=iv.add(one,q2)
        twice=iv.div(iv.scale(iv.add(one,ldiff),2.),den)
        if need_J:
            # d/dq (1-q^2+2iq)/(1+q^2).
            pref=iv.div(twice,den)
            z=cmul(f,(iv.mul(pref,iv.scale(q,-2.)),iv.mul(pref,iv.sub(one,q2))))
            return [[integral(iv.mul(z[i],shape)) for shape in (a,b)] for i in (0,1)]
        t=cmul(f,(iv.sub(ldiff,iv.mul(twice,q2)),iv.mul(twice,q)))
        return [integral(x) for x in t]
    def bounds(u):
        q=iv.add(start,iv.add(iv.mul(u[0],a),iv.mul(u[1],b)))
        qp=iv.add(start_s,iv.add(iv.mul(u[0],As),iv.mul(u[1],Bs)))
        return vmax(q),vmax(qp),vmax(ldiff)
    return eval_rows,bounds


def main():
    ap=argparse.ArgumentParser(description=__doc__)
    for name in ('field','geometry','tensor','axis','shoulder-summary','physical','out'):
        ap.add_argument('--'+name,type=Path,required=True)
    ap.add_argument('--sub',type=int,default=128)
    args=ap.parse_args();sub=args.sub;assert sub>=8 and not sub&(sub-1)
    ax=read(args.axis);sh=read(args.shoulder_summary);phys=read(args.physical)
    assert ax['field']==sh['field']==sha(args.field) and ax['tensor']==sh['tensor']==sha(args.tensor)
    assert ax['geometry']==sha(args.geometry) and ax['physical_metric']==sha(args.physical)==sh['certificates']['physical']
    f,_,_,r,jets,mean,hsha=field_data(args.field,args.geometry);W=Q(f['W'].item())
    with np.load(args.tensor) as ds:
        knots=list(map(Q,ds['knots']));sj=ds['jets'];odd=ds['odd'];even=ds['even']
        rs=Q(ds['radius_jets'][1,0,-1]);assert ds['radius_jets'][2,0,-1]==0 and knots[-241]>ds['lift_width']
    eps=Q(sh['physical_metric_upper']);oldK=Q(sh['strict_principal_curvature_upper'])
    hp=min(map(Q,phys['profile']['coordinate_derivative_interval']))
    hp_max=max(map(Q,phys['profile']['coordinate_derivative_interval']))
    vmin=Q(iv.sqrt(number((1-eps)*hp**2))[0]);rows=[]
    for j,row in enumerate(ax['symmetry_axes']):
        i0=len(knots)-241
        # Centers only seed the certified 2x2 contraction; every residual and Jacobian is reassembled.
        center=([.0012683651291229372,.011495508447271686] if j==0 else [-.0031128001707922018,-.01028947452389113])
        signs=[1 if j==0 else (-1)**(int(k)//2) for k in even]
        height=[sum(Q(x)*s for x,s in zip(q[-1],signs,strict=True)) for q in jets]
        p=W+Q(mean[0][-1])+height[1];pr=Q(mean[1][-1])+height[2];A=iv.sqrt(number(1+W*W-p*p))
        cp=(iv.mul(A,number(rs)),number(-p*rs))
        ca=(iv.div(number(-p*pr*rs**2),A),number(-pr*rs**2))
        coords=[None]*i0+[shoulder_node(sj,odd,even,j,k) for k in range(i0,len(knots))]
        evaluate,bounds=model(knots,coords,i0,sub,(cp,ca))
        u0=list(map(iv.exact,center))
        J=evaluate(u0,True)
        midpoint=np.array([[(v[0]+v[1])/2 for v in rr] for rr in J])
        B=np.linalg.inv(midpoint)
        assert Q(B[0,0])*Q(B[1,1])!=Q(B[0,1])*Q(B[1,0])
        J0=evaluate(u0);target=[tuple(row[k]) for k in ('delta_xy_axis','delta_height_mean_aligned')]
        F0=[iv.sub(y,v) for y,v in zip(J0,target)]
        best=None
        for rh in (1e-5,3e-5,1e-4,3e-4,1e-3):
            radii=[rh/4,rh];U=[iv.add(c,(-h,h)) for c,h in zip(u0,radii)]
            d=evaluate(U,True);radii_iv=list(map(iv.exact,radii))
            err=[];norms=[]
            for k in range(2):
                b=list(map(iv.exact,B[k]));base=vmax(dot(b,F0));n=zero
                for l in range(2):
                    m=iv.sub(iv.exact(float(k==l)),dot(b,[d[0][l],d[1][l]]))
                    n=iv.add(n,iv.mul((0.,vmax(m)),radii_iv[l]))
                err.append(float(iv.up(base+n[1])));norms.append(float(iv.div(n,radii_iv[k])[1]))
            if all(e<h for e,h in zip(err,radii)) and max(norms)<1:
                best=(U,radii,err,norms);break
        if best is None:raise ArithmeticError(('No validated two-dimensional box',j,err,radii,norms,F0))
        U,radii,err,norms=best;ma,dq,ls=map(Q,bounds(U))
        assert ls<1
        metric=max((1+eps)*(1+ls)**2-1,1-(1-eps)*(1-ls)**2)
        # The original reflection meridian is a normal section; its curvature is at most oldK.
        K=(oldK+2*dq/vmin)/(1-ls)
        vmax_sh=Q(iv.sqrt(number((1+eps)*hp_max**2))[1])
        displ=(knots[-1]-knots[-241])*vmax_sh*(ls+2*ma*(1+ls))
        support=Q(sh['support_lower'])-displ-Q(sh['shoulder_diameter_upper'])*ma
        assert metric<Q(1,10**6) and K<Q(335,100) and support>Q(100,335)
        rows.append(dict(axis=row['angle'],parameters=list(map(float,center)),radii=radii,
                         interval_Newton_image_from_center_upper=err,scaled_contraction_row_norm_upper=norms,
                         half_angle_tangent_upper=float(iv.up(float(ma))),half_angle_tangent_s_upper=float(iv.up(float(dq))),
                         relative_speed_adjustment_upper=float(iv.up(float(ls))),axis_metric_error_upper=float(iv.up(float(metric))),
                         meridian_curvature_upper=float(iv.up(float(K))),outward_meridian_support_lower=float(iv.dn(float(support))),
                         meridian_displacement_upper=float(iv.up(float(displ))),end_position_enclosure=target))
    out=dict(field=ax['field'],tensor=ax['tensor'],geometry=ax['geometry'],source=sha(Path(__file__)),axes=sha(args.axis),
             physical=sha(args.physical),shoulder_summary=sha(args.shoulder_summary),physical_jets=hsha,
             shoulder_spans=240,boxes_per_span=sub,start=str(knots[-241]),width=str(knots[-1]-knots[-241]),
             meridians=rows,scope='Two independent planar material curves have the original inner endpoint two-jet and the complete cap outer endpoint two-jet, with certified physical radial speeds and curvatures. The intervening angular field and its area metric, mixed second derivative and global embedding are separate.')
    args.out.parent.mkdir(parents=True,exist_ok=True);args.out.write_text(json.dumps(out,indent=2,allow_nan=False)+'\n')
    print(json.dumps(rows))
if __name__=='__main__':main()
