#!/usr/bin/env python3
"""Finite real-position BVP on one measured thick flat-rate material metric.

A harmonic extension of the actual arclength-labelled waist supplies its
position and first two meridional jets. Smooth polar Fourier/meridional spline
fields are varied. The three metric residuals and the signed curvature barrier
use derivatives of this same spatial immersion; no abstract frame is fitted.
The physical waist eigenmode and quadratic pole jet seed the first iterate.
"""
import argparse
import hashlib
import json
from pathlib import Path
import time
import numpy as np
from scipy.integrate import solve_ivp
from scipy.interpolate import BSpline
import r938_joint_regular_pole_and_cubic_resonance_with_spatial_jets as jet
import r938_free_Hopf_polar_disk_and_full_waist_to_pole_boundary_fit as free

flat=jet.flat
D=flat.D
B=1/.235
PI=np.pi
Q,W=np.polynomial.legendre.leggauss(32)
A_KEYS=('X','U','T','UU','UT','TT')


def norm(x): return np.linalg.norm(x,axis=-1)
def dot(x,y): return np.einsum('...i,...i->...',x,y)


class Source:
    def __init__(self,profile,row,beta):
        self.row=row; self.beta=beta; self.profile=profile
        t,h,sh=flat.lengths(float(profile.p(profile.outer)),row[None],np.array([beta]),1.)
        self.pos,self.shelf,self.neg=map(float,(t[0],sh[0],h[0]))
        self.beg=.002; self.neg0=self.beg+self.pos+self.shelf; self.deep=self.neg0+self.neg
        self.edges=np.unique([0.,self.beg,self.beg+self.pos*row[3],self.beg+self.pos*(1-row[4]),
                              self.beg+self.pos,self.neg0,self.deep])
        self.end=self.deep+profile.outer; self.polar=self.end-D
        self.all_edges=np.unique(np.r_[self.edges,self.deep+profile.outer-
                    profile.edges[(profile.edges>D)&(profile.edges<profile.outer)],self.polar,self.end])
    def beta_n(self,t):
        z=np.clip((t-self.beg)/self.pos,0,1); yy=np.clip((t-self.neg0)/self.neg,0,1)
        a,f=flat.scalar_geom(self.row,self.beta,z,'positive'); b,g=flat.scalar_geom(self.row,self.beta,yy,'negative')
        beta=np.where(t<=self.beg,PI/2,np.where(t<self.beg+self.pos,a,np.where(t<self.neg0,self.beta,b)))
        n=np.where(t<=self.beg,0.,np.where(t<self.beg+self.pos,f/self.pos,np.where(t<self.neg0,0.,g/self.neg)))
        return beta,n
    def values(self,t):
        t=np.asarray(t); p=np.ones_like(t); z=np.full_like(t,.1155)
        for a,b in zip(self.edges[:-1],self.edges[1:]):
            h=np.clip(t-a,0,b-a); x=a+.5*h[:,None]*(Q+1); beta,_=self.beta_n(x)
            p-=.5*h*(np.cos(beta)@W); z+=.5*h*(np.sin(beta)@W)
        beta,n=self.beta_n(np.minimum(t,self.deep)); mask=t>self.deep
        if np.any(mask):
            pr=self.profile; v=self.end-t[mask]; c=np.array([pr.angle(vv) for vv in v])
            p[mask]=pr.p(v); z[mask]+=pr.z(v)-pr.z(pr.outer); beta[mask]=c[:,0]; n[mask]=c[:,1]
            inside=v<D; loc=np.flatnonzero(mask)[inside]
            p[loc]=np.sin(v[inside]); beta[loc]=v[inside]; n[loc]=1.
        pd=-np.cos(beta); zd=np.sin(beta)
        return p,z,pd,zd,-zd*n,-(np.cos(beta))*n


class Waist:
    def __init__(self,c4,n=2048):
        self.pre=free.Waist(n); self.n=n; self.k=np.fft.rfftfreq(n,1/n)
        self.olds=float(2*self.pre.fft[4].real); self.c=self.pre.c2
        self.c4=c4; self.acc=c4*self.c**2-self.olds
        self.stop=min(.1,1/(4*np.sqrt(1+abs(self.acc))))
    def coeff(self,s):
        u=self.pre.uf
        if s==0 or s==1:
            X=self.pre.exact(s,u)[0][:,:2]
        else:
            k=self.pre.freq; even=k%2==0; co=np.zeros_like(self.pre.fft)
            co[even]=s**(np.abs(k[even])/2)*self.pre.fft[even]; co[0]=1.
            x=np.clip(2*s/self.stop-1,0,1)
            if x<=0: chi=1.
            elif x>=1: chi=0.
            else: chi=np.exp(-1/(1-x))/(np.exp(-1/x)+np.exp(-1/(1-x)))
            co[abs(k)==4]+=.5*self.acc*s*s*chi
            nz=k!=0; aa=0*co; aa[nz]=co[nz]/(1j*k[nz]); ang=u+(np.fft.ifft(aa)*len(k)).real-aa.sum().real
            te=np.column_stack((-np.sin(ang),np.cos(ang))); hat=np.fft.fft(te,axis=0)/len(k)
            Xc=0*hat; Xc[nz]=hat[nz]/(1j*k[nz,None]); X=(np.fft.ifft(Xc,axis=0)*len(k)).real
        X=X-np.column_stack((np.cos(u),np.sin(u)))
        c=np.fft.rfft(X,axis=0)/len(u); c[1:-1]*=2
        return c
    def jet_coeff(self,order):
        u=self.pre.uf; ee=np.column_stack((-np.sin(u),np.cos(u))); normv=np.column_stack((-np.cos(u),-np.sin(u)))
        aa=.5*np.sin(2*u); bb=self.c4*np.sin(4*u)/4
        v=aa[:,None]*normv if order==1 else bb[:,None]*normv-.5*aa[:,None]**2*ee
        hat=np.fft.rfft(v,axis=0)/len(u); c=0*hat; c[1:]=hat[1:]/(1j*self.k[1:,None]); c[1:-1]*=2
        return c


def lifts(src,t,u,coeff):
    p,z,h,sy,pp,zz=src.values(t); stable=np.maximum(p,1e-300)
    kk=np.flatnonzero(np.max(abs(coeff),axis=1)>1e-15)
    ph=np.exp(1j*kk[:,None]*u[None,:]); k=kk[None,:]; c=coeff[kk]
    pk=p[:,None]**k
    d=k*p[:,None]**np.maximum(k-1,0)
    dd=k*(k-1)*p[:,None]**np.maximum(k-2,0)
    z0=np.zeros((len(t),len(u),3)); result=[]
    for R,f in ((pk,1),(pk/stable[:,None],1j*k),(d*h[:,None],1),
                (pk/stable[:,None]**2,-k*k),(d*h[:,None]/stable[:,None],1j*k),
                (dd*h[:,None]**2+d*pp[:,None],1)):
        if not len(kk): result.append(z0.copy()); continue
        y=np.einsum('tk,ku,kc->tuc',R*f,ph,c,optimize=True).real
        value=z0.copy(); value[:,:,:2]=y; result.append(value)
    return result


def reference(src,t,u):
    p,z,h,sy,pp,zz=src.values(t); er=np.column_stack((np.cos(u),np.sin(u),0*u)); e=np.column_stack((-np.sin(u),np.cos(u),0*u))
    def combo(a,b,angular=er):
        x=a[:,None,None]*angular; x[:,:,2]+=b[:,None]; return x
    return [combo(p,z),combo(np.ones(len(t)),0*p,e),combo(h,sy),combo(-1/p,0*p),
            combo(h/p,0*p,e),combo(pp,zz)]


class Basis:
    def __init__(self,src,radial=7,order=7):
        self.src=src; self.order=order; self.radial=radial
        internal=np.linspace(0,1,radial+1)[1:-1]
        boundaries=((src.end-np.array([src.beg+src.pos*.7,src.neg0,src.deep,src.polar]))/src.end)**2
        self.knots=np.r_[[0.]*4,np.unique(np.r_[internal,boundaries[(boundaries>.01)&(boundaries<.99)]]),[1.]*4]
        n=len(self.knots)-4; self.spline=BSpline(self.knots,np.eye(n),3)
        self.count=n-3
        self.channels=[[(k,j) for k in range(1,order+1,2) for j in range(self.count)] for _ in range(2)]
        self.channels+=[[(k,j) for k in range(0,order+1,2) for j in range(self.count)]]
        self.widths=list(map(len,self.channels)); self.total=sum(self.widths)
    def radial_basis(self,t,k):
        x=(self.src.end-t)/self.src.end; f=x*x; S=self.spline(f)[:,:self.count]
        d=self.spline(f,1)[:,:self.count]; dd=self.spline(f,2)[:,:self.count]
        x=x[:,None]; r=x**k*S
        rx=k*x**max(k-1,0)*S+2*x**(k+1)*d
        rxx=k*(k-1)*x**max(k-2,0)*S+2*(2*k+1)*x**k*d+4*x**(k+2)*dd
        return r,-rx/self.src.end,rxx/self.src.end**2
    def matrices(self,t,u):
        p=self.src.values(t)[0]; pw=p[:,None,None]; ans=[]
        rad={k:self.radial_basis(t,k) for k in range(self.order+1)}
        for axis,channels in enumerate(self.channels):
            data=[[] for _ in A_KEYS]
            for k in sorted(set(q[0] for q in channels)):
                r,d,dd=[v[:,None,:] for v in rad[k]]
                cc=np.sin(k*u) if axis==1 else np.cos(k*u)
                du=k*np.cos(k*u) if axis==1 else -k*np.sin(k*u)
                cc=cc[None,:,None]; du=du[None,:,None]
                for bucket,v in zip(data,(r*cc,r*du/pw,d*cc,-k*k*r*cc/pw**2,d*du/pw,dd*cc)): bucket.append(v)
            ans.append([np.concatenate(v,axis=2).reshape(len(t)*len(u),-1) for v in data])
        return ans


def physical_jet(src,row,v,c4,t,u):
    # Full measured second frame and shape coefficients, propagated into the genuine polar disk.
    _,path=jet.exact(src.profile,row,v,rtol=1e-11,keep=True)
    sc=jet.exact(src.profile,row,v); ad=sc['A2']; bd=sc['A4']
    er=np.column_stack((np.cos(u),np.sin(u),0*u)); e=np.column_stack((-np.sin(u),np.cos(u),0*u)); ez=0*er; ez[:,2]=1
    co=np.cos(2*u)[:,None]; sn=np.sin(2*u)[:,None]; co4=np.cos(4*u)[:,None]; sn4=np.sin(4*u)[:,None]
    w1=sn*ez/2; w2=c4*sn4*ez/4
    def prim(v):
        f=np.fft.fft(v,axis=0); k=np.fft.fftfreq(len(u),1/len(u)); k[0]=1; f[0]=0
        return np.fft.ifft(f/(1j*k[:,None]),axis=0).real
    y=np.stack((w1,w2,prim(np.cross(w1,e)),prim(np.cross(w2,e)+.5*np.cross(w1,np.cross(w1,e))))).ravel()
    knots=[(0.,src.beg,lambda x: y0)]; y0=y.copy(); stamp=src.beg
    def vel(state,b,m,nn,n0,m4,n4):
        w1,w2,_,_=state.reshape(4,-1,3); T=-np.cos(b)*er+np.sin(b)*ez
        B1=-nn*co*e+m*sn*T; B2=-(n0+n4*co4)*e+m4*sn4*T
        return np.stack((B1,B2+.5*np.cross(w1,B1),np.cross(w1,T),np.cross(w2,T)+.5*np.cross(w1,np.cross(w1,T)))).ravel()
    for lo,hi,ln,bn,sol in path:
        def rhs(t,y):
            b,n=bn(t); z=sol(t); terms=jet.shape(z[0],-np.cos(b),np.sin(b),n,z[1:])
            e4,ep,eh,l,m,nn,l0,n0,l4,m4,n4,lh,mh,nh=terms
            return ln*vel(y,b,m,nn,n0,m4+c4*mh,n4+c4*nh)
        eq=solve_ivp(rhs,(lo,hi),y,method='DOP853',rtol=4e-11,atol=4e-13,max_step=(hi-lo)/8,dense_output=True)
        if not eq.success: raise ValueError(eq.message)
        start=stamp; stamp+=ln*(hi-lo)
        knots.append((start,stamp,lambda t,start=start,ln=ln,lo=lo,f=eq.sol:f(lo+(t-start)/ln)))
        y=eq.y[:,-1]
    def sphere(x,y):
        r=D-x; l=ad/(jet.RHO**2*(1+np.cos(r))**2); n0=-(((-np.cos(r)-1)*l)**2-((1-np.cos(r))*l)**2/3)/8+l*l
        l4=bd*np.tan(r/2)**2/(jet.RHO**4*(1+np.cos(r))**2)
        return vel(y,r,-l,-l,n0,-l4,-l4)
    eq=solve_ivp(sphere,(0.,D),y,method='DOP853',rtol=4e-11,atol=4e-13,max_step=D/20,dense_output=True)
    if not eq.success: raise ValueError(eq.message)
    knots.append((stamp,stamp+D,lambda t:eq.sol(t-stamp))); ends=[k[1] for k in knots]
    states=[]
    for x in t:
        i=min(np.searchsorted(ends,x),len(ends)-1); states.append(knots[i][2](x).reshape(4,-1,3))
    w1,w2,X1,X2=np.moveaxis(np.stack(states),1,0); p,z,h,sy,pp,zz=src.values(t); T=h[:,None,None]*er+sy[:,None,None]*ez
    return [X1,np.cross(w1,T)],[X2,np.cross(w2,T)+.5*np.cross(w1,np.cross(w1,T))]


def sampling(src,rad,extra=False):
    # Endpoints of every physical turn, plus interior shoulder nodes and regular polar radii.
    r=src.end-np.linspace(0,src.end,rad+1)
    r=r[r>1e-10]
    knots=list(src.all_edges[:-1]); more=[]
    for lo,hi in zip(src.all_edges[:-1],src.all_edges[1:]):
        n=5 if extra and hi-lo<4e-5 else (2 if extra else 1)
        more.extend(lo+(hi-lo)*np.arange(1,n+1)/(n+1))
    t=np.unique(np.r_[src.end-r,knots,more,src.end-np.array([.17,.07,.025,.008] if not extra else [.20,.13,.07,.025,.008,.002])])
    return t[(t>=0)&(t<src.end-1e-9)]


def project_jet(basis,waist,row,v,c4):
    src=basis.src; t=sampling(src,80,True); u=2*PI*np.arange(21)/21
    j1,j2=physical_jet(src,row,v,c4,t,u); mats=basis.matrices(t,u); ans=[]; err=[]
    for order,mode in enumerate((j1,j2),1):
        lift=lifts(src,t,u,waist.jet_coeff(order))
        xx=(mode[0]-lift[0]).reshape(-1,3); tt=(mode[1]-lift[2]).reshape(-1,3)
        controls=[]; errors=[]
        for axis in range(3):
            mx=mats[axis]; h=np.vstack((mx[0],.25*mx[2])); rhs=np.r_[xx[:,axis],.25*tt[:,axis]]
            co=np.linalg.lstsq(h,rhs,rcond=1e-10)[0]
            controls.append(co); errors.append([float(np.max(abs(mx[0]@co-xx[:,axis]))),float(np.max(abs(mx[2]@co-tt[:,axis])))])
        ans.append(np.concatenate(controls)); err.append(errors)
    return ans,err


class Grid:
    def __init__(self,basis,t,u):
        self.t=t; self.u=u; self.src=basis.src; self.basis=basis
        self.ref=reference(self.src,t,u); self.mx=basis.matrices(t,u); self.size=len(t)*len(u)
    def baseline(self,waist,s):
        add=lifts(self.src,self.t,self.u,waist.coeff(s))
        return [(a+b).reshape(-1,3) for a,b in zip(self.ref,add)]
    def values(self,base,co):
        vals=[v.copy() for v in base]; ix=0
        for axis,width in enumerate(self.basis.widths):
            c=co[ix:ix+width]; ix+=width
            for dest,mx in zip(vals,self.mx[axis]): dest[:,axis]+=mx@c
        return vals


def fields(vals):
    x,U,T,H,J,L=vals; cross=np.cross(U,T); area=np.maximum(norm(cross),1e-12); N=cross/area[:,None]
    gu=dot(U,U); gm=dot(U,T); gt=dot(T,T)
    return gu,gm,gt,N,area,dot(N,H),dot(N,J),dot(N,L)


def energy(grid,vals,bound,wcur,need):
    x,U,T,H,J,L=vals; gu,gm,gt,N,area,bu,bm,bt=fields(vals)
    rs=[gu-1,np.sqrt(2)*gm,gt-1]; JJ=[[] for _ in range(5)] if need else None
    if need:
        for ax,mx in enumerate(grid.mx):
            bx,du,dt,duu,dut,dtt=mx
            JJ[0].append(2*U[:,ax,None]*du)
            JJ[1].append(np.sqrt(2)*(T[:,ax,None]*du+U[:,ax,None]*dt))
            JJ[2].append(2*T[:,ax,None]*dt)
    for idx,sgn in enumerate((-1.,1.)):
        a=bound*gu+sgn*bu; b=bound*gm+sgn*bm; c=bound*gt+sgn*bt
        theta=.5*np.arctan2(2*b,a-c)
        # The orthogonal direction to the largest-eigenvalue direction gives lambda_min.
        v=-np.sin(theta); w=np.cos(theta)
        lam=a*v*v+2*b*v*w+c*w*w; active=lam<0; rs.append(wcur*np.minimum(lam,0))
        if not need: continue
        v=v[:,None]; w=w[:,None]; V=v*U+w*T; Y=v*v*H+2*v*w*J+w*w*L
        tan=Y-N*dot(Y,N)[:,None]; NU=np.cross(T,tan)/area[:,None]; NT=np.cross(tan,U)/area[:,None]
        for ax,mx in enumerate(grid.mx):
            bx,du,dt,duu,dut,dtt=mx
            dG=2*V[:,ax,None]*(v*du+w*dt)
            dII=N[:,ax,None]*(v*v*duu+2*v*w*dut+w*w*dtt)+NU[:,ax,None]*du+NT[:,ax,None]*dt
            JJ[3+idx].append(wcur*active[:,None]*(bound*dG+sgn*dII))
    resid=np.concatenate(rs)
    return resid,(np.vstack([np.column_stack(v) for v in JJ]) if need else None)


def optimize(g,baseline,initial,bound,niter):
    co=initial.copy(); mu=.001; hist=[]; w=.075
    def score(c):
        r,_=energy(g,g.values(baseline,c),bound,w,False); return float(np.dot(r,r))
    for j in range(niter):
        rs,J=energy(g,g.values(baseline,co),bound,w,True); old=float(np.dot(rs,rs)); A=J.T@J; b=J.T@rs
        dd=np.maximum(np.diag(A),1e-6); step=np.linalg.solve(A+np.diag(mu*dd),-b)
        step/=max(1,np.max(abs(step))/.4)
        ok=False
        for alpha in (1.,.5,.25,.125,.0625):
            new=score(co+alpha*step)
            if new<old:
                co+=alpha*step; mu=max(1e-8,mu*.55); ok=True; break
        if not ok: mu=min(1e5,mu*6); new=old; alpha=0.
        hist.append([float(old),new,mu,alpha])
        if max(abs(step))<2e-10 or new<1e-18: break
    return co,hist


def diagnose(g,base,co,chords=False):
    vals=g.values(base,co); X,U,T,H,J,L=vals
    a,b,c,N,ar,l,m,n=fields(vals); det=np.maximum(a*c-b*b,1e-20)
    tr=(c*l-2*b*m+a*n)/det; K=(l*n-m*m)/det
    root=np.sqrt(np.maximum(0,tr**2-4*K)); cur=(abs(tr)+root)/2
    ii=int(np.argmax(cur)); gr=np.stack((abs(a-1),abs(b),abs(c-1)))
    out=dict(Gram=list(map(float,np.max(gr,axis=1))),max_metric=float(gr.max()),
             actual_principal_abs_max=float(cur[ii]),curvature_location=[float(g.t[ii//len(g.u)]),float(g.u[ii%len(g.u)])],
             signed_area_min=float(ar.min()),max_surface_height=float(X[:,2].max()),min_upper_height=float(X[:,2].min()))
    if chords:
        xx=X.reshape(len(g.t),len(g.u),3); nn=N.reshape(xx.shape)
        ti=np.unique(np.linspace(0,len(g.t)-1,min(37,len(g.t)),dtype=int))
        ui=np.unique(np.linspace(0,len(g.u)-1,min(48,len(g.u)),dtype=int))
        a=xx[ti][:,ui].reshape(-1,3); az=nn[ti][:,ui].reshape(-1,3)
        b=a.copy(); b[:,2]*=-1; bz=az.copy(); bz[:,2]*=-1
        # Include material waist cylinders at their midplane. Their normals are the true horizontal waist normals.
        belt=xx[0,ui].copy(); belt[:,2]=0; bz0=nn[0,ui].copy(); bz0[:,2]=0
        A=np.vstack((a,b,belt)); Bn=np.vstack((az,bz,bz0)); minrad=np.inf
        for off in range(0,len(A),96):
            d=A[None]-A[off:off+96,None]; sq=np.einsum('ijk,ijk->ij',d,d)
            den=2*abs(np.einsum('ijk,ik->ij',d,Bn[off:off+96])); valid=(sq>1e-12)&(den>1e-12)
            if np.any(valid): minrad=min(minrad,float(np.min(sq[valid]/den[valid])))
        out['sampled_two_cap_normal_chord_min']=float(minrad)
    return out


def independent(src,basis,waist,s,co):
    # Differentiate actual position values independently in both variables at physical seam/shoulder/polar samples.
    t=np.unique(np.r_[np.linspace(.02,src.end-.01,17),src.all_edges[1:-1],src.end-.002])
    u=2*PI*np.arange(13)/13; coeff=waist.coeff(s); pp=src.values(t)[0]
    def positions(t,u):
        r=reference(src,t,u)[0]+lifts(src,t,u,coeff)[0]; rad={}
        ix=0
        for ax,cs in enumerate(basis.channels):
            for k in sorted(set(c[0] for c in cs)):
                if k not in rad: rad[k]=basis.radial_basis(t,k)[0]
                ang=np.sin(k*u) if ax==1 else np.cos(k*u)
                r[:,:,ax]+=(rad[k]@co[ix:ix+basis.count])[:,None]*ang; ix+=basis.count
        return r
    # First centered position derivatives converge at the C2 breaks without crossing a pole.
    check=[]
    for h in (2e-5,6e-6,2e-6):
        du=(positions(t,u+h)-positions(t,u-h))/(2*h*pp[:,None,None])
        dt=(positions(t+h,u)-positions(t-h,u))/(2*h)
        check.append(dict(step=h,Gram=[float(np.max(abs(dot(du,du)-1))),float(np.max(abs(dot(du,dt)))),
                                      float(np.max(abs(dot(dt,dt)-1)))]))
    return check


def main():
    from scipy.interpolate import CubicSpline
    ap=argparse.ArgumentParser(description=__doc__)
    for key in ('flat','jet'):
        ap.add_argument('--'+key+'-summary',required=True); ap.add_argument('--expected-'+key+'-sha',required=True)
    ap.add_argument('--output',default='r938_regular_position_bvp.json')
    ap.add_argument('--state-dir',default='r938_regular_position_bvp_states')
    ap.add_argument('--index',type=int,default=3,help='preferred actual flat material if no admissible cubic joint root')
    ap.add_argument('--iterations',type=int,default=14); ap.add_argument('--radial',type=int,default=7)
    ap.add_argument('--order',type=int,default=7)
    args=ap.parse_args(); start=time.perf_counter_ns()
    def receipt(p,sha):
        body=Path(p).read_bytes()
        if hashlib.sha256(body).hexdigest()!=sha: raise ValueError('scientific input checksum differs')
        return json.loads(body)
    fr=receipt(args.flat_summary,args.expected_flat_sha); jr=receipt(args.jet_summary,args.expected_jet_sha)
    if jr['input_sha256']!=args.expected_flat_sha: raise ValueError('jet receipt and flat receipt disagree')
    candidates=[x for x in jr['joint_candidates'] if x.get('status')=='actual two-scalar numerical root'
                and x['geometry']['scaled_curvature']<1 and x['geometry']['macro_lower']>.3]
    if candidates:
        best=min(candidates,key=lambda x:x['geometry']['scaled_curvature']); geo=best['geometry']
        row=np.array([geo['parameters'][k] for k in flat.NAMES]); beta=geo['beta']; Dmax=geo['D_upper']
        reason='coupled root with passing initial curvature and macro bounds'
    else:
        best=next(x for x in fr['validated'] if x['index']==args.index)
        geo=best['fixed_refined_source']; row=np.array([best['geometry']['parameters'][k] for k in flat.NAMES])
        beta=geo['beta']; Dmax=geo['D_upper']; reason='actual refined first root, free quadratic pole solution'
        if not any(z['input_index']==args.index for z in jr['actual_seed_measurements']): raise ValueError('material missing in jet receipt')
    flat.old.he.geometry('short-wide'); prof=flat.old.he.IntegratedProfile(720); src=Source(prof,row,beta)
    fixed,_=jet.exact(prof,row,beta,keep=True); c4=fixed['waist4']; waist=Waist(c4); basis=Basis(src,args.radial,args.order)
    bound=10/Dmax; dest=Path(args.state_dir); dest.mkdir(parents=True,exist_ok=True)
    out=dict(source_sha256=hashlib.sha256(Path(__file__).read_bytes()).hexdigest(),flat_input=args.expected_flat_sha,
        jet_input=args.expected_jet_sha,choice=reason,parameters=dict(zip(flat.NAMES,map(float,row))),beta=beta,
        reference_D_upper=Dmax,curvature_barrier=bound,reference_k2_cubic=fixed,
        waist=dict(first=waist.c,quadratic_cos4=c4*waist.c**2,correction_cutoff=waist.stop),
        space_controls=basis.total,training=[],fixed_validations=[],independent=[],interpolation='one common cubic spline of each spatial coefficient')
    flat.save(args.output,out)
    (lin,quad),error=project_jet(basis,waist,row,beta,c4); out['physical_jet_projection_axis_max_X_T']=error
    tau_scale=max(2.,abs(waist.c*fixed['A2'])/(2*jet.RHO**2))
    optgrid=Grid(basis,sampling(src,25),2*PI*np.arange(32)/32)
    second=Grid(basis,sampling(src,37),2*PI*np.arange(40)/40)
    audit_bg=optgrid.baseline(waist,.5); test=.002*np.sin(np.arange(basis.total)+.4)
    r0,A=energy(optgrid,optgrid.values(audit_bg,test),bound,.075,True); audit=[]
    for j in range(3):
        d=np.cos((j+1)*np.arange(basis.total)+.17); d/=np.linalg.norm(d)
        err=[]
        for eps in (1e-5,2e-6,4e-7):
            rp,_=energy(optgrid,optgrid.values(audit_bg,test+eps*d),bound,.075,False)
            rm,_=energy(optgrid,optgrid.values(audit_bg,test-eps*d),bound,.075,False)
            delta=(rp-rm)/(2*eps)-A@d
            err.append([eps,float(np.linalg.norm(delta)/max(1.,np.linalg.norm(A@d))),float(np.max(abs(delta)))])
        audit.append(err)
    out['real_Gram_and_curvature_jacobian_checks']=audit; flat.save(args.output,out)
    times=np.array([0.,.0078125,.02,.0625,.125,.25,.375,.5,.625,.75,.875,1.]); params=[]
    def anchor(s):
        a=waist.c*s/np.sqrt(1+(tau_scale*s)**2)
        return a*lin+a*a*quad
    def save_state(label):
        fn=dest/(label+'.npz'); np.savez_compressed(fn,parameters=row,beta=beta,time=times[:len(params)],
                  coefficients=np.array(params),linear=lin,quadratic=quad,knots=basis.knots)
        return dict(name=fn.name,sha256=hashlib.sha256(fn.read_bytes()).hexdigest())
    for i,s in enumerate(times):
        b=optgrid.baseline(waist,float(s)); b2=second.baseline(waist,float(s))
        if i==0: co=np.zeros(basis.total); history=[]; secondary=[]
        else:
            previous=params[-1]; guesses=[anchor(s),previous,previous+anchor(s)-anchor(times[i-1])]
            if i>=2:
                guesses.append(previous+min(2.,(s-times[i-1])/(times[i-1]-times[i-2]))*(previous-params[-2]))
            def loss(x):
                r,_=energy(optgrid,optgrid.values(b,x),bound,.075,False); return float(np.dot(r,r))
            guess=min(guesses,key=loss)
            co,history=optimize(optgrid,b,guess,bound,args.iterations)
            co,secondary=optimize(second,b2,co,bound,max(4,args.iterations//2))
        params.append(co); rec=dict(s=float(s),first_fit=history,second_fit=secondary,trained=diagnose(second,b2,co))
        out['training'].append(rec); out['checkpoint']=save_state('physical_controls'); out['elapsed_ns']=time.perf_counter_ns()-start
        flat.save(args.output,out); print(json.dumps(dict(s=float(s),**rec['trained'])),flush=True)
    # All refinements evaluate exactly the frozen time spline, with exact spatial size and knots.
    curve=CubicSpline(times,np.array(params),axis=0,bc_type=((1,waist.c*lin),(2,np.zeros_like(lin))))
    checktimes=np.unique(np.r_[times,(times[:-1]+times[1:])/2]); out['frozen_time_sites']=list(map(float,checktimes))
    for n,rad in ((48,49),(72,73),(96,97)):
        g=Grid(basis,sampling(src,rad,True),2*PI*np.arange(n)/n); rec=dict(angle=n,radial_grid_size=len(g.t),rows=[])
        for s in checktimes:
            b=g.baseline(waist,float(s)); co=curve(s)
            rec['rows'].append(dict(s=float(s),**diagnose(g,b,co,chords=(s in (0.,.125,.5,1.)))))
        out['fixed_validations'].append(rec); out['elapsed_ns']=time.perf_counter_ns()-start; flat.save(args.output,out)
        print(json.dumps(dict(n=n,terminal=rec['rows'][-1],worst_Gram=max(v['max_metric'] for v in rec['rows']))),flush=True)
    for s in (0.,.0078125,.02,.125,.5,1.):
        out['independent'].append(dict(s=s,physical_position_differences=independent(src,basis,waist,s,curve(s))))
    w=waist.pre.exact(1.,waist.pre.uf)[0]; span=float(np.ptp(w[:,0]))
    out['waist_stationary_source_bounds']=dict(fixed_label_material_lower=.718175/Dmax,
            terminal_waist_x_span=span,unlabelled_Hausdorff_lower=max(0.,(span-Dmax)/2)/Dmax)
    out['elapsed_ns']=time.perf_counter_ns()-start; flat.save(args.output,out)


if __name__=='__main__':
    main()
