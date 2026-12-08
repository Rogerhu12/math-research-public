"""C2 meridian reconstruction supported on short, independently selected end collars."""
import hashlib,json,math,sys
from fractions import Fraction as F
from pathlib import Path
import numpy as np
from r508_material_scalar import Ball
from r602_c2_meridian_frames import (coefficients,digest,endpoint_jets,field_parts,
                   original_legendre,original_power,physical_prices,spatial_prices)
from material_terminal_c2_source_response import components
from material_terminal_explicit_trial import geometry,combined_taylor

def constants(coeff):
    cap=[];sq=[]
    for _ in range(3):
        n=len(coeff)-1
        bs=[sum(a*F(math.comb(j,i),math.comb(n,i)) for i,a in enumerate(coeff[:j+1])) for j in range(n+1)]
        pieces=[bs]
        for k in range(6):
            nx=[]
            for b in pieces:
                v=b;left=[v[0]];right=[v[-1]]
                while len(v)>1:
                    v=[(a+c)/2 for a,c in zip(v,v[1:])]
                    left.append(v[0]);right.append(v[-1])
                nx.extend([left,right[::-1]])
            pieces=nx
        cap.append(float(max(abs(x) for b in pieces for x in b))*(1+1e-13))
        sq.append(math.sqrt(float(sum(x*y/F(i+j+1) for i,x in enumerate(coeff) for j,y in enumerate(coeff))))*(1+1e-13))
        coeff=[i*a for i,a in enumerate(coeff[1:],1)]
    return np.array(cap),np.array(sq)

AC,AL=constants(list(map(F,[0,1,0,-6,8,-3])))
BC,BL=constants(list(map(F,[0,0,F(1,2),F(-3,2),F(3,2),F(-1,2)])))
N=3*np.arange(355)[:,None]
M=np.where(N,.5,1.)
END=1.e-4

def angular(arr):
    out=np.empty((3,2,3,3))
    j=N[:,0]//3
    for k,w in enumerate((np.ones(355),(129/128.)**j,(65/64.)**j)):
        for g,start in enumerate((0,47)):
            for d in range(3):
                out[k,g,d]=np.sum((w[:,None]*N**d*arr)[start:],axis=0)*(1+1e-10)+1e-155
    return out

def raw_gap(p,a,dl):
    def slot(d,l):return (dl**(1-d)*AC[d]*p[:,:,l]+dl**(2-d)*BC[d]*a[:,:,l])*(1+2e-10)+1e-145
    return np.stack([slot(d,l) for d,l in [(0,0),(1,0),(0,1),(2,0),(1,1),(0,2)]],axis=2)

def tophys(raw,iw):
    return np.array([[physical_prices(m,iw,1.003) for m in level] for level in raw])

def main(root,notes):
    trace=next((root/"trace").rglob("values.npy")).parent
    trial=next((root/"trial").rglob("selected-first.npy")).parent
    rec=json.loads((trial/"summary.json").read_text())
    get=lambda p:np.load(p,mmap_mode="r",allow_pickle=False)
    n=get(trace/"nodes.npy");v=get(trace/"values.npy")
    assert digest(trace/"nodes.npy")=="83eae39042f0a08171e4d0e31c6af4b79493628e316d13def2788ab99b1109ff" and digest(trace/"values.npy")==rec["traceSHA"]
    for f in ("selected-first.npy","selected-second.npy"):assert digest(trial/f)==rec["files"][f]
    pt=get(trial/"selected-first.npy");at=get(trial/"selected-second.npy")
    bags=field_parts(root/"interiors")
    assert [[a,t["end"],t["interiorSha256"]] for a,d,t in bags]==rec["interiors"]
    md=json.loads((notes/"2026-12-07-e68bc6c3-R539-middle-radial-coefficient-receipt.json").read_text())
    lo,hi,den,outer,mat=geometry(n,md)
    weights=[Ball((b**(N[:,0]//3))[None,:,None]*(1+1e-10)) for b in (1.,129/128.,65/64.)]
    shape=(4119,3,2)
    raw=np.zeros(shape+(6,3));phys=np.zeros(shape+(8,3));loc=np.zeros((4119,3,3,3));com=np.zeros((4119,2,3,3,3))
    powers=np.zeros((4119,2),np.uint8);spec=np.zeros((4119,355,2,3))
    for start,d,t in bags:
        assert digest(d/"interiors.npy")==t["interiorSha256"]
        xx=get(d/"interiors.npy")
        for i in range(start,t["end"]):
            w=Ball(n[i+1])-n[i];h=n[i+1]-n[i];z=Ball(coefficients(v,i,xx,start))
            pl,pr,al,ar=endpoint_jets(z,w)
            old=spatial_prices(original_power(z),w,weights);lv,ld=original_legendre(z)
            oq=Ball(np.zeros((355,3)));ot=Ball(np.zeros((355,3)))
            for k,r in enumerate(lv):oq=oq+r*r/(2*k+1)
            for k,r in enumerate(ld):ot=ot+r*r/(2*k+1)
            ov=(oq*w*M).mag()*(1+1e-10)+1e-145
            od=(ot*M/w).mag()*(1+1e-10)+1e-145
            e0=np.zeros_like(ov);e1=e0.copy()
            for side,(rp,ra) in enumerate(((pl,al),(pr,ar))):
                p=(Ball(pt[i+side])-rp).mag();a=(Ball(at[i+side])-ra).mag()
                ap,aa=angular(p),angular(a)
                for k in range(30,0,-1):
                    dl=h*2.**(-k);rr=old+raw_gap(ap,aa,dl)
                    hh=tophys(rr,1/lo[i]*(1+1e-10))
                    if np.max(hh[2,0,3])<END:break
                else:raise ValueError(("unresolved physical collar",i,side))
                powers[i,side]=k
                raw[i]=np.maximum(raw[i],rr);phys[i]=np.maximum(phys[i],hh)
                e0+=M*dl*(dl*p*AL[0]+dl**2*a*BL[0])**2
                e1+=M*dl*(p*AL[1]+dl*a*BL[1])**2
            e0=e0*(1+1e-9)+1e-145;e1=e1*(1+1e-9)+1e-145
            cv=(np.sqrt(ov)+np.sqrt(e0))**2*(1+1e-10)
            cd=(np.sqrt(od)+np.sqrt(e1))**2*(1+1e-10)
            spec[i,:,0]=cd+N*N*cv;spec[i,:,1]=cv
            for g,a in enumerate((slice(None),slice(0,47),slice(47,None))):
                for k,(x,y) in enumerate(((ov,od),(e0,e1),(cv,cd))):
                    loc[i,k,g]=np.sqrt(np.sum((x*(1+N*N)+y)[a],axis=0))*(1+2e-10)
                    if k!=1:com[i,k//2,g]=np.sqrt(np.stack([y,x*N*N,x])[:,a,:].sum(axis=1))*(1+2e-10)
        print("short collars through",t["end"],flush=True)
    out=root/"short";out.mkdir(exist_ok=True)
    for name,a in (("physical-jets",phys),("material-jets",raw),("local-h1",loc),("component-norms",com),("collar-powers",powers),("trial-mode-energies",spec)):
        np.save(out/(name+".npy"),a)
    d,s,g,V=mat.T
    lam=(d+g+np.hypot(d-g,2*s))/2
    fee=np.sqrt(np.sum((loc[:,1,0]*np.hypot(lam,V*np.diff(n)/3)[:,None])**2,axis=0))*(1+1e-9)
    nonlinear=combined_taylor(n,lo,hi,den,outer,raw,phys,com,1.,1.)
    report=dict(state="explicit two-sided local C2 meridian",referenceTrace=rec["traceSHA"],
        collarPower=[int(powers.min()),int(powers.max())],upperHss=END,
        sqrtSumH1=np.sqrt(np.sum(loc**2,axis=0)).tolist(),physicalMax=phys.max(axis=0).tolist(),
        weakReconstruction=fee.tolist(),weakVolume=float(np.sqrt(np.sum(nonlinear**2))*(1+1e-9)),
        files={p.name:digest(p) for p in out.glob("*.npy")})
    (out/"short-collars.json").write_text(json.dumps(report)+"\n")
    print(json.dumps(report),flush=True)

if __name__=="__main__":main(Path(sys.argv[1]),Path(sys.argv[2]))
