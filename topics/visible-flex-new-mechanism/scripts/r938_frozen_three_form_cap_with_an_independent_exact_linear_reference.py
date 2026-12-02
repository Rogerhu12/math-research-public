#!/usr/bin/env python3
"""Restore the actual finite cap and solve all three shape components on its fixed metric.

Annular unknowns are the deviations from an independently integrated true
linear waist field. The nonlinear Gauss equation is polynomial even where the
circumferential curvature vanishes. No bending time changes the material.
"""
import argparse
import hashlib
import json
from pathlib import Path
import time
import warnings

import numpy as np
from numpy.polynomial import chebyshev as cp
from scipy.integrate import solve_ivp
from scipy.interpolate import BarycentricInterpolator
from scipy.sparse import coo_matrix, diags
from scipy.sparse.linalg import MatrixRankWarning,lsmr,spsolve
import r938_finite_annular_boundary_map_with_a_smooth_nonlinear_Hopf_disk as archived

PI=np.pi
ACTUAL='ca400d9a96923b8241063427eeddc7e2538413533d6607fde4aab27ccb9056e3'
STATE='35aae8c13737c41d05497f862566a46afa0fe5fa99ec4b69d3c9d2320b513a3f'
GLOBAL_FIFTH_INPUT='0c8d31402089d39816ee2c2e789b2c9fbdfd89f926758b2884c1504009d76f31'
MEASURED_R5=-73595323473.21118


def scalar(q):return float(np.asarray(q).reshape(-1)[0])


class Reference:
    def __init__(self,g):
        self.g=g;self.blocks=[];self.d=float(g['row'][0])
        data=np.array([1.,1.,0.]);length=0.
        with archived.branches.physical_material(g['cone'],g['recovery']):
            old=list(archived.branches.fifth.pair.intervals('two',None,np.array(g['row'])[None],np.array([g['beta']])))
        for h,ang in old:
            h=scalar(h)
            if not h:continue
            def rhs(x,y,h=h,ang=ang):
                p,A,F=y;b,n=ang(x);b=scalar(b);n=scalar(n);sy=np.sin(b)
                return h*np.array([-np.cos(b),sy*F/p**2,4*p*n*A/sy**2])
            iv=solve_ivp(rhs,(0.,1.),data,rtol=4e-13,atol=3e-15,method='DOP853',max_step=.035,dense_output=True)
            if not iv.success:raise ValueError(iv.message)
            data=iv.y[:,-1]
            def live(x,ang=ang,sol=iv.sol):
                p,A,F=sol(x);b,n=ang(x);b=scalar(b);n=scalar(n);sy=np.sin(b)
                l=A/(p*sy);m=F/(2*p*p)
                return np.array([p,b,n,l,m,-n*l*p/sy])
            self.blocks.append((length,h,live));length+=h
        self.T=length;self.A=data[1]
        self.audit=dict(end_radius_error=float(data[0]-np.sin(self.d)),
                        true_first_Robin=float(data[2]+2*data[1]),true_first_A=float(data[1]))
        tests=[]
        for step in (2e-5,6e-6):
            high=np.zeros(3);relative=0.
            for _,h,live in self.blocks:
                for x in np.linspace(.011,.989,33):
                    p,b,n,l,m,nn=live(x)
                    def values(t):
                        pp,bb,rr,ll,mm,nn=live(t)
                        return np.array([pp,pp*ll,pp**2*mm])
                    fd=(values(x+step)-values(x-step))/(2*h*step)
                    expected=np.array([-np.cos(b),2*m-np.cos(b)*nn,-2*p*nn])
                    high=np.maximum(high,abs(fd-expected));relative=max(relative,np.max(abs(fd-expected)/(1+abs(expected))))
            tests.append(dict(local_step=step,max_components=high.tolist(),max_relative=float(relative)))
        self.audit['independent_first_shape_trace_derivative']=tests
        self.spatial_cache={}



    def first_spatial(self,u):
        nu=len(u)
        if nu in self.spatial_cache:return self.spatial_cache[nu]
        er=np.column_stack((np.cos(u),np.sin(u),0*u));e0=np.column_stack((-np.sin(u),np.cos(u),0*u))
        ez=np.zeros_like(er);ez[:,2]=1.;ss=np.sin(2*u);cc=np.cos(2*u)
        de=-er*ss[:,None]/2;f=np.fft.fftfreq(nu,1/nu);ino=f.copy();ino[0]=1
        shift=np.fft.fft(de,axis=0)/(1j*ino[:,None]);shift[0]=0.
        dX=np.fft.ifft(shift,axis=0).real;w=np.stack((dX,de,0*er,np.cross(ez,de))).ravel()
        parts=[]
        def advance(start,h,geo):
            nonlocal w
            def rhs(t,w):
                p,b,n,l,m,nn=geo(t)
                T=-np.cos(b)*er+np.sin(b)*ez;N=np.cross(T,e0)
                _,de,dT,dN=w.reshape(4,nu,3);m1=(m*ss)[:,None];n1=(nn*cc)[:,None]
                return h*np.stack((dT,m1*N,n1*N+n*dN,-m1*e0-n1*T-n*dT)).ravel()
            iv=solve_ivp(rhs,(0,1),w,method='DOP853',rtol=3e-12,atol=2e-14,max_step=.08,dense_output=True)
            if not iv.success:raise ValueError(iv.message)
            parts.append((start,h,iv.sol,geo));w=iv.y[:,-1]
        for t,h,geo in self.blocks:advance(t,h,geo)
        rr=np.tan(self.d/2)
        def sphere(x):
            r=self.d*(1-x);l=self.A*(1+np.tan(r/2)**2)**2/(4*rr**2)
            return np.sin(r),r,1.,l,-l,-l
        advance(self.T,self.d,sphere);end=self.T+self.d
        ends=np.array([t+h for t,h,_,_ in parts])
        def data(t):
            i=min(np.searchsorted(ends,t),len(parts)-1);start,h,sol,geo=parts[i];v=(t-start)/h
            return sol(v).reshape(4,nu,3),geo(v)
        def pos(t):return data(t)[0][0]
        times=np.unique(np.r_[np.linspace(.001,end-.001,55),ends[:-1],end-np.array([.003,.0005,.00015])])
        result=[]
        for h in (1.2e-5,4e-6):
            mx=np.zeros(3);raderr=0.
            for t in times:
                jets,g=data(t);p,b=g[:2];T=-np.cos(b)*er+np.sin(b)*ez
                U=np.fft.ifft((1j*f[:,None])*np.fft.fft(jets[0],axis=0),axis=0).real/p
                V=(pos(t+h)-pos(t-h))/(2*h);dot=lambda a,b:np.sum(a*b,axis=1)
                comps=[2*dot(e0,U),dot(T,U)+dot(e0,V),2*dot(T,V)]
                mx=np.maximum(mx,[max(abs(c)) for c in comps]);raderr=max(raderr,np.max(abs(V-jets[2])))
            result.append(dict(radial_step=h,linear_Gram_from_actual_X_variation=mx.tolist(),
                               actual_derivative_minus_frame_variation=float(raderr)))
        pp=pos(end)
        report=dict(angles=nu,independent_first_spatial_refinements=result,
            first_pole_spread=float(np.max(np.linalg.norm(pp-pp.mean(axis=0),axis=1))))
        self.spatial_cache[nu]=(pos,report)
        return pos,report


def spectral_integration(n):
    z=-np.cos(PI*np.arange(n+1)/n);x=(z+1)/2
    coef=np.linalg.solve(cp.chebvander(z,n),np.eye(n+1))
    raw=cp.chebint(coef,axis=0)
    M=(cp.chebvander(z,n+1)-cp.chebvander(np.array([-1.]),n+1))@raw/2
    return x,M


class Model(archived.Shape):
    def __init__(self,ref,K,deg,parts,S,a):
        self.ref=ref;self.a=a;self.K=K;self.deg=deg;self.parts=parts;self.S=S
        self.d=ref.d;self.T=ref.T;self.k=np.arange(2,2*K+1,2);self.W=3*K+2
        self.f=2*K+1;self.nm=np.arange(-2*K-2,2*K-1,2);self.R=np.tan(self.d/2)
        self.u=2*PI*np.arange(8*K+16)/(8*K+16);self.az(self.u)
        self.polar=self.disk_matrices(S,self.u);self.endmat=self.disk_matrices(S,self.u,[1.])
        self.x,self.M=spectral_integration(deg);self.pieces=[];fields=[]
        for j,(start,h,live) in enumerate(ref.blocks):
            for hidx in range(parts):
                begin=hidx/parts
                def local(t,live=live,begin=begin):return live(begin+t/parts)
                ids=np.arange(deg+1)+len(self.pieces)*deg
                fld=np.stack([local(t) for t in self.x])
                fields.extend(fld if not self.pieces else fld[1:])
                self.pieces.append(dict(start=start+begin*h,width=h/parts,x=self.x,ids=ids,live=local,
                                        old_id=j,old_x=begin+self.x/parts,field=fld))
        self.field=np.array(fields);self.N=len(fields);self.Z=self.W;self.nr=self.N*self.W
        self.total=self.nr+len(self.nm)*S
        self.C=np.arange(K+1);self.D=np.arange(K+1,2*K+1);self.E=np.arange(2*K+1,3*K+2)
        self.assembled()

    def split(self,z):return z[:self.nr].reshape(self.N,self.W),z[self.nr:].reshape(len(self.nm),self.S)

    def assembled(self):
        K=self.K;row=[];col=[];value=[]
        def add(r,c,v):
            rr,cc,vv=np.broadcast_arrays(r,c,v);row.extend(rr.ravel());col.extend(cc.ravel());value.extend(vv.ravel())
        at=0
        for seg in self.pieces:
            ix=seg['ids'];p,b,_,_,_,_=seg['field'].T
            for i in range(1,self.deg+1):
                for pos in (0,i):add(at+np.arange(self.f),ix[pos]*self.W+np.arange(self.f),1. if pos else -1.)
                for j in range(self.deg+1):
                    g=seg['width']*self.M[i,j];base=ix[j]*self.W
                    add(at+self.C,base+self.E,g*np.cos(b[j]))
                    add(at+self.C[1:],base+self.D,-g*self.k/p[j]**2)
                    add(at+self.D,base+self.E[1:],g*p[j]*self.k)
                at+=self.f
        self.ga=at;p,b,n,*_=self.field.T
        r=at+np.arange(self.N)[:,None]*(K+1)+self.C;c=np.arange(self.N)[:,None]*self.W
        add(r,c+self.C,n[:,None]/p[:,None]);add(r,c+self.E,np.sin(b[:,None])/p[:,None])
        at+=self.N*(K+1)
        for i in [*self.D,0,1]:add(at,i,1.);at+=1
        self.diskrow=at
        self.nd=len(self.disc(np.zeros((len(self.nm),self.S)),self.polar))
        at+=self.nd;self.seamrow=at
        for i in [*self.C[1:],*self.D[1:]]:add(at,(self.N-1)*self.W+i,1.);at+=1
        if at!=self.total:raise ValueError('three-form system count differs')
        self.B=coo_matrix((value,(row,col)),shape=(at,self.total)).tocsr()

    def diskrows(self,Q):
        l,m,_=self.disc(Q,self.endmat,True);p=np.sin(self.d);N=len(self.u)
        return np.r_[self.disc(Q,self.polar),-p*2*l[0]@self.cm[1:].T/N,-p*p*2*m[0]@self.sm[1:].T/N]

    def gauss(self,Y,field,cm,sm):
        p,b,n,l,m,nn=field.T
        L=Y[:,self.C]@cm/p[:,None]+l[:,None]*cm[1]
        M=Y[:,self.D]@sm/p[:,None]**2+m[:,None]*sm[0]
        N=Y[:,self.E]@cm+nn[:,None]*cm[1]
        return L,M,N

    def residual(self,z,extra=False):
        Y,Q=self.split(z);p,b,n,l,m,nn=self.field.T;v=self.B@z
        L,M,N=self.gauss(Y,self.field,self.cm,self.sm)
        nonlinear=self.a*(L*N-M*M)@self.cm.T/len(self.u);nonlinear[:,1:]*=2
        v[self.ga:self.ga+self.N*(self.K+1)]+=nonlinear.ravel()
        v[self.diskrow:]+=self.diskrows(Q);v[self.seamrow]+=p[-1]*l[-1]
        if extra:
            disk_l,disk_m,_=self.disc(Q,self.endmat,True)
            return dict(retained=float(np.max(abs(v))),l_min=float(np.min(np.sin(b[:,None])/p[:,None]+self.a*L)),
                        m_max=float(np.max(abs(self.a*M))),n_range=[float(x) for x in (np.min(n[:,None]+self.a*N),np.max(n[:,None]+self.a*N))],
                        omitted_frequency_two_flux=float(Y[-1,self.D[0]]+p[-1]**2*(m[-1]-2*disk_m[0]@self.sm[0]/len(self.u))),
                        omitted_mean=float(Y[-1,0]-p[-1]*np.mean(disk_l)))
        return v

    def jacobian(self,z):
        Y,Q=self.split(z);p=self.field[:,0];L,M,N=self.gauss(Y,self.field,self.cm,self.sm)
        weights=self.cm/len(self.u);weights[1:]*=2
        slopes=np.concatenate([self.a*N[:,:,None]*self.cm.T[None]/p[:,None,None],
                  -2*self.a*M[:,:,None]*self.sm.T[None]/p[:,None,None]**2,
                  self.a*L[:,:,None]*self.cm.T[None]],axis=2)
        arr=np.einsum('ku,nuw->nkw',weights,slopes,optimize=True)
        rows=self.ga+np.arange(self.N)[:,None,None]*(self.K+1)+self.C[None,:,None]
        cols=np.arange(self.N)[:,None,None]*self.W+np.arange(self.W)
        rr,cc,vv=np.broadcast_arrays(rows,cols,arr)
        A=self.B+coo_matrix((vv.ravel(),(rr.ravel(),cc.ravel())),shape=self.B.shape).tocsr()
        qjac=np.empty((self.total-self.diskrow,Q.size))
        for i in range(Q.size):
            h=1.5e-6*(1+abs(Q.flat[i]));up=Q.copy();dn=Q.copy();up.flat[i]+=h;dn.flat[i]-=h
            qjac[:,i]=(self.diskrows(up)-self.diskrows(dn))/(2*h)
        r,c=np.indices(qjac.shape)
        return A+coo_matrix((qjac.ravel(),((r+self.diskrow).ravel(),(c+self.nr).ravel())),shape=A.shape).tocsr()

    def exact_zero(self):
        Y,Q=self.split(np.zeros(self.total));p=np.sin(self.d)
        Q[np.where(self.nm==0)[0][0],0]=-self.ref.A/p**2*(2/(1+self.R**2))**2
        return np.r_[Y.ravel(),Q.ravel()]

    def move_disk(self,Q,old,oldq):
        for i,k in enumerate(self.nm):
            h=np.flatnonzero(old.nm==k);t=min(self.S,old.S)
            if len(h):Q[i,:t]=oldq[h[0],:t]

    def from_old(self,old,z):
        yy,qq=old.split(z);Y,Q=self.split(np.zeros(self.total));self.move_disk(Q,old,qq)
        kk=min(old.K,self.K)
        for seg in self.pieces:
            prev=old.pieces[seg['old_id']];K=old.K
            # This only decodes the retained former positive-chart data. Every
            # new Newton equation, reconstruction, and independent audit uses
            # the third shape component as an unknown without division by l.
            pick=yy[prev['ids']]
            _,_,N=old.forms(pick,prev['p'],prev['b'],prev['n'],True)
            nc=N@old.cm.T/len(old.u);nc[:,1:]*=2
            base=BarycentricInterpolator(prev['x'],np.column_stack((pick,nc)),axis=0)(seg['old_x'])
            ix=seg['ids'];p,b,n,l,m,nn=seg['field'].T
            Y[ix,:kk+1]=base[:,:kk+1];Y[np.ix_(ix,self.D[:kk])]=base[:,K+1:K+1+kk]
            Y[np.ix_(ix,self.E[:kk+1])]=base[:,2*K+1:2*K+2+kk]
            Y[ix,1]-=p*l;Y[ix,self.D[0]]-=p*p*m;Y[ix,self.E[1]]-=nn
        return np.r_[Y.ravel(),Q.ravel()]

    def project(self,old,z):
        yy,qq=old.split(z);Y,Q=self.split(np.zeros(self.total));self.move_disk(Q,old,qq)
        kk=min(self.K,old.K)
        locs=[(s['old_x'][0],s['old_x'][-1],s,BarycentricInterpolator(s['old_x'],yy[s['ids']],axis=0)) for s in old.pieces]
        for seg in self.pieces:
            allv=np.empty((self.deg+1,old.W))
            for i,t in enumerate(seg['old_x']):
                for lo,hi,s,iv in locs:
                    if s['old_id']==seg['old_id'] and lo-1e-12<=t<=hi+1e-12:
                        allv[i]=iv(t);break
                else:raise ValueError('different saved material block')
            ix=seg['ids'];Y[ix,:kk+1]=allv[:,:kk+1];Y[np.ix_(ix,self.D[:kk])]=allv[:,old.D[:kk]]
            Y[np.ix_(ix,self.E[:kk+1])]=allv[:,old.E[:kk+1]]
        return np.r_[Y.ravel(),Q.ravel()]

    def solve_full(self,z):
        hist=[]; stop='iteration budget'
        for _ in range(19):
            f=self.residual(z);size=np.linalg.norm(f,np.inf);hist.append(float(size))
            if size<2e-9:stop='residual';break
            J=self.jacobian(z);row=np.asarray(abs(J).max(axis=1).toarray()).ravel()
            R=diags(1/np.maximum(row,1e-10));A=(R@J).tocsc()
            col=np.asarray(abs(A).max(axis=0).toarray()).ravel();C=diags(1/np.maximum(col,1e-10));A=(A@C).tocsc()
            with warnings.catch_warnings():
                warnings.simplefilter('ignore',MatrixRankWarning)
                d=C@spsolve(A,-R@f)
            if not np.isfinite(d).all():d=C@lsmr(A,-R@f,atol=1e-11,btol=1e-11,maxiter=1200)[0]
            baseline=np.linalg.norm(R@f)
            for r in 2.**-np.arange(15):
                f1=self.residual(z+r*d)
                if np.isfinite(f1).all() and np.linalg.norm(R@f1)<baseline*(1-1e-4*r):
                    z=z+r*d;break
            else:stop='damped Newton stopped';break
        g=self.residual(z,True);g.update(converged=g['retained']<3e-8,history=hist,stop=stop)
        return z,g

    def off_full(self,z):
        y,Q=self.split(z);u=2*PI*np.arange(2*len(self.u)+1)/(2*len(self.u)+1)
        cm=np.cos(np.outer(np.r_[0,self.k],u));sm=np.sin(np.outer(self.k,u));maxi=np.zeros(3);by=[]
        for seg in self.pieces:
            x=(np.arange(2*self.deg+5)+.29)/(2*self.deg+5);fs=np.stack([seg['live'](t) for t in x])
            p,b,n,l,m,nn=fs.T;ip=BarycentricInterpolator(self.x,y[seg['ids']],axis=0)
            v=ip(x);der=ip.derivative(x)/seg['width']
            L,M,N=self.gauss(v,fs,cm,sm);E=v[:,self.E]@cm
            calc1=der[:,self.C]@cm-(v[:,self.D]*self.k)@cm[1:]/p[:,None]**2+np.cos(b[:,None])*E
            calc2=der[:,self.D]@sm+p[:,None]*((v[:,self.E[1:]]*self.k)@sm)
            calc3=np.sin(b[:,None])/p[:,None]*E+n[:,None]*(v[:,self.C]@cm)/p[:,None]+self.a*(L*N-M*M)
            err=np.array([np.max(abs(q)) for q in (calc1,calc2,calc3)]);by.append(err.tolist());maxi=np.maximum(maxi,err)
        disk=self.disc(Q,self.disk_matrices(self.S,u,np.linspace(.017,1,3*self.S+9)),defect=True)
        l,m,n=self.gauss(y[[-1]],self.field[[-1]],cm,sm)
        dl,dm,dn=self.disc(Q,self.disk_matrices(self.S,u,[1.]),physical=True)
        seam=np.array([np.max(abs(v-w)) for v,w in ((l,dl),(m,dm),(n,dn))])
        wl,wm,wn=self.gauss(y[[0]],self.field[[0]],cm,sm)
        belt=(1+y[0,1])*cm[1]+y[0,2:self.K+1]@cm[2:]
        waist=np.array([np.max(abs(wl-belt)),np.max(abs(wm)),np.max(abs(wn))])
        return dict(all_angle_linear_subtracted=maxi.tolist(),physical=(abs(self.a)*maxi).tolist(),
                    per_piece_all_three=by,disk_all_angle=disk,
                    normalized_cylindrical_waist_seam=waist.tolist(),physical_cylindrical_waist_seam=(abs(self.a)*waist).tolist(),
                    normalized_all_angle_seam_l_m_n=seam.tolist(),
                    physical_all_angle_seam_l_m_n=(abs(self.a)*seam).tolist())
    def cartesian(self,z,nu=48):
        u=2*PI*np.arange(nu)/nu;y,Q=self.split(z);k=self.k
        hat=(y[0,1:self.K+1]+np.eye(1,self.K)[0])*self.a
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
                _,b,n,l,m,nn=seg['live'](t)
                p=s[0];val=interp(t)
                mt=self.a*(m*sm[0]+val[self.D]@sm/p**2)
                nt=n+self.a*(nn*cm[1]+val[self.E]@cm)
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
        first,first_report=self.ref.first_spatial(u)
        first_X=np.stack([first(t) for t in times])
        ref_X=p[:,None,None]*np.stack((np.cos(u),np.sin(u),0*u),axis=-1)
        ref_X[:,:,2]+=zz[:,None]
        secant_test=None
        if self.a:
            secant_test=float(np.max(np.linalg.norm((X-ref_X)/self.a-first_X,axis=-1)))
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
        return dict(refinement=stats,independent_spatial_first=first_report,
                    actual_X_secant_minus_true_spatial_first=secant_test,pole_frame_spreads_Xx_Xy_normal=pole_frames,independent_pole_jets=polar_jets,
                    independent_seam_jets=interfaces,fixed_label_full_O3_rms=mat,marked_chord_half_lower=dif/2,
                    sample_diameter=diam,sampled_normal_chord=best,pole_spread=float(np.max(np.linalg.norm(polar-polar.mean(axis=0),axis=1))),
            waist_coefficients=hat.tolist(),waist_minimum_curvature=float(np.min(1+hat@cm[1:])),waist_diameter=float(np.max(np.linalg.norm(waist[:,None]-waist[None],axis=-1))))


def main():
    ap=argparse.ArgumentParser(description=__doc__)
    ap.add_argument('--finite-summary',required=True);ap.add_argument('--input-states',required=True)
    ap.add_argument('--output',default='r938_full_three_shape_finite_cap.json')
    ap.add_argument('--state-dir',default='r938_full_three_shape_states');args=ap.parse_args()
    t0=time.perf_counter_ns();raw=Path(args.finite_summary).read_bytes()
    if hashlib.sha256(raw).hexdigest()!=ACTUAL:raise ValueError('different finite shape receipt')
    prior=json.loads(raw);sel=prior['selected'];mu=prior['frozen_common']
    expected_row=np.asarray(sel['row'],float).copy();expected_row[1]=mu[0]
    highest=prior['fixed'][-1];meta=highest['state'];f=Path(args.input_states)/meta['name']
    if meta['sha256']!=STATE or hashlib.sha256(f.read_bytes()).hexdigest()!=STATE:
        raise ValueError('different physical recovered finest state')
    tb=np.load(f,allow_pickle=False);pars=(tb['row'],float(tb['beta']),float(tb['cone']),float(tb['recovery']))
    if not np.array_equal(pars[0],expected_row) or list(pars[1:])!=[mu[1],sel['cone'],mu[2]]:
        raise ValueError('saved material differs from frozen actual material')
    g=dict(row=pars[0].tolist(),beta=pars[1],cone=pars[2],recovery=pars[3])
    ref=Reference(g);d0=prior['frozen_geometry']['D_upper']
    dest=Path(args.state_dir);dest.mkdir(exist_ok=True,parents=True)
    out=dict(source_sha256=hashlib.sha256(Path(__file__).read_bytes()).hexdigest(),
             input_summary=ACTUAL,same_material=g,geometry=prior['frozen_geometry'],reference=ref.audit,
             material_updates=0,previous_macro_fits=0,levels=[],
             scope='independent finite operator and measured fifth-obstruction diagnostic on the frozen input',
             measured_fifth_input=GLOBAL_FIFTH_INPUT,measured_order_five_Robin=MEASURED_R5)
    def save():
        out['elapsed_ns']=time.perf_counter_ns()-t0;archived.flat.save(args.output,out)
    save()
    old={};reads=[]
    for a,z,row in zip(tb['amplitudes'],tb['solutions'],highest['states']):
        m=archived.Shape(*pars,int(tb['K']),int(tb['degree']),int(tb['disk_terms']),float(a))
        if not np.array_equal(tb['annular_x'],m.pieces[0]['x']) or max(abs(tb['widths']-[v['width'] for v in m.pieces]))>2e-13:
            raise ValueError('archived material grid differs')
        check=m.residual(z,True)
        if abs(check['omitted_frequency_two_flux']-row['omitted_frequency_two_flux'])>2e-9:
            raise ValueError('restored state missed original boundary map')
        item=dict(a=float(a),reproduced=check,old_offgrid=row['offgrid'])
        if a==0:
            mx=0.;mr=0.;by=[]
            yy,_=m.split(z)
            for seg,(_,_,live) in zip(m.pieces,ref.blocks):
                err=np.zeros(2)
                for x,v in zip(seg['x'],yy[seg['ids']]):
                    p,_,_,l,b,_=live(x);exact=np.array([p*l,p*p*b])
                    err=np.maximum(err,abs(v[[1,m.K+1]]-exact))
                    mr=max(mr,max(abs(v[[1,m.K+1]]-exact)/(1+abs(exact))))
                by.append(err.tolist());mx=max(mx,max(err))
            item.update(exact_source_normalized_first_max_error=float(mx),scaled_first_values_error=float(mr),
                        old_first_field_error_by_original_interval=by)
        old[float(a)]=(m,z.copy());reads.append(item)
    out['restored']=dict(state=STATE,cases=reads);save()
    if prior['actual_global_input']!=GLOBAL_FIFTH_INPUT:raise ValueError('different fifth normalization receipt')
    amps=(0.,.000125,.00025,.000375,.0005,.00075,.001,.00125,.0015)
    previous={}
    for K,deg,parts,S in ((4,6,2,5),(6,7,3,6),(8,8,4,7)):
        level=dict(K=K,degree=deg,parts_per_original=parts,disk_terms=S,states=[]);out['levels'].append(level)
        complete={};last=None;zero_flux=None;save()
        for a in amps:
            model=Model(ref,K,deg,parts,S,a);inits=[]
            if a==0:inits=[('independent physical linear source',model.exact_zero())]
            else:
                if a in old:inits.append(('archived finest Cartesian cap',model.from_old(*old[a])))
                if a in previous:inits.append(('lower-level three-form solution',model.project(*previous[a])))
                if last is not None:
                    # Continuation is on the normalized correction, so scaling it by
                    # a/a_old is a first-order predictor once a_old>0.
                    w=last[1].copy()
                    if last[0].a>0:
                        yy,qq=model.split(w);yy*=min(2.,a/last[0].a)
                        _,q0=model.split(model.exact_zero());qq[:]=q0+min(2.,a/last[0].a)*(qq-q0)
                    inits.append(('preceding three-form amplitude',w))
                inits.append(('zero nonlinear correction',model.exact_zero()))
            ranked=sorted([(float(max(abs(model.residual(v)))),nm,v) for nm,v in inits],key=lambda v:v[0])
            seederr,seed,z=ranked[0];z,rep=model.solve_full(z)
            rep.update(amplitude=a,seed=seed,seed_error=seederr,all_seed_errors=[[nm,el] for el,nm,_ in ranked])
            phi=rep['omitted_frequency_two_flux']
            if a==0:zero_flux=phi
            f5=MEASURED_R5*a**4/2
            rep['fifth_comparison']=dict(raw=phi,same_level_zero=zero_flux,subtracted=phi-zero_flux,
                expected_quartic_term=f5,difference=phi-zero_flux-f5,
                relative_to_quartic=(phi-zero_flux-f5)/f5 if f5 else None)
            level['states'].append(rep);complete[a]=(model,z)
            fn=dest/('actual_three_shapes_K'+str(K)+'.npz')
            np.savez_compressed(fn,solutions=np.stack([v[1] for v in complete.values()]),
                amplitudes=list(complete),row=pars[0],beta=pars[1],cone=pars[2],recovery=pars[3],
                K=K,degree=deg,parts=parts,disk_terms=S,x=model.x,
                widths=[p['width'] for p in model.pieces],input_summary=ACTUAL)
            level['state']=dict(name=fn.name,sha256=hashlib.sha256(fn.read_bytes()).hexdigest())
            save()
            rep['independent_PDE']=model.off_full(z);save()
            if rep['converged']:
                direct=model.cartesian(z,nu=32+8*K);rep['actual_cartesian']=direct
                rep['material_lower_over_Dupper']=max(direct['fixed_label_full_O3_rms'],direct['marked_chord_half_lower'])/d0
                rep['image_sample_diameter_lower']=max(0.,direct['sample_diameter']-d0)/2
                last=(model,z)
            print(json.dumps(dict(K=K,a=a,converged=rep['converged'],residual=rep['retained'],l_min=rep['l_min'],
                                  off=rep['independent_PDE']['physical'],flux=rep['omitted_frequency_two_flux'])),flush=True)
            save()
            if not rep['converged']:break
        previous={a:v for a,v in complete.items() if any(q['amplitude']==a and q['converged'] for q in level['states'])}
    out['status']='finished frozen-material three-form refinement';save()


if __name__=='__main__':main()
