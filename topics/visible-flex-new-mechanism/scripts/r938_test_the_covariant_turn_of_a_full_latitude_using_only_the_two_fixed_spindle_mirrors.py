"""Enclose the material-frame displacement of every complete quarter latitude between the fixed mirrors."""
import argparse
import hashlib
import json
from fractions import Fraction as F
from pathlib import Path
import time

import numpy as np
from flint import arb, ctx, fmpq
import r938_enclose_every_registered_quarter_chord_between_the_two_closed_spindle_mirrors as exact


def ar(x):
    if isinstance(x, F):
        return arb(fmpq(x.numerator,x.denominator))
    return arb(x)


def bounds(poly):
    return ar(min(poly)).union(ar(max(poly)))


def norm(x):
    zero=arb(0)
    lo=sum(max(zero,abs(v).lower())**2 for v in x).sqrt()
    hi=sum(abs(v).upper()**2 for v in x).sqrt()
    return lo.union(hi)


def dot(a,b):
    return sum(x*y for x,y in zip(a,b,strict=True))


def state(P,V,acc,theta,position,normal_curvature):
    st=[angle.sin() for angle in theta];ct=[angle.cos() for angle in theta]
    (r0,z0),(r1,z1)=position
    delta=[-r0,r1,z1-z0]
    tangent=[-st[0],st[1],ct[1]-ct[0]]
    residual=[t-(V/P)*d for t,d in zip(tangent,delta,strict=True)]
    normals=[[ct[0],ar(0),-st[0]],[ar(0),ct[1],-st[1]]]
    return P,-acc/P,residual,normals,delta,normal_curvature


def frozen_cells(z,depth):
    ref=json.loads(str(z['rational_radius_definition']));data=json.loads(str(z['data']))
    L=exact.fraction(z['L']);knots=[L*exact.fraction(x) for x in z['spans']];n=len(knots)
    c=[[exact.fraction(x) for x in q] for q in z['long_short_carriers']]
    a=list(map(F,ref['a']));w=list(map(exact.fraction,z['weights_w']))
    b=np.asarray(z['coefficients'])[n:3*n].reshape(2,n)
    left=data['ports'][0]
    angle=[exact.fraction(k['angle']) for k in left]
    pos=[[ar(exact.fraction(x)) for x in k['position']] for k in left]
    p,v=F(ref['p0']),F(ref['v0']);out=[]
    diam=(2*ar(exact.fraction(z['height']))).lower()
    for j,H in enumerate(np.diff(np.array(knots,dtype=object))):
        h=H/(1<<depth);c0,c1=[q[j:j+2] for q in c]
        acc=exact.product(exact.product(w[j:j+2],c0),exact.product(c1,a[j:j+2]))
        V=exact.integral(acc,v,H);P=exact.integral(V,p,H);p,v=P[-1],V[-1]
        pieces=[exact.parts(k,depth) for k in (P,V,acc)]
        for i,ci in enumerate((c0,c1)):
            rate=exact.product(exact.product(w[j:j+2],ci),[exact.fraction(x) for x in b[i,j:j+2]])
            theta=exact.integral(rate,angle[i],H);angle[i]=theta[-1]
            pieces.extend((exact.parts(theta,depth),exact.parts(rate,depth)))
        for k,(pc,vc,ac,t0,f0,t1,f1) in enumerate(zip(*pieces,strict=True)):
            if min(pc)<=0:raise ArithmeticError('Nonpositive radius enclosure')
            midangle=[];midpos=[];wholepos=[];nextpos=[]
            for i,(t,f) in enumerate(((t0,f0),(t1,f1))):
                half,other=exact.split(t);arc=ar(half[-1]);midangle.append(arc)
                force=ar(max(map(abs,f)));fder=ar(max((len(f)-1)*abs(y-x)/h for x,y in zip(f[:-1],f[1:],strict=True)))
                # The second derivative of either unit tangent component has magnitude <= |theta''|+theta'^2.
                err=(fder+force**2)/24;dh=ar(h/2)
                def march(origin,center):
                    er=err*dh**3
                    return [x+dh*speed+(-er).union(er) for x,speed in zip(origin,(center.sin(),center.cos()),strict=True)]
                mid= march(pos[i],ar(exact.split(half)[0][-1]))
                midpos.append(mid);nextpos.append(march(mid,ar(exact.split(other)[0][-1])))
                # Every interior point is at most h/2 (unit material speed) from the middle.
                wholepos.append([x+(-dh).union(dh) for x in mid])
                diam=max(diam,(2*norm(mid)).lower())
            s=knots[j]+(k+F(1,2))*h
            midstate=state(*[ar(exact.split(q)[0][-1]) for q in (pc,vc,ac)],midangle,midpos,ar(exact.split(f0)[0][-1]))
            wholestate=state(*map(bounds,(pc,vc,ac)),[bounds(t0),bounds(t1)],wholepos,bounds(f0))
            out.append((j,k,s,midstate,wholestate))
            pos=nextpos
    if p!=F(ref['p1']) or v!=F(ref['v1']):raise ArithmeticError('Radius end moments changed')
    return out,diam


def raw_capacity(st,B):
    P,K,R,N=st[:4]
    return ((arb.pi()*P/4)*(B-K/B)-norm(R),B**2-abs(K))


def upper_projection(a,st,B,parts):
    P,K,R,N=st[:4];length=arb.pi()*P/2
    e=[ar(F.from_float(float(x))) for x in a];d=norm(e);e=[x/d for x in e]
    dots=[abs(dot(e,n)).upper() for n in N]
    slope=(B*length).upper()
    # min(1,dot0+slope*t,dot1+slope*(1-t)) is concave. Midpoint sums enclose its integral from above.
    total=ar(0)
    for j in range(parts):
        k=ar(F(2*j+1,2*parts))
        total+=min(ar(1),(dots[0]+slope*k).upper(),(dots[1]+slope*(1-k)).upper())
    cap=(length*max(ar(0),((B-K/B)/2).upper())*total/parts).upper()
    return (abs(dot(e,R))-cap).lower()


def operator_lower(first,second):
    # The positive square root of the larger eigenvalue of the two-column Gram.
    a=norm(first)**2;b=norm(second)**2;cross=dot(first,second)
    sep=norm([a-b,2*cross])
    value=((a+b+sep)/2).lower()
    return max(ar(0),value).sqrt().lower()


def paired_defect(st,B):
    P,K,R,N,delta,f=st
    length=arb.pi()*P/2
    D=(B-K/B)/2
    nchange=[v-u for u,v in zip(*N,strict=True)]
    if not D>0:return None
    if K>0:
        signs=(1,) if f>0 else (-1,) if f<0 else (1,-1)
        ans=[]
        for sign in signs:
            c=sign*(B+K/B)/2
            ncol=[v+c*d for v,d in zip(nchange,delta,strict=True)]
            ans.append(((operator_lower(ncol,R)-D*length)/D).lower())
        return min(ans)
    # For arbitrary K the columns N_l and m N are orthogonal; their respective
    # bounds are B and D. Normalize by those positive bounds before integration.
    return (operator_lower([x/B for x in nchange],[x/D for x in R])-length).lower()


def read_budget(cells,B,opt):
    gap=None;point=None;gauss=None;best=None;paired=None
    for j,k,s,center,cell in cells:
        gm,gk=raw_capacity(cell,B);pm,pk=raw_capacity(center,B)
        ident=[j,k,str(s)]
        if gap is None or gm.lower()<gap[0]:gap=(gm.lower(),ident)
        if gauss is None or gk.lower()<gauss[0]:gauss=(gk.lower(),ident)
        if point is None or pm.upper()<point[0]:point=(pm.upper(),ident)
        pair=paired_defect(center,B)
        if pair is not None and (paired is None or pair>paired[0]):paired=(pair,ident)
        P,K,R,N=center[:4]
        float_r=np.array([float(x.mid()) for x in R]);rn=np.linalg.norm(float_r)
        directions=[np.asarray(row,float) for row in ((1,0,0),(0,1,0),(0,0,1))]
        if rn>0:directions.append(float_r/rn)
        # Propose additional directions in the plane of the two endpoint normals and of R.
        normals=np.array([[float(x.mid()) for x in n] for n in N])
        plane=np.cross(normals[0],normals[1])
        for vec in (plane,float_r@plane*plane,float_r-(float_r@normals[0])*normals[0],
                    float_r-(float_r@normals[1])*normals[1]):
            length=np.linalg.norm(vec)
            if length>1.e-12:directions.append(vec/length)
        for direction in directions:
            value=upper_projection(direction,center,B,opt['panels'])
            if best is None or best[0]<value:best=(value,ident,direction.tolist())
    def rep(pair):
        return dict(bound=str(pair[0]),value=float(pair[0]),span_and_physical_midpoint=pair[1])
    # A positive lower cell margin pays the scalar condition everywhere. The projected family is used only for exclusion.
    return dict(B_upper=str(B),B_numeric=float(B),cells=len(cells),
        norm_margin_all=rep(gap),norm_margin_point_upper=rep(point),gauss_margin_all=rep(gauss),
        projected_defect_point_lower={**rep(best),'direction':best[2]},
        coupled_normal_and_tangent_defect_point_lower=None if paired is None else rep(paired),
        scalar_condition_proved_everywhere=bool(gap[0]>=0 and gauss[0]>=0),
        physical_exclusion=bool(point[0]<0 or best[0]>0 or (paired is not None and paired[0]>0) or
            any((B**2-abs(row[3][1])).upper()<0 for row in cells)))


def main():
    parser=argparse.ArgumentParser();parser.add_argument('--config',type=Path,required=True)
    parser.add_argument('--parent',type=Path,required=True);parser.add_argument('--out',type=Path,required=True)
    args=parser.parse_args();cfg=json.loads(args.config.read_text());args.out.mkdir(exist_ok=True)
    name=cfg['files'][0];path=args.parent/name['name']
    assert path.stat().st_size==name['bytes'] and hashlib.sha256(path.read_bytes()).hexdigest()==name['sha256']
    start=time.perf_counter_ns();ctx.prec=cfg['operator']['precision_bits']
    if cfg['operator']['panels']<1 or cfg['operator']['depth']<0:raise ValueError('Invalid enclosure resolution')
    with np.load(path,allow_pickle=False) as archive:cells,diam=frozen_cells(archive,cfg['operator']['depth'])
    result=dict(source_field=name,diameter_lower=str(diam),diameter_numeric=float(diam),
        dynamic=read_budget(cells,(10/diam).upper(),cfg['operator']),
        quarter_unit=read_budget(cells,ar(4),cfg['operator']),
        scope='An exact mathematical pair of symmetric mirror curves starts from the stored dyadics and follows the stored polynomials, together with the two poles at the stored heights. No fitted free surface occurs in this necessary condition.',
        inner_ns=time.perf_counter_ns()-start,status='complete')
    (args.out/'summary.json').write_text(json.dumps(result,allow_nan=False)+'\n')
    print('DIRECTED_FRAME_BALANCE',json.dumps(result,allow_nan=False),flush=True)


if __name__=='__main__':main()
