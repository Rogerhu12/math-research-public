"""Two-sided collocation of the true Gauss-constrained second forms and actual frames."""
import json
import os
from pathlib import Path
import numpy as np
from scipy import sparse as sp
from scipy.interpolate import BarycentricInterpolator
from scipy.signal import resample
from scipy.sparse.linalg import lsmr
from balanced_nonplanar_waist import Model,dot,norm,ds

PH=.785921669176776
TINY=1e-250


def cheb(n,Y):
    k=np.arange(n); y=Y*(1-np.cos(np.pi*k/(n-1)))/2
    w=(-1.)**k;w[[0,-1]]*=.5
    dd=y[:,None]-y[None,:]
    np.fill_diagonal(dd,1)
    D=w[None,:]/w[:,None]/dd
    np.fill_diagonal(D,0);D-=np.diag(D.sum(axis=1))
    return y,D


def freq(n):
    k=np.fft.fftfreq(n,1/n);k[n//2]=0
    return k


def references(model,y,q,phase,beta):
    A,B=model.jets(y,q,phase)
    tensor=[];gamma=None
    for t in (A+B,A-B):
        S,Q=t[1:3]
        e,f,g=dot(S,S),dot(S,Q),dot(Q,Q)
        det=e*g-f*f
        N=np.cross(Q,S)/np.sqrt(det)[...,None]
        l,m,b=[dot(z,N) for z in t[3:]]
        tensor.append((m,b))
        if gamma is None:
            rep=[]
            for z in t[3:]:
                u,v=dot(S,z),dot(Q,z)
                rep.extend([(g*u-f*v)/det,(e*v-f*u)/det])
            gamma=np.stack([*rep,e,f,g,det,l*b-m*m],axis=-1)
    z=(1+beta)/2
    b0,b1=tensor[0][1],tensor[1][1]
    if np.any(b0>=0) or np.any(b1>=0):
        raise ValueError('angular second form of exact reference crosses chart')
    return z*tensor[0][0]+(1-z)*tensor[1][0],z*np.log(-b0)+(1-z)*np.log(-b1),gamma


class Base:
    def __init__(self,model,q,beta):
        self.model,self.q,self.beta=model,q,beta
        self.waist=model.waist(beta,q,PH)
        m,n,G=references(model,np.array([0]),q,PH,beta)
        self.dm=self.waist[:,0]-m[0]
        self.dn=np.log(-self.waist[:,1])-n[0]
    def data(self,y):
        m,s,g=references(self.model,y,self.q,PH,self.beta)
        win=np.exp(-(y/.38)**2)[:,None]
        return m+win*self.dm[None,:],s+win*self.dn[None,:],g


def cutoff(model):
    q=np.arange(192)*2*np.pi/192
    y=np.linspace(0,2.4,401)
    ratios=[]
    for bunch in np.array_split(y,6):
        a,b=model.jets(bunch,q,PH)
        vals=[]
        for F in (a+b,a-b):
            n=np.cross(F[2],F[1])
            vals.append(-dot(n,F[5])/(norm(n)*dot(F[2],F[2])))
        ratios.extend(np.minimum(vals[0],vals[1]).min(axis=1))
    idx=np.where(np.asarray(ratios)<.009)[0]
    ring=2.0 if len(idx)==0 else min(2.,float(y[idx[0]]-.05))
    if ring<.7:raise RuntimeError('no room for the outer elliptic annulus')
    return ring, None if not len(idx) else float(y[idx[0]])


def interp(old,y,nq):
    oy,u,v=old
    def convert(z):
        x=resample(z,nq,axis=1)
        return np.asarray(BarycentricInterpolator(oy,x,axis=0,rng=37)(y))
    return convert(u),convert(v)


def fit(model,beta,Y,ny,nq,old,nit,outer):
    q=np.arange(nq)*2*np.pi/nq
    y,D=cheb(ny,Y)
    Dq=ds(np.eye(nq),freq(nq))
    A=sp.kron(sp.csr_matrix(D),sp.eye(nq),format='csr')
    B=sp.kron(sp.eye(ny),sp.csr_matrix(Dq),format='csr')
    base=Base(model,q,beta)
    m0,logb,gam=base.data(y)
    m0=m0.ravel();logb=logb.ravel()
    f11,f12,f21,f22,f31,f32,e,f,g,det,Kd=gam.reshape(-1,11).T
    sc=np.sqrt(e*g)
    N=ny*nq;ix=np.arange(nq,N)
    u=np.zeros((ny,nq));v=u.copy()
    if old is not None:u,v=interp(old,y,nq)
    u[0]=0;v[0]=0
    u=u.ravel();v=v.ravel()
    ws=np.repeat(np.sqrt(.25+np.sin(np.linspace(0,np.pi,ny))),nq)
    s1=ws/(sc+.12);s2=ws/(g+.12)
    diag=lambda x:sp.diags(x,format='csr')
    AD=A@diag(sc);BD=B@diag(sc)
    def condition(u,v):
        b=-np.exp(np.clip(logb+u,-35,35));m=m0+v*sc
        l=(Kd+m*m)/b
        R1=(A@m-B@l-(f11-f22)*m-f12*b+f21*l)*s1
        R2=(A@b-B@m-(f21-f32)*m-f22*b+f31*l)*s2
        return b,m,l,np.r_[R1,R2]
    def loss(R,u,v):
        return np.mean(R*R)+outer**2*(np.mean(u[-nq:]**2)+np.mean(v[-nq:]**2))/ny
    lam=.025
    history=[]
    for k in range(nit):
        b,m,l,R=condition(u,v)
        al=2*m*sc/b
        blocks=[[(B@diag(l)-diag(f12*b+f21*l)).multiply(s1[:,None]),
                 (AD-B@diag(al)-diag((f11-f22)*sc-f21*al)).multiply(s1[:,None])],
                [(A@diag(b)-diag(f22*b+f31*l)).multiply(s2[:,None]),
                 (-BD-diag((f21-f32)*sc-f31*al)).multiply(s2[:,None])]]
        J=sp.bmat([[a.tocsr()[:,ix] for a in row] for row in blocks],format='csr')
        rhs=-R
        if outer:
            edge=sp.coo_matrix((np.ones(nq),(np.arange(nq),len(ix)-nq+np.arange(nq))),
                               shape=(nq,len(ix))).tocsr()
            J=sp.vstack([J,outer*sp.block_diag((edge,edge))],format='csr')
            rhs=np.r_[rhs,-outer*u[-nq:],-outer*v[-nq:]]
        scale=1/np.maximum(.01,np.sqrt(np.asarray(J.power(2).sum(axis=0)).ravel()))
        JJ=J@diag(scale)
        ans=lsmr(JJ,rhs,damp=lam,atol=1e-8,btol=1e-8,maxiter=250+12*k)
        xv=scale*ans[0]
        du=np.zeros(N);dv=np.zeros(N);du[ix],dv[ix]=np.split(xv,2)
        cost=loss(R,u,v);best=cost;step=0
        for a in [1.,.5,.25,.125,.0625,.03125]:
            uu=u+a*du;vv=v+a*dv
            if np.max(abs(uu))>6 or np.max(abs(vv))>12:continue
            trial=loss(condition(uu,vv)[3],uu,vv)
            if trial<best:best=trial;step=a
        u+=step*du;v+=step*dv
        lam=max(.00005,.62*lam) if step>=.25 else min(.25,2.2*lam)
        history.append([k,float(cost),float(max(abs(R))),step,lam,int(ans[2])])
    B1,M1,L1,R=condition(u,v)
    data=(y,u.reshape(ny,nq),v.reshape(ny,nq))
    return data,history,float(np.max(abs(R)))


def verify(model,beta,Y,sol,Nq,steps):
    q=np.arange(Nq)*2*np.pi/Nq
    base=Base(model,q,beta)
    yy=np.linspace(0,Y,steps*2+1)
    u,v=interp(sol,yy,Nq)
    cache=[]
    for k in range(0,len(yy),64):
        j=slice(k,k+64)
        m,lb,co=base.data(yy[j])
        f11,f12,f21,f22,f31,f32,e,f,g,det,Kd=co.transpose(2,0,1)
        n=-np.exp(np.clip(lb+u[j],-35,35))
        m=m+v[j]*np.sqrt(e*g)
        l=(Kd+m*m)/n
        cache.extend(np.concatenate([co,l[...,None],m[...,None],n[...,None]],axis=-1))
    mm=np.asarray(cache)
    F=base.waist[:,2:].copy()
    fqs=freq(Nq)
    def rhs(z,gs):
        f11,f12,f21,f22,_,_,e,f,g,det,_,l,m,n=gs.T
        U,V,N=(z[:,i:i+3] for i in (3,6,9))
        return np.column_stack([U,f11[:,None]*U+f12[:,None]*V+l[:,None]*N,
                       f21[:,None]*U+f22[:,None]*V+m[:,None]*N,
                       -((g*l-f*m)/det)[:,None]*U-((e*m-f*l)/det)[:,None]*V])
    peaks=np.zeros(3);slices=[]
    for k in range(steps+1):
        Fq=ds(F[:,:3],fqs);U=F[:,3:6];V=F[:,6:9]
        e,f,g,det=mm[2*k,:,6:10].T
        err=np.array([(dot(U,U)-e)/e,(dot(U,Fq)-f)/np.sqrt(e*g),(dot(Fq,Fq)-g)/g])
        peak=np.max(abs(err),axis=1)
        peaks=np.maximum(peaks,peak)
        if k in {0,steps//4,steps//2,3*steps//4,steps}:
            slices.append(dict(y=Y*k/steps,rows=peak.tolist(),gap=float((norm(V-Fq)/np.sqrt(g)).max()),
                       area=float((norm(np.cross(Fq,U))/np.sqrt(det)).min())))
        if k==steps:break
        h=Y/steps
        k1=rhs(F,mm[2*k]);k2=rhs(F+.5*h*k1,mm[2*k+1]);k3=rhs(F+.5*h*k2,mm[2*k+1])
        k4=rhs(F+h*k3,mm[2*k+2]);F+=h*(k1+2*k2+2*k3+k4)/6
    return peaks,slices,np.column_stack([q,F,mm[-1,:,-3:]])


def main():
    tag=os.environ['ELLIPTIC_TRANSFER']
    beta,outer={'middle_free':(0.,0.),'middle_soft':(0.,.065),'quarter_free':(.5,0.),
                 'outer_phase':(.75,.025)}[tag]
    model=Model(.001)
    Y,cross=cutoff(model)
    print('TRANSFER_RANGE',Y,cross,flush=True)
    levels=[];arrays={};old=None
    for k,(ny,nq,nit) in enumerate([(13,28,15),(21,44,20),(29,56,24)]):
        old,hist,r=fit(model,beta,Y,ny,nq,old,nit,outer)
        peaks,slices,edge=verify(model,beta,Y,old,2*nq,max(300,12*ny))
        arrays['y_'+str(k)],arrays['log_'+str(k)],arrays['mixed_'+str(k)]=old
        arrays['edge_'+str(k)]=edge
        row=dict(stage=k,ny=ny,nq=nq,it=nit,beta=beta,outer_penalty=outer,
                 last_Codazzi=r,rows=peaks.tolist(),checkpoints=slices,history=hist)
        levels.append(row)
        print('ELLIPTIC_RETURN',json.dumps({k:v for k,v in row.items() if k!='history'},
                                     allow_nan=False),flush=True)
        np.savez('elliptic_transfer.npz',**arrays)
        Path('elliptic_transfer.json').write_text(json.dumps(dict(Y=Y,first=cross,phase=PH,
                                         levels=levels),allow_nan=False)+'\n')

if __name__=='__main__':main()
