"""Independent calibration on the frozen mother. No original fit is repeated.
The three nonzero cases evaluate connection curvature integrals and the true
weld separately from an exactly cancelled radial XY reference.
"""
import json
from pathlib import Path
import numpy as np
from scipy.integrate import cumulative_simpson
from full_turn_disk import fields,Fourier,bs,cut2,qdiff,J,BASE,CUT,END
from left_physical_state import Physical
from guarded_pressure_core import Guarded
from regular_left_core import rl
def integ(y,r):
    return cumulative_simpson(y,x=r,axis=0,initial=0.)
def norm(x):return np.linalg.norm(x,axis=-1)
def run(p,r,q,zh,theta0,reference,rigid=None,hold=False):
    hh,fr,v,frr,frq,fqqr=zh
    R=np.maximum(r,1e-13)[:,None];c0=1-v*v
    num=1+fr*fqqr/np.maximum(c0,1e-18)
    out=dict(minCircle=float(c0.min()),minN=float(num.min()))
    if min(c0.min(),num.min())<=0:
        out["status"]="positive chart unavailable";return out
    emin=np.max(fr**2/c0,axis=1);lo=emin.copy();hi=lo+1
    def turn(e):return np.mean(num/np.sqrt(np.maximum(1e-29,e[:,None]*c0-fr*fr)),axis=1)
    for _ in range(25):
        m=turn(hi)>1;hi[m]=emin[m]+2*(hi[m]-emin[m])
    for _ in range(60):
        mid=(lo+hi)*.5;m=turn(mid)>1;lo=np.where(m,mid,lo);hi=np.where(m,hi,mid)
    e=(hi+lo)*.5
    de=e[:,None]*c0-fr*fr;sq=np.sqrt(de);dp=de**(-1.5)
    P=frr*R*(fqqr+fr/e[:,None])-(frq-v)**2
    den=R*c0*num;alpha=(dp*P).sum(1)/(dp*den).sum(1);alpha[0]=0
    dens=-e[:,None]*(P-alpha[:,None]*den)*dp/R;dens[0]=0
    a=-fr*v/np.sqrt(c0);c=sq/np.sqrt(c0);oq=num/sq
    cq=-(fr*frq/c0+fr*fr*v*fqqr/c0**2)/c
    orad=(a*oq-cq)/(R*np.sqrt(c0));orad[0]=0
    th=theta0[None]+integ(orad,r)
    t=np.stack([np.cos(th),np.sin(th)],axis=-1);jt=np.stack([-t[:,:,1],t[:,:,0]],axis=-1)
    yr=a[:,:,None]*t-c[:,:,None]*jt
    vr=(frq-v)/R;ar=-frr*v/np.sqrt(c0)-fr*vr/c0**1.5
    cr=(2*alpha[:,None]*e[:,None]-2*fr*frr/c0-2*fr*fr*v*vr/c0**2)/(2*c)
    yrr=(ar+c*orad)[:,:,None]*t+(a*orad-cr)[:,:,None]*jt
    Yref,Vref,Vqref=reference
    y=Yref+integ(yr-Vref,r)
    yq=Vqref+qdiff(y-Yref,1)
    # q derivative of the smooth correction includes every angular component.
    yqq=qdiff(yq,1);yrq=qdiff(yr,1)
    yr0=yr.copy();yq0=yq.copy()
    rgrid=R[:,:,None];Jpos=yq-(R*np.sqrt(c0))[:,:,None]*t
    tt=integ(dens,r);Jflux=integ(tt[:,:,None]*(c[:,:,None]*t+a[:,:,None]*jt),r)
    Et=qdiff(th-q[None],1)+1-oq
    out.update(status="developed",maxTurnError=float(abs(turn(e)-1).max()),
               angleIdentity=float(abs(Et-tt).max()),Jray=float((norm(Jpos)/R)[1:].max()),
               Jflux=float((norm(Jflux)/R)[1:].max()),Jidentity=float((norm(Jpos-Jflux)/R)[1:].max()))
    def gram(vr,vq):
        E=(vr*vr).sum(2)+fr*fr;G=(vq*vq).sum(2)/R**2+v*v
        F=((vr*vq).sum(2)/R+fr*v)/np.sqrt(e[:,None])
        ee=E/e[:,None]-1;gg=G-1
        return (.5*(abs(ee+gg)+np.hypot(ee-gg,2*F)))[1:]
    raw=gram(yr,yq);out['rawGram']=float(raw.max())
    out['rawInside']=float(raw[r[1:]<=BASE].max())
    if rigid is not None:
        ee,YY,UY,YYq,Y11,Y12,Y22=rigid
        out.update(eError=float(abs(e-ee).max()),XYerror=float(norm(y-YY).max()),rError=float(norm(yr-UY).max()),
                   qError=float((norm(yq-YYq)/R)[1:].max()),rrError=float(norm(yrr-Y11)[1:].max()),
                   rqError=float((norm(yrq-Y12)/R)[1:].max()),qqError=float((norm(yqq-Y22)/R**2)[1:].max()))
        return out
    if hold:
        chi,dr,dd=cut2((r-CUT)/.19);chi=chi[:,None,None];dr=dr[:,None,None]/.19;dd=dd[:,None,None]/.19**2
        er=np.stack([np.cos(q),np.sin(q)],axis=-1)[None]
        diff=r[:,None,None]*er-y
        yrr=(1-chi)*yrr+2*dr*(er-yr)+dd*diff
        yr=(1-chi)*yr+chi*er+dr*diff;y=y+chi*diff
        yq=r[:,None,None]*np.stack([-np.sin(q),np.cos(q)],axis=-1)[None]+qdiff(y-r[:,None,None]*er,1)
        yrq=qdiff(yr,1);yqq=qdiff(yq,1)
    actual=gram(yr,yq);idx=np.unravel_index(np.argmax(actual),actual.shape)
    U=np.dstack([yr,fr]);Q=np.dstack([yq/rgrid,v])
    SS=np.dstack([yrr,frr]);SQ=np.dstack([yrq/rgrid,frq/R]);QQ=np.dstack([yqq/rgrid**2,fqqr/R])
    vec=np.cross(U,Q);area=norm(vec);area[0]=1;N=vec/area[:,:,None]
    E=(U*U).sum(2);G=(Q*Q).sum(2);F=(U*Q).sum(2)
    l=(SS*N).sum(2);m=(SQ*N).sum(2);n=(QQ*N).sum(2)
    H=(l*G-2*m*F+n*E)/(2*area*area);K=(l*n-m*m)/(area*area)
    CC=abs(H)+np.sqrt(np.maximum(0,H*H-K));ci=np.unravel_index(np.argmax(CC[1:]),CC[1:].shape)
    out.update(actualGram=float(actual.max()),where=[float(r[1:][idx[0]]),float(q[idx[1]])],
               rawToWeldChange=float(abs(actual-raw).max()),actualC=float(CC[1:].max()),
               Chot=[float(r[1:][ci[0]]),float(q[ci[1]])])
    return out
def make(p,r,q,kind,beta,z,co):
    zsafe=np.maximum(r,1e-12);R=zsafe[:,None];w,wp,F,D,DD=fields(p,zsafe);w[0]=0;wp[0]=p.c
    cs=np.cos(q)[None];sn=np.sin(q)[None];er=np.stack([np.cos(q),np.sin(q)],axis=-1)[None]
    eq=np.stack([-np.sin(q),np.cos(q)],axis=-1)[None]
    if kind=='rigid':
        c=np.cos(beta);s=np.sin(beta)
        hh=c*z[:,None]-s*r[:,None]*cs;fr=c*w[:,None]-s*cs
        v=np.broadcast_to(s*sn,fr.shape);frr=np.broadcast_to(c*wp[:,None],fr.shape)
        qq=np.broadcast_to(s*cs,fr.shape)
        th0=np.unwrap(np.arctan2(np.cos(q),-c*np.sin(q)))
        Y=np.stack([c*r[:,None]*cs+s*z[:,None],r[:,None]*sn],axis=-1)
        Yr=np.stack([np.broadcast_to(c*cs,fr.shape)+s*w[:,None],np.broadcast_to(sn,fr.shape)],axis=-1)
        Yq=np.stack([-c*r[:,None]*sn,r[:,None]*cs],axis=-1)
        Yrr=np.stack([np.broadcast_to(s*wp[:,None],fr.shape),np.zeros_like(fr)],axis=-1)
        Yrq=np.stack([np.broadcast_to(-c*sn,fr.shape),np.broadcast_to(cs,fr.shape)],axis=-1)
        Yqq=np.stack([-c*r[:,None]*cs,-r[:,None]*sn],axis=-1)
        exact=(1+w*w,Y,Yr,Yq,Yrr,Yrq,Yqq)
        # Use both a flat radial reference and an independently integrated rigid reference.
        ref=(r[:,None,None]*er,np.broadcast_to(er,Y.shape),r[:,None,None]*eq)
        return run(p,r,q,[hh,fr,v,frr,v,qq],th0,ref,exact)
    eps=beta;a=Fourier(J,F,D,DD,q);a[:,0]=0.;a[3,0]=2*p.A*np.cos(2*q)
    b=np.zeros_like(a)
    for m,cf in co.items():
        h,d,dd=bs(r,m,18,END)
        b+=Fourier([m],(h@cf)[:,None],(d@cf)[:,None],(dd@cf)[:,None],q)
    a*=eps;b*=eps**2;v,dr,dq,dd,d1,d2=a;ev=np.exp(v);g1=ev-v;g2=ev-1
    hh=np.expm1(v)-v*v/2+b[0]+z[:,None];fr=g1*dr+b[1]+w[:,None];fq=g1*dq+b[2]
    rr=g1*dd+g2*dr**2+b[3]+wp[:,None];rq=g1*d1+g2*dr*dq+b[4];qq=g1*d2+g2*dq**2+b[5]
    fr[0]=0;fq[0]=0
    ref=(r[:,None,None]*er,np.broadcast_to(er,(len(r),len(q),2)),r[:,None,None]*eq)
    return run(p,r,q,[hh,fr,fq/R,rr,rq,qq/R],q+np.pi/2,ref,hold=True)
def main():
    old=np.load("frozen_turn/all_fields_and_controls.npz");p=Physical.__new__(Physical)
    p.L=1.;p.d=Guarded(1.,2100);p.rc=rl*np.exp(-p.L);p.prepare(old['pressure0'],True)
    co={m:old['0_1.54_18_'+str(m)] for m in [1,4,5,6]}
    rhi=np.unique(np.r_[np.linspace(0,END,22001),rl,BASE,CUT]);wh=fields(p,np.maximum(1e-12,rhi))[0];wh[0]=0
    zs=integ(wh,rhi);from scipy.interpolate import CubicHermiteSpline
    zfun=CubicHermiteSpline(rhi,zs,wh);rows=[]
    for n,m in [(440,80),(880,128),(1760,176)]:
        r=np.unique(np.r_[0.,np.linspace(.00045,rl,n//3),np.linspace(rl,BASE,n//3),np.linspace(BASE,END,n//2)])
        q=np.arange(m)*2*np.pi/m
        for kind,h,second in [('rigid',0,False),('rigid',.15,False),('rigid',.36,False),
                              ('new',.003,False),('new',.003,True),('new',.01,False)]:
            row=make(p,r,q,kind,h,zfun(r),co if second else {});row.update(kind=kind,angleOrEps=h,second=second,n=n,m=m)
            print("TRUE_TURN_CALIBRATION "+json.dumps(row,allow_nan=False),flush=True);rows.append(row)
    dest=Path("turn_calibration_native");dest.mkdir(exist_ok=True)
    (dest/'full_returns.json').write_text(json.dumps(rows,allow_nan=False))
if __name__=="__main__":main()
