"""Material-labeled rigid minimax bounds for two sampled poses. Both orthogonal components are included."""
import numpy as np
from scipy.optimize import minimize_scalar
from scipy.spatial import ConvexHull
from scipy.spatial.distance import cdist
from r940_three_gram_components_and_true_all_phase_reach_on_the_large_rounded_shell import measured


def diameter(x):
    v=ConvexHull(x).vertices
    D=0.;pair=None
    for a in range(0,len(v),180):
        i=v[a:a+180];dist=cdist(x[i],x[v]);j,k=np.unravel_index(dist.argmax(),dist.shape)
        if dist[j,k]>D:D=float(dist[j,k]);pair=(int(i[j]),int(v[k]))
    return D,pair


def pose(x,y,w,parity):
    x0=w@x;y0=w@y;xx=x-x0;yy=y-y0;M=(yy*w[:,None]).T@xx
    U,d,V=np.linalg.svd(M,full_matrices=False)
    op=np.ones(3);op[-1]=parity*(1 if np.linalg.det(U@V)>=0 else -1)
    R=(U*op)@V;t=y0-R@x0;err=y-x@R.T-t
    r2=np.einsum('ij,ij->i',err,err)
    return float(w@r2),R,t,r2,M,d,V


def component(x,y,parity,rounds):
    n=len(x);w=np.zeros(n)
    ids=np.unique(np.r_[np.linspace(0,n-1,min(13,n),dtype=int),np.argmax(x,axis=0),np.argmin(x,axis=0),
                         np.argmax(y,axis=0),np.argmin(y,axis=0)])
    w[ids]=1/len(ids);best_upper=np.inf;best_lower=-1.;upper=None
    for step in range(rounds+1):
        cost,R,t,d2,M,d,V=pose(x,y,w,parity);j=int(d2.argmax())
        if d2[j]<best_upper:best_upper=float(d2[j]);upper=(R.copy(),t.copy(),j)
        if cost>best_lower:best_lower=cost;best=w.copy()
        if step==rounds or best_upper-best_lower<1e-11*max(1.,best_upper):break
        # Exchange mass between an active best-aligned label and the worst current one.
        active=np.flatnonzero(w>1e-14)
        i=int(active[np.argmin(d2[active])]);away=d2[j]-d2[i]
        if w[i]>.002 and away>1.3*(d2[j]-cost):
            direction=np.zeros(n);direction[j]+=1.;direction[i]-=1.;bound=w[i]
        else:
            direction=-w.copy();direction[j]+=1.;bound=1.
        if bound<=1e-15:break
        def moments(v):
            return v@x,v@y,(y*v[:,None]).T@x,float(v@(np.sum(x*x,axis=1)+np.sum(y*y,axis=1)))
        base=moments(w);change=moments(direction)
        def objective(a):
            cx,cy,C,T=(v+a*u for v,u in zip(base,change,strict=True))
            C=C-cy[:,None]*cx[None,:];s=np.linalg.svd(C,compute_uv=False)
            sign=1 if np.linalg.det(C)>=0. else -1
            return -(T-cx@cx-cy@cy-2*(s[0]+s[1]+parity*sign*s[2]))
        opt=minimize_scalar(objective,bounds=(0.,bound),method='bounded',options=dict(xatol=1e-9,maxiter=28))
        value,gain=min((objective(bound),bound),(opt.fun,opt.x),(-cost,0.))
        if gain==0:break
        w=np.maximum(0.,w+gain*direction);w/=w.sum()
    w=best;cost,R,t,r2,M,d,V=pose(x,y,w,parity);ids=np.flatnonzero(w>0.)
    s=max(float(d[0])*1e-12,1e-12);P=(V.T*np.maximum(d,s))@V
    return dict(parity=parity,lower_squared=cost,upper_squared=best_upper,weights=w[ids],indices=ids,
                rotation=R,translation=t,upper_rotation=upper[0],upper_translation=upper[1],upper_worst=upper[2],
                covariance=M,nuclear_majorant_P=P,singular_values=d)


@measured('direct_material_correspondence_weighted_rigid_alignment_both_orthogonal_components')
def registration(x,y,rounds=36):
    x=np.asarray(x,float);y=np.asarray(y,float)
    if x.shape!=y.shape or x.ndim!=2 or x.shape[1]!=3 or not np.isfinite(x).all() or not np.isfinite(y).all():
        raise ValueError('two finite labeled Cartesian point arrays are required')
    parts=[component(x,y,k,rounds) for k in (1,-1)]
    il=int(np.argmin([z['lower_squared'] for z in parts]));iu=int(np.argmin([z['upper_squared'] for z in parts]))
    return dict(lower=float(np.sqrt(max(0.,parts[il]['lower_squared']))),finite_upper=float(np.sqrt(parts[iu]['upper_squared'])),
                lower_component=il,upper_component=iu,components=parts,
                directed_certificate=False,whole_spatial_or_temporal_upper=False)


def labels(count=48,rings=14,C=True):
    # Every entry is a pair of observations of the same material label.
    cuts=[('tube',np.unique(np.r_[np.linspace(0,6.5,rings),.1,2.4246031746031744,4.663,4.75])),
          ('upper',np.linspace(0,1,7)),('lower',np.linspace(0,1,7)),
          ('upper-flat',np.linspace(1.13,1.66 if C else 1.16,4)),('lower-flat',np.r_[.0,.115,.24,.32])]
    z=[]
    for k,t in cuts:
        tt,p=np.meshgrid(t,(.138+np.arange(count))*2*np.pi/count,indexing='ij');z.append((k,tt.ravel(),p.ravel()))
    return z


def immutable_cap(count):
    from r940b_tilted_blind_cap_and_curved_tube_physical_two_jets import upper_static
    from r912_entire_displaced_and_folded_closed_shell_observations import MARKS
    rr,pp=np.meshgrid([0.,.15,.265,.305,.67,.93,1.13],np.arange(count)*2*np.pi/count,indexing='ij')
    x=(rr*np.cos(pp)).ravel();y=(rr*np.sin(pp)).ravel()
    marker=[m for m in MARKS if m[2]!=4]
    x=np.r_[x,[m[0] for m in marker]];y=np.r_[y,[m[1] for m in marker]]
    return upper_static(x,y)[0]


def rotation(beta):
    co,si=np.cos(beta),np.sin(beta)
    return np.array([[co,si,0.],[-si,co,0.],[0.,0.,1.]])


@measured('physical_labeled_whole_yaw_poses_after_euclidean_alignment_and_current_whole_diameter')
def yaw_report(w,D0,C=True,count=48,rings=14,steps=8,rounds=28):
    if count%steps:raise ValueError('the phase and angular assembly lattices must coincide')
    labs=labels(count,rings,C);cap=immutable_cap(count)
    rings0=[w.six(k,t,p)[:,0].reshape(-1,count,3) for k,t,p in labs];X=np.vstack([a.reshape(-1,3) for a in rings0]+[cap])
    diameter0,pair=diameter(X);dref=max(float(D0),diameter0)
    scans=[];best=None
    for i in range(1,steps):
        j=count*i//steps;beta=2*np.pi*i/steps;R=rotation(beta)
        Y=np.vstack([np.roll(v,-j,axis=1).reshape(-1,3)@R.T for v in rings0]+[cap])
        z=registration(X,Y,rounds);z['phase_turn']=[i,steps]
        scans.append([i,z['lower'],z['finite_upper']])
        if best is None or z['lower']>best['lower']:best=z
    return dict(material_displacement_lower_on_sampled_coordinates=best['lower'],
                sampled_ratio=best['lower']/dref,sampled_initial_D=dref,label_cloud_diameter=diameter0,diameter_pair=pair,
                best=best,phase_summaries=scans,angle_count=count,rings_parameter=rings,
                phase_count=steps,number_of_same_material_points=len(X),continuous_verified=False)
