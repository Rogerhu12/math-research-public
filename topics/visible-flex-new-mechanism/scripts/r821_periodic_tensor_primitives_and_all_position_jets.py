"""Literal periodic angular primitive of a single C2 vector tensor polynomial.

Each call returns one displacement, its three second derivatives and both
first derivatives. A trailing control axis is differentiated by this same
linear map. No derivative is obtained by differencing two returned positions.
"""
import numpy as np

import r775_true_annulus_data as source
import r811_literal_periodic_displacement as tensor
import r817_world_screw_and_all_position_jets as screw
import r821_true_material_closure_and_implicit_columns as closure


def mesh(build,level,ref):
    old=tensor.meshes(build,level,ref);p=build.ring.length
    if p!=2.*old['half']:raise ValueError('Inconsistent complete material circumference.')
    supports=closure.supports(build)
    marked=np.asarray([c+v*r for c,r in supports for v in (-1.,-.5,0.,.5,1.)])
    s=tensor.merge_labels(np.r_[0.,p/2.,p,marked],old['sigma'])
    e=tensor.merge_labels([0.,screw.LEFT,screw.RIGHT,source.ANCHOR],old['ell'])
    hard=np.broadcast_to(((e<=screw.LEFT)|(e>=screw.RIGHT))[:,None],(len(e),len(s))).copy()
    return dict(ell=e,sigma=s,half=p/2.,hard_vertices=hard,level=level,refinement=ref)


def poly_integral(coeff,t):
    return t*np.polynomial.polynomial.polyval(t,np.asarray(coeff)/np.arange(1,len(coeff)+1))


def primitive_term(nodes,labels,k,values):
    """Primitive and full mean of the k-th left/right Hermite nodal data.

    values has angular index first and flattened independent operands after it.
    Only the two local vertices and the exact full-cell primitive prefix enter.
    """
    P=nodes[-1]-nodes[0];s=np.mod(labels-nodes[0],P)
    ix=np.clip(np.searchsorted(nodes,s+nodes[0],side='right')-1,0,len(nodes)-2)
    width=np.diff(nodes);local=s-(nodes[ix]-nodes[0]);t=local/width[ix]
    coeff=tensor.HERMITE[k];unit=poly_integral(coeff,1.);sign=(-1.)**k
    scale=width**(k+1)
    full=(unit*scale)[:,None]*(values[:-1]+sign*values[1:])
    prefixes=np.concatenate((np.zeros_like(values[:1]),np.cumsum(full,axis=0)),axis=0)
    left=scale[ix]*poly_integral(coeff,t)
    right=sign*scale[ix]*(unit-poly_integral(coeff,1.-t))
    out=prefixes[ix]+left[:,None]*values[ix]+right[:,None]*values[ix+1]
    mean=prefixes[-1]/P
    return out-s[:,None]*mean,mean


def read(grid,C,ell,sigma,second=True):
    e=np.asarray(ell,float);s=np.asarray(sigma,float);E=grid['ell'];S=grid['sigma']
    nr,ns=len(E),len(S);shape=C.shape[4:]
    if C.shape[:4]!=(3,3,nr,ns):raise ValueError('Wrong literal primitive input tensor.')
    if not len(e) or not len(s):raise ValueError('Missing true meridian or angular label.')
    R=tensor.weights(np.log1p(E/source.HC),np.log1p(e/source.HC),False)
    Sw=tensor.weights(S,s,True)
    result={pair:np.zeros((len(e),len(s),*shape),dtype=C.dtype) for pair in tensor.DER[:6 if second else 3]}
    means=np.zeros((3 if second else 2,len(e),*shape),dtype=C.dtype)
    for rd in range(len(means)):
        for k in range(3):
            block=sum(R[rd][a]@C[a,k].reshape(nr,-1) for a in range(3))
            v=block.reshape(len(e),ns,-1).transpose(1,0,2).reshape(ns,-1)
            prim,mean=primitive_term(S,s,k,v)
            def unpack(x):
                return x.reshape(len(s),len(e),*shape).swapaxes(0,1)
            result[rd,0]+=unpack(prim)
            means[rd]+=mean.reshape(len(e),*shape)
            if (rd,1) in result:result[rd,1]+=unpack(Sw[0][k]@v-mean)
            if (rd,2) in result:result[rd,2]+=unpack(Sw[1][k]@v)
    inv=(1./(e+source.HC)).reshape((-1,)+(1,)*(1+len(shape)))
    if second:
        result[2,0]=(result[2,0]-result[1,0])*inv**2
        result[1,1]*=inv
    result[1,0]*=inv
    im=inv[:,0]
    if second:means[2]=(means[2]-means[1])*im**2
    means[1]*=im
    return dict(jets=np.stack([result[p] for p in tensor.DER[:6 if second else 3]]),
                angular_velocity_mean_and_radial_derivatives=means)


def stencil(grid,ell):
    E=grid['ell'];ix=np.clip(np.searchsorted(E,ell,side='right')-1,0,len(E)-2)
    lo=max(0,int(ix.min())-1);hi=min(len(E),int(ix.max())+3)
    if hi-lo<4:
        lo=max(0,min(lo,len(E)-4));hi=min(len(E),max(hi,lo+4))
    if not (lo<=int(ix.min()) and hi>=int(ix.max())+2):
        raise ValueError('Invalid literal radial interpolation stencil.')
    return lo,hi,{**grid,'ell':E[lo:hi],'hard_vertices':grid['hard_vertices'][lo:hi]}
