"""Two-order normal-ball cuts with the actual finite phase-zero diameter of each material grid."""
import numpy as np
from scipy.spatial import ConvexHull,cKDTree
from scipy.spatial.distance import cdist
from r935_closed_r937_core_and_two_true_wings import assembly,MIRROR
from r935_postregistered_shell_and_clamped_spatial_jets import column,perturb
from r932_common_closed_phase_flow_and_visible_stationary_caps import rotate

RATIO=.03


def diameter_pair(x):
    ids=ConvexHull(x).vertices
    high=-1.;best=None
    for start in range(0,len(ids),128):
        a=ids[start:start+128];d=cdist(x[a],x[ids],'sqeuclidean')
        i,j=np.unravel_index(np.argmax(d),d.shape)
        if d[i,j]>high:high=float(d[i,j]);best=(int(a[i]),int(ids[j]))
    if not high>0 or best is None:raise ArithmeticError('singular phase-zero candidate')
    return np.sqrt(high),best


class Phase:
    def __init__(self,shell,grid,beta):
        o=grid.observer
        self.beta=beta
        full=assembly(shell,o.y,o.p,beta,max(4,o.order+3))
        self.base=np.ascontiguousarray(full['V'][:,:3])
        low=len(full['known']['low']);core=len(o.y);high=len(full['known']['high'])
        nr=low+core+high;np0=len(o.p)
        # attach() flattens all upper rings, then the reflected rings after the single common waist.
        upper=(low+np.arange(core))[:,None]*np0+np.arange(np0)
        lower=nr*np0+upper-np0
        self.iy=np.full(len(self.base),-1,dtype=int);self.ip=self.iy.copy()
        self.sign=np.ones(len(self.base))
        yr,pr=np.indices(upper.shape)
        for indices in (upper,lower):
            self.iy[indices]=yr;self.ip[indices]=pr
        self.sign[lower]=-1.
        self.y=o.y;self.p=o.p
        self.upper=upper.ravel();self.lower=lower.ravel()
        self.grid=grid.observer.id

    def shape(self,active,coeff):
        Y,P=np.meshgrid(self.y,self.p+self.beta,indexing='ij')
        z=rotate(perturb(active,coeff,Y,P),self.beta).reshape(-1,6,3)[:,:3]
        out=self.base.copy();out[self.upper]+=z;out[self.lower]+=z*MIRROR
        return out

    def variation(self,name,k):
        k=np.asarray(k,dtype=int);moving=self.iy[k]>=0
        out=np.zeros((len(k),3,3))
        if np.any(moving):
            ix=k[moving];r=self.y[self.iy[ix]];p=self.p[self.ip[ix]]+self.beta
            trial=rotate(column(name,r,p),self.beta)[:,:3].copy()
            trial[:,:,2]*=self.sign[ix,None]
            out[moving]=trial
        return out


def closest_signed(Y,D):
    p=Y[:,0];t=Y[:,1:3];tau=RATIO*D
    n=np.cross(t[:,0],t[:,1]);area=np.linalg.norm(n,axis=1)
    if not np.isfinite(Y).all() or not np.all(area>0):raise ValueError('singular actual closed phase')
    n/=area[:,None];tree=cKDTree(p);i=np.arange(len(p));out=[]
    for sign in (-1,1):
        d,j=tree.query(p+sign*tau*n,k=2,workers=1)
        at=(j[:,0]==i).astype(int);idx=j[i,at]
        out.append((sign,idx,tau*tau-d[i,at]**2))
    return out


class Contacts:
    def __init__(self,shell,grids,active,widths,seed,old_geometry,limit):
        self.active=active;self.widths=widths;self.limit=limit;self.domains=[]
        for g,old in zip(grids,old_geometry,strict=True):
            if not g.phases or g.phases[0]!=0:raise ValueError('phase-zero material missing from diameter operand')
            phases=[Phase(shell,g,b) for b in g.phases]
            anchor=[d.shape(active,seed) for d in phases]
            da,_=diameter_pair(anchor[0][:,0]);self.domains.append((phases,anchor,da,old))

    def cuts(self,v):
        result=[];rhs=[];stats=[];candidates=[]
        values=self.widths*v
        for ig,(phases,anchor,da,old) in enumerate(self.domains):
            trial=[p.shape(self.active,values) for p in phases]
            D,di=diameter_pair(trial[0][:,0]);edge=trial[0][di[0],0]-trial[0][di[1],0]
            for j,(p,Y,aa,oldphase) in enumerate(zip(phases,trial,anchor,old['phases'],strict=True)):
                # Carry a previously failing center without turning its historical margin into a new target.
                # The physical acceptance still uses the actual current diameter and zero as its requested bound.
                slack=max(0.,max(-w['squared_clearance'] for w in oldphase['both_ordered_balls']))
                worst=-np.inf
                for sign,targets,violation in closest_signed(Y,D):
                    worst=max(worst,float(violation.max()))
                    order=np.flatnonzero(violation>slack+1.e-13)
                    if len(order)>self.limit:
                        order=order[np.argpartition(violation[order],-self.limit)[-self.limit:]]
                    for i in order:
                        candidates.append((float(violation[i]-slack),ig,j,sign,int(i),int(targets[i]),
                                           Y,aa,da,D,di,edge,slack))
                stats.append(dict(grid=p.grid,beta=p.beta,phase_zero_diameter=D,
                    diameter_vertices=di,true_signed_squared_violation=worst,old_allowance=slack))
        candidates.sort(key=lambda z:-z[0]);retained=[]
        for violation,ig,j,sign,i,k,Y,A,da,D,di,edge,slack in candidates[:self.limit]:
            phase=self.domains[ig][0][j];zero=self.domains[ig][0][0]
            ta=A[i,1:3];t=Y[i,1:3];a=A[k,0]-A[i,0];d=Y[k,0]-Y[i,0]
            coeff=np.linalg.solve(ta@ta.T,ta@a)
            nres=a-coeff@ta;rr=d-coeff@t
            ell=max(np.linalg.norm(nres)/da,float(a@a)/(8*RATIO*da*da))
            if ell<=0:raise ValueError('coincident distinct materials at the convex contact anchor')
            cost=RATIO*(ell*D*D+rr@rr/ell)-2*a@d+a@a-slack
            grad=[]
            for name,width in zip(self.active,self.widths,strict=True):
                zz=phase.variation(name,[i,k]);delta=zz[1,0]-zz[0,0]
                ee=zero.variation(name,di)
                grad.append(2*width*(RATIO*(ell*edge@(ee[0,0]-ee[1,0])
                     +rr@(delta-coeff@zz[0,1:3])/ell)-a@delta))
            row=np.asarray(grad);result.append(np.r_[row,0.]);rhs.append(row@v-cost)
            retained.append(dict(grid=phase.grid,beta=phase.beta,sign=sign,source=i,target=k,
                                 violation=violation,convex_violation=cost,ell=ell,diameter_vertices=di))
        return result,rhs,dict(phases=stats,chosen=retained)
