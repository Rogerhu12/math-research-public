"""Evaluate the unprojected physical source on combinations of the two complete fields.

Each half-plane uses the same raw source at the R607 lock. R596 prices the
two analytic contours before taking any matrix inverse. The remaining
Taylor terms and original comparison residuals keep their physical norms.
"""
import argparse
import gzip
import hashlib
import itertools
import json
from fractions import Fraction as Q
from pathlib import Path

import numpy as np

from r623_parameter_and_field_skew import dot, sqrt_upper, upper
from r633_original_source_on_closed_meridians import GEOM, RAYS, SECTORS, unique

D = np.longdouble
UP = D("1.000012")
TINY = D("1e-83")
ORIGINAL = "007744259fd608f1206ea794e70241265fad71715479a3a06173c33ceaa67e6e"
JETS = "09dcbd76ff31959eb75ba3ca31af451082e70d325d35d305ef343946e4880697"
# exp(-2*.07158) < .867, from the first four positive terms of exp(.14316).
STRIP = D(".867")
# sqrt(2)exp(-355*.07158) < 1.30228e-11. Full-family finite field
# h1 <= exp(46s)*2.431e-11 + exp(3s)*2.171001e-7*sqrt(.0142)
#   *sqrt((ell*2.32)^2+ell^4*(2.32^2+.789^2)) < 9.1e-10.
# Use cof<170,V<135,metric<.000037467,kappa-column<66*2.431e-11*sqrt(11.971).
GRAD = D("2.02e-18")
VALUE = D("4.92e-16")
REF = D("1.1540e-13")  # 1.30228e-11 * .008854006
REMAINDER = D("9.19e-17")
CUT_LIFT = D("2.925e-17")


def norms(a, axis=None):
    return np.sqrt(np.sum(a*a, axis=axis, dtype=D))*UP+TINY


def prepare(root):
    nodes = None
    two = []
    for direction, digest in SECTORS:
        with np.load(unique(root,direction+"-full-signed-projections.npz",digest)) as z:
            if nodes is None: nodes=z["nodes"].copy()
            if not np.array_equal(nodes,z["nodes"]): raise ValueError("different clock")
            two.append([z[k] for k in ("projection","projectionRadius","headTimeComplement","angularTail")])
    if nodes.shape!=(4120,) or not np.all(np.diff(nodes)>0): raise ValueError("nonphysical mesh")
    if any(b[0].shape!=(4119,2,7,513) or any(a.shape!=(4119,3) for a in b[1:]) for b in two):
        raise ValueError("incomplete projection")
    geom=json.loads(gzip.decompress(unique(root,"full-material-coefficient-budgets.json.gz",GEOM).read_bytes()))
    if not np.array_equal(np.array(geom["nodes"],dtype=float),nodes): raise ValueError("geometry mismatch")
    w=np.array([r["B"]["w"] for r in geom["rows"]],dtype=D)*UP+TINY
    if not np.all(w>0) or w.max()>D("1.73"):raise ValueError("wrong R497 scale")
    real_floor=np.array([r["B"]["Wmin"] for r in geom["rows"]],dtype=D)/UP
    # R567 used ReW >= .63157 - Wr with max Wr < .25473. The very
    # same defect bounds ReW against the local real datum at every angle.
    # No improvement to signs or floors on the interpolated R607 geometry
    # is used here. Only the frozen R497 source takes this multiplier.
    jf=(D(".37684")/np.maximum(D(".37684"),real_floor-D(".25473")))**D("1.5")*UP
    h=np.diff(nodes.astype(D))
    modes=np.arange(355,513)
    # grams[element, strip/unweighted, derivative/angle/value, FF/FR/RR].
    grams=np.zeros((4119,2,3,3),dtype=D)
    weights=np.stack((STRIP**(modes-355),np.ones(len(modes),dtype=D)))
    values=np.zeros((4119,158,3),dtype=D)
    for e in range(0,4119,16):
        ss=slice(e,min(e+16,4119))
        scale=np.sqrt(h[ss,None,None]/(2*np.arange(7)+1)[None,:,None])
        a,b=(v[0][ss,:,:,355:513].astype(D)*scale[:,None] for v in two)
        # Summands in each of these matrices use the same binary64 nodes
        # and the same stored binary32 Legendre amplitudes. Cross signs
        # therefore follow the signed fields, including opposite phases.
        for k,(x,y) in enumerate(zip((a[:,0],a[:,1]*(3*modes),a[:,1]),
                                     (b[:,0],b[:,1]*(3*modes),b[:,1]),strict=True)):
            for m,xy in enumerate((x*x,x*y,y*y)):
                per=np.sum(xy,axis=1,dtype=D)
                if k==2:values[ss,:,m]=per
                for d in (0,1):grams[ss,d,k,m]=np.sum(per*weights[d],axis=1,dtype=D)
    err,tem,tail=(np.stack((two[0][i],two[1][i])).astype(D)*UP+TINY for i in (1,2,3))
    edge=(nodes[:-1]<nodes[0]+2**-16*1.00001)|(nodes[1:]>nodes[-1]-2**-16*1.00001)
    return grams,err,tem,tail,w,h,edge,jf,values


def raw_price(data,d):
    gr,er,tm,tl,w,h,edge,jf,values=data
    c=[D(float(sum(t*r[j] for t,r in zip(d,RAYS)))) for j in (0,1)]
    ca,cb=c
    def mix(a):return (abs(ca)*a[0]+abs(cb)*a[1])*UP+TINY
    err,tem,tail=map(mix,(er,tm,tl))
    # Extended precision, at most 1106 additions in any entry of gr.
    # This absolute diagonal guard controls cancellation in all mixed sums.
    diag=ca**2*gr[:,:,:,0]+cb**2*gr[:,:,:,2]
    center=np.sqrt(np.maximum(0,diag+2*ca*cb*gr[:,:,:,1])+D("2e-9")*diag+TINY)
    def jets(k,tail_weight):
        j=np.sqrt((center[:,k,:]+err)**2+tem**2+tail_weight*tail**2)*UP+TINY
        # Both true theta and value are estimated independently on the
        # exact same subspace; after Q all physical frequencies are >=1065.
        j[:,2]=np.minimum(j[:,2],j[:,1]/1065*UP+TINY)
        return j
    weighted=jets(0,STRIP**158*UP)
    q=jets(1,D(1))
    relative=norms(weighted[:,:2])*GRAD+VALUE*norms(weighted[:,2])
    # Uniform contour L2 bound on F_b J_b is pointwise in real tau.
    # Integrate its w_b^2 factor on each genuine element. Also retain the
    # independent global integral w_b^4 < 10.438858742.
    ref=REF*min(np.sum(jf*w*w*np.sqrt(h)*weighted[:,2],dtype=D)*UP+TINY,
                np.sqrt(D("10.438858742"))*norms(weighted[:,2]))
    # The companion directed checker proves the L1 (one Fourier
    # coefficient) contour cost 3.366e-14 at j=355. Sum the signed
    # Legendre center one angular mode at a time before enclosing it.
    # In the orthogonal head errors, sum using Parseval in angular index.
    diagv=ca**2*values[:,:,0]+cb**2*values[:,:,2]
    headv=np.sqrt(np.maximum(0,diagv+2*ca*cb*values[:,:,1])+D("2e-9")*diagv+TINY)
    decay=np.sqrt(STRIP**np.arange(158))
    vc=np.sum(headv*decay,axis=1,dtype=D)*UP+TINY
    ev=np.minimum(err[:,2],err[:,1]/1065*UP+TINY)
    tv=np.minimum(tem[:,2],tem[:,1]/1065*UP+TINY)
    zv=np.minimum(tail[:,2],tail[:,1]/1539*UP+TINY)
    # Measured squared time complements concern the exact projection
    # on P6. Storage error belongs to P6 and is perpendicular to it.
    raised=np.sqrt(1/(1-STRIP))*np.hypot(ev,tv)+np.sqrt(STRIP**158/(1-STRIP))*zv
    sparse_ref=D("3.366e-14")*np.sum(jf*w*w*np.sqrt(h)*(vc+raised),dtype=D)*UP+TINY
    ref=min(ref,sparse_ref)
    # R606 full Taylor+expansion: 4.163944e-17+1.851e-17; narrow trial
    # 3.107659e-17; metric<1.92e-26, exterior<2.38e-30, potential<1e-24,
    # trial polar fee<1e-21, frozen subtracted scalar <=4.329382*1.602*7.223e-20.
    # Both R596 free boundary rows vanish on this test identically.
    # The real polar lifting differential is supported on the two 2^-16 edges.
    broad=REMAINDER*norms(q)+CUT_LIFT*norms(q[edge])
    old=D("5.70e-16")*norms(q)
    amount=min(old,(relative+ref+broad)*UP+TINY)*UP+TINY
    return Q(float(amount)),dict(coefficients=[float(ca),float(cb)],finiteField=float(relative),
        reference=float(ref),sparseReference=float(sparse_ref),remainder=float(broad),fullSector=float(old),bound=float(amount))


def clip(poly,a,b,limit):
    new=[]
    for u,v in zip(poly,poly[1:]+poly[:1]):
        x=a*u[0]+b*u[1]-limit;y=a*v[0]+b*v[1]-limit
        if x<=0:new.append(u)
        if (x<0 and y>0) or (x>0 and y<0):
            t=x/(x-y);new.append((u[0]+t*(v[0]-u[0]),u[1]+t*(v[1]-u[1])))
    return new


def source_polygon(root,report):
    data=prepare(root);fees=[]
    x0=Q("1.503783e-9")
    for a,c in zip(report["physicalTests"],report["schur"]["pulse"],strict=True):
        fees.append(Q("1.0001")*sum(Q(a[k]) for k in ("comparison","lowSource","residualReaction"))+x0*Q(c)+Q("1e-70"))
    x,y=map(Q,report["extended"]["rawRays"])
    poly=[(-x,-y),(x,-y),(x,y),(-x,y)]
    dirs={(Q(1),Q(i,16)) for i in range(-16,17)}
    dirs.update((Q(i,16),Q(1)) for i in range(-15,16))
    prices=[]
    for ds in sorted(dirs):
        a,b=ds;raw,row=raw_price(data,ds)
        whole=raw+abs(a)*fees[0]+abs(b)*fees[1]
        poly=clip(clip(poly,a,b,whole),-a,-b,whole)
        row.update(direction=[str(a),str(b)],total=upper(whole));prices.append(row)
    if len(poly)<4 or any((-a,-b) not in poly for a,b in poly):
        raise ValueError("incomplete symmetric source polygon")
    return poly,prices


def observer(poly,report):
    table=report["schur"]
    p,n=[Q(x)*dot(r,r) for x,r in zip(table["post"],RAYS)]
    k=Q(table["skew"])*sqrt_upper(dot(RAYS[0],RAYS[0])*dot(RAYS[1],RAYS[1]))
    delta=1-k*k/(p*n)
    if delta<=0:raise ValueError("determinant not signed")
    def see(g):
        ans=Q(0)
        for x,y in poly:
            if x<0:continue
            a=g[0]*x/p;b=-g[1]*y/n
            h=abs(a+b)+abs(g[0]*y-g[1]*x)*k/(p*n)
            e=(g[0]*y+g[1]*x)**2/(p*n)
            ans=max(ans,abs(a),abs(b),(h+sqrt_upper(h*h+delta*e))/(2*delta))
        return ans
    return see


def strong(root,observe,whole_norm,coords):
    with np.load(unique(root,"direct-intermediate-closed-wave-jets.npz",JETS)) as q:
        a=q["physical"].astype(D);sig=q["sigma"].tolist()
    if a.shape!=(4119,5,8,2) or np.any(a<0) or not np.isfinite(a).all():raise ValueError("incomplete strong jets")
    hi=a.max(axis=-1);lo=a.min(axis=-1);dom=a.argmax(axis=-1);count=64
    ix=np.minimum(count,np.ceil(count*np.divide(lo,hi,out=np.zeros_like(hi),where=hi>0)*UP+TINY).astype(int))
    cost=np.zeros((2,count+1),dtype=D)
    for j,i in itertools.product((0,1),range(count+1)):
        value=Q(0)
        for sign in (-1,1):
            v=(1,sign*Q(i,count)) if j==0 else (sign*Q(i,count),1)
            value=max(value,observe([dot(v,r) for r in RAYS]))
        cost[j,i]=D(upper(value))*UP+TINY
    b=np.minimum(hi*cost[dom,ix],np.sum(a*np.array(list(map(upper,coords)),dtype=D),axis=-1))
    b=np.minimum(b,np.sqrt(np.sum(a*a,axis=-1))*D(upper(whole_norm)))*UP+TINY
    out=[]
    for s,width in enumerate(sig):
        idx=np.unravel_index(np.argmax(b[:,s]),b[:,s].shape)
        out.append(dict(width=width,bound=float(b[idx[0],s,idx[1]]*UP+TINY),cell=int(idx[0]),slot=int(idx[1]),
                        eight=[float(v) for v in b[:,s].max(axis=0)*UP+TINY]))
    return out


def run(root,out):
    if np.finfo(D).nmant<63:raise ValueError("extended accumulator unavailable")
    report=json.loads(unique(root,"original-source-on-both-closed-meridians.json",ORIGINAL).read_bytes())
    poly,prices=source_polygon(root,report);see=observer(poly,report)
    coords=[see([r[j] for r in RAYS]) for j in (0,1)]
    tested=[]
    for m in range(17):
        t=Q(m,16);a=(1-t*t)/(1+t*t);b=2*t/(1+t*t)
        for sign in (-1,1):tested.append(see([a*r[0]+sign*b*r[1] for r in RAYS]))
    yn=min(sqrt_upper(sum(x*x for x in coords)),Q(512,511)*max(tested),Q(report["extended"]["highOriginalNorm"]))
    phase=list(map(Q,report["schur"]["phase"]))
    dy=max(see([phase[0],s*phase[1]]) for s in [-1,1])
    dx=Q("1.503783e-9")+dy/Q(".0054792144706")
    ans=dict(extended=dict(componentBounds=list(map(upper,coords)),highOriginalNorm=upper(yn),deltaXi=upper(dx),
                          totalXi=upper(dx+Q("1.699864e-7"))),
             axialFullSource=[upper(max(abs(v[j]) for v in poly)) for j in (0,1)],
             directions=prices,rationalVertices=[[str(x),str(y)] for x,y in poly],
             fiveStrongWidths=strong(root,see,yn,coords))
    dest=out/"spectrally-weighted-closed-meridian-source.json"
    dest.write_text(json.dumps(ans,sort_keys=True,allow_nan=False)+"\n")
    print("ORIGINAL_SOURCE_ANGULAR_CAUCHY",json.dumps({k:v for k,v in ans.items() if k not in ("directions","rationalVertices")},sort_keys=True),
          "axes",[a for a in prices if "0" in a["direction"]],"vertices",len(poly),hashlib.sha256(dest.read_bytes()).hexdigest(),flush=True)


if __name__=="__main__":
    p=argparse.ArgumentParser();p.add_argument("root",type=Path);p.add_argument("out",type=Path)
    a=p.parse_args();run(a.root,a.out)
