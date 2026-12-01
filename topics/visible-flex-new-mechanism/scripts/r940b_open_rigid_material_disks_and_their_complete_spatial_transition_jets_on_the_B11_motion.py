"""Physical rigid disks glued to the actual B1 motion on the flat part of the original material."""
import numpy as np
from scipy.spatial.transform import Rotation
from r940b_large_material_sphere_rotations_and_native_physical_two_jet_pullbacks import LENGTH,key
from r940b_two_independent_material_coordinates_and_noncoaxial_full_surface_frames import prod
from r940c_bipolar_green_fields_and_single_pole_regular_cartesian_positions import chain


def frame(Y,labels):
    angles=np.array([p for _,_,p in labels])
    r=np.asarray([v for _,v,_ in labels]);cp=np.cos(angles)[:,None];sp=np.sin(angles)[:,None]
    T=np.stack((cp*Y[:,1]-sp*Y[:,2]/r[:,None],sp*Y[:,1]+cp*Y[:,2]/r[:,None]),axis=1)
    U,d,V=np.linalg.svd(T,full_matrices=False)
    # SVD supplies an orthonormal completion even at a rank-deficient old tangent.
    if not np.isfinite(d).all():raise ArithmeticError('nonfinite endpoint tangent frame')
    E=U@V
    R=np.stack((E[:,0],E[:,1],np.cross(E[:,0],E[:,1])),axis=2)
    return Rotation.from_matrix(R).as_quat(),d


def rotation(frames,t):
    a,b=frames
    # Equal signs are chosen at construction; the linear quaternion path has no zero.
    s=t**3*(10.-15.*t+6.*t*t)
    q=(1.-s)*a+s*b
    return Rotation.from_quat(q).as_matrix().transpose(0,2,1)[:,:2]


def cart_centres(labels):
    v=np.asarray([a[1:] for a in labels])
    return v[:,:1]*np.column_stack((np.cos(v[:,1]),np.sin(v[:,1])))


def ring_labels(labels,radii):
    centres=cart_centres(labels);tags=set(labels);pairs=set();rings=[]
    for radius in radii:
        for centre,lab in zip(centres,labels,strict=True):
            prev=None
            for score in (.29,.48,.51,.62,.75,.88,.98,1.02,1.18):
                samples=[]
                for phi in 2*np.pi*np.arange(8)/8:
                    xyz=centre+float(radius)*score*np.array((np.cos(phi),np.sin(phi)))
                    k=key(('upper-disk',np.linalg.norm(xyz),np.arctan2(xyz[1],xyz[0])))
                    samples.append(k);tags.add(k)
                for i,k in enumerate(samples):
                    for other in (lab,samples[(i+1)%len(samples)],prev[i] if prev else samples[(i+4)%len(samples)]):
                        if other!=k:
                            for a,b in ((k,other),(other,k)):
                                for sign in (-1,1):pairs.add((a,b,sign))
                prev=samples
            rings.append(dict(center=lab,radius=str(radius)))
    return tags,pairs,rings


def native_xy(net):
    mask=(net.names=='upper-disk')&(net.material[:,0]>.27)&(net.material[:,0]<1.15)
    i=np.flatnonzero(mask);r,p=net.material[i].T
    n=np.column_stack((np.cos(p),np.sin(p)));t=np.column_stack((-n[:,1],n[:,0]))
    return i,np.stack((r[:,None]*n,n,r[:,None]*t,np.zeros_like(n),t,-r[:,None]*n),axis=1)


def material_xy(S):
    c=-S[:,:,2];z=c[:,0]
    keep=np.flatnonzero((z>np.cos(np.pi*1.15/LENGTH))&(z<np.cos(np.pi*.27/LENGTH)))
    c=c[keep];P=S[keep]
    def f(z):return np.arccos(z)/np.sqrt(1-z*z)
    def d(z):return -1/(1-z*z)+np.arccos(z)*z/(1-z*z)**1.5
    def dd(z):return -3*z/(1-z*z)**2+np.arccos(z)*(1+2*z*z)/(1-z*z)**2.5
    scale=chain(c,f,d,dd)*(LENGTH/np.pi)
    return keep,np.stack((prod(scale,P[:,:,0]),prod(scale,P[:,:,1])),axis=2)


def patch(Y,xy,centres,anchors,rot,radius):
    rows,X=xy;out=Y.copy();core=[];collar=[];r=float(radius)
    for c,an,R in zip(centres,anchors,rot,strict=True):
        d=X[:,0]-c
        live=np.flatnonzero(np.einsum('ij,ij->i',d,d)<r*r)
        if not len(live):continue
        ix=rows[live];v=X[live].copy();v[:,0]-=c
        P=v@R;P[:,0]+=an
        z=v/r;h=-(prod(z[:,:,0],z[:,:,0])+prod(z[:,:,1],z[:,:,1]));h[:,0]+=1.;h/=.75
        plate=h[:,0]>=1.;sh=~plate
        if np.any(plate):
            out[ix[plate]]=P[plate];core.extend(ix[plate].tolist())
        if np.any(sh):
            w=chain(h[sh],lambda a:a**3*(10.-15.*a+6.*a*a),lambda a:30*a*a*(1-a)**2,
                    lambda a:60*a*(1.-a)*(1.-2.*a))
            j=ix[sh];change=P[sh]-Y[j]
            out[j]+=np.stack([prod(w,change[:,:,v]) for v in range(3)],axis=2);collar.extend(j.tolist())
    return out,np.asarray(core,int),np.asarray(collar,int)
