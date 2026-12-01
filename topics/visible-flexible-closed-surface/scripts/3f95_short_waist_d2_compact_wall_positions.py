"""Coupled compact radial Cartesian positions across the inner wall, flat annulus and outer wall."""
import argparse
from fractions import Fraction as Q
import hashlib
import importlib.util
import json
from pathlib import Path
from types import SimpleNamespace

import numpy as np
from scipy.interpolate import BSpline, BPoly
from scipy.linalg import cho_factor, cho_solve

def load(name):
    spec=importlib.util.spec_from_file_location(name,Path(__file__).with_name(name+'.py'))
    mod=importlib.util.module_from_spec(spec);spec.loader.exec_module(mod);return mod

C=load('3f95_short_waist_d2_finite_cooriented_cover')
Contacts=load('3f95_short_waist_d2_physical_contact_projection').ContactRows
OLD='fb1bba80dd27c668bad96d59d4ce2bdbd656a9efa2e314c1fc9578a660cc2c20'
BARE='6ddece17fbc54c3f680b30fcf1cd06e01da144667d551a18f8d105e4faf819c0'
BAND='9ac327348a5202ed7e4d8b4f9da5cd5fdc16b34e10a05f955d6578b3f2ce2b3e'
dg=lambda b:hashlib.sha256(b).hexdigest()
dot=lambda x,y:np.sum(x*y,axis=-1)

def window(j,t):
    if j==4:return (1.,0.,0.,0.,0.,0.)
    v,dv=(1-t,-1.) if j==3 else (t,1.)
    d=.045;b=.55 if j==3 else .54
    if v<d:
        x=v/d;F=d*d*x**5*(1-x+2*x*x/7);Ft=d*x**4*(5-6*x+2*x*x)*dv;Ftt=x**3*(20-30*x+12*x*x)
    else:F=v*v-d*v+2*d*d/7;Ft=(2*v-d)*dv;Ftt=2.
    if v>=b:return (0.,0.,0.,F,Ft,Ftt)
    x=v/b;w=(1-x)**3*(1+3*x+6*x*x)
    return w,-30*x*x*(1-x)**2*dv/b,-60*x*(1-x)*(1-2*x)/b**2,F,Ft,Ftt

def flat_k(t):
    r=1+.12*t;x=max(0.,(r-1.02)/.1)
    pa=1.12**4;p=pa*1.12/3;w=.1;d=3*pa;dd=3*8*.8*pa/1.12
    c3=10*p-4*w*d+w*w*dd/2;c4=-15*p+7*w*d-w*w*dd;c5=6*p-3*w*d+w*w*dd/2
    C=x**3*(c3+x*(c4+x*c5));Cp=x*x*(3*c3+x*(4*c4+5*x*c5))/w
    Cpp=x*(6*c3+x*(12*c4+20*x*c5))/(w*w)
    E=1+Cp*Cp/320000;G=r*r+9*C*C/320000;f=np.sqrt(G)
    fp=(r+9*C*Cp/320000)/f;fpp=(1+9*(Cp*Cp+C*Cpp)/320000-fp*fp)/f
    return -(fpp/E-fp*(2*Cp*Cpp/320000)/(2*E**2))/f

def apply_graph(raw,j,t):
    w,dt,dtt,F,Ft,Ftt=window(j,t);p,v,u,a,b,c=raw;k=.024
    xy=lambda x,y:dot(x[...,:2],y[...,:2])
    f=np.array([-1.196+1.25*F-k/2*(xy(p,p)-1.05**2),1.25*Ft-k*xy(p,v),-k*xy(p,u),
                1.25*Ftt-k*(xy(v,v)+xy(p,a)),-k*(xy(v,u)+xy(p,b)),-k*(xy(u,u)+xy(p,c))])
    dif=f-raw[:,:,2];out=raw.copy();out[:,:,2]+=w*dif
    out[1,:,2]+=dt*dif[0];out[3,:,2]+=2*dt*dif[1]+dtt*dif[0];out[4,:,2]+=dt*dif[2]
    return out

def angle_bank(u,mode):
    k=np.arange(mode+1)
    phase=u[:,None]*k
    return np.stack([np.stack([np.cos(phase+d*np.pi/2)*k**d,np.sin(phase+d*np.pi/2)*k**d]) for d in range(3)])

class Waist:
    def __init__(self,graph,band,group,mode):
        o=SimpleNamespace(patch=graph,band=band,expected_entity=OLD,expected=BARE,expected_band=BAND)
        xs,ys,_,_=C.read_graph(o)
        self.rim=False
        self.polar=False
        self.exchange=False
        self.release=False
        self.graph=graph;self.xs=[np.array(a,dtype=float) for a in xs];self.poly=[];self.height_poly=[]
        hp=graph/'post_height.f64le'
        self.base_height=np.fromfile(hp,dtype='<f8').reshape(179,3,41) if hp.exists() else np.zeros((179,3,41))
        self.raw=np.fromfile(graph/'pva.f64le',dtype='<f8').reshape(-1,3,3,41)
        for knots,row in zip(self.xs,ys):
            a=np.stack([(r.l+r.h)/2 for r in row])
            vals=np.stack([a[:,:,:41,0],np.concatenate([np.zeros_like(a[:,:,:1,1]),a[:,:,41:,1]],axis=2),a[:,:,:41,2]],axis=-1)
            self.poly.append(BPoly.from_derivatives(knots,[list(z) for z in vals]))
            self.height_poly.append(BPoly.from_derivatives(knots,[list(v) for v in a[:,:,:41,3]]) if a.shape[-1]==4 else None)
        self.speed=np.array([.75*np.sqrt(2.),.12,.75*np.sqrt(2.)])
        self.offset=np.r_[0,np.cumsum(self.speed[:2])];self.last=self.offset[-1]+self.speed[-1]*self.xs[-1][-1]
        br=[]
        for j,knots in enumerate(self.xs):
            br.extend(self.coord(j,knots[:-1:group]))
        br.append(1.);t=np.r_[[0.]*5,br,[1.]*5]
        n=len(t)-6;self.B=BSpline(t,np.eye(n)[:,3:-3],5);self.nb=n-6;self.mode=mode
        self.rim_end=self.xs[0][32]  # An existing native chart-3 knot.
        self.channels=[(axis,k) for axis in range(3) for k in range(mode+1) if axis!=1 or k]
        self.nc=len(self.channels);self.target=C.C.S.F.Bound();self.gcache={}
    def free_inner_rim(self):
        self.rim=True
        self.nb+=3
        self.allowed=np.ones((self.nb,self.nc),dtype=bool)
        for i,(_,k) in enumerate(self.channels):
            self.allowed[-3:,i]=(bool(k%2),not k%2,bool(k%2))

    def coord(self,j,t):return (self.offset[j]+self.speed[j]*t)/self.last
    def radial(self,j,t):
        q=self.coord(j,t);s=self.speed[j]/self.last
        core=np.array([self.B(q,nu=a)*s**a for a in range(3)])
        if not self.rim:return core
        edge=np.zeros((3,3))
        if j==0 and 0<=t<self.rim_end:
            width=self.rim_end;x=t/width
            # For odd angle modes release the value and second radial derivative.
            # Even modes release the first derivative with the reflected arclength second trace.
            p=np.array([1.,0.,0.,-10.,15.,-6.])
            v=width*np.array([0.,1.,0.,-6.,8.,-3.])
            a=(width**2/2)*np.array([0.,0.,1.,-3.,3.,-1.])
            for k,co in enumerate((p,v-(400/391)*a,a)):
                for order in range(3):
                    edge[order,k]=np.polynomial.polynomial.polyval(x,co)/width**order
                    co=np.polynomial.polynomial.polyder(co)
        return np.hstack([core,edge])
    def metric(self,j,t):
        key=(j,t)
        if key not in self.gcache:
            q=Q(float(t));E,G,*_=C.C.metric(self.target,j+3,q,q)
            self.gcache[key]=(float((E.l+E.h)/2),float((G.l+G.h)/2))
        return self.gcache[key]

class Grid:
    def __init__(self,F,nr,nu,dr,du):
        self.F=F;self.u=2*np.pi*(np.arange(nu)+du)/nu;self.ang=angle_bank(self.u,40);self.rows=[];self.inherited={}
        self.a=np.zeros((3,nu,3,F.nc))
        for i,(ax,k) in enumerate(F.channels):self.a[:,:,ax,i]=self.ang[:,int(ax==1),:,k]
        for j,knots in enumerate(F.xs):
            t=np.unique(np.r_[0,knots[-1],knots[-1]*(np.arange(nr)+dr)/nr,
                              [0.052,0.12,0.17,0.205,0.232,0.535] if j!=2 else [.493,.517,.527,.529,.531,.533,.535,.539]])
            for x in t[(t>=0)&(t<=knots[-1])]:
                rt=F.radial(j,x)
                cf=[F.poly[j](x,nu=a) for a in range(3)]
                raw=[]
                for a,b in ((0,0),(1,0),(0,1),(2,0),(1,1),(0,2)):
                    raw.append(np.stack([self.ang[b,int(k==1)]@cf[a][:,k] for k in range(3)],axis=1))
                self.rows.append((j+3,x,rt,np.array(raw),F.metric(j,x)))
                if F.height_poly[j] is not None:
                    hs=[F.height_poly[j](x,nu=a) for a in range(3)]
                    self.inherited[j+3,x]=np.array([self.ang[b,0]@hs[a] for a,b in ((0,0),(1,0),(0,1),(2,0),(1,1),(0,2))])
    def field(self,raw,rt,c):
        add=np.einsum('rk,kc->rc',rt,c)
        return raw+np.array([np.einsum('uac,c->ua',self.a[b],add[a]) for a,b in ((0,0),(1,0),(0,1),(2,0),(1,1),(0,2))])
    def physical(self,raw,rt,c,j,t):
        y=self.field(raw,rt,c)
        if not self.F.release:
            value=apply_graph(y,j,t)
            if (j,t) in self.inherited:value[:,:,2]+=self.inherited[j,t]
            return value
        # The vertical increment belongs to the physical image after the chart graph.
        # Obtain it directly from its spline coefficients, avoiding subtraction of heights.
        add=self.field(np.zeros_like(raw),rt,c)[:,:,2]
        y[:,:,2]=raw[:,:,2]
        value=apply_graph(y,j,t)
        value[:,:,2]+=add
        if (j,t) in self.inherited:value[:,:,2]+=self.inherited[j,t]
        return value

    def gram(self,c):
        maxg=maxk=maxd=0.;where=None;rms=0.;count=0;branch=float("inf");where_branch=None
        for j,t,rt,raw,(e,g) in self.rows:
            p,v,u,a,b,d=self.physical(raw,rt,c,j,t)
            E=dot(v,v);G=dot(u,u);f=dot(v,u);A=E/e-1;B=f/np.sqrt(e*g);D=G/g-1
            op=(abs(A+D)+np.hypot(A-D,2*B))/2;i=int(op.argmax())
            if op[i]>maxg:maxg=float(op[i]);where=[j,t,float(self.u[i])]
            W=np.cross(v,u);area=np.linalg.norm(W,axis=1);n=W/area[:,None]
            l,m,k=(dot(n,x) for x in (a,b,d));tr=(l*G+k*E-2*m*f)/area**2;det=(l*k-m*m)/area**2
            gap=np.sqrt(np.maximum(0.,tr*tr-4*det))
            maxk=max(maxk,np.max((abs(tr)+gap)/2))
            if self.F.release and j==4 and flat_k(t)>1e-12:
                vals=-(tr+gap)/2;i=int(np.argmin(vals))
                if vals[i]<branch:branch=float(vals[i]);where_branch=[j,t,float(self.u[i])]
            maxd=max(maxd,2*np.max(np.linalg.norm(p,axis=1)));rms+=sum(A**2+2*B**2+D**2);count+=len(A)
        ret=dict(gram=maxg,K=float(maxk),D=float(maxd),where=where,rms=float(np.sqrt(rms/count)))
        if self.F.release:ret.update(positive_flat_branch=branch,flat_minimizer=where_branch)
        return ret
    def step(self,c,peak,weight,regularization,probe=None):
        F=self.F;N=F.nb*F.nc;H=np.zeros((N,N));rhs=np.zeros(N);checks=[0.,0.,0]
        contacts=Contacts() if F.exchange and probe is None else None
        kval=np.array([k for a,k in F.channels]);nz=np.arange(F.nc)
        for j,t,rt,raw,(e,g) in self.rows:
            y=self.field(raw,rt,c);p,v,u,a,b,d=self.physical(raw,rt,c,j,t);w,wt,*_=window(j,t)
            rz=self.F.release;fg=flat_k(t) if rz and j==4 else None
            E=dot(v,v);G=dot(u,u);f=dot(v,u);A=E/e-1;B=f/np.sqrt(e*g);D=G/g-1
            op=(abs(A+D)+np.hypot(A-D,2*B))/2
            ww=np.sqrt(1+weight*(op/peak)**8);res=np.stack([A,np.sqrt(2)*B,D],axis=-1)
            L=np.column_stack([-.024*w*y[0,:,:2],np.full(len(u),1. if rz else 1-w)])
            Lt=np.column_stack([-.024*(wt*y[0,:,:2]+w*y[1,:,:2]),np.full(len(u),0. if rz else -wt)])
            Lu=np.column_stack([-.024*w*y[2,:,:2],np.zeros(len(u))])
            az=lambda b,L:np.einsum('uac,ua->uc',self.a[b],L)
            def full(b,L):
                a=self.a[b].copy();a[:,2,:]=az(b,L);return a
            V0=np.zeros_like(self.a[0]);V0[:,2,:]=az(0,Lt)
            U0=full(1,L);U0[:,2,:]+=az(0,Lu);V1=full(0,L)
            def quadr(dv,du):
                inner=lambda u,v:np.einsum('ua,uac->uc',u,v)
                return np.stack([2*inner(v,dv)/e,(inner(u,dv)+inner(v,du))*np.sqrt(2/(e*g)),2*inner(u,du)/g],axis=1)
            G0=quadr(V0,U0);G1=quadr(V1,np.zeros_like(V1))
            if F.polar and probe is None:
                # Find the two singular values of the actual whitened 3-by-2 tangent frame.
                W=np.stack((v/np.sqrt(e),u/np.sqrt(g)),axis=2)
                metric=np.einsum('uai,uaj->uij',W,W)
                eig,basis=np.linalg.eigh(metric)
                if np.min(eig)<=0:raise ArithmeticError('singular physical tangent frame')
                sigma=np.sqrt(eig);band=.32*peak
                clipped=np.clip(sigma,np.sqrt(max(0.,1-band)),np.sqrt(1+band))
                change=np.einsum('uik,uk,ujk->uij',basis,1-clipped/sigma,basis)
                res=np.einsum('uai,uij->uja',W,change).reshape(len(u),6)
                G0=np.concatenate((V0/np.sqrt(e),U0/np.sqrt(g)),axis=1)
                G1=np.concatenate((V1/np.sqrt(e),np.zeros_like(V1)),axis=1)
            ii=np.where(np.any(rt!=0.,axis=0))[0]
            if not len(ii):continue
            ix=(ii[:,None]*F.nc+nz).ravel()
            if contacts is not None:
                radius=np.linalg.norm(p,axis=1)
                pick=np.flatnonzero(2*radius>3.60)
                if len(pick):
                    dp=self.a[0].copy();dp[:,2,:]=az(0,L)
                    dh=2*np.einsum('ua,uac->uc',p,dp)/radius[:,None]
                    rows=(dh[pick,None,:]*rt[0,ii][None,:,None]).reshape(len(pick),len(ix))
                    contacts.add(ix,rows,np.maximum(3.8326-2*radius[pick],2e-7),25.)
            local=(G0[:,:,None,:]*rt[0,ii][None,None,:,None]+G1[:,:,None,:]*rt[1,ii][None,None,:,None])*ww[:,None,None,None]
            local=local.reshape(-1,len(ix));y0=(ww[:,None]*res).ravel()
            if probe is None:
                H[np.ix_(ix,ix)]+=local.T@local;rhs[ix]-=local.T@y0
            else:
                eps=2e-6;checked=[]
                for sig in (-1,1):
                    pos=self.physical(raw,rt,c+sig*eps*probe,j,t)
                    _,u1,u2,acc0,acc1,acc2=pos
                    checked.append((np.stack([dot(u1,u1)/e-1,np.sqrt(2/(e*g))*dot(u1,u2),dot(u2,u2)/g-1],axis=1),pos))
                fd=((checked[1][0]-checked[0][0])/(2*eps)*ww[:,None]).ravel();jv=local@probe.ravel()[ix]
                checks[0]=max(checks[0],float(np.max(abs(fd-jv))))
            # At active large-curvature sites differentiate the physical Rayleigh quotient.
            # This includes the change in the unit normal and in the metric denominator.
            W=np.cross(v,u);area=np.linalg.norm(W,axis=1);normal=W/area[:,None];h=G-f*f/E
            ell,emm,enn=(dot(normal,z) for z in (a,b,d))
            zz=f/E;ke=ell/E;km=(emm-zz*ell)/np.sqrt(E*h);kn=(enn-2*zz*emm+zz*zz*ell)/h
            psi=.5*np.arctan2(2*km,ke-kn)
            Lt2=np.column_stack([-.024*(window(j,t)[2]*y[0,:,:2]+2*wt*y[1,:,:2]+w*y[3,:,:2]),np.full(len(u),0. if rz else -window(j,t)[2])])
            Ltu=np.column_stack([-.024*(wt*y[2,:,:2]+w*y[4,:,:2]),np.zeros(len(u))])
            Luu=np.column_stack([-.024*w*y[5,:,:2],np.zeros(len(u))])
            for theta in (psi,psi+np.pi/2):
                ai=np.cos(theta)/np.sqrt(E)-zz*np.sin(theta)/np.sqrt(h);bi=np.sin(theta)/np.sqrt(h)
                acc=ai[:,None]**2*a+2*(ai*bi)[:,None]*b+bi[:,None]**2*d
                kap=dot(normal,acc)
                active=np.arange(len(kap)) if fg is not None else np.where(abs(kap)>(2.27 if contacts is not None else 2.48))[0]
                if not len(active):continue
                T=ai[:,None]*v+bi[:,None]*u;at=acc-kap[:,None]*normal
                rv=np.cross(u,at)/area[:,None]-2*(kap*ai)[:,None]*T
                ru=np.cross(at,v)/area[:,None]-2*(kap*bi)[:,None]*T
                Ls=ai[:,None]*Lt+bi[:,None]*Lu
                Lss=ai[:,None]**2*Lt2+2*(ai*bi)[:,None]*Ltu+bi[:,None]**2*Luu
                inn=lambda q,z:np.einsum('ua,uac->uc',q,z)
                k0=bi[:,None]**2*inn(normal,full(2,L))+normal[:,2,None]*(2*bi[:,None]*az(1,Ls)+az(0,Lss))+inn(rv,V0)+inn(ru,U0)
                k1=2*(ai*bi)[:,None]*inn(normal,full(1,L))+2*(ai*normal[:,2])[:,None]*az(0,Ls)+inn(rv,V1)
                k2=ai[:,None]**2*inn(normal,V1)
                kw=.035+.28*np.clip((abs(kap[active])-2.48)/.13,0,1)**2
                if fg is not None:
                    # In the positive component seek two negative curvatures.
                    # In the saddle region allow their radial and angular signs to separate.
                    target=-np.sqrt(abs(fg))*np.ones(len(kap))
                    if fg<0:
                        radial=np.abs(np.cos(theta))>=np.abs(np.sin(theta))
                        target[radial]*=-1
                    kw=np.full(len(active),.28)
                jr=kw[:,None,None]*(k0[active,None,:]*rt[0,ii][None,:,None]+k1[active,None,:]*rt[1,ii][None,:,None]+k2[active,None,:]*rt[2,ii][None,:,None])
                jr=jr.reshape(len(active),len(ix))
                if contacts is not None:
                    deriv=jr/kw[:,None]
                    hot=np.abs(kap[active])>2.27
                    sg=np.sign(kap[active][hot])
                    contacts.add(ix,sg[:,None]*deriv[hot],np.maximum(1/.3833-.00015-abs(kap[active][hot]),2e-7))
                    if fg is not None and fg>1e-12:
                        contacts.add(ix,deriv,np.maximum(-kap[active]-.00015,2e-7),.25)
                excess=kw*np.sign(kap[active])*np.maximum(abs(kap[active])-2.585,0.)
                if fg is not None:excess=kw*(kap[active]-target[active])
                if probe is None:
                    H[np.ix_(ix,ix)]+=jr.T@jr;rhs[ix]-=jr.T@excess
                else:
                    values=[]
                    for _,pos in checked:
                        _,u1,u2,acc0,acc1,acc2=pos;norm=np.cross(u1,u2);norm=norm/np.linalg.norm(norm,axis=1)[:,None]
                        tv=ai[:,None]*u1+bi[:,None]*u2;ta=ai[:,None]**2*acc0+2*(ai*bi)[:,None]*acc1+bi[:,None]**2*acc2
                        values.append(dot(ta,norm)/dot(tv,tv))
                    fd=kw*(values[1]-values[0])[active]/(2*eps);jv=jr@probe.ravel()[ix]
                    checks[1]=max(checks[1],float(np.max(abs(fd-jv))));checks[2]+=len(active)
            # Integrated native-coordinate H2 regularization of the increment.
            # Per-chart material coordinate scale is included in rt.
            if probe is not None:continue
            for i,jj in enumerate(ii):
                for kk in ii[:i+1]:
                    vreg=regularization*len(u)*(rt[0,jj]*rt[0,kk]*(1+kval**4)+2*kval**2*rt[1,jj]*rt[1,kk]+rt[2,jj]*rt[2,kk])
                    H[jj*F.nc+nz,kk*F.nc+nz]+=vreg
                    if kk!=jj:H[kk*F.nc+nz,jj*F.nc+nz]+=vreg
        if probe is not None:return checks
        H.flat[::N+1]+=1e-8*len(self.rows)*len(self.u)
        if F.rim:
            fixed=~F.allowed.ravel()
            H[fixed,:]=0.;H[:,fixed]=0.;H[fixed,fixed]=1.;rhs[fixed]=0.
            if contacts is not None:
                for idx,rows,_,_ in contacts.parts:rows[:,fixed[idx]]=0.
        factor=cho_factor(H,check_finite=False)
        result=cho_solve(factor,rhs,check_finite=False).reshape(c.shape)
        if contacts is not None:
            result,diagnostic=contacts.project(factor,result)
            print(json.dumps(dict(stage='real-position-contact-projection',**diagnostic)),flush=True)
        return result

def write_field(F,c,out):
    old=json.loads((F.graph/'graph.json').read_text());header=json.loads((F.graph/'identity.json').read_text())
    arr=F.raw.copy();height=F.base_height.copy();idx=0
    for j,knots in enumerate(F.xs):
        for t in knots:
            power=F.radial(j,t)@c
            for i,(axis,k) in enumerate(F.channels):
                if F.release and axis==2:height[idx,:,k]+=power[:,i]
                else:arr[idx,axis,:,k]+=power[:,i]
            idx+=1
    out.mkdir(parents=True,exist_ok=True)
    data=arr.astype('<f8').tobytes();delta=c.astype('<f8').tobytes()
    sha,cs=dg(data),dg(delta);header.update(source_controls=cs,sha256=sha)
    (out/'pva.f64le').write_bytes(data);(out/'delta.f64le').write_bytes(delta)
    (out/'identity.json').write_text(json.dumps(header,separators=(',',':'))+'\n')
    old.update(parent=OLD,underlying_table=sha,position_increment=cs,
               new_native_spline=dict(degree=5,radial_controls=F.nb,angular_mode=F.mode,
                                      knots=F.B.t.tolist(),source=dg(Path(__file__).read_bytes())))
    if F.rim:old['inner_rim']='reflection-native-2jet-v1'
    if F.release:
        data_z=height.astype('<f8').tobytes();old['released_height']=dg(data_z)
        (out/'post_height.f64le').write_bytes(data_z)
    payload=(json.dumps(old,separators=(',',':'))+'\n').encode()
    (out/'graph.json').write_bytes(payload)
    return dict(entity=dg(payload),bare=sha,delta=cs)

def main(o):
    global OLD,BARE
    OLD=o.expected_entity;BARE=o.expected_bare
    F=Waist(o.graph,o.band,o.group,o.mode)
    F.release=o.release_height
    if o.free_inner_rim:F.free_inner_rim()
    F.exchange=o.contact_exchange
    if F.height_poly[0] is not None and not F.release:
        raise ValueError('an independently lifted parent requires the physical-height mode')
    A=Grid(F,44,84,.383,.271);B=Grid(F,57,110,.651,.317);H=Grid(F,90,162,.197,.713)
    c=np.zeros((F.nb,F.nc));old=A.gram(c);other=B.gram(c);ind=H.gram(c)
    eps=1e-6
    rng=np.random.default_rng(448)
    d=rng.normal(size=c.shape)*.0001
    if F.rim:d[~F.allowed]=0.
    src=A.rows[len(A.rows)//2]
    j,t,rt,y,_=src
    z=A.physical(y,rt,d,j,t);back=A.physical(y,rt,-d,j,t)
    s1=(z-back)/2
    sm=(A.physical(y,rt,d*eps,j,t)-A.physical(y,rt,-d*eps,j,t))/(2*eps)
    err=float(np.max(abs(s1-sm)));scale=float(np.max(abs(s1)))
    if err>2e-6*(scale+1):raise ArithmeticError('nonlinear graph differential')
    deriv=A.step(c,old['gram'],30,3e-5,probe=d)
    if deriv[0]>2e-6 or deriv[1]>2e-6 or deriv[2]<=0:raise ArithmeticError(('physical Jacobian mismatch',deriv))
    print(json.dumps(dict(stage='compact-position-start',actual_jacobian=deriv,parent=OLD,shape=list(c.shape),grids=[old,other,ind],bilateral=[err,scale])),flush=True)
    o.out.mkdir(parents=True,exist_ok=True)
    hist=[dict(accepted=0,entity=OLD,bare=BARE,delta=json.loads((o.graph/'graph.json').read_text())['position_increment'])]
    for it in range(o.steps):
        best=None
        methods=[(30,3e-5,False),(150,4e-6,False),(12,2e-4,False)]
        if o.polar_trials:methods=[(30,3e-5,True),*methods,(140,8e-6,True)]
        for opt in methods:
            F.polar=opt[2]
            D=A.step(c,old['gram'],opt[0],opt[1])
            for gain in (1.,.5,.25,.1,.04,.015,.006,.002,.0007):
                cc=c+gain*D;q=A.gram(cc)
                if q['gram']>=old['gram'] or q['K']>=1/.3833 or q['D']>=3.833 or q.get('positive_flat_branch',1.)<=0:continue
                r=B.gram(cc)
                if r['gram']>=other['gram'] or r['K']>=1/.3833 or r['D']>=3.833 or r.get('positive_flat_branch',1.)<=0:continue
                value=max(q['gram'],r['gram'])
                if best is None or value<best[0]:
                    z=H.gram(cc)
                    if z['gram']<ind['gram'] and z['K']<1/.3833 and z['D']<3.833 and z.get('positive_flat_branch',1.)>0:
                        best=(value,cc,q,r,z,opt,gain)
            if best and best[0]<.975*max(old['gram'],other['gram']):break
        if best is None:break
        _,c,old,other,ind,opt,gain=best
        rec=write_field(F,c,o.out/('step-'+str(it+1)))
        hist.append(dict(accepted=it+1,**rec))
        print(json.dumps(dict(stage='actual-compact-position-step',accepted=it+1,**rec,grids=[old,other,ind],parameters=[opt,gain])),flush=True)
    (o.out/'actual-position-records.json').write_text(json.dumps(hist)+'\n')

if __name__=='__main__':
    p=argparse.ArgumentParser();p.add_argument('graph',type=Path);p.add_argument('band',type=Path);p.add_argument('out',type=Path)
    p.add_argument('--group',type=int,default=6);p.add_argument('--mode',type=int,default=8);p.add_argument('--steps',type=int,default=6)
    p.add_argument('--release-height',action='store_true');p.add_argument('--contact-exchange',action='store_true');p.add_argument('--polar-trials',action='store_true');p.add_argument('--free-inner-rim',action='store_true')
    p.add_argument('--expected-entity',default=OLD);p.add_argument('--expected-bare',default=BARE)
    main(p.parse_args())
