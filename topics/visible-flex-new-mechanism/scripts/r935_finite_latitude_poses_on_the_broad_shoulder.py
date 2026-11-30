"""Rigid Euclidean motion of each material latitude of the actual R=.90 shell."""
import numpy as np
from scipy.linalg import lstsq
from r885_complete_named_scientific_operands import aid
from r932_common_closed_phase_flow_and_visible_stationary_caps import rotate
from r935_ordered_ball_and_reference_diameter_convex_cuts import Phase
from r935_actual_whole_image_witness_and_signed_restoration_columns import hold_model

PIVOT=np.array([11/40,0.,.7])
AXES=np.eye(3)


def axis_table(axis,a,da,dda):
    K=np.cross(np.broadcast_to(axis,(3,3)),AXES).T
    KK=K@K
    si=np.sin(a)[:,None,None];co=np.cos(a)[:,None,None]
    B=co*K+si*KK
    return (AXES+si*K+(1-co)*KK,
            B*da[:,None,None],
            B*dda[:,None,None]+(-si*K+co*KK)*da[:,None,None]**2)


def product(lo,hi):
    x,dx,hx=lo;y,dy,hy=hi
    return x@y,dx@y+x@dy,hx@y+2*dx@dy+x@hy


class Posed:
    def __init__(self,parent,basis,coeff):
        self.parent=parent;self.base=parent.base;self.book=parent.book;self.basis=basis
        self.coeff=np.asarray(coeff,float)
        if self.coeff.shape!=(basis.radial_count,6) or not np.isfinite(self.coeff).all():
            raise ValueError('invalid whole-latitude coefficients')
        self._tag=['rigid latitude motion about fixed world point',parent.tag(),basis.name,aid(self.coeff)]
    def tag(self):return self._tag
    def original(self,*args):return self.parent.original(*args)
    def added_displacement(self):return self.parent.added_displacement()+float(np.max(np.linalg.norm(self.coeff[:,:3],axis=1)))+8.
    def orbit(self,y,p,beta):
        y,p=np.broadcast_arrays(np.asarray(y,float),np.asarray(p,float))
        def read():
            src=self.parent.orbit(y,p+beta,0.)['six'].reshape(-1,6,3)
            a,b,c=(self.basis.radial(y.ravel(),nu=k)@self.coeff for k in range(3))
            rotations=[axis_table(AXES[k],a[:,3+k],b[:,3+k],c[:,3+k]) for k in range(3)]
            R,Ry,Ryy=product(rotations[2],product(rotations[1],rotations[0]))
            mul=lambda A,x:(A@x[:,:,None])[:,:,0]
            X,ty,tp,yy,yp,pp=src.swapaxes(0,1);z=X-PIVOT
            six=np.stack([PIVOT+mul(R,z)+a[:,:3],
                mul(R,ty)+mul(Ry,z)+b[:,:3],mul(R,tp),
                mul(R,yy)+2*mul(Ry,ty)+mul(Ryy,z)+c[:,:3],
                mul(R,yp)+mul(Ry,tp),mul(R,pp)],axis=1)
            if not np.isfinite(six).all():raise ArithmeticError('nonfinite latitude pose')
            return dict(six=rotate(six,beta).reshape(*y.shape,6,3))
        return self.book.unit('finite SE3 latitude and its two material derivatives',
                              [self.tag(),aid(y),aid(p),float(beta)],read)


def projection(v,z):
    return np.concatenate([v,np.cross(z,v)],axis=1)


def points_row(phase,index,axis,basis):
    if phase.iy[index]<0:return np.zeros(basis.radial_count*6)
    ang=phase.beta
    ca,sa=np.cos(ang),np.sin(ang)
    C=np.array([[ca,-sa,0.],[sa,ca,0.],[0.,0.,phase.sign[index]]])
    x=C@phase.base[index,0]-PIVOT
    v=C@axis
    return np.outer(basis.radial(phase.y[phase.iy[index]]),np.r_[v,np.cross(x,v)]).ravel()


def witness_rows(surface,grids,basis,geometry):
    _,_,events=hold_model(surface,grids,basis,geometry)
    rows=[];res=[];phases={}
    for e in events:
        nr=next(i for i,g in enumerate(grids) if g.observer.id==e['grid'])
        def frame(beta):
            if (nr,beta) not in phases:phases[nr,beta]=Phase(surface,grids[nr],beta)
            return phases[nr,beta]
        zero=frame(0.);src=frame(e['source_phase']);tgt=frame(e['target_phase'])
        i,j=e['diameter_pair'];ed=(zero.base[i,0]-zero.base[j,0])/e['diameter']
        ix=e['source'];ws=np.array(e['weights']);face=e['face']
        v=(src.base[ix,0]-ws@tgt.base[face,0])/e['distance']
        row=.30*(points_row(zero,i,ed,basis)-points_row(zero,j,ed,basis))-points_row(src,ix,v,basis)
        for vertex,w in zip(face,ws,strict=True):row+=w*points_row(tgt,vertex,v,basis)
        rows.append(row);res.append(max(.30*e['diameter']+.012-e['distance'],0.))
    return np.asarray(rows).reshape(-1,6*basis.radial_count),np.asarray(res)


def system(surface,grids,basis):
    data=[];jac=[];rhs=[]
    for g in grids:
        sx=surface.orbit(g.y,g.p,0.)['six']
        x,ty,tp=sx[:,0]-PIVOT,sx[:,1],sx[:,2]
        E=(ty*ty).sum(1);F=(ty*tp).sum(1);G=(tp*tp).sum(1)
        W=ty-(F/G)[:,None]*tp
        S=(W*W).sum(1);m=g.L[:,0,0];d=g.L[:,1,1]
        if np.min(S)<=0 or np.max(np.abs(g.L[:,1,0]))>1e-12:raise ArithmeticError('positive orthogonal target required')
        a=basis.radial(g.y,nu=1)
        w=np.sqrt((g.radial_weights[:,None]*g.angular_weights[None,:]).ravel())
        def tensor(v):return (a[:,:,None]*projection(v,x)[:,None,:]).reshape(len(a),-1)
        j=np.vstack([tensor(2*W/S[:,None])*w[:,None],tensor(tp/(m*d)[:,None])*w[:,None]])
        r=np.r_[np.log(S/(m*m))*w,F/(m*d)*w]
        jac.append(j);rhs.append(r)
        n=np.cross(ty,tp);n/=np.linalg.norm(n,axis=1)[:,None]
        projections=[tensor(np.broadcast_to(axis,x.shape))/m[:,None]*w[:,None] for axis in AXES]
        data.append((np.vstack(projections),ty,tp,F,G,W,S,m,n,w,g.y))
    return np.vstack(jac),np.concatenate(rhs),data


def proposals(surface,grids,basis,geometry,level):
    J,r,data=system(surface,grids,basis)
    H,h=witness_rows(surface,grids,basis,geometry)
    x=np.linspace(0.,1.,51);B=np.kron(basis.radial(x,nu=2),np.eye(6))/np.sqrt(len(x))
    base=np.vstack([J,level['pose_witness']*H/np.sqrt(max(1,len(H))),level['pose_bend']*B])
    rest=np.r_[r,level['pose_witness']*h/np.sqrt(max(1,len(h))),np.zeros(len(B))]
    opts=[('Schur and signed shear',base,-rest)]
    for sign in (-1.,1.):
        mats=[];rhs=[]
        for P,ty,tp,F,G,W,S,m,n,w,y in data:
            # Supply missing normal speed only after removing the tangential shear.
            v=(np.minimum(1.,m/np.sqrt(S))-1)[:,None]*W-(F/G)[:,None]*tp
            v+=sign*np.sqrt(np.maximum(0.,m*m-S))[:,None]*n
            rhs.extend((v[:,j]*w/m for j in range(3)));mats.append(P)
        opts.append(('normal velocity '+str(sign),np.vstack([base,*mats]),np.r_[-rest,*rhs]))
    result=[]
    for name,M,b in opts:
        q,_,rank,_=lstsq(M,b,cond=1e-10,lapack_driver='gelsy');q=q.reshape(basis.radial_count,6)
        limit=min(1.,level['pose_trans']/max(1e-12,np.linalg.norm(q[:,:3],axis=1).max()),
                  level['pose_angle']/max(1e-12,np.linalg.norm(q[:,3:],axis=1).max()))
        result.append((name,q*limit,dict(rank=int(rank),rows=len(b),cap=limit)))
    return result


def check(surface,grids,basis,seed,eps):
    J,r,_=system(surface,grids,basis);rng=np.random.default_rng(seed)
    q=rng.normal(size=(basis.radial_count,6));q/=np.linalg.norm(q)
    traces=[]
    for sign in (-1,1):
        trial=Posed(surface,basis,sign*eps*q)
        _,rr,_=system(trial,grids,basis);traces.append(rr)
    fd=(traces[1]-traces[0])/(2*eps)
    return float(np.linalg.norm(fd-J@q.ravel())/max(1.,np.linalg.norm(fd)))
