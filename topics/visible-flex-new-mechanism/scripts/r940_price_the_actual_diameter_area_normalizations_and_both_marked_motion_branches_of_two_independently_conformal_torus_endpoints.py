"""Directed initial diameter, area scales and both motion signs of two true transformed quintic torus endpoints."""
from fractions import Fraction
import numpy as np
from flint import arb
from certify_complete_areas_and_material_motion import gauss10,values,convolution
from certify_complete_areas_and_material_motion import ai,cross,isum,sum_axis,sqrtbox,fr,quadratic,at,moments
from forward_bounds import I,Spline,integer_diameter,mob,mob_bounds,radius,up,down
from time_dependent_material_clocks_of_frozen_section import mapped_endpoint,world_nodes
from direct_positive_harmonic_torus import SH,DEN,sparse_weights
from registered_harmonic_balanced import points
from geometry import Basis
from end_fixed_conformal import BDEN,coordinates

def transformed(x,b):
    b=np.asarray(b,object);x=np.asarray(x,object);v=x@x
    d=1-2*(b@x)+(b@b)*v
    if not d>0:raise ArithmeticError('endpoint pole')
    return [(xx-q*v)/d for xx,q in zip(x,b)]

def endpoint_area(P,b,sub=3):
    C=I(P/DEN);gauss=gauss10();lc=[];uc=[]
    dx=I(np.abs(np.roll(P,1,axis=0)-P).max(axis=(0,1)))/DEN
    dy=I(np.abs(np.roll(P,1,axis=1)-P).max(axis=(0,1)))/DEN
    pad=((dx+dy)/(2*sub)).h
    bb=isum(z.sq() for z in [b[k] for k in range(3)])
    for ix in range(sub):
        us=[((ix+x)/sub,w) for x,w in gauss]
        tx=[(convolution(C,0,values(u,SH[0],0)),convolution(C,0,values(u,SH[0],1)),ai(w)) for u,w in us]
        xmid=convolution(C,0,values(fr(Fraction(2*ix+1,2*sub)),SH[0],0))
        for iy in range(sub):
            ymid=convolution(xmid,1,values(fr(Fraction(2*iy+1,2*sub)),SH[1],0)).expand(pad)
            wb=1-2*isum(ymid[...,j]*b[j] for j in range(3))+bb*isum(ymid[...,j].sq() for j in range(3))
            if wb.l.min()<=0:raise ArithmeticError('endpoint area box crossed pole')
            S1=I(np.zeros((*SH,3)));S2=I(np.zeros(SH))
            for a,du,wu in tx:
                for u,w in gauss:
                    v=(iy+u)/sub
                    t1=convolution(du,1,values(v,SH[1],0));t2=convolution(a,1,values(v,SH[1],1))
                    n=cross(t1,t2);weight=wu*ai(w)
                    S1+=weight*n;S2+=weight*isum(n[...,k].sq() for k in range(3))
            l=sqrtbox(isum(S1[...,k].sq() for k in range(3)))/wb.sq()
            h=sqrtbox(S2)/wb.sq();lc.append(sum_axis(sum_axis(l,0),0));uc.append(sum_axis(sum_axis(h,0),0))
    den=int(np.prod(SH)*sub*sub)
    return arb(float((isum(lc)/den).l)),arb(float((isum(uc)/den).h))

def initial_cap(P,b):
    S=Spline(I(P/DEN));_,_,h=mob_bounds(S.radius,S.D,[S.H[0][0],S.H[1][1]],b)
    n=2**int(np.clip(np.ceil(np.log2(np.sqrt(sum(h)/.003))),8,10))
    scale=2**24;cloud=[];delta=0.
    for i in range(0,n*n,4096):
        k=np.arange(i,min(n*n,i+4096));q=I(np.stack((k//n,k%n),axis=1)/n)
        X=mob(S.at(q),b);Y=np.rint((X.l+X.h)*(.5*scale)).astype(np.int64)
        delta=max(delta,radius(X-I(Y)/scale));cloud.append(Y)
    ds,visits=integer_diameter(np.vstack(cloud));sample=(arb(int(ds)).sqrt()/scale).upper()
    e=(arb(float(h[0]))+arb(float(h[1])))/(8*n*n)
    return (sample+2*(e+arb(delta))).upper(),dict(grid=n,visits=visits,sq=int(ds),rounding=delta,interpolation=str(e.upper()))

def end_proof(K,source,f,C,ix,chart,bnet,weights):
    if np.max(abs(K))>=2**52:raise ArithmeticError('raw spline does not convert exactly to dyadic controls')
    bs=[I(v.astype(float)/BDEN) for v in bnet];ab=[[arb(int(y))/BDEN for y in v] for v in bnet]
    D,tree=initial_cap(K[0],bs[0]);aa=[endpoint_area(P,b) for P,b in zip([K[0],K[-1]],bs)]
    astar=moments(I(source[0]/DEN),gauss10(),2)
    sl=(aa[0][0]/aa[1][1]).sqrt().lower();su=(aa[0][1]/aa[1][0]).sqrt().upper()
    s0l=(astar[0]/aa[0][1]).sqrt().lower();s0u=(astar[1]/aa[0][0]).sqrt().upper()
    mats=[[z[k] for z in chart['layers']]+[C['chart'][ix][k]] for k in (0,-1)]
    den=[int(chart['denominator'])]*len(chart['layers'])+[int(C['chart_denominator'])]
    q=points((25,29));node=[]
    for k,e,b in zip((0,-1),(0,1),bnet):
        X=world_nodes(K[k],q,[z/d for z,d in zip(mats[e],den)],f['registered_shift'][k])
        bp=b.astype(float)/BDEN;w,_=coordinates(bp,X)
        node.append((X-np.sum(X*X,axis=1)[:,None]*bp)/w[:,None])
    signs=[]
    for sg,ww in zip((1,-1),weights):
        w=sparse_weights(node[0],float(((sl+su)/2).mid())*node[1],ww);iii=np.flatnonzero(w>1.e-13)
        xy=[[transformed(mapped_endpoint(K[k],q[i],mats[e],den,f['registered_shift'][k]),ab[e]) for i in iii] for k,e in ((0,0),(-1,1))]
        A,B,T=quadratic(*xy,dict(labels=list(range(len(iii))),weights=w[iii].tolist(),sign=sg))
        if T/B<sl:value=A+B*sl**2-2*T*sl
        elif T/B>su:value=A+B*su**2-2*T*su
        else:value=A-T*T/B
        signs.append(dict(lower=str((value.sqrt()/D).lower()) if value>0 else '0',labels=iii.tolist(),weights=w[iii].tolist()))
    q=points((103,113),.341);X=Basis(q,*SH,0).jets(K[-1]/DEN)[:,0];b=bnet[1].astype(float)/BDEN
    w,_=coordinates(b,X);Y=(X-(X*X).sum(axis=1)[:,None]*b)/w[:,None]
    best=arb(0);addresses=[]
    for i in np.linspace(0,len(q)-1,9,dtype=int):
        for _ in range(5):
            j=int(np.argmax(np.sum((Y-Y[i])**2,axis=1)))
            x=np.array(transformed(at(K[-1],q[i],DEN),ab[1]),object);y=np.array(transformed(at(K[-1],q[j],DEN),ab[1]),object)
            chord=((x-y)@(x-y)).sqrt().lower()
            if chord>best:best=chord;addresses=[q[i].tolist(),q[j].tolist()]
            i=j
    return dict(raw_diameter=str(D),diameter_tree=tree,raw_area=[list(map(str,a)) for a in aa],relative_scales=list(map(str,[sl,su])),
                initial_physical_diameter=str((D*s0u).upper()),physical_s0=[str(s0l),str(s0u)],
                signed=signs,terminal_raw_chord=str(best),terminal_chord_labels=addresses,
                image_motion=str((s0l*(sl*best-D)/2).lower()))
