"""Finite nonpenetration intervals on true fixed-azimuth, fixed-height-coordinate radius fibers."""
import numpy as np
from scipy.sparse import csr_matrix,vstack,hstack
from scipy.spatial import cKDTree
import r938_control_the_covariant_acceleration_of_the_wide_annulus_while_moving_both_ends_of_its_normal_ball_pairs as trust


def support_interval(gap,slope,curvature):
    """The closed component of gap + slope*t - curvature*t*t/2 >= 0 containing zero."""
    if np.any(gap<0) or np.any(curvature<0):raise ValueError('The reference radius lies outside the support interval')
    lo=np.full(gap.shape,-np.inf);hi=-lo
    quadratic=curvature>0
    root=np.hypot(slope,np.sqrt(2*curvature*gap));large=root+abs(slope)
    small=np.divide(2*gap,large,out=np.zeros_like(gap),where=large>0)
    far=np.divide(large,curvature,out=np.full_like(large,np.inf),where=quadratic)
    plus=quadratic&(slope>=0);minus=quadratic&(slope<0)
    lo[plus],hi[plus]=-small[plus],far[plus];lo[minus],hi[minus]=-far[minus],small[minus]
    pos=~quadratic&(slope>0);neg=~quadratic&(slope<0)
    lo[pos]=-gap[pos]/slope[pos];hi[neg]=-gap[neg]/slope[neg]
    return lo,hi


def radial_matrix(surface,V):
    # At fixed world coordinates the horizontal radius is affine in both complete nets.
    rr,aa=surface.factors(V);weights=surface.bundle(V)
    products=(rr[0][...,None]*aa[0][...,None,:]).reshape(-1,surface.size)
    return csr_matrix(np.column_stack([products*w[0].reshape(-1,1) for w in weights]))


def make_windows(layout,center,options):
    s=layout.s
    Y,V=s.fields(layout.x,layout.u,center,True)
    _,initial=s.parent.fields(layout.x,layout.u,s.parent_z,True)
    J=radial_matrix(s,initial)
    X=Y[0].reshape(-1,3);r=V['radius'][0].ravel();eta=V['eta'][0].ravel();phi=V['phi'][0].ravel()
    lam=s.lam;b=1/layout.B
    if not 0<lam<=1:raise ValueError('The Taylor bounds here use 0 < lambda <= 1')
    fraction=options['radial_trust_fraction']
    if not 0<fraction<1:raise ValueError('The admitted radial range must remain positive')
    cap=fraction*r;low=-cap.copy();high=cap.copy();small=r-cap
    dr=np.stack((np.cos(phi),np.sin(phi),lam*eta*r**(lam-1)),axis=1)
    max_speed=np.hypot(1.,lam*abs(eta)*small**(lam-1))
    max_vertical_second=lam*(1-lam)*abs(eta)*small**(lam-2)
    report=[]
    for side,sign in enumerate((-1,1)):
        C=layout.static+sign*b*layout.norm
        points=np.unique((C[None,:,:]*layout.flips[:,None,:]).reshape(-1,3),axis=0)
        tree=cKDTree(points);nearest,at=tree.query(X,k=1)
        allowed=max(0.,b-float(np.min(nearest)))+options['hard_penetration_slack'][side]
        if not 0<=allowed<b:raise ValueError('Uninformative or negative allowed penetration')
        distance=b-allowed
        count=0
        nearby=tree.query_ball_point(X,distance+max_speed*cap+2e-12)
        for i,ids in enumerate(nearby):
            if not len(ids):continue
            D=X[i]-points[ids];d=np.linalg.norm(D,axis=1)
            if np.min(d)<=0:raise ValueError('Undefined fixed-ball support normal')
            n=D/d[:,None];gap=d-distance
            # The tiny nonnegative slack on the measured maximum covers coordinate roundoff here.
            lo,hi=support_interval(gap,n@dr[i],abs(n[:,2])*max_vertical_second[i])
            low[i]=max(low[i],float(np.max(lo)));high[i]=min(high[i],float(np.min(hi)));count+=len(ids)
        report.append(dict(sign=sign,sources=len(points),tested_pairs=count,incoming_penetration=float(b-nearest.min()),
            permitted_penetration=allowed,worst_site=np.unravel_index(np.argmin(nearest),V['radius'][0].shape)))
    if np.any(low>0) or np.any(high<0):raise ValueError('The finite radial trust does not include its center')
    return J,low,high,dict(sides=report,sites=len(r),minimum_width=float(np.min(high-low)),
        maximum_width=float(np.max(high-low)),median_width=float(np.median(high-low)),radial_trust_fraction=fraction)


def window_rows(layouts,c,opts):
    mats=[];lower=[];upper=[];recs=[]
    for grid in layouts:
        j,l,u,r=make_windows(grid,c,opts);mats.append(j);lower.append(l);upper.append(u);recs.append(r)
    return vstack(mats,format='csr'),np.concatenate(lower),np.concatenate(upper),recs


def peak_points(surface,controls,starts,options):
    """Bounded direct searches of the actual spectral radius on the fixed world chart."""
    from scipy.optimize import minimize
    def curvature(z):
        x,u=z
        W=surface.fields(np.array([x]),np.array([u]),controls,True)[0][:,0,0]
        _,T,U,A,M,C=W
        cross=np.cross(U,T);d=np.linalg.norm(cross)
        if d<=0:raise ValueError('A fixed physical chart lost rank')
        n=cross/d;G=np.array([[T@T,T@U],[T@U,U@U]])
        II=np.array([[n@A,n@M],[n@M,n@C]])
        inv=np.linalg.inv(np.linalg.cholesky(G))
        return float(np.max(abs(np.linalg.eigvalsh(inv@II@inv.T))))
    rad=np.array(options['peak_box']);lim=np.array([1.,np.pi/2])
    rows=[]
    for xy in starts:
        xy=np.asarray(xy);lo=np.maximum(0.,xy-rad);hi=np.minimum(lim,xy+rad)
        before=curvature(xy)
        res=minimize(lambda z:-curvature(z),xy,method='Powell',bounds=list(zip(lo,hi,strict=True)),
            options=dict(maxfev=options['peak_evaluations'],xtol=options['peak_xtol'],ftol=options['peak_ftol']))
        final=float(-res.fun);best,at=(final,res.x) if final>before else (before,xy)
        rows.append(dict(start=xy.tolist(),incoming=before,location=at.tolist(),value=best,
            calls=int(res.nfev)+1,status=int(res.status),box=[lo.tolist(),hi.tolist()]))
    return rows
