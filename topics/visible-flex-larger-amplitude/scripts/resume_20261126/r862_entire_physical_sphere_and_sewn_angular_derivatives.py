#!/usr/bin/env python3
"""Actual angular periodic physical fields and both metric components, including cutoffs and complete signed cap jets."""
import numpy as np
from scipy.interpolate import CubicSpline
from r742_tilted_disk_two_jets import J,unary,gather
from r846_two_compressing_caps_and_closed_waist import bind_reference
bind_reference()
from r810_preloaded_central_and_full_sewing import initial_jets
from r813_c2_sewn_sphere_from_stress import weights,values
from r862_true_caps_and_both_concave_port_fans import ref,EY
from r859_r862_true_unit_meridian_and_spatial_moments import C,norm,sections,scaled


def periodic(s,P,v):
    return CubicSpline(np.r_[s,P],np.concatenate((v,v[:1]),axis=0),bc_type='periodic',axis=0)


def chain(F,X):
    # F is the physical cap two-jet in Cartesian x,z; X is the true original surface chart six-jet.
    f,fx,fz,fxx,fxz,fzz=np.moveaxis(F,-2,0)
    xx=X[...,0];zz=X[...,2]
    def d(i):return scaled(xx[...,i],fx)+scaled(zz[...,i],fz)
    def dd(i,j,k):
        return d(k)+scaled(xx[...,i]*xx[...,j],fxx)+scaled(xx[...,i]*zz[...,j]+zz[...,i]*xx[...,j],fxz)+scaled(zz[...,i]*zz[...,j],fzz)
    return np.stack((f,d(1),d(2),dd(1,1,3),dd(1,2,4),dd(2,2,5)),axis=-2)


class Guide:
    def __init__(self,c):
        self.c=c;self.phase=c.time;self.Y0=c.Y;self.order=c.order
    def physical(self,x,y,z):
        xx,zz=np.broadcast_arrays(x.v,z.v);sg=1 if np.mean(y.v)>0 else -1;f=self.c.field(xx,zz,sg)
        a=np.stack([np.broadcast_to(k,xx.shape) for k in x.parts()],axis=-1)
        b=np.stack([np.broadcast_to(k,xx.shape) for k in z.parts()],axis=-1)
        X=np.stack((a,np.zeros_like(a),b),axis=-1);v=chain(f,X)
        return tuple(J(*(v[...,i,j] for i in range(6))) for j in range(3))


def jet(x):
    return J(*(x[...,i] for i in range(6)))


def parts(x,shape):
    return np.stack([np.broadcast_to(a,shape) for a in x.parts()],axis=-1)


def smoothj(x):
    v=np.clip(x.v,0,1)
    return unary(x,ref.smooth(v),ref.smoothp(v),60*v*(1-v)*(1-2*v))


class Base:
    def __init__(self,paths):
        self.g=paths.g;self.cap=paths.cap
    def factors(self,s):
        q,t,j,k,_=sections(s,self.g.o);x=J(q[:,0],s=t[:,0],ss=k*j[:,0])
        z=smoothj((x+.016)/.016)*smoothj((.116-x)/.016)*(q[:,2]>0)
        a=unary(x,abs(x.v),np.sign(x.v),0*x.v)
        return z,smoothj((1.39-a)/.035)*(1-z)
    def signed(self,s,w):
        o=self.g.o;c=self.cap;sh=s.shape;z,mask=self.factors(s);out=np.empty(sh+(6,3))
        for sg,which in ((0,abs(w)<=ref.B),(-1,w < -ref.B),(1,w>ref.B)):
            if not np.any(which):continue
            a=s[which];v=w[which];zz=J(*(np.broadcast_to(k,sh)[which] for k in z.parts()))
            y=J(v,a=1.);u=sg*y-ref.B if sg else y
            pre=ref.ref('center' if not sg else 'round'+('+' if sg>0 else '-'),J(a,s=1.),u,o)
            F=gather(pre,len(a));x=F[:,0,0];pix=F[:,0,2]
            if sg:
                one=chain(c.field(x,pix,sg),F);p,d=ref.mer(u,o)
                angle,curv,_=ref.alpha(u.v);cs=np.cos(angle);sn=np.sin(angle);ca=np.hypot(cs,c.b*sn)
                P=unary(u,c.profile(u.v)[1],ca,-c.a*c.a*cs*sn*curv/np.maximum(ca,1e-14))
                val=sg*(p-(c.Y-ref.B))+sg*zz*(P-c.pt-c.b*(d-c.dt)-p+(c.Y-ref.B))
                one[:,:,1]+=parts(val,a.shape)
            else:
                p=chain(c.field(x,pix,1),F);m=chain(c.field(x,pix,-1),F)
                h=smoothj((y+ref.B)/(2*ref.B))
                one=np.stack([parts(jet(m[:,:,k])+h*(jet(p[:,:,k])-jet(m[:,:,k])),a.shape) for k in range(3)],axis=-1)
                val=y-(2*h-1)*c.Y+zz*(2*h-1)*(c.Y-ref.B-c.pt+c.b*c.dt)
                one[:,:,1]+=parts(val,a.shape)
            out[which]=one
        return out,parts(mask,sh)


class Surface:
    def __init__(self,paths,word):
        self.p=paths;self.g=g=paths.g;self.cap=paths.cap
        p,v,self.report=paths.solve(word);self.base=Base(paths);self.schema=None
        a=np.gradient(v,g.w,axis=1,edge_order=2);a[:,0]=paths.rim[0][2];a[:,-1]=paths.rim[1][2]
        if not hasattr(paths,'carrier'):
            ss,ww=np.meshgrid(g.s,g.w,indexing='ij');pieces=[];ms=[]
            for j in range(0,ss.size,512):
                sl=slice(j,j+512);b,m=self.base.signed(ss.ravel()[sl],ww.ravel()[sl]);pieces.append(b);ms.append(m)
            paths.carrier=np.concatenate(pieces).reshape(ss.shape+(6,3));paths.mask=np.concatenate(ms).reshape(ss.shape+(6,))
        K=paths.carrier;m=paths.mask[:,:,0,None];raw=np.stack((p,v,a),axis=2)
        d=raw-K[:,:,[0,2,5]];edges=np.concatenate((d[:,0],d[:,-1]),axis=1)
        self.edge_words=np.linalg.norm(edges,axis=-1).max(axis=0)
        w=(g.w+C)/(2*C)
        cut=np.stack([np.einsum('wf,sfk->swk',weights(w,2*C,k),edges) for k in (0,1,2)],axis=2)
        self.delta=d-cut;self.delta[:,[0,-1]]=0.
        final=K[:,:,[0,2,5]]+m[:,:,None,:]*self.delta
        self.P,self.V,self.A=np.moveaxis(final,2,0)
        u=np.maximum(abs(g.w)-ref.B,0.);ang=ref.alpha(u)[0]
        self.U=1-g.sk[:,None]*ref.mer(J(u),g.o)[1].v[None,:];self.Uw=-g.sk[:,None]*np.sign(g.w)*np.sin(ang)
        # Differentiate the actual global angular interpolation including the smooth known-domain masks.
        dcur=periodic(g.s,g.P,self.delta);dd=dcur(g.s,1);ddd=dcur(g.s,2)
        mm=paths.mask;dm=mm[:,:,1,None];dmm=mm[:,:,3,None]
        self.S=K[:,:,1]+m*dd[:,:,0]+dm*self.delta[:,:,0]
        self.SS=K[:,:,3]+m*ddd[:,:,0]+2*dm*dd[:,:,0]+dmm*self.delta[:,:,0]
        self.SW=K[:,:,4]+m*dd[:,:,1]+dm*self.delta[:,:,1]
        self.node=np.stack((self.P,self.S,self.V,self.SS,self.SW,self.A),axis=2)
        self.cut=cut
    def prep(self):
        if self.schema is not None:return
        g=self.g;d=self.delta;l=np.diff(g.w)[None,:,None]
        cells=np.diff(d[:,:,0],axis=1);tiny=np.diff(g.w)<1e-4
        carrier=self.p.carrier[:,:,[0,2,5]]+self.cut
        dq=l*(carrier[:,:-1,1]+carrier[:,1:,1])/2+l*l*(carrier[:,:-1,2]-carrier[:,1:,2])/12
        cells[:,tiny]=(self.report['cell_displacement']-dq)[:,tiny]
        rp=cells-l*d[:,:-1,1]-.5*l*l*d[:,:-1,2]
        rv=d[:,1:,1]-d[:,:-1,1]-l*d[:,:-1,2];ra=np.diff(d[:,:,2],axis=1)
        nodes=np.concatenate((d[:,:-1],np.stack((rp,rv,ra),axis=2)),axis=2)
        self.schema=periodic(g.s,g.P,nodes).c
    def body(self,s,w):
        self.prep();g=self.g;s=np.mod(s,g.P);i=np.searchsorted(g.s,s,'right')-1
        j=np.clip(np.searchsorted(g.w,w,'right')-1,0,len(g.w)-2)
        l=g.w[j+1]-g.w[j];d=w-g.w[j];v=d/l;ds=s-g.s[i];cc=self.schema[:,i,j];out=[]
        for k,h in ((0,0),(1,0),(0,1),(2,0),(1,1),(0,2)):
            y=values(cc,ds,k);b=y[:,0]+scaled(d,y[:,1])+.5*scaled(d*d,y[:,2]) if h==0 else (y[:,1]+scaled(d,y[:,2]) if h==1 else y[:,2])
            out.append(b+np.einsum('ni,nik->nk',weights(v,l,h)[:,3:],y[:,3:]))
        delta=np.stack(out,axis=1);base,m=self.base.signed(s,w);mj=jet(m)
        return base+np.stack([parts(mj*jet(delta[:,:,k]),s.shape) for k in range(3)],axis=-1)
    def field(self,ch,s,u):
        s=np.asarray(s);u=np.asarray(u);F=initial_jets(ch,s,u,self.g.o,False)
        if self.cap.time==0:return F
        sg=1 if ch.endswith('+') else -1
        if ch.startswith(('disk','normal')):return chain(self.cap.field(F[:,0,0],F[:,0,2],sg),F)
        w=u if ch=='center' else sg*(ref.B+u);lip=(abs(w)>=C-2e-15);out=F.copy()
        if np.any(lip):
            f=F[lip];out[lip]=chain(self.cap.field(f[:,0,0],f[:,0,2],sg),f)
        use=~lip
        if np.any(use):
            signs=np.array([1,1,sg,1,sg,1]) if ch!='center' else np.ones(6)
            out[use]=self.body(s[use],w[use])*signs[None,:,None]
        return out
