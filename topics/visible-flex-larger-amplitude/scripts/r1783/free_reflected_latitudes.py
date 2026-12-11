"""A reflected arclength hemisphere with a fully free material waist and polar continuation."""
import json
import os
from pathlib import Path
import numpy as np
from scipy import sparse
from scipy.integrate import solve_ivp
from scipy.interpolate import CubicSpline, PchipInterpolator
from scipy.spatial.transform import Rotation
from broken_mirror_chords import cardinal
from balanced_nonplanar_waist import Model,dot,norm
import join_real_polar_artifact as old
import latitude_pose_arclength as ar

TAU=2*np.pi
PH=ar.PH


def spectrum(a,q,order=0):
    n=len(a);k=np.fft.fftfreq(n,1/n)
    vals=np.fft.fft(a.reshape(n,-1),axis=0)/n
    out=(np.exp(1j*np.outer(q,k))*(1j*k)**order)@vals
    return out.real.reshape((len(q),)+a.shape[1:])


def averaged_clock(v,vy,qnew):
    n=len(v);q0=np.arange(n)*TAU/n
    H=v.mean();Hy=vy.mean()
    correction=ar.derivative(v/H,order=-1)
    rate=ar.derivative(vy/H-v*Hy/H**2,order=-1)
    knots=q0+correction;anchor=knots[0]
    assert np.min(np.diff(np.r_[knots,TAU+anchor]))>0
    ss=(qnew-anchor)%TAU+anchor
    u=PchipInterpolator(np.r_[knots,TAU+anchor],np.r_[q0,TAU])(ss)
    for _ in range(3):
        p=spectrum(correction,u);speed=1+spectrum(correction,u,1)
        u-=(u+p-ss)/speed
    return H,Hy,u,rate,correction


def actual_seed(y,q,t,spin,M,cap,RR,aa):
    def raw(z,q):
        x,b=M.jets(z,q,PH); _,v=M.jets(z,q,PH+np.pi/4)
        return x+np.cos(np.pi*t)*b-spin*np.sin(np.pi*t)*v
    parent=raw([2],q)[[0,1,3],0]
    C=old.sample(cap,q)@RR.T;C[0]+=aa
    D=C-parent
    h=old.pol(y,1,0);hd=old.pol(y,1,1)
    w=raw(y,q)
    p=w[0]+np.einsum('jy,jqc->yqc',h,D)
    u=w[1]+np.einsum('jy,jqc->yqc',hd,D)
    v=w[2]+np.einsum('jy,jqc->yqc',h,ar.derivative(D,axis=1))
    return p,u,v


def records(y,n,material_n,t,spin,M,cap,RR,aa):
    q=np.arange(material_n)*TAU/material_n;s=np.arange(n)*TAU/n
    pos=actual_seed(y,q,t,spin,M,cap,RR,aa)
    x,yy=M.jets(y,q,PH);X=x+yy
    E=dot(X[1],X[1]);F=dot(X[1],X[2]);G=dot(X[2],X[2])
    data=[]
    for i in range(len(y)):
        p,u,V=(a[i] for a in pos)
        v0=norm(V);T=V/v0[:,None]
        Vq=ar.derivative(V);Vy=ar.derivative(u)
        v0y=dot(T,Vy)
        h0,_,qq,sy,_=averaged_clock(v0,v0y,s)
        qy=-h0*sy/v0
        z=Vy+Vq*qy[:,None]
        Ty=(z-T*dot(T,z)[:,None])/v0[:,None]
        zz=spectrum(np.column_stack([T,Ty,p,u+V*qy[:,None]]),qq)
        center=zz[:,6:9].mean(axis=0);cy=zz[:,9:12].mean(axis=0)
        v=np.sqrt(G[i]);vy=dot(X[2,i],X[4,i])/v
        h,hy,qs,gy,corr=averaged_clock(v,vy,s)
        tang=F[i]/v
        ref=spectrum(np.stack([tang-h*gy,E[i]-tang**2,E[i],gy,v,tang],axis=-1),qs)
        data.append(dict(T=zz[:,:3],Ty=zz[:,3:6],v=h,vy=hy,center=center,cy=cy,
                         ref=ref,sq=s+spectrum(corr,s)))
    return data


def reflected_basis(y,nr,m):
    u=y/2;bidx=min(int(np.floor(u*nr)),nr-1)
    b,db=cardinal(np.array([u*nr-bidx]));b=b[0];db=db[0]*nr/2
    k=6*m
    modes=np.repeat(np.arange(1,m+1),6)
    parity=np.r_[np.where(modes%2,1,-1),[-1,-1,-1,1,1,1,1]]
    # Odd angular directions have even radial coefficients, and conversely.
    deg=np.full(len(parity),3);deg[k:k+6]=2
    z=(1-u*u)**deg
    zy=-u*deg*(1-u*u)**(deg-1)
    ix=bidx+np.arange(-1,3)
    signs=np.ones((4,len(parity)))
    signs[ix<0]=parity
    signs[np.ix_(ix==0,parity<0)]=0.
    return abs(ix),(b[:,None]*z)*signs,(db[:,None]*z+b[:,None]*zy)*signs


class Hemisphere(ar.Problem):
    def __init__(self,data,y,nr,m):
        super().__init__(data,y,nr,m)
        self.rad=[reflected_basis(u,nr,m) for u in y]
    def eval(self,C,jac=False):
        rr=[];geom=[];mat=[];cols=[];n=self.nq
        for d,(ii,B,D) in zip(self.data,self.rad):
            c=C[ii]
            z=ar.row(d,self.H,(B*c).sum(0),(D*c).sum(0),jac)
            rr.append(z[0]);geom.append(z[1])
            if jac:
                a,ap=z[2]
                loc=(a[:,:,None,:]*B+ap[:,:,None,:]*D).reshape(2*n,4*self.K)
                mat.append(loc.ravel())
                cols.append(np.tile((ii[:,None]*self.K+np.arange(self.K)).ravel(),2*n))
        R=np.concatenate(rr)
        if not jac:return R,geom
        ind=np.arange(len(R)+1,dtype=int)*4*self.K
        J=sparse.csr_matrix((np.concatenate(mat),np.concatenate(cols),ind),shape=(len(R),C.size))
        J.sum_duplicates()
        return R,geom,J


def world(prob,C,M):
    y=prob.y;n=prob.nq;q=np.arange(n)*TAU/n
    _,g=prob.eval(C)
    W=CubicSpline(y,[z[1] for z in g],axis=0)
    B=CubicSpline(y,[z[2] for z in g],axis=0)
    def ode(s,x):
        R=x[:9].reshape(3,3);w=W(s);b=B(s)
        return np.r_[np.cross(R,w[None,:]).ravel(),R@b]
    # Each row of R has derivative row cross w for R'=R[w]_cross.
    ic=np.r_[np.eye(3).ravel(),np.zeros(3)]
    sol=solve_ivp(ode,(0.,2.),ic,t_eval=y,rtol=3e-11,atol=4e-13,method='DOP853')
    assert sol.success
    poses=sol.y.T;P=[]
    for i,(curve,_,_,clock,_,_,_) in enumerate(g):
        pp=spectrum(curve,prob.data[i]['sq']+clock)
        P.append(pp@poses[i,:9].reshape(3,3).T+poses[i,9:])
    P=np.asarray(P)
    seam=float(norm(P[0]+np.roll(P[0],n//2,axis=0)).max())
    signed=np.r_[-y[:0:-1],y]
    full=np.concatenate([-np.roll(P[:0:-1],n//2,axis=1),P])
    mer=CubicSpline(signed,full,axis=0)
    U=mer(y,1);UU=mer(y,2);V=ar.derivative(P,axis=1)
    UV=ar.derivative(U,axis=1);VV=ar.derivative(V,axis=1)
    x,z=M.jets(y,q,PH);X=x+z
    E,F,G=dot(X[1],X[1]),dot(X[1],X[2]),dot(X[2],X[2])
    e,f,g2=dot(U,U),dot(U,V),dot(V,V)
    rows=np.array([(e-E)/E,(f-F)/np.sqrt(E*G),g2/G-1])
    cr=np.cross(V,U);area=norm(cr);N=cr/area[:,:,None]
    l,m,b=dot(UU,N),dot(UV,N),dot(VV,N);detg=area*area
    H=(l*g2-2*m*f+b*e)/(2*detg);K=(l*b-m*m)/detg
    Cmax=np.max(abs(H)+np.sqrt(np.maximum(H*H-K,0.)))
    witness=norm(P[0,0]-P[0,n//2])
    peaks=np.unravel_index(np.argmax(abs(rows)),rows.shape)
    out=dict(world=np.max(abs(rows),axis=(1,2)).tolist(),worst_at=[int(peaks[0]),float(y[peaks[1]]),float(q[peaks[2]])],
             waist=np.max(abs(rows[:,0]),axis=1).tolist(),outer=np.max(abs(rows[:,-1]),axis=1).tolist(),
             algebraic=np.max(abs(np.stack([a[4] for a in g])),axis=(0,2)).tolist(),
             area=float(np.min(area/np.sqrt(E*G-F*F))),curv=float(Cmax),opposite_distance=float(witness),
             center_position=seam,center_py=float(norm(U[0]-np.roll(U[0],n//2,axis=0)).max()),
             center_pyy=float(norm(UU[0]+np.roll(UU[0],n//2,axis=0)).max()),
             proper=float(np.max(abs(np.linalg.det(poses[:,:9].reshape(-1,3,3))-1))))
    return out,P


def main():
    M=Model(.001);tag=os.environ['FREE_HALF']
    rev,spin={'linear_forward':(False,0.),'linear_reverse':(True,0.),
              'rotated_forward':(False,1.),'rotated_reverse':(True,1.)}[tag]
    capfile=ar.checked('WORLD_CAP','world-tilted-disk.npz',
                       'e1936364fef869a0ed52d713ff0c8ef7510d3520f6bf4e5828d51e4988c983ee')
    times=[7,6,5,4] if rev else [1,2,3,4]
    nr=11;m=6;C=np.zeros((nr+2,6*m+7));logs=[];saved={}
    for frame in times:
        t=frame/8
        cap=capfile['seams'][[0,8,4,2,6,1,3,5,7].index(frame),[0,1,3]]
        RR,aa=old.start_pose(M,cap,t,spin)
        for lev,(ny,nq,nit) in enumerate([(25,48,12),(41,80,19)]):
            y=np.linspace(0.,2.,ny);data=records(y,nq,320,t,spin,M,cap,RR,aa)
            fit=Hemisphere(data,y,nr,m);C,hist=fit.fit(C,nit)
            fine_y=np.linspace(0.,2.,2*ny-1)
            fine=Hemisphere(records(fine_y,2*nq,480,t,spin,M,cap,RR,aa),fine_y,nr,m)
            out,P=world(fine,C,M)
            out.update(frame=frame,level=lev,spin=spin,direction='reverse' if rev else 'forward')
            print('FREE_HALF_RETURN',json.dumps(out,allow_nan=False),flush=True)
            out['history']=hist;logs.append(out)
            saved['C%d_%d'%(frame,lev)]=C.copy()
            saved['waist%d_%d'%(frame,lev)]=P[0]
            saved['rim%d_%d'%(frame,lev)]=P[-1]
            np.savez_compressed('free_half.npz',**saved)
            Path('free_half.json').write_text(json.dumps(logs,allow_nan=False)+'\n')
if __name__=='__main__':main()
