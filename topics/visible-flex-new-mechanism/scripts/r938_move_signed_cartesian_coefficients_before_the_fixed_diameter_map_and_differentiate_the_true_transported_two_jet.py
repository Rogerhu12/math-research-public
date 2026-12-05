"""Unrestricted signed spatial variations before the injective ambient diameter map."""
import numpy as np
import r938_fit_a_smooth_ambient_barrier_inside_the_complete_diameter_slabs_of_two_reflected_nonround_polar_caps as prox
import r938_regularize_the_diameter_hull_weights_and_smooth_two_complete_displaced_wide_surfaces_inside_their_certified_convex_hulls as sampled
from r938_control_finite_cartesian_shape_changes_with_the_actual_covariant_accelerations_and_two_moving_normal_ball_tests import exchange, surface


class Transfer:
    def __init__(self,W,barrier):
        self.W=W;P=barrier.body
        self.J=[];self.T=[];self.D=[]
        for i in range(0,W.shape[1],56):
            y=W[0,i:i+56]
            arg=1.+(y@P.q.T-P.u)/P.b
            mask=np.any(arg>0,axis=0)
            q=P.q[mask];b=P.b[mask];t=arg[:,mask]
            _,_,second,third=prox.functions(t)
            z=np.maximum(t,0.)
            m=z/(1-z)
            fourth=m**2*(360+m*(960+m*(1080+m*(576+120*m))))
            H=np.broadcast_to(np.eye(3),(len(y),3,3)).copy()
            T=np.zeros((len(y),3,3,3));D=np.zeros((len(y),3,3,3,3))
            if mask.any():
                H+=barrier.alpha*np.einsum('nk,ki,kj->nij',second,q,q,optimize=True)
                T=barrier.alpha*np.einsum('nk,ki,kj,kl->nijl',third/b,q,q,q,optimize=True)
                D=barrier.alpha*np.einsum('nk,ki,kj,kl,km->nijlm',fourth/(b*b),q,q,q,q,optimize=True)
            self.J.extend(np.linalg.inv(H));self.T.extend(T);self.D.extend(D)
        self.J=np.asarray(self.J);self.T=np.asarray(self.T);self.D=np.asarray(self.D)

    def col(self,V):
        Y=self.W
        solve=lambda v:np.einsum('nij,nj->ni',self.J,v)
        T=lambda a,b:np.einsum('nijk,nj,nk->ni',self.T,a,b,optimize=True)
        D=lambda a,b,c:np.einsum('nijkl,nj,nk,nl->ni',self.D,a,b,c,optimize=True)
        out=np.empty_like(V)
        out[0]=solve(V[0])
        for i in (1,2):
            out[i]=solve(V[i]-T(out[0],Y[i]))
        for i,j,k in ((1,1,3),(1,2,4),(2,2,5)):
            out[k]=solve(V[k]-T(out[0],Y[k])-T(out[i],Y[j])-T(out[j],Y[i])-D(out[0],Y[i],Y[j]))
        return out


def primitives(part,rad,s,u,which,vectors):
    i,j=which
    t=part.k[i+1:i+4].mean();phi=part.shift+2*np.pi*j/part.nang
    b=part.jets(rad,u,which)
    n,t1,t2=vectors
    x=np.zeros_like(b);x[0]=(s-t)/part.L;x[1]=1/part.L
    a=np.zeros_like(b);a[0]=np.sin(u-phi);a[2]=np.cos(u-phi);a[5]=-a[0]
    P=sampled.hull.product
    return [b[...,None]*n,.7*P(b,x)[...,None]*n,.55*P(b,a)[...,None]*n,
            .72*b[...,None]*t1,.72*b[...,None]*t2]


def apply(W,s,u,part,groups,axes,coeff):
    base=part.radial_values(s)
    out=W.copy()
    for g,abc,row in zip(groups,axes,coeff):
        for scalar,column in zip(row,primitives(part,base,s,u,g,abc)):
            if scalar:out+=scalar*column
    return out


def propose(ws,coords,metric,hard,pathr,Lref,L,opt,stage,r,barrier):
    part=sampled.targets.Partition(L,opt,stage)
    ss=sampled.Sites(ws,coords,metric,hard,r,pathr,Lref,opt)
    x,u=ss.coord;rad=part.radial_values(x)
    weights=np.zeros(len(x))
    for ids in (ss.ki,ss.mi,ss.pi,ss.ai,ss.bi):
        weights[ids]+=(x[ids]>=0)/len(ids)
    rank=[weights@(rad[0][:,i]*part.angular_values(u,j)[0]) for i,j in part.groups]
    groups=[part.groups[j] for j in np.argsort(-np.asarray(rank))[:opt['groups']]]
    moved=Transfer(ss.W,barrier)
    W=ws[0];s0,u0=coords[0]
    n0=surface(W.reshape(6,-1,3))[1]
    axes=[];columns=[]
    for g in groups:
        i,j=g;sc=part.k[i+1:i+4].mean();uc=part.shift+2*np.pi*j/part.nang
        idx=int(np.argmin(((s0-sc)/L)**2+(.19*np.angle(np.exp(1j*(u0-uc))))**2))
        n=sampled.targets.unit(n0[idx])
        t=sampled.targets.unit(W[1].reshape(-1,3)[idx])
        axes.append((n,t,sampled.targets.unit(np.cross(n,t))))
        for field in primitives(part,rad,x,u,g,axes[-1]):
            pos=ss.column(moved.col(field),L)
            columns.extend((pos,((-pos[0][0],-pos[0][1]),(-pos[1][0],-pos[1][1]),-pos[2],-pos[3])))
    blocks=[]
    for j,ops in enumerate((ss.bends,ss.chords)):
        blocks.append((ops.base,np.stack([v[j][0] for v in columns],axis=-1),np.stack([v[j][1] for v in columns],axis=1)))
    dm=np.stack([v[2] for v in columns],axis=1)
    loss=((ss.anchor[:,None]-np.asarray([p[2] for p in ss.paths]))/Lref).ravel()
    linear=[(2,ss.m,dm),(2,-ss.m,-dm),(3,loss,np.stack([v[3] for v in columns],axis=1))]
    c,steps=exchange(blocks,linear,np.repeat(np.arange(len(groups)),10),opt['weights'],opt['mass'],opt['passes'])
    coeff=c.reshape(len(groups),5,2)
    return part,groups,axes,coeff[:,:,0]-coeff[:,:,1],dict(exchange=steps,controls=len(columns),material_sites=len(x))
