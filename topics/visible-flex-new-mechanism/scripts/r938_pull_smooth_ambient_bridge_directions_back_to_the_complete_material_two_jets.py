"""Smooth ambient Cartesian directions pulled back to all actual material two-jets.
World derivatives, rather than bare material polynomials, carry every narrow coordinate transition coherently.
"""
import numpy as np
from r938_exact_material_two_jets_on_a_smooth_folded_stadium_with_codirected_polar_disks import positive_square

def dot(a,b):return np.sum(a*b,axis=-1)

def polar_mask(X,centres,hard_radius,eps,zero_width,full_width):
    n=len(X);R=np.sqrt(np.maximum(X[:,0]**2+X[:,1]**2,(hard_radius/4)**2))
    gR=np.column_stack((X[:,0]/R,X[:,1]/R,np.zeros(n)))
    HR=-gR[:,:,None]*gR[:,None,:];HR[:,0,0]+=1;HR[:,1,1]+=1;HR/=R[:,None,None]
    p,dp,ddp=positive_square(R-hard_radius,eps)
    parts=[]
    for zc in centres:
        dz=X[:,2]-zc;v=dz*dz+p;g=dp[:,None]*gR;g[:,2]+=2*dz
        H=ddp[:,None,None]*gR[:,:,None]*gR[:,None,:]+dp[:,None,None]*HR;H[:,2,2]+=2
        den=full_width**2-zero_width**2;t=np.clip((v-zero_width**2)/den,0,1);active=(t>0)&(t<1)
        m=t**4*(35+t*(-84+t*(70-20*t)))
        d=np.where(active,140*t**3*(1-t)**3/den,0.)
        dd=np.where(active,420*t**2*(1-t)**2*(1-2*t)/den**2,0.)
        parts.append((m,d[:,None]*g,d[:,None,None]*H+dd[:,None,None]*g[:,:,None]*g[:,None,:]))
    value=np.ones(n);gradient=np.zeros((n,3));hessian=np.zeros((n,3,3))
    for v,g,H in parts:
        hessian=hessian*v[:,None,None]+H*value[:,None,None]+gradient[:,:,None]*g[:,None,:]+g[:,:,None]*gradient[:,None,:]
        gradient=gradient*v[:,None]+g*value[:,None];value=value*v
    return value,gradient,hessian

class AmbientBasis:
    def __init__(self,centres,radii,c,pole_height):
        self.centres=np.asarray(centres);self.radii=np.asarray(radii);self.c=c
        self.poles=[pole_height+c['parallel_radius'],-pole_height+c['parallel_radius']]
        self.hard=c['hard_radius']+c['end_radial_rate']*c['hard_coordinate_width']
        if len(self.centres)!=len(self.radii):raise ValueError('Mismatched real ambient centres')
    def mask(self,X):
        c=self.c
        return polar_mask(X,self.poles,self.hard,c['ambient_mask_smoothing'],c['ambient_mask_zero'],c['ambient_mask_full'])
    def world(self,X):
        m,gm,Hm=self.mask(X);r2=self.radii**2
        D=X[:,None,:]-self.centres[None];t=dot(D,D)/r2
        v=np.maximum(1-t,0);phi=v**5
        gp=-10*v[:,:,None]**4*D/r2[None,:,None]
        Hp=80*v[:,:,None,None]**3*D[:,:,:,None]*D[:,:,None,:]/r2[None,:,None,None]**2
        Hp-=10*v[:,:,None,None]**4*np.eye(3)[None,None]/r2[None,:,None,None]
        value=m[:,None]*phi
        gradient=gm[:,None,:]*phi[:,:,None]+m[:,None,None]*gp
        hessian=Hm[:,None]*phi[:,:,None,None]+m[:,None,None,None]*Hp
        hessian+=gm[:,None,:,None]*gp[:,:,None,:]+gp[:,:,:,None]*gm[:,None,None,:]
        return value,gradient,hessian
    def material(self,W):
        blocks=[];gradient_blocks=[]
        for start in range(0,len(W[0]),self.c['ambient_batch']):
            Q=W[:,start:start+self.c['ambient_batch']];v,g,H=self.world(Q[0])
            firstq=np.einsum('nij,nj->ni',g,Q[1]);firstu=np.einsum('nij,nj->ni',g,Q[2])
            qq=np.einsum('nij,nj->ni',g,Q[3])+np.einsum('na,niab,nb->ni',Q[1],H,Q[1])
            qu=np.einsum('nij,nj->ni',g,Q[4])+np.einsum('na,niab,nb->ni',Q[1],H,Q[2])
            uu=np.einsum('nij,nj->ni',g,Q[5])+np.einsum('na,niab,nb->ni',Q[2],H,Q[2])
            blocks.append(np.stack((v,firstq,firstu,qq,qu,uu)));gradient_blocks.append(g)
        return np.concatenate(blocks,axis=1),np.concatenate(gradient_blocks,axis=0)

def choose_centres(X,mask,count,radii):
    candidates=X[mask>.98]
    if len(candidates)<count:raise ValueError('Too few genuinely free ambient centres')
    selected=[int(np.argmax(candidates[:,0]))]
    distance=np.sum((candidates-candidates[selected[0]])**2,axis=1)
    for unused in range(count-1):
        k=int(np.argmax(distance));selected.append(k)
        distance=np.minimum(distance,np.sum((candidates-candidates[k])**2,axis=1))
    pts=candidates[selected]
    centres=np.repeat(pts,len(radii),axis=0);sizes=np.tile(radii,len(pts))
    return centres,sizes,dict(real_free_centres=count,actual_basis_functions=len(centres),
        maximum_source_fill_distance=float(np.sqrt(distance.max())))
