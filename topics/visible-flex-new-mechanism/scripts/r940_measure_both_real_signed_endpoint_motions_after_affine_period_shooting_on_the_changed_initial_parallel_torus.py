"""Numerical endpoint witnesses in the same registered world frames as the
period-return calculation. The directed spline and curvature-field proof
is kept separately for each selected terminal matrix and area scale.
"""
import numpy as np
from constant_area_parallel_repair import frame

def mark_prices(base,q,n,measures,y,aff,scale,d0):
    w0=base.f.at(0.,q);w1=base.f.at(1.,q)
    N0=frame(w0)[0];N1=frame(w1)[0]
    X=w0[:,0]-d0*N0;Y=scale*(w1[:,0]-y[5]*N1)@aff.T
    ans=[]
    for wr in measures:
        ids=np.array(wr['labels']);a=X[ids];b=Y[ids];w=np.array(wr['weights'])
        w=w/w.sum();aa=a-w@a;bb=b-w@b;signed=wr.get('sign',wr.get('det',None))
        # Match the signed Procrustes convention defining the stored
        # witness. Compute both options visibly if the metadata is absent.
        c=(aa*w[:,None]).T@bb
        d=np.linalg.svd(c,compute_uv=False);sg=np.linalg.slogdet(c)[0]
        v=(w@np.sum(aa*aa,axis=1)+w@np.sum(bb*bb,axis=1))
        scores=[np.sqrt(max(0.,v-2*(d[0]+d[1]+o*sg*d[2])))/2.65521983 for o in (-1,1)]
        ans.append(dict(orientation=signed,both_branches=scores))
    return dict(witnesses=ans,absolute_gap=(np.linalg.norm(Y[-1]-Y[-2])-2.65521983)/2,
                final_similarity=scale)
