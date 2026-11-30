"""Price the observed stretch peaks of the actual fixed-metric torus on seven physical grids."""
import argparse
import importlib
import json
import sys
from pathlib import Path
from types import SimpleNamespace

import numpy as np
from scipy.sparse import csr_matrix
sys.path.insert(0,str(Path(__file__).resolve().parent))
C=importlib.import_module("3f95_short_toroidal_spectral_tube_continue")
P=C.P
G=C.G
DESC=[(axis,3*k) for k in range(93) for axis in range(3) if k or axis!=1]


def atom(c,L,t,u):
    result=[]
    for a,b in ((1,0),(0,1)):
        y=P.D.base.radial(t,176,a)@c/L**a
        result.append(np.einsum("rk,ujk->ruj",y,P.D.base.angular(DESC,u,b),optimize=True))
    return result


class Layout:
    def __init__(self,p,name,t,u):
        self.name,self.t,self.u,self.L=name,t,u,p.port.length
        self.v=np.empty((len(t),len(u),3));self.w=np.empty_like(self.v)
        self.g=p.frozen(t);p.frozen.port.modal_cache.clear()
        for ii in range(0,len(t),40):
            si=slice(ii,ii+40)
            for jj in range(0,len(u),96):
                sj=slice(jj,jj+96);h=C.physical(p,t[si],u[sj])
                self.v[si,sj],self.w[si,sj]=h[1:3]
        self.se=np.sqrt(self.g[:,0])[:,None,None];self.sg=np.sqrt(self.g[:,1])[:,None,None]
        self.rad=[P.D.base.radial(t,176,a)/self.L**a for a in (0,1)]
        self.ang=[P.D.base.angular(DESC,u,b) for b in (0,1)]
        self.start=self.upper(self.v,self.w)
        # Bins only select actual rows. All tests use the actual, unfolded angles.
        rb=np.searchsorted(np.r_[np.arange(.002,.021,.002),np.arange(.023,.12,.005),np.arange(.14,.41,.025),.5,.65,.8],t)
        fold=np.remainder(u,2*np.pi/3);fold=np.minimum(fold,2*np.pi/3-fold)
        ab=np.clip(np.floor(fold/(np.pi/3)*40).astype(int),0,39)
        self.bins=(40*rb[:,None]+ab[None,:]).ravel()

    def upper(self,v,w):
        return float(G.upper(v/self.se,w/self.sg).max())

    def tangents(self,c):
        return tuple(np.einsum("rk,ujk->ruj",self.rad[a]@c,self.ang[b],optimize=True) for a,b in ((1,0),(0,1)))

    def rows(self,v,w,limit):
        v0,w0=v/self.se,w/self.sg
        e=G.dot(v0,v0)-1;b=G.dot(v0,w0);g=G.dot(w0,w0)-1
        center=.5*(e+g);dif=.5*(e-g);rad=np.hypot(dif,b)
        angle=.5*np.arctan2(b,dif)
        rows=[]
        for side in (1.,-1.):
            val=(side*center+rad).ravel()
            top=np.full(int(self.bins.max())+1,-np.inf)
            np.maximum.at(top,self.bins,val)
            idx=np.flatnonzero((val==top[self.bins])&(val>=.5*self.start))
            for index in idx[np.argsort(val[idx])[::-1][:limit]]:
                i,j=np.unravel_index(index,e.shape)
                if self.t[i]==0. or self.t[i]==1.:continue
                phi=angle[i,j]+(np.pi/2 if side<0 else 0.)
                y,z=np.cos(phi),np.sin(phi)
                d=2*side*(y*v0[i,j]+z*w0[i,j])/self.start
                p,q=y*d/self.se[i,0,0],z*d/self.sg[i,0,0]
                row=(i,j,p@self.ang[0][j],q@self.ang[1][j])
                rows.append((float(val[index]/self.start),int(self.bins[index]),side,float(self.t[i]),float(self.u[j]),row))
        return sorted(rows,key=lambda x:-x[0])


def priced(layouts,H,step,limit):
    # The rank is shared across all seven observer grids. Use dimensionless
    # errors relative to each grid's own genuine starting peak.
    points=[]
    for z,m in enumerate(layouts):
        d=m.tangents(step)
        for v,w,anchor in ((m.v,m.w,False),(m.v+d[0],m.w+d[1],True)):
            for rank,(r,cell,sg,t,u,J) in enumerate(m.rows(v,w,limit)):
                points.append((r,z,cell,sg,t,u,J,anchor,rank))
    points.sort(key=lambda a:-a[0])
    chosen=[];seen=set()
    for reserved in (True,False):
        for r,z,cell,sg,t,u,J,anchor,rank in points:
            if reserved and rank>=4:continue
            key=(round(t,12),round(u,12),sg,anchor)
            if key in seen:continue
            chosen.append((r,J,anchor,t,u,sg,z));seen.add(key)
            if len(chosen)>=limit:break
        if len(chosen)>=limit:break
    del points
    def covector(point):
        i,j,a,b=point[1];m=layouts[point[-1]]
        return np.outer(m.rad[1][i],a)+np.outer(m.rad[0][i],b)
    J=np.stack([covector(x) for x in chosen]);n=len(J)
    base=np.array([q[0] for q in chosen])
    A=csr_matrix(J.reshape(n,-1));jstep=A@step.ravel()
    # A parent cut is priced at the proposed frame. A frame cut is already
    # based at that position, including its exact quadratic change.
    base+=np.array([not q[2] for q in chosen])*jstep
    Z=H.inverse_rows(J);del J
    Z=Z.reshape(n,-1);K=np.asarray(A@Z.T);diag=np.diag(K)
    if diag.min()<=0 or abs(K-K.T).max()>1e-8*diag.max():raise ArithmeticError("Nonpositive or nonsymmetric physical Gram")
    K=.5*(K+K.T);scale=float(np.median(diag))
    for trust in (.25,1.,4.,16.):
        lam,stats=P.peak.green.pairwise_simplex(K/scale,base,trust)
        change=-(trust/scale)*(lam@Z).reshape(step.shape)
        yield trust,step+change,dict(sites=n,peak=float(base.max()),predicted=float(max(base+A@change.ravel())),**stats)


def score(layouts,c):
    peaks=[]
    for m in layouts:
        v,w=m.tangents(c)
        peaks.append(m.upper(m.v+v,m.w+w))
    return peaks


def run(o):
    o.out.mkdir(parents=True,exist_ok=False)
    p,rr=P.parent(o);previous,p.increment,last=C.selected_archive(o,p,rr)
    sets=P.meshes(o,p,rr);P.field=C.physical
    meshes=[Layout(p,*entry) for entry in sets]
    parent=np.array([m.start for m in meshes])
    if max(abs(parent-np.array([a["peak"] for a in last])))>3e-12:raise ArithmeticError("Seven parent peaks changed")
    field=SimpleNamespace(nw=176,cap=1.,L=p.port.length,desc=DESC,br=P.D.base)
    H=P.peak.green.RadialRiesz(field,.018)
    proposal=np.zeros((175,278));best=1.;history=[]
    for n in range(o.steps):
        trials=[]
        for trust,h,entry in priced(meshes,H,proposal,o.sites):
            for scale in (.25,.50,1.):
                c=proposal+scale*(h-proposal)
                vals=score(meshes,c)
                trials.append((float(max(vals/parent)),trust,scale,c,vals,entry))
        new,trust,scale,step,values,entry=min(trials,key=lambda a:a[0])
        P.B.emit("physical_priced_frame_trial",iteration=n,ratio=new,trust=trust,scale=scale,values=values,**entry)
        if new>=best*(1.-1e-8):break
        proposal,best=step,new
        history.append(dict(ratio=best,trust=trust,scale=scale,peaks=values,solver=entry))
    observed=P.measure(p,sets,{"priced":proposal}) if history else P.measure(p,sets,{})
    old=observed["parent",0.]
    options=sorted((max(a["peak"]/b["peak"] for a,b in zip(rows,old)),f) for (tag,f),rows in observed.items()
              if tag=="priced" and all(a["peak"]<b["peak"]*(1-3e-10) and a["violation"]==0 for a,b in zip(rows,old)))
    saved=p.increment
    for _,f in options:
        p.increment=saved+f*proposal
        real=P.measure(p,sets,{})["parent",0.]
        if all(a["peak"]<b["peak"]*(1-3e-10) and a["violation"]==0 for a,b in zip(real,old)):
            field=P.D.save_field(o.out,"integrated-position",c=p.increment,space=[176,92],target_sha=rr["target"],
                parent_sha=rr["child"],parent_coefficient=rr["child_coefficient"],coefficient=P.D.arrsha(p.increment),
                reference_sha=rr["target_packet"],previous_update_sha=previous,formula="registered96+clamped176x92-position")
            observed["priced",f]=real
            report=dict(source=P.N.sha(Path(__file__)),parent=rr["child"],parent_coeff=rr["child_coefficient"],
                previous=previous,metric=rr["target"],reference=rr["target_packet"],history=history,grids=[x[0] for x in sets],
                selected=["priced",f],field=field["sha"],strict_seven=True,observations=[
                    dict(method=k[0],factor=k[1],seven=v) for k,v in observed.items()])
            outfile=o.out/"physical-probe.json";outfile.write_bytes(P.B.canonical(report)+b"\n")
            P.B.emit("actual_priced_frame_position",field=field["sha"],coefficient=P.D.arrsha(p.increment),previous=previous,
                 g=rr["target"],before=parent.tolist(),after=[r["peak"] for r in real],K=max(r["K"] for r in real),receipt=P.N.sha(outfile))
            return
    P.B.emit("actual_priced_frame_no_successor",parent=previous,g=rr["target"],history=history)


if __name__=="__main__":
    parser=argparse.ArgumentParser(description=__doc__)
    for key in ("manifest","data","base-work","spectral-work","prior","out"):parser.add_argument("--"+key,type=Path,required=True)
    parser.add_argument("--steps",type=int,default=12);parser.add_argument("--sites",type=int,default=90)
    parser.add_argument("--allow-independent-target",action="store_true")
    run(parser.parse_args())
