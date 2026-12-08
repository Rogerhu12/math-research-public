"""Joint response of the full material Gram tensor for a physical torus.
All spatial frames are physical. The retained map supplies all six jets.
"""
import numpy as np

def normalized_world_response(source_six,transported_six,ambient_gradient,whitener):
    """Columns for Phi(Y)=Y+sum_b phi_b(Y)c_b at fixed source material.

    source_six is before that ambient field, transported_six is after.
    ambient_gradient[p,b,:] is the derivative of each scalar basis in world.
    Both source and transported jets already include the same material map.
    """
    dphi=np.einsum('pid,pbd->pib',source_six[:,1:3],ambient_gradient)
    direction=whitener@dphi
    tangent=whitener@transported_six[:,1:3]
    half=np.einsum('pib,pjd->pbdij',direction,tangent)
    return half+half.swapaxes(-1,-2)

def normalized_material_response(surface_six,basis_value,basis_derivative,whitener):
    """After the current physical field, compose another near-identity chart.

    Values and derivatives are taken at fixed material coordinates.
    Columns contain transport through the two true physical Hessian rows
    including all tangential components as well as the chart derivative.
    """
    X=np.asarray(surface_six);T=X[:,1:3]
    Z=whitener@T
    output=[]
    for i,pairs in enumerate(((3,4),(4,5))):
        dv=basis_derivative.transpose(0,2,1)[:,:,:,None]*T[:,None,None,i,:]
        dv=dv+basis_value[:,:,None,None]*X[:,None,list(pairs),:]
        half=(whitener[:,None]@dv)@Z[:,None].swapaxes(-1,-2)
        output.append(half+half.swapaxes(-1,-2))
    return np.stack(output,axis=2)

def lower_upper_derivatives(C,H,log_radius,dC,dH):
    """Full cone derivatives in a fixed local congruence, with free radius.

    Returns initial slacks and derivatives at zero. dC and dH end in
    (2,2); insert the scalar log-radius column supplied alongside them.
    """
    r=np.exp(log_radius)
    return ((r*H-C,r*dH-dC,r*H),(r*C-H,r*dC-dH,r*C))

def check_on_physical_scene(scene,Basis,ambient,grid,h=.43):
    x=np.array([[.194,.237],[.427,.731],[.678,.146],[.895,.582],[.817,.391]])
    source=scene.six(h,x)
    centers=scene.six(h,grid(4,2)+[.013,.011])[:,0]
    width=np.linspace(.77,1.6,len(centers));rng=np.random.default_rng(478518)
    c=rng.normal(size=(3+len(centers),3))*.019
    dc=rng.normal(size=c.shape)*.021
    z=ambient.composed_six(source,c,centers,width)
    _,grad,*_=ambient.phys(source[:,0],centers,width)
    bs=Basis(x);v=rng.normal(size=(12,6,2))*.009
    shift,J=bs.field(v)
    A=np.linalg.inv(np.linalg.cholesky(z[:,1:3]@z[:,1:3].swapaxes(-1,-2)))
    T=A@z[:,1:3]
    C=T@T.swapaxes(-1,-2)
    wc=normalized_world_response(source,z,grad,A)
    mc=normalized_material_response(z,bs.v,bs.d,A)
    dw=np.einsum('pbdij,bd->pij',wc,dc)
    dm=np.einsum('pbkij,pbk->pij',mc,v.reshape(-1,2)[bs.ids])
    H=np.broadcast_to(np.array([[1.05,.06],[.06,.96]]),C.shape)
    dH=np.broadcast_to(np.array([[-.024,.034],[.034,.039]]),C.shape)
    u=.22;du=-.023
    slacks=lower_upper_derivatives(C,H,u,dw+dm,dH)
    out=[]
    for a in (.002,.0006,.0002):
        r=[]
        for sign in (-1.,1.):
            e=sign*a
            zs=ambient.composed_six(scene.six(h,x+e*shift),c+e*dc,centers,width)
            tv=A@((np.eye(2)+e*J)@zs[:,1:3])
            g=tv@tv.swapaxes(-1,-2);f=np.exp(u+e*du)
            r.append([f*(H+e*dH)-g,f*g-(H+e*dH)])
        dif=(np.array(r[1])-np.array(r[0]))/(2*a)
        out.append([a,max(float(np.max(abs(dif[j]-s[1]-du*s[2]))) for j,s in enumerate(slacks))])
    if out[-1][1]>3e-7:
        raise ArithmeticError('complete world/material/common metric direction '+str(out))
    return out
