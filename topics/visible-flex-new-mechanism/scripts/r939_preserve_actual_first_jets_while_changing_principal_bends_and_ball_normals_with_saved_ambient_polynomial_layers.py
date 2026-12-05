"""True ambient polynomial patches with complete material two-jets and saved composition.
Orders 0,1,2 multiply the same smooth hard-collar-zero compact radial bump.
At a centre on the actual surface, an order-two normal column has zero position
and first-derivative change, while an order-one normal column changes its normal
without changing its first fundamental form at that point.
"""
import json
import numpy as np
from r938_pull_smooth_ambient_bridge_directions_back_to_the_complete_material_two_jets import AmbientBasis
from r938_rebase_true_spatial_layers_and_material_charts_with_measured_physical_step_limits import AmbientChangeCurve

class PolynomialAmbientBasis(AmbientBasis):
    def __init__(self,centres,radii,c,pole_height):
        super().__init__(centres,radii,c,pole_height)
        self.orders=np.asarray(c.get('ambient_patch_orders',[0]*len(centres)),dtype=int)
        self.tangents=np.asarray(c.get('ambient_patch_tangents',np.zeros((len(centres),3))),dtype=float).reshape(-1,3)
        if self.orders.shape!=(len(centres),) or self.tangents.shape!=(len(centres),3):
            raise ValueError('Inconsistent actual polynomial patch definition')
        if np.any((self.orders<0)|(self.orders>2)):raise ValueError('Only exact polynomial orders 0,1,2 are supported')
    def world(self,X):
        phi,g,H=super().world(X)
        if not np.any(self.orders):return phi,g,H
        D=X[:,None,:]-self.centres[None]
        s=np.sum(D*self.tangents[None],axis=-1)
        o=self.orders[None,:]
        p=np.where(o==0,1.,np.where(o==1,s,.5*s*s))
        dp=np.where(o==0,0.,np.where(o==1,1.,s))
        gp=dp[:,:,None]*self.tangents[None]
        Hp=(self.orders==2)[None,:,None,None]*self.tangents[None,:,:,None]*self.tangents[None,:,None,:]
        value=phi*p
        gradient=g*p[:,:,None]+phi[:,:,None]*gp
        hessian=H*p[:,:,None,None]+phi[:,:,None,None]*Hp
        hessian+=g[:,:,:,None]*gp[:,:,None,:]+gp[:,:,:,None]*g[:,:,None,:]
        return value,gradient,hessian

def compose_saved_polynomial_ambient(curve,definition,seed):
    if 'base_shape_coefficients' in definition:
        parent={k[5:]:v for k,v in definition.items() if k.startswith('base_')}
        curve=compose_saved_polynomial_ambient(curve,parent,seed)
    c=json.loads(str(definition['configuration']))
    ambient=PolynomialAmbientBasis(definition['ambient_centres'],definition['ambient_radii'],c,seed.height)
    return AmbientChangeCurve(curve,ambient,definition['shape_coefficients'])

def actual_principal_directions(W,normal=None):
    W=np.asarray(W).reshape(6,-1,3);P=W[1:3].transpose(1,0,2);I=P@P.transpose(0,2,1)
    if normal is None:
        normal=np.cross(W[1],W[2]);normal/=np.linalg.norm(normal,axis=1)[:,None]
    second=np.einsum('knc,nc->kn',W[3:],normal)
    II=np.stack((second[0],second[1],second[1],second[2]),axis=-1).reshape(-1,2,2)
    inverse_cholesky=np.linalg.inv(np.linalg.cholesky(I))
    k,Q=np.linalg.eigh(inverse_cholesky@II@inverse_cholesky.transpose(0,2,1))
    directions=Q.transpose(0,2,1)@(inverse_cholesky@P)
    selected=np.argmax(abs(k),axis=1);ix=np.arange(len(k))
    return k,directions[ix,selected],normal

def polynomial_centre_identities(centres,radii,tangents,orders,normals,c,pole_height):
    """Read exact new scalar patch jets at their own actual sites, including hard gate."""
    a=PolynomialAmbientBasis(centres,radii,c,pole_height)
    value,g,H=a.world(centres);idx=np.arange(len(centres))
    value=value[idx,idx];g=g[idx,idx];H=H[idx,idx]
    mask,unused,unused2=a.mask(centres);orders=np.asarray(orders)
    rows={}
    for order in (1,2):
        take=orders==order
        if not np.any(take):continue
        row=dict(count=int(take.sum()),maximum_own_position=float(np.max(abs(value[take]))),
            maximum_tangent_normal_dot=float(np.max(abs(np.sum(tangents[take]*normals[take],axis=1)))))
        if order==1:
            expected=mask[take,None]*tangents[take]
            row['first_jet_error']=float(np.max(abs(g[take]-expected)))
        else:
            expected=mask[take,None,None]*tangents[take,:,None]*tangents[take,None,:]
            row['maximum_own_first_jet']=float(np.max(abs(g[take])))
            row['second_jet_error']=float(np.max(abs(H[take]-expected)))
        rows[str(order)]=row
    return rows

def true_principal_curvature_row(W,B,normal_directions,point,branch=None):
    """Differentiate one signed-principal branch's absolute value on the actual XYZ world.
    B are the full six scalar patch jets, so every column is B_j times one fixed
    ambient direction. Both delta II and delta I and the exact delta normal are used.
    """
    W=np.asarray(W).reshape(6,-1,3);P=W[1:3,point];I=P@P.T
    N=np.cross(P[0],P[1]);N/=np.linalg.norm(N)
    vv=W[3:,point]@N;II=np.array([[vv[0],vv[1]],[vv[1],vv[2]]])
    inverse_cholesky=np.linalg.inv(np.linalg.cholesky(I))
    values,Q=np.linalg.eigh(inverse_cholesky@II@inverse_cholesky.T)
    if branch is None:branch=int(np.argmax(abs(values)))
    signed=float(values[branch]);alpha=inverse_cholesky.T@Q[:,branch]
    v=alpha@P;accel=alpha[0]**2*W[3,point]+2*alpha[0]*alpha[1]*W[4,point]+alpha[1]**2*W[5,point]
    A=B[:,point];Ndot=normal_directions@N
    dn=-(P.T@np.linalg.inv(I)@(A[1:3]*Ndot[None,:])).T
    first=alpha[0]*A[1]+alpha[1]*A[2]
    second=alpha[0]**2*A[3]+2*alpha[0]*alpha[1]*A[4]+alpha[1]**2*A[5]
    delta_II=second*Ndot+dn@accel
    delta_I=2*first*(normal_directions@v)
    row=np.sign(signed)*(delta_II-signed*delta_I)
    return abs(signed),row,branch,dict(signed_principal_curvature=signed,
        other_principal_curvature=float(values[1-branch]),principal_ray_norm=float(np.linalg.norm(v)),
        principal_ray_normal_dot=float(v@N))
