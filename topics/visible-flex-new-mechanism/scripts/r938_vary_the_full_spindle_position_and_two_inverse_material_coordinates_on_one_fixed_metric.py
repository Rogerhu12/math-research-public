"""A position in physical coordinates and an invertible pair of material coordinates."""
from fractions import Fraction
import numpy as np
from scipy.interpolate import BSpline
import r938_release_both_interior_spindle_mirrors_while_filtering_only_the_difference_from_the_two_true_rims as rel

ORD=rel.ORD
Q=np.pi/2


class Radius:
    def __init__(self,exact):
        self.knots=np.array(exact.knots,dtype=float)
        self.c=np.array(exact.coefficients,dtype=float)
        self.v=self.c[:,1:]*np.arange(1,self.c.shape[1])[None,:]/np.diff(self.knots)[:,None]
    def __call__(self,s):
        if np.min(s)<0 or np.max(s)>self.knots[-1]:
            raise ValueError('Inverse label traveled outside the fixed meridian')
        j=np.searchsorted(self.knots[1:],s,side='right').clip(max=len(self.c)-1)
        z=(s-self.knots[j])/(self.knots[j+1]-self.knots[j])
        def eval_poly(c):
            val=np.zeros_like(z)
            for a in c.T[::-1]:val=val*z+a[j]
            return val
        return eval_poly(self.c),eval_poly(self.v)


class Labels:
    """Dimensionless radial displacement and physical angular displacement on the periodic strip."""
    def __init__(self,L,breaks,modes):
        self.L=L;self.spline=rel.radial_space(1.,breaks)
        self.m=np.arange(modes);self.k=np.stack((2*self.m,2*(self.m+1)),axis=1)
        self.norm=np.array([L,1.]);self.nrad=self.spline.c.shape[1]
        self.shape=(self.nrad,modes,2);self.n=np.prod(self.shape)
    def factors(self,t,alpha):
        rr=[self.spline(t/self.L,nu=i)/self.L**i for i in range(3)]
        aa=[]
        for j in range(3):
            phase=alpha[:,None,None]*self.k+j*Q
            aa.append(np.stack((np.cos(phase[:,:,0]),np.sin(phase[:,:,1])),axis=-1)*self.k**j*self.norm)
        return rr,aa
    def jet(self,t,alpha,z,paired=False):
        r,a=self.factors(t,alpha);c=z.reshape(self.shape)
        sub='nr,rkc,nkc->nc' if paired else 'nr,rkc,ukc->nuc'
        V=np.stack([np.einsum(sub,r[i],c,a[j],optimize=True) for i,j in ORD])
        V[0,...,0]+=(t if paired else t[:,None]);V[0,...,1]+=(alpha if paired else alpha[None,:])
        V[1,...,0]+=1;V[2,...,1]+=1
        return V
    def bound(self,z,exact=False):
        # In (t/L,alpha), max row sum <1 implies global injectivity on the lifted strip.
        # Each spline derivative is a convex combination of its derivative control points.
        arr=z.reshape(self.shape)
        if exact:arr=np.vectorize(Fraction.from_float,otypes=[object])(arr)
        c=np.pad(arr,((3,3),(0,0),(0,0)))
        knots=self.spline.t
        if exact:knots=np.array(list(map(Fraction.from_float,knots)),dtype=object)
        width=(knots[4:-1]-knots[1:-4])
        derivative=3*(c[1:]-c[:-1])/width[:,None,None]
        a=np.max(np.sum(np.abs(derivative),axis=1),axis=0)
        b=np.max(np.sum(abs(c)*(self.k.astype(object) if exact else self.k),axis=1),axis=0)
        return max(a+b)
    def invert(self,s,u,z):
        t=s.copy();a=u.copy()
        for _ in range(45):
            V=self.jet(t,a,z,True);err=V[0]-np.stack((s,u),axis=-1)
            if np.max(abs(err))<1e-13:break
            J=np.stack((V[1],V[2]),axis=-1)
            step=np.linalg.solve(J,err[...,None])[...,0]
            t=np.clip(t-step[:,0],0,self.L);a-=step[:,1]
        V=self.jet(t,a,z,True)
        if np.max(abs(V[0]-np.stack((s,u),axis=-1)))>2e-12:raise ValueError('Failed to invert the same two labels')
        return t,a,V


def material_six(W,V):
    # dX = dX_material d(labels). Also subtract the Hessians of each label before pulling back.
    J=np.stack((V[1],V[2]),axis=-1);Ji=np.linalg.inv(J)
    X1=np.stack((W[1],W[2]),axis=-1)@Ji
    un=[]
    for k in (3,4,5):un.append(W[k]-np.einsum('...ci,...i->...c',X1,V[k]))
    B=np.stack((un[0],un[1],un[1],un[2]),axis=-1).reshape((*un[0].shape,2,2))
    A=Ji.swapaxes(-1,-2)[...,None,:,:]@B@Ji[...,None,:,:]
    return np.stack((W[0],X1[...,0],X1[...,1],A[...,0,0],A[...,0,1],A[...,1,1]))


class Coupled:
    def __init__(self,shape,labels,radius):
        self.shape,self.labels,self.radius=shape,labels,radius
        self.n=shape.n+labels.n;self.s,self.u=shape.s,shape.u
        self.fact=labels.factors(self.s,self.u)
    def inspect(self,z,R,rows,op):
        body=self.shape;y=z[:body.n];zz=z[body.n:];labels=self.labels
        bound=float(labels.bound(zz))
        if bound>=op['inverse_limit']:return dict(regular=False,register_bound=bound),None,None
        stat,sys,W=body.inspect(y,R,rows,op)
        if not stat.get('regular'):return stat,None,W
        V=labels.jet(self.s,self.u,zz);p,v=self.radius(V[0,...,0])
        J=np.stack((V[1],V[2]),axis=-1);M=J.copy();M[...,1,:]*=p[...,None]
        H=M.swapaxes(-1,-2)@M
        DX=np.stack((W[1],W[2]),axis=-1);I=DX.swapaxes(-1,-2)@DX
        Linv=np.linalg.inv(np.linalg.cholesky(H))
        vals,vec=np.linalg.eigh(Linv@I@Linv.swapaxes(-1,-2));rays=Linv.swapaxes(-1,-2)@vec
        def loc(q):
            i,j=np.unravel_index(np.argmax(q),q.shape)
            return dict(value=float(q[i,j]),s=float(V[0,i,j,0]),u=float(V[0,i,j,1]%(2*np.pi)),
                        physical_t=float(self.s[i]),physical_azimuth=float(self.u[j]))
        stats=[];L=[];rhs=[];tags=[]
        if rows:
            A,b,old=sys;keep=np.array([w!='metric' for w in old])
            L.append(np.pad(A[keep],((0,0),(0,labels.n))));rhs.append(b[keep]);tags.extend(q for q in old if q!='metric')
        for k,sg in ((0,-1),(1,1)):
            q=sg*(vals[...,k]-1);stats.append(loc(q))
            if not rows:continue
            ids=rel.real.highest(q,op['spectral_rows']);i,j=np.unravel_index(ids,q.shape)
            ray=rays[i,j,:,k];t=ray[:,0];u=ray[:,1]
            tang=DX[i,j]@ray[...,None];tang=tang[...,0]
            weight=np.zeros((len(ids),6,3))
            weight[:,1]=2*sg*t[:,None]*tang;weight[:,2]=2*sg*u[:,None]*tang
            mat=body.rows(ids,weight)
            f=(J[i,j]@ray[...,None])[...,0];ss=p[i,j];dp=v[i,j]
            rr,aa=self.fact
            def coeff(x,h):
                return rr[x][i,:,None,None]*aa[h][j,None,:,:]
            dpos=coeff(0,0);dvec=t[:,None,None,None]*coeff(1,0)+u[:,None,None,None]*coeff(0,1)
            w=np.stack((2*f[:,0],2*ss**2*f[:,1]),axis=-1)
            lh=dvec*w[:,None,None,:];lh[...,0]+=2*(ss*dp*f[:,1]**2)[:,None,None]*dpos[...,0]
            lh*=(-sg*vals[i,j,k])[:,None,None,None]
            L.append(np.column_stack((mat,lh.reshape(len(i),-1))));rhs.append(q[i,j]);tags.extend(['metric']*len(i))
        # Canonical material spectral components throughout the independently grown material grid.
        Mi=np.linalg.inv(M);G=Mi.swapaxes(-1,-2)@I@Mi
        stat.update(metric=stats,register_bound=bound,register_min_determinant=float(np.min(np.linalg.det(J))),
                    E=loc(abs(G[...,0,0]-1)),F=loc(abs(G[...,0,1])),G=loc(abs(G[...,1,1]-1)),
                    minimum_material_area_ratio=float(np.sqrt(np.min(vals[...,0]*vals[...,1]))))
        return stat,((np.vstack(L),np.concatenate(rhs),tags) if rows else None),W
