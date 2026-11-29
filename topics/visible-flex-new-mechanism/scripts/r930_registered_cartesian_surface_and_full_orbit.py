"""The actual R925 spatial expansion on radial graphs and every R930 orbit."""
import numpy as np
from numpy.polynomial import Chebyshev
from r885_complete_named_scientific_operands import aid
from r859_material_two_jets_with_variations import variable
from r912_two_whole_caps_and_one_free_connector_at_fixed_material import six
from r925_nonrigid_mixed_harmonic_waist_and_asymmetric_cap import IDENT,T,END,DELAY,basis,natural,radial_cells
from r925_complete_time_flow_and_actual_metric_at_fixed_labels import push
from r930_two_monotone_maps_and_exact_circle_action import Action,ORDERS

START=T*DELAY
WIDTH=END-START
SCALE=np.array([1.,WIDTH,1.,WIDTH**2,WIDTH,1.])[:,None]


def grids(order,count,independent):
    cells=radial_cells(IDENT,order,independent)
    ends=sorted({max(START,z) for patch,a,b in cells if patch in ('bridge','return')
                 for z in (a,b) if z>=START})
    if ends[0]!=START or ends[-1]!=END:
        raise ValueError('hard endpoints missing in actual R925 radial partition')
    x=(np.asarray(ends)-START)/WIDTH
    theta=(2*np.pi/count)*(np.arange(count)+(.375 if independent else 0.))
    # Positive composite trapezoid weights, including both physical endpoint rings.
    weight=np.r_[np.diff(x)[0],np.diff(x)[:-1]+np.diff(x)[1:],np.diff(x)[-1]]/2
    return x,theta,weight,np.full(count,2*np.pi/count)


def as_t(x):
    return np.where(x==0.,START,np.where(x==1.,END,START+WIDTH*x))


def metric(Y):
    tangent=Y[...,1:3,:]
    return tangent@tangent.swapaxes(-1,-2)


def covariance(g,M):
    L=np.linalg.cholesky(M)
    X=np.linalg.solve(L,g-M)
    X=np.linalg.solve(L,X.swapaxes(-1,-2)).swapaxes(-1,-2)
    X=(X+X.swapaxes(-1,-2))*.5
    rows=np.stack((X[...,0,0],np.sqrt(2.)*X[...,0,1],X[...,1,1]),axis=-1)
    return rows,np.linalg.eigvalsh(X)


def polynomial_mode(i,x,order=2,clamp_power=3):
    T_i=Chebyshev.basis(i)
    z=x*(1-x);u=2*x-1;v=T_i(u);dv=2*T_i.deriv()(u);d2v=4*T_i.deriv(2)(u)
    n=clamp_power;s=z**n;ds=n*z**(n-1)*(1-2*x)
    dds=n*(n-1)*z**(n-2)*(1-2*x)**2-2*n*z**(n-1)
    return s*v,ds*v+s*dv,dds*v+2*ds*dv+s*d2v


def periodic_mode(j,p):
    k=abs(j);a=np.sin(k*p) if j<0 else np.cos(k*p)
    b=k*np.cos(k*p) if j<0 else -k*np.sin(k*p)
    return a,b,-k*k*a


def scalar_modes(x,p,rad,angular):
    radials=[polynomial_mode(i,x[:,None],clamp_power=4) for i in range(rad+1)]
    angulars=[periodic_mode(j,p[None,:]) for j in range(-angular,angular+1)]
    out=[]
    for v,du,duu in radials:
        for a,dp,dpp in angulars:
            out.append(256*np.stack(np.broadcast_arrays(du*a,v*dp,duu*a,du*dp,v*dpp),axis=-1))
    return np.asarray(out)


def correction(labels,q,x,p):
    """Sum the same linear R925 modes at changing Cartesian labels in one array."""
    nz=np.flatnonzero(q)
    result=np.zeros((*x.shape,6,3))
    rs={};ps={}
    for k in nz:
        kind,i,j,axis=labels[k]
        if kind!='world' or axis not in range(3):
            raise ValueError('unknown R925 physical coefficient')
        if i not in rs:rs[i]=polynomial_mode(i,x)
        if j not in ps:ps[j]=periodic_mode(j,p)
        a,da,d2a=rs[i];b,db,d2b=ps[j]
        result[...,axis]+=(.07*64*q[k])*np.stack(
            (a*b,da*b,a*db,d2a*b,da*db,a*d2b),axis=-1)
    return result


def grid_jet(z,dims,indices):
    return np.stack([np.broadcast_to(z.at(i,j),dims) for i,j in indices],axis=-1)


class World:
    def __init__(self,book,labels,shape_q,degrees,action_q):
        self.book=book;self.labels=tuple(map(tuple,labels))
        self.q=np.asarray(shape_q,dtype=float);self.action=Action(degrees,action_q)
        self.action_q=np.asarray(action_q,dtype=float)
        if (self.q.shape!=(len(self.labels),) or len(set(self.labels))!=len(self.labels) or
                not np.isfinite(self.q).all()):
            raise ValueError('invalid physical R925 coefficient vector')

    def tag(self):
        return [IDENT,list(map(list,self.labels)),aid(self.q),
                list(self.action.degrees),aid(self.action_q)]

    def original(self,patch,t,p):
        key=[IDENT,patch,aid(t),aid(p)]
        def read():
            field,dims=natural(IDENT,t,p,patch)
            return six(field,dims)
        return self.book.unit('R925_full_physical_source_six_at_exact_quadrature_labels',key,read)

    def raw(self,x,p):
        x,p=np.broadcast_arrays(np.asarray(x,float),np.asarray(p,float));t=as_t(x)
        if not np.isfinite(x).all() or np.any((x<0)|(x>1)) or not np.isfinite(p).all():
            raise ValueError('outside the full R930 connector')
        key=[IDENT,list(map(list,self.labels)),aid(self.q),aid(x),aid(p)]
        def read():
            raw=np.empty((*x.shape,6,3))
            for patch,mask in (('bridge',t<T),('return',t>=T)):
                if np.any(mask):raw[mask]=self.original(patch,t[mask],p[mask])
            return raw*SCALE+correction(self.labels,self.q,x,p)
        return self.book.unit('R930_actual_normalized_spatial_six',key,read)

    def original_column(self,label,x,p):
        x,p=np.broadcast_arrays(np.asarray(x,float),np.asarray(p,float));t=as_t(x)
        out=np.empty((*x.shape,6,3))
        for patch,mask in (('bridge',t<T),('return',t>=T)):
            if not np.any(mask):continue
            a,b=t[mask],p[mask];key=[IDENT,patch,aid(a),aid(b)]
            val=self.book.unit('R925_clamped_cartesian_six_variation_without_material_substitution',
                               [key,list(label)],lambda:basis(label,a,b,patch))
            out[mask]=val*SCALE
        return out

    def orbit(self,y,alpha,beta):
        y,alpha=np.broadcast_arrays(np.asarray(y,float),np.asarray(alpha,float))
        key=[self.tag(),aid(y),aid(alpha),float(beta)]
        def solve():
            Y=variable(y,(1,0,0));A=variable(alpha,(0,1,0))
            x,p,debit=self.action.inverse(Y,A+float(beta))
            boundary=(y==0.)|(y==1.)
            x=Y.where(boundary,x);p=(A+float(beta)).where(boundary,p)
            a,b=x.value,p.value
            J=np.stack([grid_jet(z,y.shape,ORDERS[1:3]) for z in (x,p)],axis=-2)
            hess=[]
            for z in (x,p):
                q=grid_jet(z,y.shape,((2,0),(1,1),(1,1),(0,2)))
                hess.append(q.reshape(*y.shape,2,2))
            H=np.stack(hess,axis=-3)
            det=np.linalg.det(J)
            if not np.isfinite(J).all() or not np.isfinite(det).all() or np.min(det)<=0 or not np.isfinite(H).all():
                raise ArithmeticError('finite orbit inverse lost regularity')
            raw=self.raw(a,b)
            field=push(raw.reshape(-1,6,3),J.reshape(-1,2,2),H.reshape(-1,2,2,2),beta)
            return dict(six=field.reshape(*y.shape,6,3),raw_x=a,raw_phi=b,
                        jacobian=det,inverse_debit=debit)
        return self.book.unit('R930_same_world_at_literal_orbit_angle_and_phase',key,solve)

    def mean_metric(self,y,angles,weights):
        y=np.asarray(y,float);angles=np.asarray(angles,float);w=np.asarray(weights,float)
        if y.ndim!=1 or angles.ndim!=1 or w.shape!=angles.shape or np.any(w<=0.):
            raise ValueError('invalid fixed angular metric rule')
        key=[self.tag(),aid(y),aid(angles),aid(w)]
        def read():
            g=metric(self.orbit(y[:,None],angles[None,:],0.)['six'])
            return np.einsum('i,riab->rab',w/w.sum(),g)
        return self.book.unit('R930_full_fixed_angle_rule_target_matrix',key,read)
