"""Assemble the two physical scalar source radii on the retained and zero-node tests."""
import argparse
import json
from fractions import Fraction as Q
from pathlib import Path

import numpy as np

from r607_south_physical_dtn import CollarBank, digest
from r623_adaptive_cap_wave import BANK_SHA
from r623_actual_body_transfer import compression
from r623_native_reference_material_defects import EXTRA, NORMS, RAYS, WEIGHTS, only
from r623_two_material_responses import TURN, VOLUME
from r623_corrected_two_turn_trial_matrix import NATIVE
from r623_two_physical_turn_trace_prices import trace_kernel

LD=np.longdouble
CD=np.clongdouble
UP=LD("1.000002")
TINY=LD("1e-100")
RATE="de68f2bb5cae2a258fa6fca04ef6079291d1a44a93463050470eb8d1692078ed"
POS="81ecfd201118c1250e3eea369022af4866b53c4921bef5859e8a9cc90d0c850a"
MIX=("ae1dad4d3a5f28b43bd005a7480dfc14d22bdff4644a8c8e724854b3ab734439",
     "19230805c74f639fd80fa653e3c0c2d8cbe7494db4611f1426ec836e14723654")
SIGNALS=(4,9)
FREQ=3*np.arange(355,dtype=LD)
MASS=np.r_[LD(1),np.full(354,2,dtype=LD)]


def rec(root,name,sha):
    return json.loads(only(root,name,sha).read_text())


def outward(x):
    a=np.asarray(x,dtype=LD)*UP+TINY
    return np.nextafter(np.asarray(a,dtype=float),np.inf).tolist()


def fft_series(coeff,odd,fold):
    """Ordinary positive harmonic factors and their conjugate negative orders."""
    z=np.asarray(coeff,dtype=CD).copy()
    if fold:
        z[1:]/=np.sqrt(LD(2))
    if odd:
        z[0]=0
        z[1:]*=-1j
    return np.r_[np.conj(z[:0:-1]),z]


def physical_products(bank,e,lo,hi,height,major,variation):
    # Only modes up to 1062 can reach the head through the 709 harmonics.
    short=height[:1063]
    if len(short)<1063:short=np.pad(short,(0,1063-len(short)))
    hh=fft_series(short,False,True)
    aa=hh*(3j*np.arange(-1062,1063,dtype=LD))
    value=np.linalg.norm(height)*UP+TINY
    modes=np.arange(len(height),dtype=LD)*3
    angular=np.linalg.norm(modes*height)*UP+TINY
    hn=np.linalg.norm(major)*UP+TINY
    an=np.linalg.norm(modes*major)*UP+TINY
    hround=LD("2e-15")*np.array([an,an,hn])
    round_norm=np.zeros(3,dtype=LD)
    full=np.zeros((3,355),dtype=LD)
    rows=[]
    for k,(head,_,_) in enumerate(bank.rows):
        l,r=map(Q,head[:2])
        if l>Q(float(hi)) or r<Q(float(lo)):continue
        a=max(l,Q(float(lo)));b=min(r,Q(float(hi)))
        xx=(a+b-2*l)/(r-l)-1
        xr=(b-a)/(r-l)
        center=LD(xx.numerator)/LD(xx.denominator)
        radius=LD(xr.numerator)/LD(xr.denominator)+LD("4e-15")
        whole=bank.coeff(k)
        if np.any(whole[:,:,709:]):raise ValueError("nonzero coefficient beyond original bank order")
        y=whole[:,:,:709].astype(LD)
        if y.shape!=(4,4,709):raise ValueError("wrong signed 709 cubic")
        rows.append((a,b))
        for j,(channel,field) in enumerate(((1,aa),(2,aa),(3,hh))):
            times=[]
            for f in y[channel]:
                z=fft_series(f,channel==1,False)
                prod=np.convolve(z,field)
                times.append(prod[1770:2125])
            times=np.asarray(times)
            v=np.array([1,center,center**2,center**3],dtype=LD)@times
            d=np.arange(4,dtype=LD)@np.abs(times)
            full[j]=np.maximum(full[j],np.abs(v)+radius*d)
            cb=(abs(y[channel,:,0]).sum()+2*abs(y[channel,:,1:]).sum())*UP+TINY
            round_norm[j]=max(round_norm[j],cb*(hround[j]+LD("1.5e-11")*(an if j<2 else hn)))
    if not rows or min(p[0] for p in rows)>Q(float(lo)) or max(p[1] for p in rows)<Q(float(hi)):
        raise ArithmeticError(("missing original cubic on root pad",e))
    if any(rows[i][1]!=rows[i+1][0] for i in range(len(rows)-1)):
        raise ArithmeticError("gap in original root cubics")
    err=round_norm+variation[[1,2,3]]*np.array([angular,angular,value])
    return full*UP+TINY,err*UP+TINY


def root_budget(bank,nodes,rate,source,energy,ww,side,ray,K):
    e=(1216,3159)[side]
    lo,hi=TURN[side];h=LD(nodes[e+1])-LD(nodes[e])
    delta=LD(hi-lo)+LD("4e-15")
    if not nodes[e]<lo<=hi<nodes[e+1]:raise ValueError("different true turn element")
    s=("s","n")[side]
    f=source["sn_"+s][:,0].astype(LD);g=source["ns_"+s][:,0].astype(LD)
    n=max(len(f),len(g));pair=np.zeros((n,2),dtype=LD);pair[:len(f),0]=f;pair[:len(g),1]=g
    w=RAYS[ray];height=pair@w;major=abs(pair)@abs(w)
    info=rate["local"][side]
    if info["side"]!=("south","north")[side]:raise ValueError("changed true root order")
    dj=np.array(info["trueCoefficientsBeforeRawPotential"],dtype=LD)
    dw,dx,dm,dc,dk,_=np.array(info["frame"],dtype=LD)
    fb=LD("1.886e-9")+(LD("12.252")+dc)*dx+LD("8.217")*dc+(LD("2.952")+dm)*dm+LD("10.1")*dw+(LD("7.1")+dw)*dk
    dj[3]+=3*LD("1.726")**2*fb/LD(".612")**LD("2.5")
    hd=np.array(info["bankHeaders"],dtype=LD)
    ext,_=compression(np.r_[0.,1.,hd])
    spectrum,err=physical_products(bank,e,lo,hi,height,major,(dj+ext)*UP+TINY)
    dj=(dj+hd)*UP+TINY
    # The pointwise Christoffel factors are 7 for height and 6 for its derivative.
    v,t,a=np.sqrt(energy[e,:,ray])*np.array([7,6,7])/np.sqrt(h)
    low=np.array([dj[0]*t+dj[1]*a,dj[1]*t+dj[2]*a,dj[3]*v])*UP+TINY
    err+=low
    slot=np.sqrt(spectrum**2@MASS)+err
    d=6*delta*slot[0]/np.sqrt(h*ww[e,0])
    av=7*delta/np.sqrt(h)*np.sqrt(np.sum(slot[1:]**2/ww[e,1:]))
    stationary=delta*(np.linalg.norm(np.sqrt(K*MASS)*(FREQ*spectrum[1]+spectrum[2]))+
                      np.sqrt(np.max(K*FREQ**2))*err[1]+np.sqrt(np.max(K))*err[2])
    z=LD(".061151")*h
    raw=np.sqrt(delta)*slot[0]
    cv=min(np.sqrt(delta)*z,delta*np.sqrt(h))
    angle_z=min(cv*1062,np.sqrt(delta))
    Z=raw+cv*(1062*slot[1]+slot[2])
    Z1=raw+angle_z*slot[1]+cv*slot[2]
    signed=np.array([d+min(av,stationary),Z,Z1])*UP+TINY
    # Independent real coefficient bound on the whole short closed pad.
    am=np.linalg.norm((abs(height)+LD("3e-15")*major)*(3*np.arange(n,dtype=LD)))*UP
    vm=np.linalg.norm(abs(height)+LD("3e-15")*major)*UP
    broad=np.array([LD("3.10")*am,LD("27")*am,LD("66")*vm])+low
    bd=6*delta*broad[0]/np.sqrt(h*ww[e,0])
    ba=7*delta/np.sqrt(h)*np.sqrt(np.sum(broad[1:]**2/ww[e,1:]))
    bv=delta*(np.sqrt(np.max(K*FREQ**2))*broad[1]+np.sqrt(max(K))*broad[2])
    br=np.sqrt(delta)*broad[0];zv=cv*broad[2]
    coarse=np.array([bd+min(ba,bv),br+1062*cv*broad[1]+zv,br+angle_z*broad[1]+zv])*UP+TINY
    return coarse,signed,dict(element=e,root=[lo,hi],
        modelNorm=outward(np.sqrt(spectrum**2@MASS)),remainder=outward(err),
        widths=outward([delta,h]),separateRetained=outward([d,av,stationary]))


def run(base,out):
    if np.finfo(LD).nmant<63:raise ArithmeticError("extended coefficient contraction unavailable")
    native=rec(base,"native-reference-and-pressure-defects.json",NATIVE)
    positive=rec(base,"positive-native-material-source-prices.json",POS)
    correction=rec(base,"actual-root-correction-prices.json",RATE)
    src=np.load(only(base,"two-negative-material-loads.npz",VOLUME),allow_pickle=False)
    with np.load(only(base,"native-reference-defect-squares.npz",native["memberSHA"]),allow_pickle=False) as z:
        nodes=z["nodes"];energy=z["fieldComponentSquared"].astype(LD)
    with np.load(only(base,"installed-weights.npz",WEIGHTS),allow_pickle=False) as z:
        if not np.array_equal(z["nodes"],nodes):raise ValueError("original weight grid")
        principal=z["principal"].astype(LD)
    with np.load(only(base,"extra-physical-principal-weights.npz",EXTRA),allow_pickle=False) as z:
        if not np.array_equal(z["nodes"],nodes):raise ValueError("principal reserve grid")
        keys=z["key"].tolist();extra=z["extra"].astype(LD)
    bank=CollarBank(base/"bank",float(nodes[1216]),float(nodes[3160]))
    if len(bank.files)!=24 or set(bank.files.values())!=set(BANK_SHA):raise ValueError("different signed bank")
    h=np.diff(nodes).astype(LD);hz=LD(".061151")*h
    if len(nodes)!=4120 or not np.array_equal(nodes,src["nodes"]):raise ValueError("root meridian scope")
    sq=[]
    for i,tag in enumerate(("south","north")):
        path=only(base,tag+"-negative-weak-source-energy.npz")
        with np.load(path,allow_pickle=False) as z:
            if not np.array_equal(z["nodes"],nodes[:2033] if i==0 else nodes[2032:]):
                raise ValueError("different negative energy half")
            if not np.array_equal(z["directions"][list(SIGNALS)],RAYS):raise ValueError("different rays")
            sq.append(z["slotSquared"][:,0,list(SIGNALS)].astype(LD))
    negative=np.concatenate(sq)
    if negative.shape!=(4119,2,3):raise ValueError(("negative body slots",negative.shape))
    densities=src["referenceDensitySquares"].astype(LD)
    pressure=[np.load(only(base,s+"-whole-bernstein-mixed.npz",MIX[i]),allow_pickle=False)
              for i,s in enumerate(("south","north"))]
    outrows=[]
    for floor,rho in enumerate((4.79154174e-10,2.43e-10)):
        for ray,w in enumerate(RAYS):
            norm=NORMS[ray];wn=np.sqrt(norm)
            ww=(principal/(2*(1+1/LD(".90")))+LD(rho))*(1-LD("2e-9"))
            key="%g:%g:%d:%g:%g"%(rho,2.1e-6,SIGNALS[ray],.90,.065)
            ww[:,:2]+=LD(".25")*extra[keys.index(key)]*(1-LD("2e-9"))
            if np.any(ww<=0):raise ArithmeticError("missing true weight")
            pads=[];spectral=[];detail=[];zports=np.zeros(2,dtype=LD)
            for side,dat in enumerate(pressure):
                K=dat["kernels"].astype(LD)
                for ki in (4,5):
                    lowerr=(LD(".000265225")+LD(".00001175621") if side==0 else
                            LD(".00007930078")+LD(".00001074336"))
                    higherr=np.array(([.004608234/np.sqrt(1134226),.00002999759] if side==0 else
                                      [.000009356202,.000002433472]),dtype=LD)*UP
                    form=dat["rowErrors"][ki,:,side,1].astype(LD)
                    cen=dat["directCorrection"].astype(LD)@w
                    cenerr=LD("3e-15")*(abs(dat["directCorrection"].astype(LD))@abs(w))
                    ticket=np.linalg.norm(np.sqrt(K[ki])*(abs(cen)+cenerr))+(form+higherr*lowerr)@abs(w)
                    zports[ki-4]+=(ticket/wn)**2
                k=trace_kernel(nodes,ww,side,np.array(TURN[side],dtype=LD))
                pad,signed,details=root_budget(bank,nodes,correction,src,energy,ww,side,ray,k)
                pads.append(pad);spectral.append(signed);detail.append(details)
            pad=np.linalg.norm(np.stack(pads),axis=0)/wn*UP+TINY
            priced=np.linalg.norm(np.stack(spectral),axis=0)/wn*UP+TINY
            low=np.sqrt(negative[:,ray]);coef6=np.sum(negative[:,ray]/ww)/norm
            geomZ=np.array([np.linalg.norm(low[:,0]+a*low[:,1]+hz*low[:,2])/wn
                            for a in (1062*hz,np.minimum(1,1062*hz))])
            g,R=(np.sqrt(densities)@abs(w)).T
            smoothzero=np.linalg.norm(g+hz*R)/wn
            pp=positive["retained"][str(rho)]
            pbody=LD(pp["bodySquared"][ray]);pcut=np.sqrt(LD(pp["cutSquared"][ray]))
            retained=np.array([np.sqrt(coef6+pbody),pcut,pad[0],
                np.sqrt(LD(("2.770096e-5","4.077278e-5")[ray])),
                np.sqrt(LD(("2.476654e-12","8.411430e-10")[ray])),
                np.sqrt(LD(("1.52736e-6","1.78194e-6","1.69787e-6","2.01124e-6")[2*floor+ray])),
                np.sqrt(LD(("6.009e-13","1.779e-12")[ray])),
                np.sqrt(LD(("3.365786e-15","6.691362e-15")[ray])),
                np.sqrt(LD(("2.953886e-15","9.595336e-15")[ray]))])
            negZpos=np.sqrt(np.array([positive["radialDerivativeOnly"][ray],positive["fullZeroH1"][ray]],dtype=LD))
            zitems=np.stack([np.hypot(geomZ,negZpos),pad[1:],np.full(2,smoothzero),np.sqrt(zports),
                np.full(2,np.sqrt(LD(("6.271e-15","1.434e-14")[ray]))),
                np.full(2,np.sqrt(LD(("7.013391e-12","1.767314e-11")[ray]))),
                np.full(2,np.sqrt(LD(("1.957863e-24","4.875465e-24")[ray])))])
            j2=1+(1+1062**2)*(max(h)/11)**2
            zeroSquared=np.sum(zitems,axis=0)**2
            cost=retained.sum()**2+18*(1+1/LD(".065"))*j2*zeroSquared[1]/LD(".0998")
            outrows.append(dict(rho=rho,ray=ray,pad=outward(pad),signedReferencePad=outward(priced),padDetail=detail,
                retainedComponents=outward(retained),retainedSquared=outward(retained.sum()**2),
                zeroComponents=outward(zitems),zeroSquared=outward(zeroSquared),J2=outward(j2),
                scalarComparisonCharge=outward(cost)))
    doc=dict(rows=outrows,scope="One uncertain scalar source on the P6 meridian and its derivative-orthogonal complement. Encoded signed passive center, active borders, control/phase elimination and transverse skew remain separate.",rootBank=list(bank.files.values()),inputs=[VOLUME,NATIVE,POS,RATE,WEIGHTS,EXTRA,*MIX])
    out.mkdir(parents=True,exist_ok=True);p=out/"both-retained-and-zero-source-radii.json"
    p.write_text(json.dumps(doc,sort_keys=True,allow_nan=False)+"\n")
    print("TRUE_SCALAR_MATERIAL_SOURCE",digest(p),json.dumps(outrows,sort_keys=True),flush=True)


if __name__=="__main__":
    p=argparse.ArgumentParser(description=__doc__)
    p.add_argument("base",type=Path);p.add_argument("out",type=Path)
    run(**vars(p.parse_args()))
