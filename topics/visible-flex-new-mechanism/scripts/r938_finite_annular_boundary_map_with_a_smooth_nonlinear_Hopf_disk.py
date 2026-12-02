#!/usr/bin/env python3
"""Full annular boundary collocation coupled to a smooth nonlinear spherical disk.

The one missing frequency-two seam flux is evaluated as a scalar boundary
map for an entire finite shape. No outer elliptic Cauchy shooting is used.
Every reported field is reconstructed in physical Cartesian coordinates from
its actual closed waist and tested independently. Material controls are shared
among the prescribed nonzero bending amplitudes.
"""
import argparse
import hashlib
import json
from pathlib import Path
import time

import numpy as np
from numpy.polynomial import Polynomial
from scipy.integrate import solve_ivp
from scipy.interpolate import BarycentricInterpolator
from scipy.linalg import solve
import r938_global_fifth_continuation_between_three_actual_cubic_materials as branches

new=branches.new
flat=branches.flat
PI=np.pi


def source(row,v,cone,bend,degree):
    q,w=np.polynomial.legendre.leggauss(24);q=(q+1)/2;w=w/2
    x=(1-np.cos(PI*np.arange(degree+1)/degree))/2
    pol=[Polynomial.fromroots(np.delete(x,j))/np.prod(x[j]-np.delete(x,j)) for j in range(len(x))]
    mass=np.column_stack([p.integ()(x)-p.integ()(0.) for p in pol])
    p=1.; T=0.; pieces=[];ids=[]
    with branches.physical_material(cone,bend):
        for width,angle in branches.fifth.pair.intervals('two',None,np.asarray(row)[None],np.array([v])):
            h=float(width[0])
            if h<0: raise ValueError('negative physical material length')
            if h<=1e-14: continue
            b=np.array([[z[0] for z in angle(i)] for i in x])
            area=np.array([r*np.dot(w,[np.cos(angle(r*i)[0][0]) for i in q]) for r in x])
            pr=p-h*area; ix=np.arange(len(x))+len(pieces)*degree
            pieces.append(dict(width=h,start=T,angle=angle,p=pr,b=b[:,0],n=b[:,1],x=x,ids=ix))
            T+=h;p=pr[-1];ids.append(ix)
    d=float(row[0]);err=p-np.sin(d)
    if abs(err)>2e-10: raise ValueError('independent annular moment mismatch '+str(err))
    return pieces,mass,T,d,err


class Shape:
    def __init__(self,row,v,cone,bend,K,degree,ns,amplitude):
        self.row=np.asarray(row);self.v=v;self.cone=cone;self.bend=bend
        self.pieces,self.mass,self.T,self.d,self.moment=source(row,v,cone,bend,degree)
        self.deg=degree;self.S=ns;self.a=amplitude;self.K=K;self.k=np.arange(2,2*K+1,2)
        self.Z=1+2*K;self.N=degree*len(self.pieces)+1
        self.nm=np.arange(-2*K-2,2*K-1,2);self.R=np.tan(self.d/2)
        self.u=2*PI*np.arange(max(32,8*K+8))/max(32,8*K+8)
        self.az(self.u)
        # Negative polar spin has no holomorphic trace freedom. Nonnegative
        # spin has precisely one, its regular homogeneous monomial zeta^m.
        self.polar=self.disk_matrices(ns,self.u)
        self.total=self.N*self.Z+len(self.nm)*ns

    def az(self,u):
        self.cm=np.cos(np.outer(np.r_[0,self.k],u));self.sm=np.sin(np.outer(self.k,u))

    def split(self,y): return y[:self.N*self.Z].reshape(self.N,self.Z),y[self.N*self.Z:].reshape(len(self.nm),self.S)

    def disk_matrices(self,ns,u,x=None):
        if x is None: x=np.sqrt((1-np.cos(PI*(np.arange(ns)+.5)/ns))/2)
        x=np.asarray(x);z=2*x*x-1;C=np.empty((len(x),ns));dC=C.copy();C[:,0]=1.;dC[:,0]=0.
        if ns>1:C[:,1]=z;dC[:,1]=1.
        for j in range(2,ns):
            C[:,j]=2*z*C[:,j-1]-C[:,j-2]
            dC[:,j]=2*C[:,j-1]+2*z*dC[:,j-1]-dC[:,j-2]
        k=abs(self.nm)[None,:];P=x[:,None]**k;dP=k*x[:,None]**np.maximum(0,k-1)
        A=P[:,:,None]*C[:,None,:]
        D=(dP[:,:,None]*C[:,None,:]+4*(x[:,None]*P)[:,:,None]*dC[:,None,:])/self.R
        return dict(x=x,A=A,D=D,E=np.exp(1j*np.outer(self.nm,u)),u=u)

    def disc(self,coef,mat,physical=False,defect=False):
        x=mat['x'];r=self.R*x;E=mat['E'];u=mat['u']
        qmode=np.einsum('tmj,mj->tm',mat['A'],coef)
        qrmode=np.einsum('tmj,mj->tm',mat['D'],coef)
        q=qmode@E;qr=qrmode@E;qu=(qmode*(1j*self.nm))@E
        la=(2/(1+r*r))[:,None];W=(q.real*q.real+q.imag*q.imag)/la**4
        H=np.sqrt(1+self.a**2*W);dH=self.a*W/(H+1);v=q*np.exp(2j*u)/la**2
        form=(dH-v.real,v.imag,dH+v.real)
        if physical: return form
        hr=self.a*((qr*np.conj(q)).real+4*r[:,None]*abs(q)**2/(1+r[:,None]**2))/(H*la**4)
        hu=self.a*(qu*np.conj(q)).real/(H*la**4)
        rhs=la**2*(hr-1j*hu/r[:,None]);res=[]
        if defect:
            return float(np.max(abs(qr+1j*qu/r[:,None]-rhs*np.exp(-2j*u))))
        for j,m in enumerate(self.nm):
            # q divided by a, so this regular PDE stays meaningful at a=0.
            target=np.mean(rhs*np.exp(-1j*(m+2)*u),axis=1).real
            z=qrmode[:,j]-m*qmode[:,j]/r-target
            denom=x**(abs(m)-1 if m else 1)
            # Avoid amplifying angular roundoff from the largest spin near zero.
            z=self.R*z/np.maximum(denom,1e-5)
            res.extend(z if m<0 else z[1:])
        return np.asarray(res)

    def forms(self,y,p,b,n,ang=False):
        p=np.asarray(p)[:,None];b=np.asarray(b)[:,None];n=np.asarray(n)[:,None]
        lref=np.sin(b)/p
        l=(y[:,:self.K+1]@self.cm)/p
        m=(y[:,self.K+1:]@self.sm)/p**2
        lt=lref+self.a*l
        if np.min(lt)<.015: raise ValueError('positive circumferential chart lost')
        nd=(self.a*m*m-n*l)/lt
        if ang:return l,m,nd
        fc=nd@self.cm.T/len(self.u);fc[:,1:]*=2
        # (p delta-l)'=m_u+h delta-n, (p²m)'=p(delta-n)_u.
        f=-np.cos(b)*fc
        f[:,1:]+=y[:,self.K+1:]*self.k/p**2
        g=-p*fc[:,1:]*self.k
        return np.column_stack((f,g))

    def residual(self,allv,extra=False):
        y,Q=self.split(allv);res=[]
        for seg in self.pieces:
            z=y[seg['ids']];v=self.forms(z,seg['p'],seg['b'],seg['n'])
            res.extend((z[1:]-z[0]-seg['width']*(self.mass[1:]@v)).ravel())
        res.extend(y[0,self.K+1:]);res.extend((y[0,0],y[0,1]-1))
        res.extend(self.disc(Q,self.polar))
        p=np.sin(self.d)
        if not hasattr(self,'endmat'):self.endmat=self.disk_matrices(self.S,self.u,[1.])
        l,m,n=self.disc(Q,self.endmat,True)
        lc=l@self.cm.T/len(self.u);lc[:,1:]*=2;ms=2*m@self.sm.T/len(self.u)
        dl=y[-1,:self.K+1]-p*lc[0];dm=y[-1,self.K+1:]-p*p*ms[0]
        res.extend(dl[1:]);res.extend(dm[1:])
        if extra:return dict(omitted_frequency_two_flux=float(dm[0]),mean_annular_minus_disk=float(dl[0]),
                             retained_residual=float(np.max(abs(np.asarray(res)))))
        return np.asarray(res)

    def seed(self):
        # The exact zero-amplitude equations are affine. The radial BVP
        # fixes the first waist harmonic; all other nonzero modes are zero.
        y=np.zeros((self.N,self.Z));p=np.sin(self.d)
        B=np.empty((2*self.N,2*self.N));R=np.zeros(2*self.N);B.fill(0);R[-2]=1.
        p0=0
        for seg in self.pieces:
            idx=seg['ids']; r=seg['p'];b=seg['b'];n=seg['n'];h=-np.cos(b);sy=np.sin(b)
            for i in range(1,self.deg+1):
                A=np.array([2*p0,2*p0+1]);p0+=1
                B[A,2*idx[i]+np.arange(2)]+=1;B[A,2*idx[0]+np.arange(2)]-=1
                for j,q in enumerate(idx):
                    g=seg['width']*self.mass[i,j]
                    B[A[0],2*q]+=g*h[j]*n[j]/sy[j];B[A[0],2*q+1]-=g*2/r[j]**2
                    B[A[1],2*q]-=g*2*r[j]*n[j]/sy[j]
        B[-2,0]=1;B[-1,1]=1
        first=solve(B,R,assume_a='gen').reshape(-1,2);y[:,1]=first[:,0];y[:,self.K+1]=first[:,1]
        Q=np.zeros((len(self.nm),self.S));Q[np.where(self.nm==0)[0][0],0]=-y[-1,1]/p*(2/(1+self.R**2))**2
        return np.r_[y.ravel(),Q.ravel()]

    def jacobian(self,z):
        y,Q=self.split(z);J=np.zeros((self.total,self.total));dims=np.arange(self.Z);at=0
        U=self.cm.T;W=self.sm.T;den=len(self.u)
        for seg in self.pieces:
            idx=seg['ids'];h=seg['width'];block=[]
            for q,p,b,n in zip(idx,seg['p'],seg['b'],seg['n']):
                L=y[q,:self.K+1]@self.cm/p;M=y[q,self.K+1:]@self.sm/p**2
                l=np.sin(b)/p+self.a*L;N=(self.a*M*M-n*L)/l
                dn=np.column_stack((((-n-self.a*N)/l)[:,None]*U/p,(2*self.a*M/l)[:,None]*W/p**2))
                modes=self.cm@dn/den;modes[1:]*=2
                C=-np.cos(b)*modes;C[1:,self.K+1:]+=np.diag(self.k/p**2)
                block.append(np.vstack((C,-p*self.k[:,None]*modes[1:])))
            for i in range(1,self.deg+1):
                sl=slice(at,at+self.Z);J[at+dims,idx[i]*self.Z+dims]+=1
                J[at+dims,idx[0]*self.Z+dims]-=1
                for j,q in enumerate(idx):
                    J[sl,q*self.Z:(q+1)*self.Z]-=h*self.mass[i,j]*block[j]
                at+=self.Z
        for k in [*range(self.K+1,self.Z),0,1]:J[at,k]=1;at+=1
        def qrows(C):
            l,m,_=self.disc(C,self.endmat,True);p=np.sin(self.d)
            return np.r_[self.disc(C,self.polar),-p*2*l[0]@self.cm[1:].T/den,
                         -p*p*2*m[0]@self.sm[1:].T/den]
        for k in range(Q.size):
            h=2e-6*(1+abs(Q.flat[k]));a=Q.copy();b=Q.copy();a.flat[k]+=h;b.flat[k]-=h
            J[at:,self.N*self.Z+k]=(qrows(a)-qrows(b))/(2*h)
        for j,k in enumerate([*range(1,self.K+1),*range(self.K+2,self.Z)]):
            J[-(2*self.K-1)+j,(self.N-1)*self.Z+k]=1
        return J

    def transplant(self,last,z):
        old,oldq=last.split(z);y,Q=self.split(np.zeros(self.total))
        for seg,prior in zip(self.pieces,last.pieces):
            field=BarycentricInterpolator(prior['x'],old[prior['ids']],axis=0)(seg['x'])
            m=min(self.K,last.K);y[seg['ids'],:m+1]=field[:,:m+1]
            y[seg['ids'],self.K+1:self.K+m+1]=field[:,last.K+1:last.K+m+1]
        for i,k in enumerate(self.nm):
            ix=np.flatnonzero(last.nm==k)
            if len(ix): Q[i,:min(self.S,last.S)]=oldq[ix[0],:min(self.S,last.S)]
        return np.r_[y.ravel(),Q.ravel()]

    def solve(self,prior=None):
        z=self.seed() if prior is None else self.transplant(*prior);history=[]
        for it in range(15):
            f=self.residual(z);err=float(np.max(abs(f)));history.append(err)
            if err<3e-9:break
            J=self.jacobian(z)
            scale=np.maximum(np.linalg.norm(J,axis=0),1e-8)
            dz=solve(J/scale,-f,assume_a='gen')/scale
            alpha=1.;good=False
            for k in range(13):
                try: ft=self.residual(z+alpha*dz);ok=np.linalg.norm(ft)<np.linalg.norm(f)*(1-.002*alpha)
                except ValueError:ok=False
                if ok:good=True;break
                alpha/=2
            if not good:break
            z+=alpha*dz
        last=self.residual(z,True)
        return z,dict(amplitude=self.a,K=self.K,annular_degree=self.deg,disk_radial_terms=self.S,
                      converged=last['retained_residual']<2e-7,newton_history=history,physical_moment_error=self.moment,
                      **last)

    def cartesian(self,z,nu=48):
        u=2*PI*np.arange(nu)/nu;y,Q=self.split(z);k=self.k
        hat=y[0,1:self.K+1]*self.a
        N=8*nu;uf=2*PI*np.arange(N)/N
        theta=uf+(hat/k)@np.sin(np.outer(k,uf));e=np.column_stack((-np.sin(theta),np.cos(theta),0*theta))
        fre=np.fft.fftfreq(N,1/N);fre[0]=1;cf=np.fft.fft(e,axis=0);cf[0]=0
        waist=np.fft.ifft(cf/(1j*fre[:,None]),axis=0).real[::8]
        e=e[::8];T=np.zeros_like(e);T[:,2]=1;normal=np.cross(T,e)
        st=np.r_[1.,.1175,np.stack((waist+T*.1175,e,T,normal)).ravel()]
        cm=np.cos(np.outer(np.r_[0,k],u));sm=np.sin(np.outer(k,u))
        trajectories=[]
        def pack(prime,vel,b,m,n):
            X,e,T,N=vel.reshape(4,nu,3)
            return np.r_[-np.cos(b),np.sin(b),np.stack((T,m[:,None]*N,n[:,None]*N,-m[:,None]*e-n[:,None]*T)).ravel()]*prime
        for seg in self.pieces:
            interp=BarycentricInterpolator(seg['x'],y[seg['ids']],axis=0)
            def rhs(t,s):
                b,n=[float(r[0]) for r in seg['angle'](t)]
                p=s[0];val=interp(t);dl=val[:self.K+1]@cm/p;dm=val[self.K+1:]@sm/p**2
                lref=np.sin(b)/p;lt=lref+self.a*dl;mt=self.a*dm;nt=(lref*n+mt**2)/lt
                return pack(seg['width'],s[2:],b,mt,nt)
            sol=solve_ivp(rhs,(0,1),st,rtol=3e-10,atol=3e-12,method='DOP853',max_step=.09,dense_output=True)
            if not sol.success:raise ValueError(sol.message)
            trajectories.append((seg['start'],seg['width'],sol.sol));st=sol.y[:,-1]
        def disk(t,s):
            r=max(0.,self.d-t*self.d);x=np.tan(r/2)/self.R
            form=self.disc(Q,self.disk_matrices(self.S,u,[x]),True)
            return pack(self.d,s[2:],r,self.a*form[1][0],1+self.a*form[2][0])
        sol=solve_ivp(disk,(0,1),st,rtol=3e-10,atol=3e-12,method='DOP853',max_step=.06,dense_output=True)
        if not sol.success:raise ValueError(sol.message)
        trajectories.append((self.T,self.d,sol.sol));end=self.T+self.d
        ends=np.asarray([b+h for b,h,_ in trajectories])
        def value(t):
            i=min(np.searchsorted(ends,t),len(ends)-1);b,h,f=trajectories[i];res=f((t-b)/h)
            return res[0],res[1],res[2:].reshape(4,nu,3)
        times=np.unique(np.r_[np.linspace(.001,end-.001,42),ends[:-1],end-np.array([.08,.025,.008,.002])])
        vals=[value(t) for t in times];p=np.array([v[0] for v in vals]);zz=np.array([v[1] for v in vals])
        X=np.stack([v[2][0] for v in vals]);frame=np.stack([v[2][2] for v in vals])
        f=np.fft.fftfreq(nu,1/nu)[None,:,None]
        def Du(X,order):return np.fft.ifft((1j*f)**order*np.fft.fft(X,axis=1),axis=1).real
        A=Du(X,1)/p[:,None,None];B=Du(X,2)/p[:,None,None]**2
        dot=lambda x,y:np.einsum('...i,...i->...',x,y); stats=[]
        for h in (1.8e-5,6e-6):
            xp=np.stack([value(t+h)[2][0] for t in times]);xm=np.stack([value(t-h)[2][0] for t in times])
            T=(xp-xm)/(2*h);TT=(xp-2*X+xm)/h**2;U=Du(T,1)/p[:,None,None]
            g0=dot(A,A);g1=dot(A,T);g2=dot(T,T);det=np.maximum(g0*g2-g1*g1,1e-18)
            nor=np.cross(T,A);nar=np.sqrt(dot(nor,nor));nor/=np.maximum(nar,1e-14)[:,:,None]
            l=dot(nor,B);m=dot(nor,U);n=dot(nor,TT);tr=(g2*l-2*g1*m+g0*n)/det
            ga=(l*n-m*m)/det;cur=(abs(tr)+np.sqrt(np.maximum(0.,tr*tr-4*ga)))/2
            stats.append(dict(step=h,true_Gram=[float(np.max(abs(g0-1))),float(np.max(abs(g1))),float(np.max(abs(g2-1)))],
               actual_curvature=float(cur.max()),true_T_frame_error=float(np.max(abs(T-frame))),minimum_area=float(nar.min())))
        pole_value=value(end)[2];polar=pole_value[0]
        px=-pole_value[2]*np.cos(u)[:,None]-pole_value[1]*np.sin(u)[:,None]
        py=-pole_value[2]*np.sin(u)[:,None]+pole_value[1]*np.cos(u)[:,None]
        pole_frames=[float(np.max(np.linalg.norm(v-v.mean(axis=0),axis=1))) for v in (px,py,pole_value[3])]
        def forbidden(v,allowed):
            f=np.fft.fft(v,axis=0)/len(u);freq=np.rint(abs(np.fft.fftfreq(len(u),1/len(u)))).astype(int)
            return float(np.max(abs(f[~np.isin(freq,allowed)])))
        polar_jets=[];interfaces=[]
        for h in (.00012,.00004,.000014):
            p1,p2,p3=[value(end-i*h)[2][0] for i in (1,2,3)]
            dt=(3*polar-4*p1+p2)/(2*h);dd=(2*polar-5*p1+4*p2-p3)/h**2
            polar_jets.append(dict(step=h,forbidden_position_velocity_acceleration=[forbidden(polar,[0]),
                 forbidden(dt,[1]),forbidden(dd,[0,2])],
                 velocity_against_propagated_T=float(np.max(abs(dt-pole_value[2])))))
            jumps=[]
            for ix,t in enumerate(ends[:-1]):
                X0=value(t)[2][0];Z=[value(t+k*h)[2][0] for k in (-3,-2,-1,1,2,3)]
                left=(3*X0-4*Z[2]+Z[1])/(2*h);right=(-3*X0+4*Z[3]-Z[4])/(2*h)
                left2=(2*X0-5*Z[2]+4*Z[1]-Z[0])/h**2
                right2=(2*X0-5*Z[3]+4*Z[4]-Z[5])/h**2
                jumps.append([float(np.max(abs(left-right))),float(np.max(abs(left2-right2)))])
            interfaces.append(dict(step=h,all_one_sided_Xt_Xtt_jumps=jumps,polar_seam_Xt_Xtt=jumps[-1]))
        Qflip=np.array([1.,1.,-1.]);base=p[:,None,None]*np.stack([np.cos(u),np.sin(u),0*u],axis=-1);base[:,:,2]+=zz[:,None]
        P=np.vstack([base.reshape(-1,3),(base*Qflip).reshape(-1,3)]);Y=np.vstack([X.reshape(-1,3),(X*Qflip).reshape(-1,3)])
        P-=P.mean(axis=0);Y-=Y.mean(axis=0);E,sv,Vh=np.linalg.svd(P.T@Y/len(P))
        mat=float(np.sqrt(np.mean(np.sum((P@(E@Vh)-Y)**2,axis=1))))
        # All labels are fixed. For a finite set the half chord-length difference
        # is valid after any rigid alignment; sampled diameter also bounds the image change.
        ii=np.unique(np.linspace(0,len(times)-1,15,dtype=int));jj=np.arange(0,nu,max(1,nu//18))
        P=base[ii][:,jj].reshape(-1,3);Y=X[ii][:,jj].reshape(-1,3);NN=nor[ii][:,jj].reshape(-1,3)
        P=np.vstack((P,P*Qflip));Y=np.vstack((Y,Y*Qflip));NN=np.vstack((NN,NN*Qflip))
        er=np.column_stack((np.cos(u),np.sin(u),0*u));bn=np.cross(np.tile([0.,0.,1.],(nu,1)),e)
        P=np.vstack((P,er));Y=np.vstack((Y,waist));NN=np.vstack((NN,bn))
        best=np.inf;dif=0.;diam=0.
        for j in range(0,len(P),64):
            dx=Y[None]-Y[j:j+64,None];ss=dot(dx,dx);dd=np.sqrt(ss)
            dist=np.linalg.norm(P[None]-P[j:j+64,None],axis=-1)
            dif=max(dif,float(np.max(abs(dd-dist))));diam=max(diam,float(np.max(dd)))
            dn=2*abs(np.einsum('ijk,ik->ij',dx,NN[j:j+64]));mask=(ss>1e-13)&(dn>1e-13)
            if np.any(mask):best=min(best,float(np.min(ss[mask]/dn[mask])))
        return dict(refinement=stats,pole_frame_spreads_Xx_Xy_normal=pole_frames,independent_pole_jets=polar_jets,
                    independent_seam_jets=interfaces,fixed_label_full_O3_rms=mat,marked_chord_half_lower=dif/2,
                    sample_diameter=diam,sampled_normal_chord=best,pole_spread=float(np.max(np.linalg.norm(polar-polar.mean(axis=0),axis=1))),
            waist_coefficients=hat.tolist(),waist_minimum_curvature=float(np.min(1+hat@cm[1:])),waist_diameter=float(np.max(np.linalg.norm(waist[:,None]-waist[None],axis=-1))))

    def offgrid(self,z):
        y,Q=self.split(z);mx=0.;all_modes=0.
        u=2*PI*np.arange(2*len(self.u)+3)/(2*len(self.u)+3)
        cs=np.cos(np.outer(self.k,u));sn=np.sin(np.outer(self.k,u));cc=np.vstack((np.ones(len(u)),cs))
        for seg in self.pieces:
            n=2*self.deg+3; x=(np.arange(n)+.37)/n;interp=BarycentricInterpolator(seg['x'],y[seg['ids']],axis=0)
            p=BarycentricInterpolator(seg['x'],seg['p'])(x)
            ang=np.array([[float(q[0]) for q in seg['angle'](t)] for t in x])
            val=interp(x);der=interp.derivative(x)/seg['width']
            diff=der-self.forms(val,p,ang[:,0],ang[:,1]);mx=max(mx,np.max(abs(diff)))
            l=val[:,:self.K+1]@cc/p[:,None];m=val[:,self.K+1:]@sn/p[:,None]**2
            lu=-(val[:,1:self.K+1]*self.k)@sn/p[:,None];mu=(val[:,self.K+1:]*self.k)@cs/p[:,None]**2
            ref=np.sin(ang[:,0,None])/p[:,None];n=ang[:,1,None];LT=ref+self.a*l
            nd=(self.a*m*m-n*l)/LT;nu=((-n-self.a*nd)*lu+2*self.a*m*mu)/LT
            ru=der[:,:self.K+1]@cc-mu+np.cos(ang[:,0,None])*nd
            rt=der[:,self.K+1:]@sn-p[:,None]*nu
            all_modes=max(all_modes,float(np.max(abs(ru))),float(np.max(abs(rt))))
        xs=np.linspace(.019,1.,3*self.S+11)
        dk=self.disc(Q,self.disk_matrices(self.S,u,xs),defect=True)
        return dict(annular_normalized_all_retained_modes=float(mx),disk_normalized_all_angles=dk,
                    annular_all_angles=float(all_modes),annular_physical=float(abs(self.a)*all_modes),disk_physical=abs(self.a)*dk)


def main():
    ap=argparse.ArgumentParser(description=__doc__)
    ap.add_argument('--global-summary',required=True);ap.add_argument('--expected-global-sha',required=True)
    ap.add_argument('--output',default='r938_full_finite_shape_boundary_map.json')
    ap.add_argument('--state-dir',default='r938_full_shape_collocation_states')
    ap.add_argument('--outer-iterations',type=int,default=3)
    ap.add_argument('--audit-state');ap.add_argument('--audit-state-sha256')
    args=ap.parse_args(); start=time.perf_counter_ns();raw=Path(args.global_summary).read_bytes()
    if hashlib.sha256(raw).hexdigest()!=args.expected_global_sha:raise ValueError('global fifth receipt differs')
    prev=json.loads(raw)
    if prev.get('actual_inputs')!=[branches.RESUME,branches.FIFTH]:raise ValueError('wrong measured lower ancestors')
    if bool(args.audit_state)!=bool(args.audit_state_sha256):raise ValueError('provide both archived shape file and its digest')
    if args.audit_state:
        # Recover the complete spatial audit from fixed collocation coefficients.
        # The physical radial frame is integrated, with zero boundary/Newton solves.
        path=Path(args.audit_state)
        if hashlib.sha256(path.read_bytes()).hexdigest()!=args.audit_state_sha256:raise ValueError('wrong saved full shape coefficients')
        with np.load(path,allow_pickle=False) as ar:
            row=ar['row'].copy();v=float(ar['beta']);c=float(ar['cone']);b=float(ar['recovery'])
            K,D,S=map(int,(ar['K'],ar['degree'],ar['disk_terms']))
            amps=ar['amplitudes'].copy();states=ar['solutions'].copy();widths=ar['widths'].copy();nodes=ar['annular_x'].copy()
        receipt=dict(original_input=args.expected_global_sha,archive=args.audit_state_sha256,shape_solves=0,
                     source_sha256=hashlib.sha256(Path(__file__).read_bytes()).hexdigest(),cases=[])
        for a,z in zip(amps,states):
            m=Shape(row,v,c,b,K,D,S,float(a))
            if not np.array_equal(nodes,m.pieces[0]['x']) or np.max(abs(widths-[x['width'] for x in m.pieces]))>5e-14:
                raise ValueError('archived shape collocation material differs')
            diagnosis=m.residual(z,True);diagnosis.update(a=float(a),offgrid=m.offgrid(z))
            if diagnosis['retained_residual']<2e-7:diagnosis['actual_cartesian']=m.cartesian(z,nu=16+8*K)
            receipt['cases'].append(diagnosis);receipt['elapsed_ns']=time.perf_counter_ns()-start;flat.save(args.output,receipt)
        return
    cand=[v['state'] for v in prev['new_candidates']]
    other=[v for v in prev['baseline'].values() if 'geometry' in v]
    other+=[t['state'] for p in prev['paths'] for t in p['steps']
            if 'state' in t and 'geometry' in t['state'] and t['state'].get('direct_receipt')!=branches.FIFTH]
    def rank(v):
        s=v['quartic_fifth']; gg=v['geometry']
        return (gg['scaled_curvature']>=1 or gg['macro_lower']<=.3,
                abs(v['I5'])/(1+abs(s['lower_state_centre_material']['A2'])))
    selected=min(cand or other,key=rank)
    row=np.array(selected['parameters']);v=selected['beta'];cone=selected['cone'];bend=selected['recovery']
    if not len(cand) and selected.get('direct_receipt')==branches.FIFTH:raise ValueError('expected a different material')
    dest=Path(args.state_dir);dest.mkdir(exist_ok=True,parents=True)
    out=dict(source_sha256=hashlib.sha256(Path(__file__).read_bytes()).hexdigest(),
        actual_global_input=args.expected_global_sha,selected=dict(row=row.tolist(),beta=v,cone=cone,recovery=bend,
               prior_fifth=selected['I5'],lower_curvature=selected['geometry']['curvature_upper']),
        common_material_history=[],fixed=[],no_prior_position_or_shape_fit_repeated=True)
    def save():
        out['elapsed_ns']=time.perf_counter_ns()-start;flat.save(args.output,out)
    save()
    # The two angles and middle bending rate are shared by every nonzero time.
    # Cone is retained from the selected, genuinely different measured material.
    init=np.array([row[1],v,bend]);mu=init.copy();train=(0.,.006,.018);models={}
    def batch(par,amps,K,deg,S,cache=None,geometry=False):
        b,v,rec=map(float,par);q=row.copy();q[1]=b
        if not (.018<v<b-.016 and q[2]+.016<b<1.07 and 1.71<rec<4.54):raise ValueError('outside material control chart')
        prior=None if cache is None else cache.get(float(amps[0]));data={};recap=[]
        for a in amps:
            model=Shape(q,v,cone,rec,K,deg,S,float(a))
            if cache is not None and float(a) in cache:prior=cache[float(a)]
            z,r=model.solve(prior)
            if not r['converged']:
                raise ValueError('retained shape residual at amplitude '+str(a)+' '+str(r['retained_residual']))
            data[float(a)]=(model,z);prior=(model,z);recap.append(r)
        return np.array([s['omitted_frequency_two_flux'] for s in recap]),data,recap
    def record_arrays(group,data):
        if not data:return None
        file=dest/(group+'.npz');z=list(data.values())[0][0]
        np.savez_compressed(file,amplitudes=np.array(list(data)),solutions=np.stack([x[1] for x in data.values()]),
            row=z.row,beta=z.v,cone=z.cone,recovery=z.bend,K=z.K,degree=z.deg,disk_terms=z.S,
            annular_x=z.pieces[0]['x'],widths=[a['width'] for a in z.pieces])
        return dict(name=file.name,sha256=hashlib.sha256(file.read_bytes()).hexdigest())
    for j in range(args.outer_iterations+1):
        try: val,models,detail=batch(mu,train,3,9,4,models)
        except (ValueError,np.linalg.LinAlgError) as err:
            out['coarse_stop']=str(err);save();break
        note=dict(iteration=j,common=mu.tolist(),flux=val.tolist(),calibration=detail,state=record_arrays('shared_'+str(j),models))
        out['common_material_history'].append(note);save()
        if j==args.outer_iterations or np.max(abs(val))<2e-9:break
        cols=[]
        for k,h in enumerate((2e-5,4e-6,.003)):
            step=np.zeros(3);step[k]=h
            try: f1,_,_=batch(mu+step,train,3,9,4,models);cols.append((f1-val)/h)
            except (ValueError,np.linalg.LinAlgError):cols=[];break
        if not cols:break
        A=np.column_stack(cols);scale=np.array([.02,.008,.12])
        u,ss,vt=np.linalg.svd(A*scale,full_matrices=False)
        rel=max(1e-14,ss[0]*1e-10);inc=-scale*(vt.T@((u.T@val)*ss/(ss*ss+rel*rel)))
        inc/=max(1.,np.max(abs(inc/scale)));note.update(singular_values=ss.tolist(),raw_step=inc.tolist());save()
        for rate in (1.,.5,.25,.125,.0625):
            mt=mu+rate*inc
            try: ff,nextmodels,_=batch(mt,train,3,9,4,models)
            except (ValueError,np.linalg.LinAlgError):continue
            if np.linalg.norm(ff)<np.linalg.norm(val):
                mu=mt;models=nextmodels;break
        else:break
    out['frozen_common']=mu.tolist();save()
    amps=(0.,.0005,.0015,.003,.006,.009,.012,.018,.025,.035,.055,.08,.12,.18,.28,.40)
    q=row.copy();q[1]=mu[0]
    with branches.physical_material(cone,mu[2]):
        geo={k:float(v[0]) for k,v in new.geometry(q[None],np.array([mu[1]]),4096).items()}
    geo['curvature_upper']=max(geo['curvature_upper'],mu[2]);out['frozen_geometry']=geo;save()
    for degree,K,S in ((9,3,4),(13,4,5),(17,5,6)):
        level=dict(degree=degree,K=K,disk_terms=S,states=[]);out['fixed'].append(level);save()
        complete={};old=models.copy();prior=None
        for a in amps:
            try:
                model=Shape(q,float(mu[1]),cone,float(mu[2]),K,degree,S,a)
                seed=old.get(a,prior);z,d=model.solve(seed)
                complete[a]=(model,z);prior=(model,z)
                level['states'].append(d);level['state']=record_arrays('fixed_'+str(degree),complete);save()
                d.update(offgrid=model.offgrid(z));save()
                if d['converged']:
                    direct=model.cartesian(z,nu=16+8*K);d['actual_cartesian']=direct
                    d['material_rms_over_Dupper']=direct['fixed_label_full_O3_rms']/geo['D_upper']
                    d['material_best_sample_lower_over_Dupper']=max(direct['fixed_label_full_O3_rms'],direct['marked_chord_half_lower'])/geo['D_upper']
                    d['image_sample_diameter_lower']=max(0.,direct['sample_diameter']-geo['D_upper'])/2
                save()
                print(json.dumps(dict(K=K,a=a,converged=d['converged'],unmatched=d['omitted_frequency_two_flux'],
                    Gram=d.get('actual_cartesian',{}).get('refinement',[{}])[-1].get('true_Gram'))),flush=True)
                if not d['converged']: break
            except (ValueError,np.linalg.LinAlgError,FloatingPointError) as err:
                level['stop']=dict(amplitude=a,reason=str(err));save();break
        models=complete
    out['status']='completed same-material finite shape boundary map';save()


if __name__=='__main__':
    main()
