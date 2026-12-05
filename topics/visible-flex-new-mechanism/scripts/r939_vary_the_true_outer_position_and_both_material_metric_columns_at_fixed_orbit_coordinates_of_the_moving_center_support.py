"""First spatial variation at fixed (outer z/R^lambda, outer bearing).

The signed offset r and the exponent lambda are held fixed. DeltaH is given
in (H,H_Z,H_ZZ,H_phi,H_Zphi,rho) order with one or more design columns.
"""
import numpy as np
import r939_develop_the_true_outer_two_jet_in_anisotropic_orbit_coordinates_from_a_center_support_without_inverting_outer_height as ray

def spatial_variation(H,phi,geom,world,delta,lam):
    if delta.ndim==2:delta=delta[...,None]
    p,k,b=H[1],H[2],H[4]
    J=np.linalg.inv(geom['J'])
    eta=np.c_[np.cos(phi),np.sin(phi),-p]
    et=np.c_[-np.sin(phi),np.cos(phi),0.*phi]
    dphi=J[:,1];dp=k[:,None]*J[:,0]+b[:,None]*J[:,1]
    deta=et[:,None,:]*dphi[:,:,None]-geom['ez'][:,None,:]*dp[:,:,None]
    AX=geom['ray'];D=np.einsum('ni,ni->n',eta,AX)
    if min(D)<=1e-12:raise ArithmeticError('Variation is not in a positive flow chart')
    tangent=world[1:3].transpose(1,0,2)
    AT=tangent.copy();AT[:,:,2]*=lam
    dD=np.einsum('nki,ni->nk',deta,AX)+np.einsum('nki,ni->nk',AT,eta)
    value=delta[0]/D[:,None]
    dq=J[:,0,:,None]*delta[1,:,None,:]+J[:,1,:,None]*delta[3,:,None,:]
    grad=(dq-dD[:,:,None]*value[:,None,:])/D[:,None,None]
    pos=AX[:,:,None]*value[:,None,:]
    derivative=AT[:,:,:,None]*value[:,None,None,:]+AX[:,None,:,None]*grad[:,:,None,:]
    return np.concatenate((pos[None],derivative.transpose(1,0,2,3)),axis=0)

def material_columns(world,w,b,delta,move_w=None,move_b=None):
    # w,b are the current two material labels, with rows value,x,u,xx,xu,uu.
    # move_w,move_b have design directions and need only rows value,x,u.
    count=delta.shape[-1]
    if move_w is None:move_w=np.zeros((3,len(w[0]),count))
    if move_b is None:move_b=np.zeros((3,len(w[0]),count))
    out=np.empty_like(delta)
    out[0]=delta[0]+world[1,:,:,None]*move_w[0,:,None,:]+world[2,:,:,None]*move_b[0,:,None,:]
    for i in (1,2):
        dx=world[3]*w[i,:,None]+world[4]*b[i,:,None]
        dy=world[4]*w[i,:,None]+world[5]*b[i,:,None]
        out[i]=delta[1]*w[i,:,None,None]+delta[2]*b[i,:,None,None]+dx[:,:,None]*move_w[0,:,None,:]+dy[:,:,None]*move_b[0,:,None,:]
        out[i]+=world[1,:,:,None]*move_w[i,:,None,:]+world[2,:,:,None]*move_b[i,:,None,:]
    return out

def metric_variation(material,cols):
    T=material[1:3].transpose(1,0,2)
    dT=cols[1:3].transpose(1,0,2,3)
    A=np.einsum('nia,njak->nijk',T,dT)
    return A+np.swapaxes(A,1,2)
