"""Cross-region support separation on the old inner-to-outer center direction."""
import numpy as np
from scipy.spatial import cKDTree


def unsigned_values(w,body,cover,coeff):
    val=((w@(body.axes/2.**20).T)**body.deg)@coeff
    for n in body.marks:
        t=np.maximum(0.,(w@n-.885)/(1.-.885))
        val*=1.-np.minimum(t,1.)**4
    for p,r in zip(*cover):
        near=(r+body.cut.padding)**2;far=(r+2*body.cut.padding)**2
        z=np.clip((2.-2*(w@p)-near)/(far-near),0.,1.)
        val*=z**4*(35.-84*z+70*z*z-20*z**3)
    return val


def mixed_window(q,X,n,body,cover,coeff,R):
    sig=body.cut.signs(q);a=X-R*n;b=X+R*n
    width=2*np.sum(abs(coeff)*(np.linalg.norm(body.axes/2.**20,axis=1)**body.deg))
    stats=dict(possible=0,old_gap_min=None,new_gap_min=None,amplitude_limit=1.,amplitude_bound=float(width))
    if not np.any(coeff):return stats
    for side in (-1,1):
        ia=np.flatnonzero(sig==side);ib=np.flatnonzero(sig==-side)
        if not len(ia) or not len(ib):continue
        # Outside 2R+width the old separating plane already handles the largest possible mixed support.
        D=cKDTree(a[ia]).sparse_distance_matrix(cKDTree(b[ib]),2*R+width+2.e-12,output_type='coo_matrix')
        for j in range(0,D.nnz,2048):
            row=ia[D.row[j:j+2048]];col=ib[D.col[j:j+2048]];delta=b[col]-a[row]
            norm=np.linalg.norm(delta,axis=1)
            if np.any(norm<=0):raise ArithmeticError('coincident old inner/outer centers')
            w=delta/norm[:,None];gain=2*side*unsigned_values(w,body,cover,coeff)
            gap=norm-2*R;after=gap-gain
            stats['possible']+=len(gap)
            for key,x in (('old_gap_min',gap.min()),('new_gap_min',after.min())):
                stats[key]=float(x if stats[key] is None else min(x,stats[key]))
            live=(gain>0)&(gap<gain*stats['amplitude_limit'])
            if np.any(live):
                stats['amplitude_limit']=float(min(stats['amplitude_limit'],np.min(gap[live]/gain[live])))
    return stats
