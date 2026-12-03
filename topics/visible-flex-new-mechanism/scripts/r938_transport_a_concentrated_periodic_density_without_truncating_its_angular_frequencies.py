"""Positive branchwise angular transport by exact polynomial integration on a nonuniform circle."""
from math import comb
import numpy as np
from scipy.interpolate import BPoly, PPoly
from scipy.special import roots_legendre

PER=np.pi
GAMMA=.125
CM=GAMMA+2*PER
XF,WF=roots_legendre(7)
XL,_=roots_legendre(6)
LX=np.polynomial.legendre.legvander(XL,5)
LXINV=np.linalg.inv(LX)


def normcap(z):
    """A compact positive piecewise cubic on [gamma,gamma+4pi]."""
    q=np.minimum((z-GAMMA)/PER,(GAMMA+4*PER-z)/PER)
    return (np.maximum(q,0.)**3-4*np.maximum(q-1,0.)**3)/(6*PER)


def endpoint_weights(lo,hi,z):
    return .5*((hi-lo)[...,None]*z+(hi+lo)[...,None])


class MomentTree:
    """Six weights per cell integrate each degree-five test against three source fields."""
    def __init__(self,nodes,jet):
        nodes=np.asarray(nodes)
        if nodes[0]!=0 or abs(nodes[-1]-PER)>2e-13 or np.min(np.diff(nodes))<=0:
            raise ValueError('Bad periodic source partition')
        poly=BPoly.from_derivatives(nodes,list(jet))
        # The derivative of alpha+F has a positive Bernstein control polygon.
        self.minimum=float(np.min(1+poly.derivative().c))
        if not self.minimum>0:raise ValueError('Nonpositive Hermite density coefficients')
        self.poly=PPoly.from_bernstein_basis(poly)
        self.dpoly=self.poly.derivative()
        self.prim=self.poly.antiderivative()
        self.drift=float(self.prim(PER)-self.prim(0))
        if abs(self.drift)>2e-10:raise ValueError('Nonzero mean periodic primitive')
        self.nodes=nodes
        n=len(nodes)-1;nl=1<<(n-1).bit_length()
        lo=np.full(nl,PER);hi=lo.copy();lo[:n]=nodes[:-1];hi[:n]=nodes[1:]
        zz=endpoint_weights(lo,hi,XF)
        vals=self.functions(zz)
        li=np.polynomial.legendre.legvander(XF,5)@LXINV
        weights=.5*(hi-lo)[:,None,None]*np.einsum('ngd,g,gk->nkd',vals,WF,li)
        self.levels=[(lo,hi,weights)]
        while len(lo)>1:
            l,r=lo[::2],hi[1::2]
            pts=endpoint_weights(lo,hi,XL)
            cen=.5*(l+r);width=r-l
            arg=2*(pts-np.repeat(cen,2)[:,None])/np.repeat(np.where(width>0,width,1),2)[:,None]
            interp=np.polynomial.legendre.legvander(arg,5)@LXINV
            w=np.einsum('nkd,nkj->njd',weights,interp)
            weights=w[::2]+w[1::2]
            lo,hi=l,r
            self.levels.append((lo,hi,weights))

    def functions(self,z):
        return np.stack((self.poly(z),1+self.dpoly(z),self.prim(z)-z*self.drift/PER),axis=-1)

    def query(self,t,angle):
        """Return W-xi, W_t, J, Q, Q_xi, and the odd primitive of Q-t."""
        t,angle=np.broadcast_arrays(t,angle)
        shape=t.shape;t=t.ravel();angle=angle.ravel()
        ans=np.zeros((len(t),6));ans[:,3]=t
        a=np.mod(angle,PER);start=t<=0;end=t>=1
        if start.any():
            b=self.functions(a[start]);ans[start,0]=b[:,0];ans[start,2]=b[:,1]
        ans[end,2]=1
        tiny=np.where((t>0)&(t<1e-7))[0]
        # Avoid division by a very small physical angle span. Split the
        # Gaussian rule at each source-polynomial knot actually crossed.
        for i in tiny:
            for sign in (-1,1):
                aa=a[i];dt=t[i]
                pts=[GAMMA+k*PER for k in range(5)]
                lo=min(aa+sign*dt*pts[0],aa+sign*dt*pts[-1])
                hi=max(aa+sign*dt*pts[0],aa+sign*dt*pts[-1])
                for period in range(int(np.floor(lo/PER)),int(np.floor(hi/PER))+1):
                    l=lo-period*PER;r=hi-period*PER
                    knots=self.nodes[np.searchsorted(self.nodes,l):np.searchsorted(self.nodes,r,side='right')]
                    pts.extend((knots+period*PER-aa)/(sign*dt))
                cuts=np.unique(np.clip(pts,GAMMA,GAMMA+4*PER))
                c=endpoint_weights(cuts[:-1],cuts[1:],XF)
                ff,jj,pp=np.moveaxis(self.functions(np.mod(aa+sign*dt*c,PER)),-1,0)
                w=np.diff(cuts)[:,None]*WF*normcap(c)/(4*CM)
                ans[i]+=np.array([np.sum(w*c*ff),sign*np.sum(w*c*c*jj),np.sum(w*c*jj),
                         sign*np.sum(w*ff),sign*np.sum(w*jj),sign*np.sum(w*pp)])
        active=np.where((t>=1e-7)&~end)[0]
        for jj in np.array_split(active,max(1,(len(active)+1023)//1024)):
            if len(jj):
                ans[jj]+=self.chunk(t[jj],a[jj])
        return ans.reshape(shape+(6,))

    def chunk(self,t,a):
        out=np.zeros((len(t),6))
        for sign in (-1,1):
            def add(ids,y,weights,center):
                speed=sign*(y-center[:,None])/t[ids,None]
                base=normcap(speed)/(2*CM*t[ids,None])
                cf=base*speed
                f,df,p=np.moveaxis(weights,-1,0)
                out[ids]+=np.stack((np.sum(cf*f,axis=1),sign*np.sum(cf*speed*df,axis=1),
                   np.sum(cf*df,axis=1),sign*np.sum(base*f,axis=1),
                   sign*np.sum(base*df,axis=1),sign*np.sum(base*p,axis=1)),axis=1)

            def part(ids,l,r,center):
                good=r>l
                if not good.any():return
                ids,l,r,center=ids[good],l[good],r[good],center[good]
                y=endpoint_weights(l,r,XF)
                wg=self.functions(y)*((r-l)[:,None]*WF[None,:]/2)[:,:,None]
                add(ids,y,wg,center)

            def stretch(ids,l,r,turn):
                good=r>l
                if not good.any():return
                ids,l,r,turn=ids[good],l[good],r[good],turn[good]
                center=a[ids]-turn*PER;n=len(self.nodes)-1
                L=np.clip(np.searchsorted(self.nodes,l,side='right')-1,0,n-1)
                R=np.clip(np.searchsorted(self.nodes,r,side='left')-1,0,n-1)
                part(ids,l,np.minimum(r,self.nodes[L+1]),center)
                other=R>L
                part(ids[other],self.nodes[R[other]],r[other],center[other])
                L=L+1
                for lo,hi,wg in self.levels:
                    if not np.any(R>L):break
                    for left in (True,False):
                        mask=(R>L)&(((L if left else R)%2)==1)
                        if not mask.any():continue
                        ix=L[mask] if left else R[mask]-1
                        y=endpoint_weights(lo[ix],hi[ix],XL)
                        add(ids[mask],y,wg[ix],center[mask])
                        if left:L[mask]+=1
                        else:R[mask]-=1
                    L=L//2;R=R//2

            ids=np.arange(len(t))
            for k in range(4):
                y0=a+sign*t*(GAMMA+k*PER);y1=a+sign*t*(GAMMA+(k+1)*PER)
                lo=np.minimum(y0,y1);hi=np.maximum(y0,y1)
                turn=np.floor(lo/PER).astype(int);ls=lo-turn*PER;rs=hi-turn*PER
                stretch(ids,np.clip(ls,0,PER),np.clip(rs,0,PER),turn)
                cross=rs>PER
                if cross.any():
                    stretch(ids[cross],np.zeros(cross.sum()),np.clip(rs[cross]-PER,0,PER),turn[cross]+1)
        return out


def theta_values(wa,bd,a,source):
    if source=='waist':
        w,wp,wpp,_=wa.inverse(a)
        return w,wp,wpp
    if source=='uniform':
        return 0*a,0*a,0*a
    return tuple((np.sin(a[:,None]*bd.k+i*np.pi/2)*bd.k**i)@bd.c[:,0] for i in range(3))


class ReceiverData:
    """Three prescribed odd primitives and their derivatives from the actual Cartesian rim."""
    def __init__(self,wa,bd):
        self.wa=wa;self.bd=bd;self.vb=float(bd.cap.v)
        self.trees={}
        self.source_read={}

    def captraces(self,a):
        return tuple((np.sin(a[:,None]*self.bd.k+i*np.pi/2)*self.bd.k**i)@self.bd.c for i in range(3))

    def frac(self,v):
        return max(0.,min(v/self.vb,(1-v)/(1-self.vb)))

    def tree(self,dq,source):
        key=(float(dq),source)
        if key in self.trees:return self.trees[key]
        if dq==0 and source=='uniform':
            self.trees[key]=None
            return None
        wa=self.wa
        for count in (193,385,769,1537):
            uq=np.unique(np.r_[np.linspace(0,np.pi/2,count),np.asarray(wa.cuts)/(2.56/np.pi)])
            corners=np.unique(np.clip((np.asarray(wa.cuts)[:,None]+np.linspace(-.016,.016,85)).ravel()/(2.56/np.pi),0,np.pi/2))
            a=np.unique(np.clip(np.r_[np.linspace(0,np.pi/2,count),wa.material(np.r_[uq,corners])[0]],0,np.pi/2))
            a=a[np.r_[True,np.diff(a)>3e-12]];a[0]=0.;a[-1]=np.pi/2
            u,du,ddu=theta_values(wa,self.bd,a,source)
            q0,q1,q2=self.captraces(a);pr=q0[:,2];dpr=q1[:,2];ddpr=q2[:,2]
            xi=a+dq*pr;q=1+dq*dpr
            if np.min(q)<=0:raise ValueError('Terminal height secant density failed')
            xip=1+du
            jet=np.column_stack((u-dq*pr,xip/q-1,(ddu*q-xip*dq*ddpr)/q**3))
            xi[0]=0.;xi[-1]=np.pi/2;jet[[0,-1],0]=0;jet[[0,-1],2]=0
            nodes=np.r_[xi,PER-xi[-2::-1]]
            table=np.vstack((jet,jet[-2::-1]*[-1,1,-1]))
            try:tree=MomentTree(nodes,table)
            except ValueError as exc:
                if 'Hermite density' not in str(exc) or count==1537:raise
                continue
            ah=(3*a[:-1]+a[1:])/4
            u0,d0,d1=theta_values(wa,self.bd,ah,source)
            p0,p1,p2=self.captraces(ah)
            xh=ah+dq*p0[:,2];qh=1+dq*p1[:,2]
            target=np.stack((u0-dq*p0[:,2],(1+d0)/qh-1,(d1*qh-(1+d0)*dq*p2[:,2])/qh**3))
            actual=np.stack((tree.poly(xh),tree.dpoly(xh),tree.dpoly(xh,1)))
            self.source_read[str(key)]=dict(cells=len(nodes)-1,density_bernstein_min=tree.minimum,
                centered_primitive_drift=tree.drift,held_F_Fxi_Fxixi_errors=np.max(abs(actual-target),axis=1).tolist())
            self.trees[key]=tree;return tree
        raise ValueError('Could not build strictly increasing angular source')

    def half(self,dq,source,t,xi):
        tree=self.tree(dq,source)
        u,v=np.broadcast_arrays(t,xi)
        if tree is None:
            out=np.zeros(u.shape+(6,));out[...,2]=1;out[...,3]=u
            return out,1.
        return tree.query(u,v),tree.minimum
