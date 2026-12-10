"""Finite material amplitude on one thick reference, with free terminal labels.

The physical initial directions are the two mirror-regular modes of this
specific two-drop meridian. Terminal rigid-pose-quotient RMS over eight
material labels is constrained, while every coordinate is free to respond.
"""
import json
from pathlib import Path
import numpy as np
from scipy.integrate import solve_ivp
from hard_chord_full_movie import reference
from smooth_normal_drop_controls import Shape, ramp
from regular_twist_movie import model, seed, audit, objective, CENTER, RING
OUT=Path("free_material_native")
OUT.mkdir(exist_ok=True)


def radial_fields(per):
    j=np.array([2.,3.])
    lam,ratio=CENTER
    o=Shape(.6,.25,.72,np.log([2.0134,3.2061,lam,ratio]))
    values=[]
    for left,right,k in o.parts:
        if k==0:
            for x in np.linspace(0.,right,per+1):
                f=x**j
                values.append(np.stack([-.6*x*j*f/(j+1),f],axis=1).ravel())
            y=np.r_[values[-1],right]
            continue
        nodes=left+(right-left)*(np.array([0.,.09,.91,1.]) if k in (1,3,5) else np.array([0.,1.]))
        pts=np.linspace(left,right,per+1)[1:]
        def rhs(x,y):
            if k==5:
                h,_=ramp(x)
                angle=o.th+(.5*np.pi-o.th)*h
                p,c,speed,r=np.cos(angle),np.sin(angle),o.turn,y[-1]
            else:
                _,p,c,_,speed=o.calc(k,x)
                r=x
            a,f=y[:4].reshape(2,2).T
            da=-((j*j-1)*p*a+j*j*c*f)/r
            return np.r_[np.stack([da,-p/c*da],axis=1).ravel()*speed,p*speed]
        for a,b in zip(nodes[:-1],nodes[1:]):
            sol=solve_ivp(rhs,[a,b],y,method="DOP853",atol=2e-14,rtol=8e-14,
                          dense_output=True,max_step=(b-a)/4)
            if not sol.success: raise ValueError(sol.message)
            values.extend(sol.sol(x)[:4] for x in pts[(pts>a)&(pts<=b)])
            y=sol.y[:,-1]
    v=np.array(values)[1:]
    # The exact input has both equatorial f=0. The numerical representative
    # introduces a tiny shooting defect; this is an initialization only.
    return np.vstack([v,v[-2::-1]*np.array([1.,-1.,1.,-1.])])


def mode_initializers(m,per,Q):
    v=radial_fields(per); q=np.arange(Q)*2*np.pi/Q
    er=np.stack([np.cos(q),np.sin(q)],axis=1)
    et=np.stack([-np.sin(q),np.cos(q)],axis=1)
    sols=[];errors=[]
    for i,(j,ph) in enumerate([(2,0.),(3,.41)]):
        a=v[:,2*i,None];f=v[:,2*i+1,None]
        angle=j*q-ph
        H=a[:,:,None]*(np.cos(angle)[:,None]*er-np.sin(angle)[:,None]*et/j)[None,:,:]
        Z=f*np.cos(angle)
        wanted=np.vstack([np.concatenate([H,Z[:,:,None]],axis=2).reshape(-1,3),np.zeros((2,3))])
        wanted/=np.max(np.linalg.norm(wanted,axis=1))
        B=m["cols"][0].reshape(wanted.size,-1)
        co=np.linalg.lstsq(B,wanted.ravel(),rcond=2e-12)[0]
        sols.append(co);errors.append(float(np.max(np.linalg.norm((B@co).reshape(-1,3)-wanted,axis=1))))
    return sols,errors


def mark_data(m,Q):
    ind=np.flatnonzero(np.abs(m["radius"]-RING)<2e-11)
    assert len(ind)==2*Q
    ind=ind.reshape(2,Q)[:,::Q//4].ravel()
    return m["base"][0,ind],seed(m,1.)[0,ind],m["cols"][0,ind]


def distance(a,marks):
    original,twisted,cols=marks
    X0=original-original.mean(axis=0)
    current=twisted+cols@a
    Y=current-current.mean(axis=0)
    L,sv,R=np.linalg.svd(X0.T@Y)
    err=Y-X0@(L@R)
    delta=np.sqrt(np.mean(np.sum(err*err,axis=1)))
    jac=np.einsum("ij,ijd->d",err,cols)/(len(Y)*max(delta,1e-20))
    return float(delta),jac,float(sv[-1])


def run(T,per,Q,n,top,steps,mix):
    m=model(per,Q,n,top)
    marks=mark_data(m,Q)
    modes,projection=mode_initializers(m,per,Q)
    d=len(modes[0]);nd=T*d
    kernel=mix[0]*modes[0]+mix[1]*modes[1]
    weights=np.arange(1,T+1)[:,None]/T
    for amp in (.55,.32,.18,.10,.055,.03,.017,.009):
        x=(weights*kernel[None,:]*amp).ravel()
        _,_,_,gates=objective(x,m,T,False)
        if distance(x[-d:],marks)[0] >= 2.425 and gates[0]>.48 and gates[1]>1.25 and gates[2]<.92:
            break
    else: raise ValueError("No regular symmetry-breaking seed in the declared list")
    xstart=x.copy()
    trust=.01;hist=[]
    for it in range(steps):
        old,H,g,_=objective(x,m,T,True)
        D,j,_=distance(x[-d:],marks)
        J=np.r_[np.zeros(nd-d),j]
        H.flat[::nd+1]+=trust
        ds,normal=np.linalg.solve(H,np.c_[-g,J]).T
        lower=2.425
        if D+J@ds<lower:
            ds+=normal*(lower-D-J@ds)/max(J@normal,1e-30)
        used=0.
        for f in (1.,.5,.25,.125,.0625,.03125,.015625,.0078125):
            trial=x+f*ds
            newD,_,_=distance(trial[-d:],marks)
            if newD<2.423:continue
            new,_,_,s=objective(trial,m,T,False)
            if new<old and s[0]>.42 and s[1]>1.18 and s[2]<.93:
                x=trial;used=f;break
        trust=min(100.,trust*3) if not used else max(.0001,trust*.72)
        hist.append([it,old,D,trust,used])
    fine=model(per*2+10,Q*2,n,top);fm=mark_data(fine,2*Q)
    def summary(xx):
        z=audit(xx,fine,T,8*T+1)
        z.pop("markCorrection");z.pop("guaranteedMarkRatio")
        ds,_,sing=distance(xx[-d:],fm)
        z.update(eightRms=ds,eightOverD=ds/12.1,smallestCovariance=sing/8)
        return z
    out=dict(T=T,radial=n,angular=top,train=[per,Q],fine=[per*2+10,2*Q,8*T+1],
             unknowns=nd,steps=steps,accepted=sum(s[-1]>0 for s in hist),mix=mix,
             kernelScale=amp,projectedModeErrors=projection,start=summary(xstart),end=summary(x))
    np.save(OUT/f"coeff_{T}_{top}.npy",x)
    (OUT/f"history_{T}_{top}.json").write_text(json.dumps(hist))
    return out


if __name__=="__main__":
    ans=[]
    for opts in ((3,6,16,3,4,22,[.85,.40]),(5,8,20,4,6,30,[-.52,1.])):
        row=run(*opts);ans.append(row)
        print("FREE-MATERIAL",json.dumps(row),flush=True)
        (OUT/"mathematics.json").write_text(json.dumps(ans,indent=2))
