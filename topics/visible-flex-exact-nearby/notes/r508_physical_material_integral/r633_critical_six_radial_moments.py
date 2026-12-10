"""Measure six physical radial moments and seven heights at the shared gauge element."""
import argparse
import gzip
import json
import math
from pathlib import Path

import numpy as np

from material_terminal_complete_angular_sweep import (
    ORDER, SAMPLES, batched_pivot, close, initialize, pack_port, radial_weights,
)
from material_terminal_complete_element_observations import EPS, Exterior, n
from r607_south_physical_dtn import CollarBank
from r633_polar_collar_covariances import corner

CELL=2032
LD=np.longdouble
UP=LD("1.000001")
SM=LD("1e-180")
N=3*np.arange(n,dtype=LD)
MASS=np.where(N==0,LD(1),LD(".5"))
Y=np.array([LD("1.907613e-11"),LD("2.973623e-11")])
XI=LD("1.729374e-8")


def one(root,name):
    files=list(root.rglob(name))
    if len(files)!=1: raise ValueError((name,len(files)))
    return files[0]


def exterior(f,k,p):
    ix=np.tril_indices(n+p)
    rows=[]
    for word in ("high","low"):
        m=np.empty((n+p,n+p))
        m[ix]=f[word][k]
        m[ix[1],ix[0]]=m[ix]
        rows.append(m)
    return Exterior(tuple(rows),f["trace"][k],float(f["inner"][k]),f["ports"][k],int(f["negative"][k]))


def face(root,side):
    path=one(root,f"uncondensed-{side}-{CELL}.npz")
    p=6 if side<0 else 4
    with np.load(path,allow_pickle=False) as f:
        block=[[None]*7 for _ in range(7)]
        for a in range(7):
            for b in range(a,7):
                item=tuple(f[f"B{a}{b}-{k}"] for k in (0,1))
                block[a][b]=item
                if a!=b: block[b][a]=tuple(x.T for x in item)
        cols=[tuple(f[f"coupling{a}-{k}"] for k in (0,1)) for a in range(7)]
        w=f["weights"]
        nodes=f["nodes"]
        if not f["anchor"] or not abs(nodes[0]-5.244888502563817)<1e-14:
            raise ValueError("incorrect gauge node")
        common,old_x,old_d,old_err,core=initialize(block,cols,w,p,True)
    del block,cols,old_x,old_d,old_err
    xlist=[]; diag=[]; errors=[]
    j=np.arange(n)
    for m in range(6):
        x=np.zeros((7*n+p,n))
        if m==0:
            x[ORDER.index(0)*n+j,j]=-EPS
            x[ORDER.index(1)*n+j,j]=EPS
        else:
            x[ORDER.index(m+1)*n+j,j]=EPS
        xlist.append((x,np.zeros_like(x)))
        diag.append((np.zeros((n,n)),np.zeros((n,n))))
        errors.append(np.r_[core,np.zeros(n)])
    errors=np.asarray(errors)
    for i in range(5):
        common,xlist,diag,er,_,negative=batched_pivot(common,xlist,diag,w[i*n:],True,5)
        if negative: raise ArithmeticError("indefinite bubble")
        errors[:,i*n:]+=np.asarray(er)
    with np.load(path.with_name(f"element-exteriors-{side}-{CELL}.npz")) as f:
        left,right=exterior(f,0,p),exterior(f,1,p)
    old=[]
    for i,t in enumerate(SAMPLES):
        with np.load(path.with_name(f"graph-{side}-{CELL}-{i}.npz")) as f:
            if float(f["point"])!=float(t): raise ValueError("old sample has changed")
            gram=f["gram"]
            old.append(pack_port((f["high"],f["low"]),f["ports"],f["field"],f["negative"],gram))
    new=[pack_port(mat,rad,ch,ng,gram) for mat,rad,ch,ng in close(
        common,xlist,diag,errors,w,left,right)]
    print("CLOSED_SIX_RADIAL_MOMENTS",side,nodes.tolist(),len(new),flush=True)
    return nodes,old+new


def prices(l,h):
    vals=[corner(l,h,s,k) for s in (-1,1) for k in (-1,1)]
    root=np.sqrt(np.maximum(vals[0],vals[1])+np.maximum(vals[2],vals[3]))*UP
    room=LD(".49")*(min(LD("1.3e-9")-LD("3e-10")-LD(l["field"]),
                         LD("1.003e-7")-LD("9e-8")-LD(h["field"]))-LD("3e-11"))
    base=LD("4.79154e-10")
    for rho in (base,LD("2.43e-10")):
        sigma=(room-LD(".49")*rho-LD("2.253431e-10")-LD("4e-15"))/UP
        if sigma>0:break
    else:raise ArithmeticError("no positive material reserve")
    gamma=(LD("6.74827e-13")*np.sqrt(base/rho)+LD("2.261e-20")/np.sqrt(sigma))*UP
    return (gamma*root*UP+SM),gamma,sigma,rho


def known(root,h):
    nodes=one(root/"16314485072","values.npy")
    bubbles=one(root/"16312344737","interiors.npy")
    meta=json.loads(one(root/"16314485072","part.json").read_bytes())
    if meta["side"]!="north" or meta["first"]!=CELL or meta["kind"]!=["normal","normal","transpose","transpose"]:
        raise ValueError("original north normal fields required")
    x=np.concatenate([np.load(nodes,mmap_mode="r")[:2,:,:2],np.load(bubbles,mmap_mode="r")[0,:,:,:2]]).astype(LD)
    if x.shape!=(7,n,2):raise ValueError("incorrect seven shapes")
    def angular(a):
        return np.array([np.sqrt(np.sum(MASS[:,None]*(a*N[:,None]**d)**2,axis=0))@Y for d in range(3)])*UP+SM
    height=angular(np.maximum(abs(x[0]),abs(x[1]))+
                   sum(2*abs(x[m])/(2*m-1) for m in range(2,7)))
    moment=np.array([angular(abs(x[1]-x[0])+LD("2e-16")*(abs(x[1])+abs(x[0])))]+
                    [angular(abs(x[m+1])) for m in range(1,6)])
    with np.load(one(root,"actual-seven-shape-trial.npz")) as f:
        eff=f["l2"][CELL,:,0,:3].astype(LD)*XI/LD("1.349704e-8")
    height+=np.max(np.asarray(radial_weights()[0],dtype=LD)@eff,axis=0)*UP
    # The complete pulse P6 trial has this global H1 price.
    cal=XI*LD("1.237e-5")*np.array([1,1062,1062**2],dtype=LD)*UP
    return height,moment,cal


def bank_bounds(root,left,right,g,peak):
    bank=CollarBank(root/"16212781065",float(left),float(right))
    mid=float((left+right)/2)
    row=max(0,np.searchsorted(bank.starts,mid,side="right")-1)
    # Use the literal constant word on the midpoint's parent cubic as the frozen multiplier.
    frozen=bank.coeff(row)[:,0].astype(LD)
    freq=3*np.arange(frozen.shape[1],dtype=LD)
    mass=np.where(freq==0,LD(1),LD(2))
    def norms(a):
        return np.stack([(abs(a)*mass*freq**k).sum(axis=-1,dtype=LD) for k in range(3)],axis=-1)*UP+SM
    vary=np.zeros(4,dtype=LD); deriv=np.zeros((4,3),dtype=LD); hdr=np.zeros(4,dtype=LD)
    for j,(head,*_) in enumerate(bank.rows):
        t=bank.coeff(j).astype(LD)
        vary=np.maximum(vary,norms(abs(t[:,0]-frozen)+np.sum(abs(t[:,1:]),axis=1))[:,0])
        deriv=np.maximum(deriv,norms(np.sum(abs(t),axis=1)))
        hdr=np.maximum(hdr,np.asarray(head[2:6],dtype=LD))
    typed=LD(g["dD"])+LD(g["chi"])*LD(g["J"])*peak/LD(".242")
    delta=(hdr[:3]+np.array([g["dA"],g["dE"],typed],dtype=LD))*UP+SM
    return norms(frozen)[0],(vary[0]+delta[0])*UP,deriv[:3],delta*UP


def recover(root,nodes,tab,gammas):
    h=LD(nodes[1])-LD(nodes[0])
    beta=18*(1+1/LD(".065"))/LD(".0998")
    z=np.sqrt(beta)*max(gammas)*UP
    ws,rw=map(lambda v:np.asarray(v,dtype=LD),radial_weights())
    original,km,cal=known(root,h)
    obs=tab[:7,0]
    inc=tab[7:,0]+km
    factors=np.array([1]+[4/LD(2*m+1) for m in range(1,6)])
    rad=np.sqrt((factors@inc**2)/h+beta*max(gammas)**2*np.array([1,1062**2,1062.**4]))*UP+cal
    jump=inc[0]+cal*np.sqrt(h)
    pure=np.max(ws@obs+np.sqrt(h*rw[:,None])*np.array([1,1062,1062**2])*z,axis=0)
    val=(original+pure)*UP+SM
    geo=json.loads(gzip.decompress(one(root,"full-material-coefficient-budgets.json.gz").read_bytes()))
    row=geo["rows"][CELL]; g=row["G"]; b=row["B"]
    with np.load(one(root,"closed-material-low-flux-profile.npz")) as f:
        if not np.array_equal(f["nodes"][CELL:CELL+2],nodes):raise ValueError("inconsistent meridian")
        fv=LD(f["absoluteValueSource"][CELL])*UP
        previous=f["lowChange"][CELL].astype(LD)
        knownSum=f["heldOriginal"][CELL]+f["closedHigh"][CELL]
    peak=LD(row["F"][1]); J,K,E,G0,A,amin,iw,u,w,W=map(LD,[g[k] for k in ("J","K","E","D0","Amax","amin","iw","u","w","W")])
    af,da0,base,delta=bank_bounds(root,*nodes,g,peak)
    nmax=LD(1062); rt=np.sqrt(h)
    def prod(coeff,vals,k):
        return sum(math.comb(k,i)*coeff[i]*vals[k-i] for i in range(k+1))
    def bound(ch,x,k,truepeak):
        return min(prod(base[ch],x,k)+nmax**k*delta[ch]*x[0],nmax**k*truepeak*x[0])*UP+SM
    eta=LD("6.226893e-14"); gp=eta*LD("24.2")*g["active"]+XI*LD(7)/2048*g["shell"]
    gpp=eta*2502*w*w*g["active"]+XI*g["shell"]
    fp=gp/np.sqrt(W);ft=gpp/np.sqrt(W)+gp*J*w*(LD("1.54")*(b["X"]+LD(".010301"))+LD(".72")*(b["M"]+LD(".00001801")))
    xc=g["chi"]*J*peak/LD(".242"); d=G0+xc; V=w*w*J*(2*K+3*peak/W)
    ang=np.r_[val[1:],nmax*val[2]]*UP
    pd=[]
    for j in (0,1):
        avA=min(prod(af,jump/h,j)+nmax**j*da0*rad[0]/rt,nmax**j*A*rad[0]/rt)
        average=avA+bound(1,ang,j,E)+nmax**j*fp
        deriv=bound(1,rad,j+1,E)+rt*(bound(2,ang,j+1,d)+nmax**j*(V*val[0]+fv))
        pd.append((average+rt/np.sqrt(LD(3))*deriv)*UP+SM)
    ut=(pd[0]+fp+E*ang[0])/amin*UP
    if amin<=delta[0]:raise ArithmeticError("frozen material inverse loses positivity")
    mixed=min(nmax*ut,(pd[1]+nmax*fp+bound(1,ang,1,E)+(base[0,1]+nmax*delta[0])*ut)/(amin-delta[0]))*UP
    st=iw**2*(mixed+u*val[1]); tt=iw**2*(val[2]+u*ut)
    ss=(2*E*st+G0*tt+V/w**2*(LD("1.54")*iw*ut+LD(".72")*iw*val[1]+val[0])+iw**2*(ft+fv+nmax*xc*val[1]))/amin
    vec=np.sqrt(LD(709))*np.array([val[0],iw*ut,iw*val[1],ss,st,tt,iw**2*ut,iw**2*val[1]])*UP+SM
    return dict(momentL2=inc.tolist(),localDerivative=rad,pressure=pd,angularValue=val,
                trueMinusReference=delta,referenceAngularDerivative=base[:,1],final=vec,
                previous=previous,combined=(knownSum+np.minimum(vec,previous))*UP+SM)


def jsonable(x):
    if isinstance(x,dict):return {k:jsonable(v) for k,v in x.items()}
    if isinstance(x,(list,tuple,np.ndarray)):return [jsonable(a) for a in x]
    return float(x)


if __name__=="__main__":
    p=argparse.ArgumentParser();p.add_argument("input",type=Path);p.add_argument("out",type=Path); opt=p.parse_args()
    left,l=face(opt.input,-1); right,h=face(opt.input,1)
    if not np.array_equal(left,right): raise ValueError("unmatched critical element")
    priced=[prices(a,b) for a,b in zip(l,h,strict=True)]
    table,gs,sh,rho=map(np.asarray,zip(*priced,strict=True))
    ans=recover(opt.input,left,table,gs)
    ans.update(nodes=left,radii=table,conditionalGaugeReserve=sh,ordinaryFloor=rho,cell=CELL)
    opt.out.mkdir(parents=True,exist_ok=True)
    dst=opt.out/"critical-six-radial-moments.json"
    dst.write_text(json.dumps(jsonable(ans),sort_keys=True,allow_nan=False)+"\n")
    print("COMPLETE_CRITICAL_RADIAL_OBSERVATIONS",json.dumps(jsonable({k:ans[k] for k in ("final","previous","combined","localDerivative","pressure","trueMinusReference")}),allow_nan=False),flush=True)
