"""Recover physical strong slots of the change in the actual five-border low solve."""
import argparse
import gzip
import hashlib
import json
from fractions import Fraction as Q
from pathlib import Path

import numpy as np

from r623_parameter_and_field_skew import dot, sqrt_upper, upper
from r633_original_source_on_closed_meridians import CORRECTED, GEOM, RAYS, WEIGHT, unique
from r633_original_source_angular_contours import JETS, ORIGINAL, observer

D = np.longdouble
UP = D("1.000012")
TINY = D("1e-76")
N = 1062
EXTRA = "1565cfd18968f640b66f16a3e8f6bfced380b670fb4d16260928bb5f0fa37bd3"
POLY = "7d6a7050494f1fd55352d5d6b6bf6ab11fbea3d3469b2b4d5f2c56e555f91012"
RESERVE = "a89028554a9914adc426f8b2fc48fb1b3c5beafd77020e2b2208c3048300cb05"
LOW = "1fc79fa774a8a02f9089dff4163fb3554d90ca4c07e95ae16b59415ba3a4325c"
LIFT = "d0f5a3b9ded19166787f4f7441842910b81394f35183305bb1dd4a42220ccc08"
PIVOT = Q(".0054792144706")


def read(root, name, digest):
    return json.loads(unique(root, name, digest).read_bytes())


def rational_upper(value):
    return Q(float(D(value)*UP+TINY))


def decimal_upper(q):
    return D(upper(q))*UP+TINY


def support(see, widths):
    return max(see([widths[0],sign*widths[1]]) for sign in (-1,1))


def source_rays(root, observe, orig):
    terminal=read(root,"stronger-physical-source-in-the-original-shift.json",RESERVE)
    full=[a for a in terminal["tests"] if a["alpha"]=="1/4"]
    if len(full)!=1 or not full[0]["fullCertified"] or not full[0]["matrix"]["certified"]:
        raise ValueError("missing complete quarter reserve")
    fits=read(root,"corrected-bare-force-and-material-reactions.json",CORRECTED)
    lift=read(root,"coupled-closed-meridian-lift.json",LIFT)
    keys=[f"4.79154e-10:2.1e-06:{i}:0.9:0.065" for i in (4,9)]
    with np.load(unique(root,"extra-physical-principal-weights.npz",EXTRA)) as f:
        rex=[f["extra"][f["key"].tolist().index(k)].astype(D) for k in keys]
    with np.load(unique(root,"installed-weights.npz",WEIGHT)) as f:
        principal=f["principal"].astype(D)
    if principal.shape!=(4119,3) or any(a.shape!=(4119,2) or np.any(a<0) for a in rex) or np.any(principal<0):
        raise ValueError("incomplete retained weights")
    # Both ray sources are priced in the ONE actually certified Ray 9
    # quarter reserve. The Ray 4 field never inherits its own quarter gate.
    quarter=principal/(2*(1+1/D(".82")))+D("4.79154e-10")
    quarter[:,:2]+=rex[1]/16
    beta=Q(18)*(1+1/Q(".065"))/Q(".0998")
    hrows=[];combined=[];rows=[]
    for k,key in enumerate(keys):
        w=principal/(2*(1+1/D(".90")))+D("4.79154174e-10")
        w[:,:2]+=rex[k]/4
        ratio=rational_upper(np.max(w/quarter))
        pair=fits["rows"][key]["best"]
        ordinary,derivative=list(map(Q,pair["ordinaryAndDerivative"][0]))
        gamma=pair["originalBorders"]["gamma"]
        gauge=sqrt_upper(sum((abs(Q(c))+Q(r))**2 for c,r in zip(gamma["center"],gamma["radius"],strict=True)))
        quarter_cost=sqrt_upper(ratio*ordinary**2+beta*derivative**2)*10000+10**8*gauge
        prior=lift["rays"][k]
        error=min(quarter_cost,Q(prior["residual"][0]))
        # X can be a product-space trial. Its scalar component has norm
        # at most ||H||+||H-X||. Both controls stay in the true residual.
        hrows.append(Q(prior["wave"])+Q(prior["trialDifference"][0])+error)
        combined.append(Q(prior["trialDifference"][0])+error)
        rows.append(dict(ray=(4,9)[k],ordinary=upper(ordinary),derivative=upper(derivative),
                         weightRatio=upper(ratio),gauge=upper(gauge),quarterError=upper(quarter_cost),
                         scalarLow=upper(hrows[-1]),highMinusLow=upper(combined[-1])))
    delta_phase=support(observe,list(map(Q,orig["schur"]["phase"])))/PIVOT
    dh=support(observe,hrows)+delta_phase*(Q(".034803794")+Q(".0036"))
    dh_total=support(observe,combined)+delta_phase*(Q(".034803794")+Q(".0036"))
    p_eta=(Q("8.860493e-6")+Q("11.367164")*Q("3.358096e-11")+Q("64.282028")*Q("1.002192e-11")
           +Q("2.002378")*Q("2.983159e-6")*Q(".707106782")+Q(".538602")*Q("3.075e-18"))
    p_k=(Q("5.634054e-11")+Q("1.577547")*Q("3.358096e-11")+Q("1.578631")*Q("1.002192e-11")
         +Q(".02596661")*Q("2.983159e-6")*Q(".707106782")+Q(".001303690")*Q("3.075e-18"))
    eta=(support(observe,[Q(a["parameters"][0]) for a in lift["rays"]])+p_eta*delta_phase)/16
    kap=support(observe,[Q(a["parameters"][1]) for a in lift["rays"]])+p_k*delta_phase
    total_product=sqrt_upper(dh_total**2+(16*eta)**2+kap**2)+Q("7.158933e-10")
    return rows,dh,delta_phase,eta,kap,total_product


def trace_prices(nodes,energy):
    n=3*np.arange(355,dtype=D)
    k=np.sqrt(1+n*n)
    mass=np.where(n==0,D(1),D(".5"))
    L=nodes[-1]-nodes[0]
    t=(nodes-nodes[0])[:,None]
    # Neumann reproducing kernel on the full physical annulus in the
    # H1 norm with angular derivative and normalized physical angle.
    H=(1+np.exp(-2*t*k))*(1+np.exp(-2*(L-t)*k))/(2*k*(-np.expm1(-2*L*k)))
    H=np.maximum(H[:-1],H[1:])*UP+TINY
    l2=[];uniform=[]
    for order in range(3):
        a=H*n**(2*order)
        l2.append(np.sqrt(a.max(axis=1))*energy*UP+TINY)
        uniform.append(np.sqrt((a/mass).sum(axis=1))*energy*UP+TINY)
    return np.array(l2),np.array(uniform)


def profile(rows, high, energy, dxi, eta, kappa, nodes):
    def col(section,k):
        return np.array([r[section][k] for r in rows],dtype=D)
    w,iw,u,W,J,amin,amax,E,D0,K=[col("G",k) for k in ("w","iw","u","W","J","amin","Amax","E","D0","K")]
    F=np.array([r["F"][1] for r in rows],dtype=D)
    chi=col("G","chi");sg=col("G","shell");active=col("G","active")
    X=col("B","X")+D(".010301");M=col("B","M")+D(".00001801");C=col("B","C")+D(".00001001")
    if min(W.min(),amin.min(),w.min(),iw.min())<=0 or np.any(F<0):raise ValueError("geometry loses positivity")
    jl=J*(2*K+3*F/W); V=w*w*jl
    xc=chi*J*F/D(".242"); Athe=D0+xc
    lam=D(7)/2048
    g=eta*col("G","g")+dxi*lam**2*sg
    gp=eta*D("24.2")*active+dxi*lam*sg
    gpp=eta*2502*w*w*active+dxi*sg
    fp=gp/np.sqrt(W)
    ft=gpp/np.sqrt(W)+gp*J*w*(D("1.54")*X+D(".72")*M)
    metric=(gp*J*w*(D("1.54")*C+D(".72")*M)+
            2*g*w*w*J*(X+C+2*K*D("2.23"))+
            w*w*J*F*(g*(1+6*D("2.23")/W)+chi*(2*g*(1+1/D(".242"))+gp*iw*D("1.54")/D(".242"))))
    frozen=kappa*np.minimum(66,2*col("B","w")**2*col("B","J")*UP)
    # Integrate the actual high differential as a value source before the
    # finite projection. All physical slots use sup in the true annulus.
    # The compact term is bounded AFTER projection by |3*354| in angular L2.
    hv=amax*high[:,3]+2*E*high[:,4]+D0*high[:,5]+jl*(
        D("1.54")*high[:,1]+D(".72")*high[:,2]+high[:,0])+N*xc*iw*high[:,2]
    fval=(w*w*hv+metric+frozen)*UP+TINY
    heights,sup=trace_prices(nodes,energy); h0,h1,h2=heights
    # For uniform psi on [a,b], ||k_t|| <= sqrt((b-a)/3). Choose only
    # intervals containing the WHOLE element and use genuine adjacent rows.
    ends=nodes[1:];starts=nodes[:-1]
    walks=(0,.00025,.0005,.001,.002,.004,.008,.016,.032,.064,.128,.256)
    PT=np.hypot(amax,E)*UP
    DT=np.sqrt((N*E)**2+(N*Athe)**2+V**2)*UP
    pressure=np.full(len(rows),np.inf,dtype=D)
    for i in range(len(rows)):
        mid=(starts[i]+ends[i])/2
        for width in walks:
            a=min(starts[i],max(nodes[0],mid-D(width)/2))
            b=max(ends[i],min(nodes[-1],mid+D(width)/2))
            j=max(0,int(np.searchsorted(nodes,a,side="right"))-1)
            k=min(len(rows),int(np.searchsorted(nodes,b,side="left")))
            I=slice(j,k)
            length=b-a
            first=energy*np.max(PT[I])/np.sqrt(length)+np.max(fp[I])
            change=(np.sqrt(length/D(3))*energy*np.max(DT[I])+length*np.max(fval[I])/np.sqrt(D(3)))
            pressure[i]=min(pressure[i],(first+change)*UP+TINY)
    Ut=(pressure+fp+E*h1)/amin*UP+TINY
    Uta=N*Ut*UP+TINY
    st=iw*iw*(Uta+u*h1)*UP+TINY
    tt=iw*iw*(h2+u*Ut)*UP+TINY
    ss=(2*E*st+D0*tt+jl*(D("1.54")*iw*Ut+D(".72")*iw*h1+h0)+
        iw*iw*(ft+fval+N*xc*h1))/amin*UP+TINY
    ev=np.sqrt(D(709))*UP
    low=np.stack([sup[0],ev*iw*Ut,iw*sup[1],ev*ss,ev*st,
                  np.minimum(ev*tt,iw*iw*(sup[2]+u*ev*Ut)),ev*iw*iw*Ut,iw*iw*sup[1]],axis=1)*UP+TINY
    return low,pressure,fval


def run(folder,out):
    original=read(folder,"original-source-on-both-closed-meridians.json",ORIGINAL)
    angular=read(folder,"spectrally-weighted-closed-meridian-source.json",POLY)
    poly=[tuple(map(Q,v)) for v in angular["rationalVertices"]]
    if len(poly)!=128 or sum(x!=0 for x,y in poly)<50:raise ValueError("incomplete true source polygon")
    see=observer(poly,original)
    rays,dh,dx,eta,kap,product=source_rays(folder,see,original)
    m=json.loads(gzip.decompress(unique(folder,"full-material-coefficient-budgets.json.gz",GEOM).read_bytes()))
    with np.load(unique(folder,"all-material-real-jets.npz",LOW)) as f:
        nodes=f["nodes"]; old=f["physical"].astype(D)
    if not np.array_equal(nodes,np.array(m["nodes"])) or old.shape!=(4119,8):raise ValueError("unmatched low jets")
    with np.load(unique(folder,"direct-intermediate-closed-wave-jets.npz",JETS)) as f:
        h=f["physical"][:,0].astype(D)
        if f["sigma"][0]!=0 or h.shape!=(4119,8,2):raise ValueError("incomplete real high profile")
    y=[Q(v) for v in angular["extended"]["componentBounds"]]
    high=(h@np.array([decimal_upper(t) for t in y]))*UP+TINY
    low,p,f=profile(m["rows"],high,decimal_upper(dh),decimal_upper(dx),decimal_upper(eta),decimal_upper(kap),nodes.astype(D))
    total=(old+high+low)*UP+TINY
    if not np.isfinite(total).all() or min(total.min(),old.min(),h.min())<0:raise ValueError("invalid joint material bounds")
    out.mkdir(exist_ok=True,parents=True)
    np.savez_compressed(out/"closed-material-low-flux-profile.npz",nodes=nodes,
        heldOriginal=old.astype(float),closedHigh=(high*UP+TINY).astype(float),lowChange=(low*UP+TINY).astype(float),
        sum=(total*UP+TINY).astype(float),radialFlux=(p*UP+TINY).astype(float),
        absoluteValueSource=(f*UP+TINY).astype(float))
    def peaks(a):
        return dict(peaks=[float(x) for x in a.max(axis=0)*UP+TINY],cells=a.argmax(axis=0).tolist(),
                    passed=int(np.count_nonzero(np.max(a,axis=1)*UP<D(".001"))))
    ans=dict(rays=rays,lowChangeH1=upper(dh),phaseChange=upper(dx),etaChange=upper(eta),kappaChange=upper(kap),
             heldTotalProduct=upper(product),phase=angular["extended"],addedHigh=peaks(high),
             originalWithHigh=peaks(old+high),measuredLowChange=peaks(low),allAnnularSlots=peaks(total))
    dest=out/"closed-meridian-low-response-on-the-material.json"
    dest.write_text(json.dumps(ans,sort_keys=True,allow_nan=False)+"\n")
    print("ORIGINAL_CLOSED_LOW_RECOVERY",dest.read_text(),flush=True)


if __name__=="__main__":
    p=argparse.ArgumentParser()
    for key in ("folder","out"):p.add_argument(key,type=Path)
    a=p.parse_args();run(a.folder,a.out)
