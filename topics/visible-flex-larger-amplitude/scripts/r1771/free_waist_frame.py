"""Free material waist frames with half-period Euclidean holonomy and a fixed chord."""
import json
import os
from pathlib import Path
import numpy as np
from scipy import sparse as sp
from scipy.sparse.linalg import lsmr
from scipy.spatial.transform import Rotation
from balanced_nonplanar_waist import Model,dot,norm,ds
from balanced_elliptic_transfer import cheb,freq,interp

PH=.785921669176776
Q0=-PH


def baseline(model,y,q,beta):
    X,Y=model.jets(y,q,PH)
    forms=[]
    for i,P in enumerate((X+Y,X-Y)):
        S,Q=P[1:3];e,f,g=dot(S,S),dot(S,Q),dot(Q,Q)
        det=e*g-f*f
        N=np.cross(Q,S)/np.sqrt(det)[...,None]
        Z=np.asarray([dot(z,N) for z in P[3:]])
        forms.append(Z)
        if i==0:
            c=[]
            for z in P[3:]:
                u,v=dot(S,z),dot(Q,z)
                c.extend([(g*u-f*v)/det,(e*v-f*u)/det])
            c=np.stack([*c,e,f,g,det,Z[0]*Z[2]-Z[1]**2],axis=-1)
    z=(1+beta)/2
    l,m,n=z*forms[0]+(1-z)*forms[1]
    dl,dm,dn=forms[0]-forms[1]
    force=z*(1-z)*(dl*dn-dm*dm)
    assert np.max(n)<0
    return l,m,n,force,c


def trigmat(n,x):
    k=np.fft.fftfreq(n,1/n)
    a=np.exp(1j*np.outer(x,k))
    return (a@np.fft.fft(np.eye(n),axis=0)/n).real


def hat(w):
    a=np.zeros((len(w),3,3))
    a[:,1,0]=w[:,2];a[:,2,0]=-w[:,1];a[:,2,1]=w[:,0]
    return a-a.transpose(0,2,1)


class Waist:
    def __init__(self,model,beta,nq,target,sub=4):
        self.n=nq;self.target=target
        M=nq//2*sub
        h=np.pi/M
        self.sub=sub
        x=h*(np.arange(M)[:,None]+np.array([.5-1/np.sqrt(12),.5+1/np.sqrt(12)]))
        self.T=trigmat(nq,x.ravel())
        l,m,b,k,c=baseline(model,[0],Q0+x.ravel(),beta)
        self.m,self.b=m.ravel(),b.ravel()
        self.vel=np.sqrt(c[0,:,8]);self.Sc=np.sqrt(c[0,:,6]*c[0,:,8])
        self.f=c[0,:,7];self.perp=np.sqrt(c[0,:,9])/self.vel
        self.con=c[0,:,4]*self.perp/self.vel
        self.h=h
        q=Q0+np.arange(nq)*2*np.pi/nq
        _,_,_,_,d=baseline(model,[0],q,beta)
        self.coeff=d[0]
    def transport(self,uu,vv,trace=False):
        # One or many simultaneous coefficient states, including Jacobian probes.
        uu=np.atleast_2d(uu);vv=np.atleast_2d(vv)
        b=self.b*np.exp(np.clip(uu@self.T.T,-30,30))
        m=self.m+(vv@self.T.T)*self.Sc
        vel=self.vel
        w=np.stack([(m-self.f/(vel*vel)*b)/self.perp,-b/vel,
                    np.broadcast_to(self.con,b.shape)],axis=-1).reshape(len(b),-1,2,3)
        speed=vel.reshape(-1,2)
        a=np.zeros((len(speed),2,3));a[:,:,0]=speed
        h=self.h
        om=h*(w[:,:,0]+w[:,:,1])/2+h*h/np.sqrt(48)*np.cross(w[:,:,0],w[:,:,1])
        tr=h*(a[:,0]+a[:,1])[None]/2+h*h/np.sqrt(48)*(
                     np.cross(w[:,:,0],a[:,1])-np.cross(w[:,:,1],a[:,0]))
        R=np.broadcast_to(np.eye(3),(len(b),3,3)).copy()
        P=np.zeros((len(b),3));route=[]
        for i in range(w.shape[1]):
            if trace and i%self.sub==0:route.append((P[0].copy(),R[0].copy()))
            O=om[:,i];v=tr[:,i];ang=norm(O)
            J=hat(O);J2=J@J
            a1=np.sinc(ang/np.pi);a2=.5*np.sinc(ang/(2*np.pi))**2
            a3=np.where(ang>1e-4,(1-a1)/np.maximum(1e-200,ang*ang),1/6-ang*ang/120)
            diff=v+a2[:,None]*np.cross(O,v)+a3[:,None]*np.cross(O,np.cross(O,v))
            P+=np.einsum('bij,bj->bi',R,diff)
            R=R@(np.eye(3)+a1[:,None,None]*J+a2[:,None,None]*J2)
        gap=Rotation.from_matrix(R*np.array([-1.,1.,-1.])[None,None,:]).as_rotvec()
        vals=np.column_stack([gap,norm(P)-self.target])
        if not trace:return vals
        F=np.asarray([z[0] for z in route])-P[0]/2
        M=np.asarray([z[1] for z in route])
        t,d,n=M[:,:,0],M[:,:,1],M[:,:,2]
        t=np.vstack([t,-t]);d=np.vstack([d,d]);n=np.vstack([n,-n]);F=np.vstack([F,-F])
        g=self.coeff[:,8];f=self.coeff[:,7];w0=np.sqrt(self.coeff[:,9]/g)
        U=f[:,None]/np.sqrt(g)[:,None]*t+w0[:,None]*d
        V=np.sqrt(g)[:,None]*t
        return vals[0],np.column_stack([F,U,V,n])
    def pose_jac(self,u,v):
        n=len(u);nh=n//2
        pos=np.concatenate([np.eye(nh),np.eye(nh)],axis=1)
        neg=np.concatenate([np.eye(nh),-np.eye(nh)],axis=1)
        du=np.vstack([np.zeros((1,n)),pos,np.zeros_like(pos)])
        dv=np.vstack([np.zeros((1,n)),np.zeros_like(neg),neg])
        ep=2e-6
        z=self.transport(u+ep*du,v+ep*dv)
        return z[0],(z[1:]-z[0]).T/ep


def projection(ny,nq,odd):
    n=nq//2
    hh=sp.vstack([sp.eye(n),(-1 if odd else 1)*sp.eye(n)],format='csr')
    return sp.block_diag((hh,sp.eye((ny-1)*nq)),format='csr')


def retract(pose,u,v):
    n=pose.n;h=n//2
    for _ in range(5):
        b,J=pose.pose_jac(u[:n],v[:n])
        if max(abs(b))<1e-8:break
        dx=np.linalg.lstsq(J,-b,rcond=2e-7)[0]
        if np.max(abs(dx))>.35:dx*=.35/np.max(abs(dx))
        u[:n]+=np.r_[dx[:h],dx[:h]]
        v[:n]+=np.r_[dx[h:],-dx[h:]]
    return pose.transport(u[:n],v[:n])[0]


def target(model,beta):
    q=Q0+np.array([0,np.pi])
    X,Y=model.jets([0],q,PH)
    values=[norm(F[0,0,1]-F[0,0,0]) for F in (X+Y,X-Y)]
    return (1+beta)/2*values[0]+(1-beta)/2*values[1]


def fit(model,beta,ny,nq,Y,old,nit,relax):
    y,D=cheb(ny,Y);q=Q0+np.arange(nq)*2*np.pi/nq
    l0,m0,n0,force,gam=baseline(model,y,q,beta)
    l0,m0,n0,force=[z.ravel() for z in (l0,m0,n0,force)]
    f11,f12,f21,f22,f31,f32,e,f,g,det,kd=gam.reshape(-1,11).T
    sc=np.sqrt(e*g);N=len(e);h=nq//2
    w=Waist(model,beta,nq,target(model,beta))
    if old is None:
        U=np.zeros((ny,nq));V=U.copy()
        known=model.waist(beta,q%(2*np.pi),PH)
        o=known[:,1]
        init=np.log(o/n0[:nq]);init=(init+np.roll(init,h))/2
        U+=np.exp(-(y/.38)**2)[:,None]*init
    else:U,V=interp(old,y,nq)
    u=U.ravel().copy();v=V.ravel().copy()
    u[:nq]=(u[:nq]+np.roll(u[:nq],h))/2
    v[:nq]=(v[:nq]-np.roll(v[:nq],h))/2
    retract(w,u,v)
    A=sp.kron(sp.csr_matrix(D),sp.eye(nq),format='csr')
    B=sp.kron(sp.eye(ny),sp.csr_matrix(ds(np.eye(nq),freq(nq))),format='csr')
    P0=projection(ny,nq,False);P1=projection(ny,nq,True)
    PP=sp.block_diag((P0,P1),format='csr')
    ids=np.r_[np.arange(h),P0.shape[1]+np.arange(h)]
    diag=sp.diags
    AD=A@diag(sc);BD=B@diag(sc)
    weights=np.repeat(np.sqrt(.25+np.sin(np.linspace(0,np.pi,ny))),nq)
    w1=weights/(sc+.1);w2=weights/(g+.1)
    def residual(u,v):
        dn=n0*np.expm1(np.clip(u,-12,12));dm=v*sc
        n=n0+dn;m=m0+dm
        dl=(force+2*m0*dm+dm*dm-l0*dn)/n
        l=l0+dl
        a=w1*(A@dm-B@dl-(f11-f22)*dm-f12*dn+f21*dl)
        b=w2*(A@dn-B@dm-(f21-f32)*dm-f22*dn+f31*dl)
        return n,m,l,np.r_[a,b]
    lam=.018;history=[]
    for k in range(nit):
        n,m,l,R=residual(u,v)
        pose,Jp=w.pose_jac(u[:nq],v[:nq])
        # Enforce pose in the linear step, then project each trial back onto it.
        pinv=np.linalg.pinv(Jp,rcond=1e-7);jump=np.zeros(PP.shape[1]);jump[ids]=-pinv@pose
        red=sp.eye(PP.shape[1],format='lil')
        red[np.ix_(ids,ids)]=np.eye(nq)-pinv@Jp
        red=red.tocsr()
        al=2*m*sc/n
        jj=[[(B@diag(l)-diag(f12*n+f21*l)).multiply(w1[:,None]),
             (AD-B@diag(al)-diag((f11-f22)*sc-f21*al)).multiply(w1[:,None])],
            [(A@diag(n)-diag(f22*n+f31*l)).multiply(w2[:,None]),
             (-BD-diag((f21-f32)*sc-f31*al)).multiply(w2[:,None])]]
        J=sp.bmat(jj,format='csr')@PP
        rhs=-R-J@jump
        J=J@red
        scale=1/np.maximum(.02,np.sqrt(np.asarray(J.power(2).sum(axis=0)).ravel()))
        sol=lsmr(J@diag(scale),rhs,damp=lam,atol=2e-8,btol=2e-8,maxiter=300+8*k)
        du,dv=np.split(PP@(red@(scale*sol[0])+jump),2)
        normstep=max(np.max(abs(du)),np.max(abs(dv)),1.)
        if normstep>relax:du*=relax/normstep;dv*=relax/normstep
        best=np.mean(R*R)+np.sum(pose*pose);take=0.;save=(u,v)
        for step in (1.,.5,.25,.125,.0625):
            uu=u+step*du;vv=v+step*dv
            if np.max(abs(uu))>7 or np.max(abs(vv))>10:continue
            pp=retract(w,uu,vv)
            val=np.mean(residual(uu,vv)[3]**2)+np.sum(pp*pp)
            if val<best:best=val;take=step;save=(uu,vv)
        u,v=save
        lam=max(5e-5,lam*.66) if take>=.25 else min(.25,lam*2.4)
        history.append([k,float(best),float(max(abs(R))),float(max(abs(pose))),take])
    return (y,u.reshape(ny,nq),v.reshape(ny,nq)),history


def check(model,beta,sol,nq,Y):
    q=Q0+np.arange(nq)*2*np.pi/nq
    intervals=300
    y=np.linspace(0,Y,2*intervals+1)
    uu,vv=interp(sol,y,nq)
    waist=Waist(model,beta,nq,target(model,beta),sub=6)
    pose,state=waist.transport(uu[0],vv[0],trace=True)
    cache=[]
    for i in range(0,len(y),64):
        ix=slice(i,i+64)
        l0,m0,n0,force,gam=baseline(model,y[ix],q,beta)
        dn=n0*np.expm1(np.clip(uu[ix],-12,12));dm=vv[ix]*np.sqrt(gam[:,:,6]*gam[:,:,8])
        n=n0+dn;m=m0+dm
        l=l0+(force+2*m0*dm+dm*dm-l0*dn)/n
        cache.extend(np.concatenate([gam,l[...,None],m[...,None],n[...,None]],axis=-1))
    cache=np.asarray(cache);kk=freq(nq)
    def rhs(z,g):
        a,b,c,d,_,_,E,F,G,det,_,l,m,n=g.T
        U,V,N=(z[:,i:i+3] for i in (3,6,9))
        return np.column_stack([U,a[:,None]*U+b[:,None]*V+l[:,None]*N,
                    c[:,None]*U+d[:,None]*V+m[:,None]*N,
                    -((G*l-F*m)/det)[:,None]*U-((E*m-F*l)/det)[:,None]*V])
    peaks=np.zeros(3);checks=[]
    for i in range(intervals+1):
        D=ds(state[:,:3],kk);U=state[:,3:6];V=state[:,6:9]
        E,F,G,det=cache[2*i,:,6:10].T
        err=np.array([(dot(U,U)-E)/E,(dot(U,D)-F)/np.sqrt(E*G),(dot(D,D)-G)/G])
        pp=np.max(abs(err),axis=1);peaks=np.maximum(peaks,pp)
        if i%75==0:
            checks.append(dict(y=Y*i/intervals,rows=pp.tolist(),gap=float((norm(V-D)/np.sqrt(G)).max()),
                               area=float((norm(np.cross(D,U))/np.sqrt(det)).min())))
        if i==intervals:break
        h=Y/intervals
        k1=rhs(state,cache[2*i]);k2=rhs(state+h*k1/2,cache[2*i+1])
        k3=rhs(state+h*k2/2,cache[2*i+1]);k4=rhs(state+h*k3,cache[2*i+2])
        state+=h*(k1+2*k2+2*k3+k4)/6
    return pose,peaks,checks,np.column_stack([q,state,cache[-1,:,-3:]])


def main():
    tag=os.environ['FREE_WAIST']
    beta,relax={'middle':(0.,1.3),'middle_long':(0.,3.),'quarter':(.5,1.3),
                'three_quarter':(.75,1.3)}[tag]
    M=Model(.001);Y=2.;old=None
    rows=[];arrays={}
    for k,(ny,nq,nit) in enumerate([(13,24,14),(19,36,19),(25,48,23)]):
        old,hist=fit(M,beta,ny,nq,Y,old,nit,relax)
        pose,peaks,snaps,edge=check(M,beta,old,2*nq,Y)
        row=dict(stage=k,beta=beta,relax=relax,chord=target(M,beta),pose=pose.tolist(),
                 rows=peaks.tolist(),trace=snaps,history=hist)
        print('FREE_RETURN',json.dumps({k:v for k,v in row.items() if k!='history'},allow_nan=False),flush=True)
        rows.append(row)
        arrays['y'+str(k)],arrays['u'+str(k)],arrays['v'+str(k)]=old
        arrays['edge'+str(k)]=edge
        np.savez('free_waist.npz',**arrays)
        Path('free_waist.json').write_text(json.dumps(rows,allow_nan=False)+'\n')
if __name__=='__main__':main()
