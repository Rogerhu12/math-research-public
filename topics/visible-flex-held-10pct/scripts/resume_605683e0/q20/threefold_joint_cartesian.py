"""Develop and certify the actual regular threefold disk returned by the 73-state joint solve."""
import argparse
from fractions import Fraction
import gzip
import json
import math
from pathlib import Path

import numpy as np
from mpmath import iv
from regular_cap_certify import UNIT, Box, box, ceildiv, cheb, down, plus_term, scaled_sqrt, trig, up
from regular_cap_darboux import digest, write
from regular_cap_develop import cartesian
from threefold_regular_cap import R, W, ThreefoldGrid, profile, radial

SHA = "e02c8bc3c7006f4c68e3c7ba74786aba342dba55cf870291512f0984a2cc0caa"


def power_rows(b, H):
    M, n = b.shape
    rows=[]
    for j in range(M):
        m=3*j
        row=[[0,0] for _ in range(m+2*n+1)]
        plus_term(row,m,1,*scaled_sqrt(H[j],1))
        for k,v in enumerate(b[j]):
            if not v:continue
            lo,hi=scaled_sqrt(v,m+2*k+1)
            # x^m(1-x²)P_k^(0,m)(2x²-1).
            for i in range(k+1):
                c=math.comb(k,i)*math.comb(k+m,k-i)
                for h in range(k-i+1):
                    f=c*math.comb(k-i,h)*(-1)**(k-i-h);p=m+2*(i+h)
                    plus_term(row,p,f,lo,hi);plus_term(row,p+2,-f,lo,hi)
        rows.append(row)
    return rows


def certify(b,H,N=4096):
    ms=3*np.arange(len(H));M=int(ms[-1]);rows=power_rows(b,H)
    degree=max(map(len,rows))-1
    nr,nt=N,N//2
    c,s=trig(nr);i=np.arange(nr//2+1);j=np.arange(nt//2+1)
    cr=c[np.outer(i,np.arange(degree+1))%nr]
    ca=c[(2*np.outer(ms,j))%nr];sa=s[(2*np.outer(ms,j))%nr]
    budgets=[]
    def value(fn,sine=False):
        mid=np.zeros((len(ms),degree+1));err=np.zeros_like(mid)
        for k,row in enumerate(rows):
            poly=[[0,0] for _ in range(len(row)-2)]
            for p,(lo,hi) in enumerate(row):
                f=fn(p,int(ms[k]))
                if not f or not (lo or hi):continue
                if p<2:raise ValueError("Singular scalar at the center")
                plus_term(poly,p-2,f,lo,hi)
            for t,(l,h) in enumerate(cheb(poly)):
                v=float(Fraction(l+h,2*UNIT));mid[k,t]=v
                err[k,t]=up(max(v-down(float(Fraction(l,UNIT))),up(float(Fraction(h,UNIT)))-v))
        result=(cr@mid.T)@(sa if sine else ca)
        budget=up((err.sum()+16*(degree+len(ms)+24)*np.finfo(float).eps*np.sum(abs(mid))+1e-289)*(1+1e-10))
        budgets.append(float(budget))
        return Box(down(result-budget),up(result+budget))
    def extrema(v,d,k):
        e=(Fraction(22*d,7*nr)**2+Fraction(22*k,7*nt)**2)/2
        assert e<Fraction(1,2)
        e=up(float(e));low=v.l.min();high=v.h.max()
        ab=up(max(abs(low),abs(high))/down(1-e))
        return dict(absolute=float(ab),lower=float(down(low-up(e*ab))),upper=float(up(high+up(e*ab))))
    x=(Box(down(c[i,None]-4e-16),up(c[i,None]+4e-16))+1)/2;ss=x.sq()
    B=box(W)*(15-24*ss+10*ss.sq());wp=box(W)/R*(15-72*ss+50*ss.sq());E=1+ss*B.sq()
    G=B+value(lambda p,m:p)/R;T=value(lambda p,m:-m,True)/R
    a=E*(wp+value(lambda p,m:p*(p-1))/(box(R)*R))-ss*B*wp*G
    cN=E*value(lambda p,m:-m*m)/(box(R)*R)+G/R
    bm=value(lambda p,m:-m*(p-1),True)/(box(R)*R)
    ED=E-ss*G.sq()-ss*E*T.sq()
    f=a*cN-E.sq()*bm.sq()-B*wp*ED/R
    pair=2*degree+22;delta=extrema(ED-1,pair,2*M)
    Ep=up(1+up((15*W)**2)*(1+1e-14))
    D=down(down(1+delta['lower'])/Ep);assert D>0
    F=extrema(f,pair,2*M)
    cshift=extrema(R*cN-B/2,degree+12,M)
    cratio=down(.5+down(cshift['lower']/up(15*W*(1+1e-14)))) if cshift['lower']>=0 else down(.5+down(cshift['lower']/W))
    assert cratio>0
    ab,cb,bb=(extrema(v,degree+12,M)['absolute'] for v in (a,cN,bm))
    formal=up(up(max(ab,cb)+bb)/down(math.sqrt(D)))
    Kh=up(F['absolute']/down(D*D));err=up(up(Ep*up(R*R))*Kh/6)
    metric=up(3*err+up(err*err))
    return dict(radial_degree=degree,angular_order=M,grid=[nr,nt],F_numerator=F,ED_minus_one=delta,
                minimum_D=float(D),minimum_A=float(cratio),horizontal_K=float(Kh),continuous_developed_metric=float(metric),
                curvature_from_height_hessian=float(formal),largest_field_rounding_budget=max(budgets))


def main():
    p=argparse.ArgumentParser(description=__doc__)
    for k in ("disk","joint","out"):p.add_argument("--"+k,type=Path,required=True)
    a=p.parse_args();a.out.mkdir(parents=True,exist_ok=True)
    info=json.loads((a.joint/"return.json").read_text());saved=json.loads((a.disk/"return.json").read_text())
    assert info["finite_prefix_and_disk_BC_pass"] and saved["call"]==4 and info["height"]==saved["height"]
    state=a.disk/"state.npz";packet=a.disk/"packet.json.gz";data=json.loads(gzip.decompress(packet.read_bytes()))
    assert digest(packet)==saved["packet_sha256"] and digest(state)==data["field_sha256"]==saved["state_sha256"]
    assert data["metric_sha256"]==SHA and data["request"]["height"]==info["height"] and len(info["height"])==24
    with np.load(state) as z:
        b,H=z["b"],z["H"];assert b.shape==(37,30) and z["metric"].item()==SHA and np.array_equal(H[1:25],info["height"])
    cont=certify(b,H);write(a.out/"continuous-disk.json",cont)
    print(json.dumps(dict(continuous=cont)),flush=True)
    parts=[];old=None
    for nr,na in ((257,384),(513,768),(1025,768)):
        q,ring,X=cartesian(b,H,nr,na,radial_grid=ThreefoldGrid,radius=R,
                           height_primitive=lambda x:R*W*(15*x**2/2-6*x**4+5*x**6/3))
        if old is not None:
            dy=(nr-1)//(old.shape[0]-1);dt=na//old.shape[1];q["overlap_difference"]=float(np.max(np.linalg.norm(X[::dy,::dt]-old,axis=-1)))
        parts.append(q);old=X
    f=a.out/"whole-cartesian.npz";ringfile=a.out/"cut-six-jets.npz"
    np.savez_compressed(f,r=np.linspace(0,R,len(X)),theta=ring["theta"],X=X);np.savez_compressed(ringfile,**ring)
    sizes=np.array([.075,.03,.015,.0075,.003,.0015,.00075,.0003,.00015,.000075])
    g=ThreefoldGrid((sizes/R)**2,np.ones(len(sizes)),36,30,768);v,vr,vrr=radial(g,b,H);micro=[]
    for k,r in enumerate(sizes):
        w,wp,wpp=profile(r)
        micro.append(dict(r=float(r),w=float(w),wp=float(wp),wpp=float(wpp),
                          H3=float(v[k,1]),H3_over_rw=float(v[k,1]/(r*w)),H3_over_r3=float(v[k,1]/r**3),
                          Hr3=float(vr[k,1]),Hrr3=float(vrr[k,1]),sum_nonmean_over_rw=float(abs(v[k,1:]).sum()/(r*w))))
    np.savez_compressed(a.out/"interior-port-jets.npz",r=sizes,all_orders=g.orders,H=v,Hr=vr,Hrr=vrr)
    result=dict(metric_sha256=SHA,field_sha256=digest(state),packet_sha256=digest(packet),accepted_H=info["height"],
                cartesian_sha256=digest(f),ring_sha256=digest(ringfile),interior_ports_sha256=digest(a.out/"interior-port-jets.npz"),
                samplings=parts,continuous=cont,actual_inner_ports=micro,
                scope="Regular joint disk with its true full height, physical ring and interior Cauchy jets. The disk has no fixed open marker.")
    write(a.out/"return.json",result);print(json.dumps(result),flush=True)
if __name__=="__main__":main()
