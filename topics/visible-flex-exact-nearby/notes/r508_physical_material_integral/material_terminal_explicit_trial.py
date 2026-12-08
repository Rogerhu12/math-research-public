"""Bound the explicit quintic center, with its nonzero-cut C2 trial subtracted."""
import argparse
import json
from pathlib import Path
import numpy as np
from material_terminal_refined_source import one,sha

X=1.8065e-7
C=7.704e-16
JH=1.533


def add(*terms):
    return tuple(sum(v) for v in zip(*terms))


def mul(x,y):
    a,b,c,d=x;A,B,Q,E=y
    return a*A,a*B+b*A,a*Q+c*A,a*E+d*A+np.minimum(b*Q,c*B)


def prod(*terms):
    z=(1.,0.,0.,0.)
    for t in terms:z=mul(z,t)
    return z


def function(x,value,lip,curv):
    return value,lip*x[1],lip*x[2],lip*x[3]+curv*x[1]*x[2]


def geometry(grid,md):
    groups=np.asarray(md["groups"]);tb=np.asarray(md["upper"])
    assert len(groups)==97 and tb.shape==(96,16)
    # Baseline R539 bounds and the shell enlargement used in R590.
    tb[56]=np.maximum(tb[56],[2.588,.09,.77,1.13,.34,.14,60,1.594,.633,.391,2.42,.815,.894,.146,.035,.0181])
    lower=[];upper=[];den=[];material=[];positive=[]
    def grow(d):return (1-1.003*d/64)**-64*(1+2e-10)
    for l,r in zip(grid[:-1],grid[1:]):
        lows=[];highs=[];ds=[];prices=[];outer=True
        def insert(lo,hi,w0,coeff):
            lows.append(lo);highs.append(hi);ds.append(w0);prices.append(coeff)
        for n in (0,1):
            a,b=(l,min(r,groups[0])) if n==0 else (max(l,groups[-1]),r)
            if a>=b:continue
            e=grid[0] if n==0 else grid[-1]
            t=groups[0] if n==0 else groups[-1];k=0 if n==0 else -1
            f=grow(max(abs(a-e),abs(b-e)));g=grow(max(abs(a-t),abs(b-t)))
            lo=max(.00972,(.01831,.00972)[n]/f,(1-1e-9)/(tb[k,8]*g))
            hi=min(.209,(.01832,.009734)[n]*f,tb[k,7]*g*(1+1e-9))
            insert(lo,hi,3.45,[.156*3.861,.156*.072,.156*4.275,2*3.001*hi**2*.156+.01])
        for k in np.flatnonzero((groups[:-1]<r)&(groups[1:]>l)):
            outer=False;lo=.567
            for w in (1.,2.,3.45):
                if (w+.0001)**3*tb[k,11]**2<1-1e-9:lo=w
            insert((1-1e-9)/tb[k,8],(1+1e-9)*tb[k,7],lo,
                   [tb[k,12],tb[k,13],tb[k,14],2*tb[k,15]*tb[k,7]**2*tb[k,11]+.01])
        lower.append(min(lows));upper.append(max(highs));den.append(min(ds))
        material.append(np.max(prices,axis=0));positive.append(outer)
    return np.array(lower),np.array(upper),np.array(den),np.array(positive),np.array(material)*(1+1e-8)


def combined_taylor(grid,lo,hi,den,outer,raw,phys,comp,center_scale,trial_scale):
    h=np.diff(grid);hz=np.sqrt(h)*(1+1e-10);iw=1/lo
    # Signed h0 and h1 are already bounded in the five physical slots.
    s=np.array([2.544e-12,1.773e-11,7.171e-13,1.194e-11,2.198e-11])
    s+=X*np.array([1.792e-6,5.694e-5,6.39e-7,1.28216e-4,1.7180e-5])
    cc=np.array([2.5*C,5*np.sqrt(93/.000384395)*C,81*C,
                 5*777/np.sqrt(.000384395)*C,138*81*C])
    # Upper bounds on the bare quintic perturbations in the original metric.
    h0=s[:,None]*(1+1e-8)+np.zeros((5,len(h)))
    h0[0]+=cc[0];h0[1]+=iw*cc[1];h0[2]+=iw*cc[2]
    h0[3]+=iw**2*(cc[3]+1.003*cc[2]);h0[4]+=iw**2*(cc[4]+1.003*cc[1])
    shell=(grid[1:]>6.2157)&(grid[:-1]<6.23099)
    d=(7/2048)**2;dt=7/2048
    a,a1,a2=2.319,.763,2.755
    h0[0]+=X*d*a*shell
    h0[1]+=X*dt*a*iw*shell;h0[2]+=X*d*a1*iw*shell
    h0[3]+=X*(dt+1.003*d)*a1*iw**2*shell
    h0[4]+=X*(d*a2+1.003*dt*a)*iw**2*shell
    yinf=center_scale*h0;y2=yinf*hz
    if trial_scale:
        # Physical output has slots (v,p,a,Hss,M,C,p/w,a/w). The weak
        # calculation requires the two angular Hessian slots, not Hss.
        sp=np.max(phys[:,0,0,[0,1,2,4,5],:],axis=-1)
        if sp.shape==(len(h),5):sp=sp.T
        assert sp.shape==h0.shape
        rp=np.max(raw[:,0,0],axis=-1).T
        sp=np.minimum(sp,np.array([rp[0],iw*rp[1],iw*rp[2],
                         iw**2*(rp[4]+1.003*rp[2]),iw**2*(rp[5]+1.003*rp[1])]))
        cn=np.max(comp[:,1,0],axis=-1)
        t,z,v=cn.T
        s2=np.minimum(sp*hz,np.array([v,iw*t,iw*z,
                        iw**2*(1062*t+1.003*z),iw**2*(1062*z+1.003*t)]))
        yinf+=trial_scale*sp*(1+1e-8);y2+=trial_scale*s2*(1+1e-8)
    # Actual true metric for the bare input and its first angular Hessians.
    eta=center_scale*8.448e-13+trial_scale*8.18e-18
    gamma=(1.235*eta*(grid[1:]>=4.647299)+center_scale*X*d*shell)*(1+1e-9)
    gu=(24.2*eta*((grid[1:]>=4.647299)&(grid[:-1]<=6.757001))+center_scale*X*dt*shell)*(1+1e-9)
    yinf[3]+=3e-9*yinf[2]*iw;yinf[4]+=3e-9*yinf[1]*iw
    y2[3]+=3e-9*y2[2]*iw;y2[4]+=3e-9*y2[1]*iw
    yinf=yinf*(1+1e-8)+1e-135;y2=y2*(1+1e-8)+1e-135
    p0=np.where(outer,.795,1.515);a0=np.where(outer,.016,.516)
    c0=np.where(outer,3.863,7.53);m0=np.where(outer,.074,1.145)
    def slope(base,k):
        return base,yinf[k]+gamma*base,y2[k]+gamma*base*hz,gamma*y2[k]+.5*gamma**2*base*hz
    def hess(base,k,first,index,offset):
        b=yinf[k]+gu*first*iw;l=y2[k]+gu*first*iw*hz
        return base,b+2*gamma*(base+offset),l+2*gamma*(base+offset)*hz,(
            gu*y2[index]*iw+2*gamma*l+2*gamma**2*(base+offset)*hz)
    p=slope(p0,1);a=slope(a0,2)
    cr=hess(c0,4,p0,1,1);mr=hess(m0,3,a0,2,0)
    w=(hi,hi*gamma,hi*gamma*hz,hi*gamma**2*hz/2)
    u=(1.003,gu,gu*hz,0.)
    R=(10.1,2*yinf[0],2*y2[0],0.)
    S=add(R,mul(a,a));W=add(S,mul(p,p));b=np.sqrt(den)*(1-1e-10)
    isq=function(W,1/b,1/(2*b*den),3/(8*b*den**2))
    sq=function(W,3.2,1/(2*b),1/(8*b**3))
    inverse=lambda j:function(j,1/den,1/den**2,1/den**3)
    rs=inverse(S);rr=inverse(R)
    P=add(prod(w,p,cr,rs,isq),prod(u,sq,rs))
    A=add(prod(w,p,mr,rs,isq),prod(w,a,sq,rr,rs))
    V=add(prod(w,w,sq,rr,rr),prod(w,rr,add(mul(p,P),mul(a,A))))
    return np.stack([v[3] for v in (P,A,V)],axis=1)*(1+2e-8)+1e-130


def run(root,notes):
    physical=json.loads(one(root,"matched-source-field-change.json").read_text())
    P=physical["encodedResidualBudgets"]
    md=json.loads((notes/"2026-12-07-e68bc6c3-R539-middle-radial-coefficient-receipt.json").read_text())
    with np.load(one(root,"known-taylor-local.npz"),allow_pickle=False) as f:grid=f["nodes"]
    h=np.diff(grid);rho=1062*h/11
    lo,hi,den,outer,b=geometry(grid,md)
    mats=np.column_stack([b[:,0],b[:,1],b[:,2],b[:,3]])
    # Separate ordinary output of the smoothing, whose value vanishes at
    # both endpoints of each element, from the resolved P6 contribution.
    d,s,g,v=mats.T
    lam=(d+g+np.sqrt((d-g)**2+4*s*s))/2
    dop=np.hypot(lam,v*h/3)*(1+1e-10)
    vals={}
    for name,dig in (("material-jets","d8f529a3f3e57732275104267c6ea8b4a818250ad33ec40298739f1b7ebdfa81"),
                     ("physical-jets","2867e7993b7d7a2ecffdcf3ffa94f0ad5145c4cde5fc93cf46cf15761dddd551"),
                     ("component-norms","b1f7c4687947d7ccf44c4605e83849867c9e6eb0b534178e2783b02ea6fd13b0"),
                     ("local-h1","2318554acf60920987ea2e36a4fe114652fa7617c64bf893bbb47b4c8f71672e")):
        p=one(root,name+".npy")
        if sha(p)!=dig:raise ValueError("different retained trial")
        vals[name]=np.load(p,mmap_mode="r",allow_pickle=False)
    corr=np.sqrt(np.sum((vals["local-h1"][:,1,0]*dop[:,None])**2,axis=0))*(1+1e-9)
    wp=np.array([json.loads(l) for l in one(root,"new.ndjson").read_text().splitlines()])
    loc=np.array([np.max(wp[(wp[:,0]<b)&(wp[:,1]>a),2:6],axis=0) for a,b in zip(grid[:-1],grid[1:])])
    d,s,g,v=(mats+loc*(1+1e-9)).T
    zz=np.max(d+2*rho*s+rho**2*g+(h/11)**2*v)*(1+1e-9)+1e-6
    if zz>=1000 or np.max(loc)>=.1:raise ValueError("uncovered whole weak coefficient")
    par=np.array([1.308e-16,8.483e-19])
    # Covers the difference of the true metric columns against regular and
    # complementary tests; the two frozen field columns are bounded by 20.
    pmax=np.max(wp[:,6:],axis=0)
    eta=np.sqrt(12*np.sum(pmax**2))+8e-6+2e-7
    if eta>=1:raise ValueError("large cross-field metric change")
    scaleDiff=float(eta*par[0]+20*par[1])
    # Baseline reference residual term 3*w^2 F_b J_b s/W, with H1->C0<2.5,
    # and the independent residual contribution in the log metric column.
    fbase=5.024e-11*(16*2.5*1.346e-13+200*par[0])
    bank=max(np.max(r["ordinaryVolume"]) for r in physical["results"])
    known_change=bank+scaleDiff+fbase+2e-20
    refN=np.array(physical["referenceRetainedResidual"])+known_change
    refZ=np.sqrt(zz)*np.array(P["zeroInverseEnergy"])+2*bank+scaleDiff+fbase+2e-20
    # Continuous source measurement against the original unshifted trial.
    # This upper is for the verified three Bernstein right-hand sides.
    oldM=9.012e-15
    zeta=np.array([2.021587e-15,1.276904e-15,2.023105e-15])
    # Both the genuine compact-control and high-force signed refinements
    # have already been enclosed in the joint norm. Here the ordinary H1
    # test is stronger, verified by the upper bound on the simple weights.
    if np.max(.05*loc[:,[0,2,3]]/34+[1e-9]*3)>=1:raise ValueError("combined norm not below H1")
    delta=np.array([1.184155e-15,3.709e-21,1.184155e-15])
    measured=np.sqrt((9.1525e-18)**2+(6.007e-20)**2+(5.263009e-18)**2)
    # Old cut, fields, all parameter and compact-control error terms.
    n=delta+measured+np.array([4.101e-18,4.170e-18,4.434e-18])+2.80e-19
    source0=JH*(oldM+n+zeta)
    residual=JH*(refN+n+zeta)+refZ+corr
    def volume(center_scale,trial_scale):
        rows=combined_taylor(grid,lo,hi,den,outer,vals["material-jets"],vals["physical-jets"],
                             vals["component-norms"],center_scale,trial_scale)
        return np.sqrt((rows*rows).sum(axis=0))*(1+1e-8)
    # D^2[T-uS,S] is a mixed derivative. Its individual absolute
    # product-rule terms occur in the positive half-second-derivative
    # majorant for a*T+(a+1/a)*S. This holds before any sum or minimum.
    cross=np.stack([volume(a,a+1/a) for a in (1/16,1/8,1/4,1/2,1.,2.,4.)])
    cross=np.min(cross,axis=0)
    out=[]
    for take in (False,True):
        vc=volume(1.,float(take))
        ct=min(np.linalg.norm(vc),2.440630e-15+(np.linalg.norm(cross) if take else 0.))+2e-23
        ordinary=(residual if take else source0)+ct+2.516927e-18
        out.append(dict(subtractC2=take,combinedTaylor=ct,volumeComponents=vc.tolist(),
                   mixedComponents=cross.tolist() if take else [],materialResidual=ordinary.tolist()))
    print(json.dumps(dict(state="explicit R497-based meridian center",zeroBlockUpper=zz,
        smoothingWeak=corr.tolist(),baselineFieldTransfer=known_change,sourceError=n.tolist(),results=out)),flush=True)


if __name__=="__main__":
    p=argparse.ArgumentParser();p.add_argument("root",type=Path);p.add_argument("notes",type=Path)
    opt=p.parse_args();run(opt.root,opt.notes)
