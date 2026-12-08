"""C2 reconstruction of the exact sum of two saved five-column responses.

The old columns and weak-Cartan increments are immutable dyadic inputs.
No differential equation or physical bank is solved again. Each new target
jet is a chosen binary64 dyadic, not a claim of an exact computed derivative.
The two physical cut heights are kept. Natural-cap Cauchy matching is separate.
"""
import hashlib,json,math,sys
from pathlib import Path
from fractions import Fraction as F
import numpy as np
from r508_material_scalar import Ball
from r602_c2_meridian_frames import (digest,endpoint_jets,center_jets,
    original_legendre,original_power,physical_prices,spatial_prices,
    root_upper,bsum)
from material_terminal_explicit_trial import geometry

NODES="83eae39042f0a08171e4d0e31c6af4b79493628e316d13def2788ab99b1109ff"
N=3*np.arange(355)[:,None]
M=np.where(N==0,1.,.5)
NC=5
GOAL=1.e-6

def shape_constants(coeff):
    caps=[];squares=[]
    for _ in range(3):
        n=len(coeff)-1
        pieces=[[sum(a*F(math.comb(j,i),math.comb(n,i))
            for i,a in enumerate(coeff[:j+1])) for j in range(n+1)]]
        for _ in range(6):
            nxt=[]
            for b in pieces:
                left=[b[0]];right=[b[-1]]
                while len(b)>1:
                    b=[(x+y)/2 for x,y in zip(b,b[1:])]
                    left.append(b[0]);right.append(b[-1])
                nxt.extend([left,right[::-1]])
            pieces=nxt
        cap=max(abs(x) for b in pieces for x in b)
        square=sum(x*y/F(i+j+1) for i,x in enumerate(coeff)
            for j,y in enumerate(coeff))
        assert square>0
        # These rational comparisons verify both float round-up operations.
        cf=float(cap)*(1+1e-12)+1e-180
        sf=math.sqrt(float(square))*(1+1e-12)+1e-180
        assert F.from_float(cf)>cap and F.from_float(sf)**2>square
        caps.append(cf);squares.append(sf)
        coeff=[i*a for i,a in enumerate(coeff[1:],1)]
    return np.asarray(caps),np.asarray(squares)

AC,AL=shape_constants(list(map(F,[0,1,0,-6,8,-3])))
BC,BL=shape_constants([F(0),F(0),F(1,2),F(-3,2),F(3,2),F(-1,2)])

def load_input(root,columns):
    p=next((root/"trace").rglob("summary.json"))
    rec=json.loads(p.read_text())
    d=p.parent
    files=rec["files"]
    for name in ("nodes.npy","values.npy","parameters.npy"):
        assert digest(d/name)==files[name],(root,name)
    assert files["nodes.npy"]==NODES
    get=lambda name:np.load(d/name,mmap_mode="r",allow_pickle=False)
    nodes=get("nodes.npy");values=get("values.npy");parameters=get("parameters.npy")
    assert nodes.shape==(4120,) and values.shape==(4120,355,columns)
    assert parameters.shape==(2,columns)
    parts=sorted(rec["parts"],key=lambda s:s["first"])
    assert [(s["first"],s["end"]) for s in parts]==[(0,2032),(2032,4119)]
    interiors=[]
    for s in parts:
        q=next((root/"interiors"/s["side"]).rglob("interiors.npy"))
        assert digest(q)==s["files"]["interiors.npy"]
        a=np.load(q,mmap_mode="r",allow_pickle=False)
        assert a.shape==(s["end"]-s["first"],5,355,columns)
        interiors.append(a)
    return dict(nodes=nodes,values=values,parameters=parameters,parts=parts,
        interiors=interiors,summaryHash=digest(p))

def coeffs(rec,i):
    side=0 if i<2032 else 1
    start=rec["parts"][side]["first"]
    a=np.concatenate((rec["values"][i:i+2],
        rec["interiors"][side][i-start]),axis=0)
    return a[:,:,3:] if a.shape[-1]==8 else a

def combined(old,inc,i):
    return Ball(coeffs(old,i))+Ball(coeffs(inc,i))

def rational_weights():
    out=[]
    for num,den in ((1,1),(129,128),(65,64)):
        q=[Ball(1.)]
        for _ in range(354):q.append(q[-1]*num/den)
        out.append(Ball(np.array([v.c for v in q])[None,:,None],
            np.array([v.r for v in q])[None,:,None]))
    return out

def angular_upper(a,weights):
    # a is a nonnegative componentwise upper bound, columns are Bernstein.
    out=np.empty((3,2,3,NC))
    for k,w in enumerate(weights):
        for g,start in enumerate((0,47)):
            for derivative in range(3):
                q=Ball(a)*(N**derivative)
                q=q*Ball(w.c[0],w.r[0])
                q=bsum(Ball(q.c[start:],q.r[start:]),axis=0)
                out[k,g,derivative]=q.mag()*(1+1e-11)+1e-170
    return out

def raw_gap(p,a,delta):
    slots=[(0,0),(1,0),(0,1),(2,0),(1,1),(0,2)]
    return np.stack([(delta**(1-d)*AC[d]*p[:,:,ang]+
        delta**(2-d)*BC[d]*a[:,:,ang])*(1+1e-10)+1e-160
        for d,ang in slots],axis=2)

def physical(raw,invw):
    return np.array([[physical_prices(q,invw,1.003) for q in level]
        for level in raw])

def coefficients_energy(z,width):
    v,dt=original_legendre(z)
    qv=Ball(np.zeros((355,NC)));qd=Ball(np.zeros((355,NC)))
    for k,q in enumerate(v):qv=qv+q*q/(2*k+1)
    for k,q in enumerate(dt):qd=qd+q*q/(2*k+1)
    return (qv*width*M).mag()*(1+1e-11)+1e-165, \
        (qd*M/width).mag()*(1+1e-11)+1e-165

def local_components(v,d):
    return np.sqrt(np.stack([d,N*N*v,v]))*(1+1e-10)+1e-160

def main(root,notes,out):
    old=load_input(root/"old",8);inc=load_input(root/"increment",5)
    n=old["nodes"]
    assert np.array_equal(n,inc["nodes"])
    assert n[0]==0 and n[-1]==11.969690529955187 and np.all(np.diff(n)>0)
    widths=np.diff(n)
    for i,h in enumerate(widths):
        assert F.from_float(float(n[i+1]))-F.from_float(float(n[i]))==F.from_float(float(h))
    pt=np.zeros((4120,355,NC));at=np.zeros_like(pt)
    # These floating operations only CHOOSE exact dyadic targets.
    # All later differences from the exact polynomial are interval evaluated.
    for i in range(4119):
        z=coeffs(old,i)+coeffs(inc,i)
        pl,pr,al,ar=center_jets(z,n[i+1]-n[i])
        if i==0:pt[0]=pl;at[0]=al
        else:pt[i]=(pt[i]+pl)*.5;at[i]=(at[i]+al)*.5
        pt[i+1]=pr;at[i+1]=ar
    assert np.isfinite(pt).all() and np.isfinite(at).all()
    mdpath=notes/"2026-12-07-e68bc6c3-R539-middle-radial-coefficient-receipt.json"
    md=json.loads(mdpath.read_text())
    lo,hi,den,outer,mat=geometry(n,md)
    assert lo.shape==(4119,) and np.min(lo)>.009
    weights=rational_weights()
    raw=np.zeros((4119,3,2,6,NC));phys=np.zeros((4119,3,2,8,NC))
    loc=np.zeros((4119,3,3,NC));com=np.zeros((4119,2,3,3,NC))
    spec=np.zeros((4119,355,2,NC))
    powers=np.zeros((4119,2),np.uint8)
    unmet=[];cut={}
    for i in range(4119):
        h=float(widths[i]);width=Ball(h)
        # Exact rational checks above prove each stored width is exact.
        z=combined(old,inc,i)
        pl,pr,al,ar=endpoint_jets(z,width)
        base=spatial_prices(original_power(z),width,weights)
        ov,od=coefficients_energy(z,width)
        e0=np.zeros_like(ov);e1=np.zeros_like(od)
        for side,(rp,ra) in enumerate(((pl,al),(pr,ar))):
            p=(Ball(pt[i+side])-rp).mag()*(1+1e-11)+1e-165
            a=(Ball(at[i+side])-ra).mag()*(1+1e-11)+1e-165
            ap,aa=angular_upper(p,weights),angular_upper(a,weights)
            # The exact collar length is h*2^-k: h is checked exact above;
            # power-of-two scaling remains normal for every chosen k.
            # All remaining positive arithmetic is rounded outward below.
            accepted=False
            for k in range(60,0,-1):
                delta=h*2.**(-k)
                assert delta>1.e-100
                rr=base+raw_gap(ap,aa,delta)
                pp=physical(rr,1/lo[i]*(1+1e-10))
                if float(np.max(pp[2,0,3]))<GOAL:
                    accepted=True;break
            if not accepted:unmet.append([i,side,float(np.max(pp[2,0,3]))])
            powers[i,side]=k
            raw[i]=np.maximum(raw[i],rr);phys[i]=np.maximum(phys[i],pp)
            e0+=M*delta*(delta*p*AL[0]+delta**2*a*BL[0])**2
            e1+=M*delta*(p*AL[1]+delta*a*BL[1])**2
        # Supports have disjoint interiors because each collar is <= h/2.
        e0=e0*(1+1e-9)+1e-155;e1=e1*(1+1e-9)+1e-155
        cv=(np.sqrt(ov)+np.sqrt(e0))**2*(1+1e-10)+1e-155
        cd=(np.sqrt(od)+np.sqrt(e1))**2*(1+1e-10)+1e-155
        spec[i,:,0]=cd+N*N*cv;spec[i,:,1]=cv
        for g,slice_ in enumerate((slice(None),slice(0,47),slice(47,None))):
            for j,(v,d) in enumerate(((ov,od),(e0,e1),(cv,cd))):
                loc[i,j,g]=np.sqrt(np.sum((v*(1+N*N)+d)[slice_],axis=0))*(1+2e-10)
                if j!=1:
                    com[i,j//2,g]=np.sqrt(np.stack([d,N*N*v,v])[:,slice_,:].sum(axis=1))*(1+2e-10)
        if i in (0,4118):
            side=0 if i==0 else 1
            v=z.at(side)
            cut["south" if side==0 else "north"]=dict(
                valueCenter=v.c.tolist(),valueRadius=v.r.tolist(),
                chosenFirstSha=hashlib.sha256(pt[i+side].tobytes()).hexdigest(),
                chosenSecondSha=hashlib.sha256(at[i+side].tobytes()).hexdigest())
        if i%256==255:print("FIVE_C2_PROGRESS",i+1,flush=True)
    out.mkdir(parents=True,exist_ok=True)
    arrays={"physical-jets":phys,"material-jets":raw,"local-h1":loc,
        "component-norms":com,"trial-mode-energies":spec,"collar-powers":powers,
        "selected-first":pt,"selected-second":at}
    for name,a in arrays.items():np.save(out/(name+".npy"),a,allow_pickle=False)
    # Preserve cut coefficients in a separate binary array, not a huge report.
    cutvalues=np.stack([combined(old,inc,i).at(side).c for i,side in ((0,0),(4118,1))])
    cutradii=np.stack([combined(old,inc,i).at(side).r for i,side in ((0,0),(4118,1))])
    np.savez(out/"cut-values.npz",center=cutvalues,radius=cutradii)
    for value in cut.values():
        del value["valueCenter"];del value["valueRadius"]
    par=Ball(old["parameters"][:,3:])+Ball(inc["parameters"])
    d,s,g,V=mat.T
    lam=(d+g+np.hypot(d-g,2*s))/2
    fee=np.sqrt(np.sum((loc[:,1,0]*np.hypot(lam,V*np.diff(n)/3)[:,None])**2,axis=0))*(1+1e-9)
    report=dict(state="complete annular exact C2 polynomial-collar reconstruction",
        definition="old eight-response columns 3..7 plus all five weak-Cartan increments",
        physicalCorrectionSign="subtract the positive reference response from the known trial",
        angularIndices=[0,354],physicalAngularMultiplier=3,
        control="five Bernstein coefficients on xi in plus/minus binary64(1.715474e-7)",
        nodes=NODES,oldSummarySha256=old["summaryHash"],
        incrementSummarySha256=inc["summaryHash"],
        oldParts=old["parts"],incrementParts=inc["parts"],
        geometrySha256=digest(mdpath),sourceSha256=digest(Path(__file__)),
        helperSha256={name:digest(Path(__file__).with_name(name)) for name in
            ("r508_material_scalar.py","r602_c2_meridian_frames.py","material_terminal_explicit_trial.py")},
        fields="exact dyadic coefficient sum; exact rational collar polynomials and node widths",
        regularity="annular C2, original two cut heights kept, common chosen first/second radial jets",
        collarPolynomials={"A":[0,1,0,-6,8,-3],"B":["0","0","1/2","-3/2","3/2","-1/2"]},
        collarPower=[int(powers.min()),int(powers.max())],
        targetedAnalyticHss=GOAL,budgetMisses=unmet,
        parameterCenter=par.c.tolist(),parameterRadius=par.r.tolist(),cuts=cut,
        shapeConstants={"Acap":AC.tolist(),"Al2":AL.tolist(),"Bcap":BC.tolist(),"Bl2":BL.tolist()},
        localOrder=["exact sum before collars","collar change","reconstructed"],
        groupOrder=["all","j0..46","j47..354"],
        angularWeightOrder=["1","(129/128)^j","(65/64)^j"],
        physicalStripWidths=[0,.00225,.005],
        physicalJetOrder=["h","h_tau/w","h_theta/w","H_ss","H_stheta","H_thetatheta","h_tau/w2","h_theta/w2"],
        sqrtSumH1=(np.sqrt(np.sum(loc**2,axis=0))*(1+1e-9)).tolist(),
        physicalMax=phys.max(axis=0).tolist(),materialMax=raw.max(axis=0).tolist(),
        weakReferenceReconstruction=fee.tolist(),
        files={p.name:digest(p) for p in out.iterdir() if p.is_file()},
        exclusions=["no new inverse theorem","no uncomputed source fee suppressed",
            "polar Cauchy matching remains separate","no nonlinear zero asserted"])
    (out/"summary.json").write_text(json.dumps(report,separators=(",",":"))+"\n")
    print("FIVE_C2_SUMMARY",json.dumps(report,separators=(",",":")),flush=True)

if __name__=="__main__":main(Path(sys.argv[1]),Path(sys.argv[2]),Path(sys.argv[3]))
