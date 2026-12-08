"""Exact C2 Hermite reconstruction of the eight saved P6 meridian waves.

This is a new consumer of immutable trial coefficients, not a replay of the
physical bank. The new functions are defined over Q by the original binary64
dyadics and two explicitly chosen binary64 endpoint-jet arrays. Interval
arithmetic certifies their H1 change and physical C2 prices.
"""
import hashlib, json, math, sys
from pathlib import Path
import numpy as np
from r508_material_scalar import Ball

NODES_SHA="83eae39042f0a08171e4d0e31c6af4b79493628e316d13def2788ab99b1109ff"
VALUES_SHA="7a79be04eac725c993d56b7f459c6248565dcc6e5306f30a65c758922519eaad"

def digest(p):
    with p.open("rb") as f: return hashlib.file_digest(f,"sha256").hexdigest()

def bsum(x,axis=0):
    # At most 355 terms here; this also covers the explicit NumPy reduction.
    c=np.sum(x.c,axis=axis)
    r=np.sum(x.r+1e-12*(np.abs(x.c)+x.r),axis=axis)*(1+1e-12)+1e-200
    return Ball(c,r)

def stack(xs):
    return Ball(np.stack([x.c for x in xs]),np.stack([x.r for x in xs]))

def root_upper(x):
    hi=np.asarray(x.mag())*(1+1e-12)+1e-200
    y=np.sqrt(hi)*(1+1e-12)+1e-95
    q=Ball(y)*y
    assert np.all(q.c-q.r>hi)
    return y

def root_lower(x):
    lo=np.maximum(x.c-x.r,0)*(1-1e-12)
    y=np.sqrt(lo)*(1-1e-12)
    q=Ball(y)*y
    assert np.all((q.c+q.r<=lo)|(y==0))
    return y

def field_parts(root):
    z=[]
    for p in root.rglob("summary.json"):
        if p.with_name("interiors.npy").exists():
            s=json.loads(p.read_text())
            z.append((s["first"],p.parent,s))
    return sorted(z,key=lambda t:t[0])

def coefficients(values,k,part,offset):
    return np.concatenate((values[k:k+2],part[k-offset]),axis=0)

def center_jets(z,h):
    # Only chooses dyadic targets; no rounded derivative is treated as exact.
    pl=z[1]-z[0]; pr=pl.copy()
    al=np.zeros_like(pl); ar=np.zeros_like(pl)
    for k in range(2,7):
        pl=pl+(2*((-1)**(k-1)))*z[k]
        pr=pr+2*z[k]
        al=al+(2*((-1)**k)*k*(k-1))*z[k]
        ar=ar+(2*k*(k-1))*z[k]
    return pl/h,pr/h,al/(h*h),ar/(h*h)

def endpoint_jets(z,h):
    pl=z.at(1)-z.at(0); pr=pl
    al=Ball(np.zeros_like(z.c[0])); ar=al
    for k in range(2,7):
        pl=pl+(2*((-1)**(k-1)))*z.at(k)
        pr=pr+2*z.at(k)
        al=al+(2*((-1)**k)*k*(k-1))*z.at(k)
        ar=ar+(2*k*(k-1))*z.at(k)
    return pl/h,pr/h,al/(h*h),ar/(h*h)

def hermite_delta(z,h,pt,at,first,last):
    pl,pr,al,ar=endpoint_jets(z,h)
    dl=-z.at(0) if first else Ball(np.zeros_like(z.c[0]))
    dr=-z.at(1) if last else Ball(np.zeros_like(z.c[0]))
    c0=dl; c1=h*(Ball(pt[0])-pl); c2=h*h*(Ball(at[0])-al)/2
    a=dr-c0-c1-c2
    b=h*(Ball(pt[1])-pr)-c1-2*c2
    c=h*h*(Ball(at[1])-ar)-2*c2
    return [c0,c1,c2,10*a-4*b+c/2,-15*a+7*b-c,6*a-3*b+c/2]

def power_legendre(p):
    # t^i = sum_l T[l,i] P_l(2t-1), with exact positive rational T.
    out=[]
    for l in range(len(p)):
        v=Ball(np.zeros_like(p[0].c))
        for i in range(l,len(p)):
            num=(2*l+1)*math.factorial(i)**2
            den=math.factorial(i-l)*math.factorial(i+l+1)
            v=v+p[i]*num/den
        out.append(v)
    return out

def original_legendre(z):
    out=[(z.at(0)+z.at(1))/2,(z.at(1)-z.at(0))/2]
    out.extend(Ball(np.zeros_like(z.c[0])) for _ in range(5))
    for k in range(2,7):
        out[k]=out[k]+z.at(k)/(2*k-1)
        out[k-2]=out[k-2]-z.at(k)/(2*k-1)
    dt=[z.at(1)-z.at(0)]+[2*z.at(k) for k in range(2,7)]
    return out,dt

def energy(v,dt,h):
    sv=Ball(np.zeros_like(v[0].c)); sd=Ball(np.zeros_like(v[0].c))
    for k,q in enumerate(v): sv=sv+q*q/(2*k+1)
    for k,q in enumerate(dt): sd=sd+q*q/(2*k+1)
    n=3*np.arange(355)[:,None]
    cw=np.where(n==0,1.,.5)
    field=(h*(1+n*n)*sv+sd/h)*cw
    return stack([bsum(Ball(field.c[a:b],field.r[a:b])) for a,b in ((0,355),(0,47),(47,355))])

def original_power(z):
    # P_k(2t-1) has exact integer coefficients.
    pp=[]
    for k in range(7):
        pp.append([((-1)**(k+i))*math.comb(k,i)*math.comb(k+i,i) for i in range(k+1)])
    zero=lambda:Ball(np.zeros_like(z.c[0]))
    out=[zero() for _ in range(7)]
    out[0]=z.at(0);out[1]=z.at(1)-z.at(0)
    for k in range(2,7):
        for i in range(k+1):
            c=pp[k][i]-(pp[k-2][i] if i<=k-2 else 0)
            out[i]=out[i]+z.at(k)*c/(2*k-1)
    return out

def derivative(p):
    return [p[k]*k for k in range(1,len(p))]

def bernstein(p):
    n=len(p)-1;out=[]
    for k in range(n+1):
        v=Ball(np.zeros_like(p[0].c))
        for i in range(k+1):v=v+p[i]*math.comb(k,i)/math.comb(n,i)
        out.append(v)
    return stack(out)

def spatial_prices(p,h,weights):
    # Convex Bernstein hull first, Fourier triangle inequality second.
    n=3*np.arange(355)[:,None]
    p1=derivative(p);p2=derivative(p1)
    b=bernstein(p);b1=bernstein(p1)/h;b2=bernstein(p2)/(h*h)
    fields=[b,b1,b*n,b2,b1*n,b*(n*n)]
    levels=[]
    for weight in weights:
        rows=[]
        for a,bound in ((0,355),(47,355)):
            these=[]
            for f in fields:
                weighted=f*weight
                q=Ball(weighted.mag()[:,a:bound,:])
                summed=bsum(q,axis=1)
                these.append(np.max(summed.mag(),axis=0)*(1+1e-12)+1e-190)
            rows.append(np.stack(these))
        levels.append(np.stack(rows))
    return np.stack(levels)

def physical_prices(s,invw,umax):
    # scalar; physical two gradients; three covariant Hessian components;
    # the two additional w^-2 first derivatives used by R599/R600.
    v,t,a,tt,ta,aa=s
    w2=invw*invw
    z=np.stack((v,t*invw,a*invw,(tt+umax*t)*w2,
        (ta+umax*a)*w2,(aa+umax*t)*w2,t*w2,a*w2),axis=-1)
    return z.T*(1+1e-11)+1e-180

def run(root,out):
    npth=next(root.rglob("nodes.npy"));vpth=npth.with_name("values.npy")
    assert digest(npth)==NODES_SHA and digest(vpth)==VALUES_SHA
    nodes=np.load(npth);values=np.load(vpth,mmap_mode="r")
    assert nodes.shape==(4120,) and values.shape==(4120,355,8)
    assert nodes[0]==0 and nodes[-1]==11.969690529955187
    parts=field_parts(root);end=0;manifest=[]
    targets_p=np.zeros_like(values);targets_a=np.zeros_like(values)
    for start,d,s in parts:
        assert start==end
        p=d/"interiors.npy";assert digest(p)==s["interiorSha256"]
        x=np.load(p,mmap_mode="r");end=s["end"]
        assert x.shape==(end-start,5,355,8)
        manifest.append(dict(first=start,end=end,sha256=s["interiorSha256"]))
        for k in range(start,end):
            z=coefficients(values,k,x,start);h=nodes[k+1]-nodes[k]
            pl,pr,al,ar=center_jets(z,h)
            if k:
                targets_p[k]=(targets_p[k]+pl)*.5
                targets_a[k]=(targets_a[k]+al)*.5
            targets_p[k+1]=pr;targets_a[k+1]=ar
    assert end==4119
    targets_p[0]=targets_p[-1]=0
    targets_a[0]=targets_a[-1]=0
    th={"p":hashlib.sha256(targets_p.tobytes(order="C")).hexdigest(),
        "a":hashlib.sha256(targets_a.tobytes(order="C")).hexdigest()}
    notes=Path(__file__).resolve().parents[1]
    mid=json.loads((notes/"2026-12-07-e68bc6c3-R539-middle-radial-coefficient-receipt.json").read_text())
    groups=np.asarray(mid["groups"]);upper=np.asarray(mid["upper"])
    assert len(groups)==97 and upper.shape==(96,16)
    assert groups[0]==2.39 and groups[-1]==8.919690529955187
    # The R596 metric change satisfies |gamma|<4.293e-12.
    # The weaker 1e-10 relative margin below also includes arithmetic.
    global_invw=(1/.00973327)*(1+1e-10)
    total={key:Ball(np.zeros((3,8))) for key in ("original","difference","reconstructed")}
    weights=[]
    for numerator,denominator in ((1,1),(129,128),(65,64)):
        w=[Ball(1.)]
        for j in range(354):w.append(w[-1]*numerator/denominator)
        weights.append(Ball(np.array([v.c for v in w])[None,:,None],
                            np.array([v.r for v in w])[None,:,None]))
    raw=np.zeros((4119,3,2,6,8));phys=np.zeros((4119,3,2,8,8))
    for start,d,s in parts:
        x=np.load(d/"interiors.npy",mmap_mode="r")
        for k in range(start,s["end"]):
            l,r=nodes[k:k+2];h=Ball(r)-l
            z=Ball(coefficients(values,k,x,start))
            dc=hermite_delta(z,h,targets_p[k:k+2],targets_a[k:k+2],k==0,k==4118)
            dl=power_legendre(dc);dd=power_legendre(derivative(dc))
            ol,od=original_legendre(z)
            nl=[q+(dl[i] if i<len(dl) else 0) for i,q in enumerate(ol)]
            nd=[q+(dd[i] if i<len(dd) else 0) for i,q in enumerate(od)]
            for key,vl,dt in (("original",ol,od),("difference",dl,dd),("reconstructed",nl,nd)):
                total[key]=total[key]+energy(vl,dt,h)
            power=original_power(z)
            for i in range(len(dc)):power[i]=power[i]+dc[i]
            raw[k]=spatial_prices(power,h,weights)
            invw=global_invw;umax=1.002
            if l>=groups[0] and r<=groups[-1]:
                inds=np.flatnonzero((groups[:-1]<r)&(groups[1:]>l))
                assert len(inds)>0
                invw=float(np.max(upper[inds,8]))*(1+1e-10)
                # R596 has the same entire-domain |u|<1.002 enclosure.
                assert np.max(upper[inds,9])<1.002
            for level in range(3):
                for g in range(2):phys[k,level,g]=physical_prices(raw[k,level,g],invw,umax)
        print("R602_C2_FRAME_PROGRESS",s["end"],flush=True)
    out.mkdir(parents=True,exist_ok=True)
    np.save(out/"material-jets.npy",raw)
    np.save(out/"physical-jets.npy",phys)
    data=dict(method="exact rational P6 plus endpoint quintic Hermite correction",
        regularity="C2, zero value and first two radial jets at both physical cuts",
        angularIndices=[0,354],physicalAngularMultiplier=3,
        normalisation="d tau d theta / (2 pi); groups full, low 0..46, high 47..354",
        inputs=dict(nodes=NODES_SHA,values=VALUES_SHA,interiors=manifest,
            middlePriceSha256=digest(notes/"2026-12-07-e68bc6c3-R539-middle-radial-coefficient-receipt.json"),
            consumerSha256=digest(Path(__file__))),
        targetShape=list(targets_p.shape),targetDtype=str(targets_p.dtype),
        targetCOrderByteSha256=th,
        normUpper={k:root_upper(v).tolist() for k,v in total.items()},
        normLower={k:root_lower(v).tolist() for k,v in total.items()},
        materialJetOrder=["h","h_tau","h_theta","h_tautau","h_tautheta","h_thetatheta"],
        physicalJetOrder=["h","h_tau/w","h_theta/w","H_ss","H_stheta","H_thetatheta","h_tau/w2","h_theta/w2"],
        physicalFrameOrder=["full","high47"],
        angularWeightOrder=["1","(129/128)^j","(65/64)^j"],
        certifiedPhysicalStripWidths=[0,.00225,.005],
        maxPhysicalJets=np.max(phys,axis=0).tolist(),
        maxMaterialJets=np.max(raw,axis=0).tolist(),
        jetFiles={n:digest(out/n) for n in ("material-jets.npy","physical-jets.npy")},
        exclusions=["does not prove an inverse","does not infer a nonlinear zero",
                    "does not alter the immutable P6 tests","does not price metric or phase feedback"])
    (out/"summary.json").write_text(json.dumps(data,indent=2)+"\n")
    print("R602_C2_FRAMES",json.dumps(data),flush=True)

if __name__=="__main__":run(Path(sys.argv[1]),Path(sys.argv[2]))
