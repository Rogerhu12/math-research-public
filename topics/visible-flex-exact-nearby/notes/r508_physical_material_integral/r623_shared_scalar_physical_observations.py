"""Original physical scalar controls and gauges on the shared two corrected material trials."""
import argparse
import bisect
import json
from fractions import Fraction as Q
from pathlib import Path

import numpy as np

from r607_south_physical_dtn import digest
from r623_native_reference_material_defects import (
    LD,MASS,MODE,SQRTM,RAYS,WEIGHTS,only,correction,side_files,dual_polynomials,gauss,ld)
from r623_wave_parameter_actions import FC,physical_differences
from r623_zero_turn_observation_trials import Sources
from r623_two_material_responses import TURN
from r623_material_probe_phase import cards
from r623_wave_parameter_actions import GLOBAL,LO,HI

UP=LD("1.000002")
TINY=LD("1e-100")
N=355
AM=.43


def nonnegative(a):
    return np.nextafter(np.asarray(np.asarray(a,dtype=LD)*UP+TINY,dtype=float),np.inf).tolist()


def signed(a):
    return np.asarray(a,dtype=float).tolist()


def powers(a,b,l,r,x,n):
    y=ld((2*l-a-b)/(b-a))+ld(2*(r-l)/(b-a))*x
    return np.stack([y**i for i in range(n)],axis=1)


def span_norm(A,w):
    return np.sqrt(np.einsum("q,qcj,qcj->c",w,A,A))


def tap(row):
    return np.asarray(row,dtype=LD)


def origin(path,side):
    # Sources verifies all 24 original banks and both disjoint curvature bands.
    return Sources(path/"model"/"original-parameter-bundle-48218474371",side,path/"geometry")


def root_phase_rows(base,element,nodes):
    cs=cards(base/"phase","actual-field-phase.npz")
    fs=cards(base/"refined","recentered-phase-squares.npz")
    if set(cs)!=set(fs):raise ValueError("different physical phase ranges")
    a=next(a for a,(b,_) in cs.items() if a<=element<b)
    if cs[a][0]!=fs[a][0]:raise ValueError("different actual phase extent")
    with np.load(cs[a][1],allow_pickle=False) as z,np.load(fs[a][1],allow_pickle=False) as f:
        local=nodes[a:cs[a][0]+1]
        for grid in (z["nodes"],f["nodes"]):
            if not (np.array_equal(grid,nodes) or np.array_equal(grid,local)):
                raise ValueError("different true phase nodes")
        k=element-a
        return (np.minimum(z["coefficientL2Squared"][k],f["coefficientL2Squared"][k]).astype(LD),
                z["zeroDerivativeSquared"][k].astype(LD))


def rowdata(src,l,r,x,geo,indices,side):
    k,c,low,high=indices
    B=src.bank;head=B.rows[k][0];clock=B.clock[c]
    left,right=map(Q,head[:2]);ca,cb=map(Q,clock[:2])
    if not (left<=l<r<=right and ca<=l<r<=cb):raise ValueError("wrong piece of signed clock")
    raw=tap(B.data(k)[:,4:7,:N]);raw[:,:,1:]*=np.sqrt(LD(2))
    y=np.einsum("qt,tcj->cqj",powers(left,right,l,r,x,4),raw)
    g,gt0=tap(clock[3:6]),tap(clock[7:10])
    qt=powers(ca,cb,l,r,x,3);gp,ga=qt@g,qt@gt0
    P=gp[:,None]*y[0]/16;V=(ga[:,None]*y[1]+gp[:,None]*y[2])/16
    pr=np.linalg.norm(np.abs(raw).sum(axis=0),axis=1)*UP
    gpmax=min(LD("24.2"),abs(g).sum()+LD(clock[6]))*UP
    gamax=min(LD("1.236"),abs(gt0).sum()+LD(clock[10]))*UP
    near=0 if r<=Q(TURN[0][0]) else 1 if l>=Q(TURN[1][1]) else -1
    # The retained original channel errors are uniform coefficient errors.
    # The 27 factor covers all 355 real orthonormal coefficients.
    e4,e5,e6=tap(head[6:9])*27
    em=tap([gpmax*e4+clock[6]*(pr[0]+e4),
            gamax*e5+gpmax*e6+clock[10]*(pr[1]+e5)+clock[6]*(pr[2]+e6)])/16
    if near>=0:
        if (near==0)!=(side=="south"):raise ValueError("wrong positive hemisphere")
        # The original positive-wing rows pay the full physical field change.
        # Read only the error slots; the signed center above uses exact abscissas.
        _,_,(fp,fv,_,_,_,_)=src.at("scaledMetric",float(l),float(r),np.asarray(x,dtype=float),709)
        ephys=tap([fp,fv])
        estrip=np.zeros(2,dtype=LD)
    else:
        idx=np.searchsorted(geo["left"],float(l),side="right")-1
        if (Q(TURN[0][1])<=l<r<=Q(TURN[1][0]) and idx>=0
            and Q(float(geo["left"][idx]))<=l and r<=Q(float(geo["right"][idx]))):
            shell=Q(LO)<=l and r<=Q(HI)
            d4,d5,d6,n0,n1=physical_differences(geo,idx,shell)[4:]
            estrip=tap([gpmax*d4,gamax*(d5+n0)+gpmax*(d6+n1)])/16
            ephys=em
        else:
            # The two unresolved signs and endpoints use a direct bound on
            # the full true control on the tiny root interval. Drop its center.
            P[:]=0;V[:]=0;ephys=tap([GLOBAL[0,0],GLOBAL[0,2]])
            estrip=np.zeros(2,dtype=LD)
    cur=np.zeros((len(x),N),dtype=LD);curfee=[];curmag=LD(0.)
    for border,j in zip(src.border,(low,high)):
        row=border.rows[j];a,b=map(Q,row[:2])
        if not a<=l<r<=b:raise ValueError("curvature clock gap")
        rawk=tap(border.data(j));last=border.last;first=border.first
        scale=np.full(last-first,np.sqrt(LD(2)),dtype=LD)
        if first==0:scale[0]=1
        cur[:,first:last]=(powers(a,b,l,r,x,4)@rawk)*scale
        curmag+=np.linalg.norm(np.abs(rawk*scale).sum(axis=0))*UP
        curfee.append(LD(row[2])*UP)
    magnitude=tap([gpmax*pr[0]/16,(gamax*pr[1]+gpmax*pr[2])/16,curmag])*UP
    return P,V,cur,ephys*UP,estrip*UP,curfee,magnitude


def half(base,side,out):
    if np.finfo(LD).nmant<63:raise ArithmeticError("long double required")
    with np.load(only(base/"w","installed-weights.npz",WEIGHTS),allow_pickle=False) as z:nodes=z["nodes"]
    info,data=side_files(base/"fields",side);first,end=info["first"],info["end"]
    if (len(nodes)!=4120 or not np.array_equal(nodes[first:end+1],data["nodes.npy"]) or
        not (first==0 or first==2032) or not (end==2032 or end==4119)):
        raise ValueError("original physical mesh changed")
    c=correction(base/"corrector",nodes,side);ec=c["e"]
    if nodes[ec]<HI and LO<nodes[ec+1]:raise ValueError("pulse support meets the radial correction")
    phase_error,phase_zero=root_phase_rows(base,ec,nodes)
    H=data["values.npy"];B=data["interiors.npy"]
    ga=only(base/"model","negative-gauss-time-budgets.npz",FC)
    with np.load(ga,allow_pickle=False) as z:geo={k:z[k] for k in ("left","right","terms")}
    src=origin(base,side)
    allcuts=set(Q(float(f)) for f in np.unique(np.r_[nodes[first:end+1],src.breaks,geo["left"],geo["right"],np.ravel(TURN),LO,HI]))
    allcuts.update(c["X"])
    cuts=sorted(t for t in allcuts if Q(nodes[first])<=t<=Q(nodes[end]))
    cutfloat=[float(t) for t in cuts[:-1]]
    indices=[np.searchsorted(v,cutfloat,side="right")-1 for v in
             (src.bank.starts,src.bank.clock[:,0],src.border[0].starts,src.border[1].starts)]
    element=first;current=-1;x,w,_=gauss()
    gamma=1/np.sqrt(np.cosh(LD(".0108")*np.arange(N,dtype=LD)))
    center=np.zeros((2,2),dtype=LD);fees=np.zeros((4,2,2),dtype=LD)
    phz=np.zeros((3,2),dtype=LD);pzm=np.zeros((2,N),dtype=LD)
    for idx,(l,r) in enumerate(zip(cuts,cuts[1:])):
        while Q(nodes[element+1])<=l:element+=1
        if not first<=element<end:raise ValueError("field piece outside original mesh")
        a,b=map(Q,nodes[element:element+2])
        if current!=element:
            current=element;k=element-first
            raw=np.concatenate((H[k:k+2,:,:2],B[k,:,:,:2]),axis=0).astype(LD)
            coeff=np.einsum('sjc,wc->swj',raw,RAYS)
            abscoef=np.einsum('sjc,wc->swj',abs(raw),abs(RAYS))
            # Original endpoint differences are formed on each literal column
            # before the signed ray, so this is a stable derivative envelope.
            dmajor=np.einsum('jc,wc->wj',abs(raw[1]-raw[0]),abs(RAYS))
            majorV=(np.maximum(abscoef[0],abscoef[1])+np.einsum('s,swj->wj',2/np.arange(3,12,2),abscoef[2:]))*SQRTM
            majorP=(dmajor+2*abscoef[2:].sum(axis=0))*SQRTM/ld(b-a)
            # Keep absolute endpoint amplitudes for finite precision in 1/h.
            ev=majorV.copy();ep=majorP+(abscoef[0]+abscoef[1])*SQRTM/ld(b-a)
        fix=c if current==ec else None
        _,_,_,v,p,cc=dual_polynomials(a,b,l,r,x,coeff,fix)
        evx,epx=ev,ep
        if fix:
            vc,pc=cc;vc,pc=vc[:,:2],pc[:,:2]
            j=bisect.bisect_right(c["X"],l)-1
            dc=np.einsum('s,scj->cj',abs(c["D"][j]).sum(axis=1),abs(c["V"][:,:2]))*SQRTM
            hc=np.einsum('s,scj->cj',abs(c["H"][j]).sum(axis=1),abs(c["V"][:,:2]))*SQRTM
            evx=ev+hc;epx=ep+dc
            ph=[pc*SQRTM,vc*SQRTM*MODE,vc*SQRTM]
            for u,(z,env) in enumerate(zip(ph,(dc,hc*MODE,hc))):
                phz[u]+=ld(r-l)*(span_norm(z,w)+LD("2e-9")*np.linalg.norm(env,axis=1))**2*UP+TINY
            pzm+=ld(r-l)*(np.sqrt(np.einsum("q,qcj->cj",w,ph[0]**2))+LD("2e-9")*dc)**2*UP+TINY
            v=v+vc;p=p+pc
        v=v*SQRTM;p=p*SQRTM;span=ld(r-l)
        P,V,cur,em,eg,kfee,mag=rowdata(src,l,r,x,geo,[z[idx] for z in indices],side)
        for k,(col,test) in enumerate(((P,p),(V,v),(cur,v))):
            center[int(k==2)]+=span*np.einsum("q,qj,qcj->c",w,col,test)
        pn=span_norm(p,w)+LD("2e-9")*np.linalg.norm(epx,axis=1)
        vn=span_norm(v,w)+LD("2e-9")*np.linalg.norm(evx,axis=1)
        ps=span_norm(p*gamma,w)+LD("2e-9")*np.linalg.norm(epx*gamma,axis=1)
        vs=span_norm(v*gamma,w)+LD("2e-9")*np.linalg.norm(evx*gamma,axis=1)
        fees[0,0]+=span*(em[0]*pn+em[1]*vn)*UP
        fees[1,0]+=span*(eg[0]*ps+eg[1]*vs)*UP
        for a0,b0,kf in ((0,97,kfee[0]),(97,355,kfee[1])):
            fees[0,1]+=span*kf*(span_norm(v[:,:,a0:b0],w)+LD("2e-9")*np.linalg.norm(evx[:,a0:b0],axis=1))*UP
        fees[2,0]+=span*LD("3e-9")*(mag[0]*np.linalg.norm(epx,axis=1)+mag[1]*np.linalg.norm(evx,axis=1))*UP
        fees[2,1]+=span*LD("3e-9")*mag[2]*np.linalg.norm(evx,axis=1)*UP
    north=side=="north";h=H[-1 if north else 0,:,:2].astype(LD)
    selected=np.einsum("jc,wc->wj",h,RAYS)
    if north:
        absrow=np.einsum("jc,wc->wj",abs(h),abs(RAYS))
        fees[3,0]+=LD(".000034432437")*np.linalg.norm((abs(selected)+LD("3e-15")*absrow)*SQRTM*(1+MODE**2)**LD(".25"),axis=1)*UP
    pz=(np.sqrt(phase_error[:,None]*phz).sum(axis=0)+
        (np.sqrt(pzm)*np.sqrt(phase_zero)[None,:]).sum(axis=1))*UP+TINY
    meet=H[0 if north else -1,:,:2]
    anchors=[]
    for t in (Q(43,100),Q(.43)):
        coeff=[Q(0)]+[(1-t*t)*j*t**(j-1) for j in range(1,N)]
        ans=[sum(ww*sum(cc*Q(float(xx)) for cc,xx in zip(coeff,meet[:,j])) for j,ww in enumerate(wr)) for wr in ((Q(33,64),Q(1)),(Q(1),Q(-5,8)))]
        anchors.append(ans)
    outer=[sum(ww*Q(float(h[0,j])) for j,ww in enumerate(wr)) for wr in ((Q(33,64),Q(1)),(Q(1),Q(-5,8)))]
    here=dict(side=side,first=first,end=end,steps=len(cuts)-1,center=signed(center),
         error=nonnegative(fees.sum(axis=0)+LD("2e-15")*abs(center)),fees=nonnegative(fees),
         residualPhaseError=nonnegative(pz),phaseEnergy=nonnegative(phz),outer=[str(z) for z in outer],
         anchor=[[float(min(col)),float(max(col))] for col in zip(*anchors)],inputs=info["files"])
    out.mkdir(parents=True,exist_ok=True)
    f=out/(side+"-six-physical-actions.json");f.write_text(json.dumps(here,sort_keys=True,allow_nan=False)+"\n")
    print("CORRECTED_PHYSICAL_ACTIVE_HALF",digest(f),json.dumps(here,sort_keys=True),flush=True)


def interval(x,fee):
    return (np.nextafter(float(LD(x)-LD(fee)),-np.inf),np.nextafter(float(LD(x)+LD(fee)),np.inf))


def merge(base,out):
    halves=[json.loads(only(base,s+"-six-physical-actions.json").read_text()) for s in ("south","north")]
    s,n=halves
    if (s["first"],s["end"],n["first"],n["end"])!=(0,2032,2032,4119) or s["anchor"]!=n["anchor"]:
        raise ValueError("mismatched physical fields at the shared meet")
    phase=json.loads(only(base,"eight-physical-scalar-phase-actions.json").read_text())
    xi=json.loads(only(base,"original-compact-control-on-eight.json").read_text())
    if phase["names"][:2]!=["normal forward","normal reverse"] or phase["names"]!=xi["names"]:
        raise ValueError("different physical source frames")
    # Pxi vanishes off the original 17 compact cells, including both
    # interiors supporting z. Its action on the two shared fields is unchanged.
    if not TURN[0][1]<LO<HI<TURN[1][0]:raise ValueError("compact control touches a moving root")
    e0,e1=map(tap,(s["error"],n["error"]));c0,c1=map(tap,(s["center"],n["center"]))
    center=c0+c1;err=(e0+e1+LD("3e-15")*(abs(c0)+abs(c1)))*UP+TINY
    G=[Q(a)-Q(b) for a,b in zip(s["outer"],n["outer"])]
    p=RAYS@tap(phase["signed"][:2]);px=(abs(RAYS)@(tap(phase["radius"][:2])+LD("3e-15")*abs(tap(phase["signed"][:2])))+
        tap(s["residualPhaseError"])+tap(n["residualPhaseError"]))*UP+TINY
    q=RAYS@tap(xi["center"][:2]);qx=(abs(RAYS)@(tap(xi["radius"][:2])+LD("3e-15")*abs(tap(xi["center"][:2]))))*UP+TINY
    boxes=[]
    for j in range(2):
        boxes.append([interval(center[0,j],err[0,j]),interval(center[1,j],err[1,j]),
           interval(float(G[j]),abs(float(G[j]))*3e-15+1e-100),
           [np.nextafter(s["anchor"][j][0],-np.inf),np.nextafter(s["anchor"][j][1],np.inf)],
           interval(q[j],qx[j]),interval(p[j],px[j])])
    # Published high action bounds on the same F,R fields and the original
    # gauges. The pure scalar phase carries its own normalized-cycle units.
    highrad=np.array([[.00008548550,.00006777758],[.00003268784,.00004013333],
       [.000336809,.000531610],[0.,0.],[2.550527e-9,3.447339e-9],[.008962676,.004577118]],dtype=LD)
    highcenter=np.zeros_like(highrad);highcenter[3]=[LD("2.074366666826663e-18"),LD("-1.6153026163417075e-18")]
    highrad[3]=LD("5e-32")
    Hc=highcenter@RAYS.T;Hr=(highrad@abs(RAYS.T)+LD("3e-15")*(abs(highcenter)@abs(RAYS.T)))*UP+TINY
    delta=[]
    for j,items in enumerate(boxes):
        row=[]
        for i,(a,b) in enumerate(items):
            h0,h1=interval(Hc[i,j],Hr[i,j])
            row.append([np.nextafter(h0-b,-np.inf),np.nextafter(h1-a,np.inf)])
        delta.append(row)
    record=dict(rays=signed(RAYS),order=["original unit scaled metric","frozen curvature",
       "south minus north mean","Möbius amplitude","original pulse weak column","scalar phase cycles"],
       U=boxes,highMinusU=delta,physicalPriors=nonnegative(highrad),
       rootPhaseAdditional=[s["residualPhaseError"],n["residualPhaseError"]],
       pressureScale="Original linear actions on each unnormalized ray. Parameters, gauge multipliers and direct phase of the scalar trial U are zero.",
       input=[digest(only(base,member)) for member in ("south-six-physical-actions.json","north-six-physical-actions.json",
         "eight-physical-scalar-phase-actions.json","original-compact-control-on-eight.json")])
    out.mkdir(parents=True,exist_ok=True);p=out/"six-original-observations-on-the-shared-rays.json"
    p.write_text(json.dumps(record,sort_keys=True,allow_nan=False)+"\n")
    print("SIX_ACTIVE_MATERIAL_RESIDUALS",digest(p),json.dumps(record,sort_keys=True),flush=True)


if __name__=="__main__":
    p=argparse.ArgumentParser(description=__doc__)
    p.add_argument("side",choices=["south","north","join"]);p.add_argument("base",type=Path);p.add_argument("out",type=Path)
    a=p.parse_args()
    if a.side=="join":merge(a.base,a.out)
    else:half(a.base,a.side,a.out)
