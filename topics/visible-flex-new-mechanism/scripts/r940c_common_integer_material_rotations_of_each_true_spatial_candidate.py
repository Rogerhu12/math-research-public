"""Use one exact smooth integer material rotation on the complete marked sphere, at every physical phase."""
import numpy as np
from r940_three_gram_components_and_true_all_phase_reach_on_the_large_rounded_shell import measured
from r940b_leave_the_stationary_physical_metric_along_a_full_time_quadratic_spatial_path import label

MODES=(-3,-2,-1,1,2,3)


def gram_band(T,g):
    # Lower triangular Cholesky applied to the physical tangents in the actual local coordinates.
    a=g[:,0,0];b=g[:,1,0];c=g[:,1,1];s=c-b*b/a
    if not np.isfinite(g).all() or np.any(a<=0.) or np.any(s<=0.):raise ArithmeticError('unresolved original fixed material metric')
    x=T[:,0]/np.sqrt(a)[:,None];y=(T[:,1]-(b/a)[:,None]*T[:,0])/np.sqrt(s)[:,None]
    k=np.einsum('ni,ni->n',x,x)-1;l=np.einsum('ni,ni->n',y,y)-1
    m=np.einsum('ni,ni->n',x,y);r=np.hypot(.5*(k-l),m);z=.5*(k+l)
    return np.maximum(abs(z-r),abs(z+r))


def mass(X,Y,w,parity):
    w=np.asarray(w,float);w=w/np.sum(w)
    x=X-w@X;y=Y-w@Y
    C=(y*w[:,None]).T@x;S=w@np.sum(x*x+y*y,axis=1)
    u,a,vt=np.linalg.svd(C);sign=1 if np.linalg.det(u@vt)>=0 else -1
    return float(np.sqrt(max(0.,S-2*(a[0]+a[1]+parity*sign*a[2]))))


class Windings:
    def __init__(self,d,points,keep,D):
        self.d=d;self.points=points;self.keep=keep;self.D=D
        # Include both terminal caps and the full meridian; these are genuine same-label alternatives.
        self.pair_ids=np.unique(np.r_[np.linspace(0,len(keep)-1,min(84,len(keep)),dtype=int),
            np.argmax(points[keep],axis=0),np.argmin(points[keep],axis=0)])
        self.records={m:dict(winding=m,eta=0.,lower=0.,finite_upper_on_same_labels=0.,weights_from_zero_winding=True) for m in MODES}

    @measured('R940C_complete_fixed_target_Gram_and_both_orthogonal_material_components_after_global_integer_relabelling')
    def phase(self,j,Y,registration):
        d=self.d;all_ix=np.arange(d.n);y=Y[self.keep,0];pair_y=y[self.pair_ids]
        distances_y=np.linalg.norm(pair_y[:,None]-pair_y[None,:],axis=2)
        for m,row in self.records.items():
            # Storage at old phase j represents old material p-j and hence new material p-(m+1)j.
            turn=(m+1)*j
            g=d.target(all_ix,turn,False);e=gram_band(Y[:,1:3],g)
            k=int(np.argmax(e));max_error=float(e[k])
            if max_error>row['eta'] or 'eta_label' not in row:
                row.update(eta=max_error,eta_phase=int(j),eta_storage_label=label(d,k),
                           eta_label=label(d,int(d.shift(np.array([k]),turn)[0])))
            if not j:continue
            h=d.shift(self.keep,turn);x=self.points[h]
            xs=x[self.pair_ids];sp=np.linalg.norm(xs[:,None]-xs[None,:],axis=2)
            diff=.5*abs(sp-distances_y);a,b=np.unravel_index(np.argmax(diff),diff.shape)
            bnd=float(diff[a,b]);parities=[];upper=[]
            X=x-x.mean(axis=0);Z=y-y.mean(axis=0);C=Z.T@X;u,sv,vh=np.linalg.svd(C)
            sign=1 if np.linalg.det(u@vh)>=0 else -1
            for parity,comp in zip((1,-1),sorted(registration['components'],key=lambda z:-z['parity']),strict=True):
                if comp['parity']!=parity:raise ValueError('mismatched orthogonal component')
                ids=np.asarray(comp['indices'],int);w=np.asarray(comp['weights'],float)
                wt=mass(x[ids],y[ids],w,parity)
                allwt=mass(x,y,np.full(len(x),1./len(x)),parity)
                R=(u*np.array([1.,1.,parity*sign]))@vh
                # This is the actual residual for one explicit orthogonal map and translation on exactly keep.
                upper.append(float(np.max(np.linalg.norm(Z-X@R.T,axis=1))))
                parities.append(max(wt,allwt,bnd))
            lower=min(parities)
            if lower>row['lower'] or 'lower_phase' not in row:
                row.update(lower=lower,lower_phase=int(j),parity_bounds=parities,half_chord=bnd,
                    two_source_labels=[label(d,int(h[self.pair_ids[v]])) for v in (a,b)],
                    two_current_storage_labels=[label(d,int(self.keep[self.pair_ids[v]])) for v in (a,b)])
            row['finite_upper_on_same_labels']=max(row['finite_upper_on_same_labels'],min(upper))

    def summaries(self):
        return [dict(v,lower_over_sampled_D=v['lower']/self.D,finite_alignment_labels=len(self.keep))
                for v in self.records.values()]
