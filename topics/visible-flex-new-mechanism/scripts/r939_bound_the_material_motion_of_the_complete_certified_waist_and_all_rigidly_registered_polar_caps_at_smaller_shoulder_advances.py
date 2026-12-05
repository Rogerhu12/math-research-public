"""Full-waist rigid-motion brackets and the independent two-rim phase/height window."""
import argparse
import json
import math
import time
from fractions import Fraction as Q
from pathlib import Path

import numpy as np
from flint import arb, ctx
from scipy.optimize import minimize_scalar

import r939_change_the_actual_initial_waist_and_native_shoulder_by_a_perimeter_preserving_center_stretch_and_test_the_old_marked_paths_on_the_new_rims as waist

v=waist.v
f=waist.f
I=waist.I


def total(x):
    while len(x.l)>1:
        n=len(x.l)//2
        y=x[:n]+x[n:2*n]
        x=cat(y,x[-1:]) if len(x.l)%2 else y
    return x[0]


def cat(*items):
    return I(np.concatenate([x.l for x in items]),np.concatenate([x.h for x in items]))


def normalized_weights(x):
    w=np.rint(x*(2**36)).astype(np.int64)
    w[np.argmax(x)]+=(2**36)-int(w.sum())
    if min(w)<0:raise ArithmeticError('nonpositive rational witness')
    return I(w/(2**36))


def weighted(t,w):
    return total(t*w[(slice(None),)+(None,)*(t.l.ndim-1)])


def rms_proposal(X,Y,steps=240):
    w=np.full(len(X),1./len(X))
    best=-1.
    for j in range(steps):
        x=X-w@X;y=Y-w@Y
        C=(x*w[:,None]).T@y
        u,s,vh=np.linalg.svd(C)
        O=u@vh
        residual=np.sum((x@O-y)**2,axis=1)
        val=w@residual
        if val>best:best=val;ww=w.copy()
        eta=.46/(1+j/20)**.35
        w*=np.exp(eta*(residual-residual.max()))
        w/=w.sum()
    return best,ww


def certify_rms(X,Y,w):
    w=normalized_weights(w)
    x=X-weighted(X,w);y=Y-weighted(Y,w)
    C=weighted(x[:,:,None]*y[:,None,:],w)
    # A nearly orthogonal floating basis is only a proposal. Its smallest
    # singular value and every column of C V are enclosed independently.
    V=I(np.linalg.svd(C.mid())[2].T)
    E=total(V[:,:,None]*V[:,None,:])-I(np.eye(3))
    delta=max(sum(max(abs(E.l[i,j]),abs(E.h[i,j])) for j in range(3)) for i in range(3))
    delta=np.nextafter(delta+1.e-14,np.inf)
    CV=total(I(C.l.T,C.h.T)[:,:,None]*V[:,None,:])
    nuclear=total(total(CV.sq()).sqrt())/(I(1)-I(delta)).sqrt()
    z=weighted(v.vdot(x,x)+v.vdot(y,y),w)-2*nuclear
    return float(max(I(0.).l,z.l)**.5) if z.l<=0 else float(I(z.l).sqrt().l)


def waist_upper(X,N,k):
    Y=waist.roll(X,-k);xx=X.mid();yy=Y.mid()
    def approximate(angle):
        c,s=np.cos(angle),np.sin(angle)
        p=xx.copy();p[:,:2]=np.column_stack((c*xx[:,0]-s*xx[:,1],s*xx[:,0]+c*xx[:,1]))
        return np.linalg.norm(p-yy,axis=1).max()
    a=np.linspace(-np.pi,np.pi,193)
    j=int(np.argmin([approximate(t) for t in a]))
    center=a[j];d=a[1]-a[0]
    angle=float(minimize_scalar(approximate,bounds=(center-d,center+d),method='bounded').x)
    c=v.ar.arbI(arb(angle).cos());s=v.ar.arbI(arb(angle).sin())
    P=v.stack([c*X[...,0]-s*X[...,1],s*X[...,0]+c*X[...,1],X[...,2]])-Y
    residual=v.vdot(P,P).sqrt()
    # The entire native outer waist is strictly convex. Any two adjacent
    # tangent directions differ by less than pi, with positive orientation.
    T=v.stack([-N[...,1],N[...,0]])
    T=T/waist.dot2(T,T).sqrt()[:,None];V=waist.roll(T,-1)
    if min((T[...,0]*V[...,1]-T[...,1]*V[...,0]).l)<=0:raise ArithmeticError('turn')
    c0=waist.dot2(T,V);D=waist.roll(X,-1)-X
    ell=v.vdot(D,D).sqrt()/((1+c0)/2).sqrt()
    # Choose the better endpoint of each sector by the combined traversed
    # arclength on source and target. Each partial sum plus its complement
    # equals the two complete sector arclengths, independent of native speed.
    err=(ell+waist.roll(ell,-k))/2
    combined=I(np.maximum(residual.l,waist.roll(residual,-1).l),np.maximum(residual.h,waist.roll(residual,-1).h))+err
    return angle,float(combined.h.max())


def threshold_table(U,X0,Z0,Z,p,k):
    # Upper cell heights are restricted by every same-/opposite-side
    # hard-rim pair. All four endpoint families are geometrically specified.
    n=len(Z.l);Y=waist.roll(X0,-p);C=waist.roll(Z,-k)
    pair=waist.distance(Y,Y,3).sq()-f.wrap(Q(1000001,999999))*U[:n,:n].sq()
    np.fill_diagonal(pair.l,-np.inf)
    native_cross=waist.distance(Y,Y*I(np.array([1.,1.,-1.])),3).sq()-f.wrap(Q(1000001,999999))*U[:n,2*n:3*n].sq()
    invalid=bool(np.max(pair.l)>0 or native_cross.l.max()>0)
    lo,hi=-np.inf,np.inf
    for i,j,sa,sb in ((0,1,1,1),(2,1,-1,1),(1,3,1,-1)):
        A=Y if i in (0,2) else C
        V=A*I([1.,1.,sa]);W=C*I([1.,1.,sb])
        D=W[None,:,:]-V[:,None,:]
        Uij=U[i*n:(i+1)*n,j*n:(j+1)*n]
        rem=f.wrap(Q(1000001,999999))*Uij.sq()-D[...,0].sq()-D[...,1].sq()
        if rem.h.min()<0:return None
        rr=I(np.maximum(0.,rem.l),rem.h).sqrt();kz=sb-(sa if i==1 else 0)
        aa=(-D[...,2]-rr)/kz;bb=(-D[...,2]+rr)/kz
        if kz<0:aa,bb=bb,aa
        lo=max(lo,float(aa.l.max()));hi=min(hi,float(bb.h.min()))
    Csep=waist.distance(C,C,3).sq()-f.wrap(Q(1000001,999999))*U[n:2*n,n:2*n].sq()
    if invalid or np.max(Csep.l[~np.eye(n,dtype=bool)])>0 or lo>hi:return None
    return lo,hi


def main(args,cfg):
    tic=time.perf_counter();ctx.prec=160
    op=cfg['small_rim_advances'];n=48
    raw=v.yaw.receiver.op.prior.before.read(args.input/'native',cfg['native']['samples'])
    wide=v.yaw.receiver.old.ports.world.Wide(raw,2)
    K=wide.count//n;assert n*K==wide.count
    X,N=v.hard_native(wide,0,wide.count,Q(0))
    L,_=v.hard_native(wide,cfg['shifted']['ring'],n,Q(0))
    C0,_=v.cap_sites(n,Q(0),1.10,.69,1.44,.83,0.)
    C,_=v.cap_sites(n,Q(0),1.10,1.,0.,.83,0.)
    V=np.load(args.input/'graph_return'/cfg['graph_return']['paths']['name']);U=I(V['upper'])/int(V['scale'])
    S=I(np.array([1.,1.,-1.]))
    waistmarks=[];windows=[];proposals=[];cert=[]
    for p in op['lower_advances']:
        Y=waist.roll(X,-p*K);val,w=rms_proposal(X[::5].mid(),Y[::5].mid())
        phi,ub=waist_upper(X,N,p*K)
        waistmarks.append(dict(phase=p,lower=certify_rms(X[::5],Y[::5],w),upper=ub,upper_yaw=phi))
        YR=waist.roll(L,-p)
        for k in range(48):
            W=threshold_table(U,L,C0,C,p,k)
            if W is None:continue
            windows.append([p,k,*W])
            for H in op['physical_pole_heights']:
                if not W[0]<=H<=W[1]:continue
                # Preliminary scans use all twelve true cap and waist samples.
                Ys=Y[::wide.count//24];Xs=X[::wide.count//24]
                YA=waist.roll(C,-k)+I(np.array([0.,0.,H]))
                aa=cat(Xs,L[::4],L[::4]*S,C0[::4],C0[::4]*S,I(np.array([[0.,0.,1.44],[0.,0.,-1.44]])))
                bb=cat(Ys,YR[::4],YR[::4]*S,YA[::4],YA[::4]*S,I(np.array([[0.,0.,H],[0.,0.,-H]])))
                score,w=rms_proposal(aa.mid(),bb.mid(),35)
                proposals.append((score,p,k,H))
    for p in op['lower_advances']:
        rows=sorted((z for z in proposals if z[1]==p),reverse=True)[:3]
        for score,_,k,H in rows:
            Y=waist.roll(X,-p*K);YR=waist.roll(L,-p);YA=waist.roll(C,-k)+I(np.array([0.,0.,H]))
            aa=cat(X[::5],L,L*S,C0,C0*S,I(np.array([[0.,0.,1.44],[0.,0.,-1.44]])))
            bb=cat(Y[::5],YR,YR*S,YA,YA*S,I(np.array([[0.,0.,H],[0.,0.,-H]])))
            _,w=rms_proposal(aa.mid(),bb.mid(),350)
            cert.append([p,k,H,certify_rms(aa,bb,w)])
    np.savez_compressed(args.out/'phase-height-and-rigid-motion-witness-table.npz',windows=np.asarray(windows),certified=np.asarray(cert))
    doc=dict(status='complete',waist=waistmarks,surviving_phase_windows=len(windows),tested_lower_phases=op['lower_advances'],full_mark_candidates=cert,
             windows_by_phase={str(p):[row[1:] for row in windows if row[0]==p] for p in op['lower_advances']},
             seconds=time.perf_counter()-tic)
    (args.out/'summary.json').write_text(json.dumps(doc,allow_nan=False)+'\n')


if __name__=='__main__':
    p=argparse.ArgumentParser()
    for k in ('config','input','out'):p.add_argument('--'+k,type=Path,required=True)
    args=p.parse_args();args.out.mkdir(exist_ok=True);main(args,json.loads(args.config.read_bytes()))
