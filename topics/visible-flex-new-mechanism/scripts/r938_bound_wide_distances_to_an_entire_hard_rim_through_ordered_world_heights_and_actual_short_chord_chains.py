"""Bound distances to the entire lower rim by ordered world-height layers and actual short chord chains."""
import numpy as np
from scipy.spatial.distance import cdist

def chord_chains(X,r):
    # The plate rows are physical vertices. The short full-surface path may leave the annulus.
    parents=[];cost=np.zeros(len(X[0]))
    for a,b in zip(X[:-1],X[1:]):
        chord=cdist(a,b);good=chord<2*r
        val=np.full(chord.shape,np.inf)
        val[good]=2*r*np.arcsin(chord[good]/(2*r))
        val+=cost[:,None];idx=val.argmin(axis=0);cost=val[idx,np.arange(len(idx))];parents.append(idx)
    if not np.all(np.isfinite(cost)):raise ValueError('The measured radius does not join each upper ring point')
    def back(j):
        path=[int(j)]
        for q in reversed(parents):path.append(int(q[path[-1]]))
        return path[::-1]
    return cost,back

class PathRows:
    def __init__(self,space,layout):
        nx,nu,shift=layout;self.u=(np.arange(nu)+shift)*2*np.pi/nu
        l=space.world.P.material(self.u)[0][0,0];q=space.world.Q.material(self.u)[0][0,0]
        x=np.linspace(0,1,nx);self.x=x
        self.ph=l+x[:,None]*np.angle(np.exp(1j*(q-l)))
        self.rows=[space.prepare(np.full_like(self.u,t),ph) for t,ph in zip(x,self.ph)]
        self.space=space
    def read(self,p,r,diff):
        X=[];cols=[]
        for row in self.rows:
            raw=self.space.apply(row,p,diff)
            if diff:
                f,c=raw;cols.append(c[:,0])
            else:f=raw
            X.append(f[0])
        X=np.stack(X);cost,back=chord_chains(X,r)
        j0=int(cost.argmin());j1=int(cost.argmax());a=back(j0);b=back(j1)
        info=dict(low=float(cost[j0]),high=float(cost[j1]),spread=float(cost[j1]-cost[j0]),
                  lower_chain=a,upper_chain=b,material_angles=[float(self.u[j0]),float(self.u[j1])])
        if not diff:return info,None
        def variation(path):
            ids=np.arange(len(X));z=X[ids,path];dz=np.stack([c[:,j] for c,j in zip(cols,path)],axis=1)
            D=np.diff(z,axis=0);dist=np.linalg.norm(D,axis=1)
            if min(dist)<=1e-10:raise ValueError('Coincident vertices in an active length derivative')
            unit=D/(dist*np.sqrt(1-(dist/(2*r))**2))[:,None]
            return np.einsum('ki,pki->p',unit,np.diff(dz,axis=1))
        return info,variation(b)-variation(a)

def box_distance(alo,ahi,blo,bhi):
    v=np.maximum(np.maximum(alo[:,None]-bhi[None],blo[None]-ahi[:,None]),0.)
    return np.sqrt(np.einsum('ijk,ijk->ij',v,v))

def slab(X,z,e):
    # Intersect each closed triangle with both slab planes before taking its horizontal box.
    n,m=X.shape[:2];nxt=np.roll(X,-1,axis=1)
    low=np.full((m,2),np.inf);high=np.full((m,2),-np.inf)
    for a,b,c in ((X[:-1],X[1:],nxt[1:]),(X[:-1],nxt[1:],nxt[:-1])):
        values=(a,b,c)
        for v in values:
            ok=abs(v[:,:,2]-z)<=e
            low=np.minimum(low,np.where(ok[:,:,None],v[:,:,:2],np.inf).min(axis=0))
            high=np.maximum(high,np.where(ok[:,:,None],v[:,:,:2],-np.inf).max(axis=0))
        for i,j in ((0,1),(0,2),(1,2)):
            v,w=values[i],values[j];D=w-v;den=D[:,:,2]
            for h in (z-e,z+e):
                with np.errstate(divide='ignore',invalid='ignore'):
                    t=(h-v[:,:,2])/den
                ok=(t>=0)&(t<=1);point=v[:,:,:2]+np.where(ok,t,0.)[:,:,None]*D[:,:,:2]
                low=np.minimum(low,np.where(ok[:,:,None],point,np.inf).min(axis=0))
                high=np.maximum(high,np.where(ok[:,:,None],point,-np.inf).max(axis=0))
    ok=np.all(np.isfinite(low),axis=1)&np.all(np.isfinite(high),axis=1)
    if not ok.any():raise ValueError('Height has no possible passage through the body')
    return np.column_stack((low[ok]-e,np.full(sum(ok),z))),np.column_stack((high[ok]+e,np.full(sum(ok),z))),np.flatnonzero(ok)

def screen(X,r,p0,p1,H,levels,eps):
    # The marked u grids are uniform on both edges. The conditional metric bound pays for each whole hard arc.
    n,m=X.shape[:2];u=np.arange(m);diagonal=np.linalg.norm(X[:-1]-np.roll(X[1:],-1,axis=1),axis=2)
    d=max(diagonal.max(),np.linalg.norm(np.diff(X,axis=0),axis=2).max(),np.linalg.norm(X-np.roll(X,-1,axis=1),axis=2).max())
    short=2*np.pi*np.sqrt(1+eps)*np.array([p0,p1])/m
    if d>=r or max(short)>=r:raise ValueError('The triangle or a hard boundary arc is too long for a hypothetical tube')
    e=d*d/(3*(r+np.sqrt(r*r-d*d/3)));buffer=max(e,*short)+4e-10
    if X[:,:,2].min()+H<=buffer:raise ValueError('The hard-anchored annulus projection may contain the lower pole')
    zlo=X[0,:,2].max()+2*buffer;zhi=X[-1,:,2].min()-2*buffer
    if zlo>=zhi:raise ValueError('The two mouths have no separating horizontal slab')
    Z=np.linspace(zlo,zhi,levels)
    # Cover each point of the lower curve by a true end node and the half arc length.
    lo=X[0]-short[0]/2-4e-10;hi=X[0]+short[0]/2+4e-10;last=np.zeros(m);parents=[];indices=[u]
    for z in Z:
        a,b,ids=slab(X,z,e+4e-10);M=last[:,None]+box_distance(lo,hi,a,b)
        par=M.argmin(axis=0);last=M[par,np.arange(len(par))];parents.append(par);indices.append(ids);lo,hi=a,b
    M=last[:,None]+box_distance(lo,hi,X[-1]-4e-10,X[-1]+4e-10);par=M.argmin(axis=0);lower=M[par,u];parents.append(par);indices.append(u)
    hi=int(lower.argmax());route=[hi];cell=hi
    for j in range(len(parents)-1,-1,-1):
        cell=parents[j][cell];route.append(int(indices[j][cell]))
    step=max(1,(n-1)//44);rows=np.unique(np.r_[np.arange(0,n,step),n-1])
    upper,back=chord_chains(X[rows],r);j=int(upper.argmin())
    factor=lower[hi]/upper[j]
    return dict(vertices=n*m,dmax=float(d),tube_radius=float(r),triangle_gap=float(e),boundary_arcs=short.tolist(),south_pole_gap=float(X[:,:,2].min()+H),
                levels=Z.tolist(),lower=float(lower[hi]),lower_endpoint=hi,lower_route=route[::-1],upper=float(upper[j]),upper_endpoint=j,
                upper_rows=rows.tolist(),upper_route=back(j),ratio=float(factor),epsilon_floor=float((factor*factor-1)/(factor*factor+1)),
                scope='Conditional on the stated reach, hard mark and one part per million metric. This floating-point enclosure needs directed vertex and arithmetic errors to certify a strict separation.')
