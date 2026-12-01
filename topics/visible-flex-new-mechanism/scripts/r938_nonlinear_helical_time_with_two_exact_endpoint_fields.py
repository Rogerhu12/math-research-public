"""Nonlinear physical time between actual Cartesian material fields.

Every spatial slot comes from one position formula. The inverse of each twist uses
the signed Cayley parameter at its own spatial invariants, in reverse factor order.
"""
import numpy as np
from r938_a_circular_helical_tube_and_the_shared_area_and_curvature_density import constant,compose,prod

def reciprocal(f):
    x=f[:,0]
    return compose(f,1./x,-1./x**2,2./x**3)

def scalar_vector(s,Y):
    return np.stack([prod(s,y) for y in np.moveaxis(Y,-1,0)],axis=2)

def one_twist(Y,axis,pivot,width,coeff,time):
    """Rotate about an oriented coordinate line; preserve both axial coordinate and radius."""
    if time==0. or not np.any(coeff):
        return Y
    if width<=0. or not np.isfinite(width):
        raise ValueError('invalid spatial scale')
    k=int(axis)
    i,j=(k+1)%3,(k+2)%3
    Z=Y.copy()
    Z[:,0]-=pivot
    x,y,z=Z[:,:,i],Z[:,:,j],Z[:,:,k]
    radial=(prod(x,x)+prod(y,y))/width**2
    axial=z/width
    one=constant(np.ones(len(Y)))
    # Both rational invariants are smooth and bounded throughout Euclidean space.
    u=prod(axial,reciprocal(one+prod(axial,axial)))
    h=prod(radial,reciprocal(one+radial))
    arg=time*(coeff[0]*one+coeff[1]*u+coeff[2]*h+coeff[3]*prod(u,h))
    square=prod(arg,arg)
    den=reciprocal(one+square)
    c=prod(one-square,den);s=2*prod(arg,den)
    X=Z.copy()
    X[:,:,i]=prod(c,x)-prod(s,y)
    X[:,:,j]=prod(s,x)+prod(c,y)
    X[:,0]+=pivot
    return X

def plane_dilation(Y,axis,pivot,width,coeff,time,inverse=False):
    """An ambient time-dependent change of local volume; transverse coordinates are invariant."""
    if time==0. or not np.any(coeff):return Y
    if width<=0.:raise ValueError('invalid dilation scale')
    k=int(axis);i,j=(k+1)%3,(k+2)%3
    Z=Y.copy();Z[:,0]-=pivot
    one=constant(np.ones(len(Y)))
    xi=Z[:,:,i]/width;eta=Z[:,:,j]/width
    xx=prod(xi,xi);yy=prod(eta,eta)
    v=prod(xi,reciprocal(one+xx))
    w=prod(eta,reciprocal(one+yy))
    rate=coeff[0]*one+coeff[1]*v+coeff[2]*w+coeff[3]*prod(v,w)
    drift=coeff[4]*one+coeff[5]*v+coeff[6]*w+coeff[7]*prod(v,w)
    a=rate*time
    ex=np.exp(a[:,0])
    zoom=compose(a,ex,ex,ex)
    shift=time*width*drift
    if inverse:Z[:,:,k]=prod(Z[:,:,k]-shift,reciprocal(zoom))
    else:Z[:,:,k]=prod(zoom,Z[:,:,k])+shift
    Z[:,0]+=pivot
    return Z

def compose_twists(Y,params,time,inverse=False):
    out=Y
    for stage in (reversed(params) if inverse else params):
        kind,axis,pivot,width,coeff=stage
        stage_time=4*time*(1-time) if kind.endswith('_pulse') else time
        if kind in ('twist','twist_pulse'):
            out=one_twist(out,axis,np.asarray(pivot),width,np.asarray(coeff),-stage_time if inverse else stage_time)
        elif kind in ('dilation','dilation_pulse'):
            out=plane_dilation(out,axis,np.asarray(pivot),width,np.asarray(coeff),stage_time,inverse)
        else:raise ValueError('unknown ambient stage')
    return out

def fractional_clock(material,weight,params):
    """A material-dependent increasing parametrization in the endpoint frame.

    Every label has the same endpoints in physical time, and the exact derivative
    of this clock with respect to the material is included in both spatial orders.
    """
    if not 0.<=weight<=1.:
        raise ValueError('geometric position outside its own time interval')
    one=constant(np.ones(len(material)))
    if not np.any(params):
        return weight*one
    data=material[:, :, :3]
    exponent=sum(a*data[:,:,k] for k,a in enumerate(params))
    # Bound the exponential smoothly while allowing both signs of the speed change.
    z=exponent[:,0];base=np.tanh(z);sech2=1.-base**2
    g=compose(exponent,base,sech2,-2*base*sech2)
    v=3*g[:,0]
    e=np.exp(v)
    f=compose(g,e,3*e,9*e)
    return weight*prod(f,reciprocal((1.-weight)*one+weight*f))

def position(left,right,material,weight,parameters,clock_coeff):
    if weight==0.:return left
    if weight==1.:return right
    lam=fractional_clock(material,float(weight),clock_coeff)
    terminal=compose_twists(right,parameters,1.,True)
    interpolated=left+scalar_vector(lam,terminal-left)
    # The ambient field has ONE common geometric time. The material clock is only
    # used inside its interpolated position. The rotations generally do not commute.
    return compose_twists(interpolated,parameters,float(weight))

def raw_table(mesh,material,endpoint,seed,angles,pose,centers,radius):
    from r938_a_circular_helical_tube_and_the_shared_area_and_curvature_density import chart,field
    from r938_spatial_spin_and_eighteen_cartesian_section_modes_on_the_helical_plateau import spatial_columns,radial_modes,prepared,apply
    from r938_all_real_helical_geodesic_latitudes_their_binormals_and_true_cross_section_columns import transverse_columns
    from r938_independent_local_cartesian_jets_on_the_actual_helical_contact_disks import functions
    # spatial_columns removes the two *actual* quarter values. Use them also when
    # evaluating a new chart face or an interior quadrature label on a short chord.
    witness=mesh.material[np.asarray(mesh.ids[2:],int)]
    first=field(material,0.)
    base=field(material,1.,seed)
    spatial=spatial_columns(np.concatenate((witness,material)),[0,1])[0][2:]
    cols=np.concatenate((spatial,transverse_columns(material)),axis=2)
    if endpoint.shape!=(cols.shape[2]+6,3):
        raise ValueError('wrong terminal Cartesian and nonlinear coefficient blocks')
    z=base+cols@endpoint[:-6]
    if np.any(endpoint[-6:]):
        ids,extra=apply(radial_modes(material),prepared(material,1.,seed,angles),endpoint[-6:].ravel())
        z[ids]+=extra
    R=np.asarray(pose['rotation']);b=np.asarray(pose['translation'])
    end=z@R
    end[:,0]+=b
    frames=[]
    for c in chart(centers):
        e=c[1]/np.linalg.norm(c[1])
        f=c[2]-(c[2]@e)*e
        f=f/np.linalg.norm(f)
        frames.append((c[0],e,f))
    full=[cols,functions(material,frames,radius)]
    # The seven spatial generators of the reposed donor include ONE translation
    # and the three scalar components of each of the two entire endpoint fields.
    one=np.zeros_like(first[:,:,:1]);one[:,0]=1.
    full.extend((one,first,end-first))
    return first,end,np.concatenate(full,axis=2)

def node(field,geometric_parameter,coordinate):
    first,end,linear=field
    if coordinate.shape!=(linear.shape[2]+6,3) or np.any(coordinate[-6:]):
        raise ValueError('unexpected independently supported node coefficients')
    return first+geometric_parameter*(end-first)+linear@coordinate[:-6]
