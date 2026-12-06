"""Linearized whole physical-to-directional polar response on the chosen mesh.
Input signs are always cap minus physical donor. Fields are scaled by w.
"""
import argparse
import importlib.util
import json
from pathlib import Path

import numpy as np
from scipy.sparse.linalg import splu

p=Path(__file__).with_name("2026-12-06-e68bc6c3-overhanging-fourfold-directional-return.py")
sp=importlib.util.spec_from_file_location("fourfold_cap",p)
direction=importlib.util.module_from_spec(sp);sp.loader.exec_module(direction)
pole=direction.pole;image=direction.image

def rows(obj,q,p):
    s=(p*p+obj.kl)/q
    return np.stack((1-obj.mu-obj.mu*s/q,obj.sin+2*obj.mu*p/q,
                     (1+s/q)*obj.sin/2,-obj.cos-p*obj.sin/q))

def export(args):
    lower=pole.mid.helper.read_port(args.lower)
    z=np.array(json.loads(args.controls)) if args.controls else image.BASE
    n=args.n;nc=args.nc;tail=args.tail
    def make(z,extra=None):
        o,d=image.field(lower,z,n,nc,tail,extra)
        o.__class__=direction.DirectionBand;o.configure(.025)
        return o,d
    obj,d=make(z)
    info=obj.solve();assert info["achieved"]==1
    x=obj.x;e=obj.width;g=obj.m*e
    R,mat=obj.residual(x,1,True);lu=splu(mat)
    jc=rows(obj,obj.Eq@x[:n],obj.Ep@x[n:e]);jt=rows(obj,obj.qtrue,obj.ptrue)
    capD,capB,_=obj.shapes(obj.Eq@x[:n],obj.Ep@x[n:e])
    dB=capB-obj.Btrue;dD=capD-obj.Dtrue
    # Parameterize physical input by every sampled Q/P pair. Internally the
    # projected direction has exactly n-1 discrete coefficients (cos 8..4n).
    rhs=np.zeros((len(x),n-1+len(z)));rhs[g:g+n-1,:n-1]=np.eye(n-1)
    delta=1e-5;pert=[]
    for i in range(len(z)):
        step=np.zeros_like(z);step[i]=delta
        plus=make(z+step,d["extra"]);minus=make(z-step,d["extra"])
        rhs[:,n-1+i]=(minus[0].residual(x,1)-plus[0].residual(x,1))/(2*delta)
        pert.append((plus,minus))
    dx=lu.solve(rhs);cq=obj.Eq@dx[:n];cp=obj.Ep@dx[n:e]
    dcapD=jc[0,:,None]*cq+jc[1,:,None]*cp
    dcapB=jc[2,:,None]*cq+jc[3,:,None]*cp
    hq=obj.H*jt[0];hp=obj.H*jt[1]
    capRows=np.vstack((dcapB,dcapD.mean(axis=0),2*np.mean(obj.cos[:,None]*dcapD,axis=0)))
    m=len(obj.cos);weight=np.stack((np.ones(m)/m,2*obj.cos/m))
    lq=capRows[:,:n-1]@hq;lp=capRows[:,:n-1]@hp
    lq[np.arange(m),np.arange(m)]-=jt[2];lp[np.arange(m),np.arange(m)]-=jt[3]
    lq[-2:]-=weight*jt[0];lp[-2:]-=weight*jt[1]
    old=np.array(json.loads(Path(args.lower).read_text())["f"])
    obs=lambda o,y,z:image.sample_image(o,y,z,old,args.witness,args.south)
    actual=obs(obj,x,d);geo={}
    for j,(up,dn) in enumerate(pert):
        k=n-1+j;v=dx[:,k]
        a=obs(up[0],x+delta*v,up[1]);b=obs(dn[0],x-delta*v,dn[1])
        for key in ["peak","northElevation","localSphereDiameter","newImageDistanceToWitness","pointSeamRms"]:
            geo.setdefault(key,[]).append((a[key]-b[key])/(2*delta))
    # Save a compact factorization, since the raw physical Jacobian is dense.
    # This also permits direct use on 1024-point Fourier physical profiles.
    return dict(angles=n,phi=((np.arange(m)+.5)*np.pi/m).tolist(),control=z.tolist(),
                residual=np.r_[dB,dD.mean(),2*np.mean(dD*obj.cos)].tolist(),
                highToThree=capRows[:,:n-1].tolist(),wrtMetric=capRows[:,n-1:].tolist(),
                physicalTraceWeights=jt.tolist(),geometry=actual,geometryWrtMetric=geo,
                explicitNormCheck=[float(np.linalg.norm(lq)),float(np.linalg.norm(lp))],
                formula="For deltaQ,deltaP sampled at phi: dD=jt[0]*deltaQ+jt[1]*deltaP, dB=jt[2]*deltaQ+jt[3]*deltaP. H_j=2*mean(dD*cos(j*phi)),j=2..n. dResidual=highToThree@H - concatenate(dB,mean(dD),2*mean(cos(phi)*dD)) + wrtMetric@delta_controls. residual rows are mixed at phi, directional mean, directional cos4 coefficient. Geometry derivatives use fixed donor.")

if __name__=="__main__":
    ap=argparse.ArgumentParser(description=__doc__);ap.add_argument("lower");ap.add_argument("output")
    ap.add_argument("--n",type=int,default=32);ap.add_argument("--nc",type=int,default=38)
    ap.add_argument("--tail",type=float,default=3.3);ap.add_argument("--controls")
    ap.add_argument("--south",type=float,default=-.61647427)
    ap.add_argument("--witness",nargs=3,type=float,default=[2.0316201,.0000448,1.2651676])
    a=ap.parse_args();r=export(a)
    Path(a.output).write_text(json.dumps(r,separators=(",",":")))
    print(r["geometry"])
