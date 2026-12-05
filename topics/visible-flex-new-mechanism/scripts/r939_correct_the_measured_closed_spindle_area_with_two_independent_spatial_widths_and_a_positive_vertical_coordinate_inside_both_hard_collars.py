"""Correct whole-area differences with independent horizontal scales and a positive vertical remapping."""
import json
import sys
from pathlib import Path
import numpy as np
from scipy.optimize import brentq,linprog
import r939_move_all_free_horizontal_spindle_sections_to_a_measured_whole_area_level_at_fixed_true_polar_geometry_and_control_all_four_bending_and_spectral_layouts as first

original_basis=first.basis
BaseLayout=first.Layout

def basis(z,grid):
    return [np.tile(b,(1,3)) for b in original_basis(z,grid)]

def functions(B,c):
    return np.stack([x@y for x,y in zip(np.split(B,3,axis=1),np.split(c,3))],axis=1)

def increment(W,b,c):
    val,der,dd=[functions(B,c) for B in b]
    X=W[0].copy();origin=np.sign(X[:,2]);X[:,2]=origin
    out=W.copy();out[0]+=X*val
    for a in (1,2):
        z=W[a,:,2];out[a,:,:2]+=val[:,:2]*W[a,:,:2]
        out[a]+=X*der*z[:,None]
    for p,i,j in ((3,1,1),(4,1,2),(5,2,2)):
        zi=W[i,:,2];zj=W[j,:,2]
        out[p,:,:2]+=val[:,:2]*W[p,:,:2]+der[:,:2]*(W[i,:,:2]*zj[:,None]+W[j,:,:2]*zi[:,None])
        out[p]+=X*(der*W[p,:,2,None]+dd*(zi*zj)[:,None])
    return out

def points(X,b,c):
    Y=X.copy();factor=X.copy();factor[:,2]=np.sign(X[:,2])
    Y+=factor*functions(b[0],c);return Y

def normals(X,N,b,C):
    v=functions(b[0],C);d=functions(b[1],C);sg=np.sign(X[:,2])
    a=N.copy();a[:,:2]/=1+v[:,:2]
    a[:,2]=(N[:,2]-np.sum(d[:,:2]*X[:,:2]*a[:,:2],axis=1))/(1+sg*d[:,2])
    return a/np.linalg.norm(a,axis=1)[:,None]

class Layout(BaseLayout):
    def area_only(self,C):
        val,der=[functions(B,C) for B in self.b[:2]]
        T=self.f['T'];t=T.copy();x=self.W[0].copy();x[:,2]=np.sign(x[:,2])
        t[:,:,:2]*=(1+val[:,:2])[:,None,:]
        t+=(x*der)[:,None,:]*T[:,:,2,None]
        va=np.linalg.norm(np.cross(t[:,0],t[:,1]),axis=1)
        X=points(self.M,self.bm,C)
        return np.r_[(self.w@va+self.hard)/self.Aref-1,first.pl(X,self.mesh['F'])/self.pl_ref-1]

def contact_columns(X,N,grid):
    b=original_basis(X[:,2],grid);n=len(X);m=b[0].shape[1]
    dx=np.zeros((n,3*m,3));z=np.zeros_like(dx);sg=np.sign(X[:,2])
    for j in range(3):
        s=slice(j*m,(j+1)*m);f=X[:,j] if j<2 else sg
        dx[:,s,j]=f[:,None]*b[0]
        if j<2:z[:,s,j]=-N[:,j,None]*b[0]
        z[:,s,2]-=(f*N[:,j])[:,None]*b[1]
    z-=N[:,None,:]*np.einsum('nkd,nd->nk',z,N)[:,:,None]
    return dx,z

def ball_rows(frames,hard,grid,r,count):
    groups=frames+first.earlier.combined(frames,[v['G'] for v in frames])[0];out=[];stats=[]
    for F in groups:
        x,n,pairs=first.earlier.pairs(F,hard,r,count);mirror=np.array([1.,1.,-1.])
        X=np.vstack((x,x*mirror));N=np.vstack((n,n*mirror))
        stats.append([np.max(v[0]) for v in pairs])
        for old,i,j,sign,ray in pairs:
            di,dn=contact_columns(X[i],N[i],grid);dj,_=contact_columns(X[j],N[j],grid)
            grad=-np.einsum('nd,nkd->nk',ray,di+sign*r*dn-dj)
            out.append((old,grad))
    return out,np.asarray(stats)

def optimize(layouts,old,cols,ball,scale,op):
    n=len(cols[0][0][0]);m=n//3;rows=[];rhs=[]
    def add(D,b,z=0):
        D=np.atleast_2d(D);rows.append(np.column_stack((D,np.full(len(D),z))));rhs.extend(np.broadcast_to(b,len(D)))
    for i,(lay,(a,K,G,S)) in enumerate(zip(layouts,cols)):
        k=lay.f['K'];lim=abs(k).max();ii,jj=np.where(abs(k)>lim-.20)
        add(np.sign(k[ii,jj,None])*K[ii,jj],lim-abs(k[ii,jj])+.001)
        g=lay.g;lim=abs(g).max();ii,jj=np.where(abs(g)>lim-.085)
        add(np.sign(g[ii,jj,None])*G[ii,jj],lim-abs(g[ii,jj])+.0009)
        sr=lay.mesh['ratios'];add(S,sr.max()-sr+.00011)
        budget=np.maximum(abs(old[i])+.000035,.0002)
        add(a,budget-old[i]);add(-a,budget+old[i])
    for gap,grad in ball:
        active=gap>=gap.max()-.0018
        add(grad[active],max(gap.max()-1e-7,1.5e-7)-gap[active])
    # Every coefficient of the full quintic vertical derivative is bounded.
    grid=op['grid'];t=np.r_[[grid[0]]*5,grid,[grid[-1]]*5]
    C=np.vstack((np.zeros((3,m)),np.eye(m),np.zeros((3,m))))
    dC=5*np.diff(C,axis=0)/(t[6:-1]-t[1:-6])[:,None]
    for sign in (-1,1):
        q=np.zeros((len(dC),n));q[:,2*m:]=sign*dC;add(q,.38)
    boxes=np.r_[np.full(2*m,op['bound']),np.full(m,op['height_bound'])]
    # Minimum normalized infinity norm avoids large, oscillating null movements that can destroy the physical area root.
    add(np.eye(n)/boxes[:,None],0,-1);add(-np.eye(n)/boxes[:,None],0,-1)
    d=first.primary([v[0] for v in cols]);err=float(first.primary(old))
    A=np.vstack(rows);b=np.asarray(rhs)
    sol=linprog(np.r_[np.zeros(n),1.],A_ub=A,b_ub=b,A_eq=np.r_[d,0.][None],b_eq=[-scale*err],
                bounds=[(-a,a) for a in boxes]+[(0,1)],method='highs-ds')
    return sol,A,b,d,err

def align(layouts,C,origin,target,bound):
    # Uniform rescaling of each LP solution preserves the global derivative budget up to the stated factor.
    hi=min(1.19,bound/max(np.max(abs(C)),1e-40))
    def f(x):return float(first.primary([w.area_only(x*C) for w in layouts])-target)
    a=0.;y=f(a)
    for b in np.unique(np.linspace(0,hi,13))[1:]:
        z=f(b)
        if z*y<=0:return brentq(f,a,b,xtol=4e-12,rtol=5e-13)
        a,y=b,z
    return None

def main(cfg,src,out):
    first.basis=basis;first.change=increment;first.mesh_points=points;first.mesh_normal=normals
    first.Layout=Layout;first.ball_rows=ball_rows;first.optimize=optimize;first.align_measured_area=align
    return first.main(cfg,src,out)

if __name__=='__main__':
    main(json.loads(Path(sys.argv[1]).read_text()),Path(sys.argv[2]),Path(sys.argv[3]))
