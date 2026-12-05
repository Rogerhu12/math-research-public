"""Differentiate both signed normal parallels and the physical bearing envelope at fixed material coordinates."""
import numpy as np
from scipy.interpolate import BSpline
import r939_invert_a_center_bridge_and_evaluate_its_outer_parallel_as_one_physical_height_and_bearing_surface as ext

def support_variations(W,r,bridge,coeff):
    """(columns X,X_x,X_u) for independent actual center-net coefficient increments.

    W contains the six original material jets in x,u. Every derivative uses
    the current material point; the implicit center height and longitude vary
    freely when the physical height and bearing stay fixed.
    """
    S=W.reshape(6,-1,3);X,T,U,A,M,C=S
    radial=np.cross(U,T);mag=np.linalg.norm(radial,axis=1);N=radial/mag[:,None]
    nh=np.linalg.norm(N[:,:2],axis=1)
    if min(mag.min(),nh.min())<1.e-9:raise ValueError('Physical center chart reaches a pole or a singular tangent pair')
    n=N[:,:2]/nh[:,None];e=np.column_stack((-n[:,1],n[:,0]))
    DN=[]
    for raw in (np.cross(M,T)+np.cross(U,A),np.cross(C,T)+np.cross(U,M)):
        DN.append((raw-N*np.sum(N*raw,axis=1)[:,None])/mag[:,None])
    DN=np.stack(DN);t=np.arctan2(n[:,1],n[:,0]);z=X[:,2]-r*N[:,2]
    Z=np.stack((T[:,2],U[:,2]))-r*DN[:,:,2]
    a=np.einsum('ijn,jn->ij',DN[:,:,:2],e)/nh
    H=np.sum(X[:,:2]*n,axis=1);g=np.sum(X[:,:2]*e,axis=1)
    H_i=np.einsum('ijn,jn->ij',S[1:3,:,:2],n)+g*a
    B=bridge.B;F=np.zeros((3,len(z),coeff.shape[-1]));live=(z>B.z0)&(z<B.z1)
    if live.any():
        zz=z[live];tt=t[live];s=(zz-B.z0)/B.span;f,df,_=ext.p.graft(zz,B.z0,B.z1,bridge.widths)
        E,E1=B.rad(s),B.rad(s,1)/B.span;A,A1=B.angle(tt,0),B.angle(tt,1)
        lin=lambda v,w:np.einsum('ij,ik,jkd->id',v,w,coeff,optimize=True)
        # Both the old donor and the interpolation weight are independent of the new free net.
        raw=lin(E,A);F[0,live]=f[:,None]*raw
        dz=df[:,None]*raw+f[:,None]*lin(E1,A);du=f[:,None]*lin(E,A1)
        F[1:,live]=Z[:,live,None]*dz+a[:,live,None]*du
    scale=F[0]/H[:,None];ds=F[1:]/H[None,:,None]-H_i[:,:,None]*scale/H[None,:,None]
    cols=np.zeros((3,len(z),3,coeff.shape[-1]))
    cols[0,:,:2]=X[:,:2,None]*scale[:,None,:]
    cols[1:,:,:2]=S[1:3,:,:2,None]*scale[None,:,None,:]+X[None,:,:2,None]*ds[:,:,None,:]
    return cols

def angular_material(W,x,u):
    """Finite basis for both material components, with two nonempty fixed end collars."""
    x=np.ravel(x);u=np.ravel(u);S=W.reshape(6,-1,3)
    lo=.018;hi=.982;y=(x-lo)/(hi-lo);inside=(y>0)&(y<1);yy=np.clip(y,0,1)
    d=yy*(1-yy);f=64*d**3;fp=192*d**2*(1-2*yy)/(hi-lo)
    f=np.where(inside,f,0.);fp=np.where(inside,fp,0.)
    bases=[];da=[]
    for j in range(3):
        A=f*(2*yy-1)**j
        Ax=fp*(2*yy-1)**j
        if j:Ax+=2*j*f*(2*yy-1)**(j-1)/(hi-lo)
        for ku in (0,2,4):
            for d0 in range(2):
                ang=np.cos(ku*u) if d0==0 else np.sin(ku*u)
                if d0==1 and ku==0:ang=np.ones_like(u)
                du=-ku*np.sin(ku*u) if d0==0 else ku*np.cos(ku*u)
                q=np.stack((A*ang,Ax*ang,A*du));da.append((d0,j,ku))
                ii=(3,4) if d0==0 else (4,5)
                V=np.stack((S[1+d0]*q[0,:,None],S[ii[0]]*q[0,:,None]+S[1+d0]*q[1,:,None],
                          S[ii[1]]*q[0,:,None]+S[1+d0]*q[2,:,None]))
                bases.append(V)
    return np.stack(bases,axis=-1),da

def radial_controls(B):
    """Directions inherit the positive angular coefficient geometry of the original net."""
    xx=B.greville;cc=np.linspace(0.,np.pi/2,B.na);modes=[]
    for row in np.arange(2,B.nr-2):
        for k in range(5):
            v=np.zeros((B.nr,B.na));v[row]=np.cos(2*k*cc);modes.append(v)
    return np.stack(modes,axis=-1)

def physical_gram(W,cols):
    P=W[1:3].reshape(2,-1,3);V=cols[1:3]
    V=np.einsum('ina,jnad->nijd',P,V,optimize=True)
    return V+V.swapaxes(1,2)
