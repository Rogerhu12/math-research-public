"""Resume the original common-arclength coefficients with a Cartesian trust region modulo proper pose."""
import json
import os
from pathlib import Path
import numpy as np
from scipy.interpolate import CubicSpline
from scipy.sparse.linalg import LinearOperator,lsmr
from scipy.spatial.transform import Rotation
import common_arclength_movie as cm
import latitude_pose_arclength as ar

hashes={
 'linear_fixedH':'eb0433cd31c53641548e521c119d17445d8d41666ad965c832ecb19941de796b',
 'linear_freeH':'167bdbd81a6c884f623b850bd411e93a8d879376969b038268c6cf9c7c32f98a',
 'rotating_fixedH':'410b49369d008b7ebdb2e234a5c27b676b7d3688ac0fed585721e66d289bad38',
 'rotating_freeH':'709a65701da34e154f2eae008f3a392d05e086b380f8b2fb9cddd447f865e47f'}


def frames(problem,x,gs):
    y=problem.y;_,z=problem.unpack(x)
    H=np.array([d['v'] for d in problem.dat[0]])*np.exp([cm.circumference(u)[0][:problem.nh]@z for u in y])
    ans=[]
    for g in gs:
        O=np.eye(3);a=np.zeros(3);P=[]
        for j,(p,w,b,th) in enumerate(g):
            P.append(H[j]*cm.translate(p,th)@O.T+a)
            if j+1==len(g):break
            dy=y[j+1]-y[j];W=(w+g[j+1][1])/2
            B=(H[j]*b+H[j+1]*g[j+1][2])/2
            a+=dy*O@Rotation.from_rotvec(dy*W/2).apply(B)
            O=O@Rotation.from_rotvec(dy*W).as_matrix()
        P=np.asarray(P)
        signed=np.r_[-y[:0:-1],y]
        mer=CubicSpline(signed,np.concatenate([-np.roll(P[:0:-1],problem.nq//2,axis=1),P]),axis=0)
        U=mer(y,1);V=ar.derivative(P,axis=1);A=ar.norm(np.cross(U,V))
        if not np.all(A>1e-8):raise ValueError('singular trial frame')
        ans.append((P,U,V))
    return ans


def displacement(f,g):
    peak=0.;sq=0.
    for (P,U,V),(Q,S,T) in zip(f,g):
        pp=P.reshape(-1,3);qq=Q.reshape(-1,3);cp=pp.mean(0);cq=qq.mean(0)
        a,_,b=np.linalg.svd((qq-cq).T@(pp-cp))
        O=a@np.diag([1.,1.,np.sign(np.linalg.det(a@b))])@b
        z=[ar.norm((Q-cq)@O+cp-P)/3.2,
           ar.norm(S@O-U)/ar.norm(U),ar.norm(T@O-V)/ar.norm(V)]
        peak=max(peak,*[float(v.max()) for v in z])
        sq+=sum(np.mean(v*v) for v in z)/(3*len(f))
    return peak,float(np.sqrt(sq))


def score(r):
    v=np.abs(r);tail=np.quantile(v,.985)
    excess=np.maximum(0.,v-tail)
    return float(np.mean(r*r)+.045*np.sqrt(np.mean(v**4))+.12*np.mean(excess**2))


def fit(j,x,nit):
    history=[];damp=.11;radius=.16
    for it in range(nit):
        r,g,Js,Hs=j.eval(x,True);base=frames(j,x,g)
        ww=1+np.minimum(6.,abs(r)/(np.sqrt(np.mean(r*r))+1.e-11))**.8
        def fwd(dx):
            c,z=j.unpack(dx)
            v=np.stack([s@v.ravel()+h@z for s,h,v in zip(Js,Hs,c)])
            return ((v-v.mean(axis=0))*ww).ravel()
        def adj(a):
            z=a.reshape(r.shape)*ww;zz=z-z.mean(axis=0)
            cc=np.stack([s.T@v for s,v in zip(Js,zz)])
            hh=sum(s.T@v for s,v in zip(Hs,zz))
            return np.r_[(j.T.T@cc).ravel(),hh]
        ds=np.stack([np.asarray(a.power(2).T@(w*w)).ravel() for a,w in zip(Js,ww)])
        dh=sum(np.sum((a*w[:,None])**2,axis=0) for a,w in zip(Hs,ww))
        inv=1/np.maximum(.025,np.sqrt(np.r_[((j.T*j.T).T@ds).ravel(),dh]))
        op=LinearOperator((r.size,j.nall),matvec=lambda v:fwd(inv*v),
                          rmatvec=lambda v:inv*adj(v),dtype=float)
        # Levenberg controls small singular values. There is no coefficient cutoff.
        ret=lsmr(op,-(ww*r).ravel(),damp=damp,atol=2.e-7,btol=2.e-7,maxiter=230+it*5)
        dx=inv*ret[0];dc,dz=j.unpack(dx)
        old=max(1.,np.max(abs(dc[:,:,:6*j.m]))/.24,np.max(abs(dc[:,:,-1]))/.22)
        if j.free:old=max(old,np.max(abs(dz))/.25)
        start=score(r);save=x;best=start;accepted=(0.,0.,0.)
        tests=[]
        for alpha in [1.,.5,.25,.125,.0625,.03125,.015625,.0078125,.00390625]:
            xx=x+alpha*dx
            try:
                rr,gg=j.eval(xx);trial=frames(j,xx,gg)
                p,rms=displacement(base,trial)
                merit=score(rr)
                if not np.isfinite(merit+p+rms):continue
            except (AssertionError,ValueError,FloatingPointError,np.linalg.LinAlgError):continue
            tests.append([alpha,p,rms,merit])
            # These bounds charge actual position and both tangent vectors.
            if p>1.5*radius or rms>.65*radius:continue
            if merit<best:best=merit;save=xx;accepted=alpha,p,rms
        alpha,p,rms=accepted;x=save
        if alpha>=.25:
            damp=max(.0006,damp*.74);radius=min(.35,radius*1.14)
        elif alpha>=.015625:damp=min(1.,damp*1.25)
        else:
            damp=min(3.,damp*2.6);radius=max(.035,radius*.88)
        history.append(dict(i=it,merit=best,previous=start,maximum=float(np.max(abs(r))),
                            accepted=accepted,old_raw_divisor=float(old),tests=tests,
                            lsqr_iterations=int(ret[2]),damping=damp,radius=radius))
    return x,history


def main():
    word=os.environ['TRUST_ARC'];spin=float(word.startswith('rotating'));free=word.endswith('freeH')
    saved=ar.checked('CHECKPOINT','common_arc.npz',hashes[word])
    x=saved['x1'].copy()
    base=cm.Base(spin);out=[];arr={}
    for level,(ny,nq,nt,nit) in enumerate([(25,48,9,20),(33,64,13,26)]):
        prob=cm.Joint(base,np.linspace(0,1,nt),np.linspace(0,2,ny),nq,288,3,7,5,free)
        x,hist=fit(prob,x,nit)
        vf=cm.Joint(base,np.linspace(0,1,2*nt-1),np.linspace(0,2,2*ny-1),2*nq,384,3,7,5,free)
        rec,p,q=cm.physical(vf,x)
        rec.update(level=level,old_divisor_range=[min(r['old_raw_divisor'] for r in hist),
                                                  max(r['old_raw_divisor'] for r in hist)],
                   accepted=sum(r['accepted'][0]>0 for r in hist),first_merit=hist[0]['previous'],
                   last_merit=hist[-1]['merit'])
        print('PHYSICAL_TRUST_RETURN',json.dumps(rec,allow_nan=False),flush=True)
        rec['history']=hist;out.append(rec)
        arr['x'+str(level)]=x.copy();arr['waist'+str(level)]=p;arr['rim'+str(level)]=q
        np.savez_compressed('physical_trust.npz',**arr)
        Path('physical_trust.json').write_text(json.dumps(out,allow_nan=False)+'\n')
if __name__=='__main__':main()
