"""Exact finite-cloud diameter for the fixed 49-layer S4 initial LSE body.
The generated IEEE cloud is the actual input here; no CK-error assertion is made.
All long vectors remain in this process. Every quoted bound uses integer/Arb.
"""
import hashlib,json
import numpy as np
from scipy.signal import resample
from flint import arb,ctx
import quarter_screw_oblique_world as ob
from quarter_screw_world import waist
from quarter_screw_initial_support_seed import slab,Centers,R,H0
from quarter_screw_validated import A,L,PI,fpword,table,compute,mv,add,sub
import quarter_screw_star_enclose as star
ctx.prec=112
REF=8192
SCALE=2**26

def exact(x):
    n,d=float(x).as_integer_ratio()
    return A(n,d)

def uppernorm(v):
    z=[abs(x).upper() for x in v]
    r=sum(x*x for x in z).sqrt().upper()
    assert r.is_finite() and r>=0
    return r

def unit(v):
    r=sum(x*x for x in v).sqrt()
    assert r.is_finite() and r>A(1,10)
    return [x/r for x in v]

def quantize(x):
    assert np.isfinite(x).all() and np.abs(x).max()<2
    return np.rint(x*SCALE).astype(np.int64)

def squaremax(x):
    assert np.abs(x).max()<2**29
    return int(np.einsum('...i,...i->...',x,x,dtype=np.int64).max())

def reference():
    z,Jnum=ob.init(H0,192)
    Y0=z[:,4:7]+R*z[:,13:16]
    ref=resample(Y0,REF,axis=0)
    old=fpword()[12]
    h=A(3,16)
    c=A(round(waist(H0,192)[1]*2**36),2**36)
    assert abs(c-A(old,2**30))<A(1,500)
    T=table(32768)
    dc=25*abs(compute(h,c,T)).upper()
    assert dc<A(1,10000)
    star.S=REF//4
    cells,O,axis=star.nodes(T,h,c,dc)
    ax=unit(axis)
    assert ax[2]>0
    ex=unit([A(1)-ax[0]*ax[0],-ax[0]*ax[1],-ax[0]*ax[2]])
    G=[ex,star.cross(ax,ex),ax]
    tv,hv,bv=cells[-1][1]
    J=[[tv[i],hv[i],-bv[i]] for i in range(3)]
    # The exact quarter symmetry has axis eigenvalue -1 and planar angle +/-pi/2.
    # This interval identifies the sign in the genuine axial frame.
    Kj=[[sum(G[i][a]*J[a][b]*G[j][b] for a in range(3) for b in range(3))
         for j in range(3)] for i in range(3)]
    candidates=[[[0,-sg,0],[sg,0,0],[0,0,-1]] for sg in [-1,1]]
    matches=[C for C in candidates if max(abs(Kj[i][j]-C[i][j]).upper()
             for i in range(3) for j in range(3))<A(1,100)]
    assert len(matches)==1
    Jexact=matches[0]
    err=A(0);worst=None
    for j,(pt,fr) in enumerate(cells[:-1]):
        p=sub(pt,O);tv,hv,bv=fr
        for k in range(4):
            q=j*L/(REF//4)+k*L
            t,ell,_=star.trace(q);s=ell+A(2,25)
            nn=star.scale(add(hv,star.scale(tv,s*t)),1/(1+(s*t)**2).sqrt())
            Y=add(add(p,star.scale(bv,s)),star.scale(nn,A(197,1000)))
            val=uppernorm(sub(mv(G,Y),[exact(x) for x in ref[j+k*(REF//4)]]))
            if val>err:
                err=val;worst=[j,k]
            p=mv(J,p);tv=mv(J,tv);hv=mv(J,hv);bv=star.scale(mv(J,bv),-1)
    assert err<A(1,1000)
    print(json.dumps(dict(stage="true-reference",count=REF,quarterSteps=32768,
        trueRootRadius=str(dc),pointErrorUpper=str(err),worst=worst,
        exactQuarter=Jexact,
        referenceSHA256=hashlib.sha256(ref.astype('<f8').tobytes()).hexdigest())),flush=True)
    return ref,err

def cover(C,ref,eref,nq):
    points=C.Y.reshape(49,nq,3)
    qref=quantize(ref)
    index=((np.arange(nq,dtype=np.int64)*(2*REF)+nq)//(2*nq))%REF
    anchors=qref[index]
    peak=0;rad2=0
    for row in points:
        p=quantize(row)
        peak=max(peak,squaremax(p-anchors))
        rad2=max(rad2,squaremax(p))
    # Each float is an exact dyadic. Two nearest dyadic quantizations cost sqrt(3)/SCALE.
    displacement=A(peak).sqrt()/SCALE+A(3).sqrt()/SCALE+eref
    radius=A(rad2).sqrt()/SCALE+A(3).sqrt()/(2*SCALE)
    assert displacement.is_finite() and radius.is_finite()
    return displacement.upper(),radius.upper(),hashlib.sha256(points.astype('<f8').tobytes()).hexdigest()

def main():
    ref,eref=reference()
    uu,Z,J=slab(.024,49)
    # A frozen actual finite center word for each original angular count.
    # Varying eta changes only the support weights, not the physical centers.
    for nq in (8192,32768):
        oldhash=None;previous=None
        for eta in (4e-8,1.2e-7):
            C=Centers(Z,uu,nq,eta)
            disp,rad,sha=cover(C,ref,eref,nq)
            if oldhash is not None:
                assert sha==oldhash and str(disp)==previous
            oldhash=sha;previous=str(disp)
            logsum=(A(C.N+1)).log()+max(A(0),exact(float(C.logw.max())))
            excess=exact(eta)*logsum+abs(exact(R)-A(197,1000))
            # Original R1537 three true initial pair bounds, in the same h0 axial frame.
            cc=A(1817894746640,10**12)+2*disp+2*excess
            hc=A(1665418530224,10**12)+disp+excess
            hh=A(1571533238172,10**12)
            base=max(cc,hc,hh).upper()
            # Add the actual pole spheres: radius .31, center z=+/- .23.
            sphereRadius=A(54,100)
            sphereCloud=(sphereRadius+rad+A(197,1000)+excess).upper()
            sphereHard=A(883995,10**6)+sphereRadius
            spherePair=2*sphereRadius
            augmented=max(base,sphereCloud,sphereHard,spherePair).upper()
            assert excess>=0 and np.isfinite(C.logw).all()
            row=dict(nq=nq,eta=eta,centers=C.N,seedSHA256=sha,
                nearestTrueEdgeUpper=str(disp),centerRadiusUpper=str(rad),
                supportExcessUpper=str(excess.upper()),centerCenterUpper=str(cc.upper()),
                hardCenterUpper=str(hc.upper()),hardHardUpper=str(hh),
                oldRollingBodyUpper=str(base),newSphereCloudUpper=str(sphereCloud),
                augmentedBodyUpper=str(augmented),unusedDiameterAllowance=str((A(188,100)-augmented).lower()),
                exactFiniteCloud=True,continuousCKSlabCertified=False,
                relativeSeamAndSaddleGraftStillSeparate=True)
            print(json.dumps(row),flush=True)
            assert augmented<A(188,100)
if __name__=="__main__":
    main()

