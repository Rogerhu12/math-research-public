"""Reprice the physical nonlinear material remainder in the R606 comparison norm."""
import argparse
import json
from pathlib import Path
import numpy as np
from fractions import Fraction as F
import material_terminal_unknown_taylor as cart
from material_terminal_refined_source import one, sha
from material_terminal_joint_source import common_weights, SIGMA, RESERVE
from material_terminal_weighted_force import diagonal

# The constants here use the same physical field and the same split at the
# two extreme R539 middle group circles as the certified coefficient chart.
CUTS = [.00972,.01944,.03888,.07776,.15552,.31104,.62208,1.24416,1.727]
Y = cart.q("2.655651e-12")
Y0 = cart.q("2.656383e-12")
L = cart.q("3.47")
U = cart.q("1.003")


def source_band(lo,hi,polar,wmin):
    q=cart.q
    lo,hi,wmin=map(q,(lo,hi,wmin))
    pp,aa,cc,mm=map(q,(".795",".016","3.863",".074") if polar else
                     ("1.515",".516","7.53","1.145"))
    root=F(int(float(wmin)**.5*10**6)-2,10**6)
    assert root>0 and root**2<wmin
    gamma=q("1.235")*Y/16
    gp=q("24.2")*Y/16
    dt=min(q("1.065")*(q("9.644")*Y0/(lo*cart.rt(h)*(1-q("1e-18")))+
            hi*q(".000030")*h/2) for h in (F(1,2**k) for k in range(4,18)))+q("1.901e-12")/lo
    da=q(81)*Y/lo
    def slope(b,dx):
        return (b,dx+gamma*b,Y/lo+gamma*b*L,gamma*Y/lo+gamma**2*b*L/2)
    def hess(b,f,conn,raw_sup):
        f1=(138+U)*Y/lo**2+gp*f*L/lo
        f0=min(q(".000034"),raw_sup)+gp*f/lo
        return b,f0+2*gamma*(b+conn),f1+2*gamma*(b+conn)*L,(
            gp*Y/lo**2+2*gamma*f1+2*gamma**2*(b+conn)*L)
    p=slope(pp,dt);a=slope(aa,da)
    C=hess(cc,pp,1,(138*da+U*dt)/lo)
    M=hess(mm,aa,0,(138*dt+U*da)/lo)
    add,mul,prod,jet,fun=cart.add,cart.mul,cart.prod,cart.jet,cart.fun
    w=jet(hi,hi*gamma,hi*gamma*L,hi*gamma**2*L/2)
    u=jet(U,gp,gp*L);R=jet("10.1",q("4.6")*Y,2*Y)
    S=add(R,mul(a,a));W=add(S,mul(p,p))
    isq=fun(W,1/root,1/(2*root*wmin),3/(8*root*wmin**2))
    sq=fun(W,q("3.2"),1/(2*root),1/(8*root**3))
    def inv(j):return fun(j,1/wmin,1/wmin**2,1/wmin**3)
    si=inv(S);ri=inv(R)
    P=add(prod(w,p,C,si,isq),prod(u,sq,si))
    A=add(prod(w,p,M,si,isq),prod(w,a,sq,ri,si))
    V=add(prod(w,w,sq,ri,ri),prod(w,ri,add(mul(p,P),mul(a,A))))
    return np.array([float(v[3]) for v in (P,A,V)])*(1+1e-10)+1e-145


def regions(grid,mid,split):
    ab=np.asarray(mid["groups"]);coef=np.asarray(mid["upper"])
    if len(ab)!=97 or coef.shape!=(96,16) or abs(ab[0]-2.39)>1e-15:
        raise ValueError("different physical meridian groups")
    # A bound on exp(U*d) from (1-x/64)^(-64). The widths below are at most 3.1.
    def grow(d):return (1-1.003*d/64)**-64*(1+2e-10)
    cells={}
    def insert(i,lo,hi,polar,wmin):
        for n,(l,r) in enumerate(zip(CUTS,CUTS[1:])):
            if hi>=l and lo<=r:
                cells.setdefault((n,polar,wmin),set()).add(i)
    for i,(l,r) in enumerate(zip(grid[:-1],grid[1:])):
        for side in (0,1):
            a,b=(l,min(r,ab[0])) if side==0 else (max(l,ab[-1]),r)
            if a>=b:continue
            end=grid[0] if side==0 else grid[-1]
            inner=ab[0] if side==0 else ab[-1]
            k=0 if side==0 else -1
            f=grow(max(abs(a-end),abs(b-end)));g=grow(max(abs(a-inner),abs(b-inner)))
            cut_low=(.01831,.00972)[side];cut_high=(.01832,.009734)[side]
            lo=max(.00972,cut_low/f,(1-1e-9)/(coef[k,8]*g))
            hi=min(.209,cut_high*f,coef[k,7]*g*(1+1e-9))
            insert(i,lo,hi,True,3.45)
        for k in np.flatnonzero((ab[:-1]<r)&(ab[1:]>l)):
            # W_b=J_b^(-2/3). Four fixed scalar comparisons avoid taking a
            # non-directed fractional power in determining group membership.
            lower=.567
            if split:
                for v in (1.,2.,3.45):
                    if (v+.0001)**3*coef[k,11]**2<1-1e-9:lower=v
            insert(i,(1-1e-9)/coef[k,8],coef[k,7]*(1+1e-9),False,lower)
    if len(set.union(*cells.values()))!=4119:
        raise ValueError("unpriced physical interval")
    return cells



def physical_cut(side):
    # Expand in the free physical slope first. The derivative in that slope
    # is exactly -C J at the matched anchor, including the constant mode.
    p=cart.polar
    q=cart.q
    w,iw,scale,angular=map(q,[(".018316","54.61",".000712","1.098e-7"),
                             (".009734","102.75",".000128","2.286e-7")][side])
    mean=q("6.451e-12")/q("2.09")**2
    gamma=F(0) if side==0 else q("1.235")*Y/16
    t0=q(".001181283716");m0=q(".500802");p0=q("1.756438827")
    e1=q("2.0001")*gamma;e2=q("2.0001")*gamma**2;eg=1+e1
    linear=lambda a,b:q(".529")*a+q("1.002")*b
    l1=linear(angular+2*gamma*t0,mean+2*gamma*m0)
    l2=linear(e2*t0+e1*angular,e2*m0+e1*mean)
    a=eg*angular+e1*t0;b=eg*mean+e1*m0
    fixed=(q("1.002")/q(".998")**4*
           (q("5.304")*a**2+q("1.109")*a*b+q("1.516")*b**2))
    rem=e2*p0+e1*l1+eg*(l2+fixed)
    dp=scale*(2*gamma*p0+l1+rem)
    # Dirichlet increments in the same center normalization as the true cap.
    ha=min(q("2.630e-10"),scale*angular/2)
    haa=min(q("2.594e-8"),q("1.5")*scale*angular)
    def scaled(x,dx,k):
        x=q(x)
        return p.jet(x,iw**k*dx+k*x*gamma,k*gamma*iw**k*dx+q(k*k)*x*gamma**2/2)
    ww=p.jet(w,w*gamma,w*gamma**2/2);R=p.jet(5,2*q("6.451e-12"))
    p1=scaled(".10",dp,1);a1=scaled(".002",ha,1);ct=scaled(16,haa,2)
    S=p.add(R,p.times(a1,a1));W=p.add(S,p.times(p1,p1));lo=q("4.01")
    flux=p.prod(p.iroot(W,lo,q(2)),p.add(p.prod(ww,p1,p.add(p.jet(1),ct),p.inverse(S,lo)),p.jet("1.001")))
    return float(flux[2]+q(".233")*scale*rem)*(1+1e-10)


def cut_dual(weights, h, fees):
    t=weights[:,0];nu=weights[:,2]
    s2=h*h*nu/t
    k=t/h*np.maximum(0.,1-(1+2e-12)*s2/6-2e-12)*(1-2e-12)
    g=h*nu/(2+np.sqrt(s2)*(1+2e-12)+1e-140)*(1-2e-12)
    b=np.r_[g,0.]+np.r_[0.,g];b*=1-2e-12
    f=np.zeros_like(b);f[0],f[-1]=fees
    ground=b.copy();z=f.copy()
    for i in range(len(h)):
        ratio=k[i]/(ground[i]+k[i])
        ground[i+1]+=ratio*ground[i];z[i+1]+=ratio*z[i]
    x=np.empty_like(b);x[-1]=z[-1]/ground[-1]
    for i in range(len(h)-1,-1,-1):x[i]=(z[i]+k[i]*x[i+1])/(ground[i]+k[i])
    X=x.astype(np.longdouble);d=X[:-1]-X[1:];edge=k*d;ax=b*X
    scale=abs(ax)+f;scale[:-1]+=abs(edge);scale[1:]+=abs(edge)
    ax[:-1]+=edge;ax[1:]-=edge
    e=abs(f-ax)+scale*2e-14+1e-145
    return float((np.sqrt(np.sum(b*X**2)+np.sum(k*d**2))+np.sqrt(np.sum(e**2/b)))*(1+1e-9))


def run(root,notes):
    mid=json.loads((notes/"2026-12-07-e68bc6c3-R539-middle-radial-coefficient-receipt.json").read_text())
    known=one(root,"known-taylor-local.npz");strong=one(root,"known-strong-value.npz")
    if sha(known)!="314523224c6b86f698f433886bdd6fc6130f7946cf6e1d6f502d4d19b886cd41" or sha(strong)!="53604ccb3bad8235353e1230272129eb63e1d83cb64d7fca95741ca3be6a4716":
        raise ValueError("different physical states")
    with np.load(known,allow_pickle=False) as a:
        grid=a["nodes"];ks=a["squared"][:,[1,2,0]]
    with np.load(strong,allow_pickle=False) as a:
        if not np.array_equal(grid,a["nodes"]):raise ValueError("different radial partitions")
        q2=a["q2"].reshape(-1,1)
    weights=common_weights(root,grid);h=np.diff(grid)
    fees=np.array([physical_cut(i) for i in range(2)])
    c=cut_dual(weights,h,fees)
    kt=min(np.sqrt(np.sum(ks/weights)),np.sqrt(diagonal(q2,h,np.array([0]),weights)[0][0]))*(1+1e-9)
    kc=cut_dual(weights,h,np.array([7e-25,9e-25]))
    kz=np.sqrt(np.sum(q2[:,0]*(h/11)**2)/.0998)*(1+1e-9)
    out=[]
    for split in (False,True):
        cells=regions(grid,mid,split)
        weak2=np.zeros(3);weighted2=0.
        for (n,polar,wmin),indices in cells.items():
            bound=source_band(CUTS[n],CUTS[n+1],polar,wmin)
            weak2+=bound**2
            weighted2+=np.sum(bound**2/np.min(weights[sorted(indices)],axis=0))
        material=np.sqrt(weak2)*(1+1e-9)
        uz=(material[0]+np.max(h)/11*(1062*material[1]+material[2]))/np.sqrt(.0998)
        ur=np.sqrt(weighted2)*(1+1e-9)+c
        norm=np.hypot(ur+kt+kc,np.sqrt(306)*(uz+kz))/np.sqrt(SIGMA)
        # Complete high lift, differential normalization and compact raw-to-
        # typed variation on y remain independent ordinary source estimates.
        extras=(1.995410e-17+2.516927e-18+1.230041e-17)*1e15/469571
        total=3.550179e-8+1.346e-13+float(Y)+norm*(1+1e-9)+extras
        out.append(dict(split=split,regions=len(cells),unknownVolume=material.tolist(),
            unknownWeak=float(np.linalg.norm(material)+sum(fees)*1.00001)*(1+1e-9),
            unknownCombined=ur,unknownZero=uz,knownCombined=kt+kc,knownZero=kz,
            unknownCut=c,cutUnit=fees.tolist(),retainedNonlinear=ur+kt+kc,truePhysicalResponse=float(total)*(1+1e-9)))
    print(json.dumps(dict(field="Cauchy-matched R596",actualInverseResponses=out)),flush=True)


if __name__=="__main__":
    p=argparse.ArgumentParser();p.add_argument("root",type=Path);p.add_argument("notes",type=Path)
    opt=p.parse_args();run(opt.root,opt.notes)
