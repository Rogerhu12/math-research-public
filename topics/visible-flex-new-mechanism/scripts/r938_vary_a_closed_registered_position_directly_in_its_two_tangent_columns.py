"""Direct physical variations of a clamped position, in the original material labels."""
import numpy as np
from scipy.interpolate import BSpline
from scipy.optimize import linprog
from scipy import sparse

import r938_fit_distinct_positive_normal_branches_and_one_released_material_clock_for_three_free_caps as joint

old,free=joint.old,joint.free
orders=free.TERMS
dot=joint.polar.dot


def hermite_donor(cm,x,u):
    """A full-length vector Hermite connector having the same two end jets as cm."""
    ends=(old.endpoint_tables(cm.wa,cm.cap,'left',u,cm.H,cm.stem),cm.cap.jets(u,cm.H))
    ret=[]
    for i,j in orders:
        val=np.zeros((len(x),len(u),3))
        for name,trace in zip(('left','right'),ends,strict=True):
            for h in range(3):
                weight=old.hermite_weight(x,name,h,i,cm.L,1.)
                val+=weight[:,None,None]*trace[h,j][None,:,:]
        ret.append(val)
    return np.array(ret)


class PhysicalRows:
    """The two-jet of a single vector-valued function, affine in all controls.

    The first control mixes the full-length Hermite map and the recovered closed
    map. A vertical cap translation has a full-length quintic transition. Each
    tensor B-spline Fourier coefficient has zero radial two-jet at the two ends.
    """
    def __init__(self,cm,x,u,p,radial,angular):
        self.x,self.u,self.p=x,u,p
        self.length=cm.L
        self.radial,self.angular=radial,angular
        self.n=2+3*radial*angular
        self.donor=hermite_donor(cm,x,u)
        self.difference=cm.values(x,u)-self.donor
        self.height=np.zeros_like(self.donor)
        self.radius_shape=(len(x),len(u))
        knots=np.r_[np.zeros(3),np.linspace(0.,1.,radial+4),np.ones(3)]
        basis=BSpline(knots,np.eye(radial+6)[:,3:-3],3)
        self.rad=[basis(x,nu=i)/cm.L**i for i in range(3)]
        self.ang=[]
        for ax in range(3):
            k=2*np.arange(angular)+(0 if ax==2 else 1)
            f=np.sin if ax==1 else np.cos
            self.ang.append([f(u[:,None]*k+j*np.pi/2)*k**j for j in range(3)])
        for m,(i,j) in enumerate(orders):
            if j==0:
                self.height[m,:,:,2]=old.hermite_weight(x,'right',0,i,cm.L,1.)[:,None]

    def state(self,y):
        W=self.donor+y[0]*self.difference+y[1]*self.height
        co=y[2:].reshape(3,self.radial,self.angular)
        for ix,(i,j) in enumerate(orders):
            for ax in range(3):
                W[ix,...,ax]+=(self.rad[i]@co[ax])@self.ang[ax][j].T
        return W

    def rows(self,grad,ir,iu):
        # grad has one row of six physical 3-vectors per selected material site.
        cols=[np.einsum('pja,jpa->p',grad,self.difference[:,ir,iu])[:,None],
              np.einsum('pja,jpa->p',grad,self.height[:,ir,iu])[:,None]]
        for ax in range(3):
            block=np.zeros((len(ir),self.radial,self.angular))
            for m,(i,j) in enumerate(orders):
                block+=grad[:,m,ax,None,None]*self.rad[i][ir,:,None]*self.ang[ax][j][iu,None,:]
            cols.append(block.reshape(len(ir),-1))
        return np.column_stack(cols)


def measurements(W,p,r,ball):
    X,T,U,TT,TU,UU=W
    inv_p=1/p[:,None,None]
    V=U*inv_p
    A=TT;B=TU*inv_p;C=UU*inv_p**2
    cross=np.cross(V,T)
    area=np.linalg.norm(cross,axis=-1)
    N=cross/np.maximum(area,1e-15)[...,None]
    I=np.stack((dot(T,T),dot(T,V),dot(T,V),dot(V,V)),axis=-1).reshape((*area.shape,2,2))
    II=-np.stack((dot(A,N),dot(B,N),dot(B,N),dot(C,N)),axis=-1).reshape(I.shape)
    ev,vec=np.linalg.eigh(I)
    vals={'stretch':ev[...,1]-1,'compression':1-ev[...,0]}
    directions={'stretch':vec[...,1],'compression':vec[...,0]}
    for name,sign in [('curvature_plus',1),('curvature_minus',-1)]:
        eig,ray=np.linalg.eigh(sign*r*II-I)
        vals[name]=eig[...,1];directions[name]=ray[...,1]
    vals['ball']=dot(X,X)/ball**2-1
    vals['support']=(r*area-dot(X,cross))/ball
    return vals,directions,(X,T,V,A,B,C,N,cross,area)


def differential(keys,ir,iu,W,p,r,ball,dirs,body):
    X,T,V,A,B,C,N,cr,area=[v[ir,iu] for v in body]
    ip=1/p[ir,None]
    g=np.zeros((len(ir),6,3))
    if keys=='ball':
        g[:,0]=2*X/ball**2
        return g
    if keys=='support':
        b=(r*N-X)/ball
        g[:,0]=-cr/ball
        g[:,1]=np.cross(b,V)
        g[:,2]=ip*np.cross(T,b)
        return g
    ray=dirs[keys][ir,iu];a,b=ray[:,:1],ray[:,1:]
    tangent=a*T+b*V
    if keys in ('stretch','compression'):
        sign=1 if keys=='stretch' else -1
        g[:,1]=2*sign*a*tangent;g[:,2]=2*sign*b*ip*tangent
        return g
    sign=1 if keys=='curvature_plus' else -1
    second=a*a*A+2*a*b*B+b*b*C
    nload=-sign*r*(second-dot(second,N)[:,None]*N)/np.maximum(area[:,None],1e-15)
    g[:,1]=-2*a*tangent+np.cross(nload,V)
    g[:,2]=ip*(-2*b*tangent+np.cross(T,nload))
    g[:,3]=-sign*r*a*a*N
    g[:,4]=-sign*r*2*a*b*ip*N
    g[:,5]=-sign*r*b*b*ip**2*N
    return g


def block_winners(field,nx,nu,extra):
    out=[]
    for rr in np.array_split(np.arange(field.shape[0]),min(nx,field.shape[0])):
        for aa in np.array_split(np.arange(field.shape[1]),min(nu,field.shape[1])):
            sub=field[np.ix_(rr,aa)]
            i,j=np.unravel_index(np.argmax(sub),sub.shape)
            out.append(rr[i]*field.shape[1]+aa[j])
    if extra:
        k=min(extra,field.size)
        out.extend(np.argpartition(field.ravel(),-k)[-k:].tolist())
    return np.unravel_index(np.unique(out),field.shape)


def envelope(G,y,opt,working=False):
    W=G.state(y)
    vals,dirs,body=measurements(W,G.p,opt['test_tube_radius'],opt['test_origin_ball'])
    scales=opt['risk_scales']
    maxima={k:float(np.max(v)) for k,v in vals.items()}
    score=max(0.,*(scales[k]*v for k,v in maxima.items()))
    if not working:
        return score,maxima
    blocks=[];offsets=[]
    for k,v in vals.items():
        ir,iu=block_winners(v,opt['radial_blocks'],opt['angular_blocks'],opt['extra_worst'])
        diff=differential(k,ir,iu,W,G.p,opt['test_tube_radius'],opt['test_origin_ball'],dirs,body)
        blocks.append(scales[k]*G.rows(diff,ir,iu))
        offsets.append(scales[k]*v[ir,iu])
    return score,maxima,np.vstack(blocks),np.concatenate(offsets)


def direction(G,y,opt,height):
    score,maximum,J,b=envelope(G,y,opt,True)
    n=len(y)
    rate=np.asarray(opt['coordinate_trust'])
    bounds=[(max(-rate[0],-y[0]),min(rate[0],1-y[0])),
            (max(-rate[1],opt['height_min']-height-y[1]),min(rate[1],opt['height_max']-height-y[1]))]
    bounds.extend([(-rate[2],rate[2])]*(n-2))
    A=sparse.csr_matrix(np.column_stack((J,-np.ones(len(b)))))
    first=linprog(np.r_[np.zeros(n),1],A_ub=A,b_ub=-b,bounds=[*bounds,(0,None)],method='highs')
    if not first.success:return None,dict(status=first.message,score=score,prior=maximum)
    # Preserve most of the primary minimax reduction while minimizing size of
    # the physical correction. Unused high-frequency freedoms stay close to zero.
    limit=first.fun+.08*max(0.,score-first.fun)+1e-12
    I=sparse.eye(n,format='csr');Z=sparse.csr_matrix(J.shape)
    A=sparse.vstack((sparse.hstack((sparse.csr_matrix(J),Z)),
                     sparse.hstack((I,-I)),sparse.hstack((-I,-I))),format='csr')
    k=np.tile(1.+(.15*np.arange(G.angular))**2,3*G.radial)
    cost=np.r_[np.zeros(n),.2,1.,k]
    second=linprog(cost,A_ub=A,b_ub=np.r_[limit-b,np.zeros(2*n)],
                   bounds=[*bounds,*([(0,None)]*n)],method='highs')
    step=second.x[:n] if second.success else first.x[:n]
    return step,dict(status=first.message,sparse_status=second.message,score=score,
                     linear_floor=float(first.fun),prior=maximum,rows=len(b))
