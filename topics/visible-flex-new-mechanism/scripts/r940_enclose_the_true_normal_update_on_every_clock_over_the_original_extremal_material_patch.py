"""Enclose the updated true Gram on the entire clock at the original extremal material patch."""
import json
import math
import sys
from pathlib import Path

import numpy as np
from flint import arb
from scipy.interpolate import BSpline
from scipy.optimize import linprog

import r940_a_two_pose_obstruction_outside_eleven_regions_and_a_true_local_quartic_position_change as physical


def binary(x):
    n,d=float(x).as_integer_ratio()
    return arb(n)/d


def spline(v, stored):
    knots=list(map(binary,stored))
    j=np.searchsorted(stored,float(v.mid()),side='right')-1
    assert v>knots[j] and v<knots[j+1]
    levels=[[arb(int(i==j)) for i in range(len(knots)-1)]]
    for p in range(1,4):
        old=levels[-1];out=[]
        for i in range(len(knots)-p-1):
            z=arb(0)
            if stored[i+p]>stored[i]:
                z+=(v-knots[i])*old[i]/(knots[i+p]-knots[i])
            if stored[i+p+1]>stored[i+1]:
                z+=(knots[i+p+1]-v)*old[i+1]/(knots[i+p+1]-knots[i+1])
            out.append(z)
        levels.append(out)
    first=[]
    for i in range(len(levels[-1])):
        z=arb(0)
        if stored[i+3]>stored[i]:z+=3*levels[2][i]/(knots[i+3]-knots[i])
        if stored[i+4]>stored[i+1]:z-=3*levels[2][i+1]/(knots[i+4]-knots[i+1])
        first.append(z)
    return levels[-1],first


class Correction:
    def __init__(self,data,v,angle,side):
        self.data=data;self.sign=1-2*side
        self.v=v
        times=data['coefficients']
        self.k=np.searchsorted(data['knots'],float(v.mid()),side='right')-1
        self.dv=v-binary(data['knots'][self.k])
        assert self.dv>arb('1e-12') and binary(data['knots'][self.k+1])-v>arb('1e-12')
        cos=lambda u,p:[(u*m).cos() for m in p]
        sin=lambda u,p:[(u*m).sin() for m in p]
        a=arb.pi()/2-angle if side else angle
        self.harmonics=cos(a,range(0,2*times.shape[-1],2))
        self.hder=[-(2*i)*z for i,z in enumerate(sin(a,range(0,2*times.shape[-1],2)))]
        vals,du=spline(v,data['normal_knots'])
        self.normal=[]
        for axis in range(3):
            modes=2*np.arange(data['normal_coefficients'].shape[-1])+int(axis!=2)
            modes=list(map(int,modes))
            trig=(sin if axis==1 else cos)(a,modes)
            dt=[m*z*(1 if axis==1 else -1) for m,z in zip(modes,(cos if axis==1 else sin)(a,modes))]
            rad,jac=vals[1:].copy(),du[1:].copy()
            if axis==2:
                # The C2 equator preparation alters only basis columns one and two.
                assert vals[0]==vals[1]==vals[2]==0 and du[0]==du[1]==du[2]==0
                rad[1]=jac[1]=arb(0)
            else:
                rad[0]+=vals[0];jac[0]+=du[0]
            ids=[r for r in range(len(rad)) if not (rad[r]==0 and jac[r]==0)]
            self.normal.append((rad,jac,trig,dt,ids))

    def jets(self,t):
        poly=self.data['coefficients'][t,:,self.k]
        h=hu=hv=arb(0)
        for co,c,s in zip(poly.T,self.harmonics,self.hder):
            p,q,r,d=map(binary,co)
            val=d+self.dv*(r+self.dv*(q+self.dv*p))
            h+=c*val;hv+=s*val;hu+=c*(r+self.dv*(2*q+3*self.dv*p))
        vec=[];ang=[]
        for axis,(rad,jac,trig,dt,ids) in enumerate(self.normal):
            z=zu=zv=arb(0)
            for i in ids:
                co=list(map(binary,self.data['normal_coefficients'][t,axis,i]))
                cc=sum(a*b for a,b in zip(co,trig));ss=sum(a*b for a,b in zip(co,dt))
                z+=rad[i]*cc;zu+=jac[i]*cc;zv+=rad[i]*ss
            vec.append((hu*z+h*zu)/(physical.c.cfg['L']*physical.q.scale))
            ang.append(self.sign*(hv*z+h*zv)/(physical.c.cfg['C']*physical.q.scale))
        return np.array(vec+ang,dtype=object)


def halve(P):
    left=[];right=[];q=P
    while len(q):
        left.append(q[0]);right.append(q[-1])
        q=(q[:-1]+q[1:])/2
    return np.array(left,dtype=object),np.array(right[::-1],dtype=object)


def grams(P):
    result=[]
    for s in range(9):
        entries=np.array([arb(0),arb(0),arb(0)],dtype=object)
        for i in range(max(0,s-4),min(4,s)+1):
            j=s-i;u,v=P[i,:3],P[i,3:];w,z=P[j,:3],P[j,3:]
            factor=arb(math.comb(4,i)*math.comb(4,j))/math.comb(8,s)
            entries+=np.array([sum(u*w),sum(u*z),sum(v*z)],dtype=object)*factor
        result.append(entries)
    return np.array(result,dtype=object)


def all_arcs(x,f,amount,data):
    A=arb
    v=physical.c.cfg['mesh'][50]+f*(physical.c.cfg['mesh'][51]-physical.c.cfg['mesh'][50])
    angle=(6+(1+x)/2)*A.pi()/480
    assert v<A('.74')
    bern=[math.comb(5,i)*f**i*(1-f)**(5-i) for i in range(6)]
    arcs=[];derivative=arb(0)
    for side,j in enumerate((6,233)):
        corr=Correction(data,v,angle,side)
        extras=[corr.jets(i)*amount for i in range(285)]
        derivative=max(derivative,max(sum(z*z).upper() for z in extras))
        links=physical.quartics(physical.full(j),j,50)[2]
        for i,link in enumerate(links):
            controls=[]
            for P in link:
                row=physical.m.derivs(P,50,side)
                controls.append([sum(r*z(x) for r,z in zip(bern,row[k:k+6])) for k in range(0,36,6)])
            a,b=halve(np.array(controls,dtype=object))
            quarters=(*halve(a),*halve(b))
            for j0,part in enumerate(quarters):
                k=4*i+j0
                updated=np.array([row+((4-l)*extras[k]+l*extras[k+1])/4 for l,row in enumerate(part)],dtype=object)
                arcs.append(grams(updated))
    assert len(arcs)==568
    return arcs,derivative


def matrix(x):
    return np.stack((np.stack((x[...,0],x[...,1]),axis=-1),
                     np.stack((x[...,1],x[...,2]),axis=-1)),axis=-2)


def candidate(arcs,epsilon):
    a=np.array([[[float(z.mid()) for z in row] for row in arc] for arc in arcs])
    t=np.arange(17)/16
    w=np.array([math.comb(8,k)*t**k*(1.-t)**(8-k) for k in range(9)])
    G=matrix(np.einsum('kt,lkc->ltc',w,a).reshape(-1,3))
    L=np.linalg.cholesky(G[0]);inv=np.linalg.inv(L)
    G=inv@G@inv.T
    I=np.eye(2)
    low=(G/(1+epsilon)-I)*1.e6
    high=(G/(1-epsilon)-I)*1.e6
    rows=[];bounds=[];h=np.zeros((2,2));slack=-1.e4
    for it in range(60):
        floor=1.e3
        for sign,M in ((1,low),(-1,high)):
            vals,vec=np.linalg.eigh(sign*(h-M))
            minvals=vals[:,0]
            floor=min(floor,minvals.min())
            for k in np.argpartition(minvals,12)[:12]:
                u=vec[k,:,0];v=np.array([u[0]**2,2*u[0]*u[1],u[1]**2])
                rows.append(np.r_[-sign*v,1.]);bounds.append(-sign*(u@M[k]@u))
        if floor>.001 or it>0 and abs(slack-floor)<1.e-8:break
        sol=linprog([0.,0.,0.,-1.],A_ub=rows,b_ub=bounds,bounds=[(-1000,1000)]*3+[(-1.e4,1.e3)],method='highs')
        assert sol.success
        h=matrix(sol.x[:3]);slack=sol.x[-1]
    proposal=L@(I+h/1.e6)@L.T
    return np.array([binary(proposal[0,0]),binary(proposal[0,1]),binary(proposal[1,1])],dtype=object)


def positive(z):
    return all(a>0 and a*c-b*b>0 for a,b,c in z)


def verify(G,H,e,d=0):
    if positive(G-H*(1-e)) and positive(H*(1+e)-G):
        return 1
    if d==12:return 0
    l,r=halve(G)
    a=verify(l,H,e,d+1)
    if not a:return 0
    b=verify(r,H,e,d+1)
    return a+b if b else 0


def main():
    physical.initialize(sys.argv[4])
    data=np.load('normal-contact-control.npz',allow_pickle=False)
    # These radii are in the original material cell coordinates.
    midx=-arb(306890212)/10**9;midf=arb(103048978)/10**9
    x=midx+arb(0,2.**-36);f=midf+arb(0,2.**-36)
    original=[]
    for side,j in enumerate((6,233)):
        links=physical.quartics(physical.full(j),j,50)[2]
        original.append([physical.m.derivs(P,50,side) for P in links[21 if side==0 else 0]])
    lo,_=physical.tangent_pair(original[0],original[1][0],x,f,arb(411285846)/10**9)
    print('ORIGINAL_PATCH_LOWER',str(lo),flush=True)
    assert lo>arb('74.74')
    arcs,derivative=all_arcs(x,f,arb(12)/100,data)
    print('TRUE_DERIVATIVE_SQUARE',str(derivative),flush=True)
    assert derivative<arb('1e-8')
    output={}
    for price in ('74.68','74.70','74.74'):
        e=arb(price)/1000000
        H=candidate(arcs,float(e.mid()))
        assert H[0]-abs(H[1])>1 and H[2]-abs(H[1])>1
        covers=[verify(g,H,e) for g in arcs]
        output[price]=dict(failed=sum(int(z==0) for z in covers),leaves=sum(covers),H=list(map(str,H)))
        print('TRUE_NORMAL_PATCH',price,output[price],flush=True)
        if all(covers):break
    assert all(covers)
    Path('normal-sharp-interval.json').write_text(json.dumps(output))

if __name__=='__main__':
    main()
