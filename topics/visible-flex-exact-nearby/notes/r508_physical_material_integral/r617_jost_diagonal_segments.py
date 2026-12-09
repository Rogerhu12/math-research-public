"""Piecewise-polynomial finite diagonals, and both directed R607 standard-port actions."""
import argparse
import json
from pathlib import Path
import numpy as np
import r617_jost_dictionary as jd
import r617_material_temporal_normal_form as tm


def probes(mag,ix,phase):
    v=1/(1+ix%113);t=1+ix%13
    a=np.stack((np.cos(t+phase)*v,np.sin(2*t-phase)*v),axis=1)
    return a*np.where(mag>0,1/np.sqrt(2.),1.)[:,None]


def segment(a,b,d,sg,edges,x):
    # Subtract endpoints as integers before evaluating sparse orders near 2^48.
    den=max(1,int(edges[1]-edges[0]))
    u=2*((sg*(a+d)-int(edges[0]))+sg*(b-a)*(1+x)/2)/den-1
    if np.max(abs(u))>1.00000001:raise ValueError("frequency rectangle")
    return u


def build(root,dest,part,parts):
    src=tm.one(root,"jost-moment-dictionary.npz")
    cfg=json.loads(tm.one(root,"jost-moment-dictionary.json").read_text())
    if tm.sha(src)!=cfg["member"]:raise ValueError("different dictionary")
    with np.load(src) as data:
        mag=data["magnitudes"];bins=data["bins"];cs=data["south"];cn=data["north"]
        coef=data["coefficients"];mom=data["moments"]
    ids=np.r_[-mag[:0:-1],mag];ix=np.searchsorted(mag,abs(ids))
    cs,cn=cs[ix],cn[ix]
    f=probes(abs(ids),ix,.25);g=probes(abs(ids),ix,.75)
    vs=np.einsum("mab,mb->ma",cs,f);vn=np.einsum("mab,mb->ma",cn,g)
    fwd=np.zeros_like(vs);adj=np.zeros_like(vn);cor=np.zeros_like(vs)
    nb,ns,nf,nk=coef.shape;deg=2*nk-1;xx=jd.nodes(deg);disc=jd.cos_basis(deg)
    base=np.arange(nf);plus=np.add.outer(base,base);minus=np.abs(np.subtract.outer(base,base))
    cc=coef.transpose(0,2,1,3).reshape(nb,nf,ns*nk)
    envelope=np.max(np.sum(abs(coef),axis=(2,3)),axis=1)
    diag=[];polys=[];fee=0.;maximum=0.;count=0
    for d in range(part,mom.shape[-1],parts):
        loc=np.searchsorted(ids,ids+d)
        good=loc<len(ids);good[good]&=(ids[loc[good]]==ids[good]+d)
        col=np.flatnonzero(good);row=loc[col]
        if not len(col):continue
        ni,mi=ids[col],ids[row]
        sn=np.where(ni<0,-1,1);sm=np.where(mi<0,-1,1)
        bn=np.searchsorted(bins[:,1],abs(ni));bm=np.searchsorted(bins[:,1],abs(mi))
        key=((sn+2)*3+(sm+1))*ns*ns+bn*ns+bm
        edges=np.r_[0,np.flatnonzero(np.diff(key))+1,len(col)]
        for foot in (0,1):
            direction=1-2*foot;shape=mom[:,foot,:,d]
            H=(shape[:,plus]+shape[:,minus])/2
            tensors={1:(H@cc).reshape(nb,nf,ns,nk).transpose(0,2,1,3),
                    -1:(H@cc.conj()).reshape(nb,nf,ns,nk).transpose(0,2,1,3)}
            unit=np.sum(shape[:,0])
            maxnorm=float(np.sum(np.max(abs(shape),axis=1)*envelope**2))
            guard=2e-8*(1+4e-9)*max(1e-65,maxnorm)
            fee+=(1 if d==0 else 2)*guard
            for lo,hi in zip(edges[:-1],edges[1:]):
                t,v=int(sn[lo]),int(sm[lo]);u,w=int(bn[lo]),int(bm[lo])
                rn,rm=t*direction,v*direction
                zc=coef[:,w] if rm<0 else coef[:,w].conj()
                C=zc.reshape(-1,nk).T@tensors[rn][:,u].reshape(-1,nk)
                a,b=int(ni[lo]),int(ni[hi-1])
                xp=np.array([0.]) if a==b else xx
                px=jd.polys(segment(a,b,0,t,bins[u],xp),nk)
                py=jd.polys(segment(a,b,d,v,bins[w],xp),nk)
                val=np.sum(py*(C@px),axis=0)
                cp=np.zeros(deg,dtype=complex)
                if a==b:
                    cp[0]=val[0];val2=val
                else:
                    cp=disc@val
                    val2=np.polynomial.chebyshev.chebval(2*(ni[lo:hi]-a)/(b-a)-1,cp)
                if d==0:
                    if np.max(abs(val2.imag))>guard:raise ValueError("imaginary diagonal")
                    val2=val2.real
                i,j=row[lo:hi],col[lo:hi];ir,ic=int(rm<0),int(rn<0)
                fwd[i,ir]+=val2*vs[j,ic];cor[i,ir]+=(val2-unit)*vs[j,ic]
                adj[j,ic]+=val2.conj()*vn[i,ir]
                if d:
                    fwd[j,ic]+=val2.conj()*vs[i,ir]
                    cor[j,ic]+=(val2-unit).conj()*vs[i,ir]
                    adj[i,ir]+=val2*vn[j,ic]
                diag.append((d,foot,a,b));polys.append(cp);count+=len(val2)
                maximum=max(maximum,float(np.max(abs(val2))))
    dest.mkdir(exist_ok=True,parents=True)
    fw=np.einsum("mba,mb->ma",cn.conj(),fwd);rv=np.einsum("mba,mb->ma",cs.conj(),adj)
    cr=np.einsum("mba,mb->ma",cn.conj(),cor)
    x=np.vdot(g,fw);y=np.vdot(rv,f)
    if abs(x-y)>1e-9*(1+abs(x)+abs(y)):raise ValueError("directed adjoint")
    np.savez_compressed(dest/f"equal-foot-segments-{part}.npz",index=np.asarray(diag,dtype=np.int64),
                        coefficient=np.asarray(polys))
    np.savez_compressed(dest/f"equal-foot-images-{part}.npz",forward=fw,correction=cr,reverseAdjoint=rv)
    rec=dict(part=part,count=count,segments=len(diag),maxEntry=maximum,
        sumDiagonalError=fee,adjoint=float(abs(x-y)),source=cfg["member"])
    (dest/f"equal-foot-part-{part}.json").write_text(json.dumps(rec)+"\n")
    print("TRUE_JOST_BAND_PART",json.dumps(rec),flush=True)


def join(root,dest,parts):
    fwd=adj=cor=None;n=0;err=0.;source=None
    for p in range(parts):
        rec=json.loads(tm.one(root,f"equal-foot-part-{p}.json").read_text())
        if source is None:source=rec["source"]
        if rec["source"]!=source or rec["part"]!=p:raise ValueError("different finite parts")
        n+=rec["count"];err+=rec["sumDiagonalError"]
        with np.load(tm.one(root,f"equal-foot-images-{p}.npz")) as f:
            if fwd is None:fwd=f["forward"];adj=f["reverseAdjoint"];cor=f["correction"]
            else:fwd+=f["forward"];adj+=f["reverseAdjoint"];cor+=f["correction"]
    ix=np.r_[np.arange(94545,0,-1),np.arange(94546)]
    x=np.vdot(probes(ix,ix,.75),fwd);y=np.vdot(adj,probes(ix,ix,.25))
    v=abs(x-y)/(1+abs(x)+abs(y))
    if v>2e-10:raise ValueError("complete directed pairing")
    dest.mkdir(exist_ok=True,parents=True)
    np.savez_compressed(dest/"equal-foot-material-images.npz",forward=fwd,reverseAdjoint=adj,correction=cor)
    rec=dict(dictionary=source,upperPairsBothFeet=n,forward=float(np.linalg.norm(fwd)),
        reverse=float(np.linalg.norm(adj)),correction=float(np.linalg.norm(cor)),
        pairing=[float(x.real),float(x.imag)],relativeTranspose=float(v),formAssemblyOperatorError=err)
    (dest/"equal-foot-action.json").write_text(json.dumps(rec,indent=2)+"\n")
    print("TRUE_JOST_FINITE_ACTION",json.dumps(rec),flush=True)


if __name__=="__main__":
    p=argparse.ArgumentParser();p.add_argument("mode",choices=["build","join"])
    p.add_argument("root",type=Path);p.add_argument("dest",type=Path)
    p.add_argument("--part",type=int,default=0);p.add_argument("--parts",type=int,default=8)
    a=p.parse_args()
    if a.mode=="build":build(a.root,a.dest,a.part,a.parts)
    else:join(a.root,a.dest,a.parts)
