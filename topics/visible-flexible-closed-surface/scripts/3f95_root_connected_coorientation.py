"""Choose one numerical coorientation on each connected positive-K grid region.

The extra search guard uses all the original reference metric points. A
component is computed on the actual periodic two-dimensional material grid;
this is a search branch choice, not a continuous sign certificate.
"""
import numpy as np
from scipy.ndimage import label


def assign(mask,trace,gap):
    labels,count=label(mask,np.array([[0,1,0],[1,1,1],[0,1,0]],dtype=int))
    parent=np.arange(count+1)
    def root(i):
        while parent[i]!=i:
            parent[i]=parent[parent[i]]
            i=parent[i]
        return i
    def join(a,b):
        if a and b:
            a,b=root(int(a)),root(int(b))
            if a!=b:
                parent[max(a,b)]=min(a,b)
    for a,b in zip(labels[:,0],labels[:,-1],strict=True):
        join(a,b)
    for a,b in zip(labels[0,:],labels[-1,:],strict=True):
        join(a,b)
    mapped=np.array([root(i) for i in range(count+1)])
    labels=mapped[labels]
    selected=np.ones(mask.shape)
    entries=[]
    raw=np.where(trace>=0.,1.,-1.)
    baseline=.5*(abs(trace)-gap)
    for component in np.unique(labels[mask]):
        use=labels==component
        locs=np.flatnonzero(use)
        quality=baseline.ravel()[locs]
        if np.max(quality)>0:
            index=int(locs[int(np.argmax(quality))])
            method='largest-initial-definite-minimum'
        else:
            index=int(locs[int(np.argmax(abs(trace.ravel()[locs])))])
            method='largest-trace-initially-indefinite'
        sign=1. if trace.ravel()[index]>=0 else -1.
        selected[use]=sign
        entries.append(dict(component=int(component),points=int(np.count_nonzero(use)),
            initial_plus=int(np.count_nonzero(raw[use]>0)),
            initial_minus=int(np.count_nonzero(raw[use]<0)),
            selected_sign=sign,selection=method,
            selected_initial_signed_minimum=float(baseline.ravel()[index]),
            selected_grid_index=[int(x) for x in np.unravel_index(index,mask.shape)],
            changed_initial_signs=int(np.count_nonzero(raw[use]!=sign))))
    return selected,entries


def install(C,base_grid,cones,sliced):
    class Grid(base_grid):
        def __init__(self,*args,**kwargs):
            super().__init__(*args,**kwargs)
            frame=self.base[0]
            trace,gap=cones.components(*[frame[...,k,:] for k in (1,2,3,4,5)])
            sign,entries=assign(self.cone_mask,trace,gap)
            self.cone_sign=sign
            baseline=.5*(sign*trace-gap)
            self.cone_floor=np.maximum(0.,.25*np.minimum(
                baseline,np.maximum(self.kg,0.)/self.s.curvature_search))
            self.cone_floor[~self.cone_mask]=0.
            for row in entries:
                ix,iu=row['selected_grid_index']
                row['selected_material_point']=[*self.labels[ix],float(self.u[iu])]
            C.R.emit('actual-connected-coorientation-search-choice',grid=self.label,
                positive_components=entries,
                changed_initial_signs=sum(x['changed_initial_signs'] for x in entries),
                all_original_metric_points_retained=True,
                whole_continuous_branch_certified=False)
            sliced.discard(self.base)
    C.R.B.Grid=Grid
    return Grid
