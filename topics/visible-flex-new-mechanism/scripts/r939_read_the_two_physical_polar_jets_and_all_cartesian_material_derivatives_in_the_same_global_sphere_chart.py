"""World positions and both material derivatives of the whole moving sphere in the two-pole chart."""
import numpy as np

import r939_uniformize_the_whole_two_spindle_sphere_by_a_finite_cylinder_with_two_exact_fourier_ends as green

world=green.world
b=world.b


def pullback_jets(positions,first,second,inverse,inv_second):
    v=first@inverse
    a=(np.einsum('...ijk,...ja,...kb->...iab',second,inverse,inverse,optimize=True)
       +np.einsum('...ij,...jab->...iab',first,inv_second,optimize=True))
    return np.stack([positions,v[...,0],v[...,1],a[...,0,0],a[...,0,1],a[...,1,1]])


def body_at_points(z,t,s,u,p,factors,angular_nodes):
    angles=green.TAU*np.arange(angular_nodes)/angular_nodes
    j=world.change(z,t,s,angles,p,factors)[0]
    weights=world.interpolation_weights(u[:,None],angular_nodes)
    return np.stack([world.apply_weights(weights,row)[:,0] for row in j])


def regular_jets(z,t,p,factors,chart,cylinder,target,height_angles,angular_nodes=65,dh=.020,chunk=96):
    """Components (T,a), x finite. Pole jets below use regular Cartesian pole charts."""
    target,height_angles=np.broadcast_arrays(target,height_angles)
    shape=target.shape
    goals=target.reshape(-1);angles=height_angles.reshape(-1)
    X=[];A=[];err=0.
    for i in range(0,len(goals),chunk):
        sl=slice(i,i+chunk)
        xi,ai,res=chart.inverse(goals[sl],angles[sl])
        X.append(xi);A.append(ai);err=max(err,res)
    x=np.concatenate(X);u=np.concatenate(A);s=cylinder.inverse(x)
    poses,_=world.f.poses(z,t,s,p,dh)
    out=[]
    for i in range(0,len(s),chunk):
        sl=slice(i,i+chunk);ss=s[sl];aa=u[sl];xx=x[sl]
        _,r,_,rp,_,_=b.shape(ss)
        q,v,w,vs,ws,ww=body_at_points(z,t,ss,aa,p,factors,angular_nodes)
        O=poses[sl,:3,:3]
        y=(O@q[...,None])[...,0]+poses[sl,:3,3]
        first=O@np.stack([r[:,None]*v,w],axis=-1)
        dxx=(r*r)[:,None]*vs+(r*rp)[:,None]*v
        dxu=r[:,None]*ws
        two=np.stack([np.stack([dxx,dxu],axis=-1),np.stack([dxu,ww],axis=-1)],axis=-1)
        two=np.einsum('nij,njab->niab',O,two,optimize=True)
        _,J,H=chart.get(xx,aa,2);inv,inv2=green.inverse_jet(J,H)
        out.append(pullback_jets(y,first,two,inv,inv2))
    return np.concatenate(out,axis=1).reshape((6,)+shape+(3,)),err


def pole_jets(z,t,p,factors,chart,cylinder,dh=.017):
    """Six world jets per pole in Z=exp(-side*T+i*a), where side=sign of the cylindrical end."""
    poles=np.array([-b.POLE,b.POLE])
    poses,_=world.f.poses(z,t,poles,p,dh)
    cut=chart.basis.cut
    angles=green.TAU*np.arange(2*chart.basis.degree+3)/(2*chart.basis.degree+3)
    rows=[]
    scale=2*cylinder.S*np.exp(cylinder.x1)*np.tan(cylinder.t0/2)
    for i,side in enumerate([-1,1]):
        sign=-side
        raw=chart.basis.matrix(np.full_like(angles,side*cut),angles)@chart.coeff+chart.constant
        v,w=raw.mean(axis=0)
        c=np.exp(sign*v+1j*w)
        # On each exact harmonic end the derivative at its stereographic origin only sees mode one.
        coef=2*np.exp(cut)*np.stack([np.cos(angles)@raw,np.sin(angles)@raw],axis=-1)/len(angles)
        l=sign*coef[0]+1j*coef[1]
        e=np.array([1.,1j]);v1=c*e
        v2=c*(e[:,None]*l[None,:]+e[None,:]*l[:,None])
        J=np.stack([v1.real,v1.imag])
        H=np.stack([v2.real,v2.imag])[:,[0,0,1],[0,1,1]]
        inv,inv2=green.inverse_jet(J,H)
        O=poses[i,:3,:3];first=scale*O[:,:2]
        h=(1-t)*factors[i,0]+t*factors[i,1];yaw=factors[i,2]
        rot=np.array([[np.cos(yaw),-np.sin(yaw)],[np.sin(yaw),np.cos(yaw)]])
        Hess=-side*(scale**2/cylinder.S)*(rot@np.diag([h,1/h])@rot.T)
        two=O[:,2,None,None]*Hess
        rows.append(pullback_jets(poses[i,:3,3],first,two,inv,inv2))
    return np.stack(rows,axis=1)
