"""Use the actual Euclidean contact distance and retain source, target, orientation and material labels."""
import numpy as np
from scipy.spatial import cKDTree
import r938_change_all_three_cartesian_fields_on_the_diagonal_shoulder_annulus_under_its_fixed_material_metric as affine

def deep_pairs(layout,cache,limit):
    W,N,area,kap,ray,support,nr,Z,Q,eig,X,normal,nbase,prior=cache
    count=len(N);r=layout.r;tree=cKDTree(X);live=abs(layout.s-layout.world.xh)>1e-14
    live&=(layout.s>layout.world.xh)&(layout.s<1.)
    mask=np.arange(len(X))%nbase
    free=np.zeros(nbase,dtype=bool);free[:count]=live
    result=[]
    def point(p):
        j=p%nbase
        if j<count:return dict(source='annulus',x=float(layout.s[j]),u=float(layout.ph[j]),reflected=bool(p>=nbase),movable=bool(free[j]))
        return dict(source='hard',index=int(j-count),reflected=bool(p>=nbase),movable=False)
    for sg in (-1,1):
        ds,idx=tree.query(X+sg*r*normal,k=11)
        chord=np.linalg.norm(X[idx]-X[:,None],axis=-1)
        act=chord>2e-6;gap=np.where(act,r-ds,-np.inf)
        order=np.argsort(-gap.max(axis=1));seen=set();chosen=[]
        for i in order:
            j=idx[i,np.argmax(gap[i])];key=(i%nbase,j%nbase,(i<nbase)==(j<nbase))
            if key in seen:continue
            seen.add(key)
            if not (free[i%nbase] or free[j%nbase]):continue
            v=X[j]-X[i]-sg*r*normal[i];dist=np.linalg.norm(v)
            if dist<1e-10:raise ValueError('Contact direction undefined at coincident ball center')
            chosen.append((int(i),int(j),int(sg),float(r-dist),v/dist))
            if len(chosen)>=limit:break
        idx0,k0=np.unravel_index(np.argmax(gap),gap.shape);j0=idx[idx0,k0]
        result.append((dict(sign=sg,depth=float(gap[idx0,k0]),chord=float(chord[idx0,k0]),
                            start=point(idx0),end=point(j0)),chosen))
    return result

class Grid(affine.Grid):
    def rows(self,c,cache):
        rows=super().rows(c,cache);W,N,area=cache[:3];nbase=cache[-2]
        deep=deep_pairs(self,cache,42);pairs=[p for _,items in deep for p in items]
        active=np.unique([i%nbase for i,j,sg,d,e in pairs for i in (i,j) if i%nbase<len(N)])
        F,V=self.world.physical(self.s[active],self.ph[active],c,True)
        dn=affine.forms.normal_columns(F,V,N[active],area[active])
        def cols(i):
            j=i%nbase
            if j>=len(N):return 0.,0.
            k=np.searchsorted(active,j);f=np.array([1.,1.,-1. if i>=nbase else 1.])[:,None]
            return f*V[0,k],f*dn[k]
        vals=[];Jac=[];unit=self.depth_scale
        for i,j,sg,depth,e in pairs:
            vi,ni=cols(i);vj,_=cols(j)
            vals.append(depth/unit);Jac.append((e@(vi+sg*self.r*ni-vj))/unit)
        rows.append((np.array(vals),np.stack(Jac),2))
        return rows

def objective(rep,w,r,unit):
    vals=[rep['gram'],max(0.,rep['shape_excess']),
          max(0.,*(q[0]/unit for q in rep['ordered_balls']),*(q[1] for q in rep['ordered_balls'])),
          max(0.,-rep['horizontal']/r,rep['max_norm']/r-5)]
    return float(np.dot(w,vals)+.08*rep['gram_rms'])
