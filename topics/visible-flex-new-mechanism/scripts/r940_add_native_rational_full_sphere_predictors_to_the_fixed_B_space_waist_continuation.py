"""Nonlinear all-cap continuation on one original B tensor with a free space waist."""
import json
import os
from pathlib import Path

import numpy as np
from scipy.linalg import cho_factor,cho_solve
import bend
from bend import Space,coordinate,positions,source,report


def sample(nr,nq,material,time):
    data=bend.physical(nr,nq,time,material[int(time)])
    if time:
        initial=bend.physical(nr,nq,0.,material[0])
        u=initial["X"]/data['nx'][:,:,None]
        v=(initial['Y']-data['k'][:,:,None]*initial['X'])/data['ny'][:,:,None]
        g=np.stack([np.sum(u*u,axis=2),np.sqrt(2)*np.sum(u*v,axis=2),np.sum(v*v,axis=2)],axis=2)
    else:
        g=np.zeros((*data['nx'].shape,3));g[:,:,[0,2]]=1.
    data['goal']=g
    return data


def basis(S,D):
    npoints=D['nx'].size
    result=np.zeros((2,3,npoints,S.size))
    for h,sg,u,v in S.fields(D):
        result[0,h,:,sg]=u.reshape(npoints,-1)
        result[1,h,:,sg]=v.reshape(npoints,-1)
    return result


def jets(D,A,B,w):
    k=A.shape[-1]
    a=(A.reshape(-1,k)@w[:k]).reshape(A.shape[:-1])
    m=B.shape[-1]
    b=(B.reshape(-1,m)@w[k:]).reshape(B.shape[:-1])
    frame=np.stack([D['e'].reshape(-1,3).T,D['f'].reshape(-1,3).T])
    return (frame+a+b,frame+a-b)


def score(D,frames):
    residual=[]
    for u,v in frames:
        res=np.stack([np.sum(u*u,axis=0),np.sqrt(2)*np.sum(u*v,axis=0),np.sum(v*v,axis=0)],axis=1)
        residual.append(res-D['goal'].reshape(-1,3))
    return residual


def objective(D,eg):
    return sum(np.sum(np.sum(z*z,axis=1)*D['area'].ravel()) for z in eg)/2


def jacobian(basis2,ff):
    p,q=basis2
    u,v=ff
    dot=lambda a,b: np.einsum('hi,hij->ij',a,b,optimize=True)
    return np.stack([2*dot(u,p),np.sqrt(2)*(dot(v,p)+dot(u,q)),2*dot(v,q)],axis=1)



class EnrichedSpace(Space):
    """Global physical columns from the rational P sphere, plus B spectral terms."""
    def __init__(self,nr,modes,odd,static=None):
        super().__init__(nr,modes,odd)
        self.local_size=self.size
        self.extra=0 if odd else 10
        self.size+=self.extra
        self.cached={}
        if self.extra:
            self.spectral=[]
            for side in (0,1):
                ts=(.984375,.9921875,1.)
                self.spectral.append([source.spectral_position(side,t,static) for t in ts])
            self.waist=self.evaluate(0,np.array([0.]),129)[0][0]
    def clock(self,h,angle,radial,theta,deriv=0):
        row=super().clock(h,angle,radial,theta,deriv)
        if self.extra:
            assert angle is None and radial==0 and theta==0 and deriv==0
            row[self.local_size:]=self.waist[0,h]
        return row
    def evaluate(self,side,grid,nq):
        from scipy.interpolate import BPoly
        import math
        k=source.yk if side else source.xk
        base=(source.V0 if side else source.U0).copy()
        if not side:
            a,b=source.seam
            tail=source.V0[:,:,-1].copy()
            base[:,:,-1,0]=tail[:,:,0]
            base[:,:,-1,1]=a*tail[:,:,1]
            base[:,:,-1,2]=b*tail[:,:,1]+a*a*tail[:,:,2]
        P=base[-1,-1]
        cols=[]
        for j in range(1,5):
            cols.append(sum((-1)**i*math.comb(j,i)*base[-1,-1-i] for i in range(j+1)))
        for t in [.96,.87,.65,.25]:
            slab=0 if t<.25 else (1 if t<.75 else 2)
            knots=[0.,.25,.75,1.]
            u=(t-knots[slab])/(knots[slab+1]-knots[slab])
            w=np.array([math.comb(25,i)*u**i*(1-u)**(25-i) for i in range(26)])*source.wt[slab]
            cols.append(np.einsum('i,irjmh->rjmh',w/w.sum(),base[slab])-P)
        q=np.linspace(0,np.pi/2,nq)
        raw=np.zeros((2,len(grid),210,3,self.extra))
        for j,c in enumerate(cols):
            p=BPoly.from_derivatives(k,c)
            for d in (0,1):raw[d,:,:26,:,j]=p(grid,nu=d)
        V=self.spectral[side]
        for h,m in V[0]:
            cols=[V[2][h,m]-V[1][h,m],V[2][h,m]-2*V[1][h,m]+V[0][h,m]]
            for j,f in enumerate(cols):
                for d in (0,1):
                    z=f if not d else f.derivative()
                    raw[d,:,m,h,8+j]=[float(z(source.q(x))) for x in grid]
        m=np.arange(210)
        n=m[:,None]*q
        cs,ss=np.cos(n),np.sin(n)
        out=[np.empty((len(grid),nq,3,self.extra)) for d in range(3)]
        for h in range(3):
            trig=ss if h==1 else cs
            deriv=m[:,None]*(cs if h==1 else -ss)
            for d,t,u in [(0,trig,0),(1,trig,1),(2,deriv,0)]:
                out[d][:,:,h,:]=np.einsum('rmi,mq->rqi',raw[u,:,:,h,:],t,optimize=True)
        return out
    def fields(self,D):
        yield from super().fields(D)
        if not self.extra:return
        key=(len(D['d']),len(D['q']))
        if key not in self.cached:
            nr=key[0]//2; pieces=[]
            for side,K in enumerate((source.xk,source.yk)):
                raw=(np.arange(nr)+.5)*K[-1]/nr
                if side:raw=raw[::-1]
                p,x,y=self.evaluate(side,raw,key[1])
                d,dd=coordinate(side,raw)
                assert np.max(abs(d-D['d'][side*nr:(side+1)*nr]))<1e-12
                pieces.append((x/dd[:,None,None,None],y))
            x,y=[np.concatenate(a) for a in zip(*pieces)]
            self.cached[key]=(x/D['nx'][:,:,None,None],(y-D['k'][:,:,None,None]*x)/D['ny'][:,:,None,None])
        U,V=self.cached[key]
        for h in range(3):yield h,slice(self.local_size,None),U[:,:,h,:],V[:,:,h,:]


def angular_derivative(v,odd):
    lo=np.where(np.array([False,True,False])^odd,-1,1)
    hi=np.where(np.array([True,False,False])^odd,-1,1)
    half=np.concatenate([v,v[:,-2:0:-1]*hi],axis=1)
    full=np.concatenate([half,half*np.array([-1,-1,1])],axis=1)
    ff=np.fft.rfft(full,axis=1)
    ff*=1j*np.arange(ff.shape[1])[None,:,None]
    return np.fft.irfft(ff,axis=1)[:,:v.shape[1]]


def focal(D,u,v):
    X=u*D['nx'][:,:,None]
    Y=v*D['ny'][:,:,None]+X*D['k'][:,:,None]
    mid=len(D['d'])//2
    XX=np.concatenate([np.gradient(a,b,axis=0,edge_order=2) for a,b in [(X[:mid],D['d'][:mid]),(X[mid:],D['d'][mid:])]])
    XY=angular_derivative(X,False);YY=angular_derivative(Y,True)
    dot=lambda a,b:np.sum(a*b,axis=2)
    N=np.cross(X,Y);det=dot(N,N)
    N=N/np.sqrt(det)[:,:,None]
    E=dot(X,X);F=dot(X,Y);G=dot(Y,Y)
    e=dot(N,XX);f=dot(N,XY);g=dot(N,YY)
    tr=(G*e-2*F*f+E*g)/det;gauss=(g*e-f*f)/det
    rate=(abs(tr)+np.sqrt(np.maximum(0,tr*tr-4*gauss)))/2
    return float(rate.max())

def run(nrad,nmode,seed,sequence):
    material=(source.load_inputs(),source.raw_layers())
    material=[(material[0],rows) for rows in material[1]]
    D=sample(35+nrad,3*nmode+3,material,1.)
    T=sample(81+3*nrad,8*nmode+3,material,1.)
    even=EnrichedSpace(nrad,nmode,False,material[0][0]);odd=Space(nrad,nmode,True)
    S=[even,odd]
    train=[basis(s,D) for s in S]
    # Avoid expensive full dense evaluation on the validation sheets.
    w=np.zeros(even.size+odd.size)
    xmark=even.clock(0,None,0.,0.)
    hmark=odd.clock(2,None,0.,0.)-odd.clock(2,None,0.,np.pi/2)
    hmean=odd.clock(2,0,0.,0.)
    L=np.zeros((3,len(w)));L[0,:even.size]=xmark
    L[1,even.size:]=hmark;L[2,even.size:]=hmean
    initial_axis=positions(0,np.array([0.]),3,*material[1],1.)[0][0,0,0]
    def validation(w):
        fields=[s.apply(T,x) for s,x in zip(S,(w[:even.size],w[even.size:]))]
        frame=lambda sign:[T[k]+fields[0][i]+sign*fields[1][i] for i,k in enumerate(('e','f'))]
        data=[]
        for sign in [-1,1]:
            u,v=frame(sign)
            g=np.stack([np.sum(u*u,axis=2),np.sqrt(2)*np.sum(u*v,axis=2),np.sum(v*v,axis=2)],axis=2)-T['goal']
            s=report(g,T)
            data.append(s+[focal(T,u,v)])
        return np.max(data,axis=0).tolist()
    base_score=validation(w)
    print('INITIAL_TARGET',initial_axis,base_score,flush=True)
    records=[]
    for stage,(shorten,alt) in enumerate(sequence):
        target=np.array([-shorten,alt*seed,0.])
        # Exact enforcement at each iteration and during line search.
        w+=L.T@np.linalg.solve(L@L.T,target-L@w)
        damping=1e-6
        for it in range(32):
            frames=jets(D,*train,w)
            residual=score(D,frames)
            val=objective(D,residual)
            mass=D['area'].ravel()
            # Mild emphasis on high physical residuals after the RMS stages.
            local=np.maximum(np.sum(residual[0]**2,axis=1),np.sum(residual[1]**2,axis=1))
            gain=1. if it<12 else 1+np.minimum(12.,np.sqrt(local/max(val,1e-30)))
            wt=np.sqrt(mass*gain)
            M=np.zeros((len(w),len(w)));rhs=np.zeros(len(w))
            for f,rr,sign in zip(frames,residual,[1.,-1.]):
                l=np.concatenate([jacobian(train[0],f),sign*jacobian(train[1],f)],axis=2)
                AA=(l*wt[:,None,None]).reshape(-1,len(w))
                bb=(rr*wt[:,None]).ravel()
                M+=AA.T@AA;rhs-=AA.T@bb
            diag=np.maximum(1e-5,np.diag(M))
            C=cho_factor(M+np.diag(damping*diag))
            step=cho_solve(C,rhs)
            Cinv=cho_solve(C,L.T)
            step-=Cinv@np.linalg.solve(L@Cinv,L@step)
            measure=lambda res:sum(np.sum(np.sum(rr*rr,axis=1)*mass*gain) for rr in res)
            old=measure(residual)
            for scale in [1.,.5,.25,.125,.0625,.03125]:
                new=w+scale*step
                if measure(score(D,jets(D,*train,new)))<old*(1-1e-10):
                    w=new
                    damping=max(2e-10,damping*.38) if scale>.4 else min(.1,damping*2)
                    break
            else:
                damping=min(.1,damping*8)
                if damping>=.1:break
        assert np.max(abs(L@w-target))<1e-6
        val=validation(w); trainr=score(D,jets(D,*train,w))
        rec=dict(stage=stage,shortening=shorten,amplitude=alt*seed,half_chord=initial_axis-shorten,
                 sampled=val,rms=np.sqrt(objective(D,trainr)),iterations=it+1)
        records.append(rec)
        print('NONLINEAR_WHOLE_B',json.dumps(rec),flush=True)
        np.savez_compressed('B-whole-space-poses.npz',w=w,records=np.array([[r[k] for k in ('shortening','amplitude','half_chord','rms')] for r in records]),base=np.array(base_score),
                            orders=np.array([nrad,nmode]),axes=np.array([initial_axis]))
    Path('B-whole-space-solve.json').write_text(json.dumps(dict(base=base_score,records=records),indent=2))

if __name__=='__main__':
    steps=[(.00002,.0001),(.0002,.0005),(.001,.002),(.004,.008),(.012,.024),(.035,.070),(.08,.13),(.17,.22),(.33,.32)]
    run(int(os.environ['NR']),int(os.environ['M']),float(os.environ['SEED']),steps)
