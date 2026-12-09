"""Certify the two R497 constant Dirichlet columns by differentiating the axial center."""
import argparse
import json
from fractions import Fraction as Q
from pathlib import Path

import numpy as np

from material_terminal_common_meridian_traces import DOWN, traces
from r596_full_physical_trial_load import HASH, NAMES
from r596_joined_physical_load import COEFF
from r628_recalibrated_cut_prices import FREQ, MASS, exact, restricted, up
from r628_stencil_field_response import response, SIGNED
from r628_cap_height_segment import INCREMENT, WEIGHTS, outward, sha, unique


def constant_column(side):
    if side == 0:
        wL,wH=Q(".01831563888873"),Q(".01831563888875")
        rL,rH=Q(".998")*wL,Q(".998")*wH
        uL,uH=Q(".9998329249833"),Q(".9998329249834")
        dL,dH=Q("2.1031754751"),Q("2.1031755049")
        if uL*uL>1-rH*rH or uH*uH<1-rL*rL:
            raise ArithmeticError("south cut sphere")
    else:
        wL,wH=Q(".0097332741"),Q(".0097333034")
        uL,uH=Q(".9999809303"),Q(".9999809304")
        rL,rH=Q(".00617566"),Q(".00617569")
        dL,dH=Q("2.1032693151"),Q("2.1032693349")
        if rL*rL>1-uH*uH or rH*rH<1-uL*uL:
            raise ArithmeticError("north cut sphere")
    x=Q((".001181175",".000139511")[side])/Q(".989153")
    D=Q(".000343201")*x
    b=Q("1.0315")*x
    a=Q("1.013")*x
    tmin=(Q(1),Q(".99995"))[side]
    phip=Q("1.010847")*x/(3-uH)
    phi=phip/3
    # h and its axial variation share a fixed A. 1/d0 is negative.
    hhL=(rL-wH/dL)/uH
    hhH=(rH-wL/dH)/uL
    HL,HH=rL/uH,rH/uL
    if hhL<=0:raise ArithmeticError("sign of radial mean")
    zmean=Q(".013")*x+x*D
    eh=rH*zmean/uL
    osc=rH*(uH*phi+b*(1+D)/3)
    alphaRadius=D*D+(hhH+HH)*eh+eh**2+osc**2+rH**2*phip**2
    ratioL=1+hhL*HL-alphaRadius
    ratioH=1+hhH*HH+alphaRadius
    cL=rL*rL/(uH*dH**3*ratioH)
    cH=rH*rH/(uL*dL**3*ratioL)
    coef=abs(Q(("-.000035918233789","-.000004099098897")[side]))
    deltaC=max(abs(coef-cL),abs(coef-cH))
    U=(1+a)/(1-D)**2
    dev=Q(".013")*x+(1+a)*((1-D)**-2-1)
    rem=(dev+U*zmean+(U-1)*(uH*phi+b*(1+D)/3)
         + uH*(Q(".0315")*x+(1+a+b)*D)/(3+uL)
         + uH*(1/tmin-1)*phip)
    # Physical nonconstant cosines of order at least three in H^{-1/2}.
    if Q(".398")**4*40<=1:raise ArithmeticError("cosine mass")
    harmonic=Q(".398")*x
    cap=Q((".000088308",".000015945")[side])
    mixed=rH*b/(wL*dL*dL*(1-D)**2)
    elliptic=rH*wH*(mixed*phip+cap*(phi+phip))/(dL*ratioL)
    raw=Q(("9.506e-11","2.052e-12")[side])
    total=deltaC+cH*(harmonic+rem)+elliptic+raw
    return {k:outward(v) for k,v in dict(
        meanDerivativeRadius=alphaRadius,signedConstantDiscrepancy=deltaC,
        nonconstant=cH*harmonic,geometry=cH*rem,elliptic=elliptic,raw=raw,total=total).items()}


def main(root, out):
    source=json.loads(unique(root,"free-polar-increment.json").read_text())
    segment=json.loads(unique(root,"cap-height-segments.json").read_text())
    wp=unique(root,"retained-cell-squares.npz")
    if sha(wp)!=WEIGHTS or source["actualIncrement"]!=INCREMENT or segment["signed"]!=INCREMENT or segment["weights"]!=WEIGHTS:
        raise ValueError("different material endpoints")
    with np.load(wp) as m:
        h=np.diff(m["nodes"]);pr=m["principal"]
    hs=np.zeros((2,47,5));eta=[]
    for j,(n,s) in enumerate(zip(NAMES,HASH,strict=True)):
        f=unique(root,n+".bin")
        if sha(f)!=s:raise ValueError("different original field")
        y=np.fromfile(f,dtype="<f8")
        hs[:,:,j]=y[:-2].reshape(-1,47)[[0,-1]];eta.append(exact(y[-2])/16)
    controls=[[sum(exact(a)*b for a,b in zip(row,weights)) for row in COEFF] for weights in restricted()]
    cols=[constant_column(i) for i in range(2)]
    rows=[]
    for ss,prior in zip(segment["prices"],source["physicalRows"],strict=True):
        rho=ss["reserve"]
        if rho!=prior["reserve"]:raise ValueError("different positive reserve")
        trace=traces(h,(pr/34+rho)*DOWN);whole=np.zeros(3)
        for i in range(2):
            tmax=max(trace[i]);p=ss["caps"][i]["segmentAndReconstruction"]
            for j,c in enumerate(controls):
                v=up([float(abs(sum(t*exact(a) for t,a in zip(c,zz)))) for zz in hs[i]])
                e=float(abs(sum(x*y for x,y in zip(c,eta))))
                o=(.000060912,.000013053)[i]
                part=o*np.sqrt(np.sum((MASS[1:47]*FREQ[1:47])*v[1:]**2))*(1+2e-9)
                col=cols[i]["total"]*v[0]+part+(1.71713e-8*e*(1+2e-9) if i else 0)
                fee=prior["dyadicError"][i][j]+p+prior["baseError"][i]["primitive"]+tmax*(col+1e-25)
                whole[j]+=prior["center"][i][j]+1.000008*1.00000009*fee
        rows.append(dict(reserve=rho,complete=[outward(x) for x in whole]))
    fields=unique(root,'signed-seven-window-increment.npz')
    original=json.loads(unique(root,'stencil-field-prices.json').read_text())
    if sha(fields)!=SIGNED or original['originalIncrement']!=SIGNED:raise ValueError("different seven-interval source")
    with np.load(fields) as f:
        ii=f['cells'];n=f['nodes'];frames=f['stencil2']
    with np.load(wp) as m:
        if not np.array_equal(n,m['nodes']):raise ValueError("different radial parents")
    keep=~np.isin(ii,[617,618,3392,3393])
    pp=(.061151*np.diff(n)[ii[keep]])[:,None]
    bmax=.061151*max(np.diff(n))
    delta=np.sqrt((.000146334+.000052723*1062*bmax)**2+
                  (.000052723+.021612*1062*bmax)**2+(3.872857*bmax)**2)*1.0000001
    caps=[max(z["complete"]) for z in rows]
    old_caps=[1.431944e-14,1.856196e-14];prices=[]
    for layer,runs in enumerate(original['prices']):
        B=np.sqrt(frames[keep,layer])*1.00000005
        actual=np.sqrt(np.max(np.sum((B[:,0]+pp*(1062*B[:,1]+B[:,2]))**2,axis=0)))*1.00000005
        current=[]
        for r in runs:
            h1,z0,lam=r['trial'],r['extraZ'],r['fraction']
            check=response(r['body'],old_caps,h1,z0)
            if any(abs(check[k]-r['response'][k])>abs(check[k])*3e-7+1e-31
                   for k in ('held','G','xi','field')):raise ValueError("original phase and cap account")
            z=min(z0,outward(lam*actual+delta*h1))
            current.append(dict(fraction=lam,trial=h1,oldZIncrement=z0,incrementZ=z,
                oldCapsOldZ=check,actualColumnsOldZ=response(r['body'],caps,h1,z0),
                oldCapsNewZ=response(r['body'],old_caps,h1,z),both=response(r['body'],caps,h1,z)))
        prices.append(current)
    result=dict(columns=cols,prices=rows,originalFrame=SIGNED,complete=prices)
    for k,group in enumerate(prices):
        r=min(group,key=lambda x:x['both']['held'])
        print('R628_POLAR_AND_STENCIL',k,json.dumps(r),flush=True)
    out.write_text(json.dumps(result,indent=2)+"\n")
    print("R497_AXIAL_CENTER_COLUMNS",json.dumps(dict(columns=cols,prices=rows)),flush=True)


if __name__=="__main__":
    parser=argparse.ArgumentParser();parser.add_argument("root",type=Path);parser.add_argument("output",type=Path)
    args=parser.parse_args();main(args.root,args.output)
