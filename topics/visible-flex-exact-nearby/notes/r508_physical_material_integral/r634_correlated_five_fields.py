"""Certified angular mean and primitive of the full inhomogeneous material forcing."""
import ctypes
import gzip
import itertools
import json
import math
from fractions import Fraction as Q
from pathlib import Path

import numpy as np

import r634_joint_cap_pairing as joint
import r634_two_cap_incidences as old
import r634_critical_cap_residuals as critical
from r634_physical_pressure_head import ORIGINAL, TRANSFORM, UP, PAD, cap_prices


def control_grid(control, directions, width, quad):
    nodes,weights,basis,slope,fft,head = quad
    freq = 3*np.arange(old.ORDER+1)
    # Differentiate before combining. Errors of signed sums are controlled by
    # the same sums with absolute coefficients applied to the original caps.
    rate = 3*np.diff(control,axis=0)/width
    v = np.einsum("qm,mjks,kh->sqhj",basis,control,directions,optimize=True)
    vt = np.einsum("qm,mjks,kh->sqhj",slope,rate,directions,optimize=True)
    y,p = v
    yt,pt = vt
    scale = np.full(len(freq),math.sqrt(2)); scale[0] = 1.
    hats = np.stack((y,p,yt,pt,-freq*y,-freq*yt,-freq**2*y,-freq*p),axis=2)
    grid = fft.grid(hats*scale,[0,0,0,0,1,1,0,1]).transpose(2,0,1,3)
    bc = 1.415*UP*np.max(abs(control),axis=0)
    bt = 1.415*UP*np.max(abs(rate),axis=0)
    y,p = bc[:,:,0],bc[:,:,1]
    yt,pt = bt[:,:,0],bt[:,:,1]
    f = freq[:,None]
    bound = [x.sum(axis=0)@abs(directions) for x in (y,p,yt,pt,f*y,f*yt,f*f*y,f*p)]
    return grid,bound


def measured(control,directions,width,coeff,maximum,quad):
    _,weights,_,_,_,head = quad
    g,bc = control_grid(control,directions,width,quad)
    y,p,yt,pt,ya,yta,yaa,pa = g
    d,s,k,v,da,sa,ga = coeff[:,:,None,:]
    moment = p+d*yt+s*ya
    r = pt-sa*yt-s*yta-ga*ya-k*yaa+v*y
    ma = pa+da*yt+d*yta+sa*ya+s*yaa
    Y,P,T,Pt,Ya,Ta,Yaa,Pa = bc
    D,S,G,V,Da,Sa,Ga = maximum
    m = P+D*T+S*Ya
    res = Pt+Sa*T+S*Ta+Ga*Ya+G*Yaa+V*Y
    mder = Pa+Da*T+D*Ta+Sa*Ya+S*Yaa
    def rms(val,amp):
        return UP*(np.sqrt(weights@np.mean(val*val,axis=-1))+8e-10*amp)+PAD
    mo,re,mat,h,t,ha,ta,haa = [rms(v,c) for v,c in zip(
        (moment,r,ma,y,yt,ya,yta,yaa),(m,res,mder,Y,T,Ya,Ta,Yaa))]
    # Each column of head.T is a literal normalized spherical cosine sampled
    # using the same deterministic radix-two synthesis. Derivative uses 3j.
    rc = (r@head.T)/head.shape[1]
    prices = UP*(np.sqrt(np.einsum("q,qhj->hj",weights,rc*rc))+1e-8*res[:,None])+PAD
    high = head.shape[0]
    prim = UP*np.sqrt(np.sum((prices[:,1:]/(3*np.arange(1,high)))**2,axis=1)
                      +(re/(3*high))**2)+PAD
    return mo,re,mat,h,t,ha,ta,haa,np.minimum(prim,re/3)*UP+PAD,prices[:,0]


def measure(work):
    original = joint.unique(work/"original","material-eight-shard-0-47927124421/rows.bin")
    bank = old.CollarBank(original.parent.parent,old.SOUTH[0]-1e-13,old.NORTH[1]+1e-13)
    assert bank.files == {f"material-eight-shard-{i}-47927124421":s for i,s in enumerate(old.BANK_SHA)}
    geo_file = joint.unique(work/"actual","full-material-coefficient-budgets.json.gz")
    edges,delta,geo = old.certified_geometry(geo_file,work/"weighted-geometry.json.gz")
    with gzip.open(geo_file,"rt") as f: rows = json.load(f)["rows"]
    physical = []
    for row in rows:
        g = row["G"]; a = math.sqrt(1/g["amin"])
        physical.append((a,a*g["iw"]/g["W"],math.sqrt(g["Amax"])*g["w"]*7.279))
    physical = np.array(physical)*UP+PAD
    dirs = [joint.unique(work/"incidents",s+"-cap-physical-data.npz").parent for s in critical.SIDES]
    meta = [json.loads((p/"receipt.json").read_text()) for p in dirs]
    assert all(m["banks"]==old.BANK_SHA and m["bodyGeometry"]==joint.digest(geo_file) for m in meta)
    nodes,weights=old.gauss(7)
    fft=old.Synthesis(ctypes.CDLL(str((work/"synthesis.so").resolve())),2048)
    scale=np.full(33,math.sqrt(2));scale[0]=1.
    head=fft.grid(np.eye(33)*scale,0)
    quad=nodes,weights,old.bernstein(3,nodes),old.bernstein(2,nodes),fft,head
    records=[]
    previous=joint.TIMES[0]
    for ll,rr in itertools.zip_longest(joint.cells(dirs[0],meta[0],False),joint.cells(dirs[1],meta[1],True)):
        assert ll is not None and rr is not None and ll[0]==rr[0]
        (idx,lf,rt,tag),X=ll;Y=rr[1];i=int(idx);k=int(tag)
        a,b=map(Q,bank.rows[i][0][:2]);left=max(a,joint.TIMES[k]);right=min(b,joint.TIMES[k+1])
        assert previous==left<right and (lf,rt)==(float(left),float(right))
        previous=right
        h=float(right-left);which=int(k>=2)
        sl=old.select(edges,left,right)
        sq_a,sq_D,inv_D=physical[sl].max(axis=0)
        A,drift=np.max(geo[sl],axis=0)[3:5]
        cc=old.Cubic(bank,i,fft); coeff=cc.at(left,right,nodes)
        rates=UP*np.max(delta[sl],axis=0)
        comp,comp_a=old.compression(bank.rows[i][0])
        change=(rates+comp)*UP+PAD
        der=UP*(2.719/.005*rates[:3]*np.maximum(1,np.log(5.e9/np.maximum(rates[:3],1e-85)))+comp_a)+PAD
        at=A*A*(cc.maximum[4]+der[0])
        ct=A*(cc.maximum[5]+der[1]+drift*(cc.maximum[4]+der[0]))
        mu=(20.35,2.1964)[which]
        dist=(float(left)-old.SOUTH[1] if which==0 else old.NORTH[0]-float(right))
        dlo=max(0.,dist-2e-14)
        dhi=dlo+h+5e-12
        if k in (0,3):
            assert dhi<.0008
            wgt=14*math.sqrt(h/mu)
        else:
            vc=bank.coeff(i)[3,:,:709].copy();vc[:,1:]*=2
            angular=np.sum(abs(vc)*3*np.arange(709))
            ub=np.max(old.power_bernstein(cc.physical[:,3,:]))+1e-10*cc.maximum[3]+UP*np.pi*angular/6144
            z2=max(0.,(-ub-comp[3])/4.8/UP-2e-7)
            wgt=h/math.sqrt(z2) if z2>0 else math.inf
            if dhi<.0008:
                wgt=min(wgt,14*h/(math.sqrt(mu)*(math.sqrt(dlo)+math.sqrt(dlo+h))))
                if dlo>0:wgt=min(wgt,math.sqrt(h*math.log1p(h/dlo)/mu))
        assert math.isfinite(wgt)
        # Mean V_b from this exact original slab. Its time Bernstein hull on
        # the whole slab is allowed; true kappa differs by at most 2e-7.
        v0=bank.coeff(i)[3,:,0]
        err0=11.0001*bank.rows[i][0][5]+1e-14
        vmin=float(np.min(old.power_bernstein(v0[:,None]))) - err0 - 1e-10*sum(abs(v0))
        z=min((2.905081,.935773)[which],math.sqrt(max(0.,-vmin/.214+2e-7))*UP+PAD)
        vals=[]
        for ctrl,L in zip((X,Y),TRANSFORM):
            mo,re,ma,y,t,ya,ta,yaa,primitive,mean=measured(ctrl,L,h,coeff,cc.maximum,quad)
            m=mo+change[0]*t+change[1]*ya
            m_a=ma+der[0]*t+change[0]*ta+der[1]*ya+change[1]*yaa
            flux=change[1]*t+change[2]*ya+drift*m
            val=change[3]*y
            # mean(d_theta flux)=0, periodic integration gives the full
            # primitive of the derivative up to one free constant.
            primitive+=flux+val/3
            mean+=val
            e0=h*sq_a*m+wgt*np.hypot(inv_D*primitive,mean)
            force=re+val+der[1]*t+change[1]*ta+der[2]*ya+change[2]*yaa+ct*m+drift*m_a
            e1=h*(sq_D*(at*m+A*m_a)+2*sq_a*m)+wgt*sq_a*force
            vals.append(UP*np.stack((e0,e1))+PAD)
        records.append((which,z,max(1,sq_a/2)*UP,np.array(vals)))
    assert previous==joint.TIMES[-1] and len(records)==meta[0]["cells"]==meta[1]["cells"]==3933
    return records,meta

def run(work,out):
    work=Path(work)
    before=joint.unique(work/"original-pair","complete-signed-costs.json")
    assert joint.digest(before)==ORIGINAL
    data=json.loads(before.read_text())
    cfile=joint.unique(work/"original-pair","critical-costs.json")
    assert joint.digest(cfile)==data["criticalSHA256"]
    critical_data=json.loads(cfile.read_text())
    shift,ec,w,cc,cap_detail=cap_prices(work,data,critical_data)
    records,meta=measure(work)
    np.savez_compressed(Path(out).parent/'all-local-physical-residuals.npz',half=[r[0] for r in records], z=[r[1] for r in records], coupling=[r[2] for r in records], forcing=np.stack([r[3] for r in records]))
    assert [m["result"] for m in meta]==data["incidentSHA256"]
    Ls,Ln=TRANSFORM
    def propagate(x):
        return abs(Ln).T@np.asarray(x)@abs(Ls)
    oldcenter=np.asarray(data["center"])
    center=Ln.T@oldcenter@Ls+shift
    g0,g1=np.array(critical.G0,dtype=float),np.array(critical.G1,dtype=float)
    grouped=[]
    sub=[]
    for e in range(2):
        cap_vol=np.zeros((6,6)); vol_vol=np.zeros((6,6))
        seq=[x for x in records if x[0]==e]
        if e:seq.reverse()
        near=np.zeros((2,6));far=np.zeros((2,6))
        zmax=(2.905081,.935773)[e]
        for _,z,m,ab in seq:
            v=ab[e];f=ab[1-e]
            near+=v;far+=f
            # The complete *current* interval is included on the near leg.
            col=m*z*np.minimum(np.outer(f[1],g0[e]*near[0]),np.outer(f[0],g1[e]*near[1]))
            vol_vol+=col.T if e else col
            col=m*zmax*np.outer(f[1],w[e])
            cap_vol+=col.T if e else col
        grouped.append(near*UP+PAD)
        sub.append([np.minimum(vol_vol*UP+PAD,propagate(data["farSourceNearVolume"][e])*UP+PAD),
                    np.minimum(cap_vol*UP+PAD,propagate(data["farSourceNearCap"][e])*UP+PAD)])
    v0,v1=grouped
    def outer(n,s):
        return np.outer(n,s)
    mv=.3951*np.minimum(outer(g0[1]*v1[0],g1[0]*v0[1]),outer(g1[1]*v1[1],g0[0]*v0[0]))
    mc=.3951*(outer(w[1],g1[0]*v0[1])+outer(g1[1]*v1[1],w[0]))
    ce=propagate(np.sum(data["coefficientErrors"],axis=0))
    # guard also covers all rounded linear combinations of signed body and
    # endpoint integrals. The old per-cell arithmetic absolute envelope is
    # propagated with abs(Ls),abs(Ln); small cancellation never shrinks it.
    sumabs=propagate(abs(np.asarray(data["signedEnd"]))+abs(np.asarray(data["signedInterior"])))
    radius=UP*(ec+cc+ce+sum(x for v in sub for x in v)+mv+mc+1e-11*(sumabs+abs(shift)))+PAD
    oldrad=propagate(data["radius"])*UP+1e-11*(sumabs+1)+PAD
    old=Ln.T@oldcenter@Ls
    lo=np.maximum(center-radius,old-oldrad)
    hi=np.minimum(center+radius,old+oldrad)
    # Cover subtraction and intersection endpoint rounding in both directions.
    guard=1e-12*(np.abs(center)+oldrad+radius+1)+PAD
    lo-=guard;hi+=guard
    assert np.isfinite(lo).all() and np.isfinite(hi).all() and (lo<=hi).all()
    # A 3-by-3 determinant is separately affine in each of its nine entries.
    # Scale to a signed integer enclosure for all 512 vertices of every box.
    den=10**8
    mins=[]
    for rows in itertools.combinations(range(2,6),3):
        for cols in itertools.combinations(range(2,6),3):
            a=lo[np.ix_(rows,cols)].ravel();b=hi[np.ix_(rows,cols)].ravel()
            box=[(math.floor(Q(float(v))*den),math.ceil(Q(float(u))*den)) for v,u in zip(a,b)]
            def det(t):
                a,b,c,d,e,f,g,h,i=t
                return a*(e*i-f*h)-b*(d*i-f*g)+c*(d*h-e*g)
            d=[det(t) for t in itertools.product(*box)]
            mins.append([rows,cols,str(min(d)),str(max(d))])
    (Path(out).parent/"critical-switches.json").write_text(json.dumps(cap_detail.pop("switches"),default=lambda x:x.tolist() if hasattr(x,'tolist') else str(x))+"\n")
    result=dict(sourceBefore=ORIGINAL,criticalBefore=data["criticalSHA256"],matrixSouth=Ls.tolist(),
        matrixNorth=Ln.tolist(),oldBlockHashes=[m["blocks"] for m in meta],
        bodyGeometry=meta[0]["bodyGeometry"],cells=len(records),cap=cap_detail,
        signedCenter=center.tolist(),firstPressureChange=shift.tolist(),firstPressureRadius=ec.tolist(),
        fullCapCap=cc.tolist(),fullCapWeak=w.tolist(),nearForcing=[x.tolist() for x in grouped],
        farSourceVolumeAndCap=[[p.tolist() for p in x] for x in sub],midVolumeVolume=mv.tolist(),
        midVolumeCap=mc.tolist(),coefficientErrors=ce.tolist(),newRadius=radius.tolist(),
        lo=lo.tolist(),hi=hi.tolist(),minorNumerators=mins,minorDenominator=str(den**3))
    out=Path(out);out.write_text(json.dumps(result,sort_keys=True,allow_nan=False)+"\n")
    print("COMPLETE_CORRELATED_CAP_ROWS",json.dumps({k:result[k] for k in ("lo","hi","minorNumerators","minorDenominator","fullCapWeak")}),flush=True)
    print("OUTPUT_SHA256",joint.digest(out),flush=True)

if __name__=="__main__":
    import sys
    run(Path(sys.argv[1]),Path(sys.argv[2]))
