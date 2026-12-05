"""Finite radial shape steps keep both hard collars, the true cylinder and the physical height-bearing chart."""
import numpy as np
from scipy.interpolate import BSpline
import r938_control_finite_cartesian_shape_changes_with_the_actual_covariant_accelerations_and_two_moving_normal_ball_tests as cone
import r938_regularize_the_diameter_hull_weights_and_smooth_two_complete_displaced_wide_surfaces_inside_their_certified_convex_hulls as sampled
import r938_move_signed_cartesian_coefficients_before_the_fixed_diameter_map_and_differentiate_the_true_transported_two_jet as signed
import r938_fit_a_smooth_ambient_barrier_inside_the_complete_diameter_slabs_of_two_reflected_nonround_polar_caps as prox
import r938_move_the_intrinsic_pole_before_immersing_the_complete_nonround_spherical_cap_and_transport_its_true_two_jets as hard


class Directions:
    def __init__(self,c,L,s,angle,scale,modes):
        self.c,self.s,self.u=c,s,angle
        self.rows=[];self.groups=[];g=0
        for l,h in ((0.,c.s0),(c.s1,L)):
            d=h-l;l+=.024*d;h-=.024*d
            internal=l+(h-l)*np.asarray(scale)
            knots=np.r_[[l]*6,internal,[h]*6]
            count=len(knots)-6;bank=BSpline(knots,np.eye(count)[:,3:-3],5,extrapolate=False)
            radial=[np.nan_to_num(bank(s,j)) for j in range(3)]
            for j in range(count-6):
                b,bt,btt=(y[:,j] for y in radial)
                for k in range(modes+1):
                    for off in ([0.] if k==0 else [0.,-np.pi/2]):
                        t=k*angle+off;z=np.cos(t);zu=-k*np.sin(t);zuu=-k*k*z
                        self.rows.append(np.stack((b*z,bt*z,b*zu,btt*z,bt*zu,b*zuu)))
                        self.groups.append(g)
                g+=1
        self.groups=np.asarray(self.groups)

    def horizontal(self,W):
        T=W.copy();T[0]-=self.c.center
        axis=self.c.R[:,2]
        return T-np.einsum('kni,i->kn',T,axis)[:,:,None]*axis

    def apply(self,W,coef):
        h=self.horizontal(W);b=np.einsum('j,jkn->kn',coef,np.asarray(self.rows))
        return W+hard.multiply(b,h)


def preimage(W,T,barrier):
    P=barrier.body;X=W.copy()
    for j in range(0,W.shape[1],64):
        ix=slice(j,j+64);y=W[0,ix]
        t=1+(y@P.q.T-P.u)/P.b;active=np.any(t>0,axis=0)
        if active.any():
            _,g,_,_=prox.functions(t[:,active])
            X[0,ix]+=barrier.alpha*(g*P.b[active])@P.q[active]
    H=np.linalg.inv(T.J)
    for j in (1,2):X[j]=np.einsum('nij,nj->ni',H,W[j])
    for k,j,l in ((3,1,1),(4,1,2),(5,2,2)):
        X[k]=np.einsum('nij,nj->ni',H,W[k])+np.einsum('nijk,nj,nk->ni',T.T,W[j],W[l])
    return X


def choose(ws,coords,M,hardcloud,r,L,barrier,opt,c,stage):
    W=ws[0];s,u=coords[0];v=np.unique(s);p=M.radius(v)[np.searchsorted(v,s)].ravel();lam=M.lapse(s).ravel()
    scale=np.column_stack((1/(L*lam),1/p))
    U=np.stack((W[1].reshape(-1,3)*L,W[2].reshape(-1,3)),axis=1)*scale[:,:,None]
    Ji=np.broadcast_to(np.eye(2),(len(U),2,2))
    sites=sampled.Sites(ws,coords,(Ji,U,scale),hardcloud,r,r,float(M.length(L)),opt)
    x,phi=sites.coord
    bank=Directions(c,L,x,phi,opt['radial'][stage%len(opt['radial'])],opt['modes'])
    trans=signed.Transfer(sites.W,barrier)
    X=preimage(sites.W,trans,barrier)
    H=bank.horizontal(X);col=[]
    for b in bank.rows:
        ds=sites.column(trans.col(hard.multiply(b,H)),L)
        col.extend((ds,((-ds[0][0],-ds[0][1]),(-ds[1][0],-ds[1][1]),-ds[2],-ds[3])))
    blocks=[]
    for j,ops in enumerate((sites.bends,sites.chords)):
        blocks.append((ops.base,np.stack([a[j][0] for a in col],axis=-1),np.stack([a[j][1] for a in col],axis=1)))
    dm=np.stack([a[2] for a in col],axis=1)
    gaps=((sites.anchor[:,None]-np.array([p[2] for p in sites.paths]))/float(M.length(L))).ravel()
    linear=[(2,sites.m,dm),(2,-sites.m,-dm),(3,gaps,np.stack([a[3] for a in col],axis=1))]
    sol,rows=cone.exchange(blocks,linear,np.repeat(bank.groups,2),opt['weights'],opt['mass'],opt['passes'])
    coef=sol[::2]-sol[1::2]
    if max(np.bincount(bank.groups,abs(coef)))>=.8:raise ArithmeticError('Lost global positive radial scale')
    return coef,dict(exchange=rows,largest_group=float(max(np.bincount(bank.groups,abs(coef)))),coefficients=len(coef))


def apply(W,coords,c,L,opt,stage,coef):
    s,u=coords;flat=W.reshape(6,-1,3)
    out=np.empty_like(flat)
    for k in range(0,flat.shape[1],512):
        sl=slice(k,k+512)
        bank=Directions(c,L,s.ravel()[sl],u.ravel()[sl],opt['radial'][stage%len(opt['radial'])],opt['modes'])
        out[:,sl]=bank.apply(flat[:,sl],coef)
    return out.reshape(W.shape)
