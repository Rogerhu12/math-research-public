"""Closed nonradial rulings on both material boundaries of the R1594 conical annulus.

Each family begins at the registered rotational cone.  A varying common
intercept changes the realizations while leaving both intrinsic radii and the
whole material metric fixed. Every original output contains all finite cases.
"""
from pathlib import Path
import json
import numpy as np
from scipy.integrate import cumulative_simpson,quad
from scipy.special import erf
import full_polar_reaches_glancing_rim as cap

OUT=Path("moving_oblique_rulings_native"); OUT.mkdir(exist_ok=True)
p=cap.P
a=1.25
b=2.9561
ri=a/p
ro=b/p
period=2*np.pi*p
quarter=period/4
tau=1.174
A=cap.CAMP*cap.A0
sigma=np.arctan2(np.sin(cap.ALPHA),np.sqrt(1+A*A)*np.cos(cap.ALPHA))
def setup(N,u):
    q=np.arange(N+1)*2*np.pi/N
    d,info=cap.cone(u,q)
    cs,si=np.cos(q),np.sin(q)
    m0=np.stack((cs,si,0*cs+cap.D),axis=1)
    m1=np.stack((-si,cs,0*cs),axis=1)
    m2=np.stack((-cs,-si,0*cs),axis=1)
    U=p*(d[:,0]+m0);T=d[:,1]+m1;n=np.cross(U,T)
    k=np.einsum("ij,ij->i",n,U+(d[:,2]+m2)/p)
    return q*p,U,T,n,k,info

def shape(theta,width,span):
    # Signed oriented impact on the intrinsic developed line through the
    # positive x flat window. Oddness and half-periodicity close X exactly.
    v=(theta+quarter)%(2*quarter)-quarter
    s=np.abs(v)
    impact=ri*np.sin(sigma-width)
    c=impact/np.sin(sigma)
    rate=impact/(quarter-sigma)
    a0=-c*np.sin(s);a1=-impact+rate*(s-sigma)
    b0=-c*np.cos(s);b1=rate
    t=np.clip((s-sigma)/span,0.,1.)
    smooth=t**3*(10-15*t+6*t*t)
    ds=30*t*t*(1-t)**2/span
    h=(1-smooth)*a0+smooth*a1
    hp=(1-smooth)*b0+smooth*b1+ds*(a1-a0)
    return np.sign(v)*h,hp,impact

def audit(N,u,data,width,span):
    th,U,T,n,k,info=data
    h,hp,impact=shape(th,width,span)
    # Close the prescribed support profile and add obliqueness together.
    h=u*h;hp=u*hp
    C=cumulative_simpson(-h[:,None]*k[:,None]*n,x=th,axis=0,initial=0.)
    x=np.sqrt(ri**2-h*h); xouter=np.sqrt(ro**2-h*h)
    jr=x+hp
    if np.min(jr)<=0:
        return dict(grid=N,state=u,width=width,span=span,status="nonpositive ruling Jacobian",
                    minRuling=float(jr.min()))
    inner=x[:,None]*U+h[:,None]*T+C
    outer=xouter[:,None]*U+h[:,None]*T+C
    k1=np.abs(k)/jr
    # One exact support plane for each generator; these are finite checks
    # of the necessary and sufficient tangent-ball plane inequalities of
    # the convex envelope, without invoking them between sampled angles.
    ix=np.arange(0,N,max(1,N//384))
    X=inner[ix];nn=n[ix]
    den=.5*np.sum((nn[:,None,:]-nn[None,:,:])**2,axis=2)
    val=X@nn.T-(X*nn).sum(axis=1)[None,:]
    good=den>2.e-7
    sphere=np.linalg.norm(C[-1]-C[0])
    row=dict(grid=N,state=u,width=width,span=span,status="regular on mesh",clock=info,
        endpointCclosure=float(sphere), minClockDerivative=float(np.min(jr/x)),
        minRuling=float(jr.min()),minCurvatureRadius=float(1/max(k1)),C=float(max(k1)),
        minTangentBallPlaneGap=float(np.min(val-tau*den)), minPairedRadius=float(np.min(val[good]/den[good])),
        denominatorFloor=2.e-7,planePairs=int(good.sum()),
        currentTipHalfChord=float(np.linalg.norm(outer[0]-outer[N//2])/2))
    if u==1.:
        sout=sigma-np.arcsin(impact/ro)
        tmax=ro*(1-np.cos(sout))
        angle=lambda v:.85*(v-.11*np.sqrt(np.pi)*erf(v/.11)/2)
        D=quad(lambda t:np.cos(angle(t)),0.,tmax,epsabs=1.e-13)[0]
        Z=quad(lambda t:np.sin(angle(t)),0.,tmax,epsabs=1.e-13)[0]
        bends=[]
        for sign in [-1,1]:
            tip=outer+(D-tmax)*U-sign*Z*n
            half=np.linalg.norm(tip[0]-tip[N//2])/2
            bends.append(dict(sign=sign,halfChord=float(half),materialLower=float(abs(b-half))))
        row.update(innerFullMaterialWidth=2*width/p,outerFullMaterialWidth=2*sout/p,
                   foldDepth=tmax,foldC=.85,tipStates=bends)
    return row
def main():
    rows=[]
    for N in (384,1024):
        for u in (0.,.5,.8,.95,1.):
            data=setup(N,u)
            for width in (.04,.10,.18,.32,.50,.70):
                for span in (.009,.02,.04):
                    row=audit(N,u,data,width,span)
                    rows.append(row)
                    print("OBLIQUE-R1594",json.dumps(row),flush=True)
    (OUT/"complete.json").write_text(json.dumps(rows,indent=2))

if __name__=="__main__":main()
