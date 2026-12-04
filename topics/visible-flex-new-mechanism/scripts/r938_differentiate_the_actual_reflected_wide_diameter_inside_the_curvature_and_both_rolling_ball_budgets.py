"""Use witnessed diameter pairs of the actual reflected wide carrier in every curvature and rolling-ball derivative."""
import numpy as np
from scipy.spatial import cKDTree
from scipy.optimize import linprog
import r938_exchange_physical_curvature_short_registered_paths_and_two_moving_balls_on_the_mirror_length_manifold as fit
from r938_exchange_the_true_focal_width_against_curvature_and_two_moving_ball_contacts_of_the_wide_surface import trust_rows

def farthest(X):
    norms=np.linalg.norm(X,axis=1);M=norms.max();i=int(norms.argmax())
    j=int(np.linalg.norm(X-X[i],axis=1).argmax());D=np.linalg.norm(X[i]-X[j]);best=(i,j)
    # Each other endpoint has norm at most M. Only this cap in the list can attain a longer pair.
    ids=np.flatnonzero(norms+M>=D-2e-12);P=X[ids]
    for a in range(0,len(ids),128):
        diff=P[a:a+128,None,:]-P[None,:,:];q=np.einsum('abi,abi->ab',diff,diff)
        i,j=np.unravel_index(q.argmax(),q.shape);dist=np.sqrt(q[i,j])
        if dist>D:D=dist;best=(int(ids[a+i]),int(ids[j]))
    return float(D),best,len(ids)

class Budget:
    def __init__(self,f,cols,fixed,rmin):
        self.f=f;self.cols=cols;N,_,area,k,_=fit.W.geometry(f)
        self.k=k;self.REF=np.array([1.,1.,-1.]);X=np.vstack((f[0],fixed[0]));allN=np.vstack((N,fixed[1]))
        self.nbase=len(X);self.X=np.vstack((X,X*self.REF));self.N=np.vstack((allN,allN*self.REF));self.tree=cKDTree(self.X)
        D,pair,count=farthest(self.X);self.i,self.j=pair
        self.D=D;self.r=max(rmin,D/10);self.head=count;self.dr=None
        if cols is not None:
            self.dN=np.cross(cols[:,2],f[1])+np.cross(f[2],cols[:,1])
            self.dN=(self.dN-N*np.einsum('kni,ni->kn',self.dN,N)[:,:,None])/area[None,:,None]
            self.dr=np.zeros(len(cols))
            if D>10*rmin:
                self.dr=(self.column(cols[:,0],self.i)-self.column(cols[:,0],self.j))@((self.X[self.i]-self.X[self.j])/D)/10
    def column(self,a,j):
        i=j%self.nbase
        if i>=len(self.f[0]):return np.zeros((len(a),3))
        return a[:,i]*(self.REF if j>=self.nbase else 1.)
    def balls(self,r,dr=None,cap=0):
        rows=[];summary=[]
        for sign in (-1.,1.):
            C=self.X+sign*r*self.N;dist,idx=self.tree.query(C,k=2);site=np.arange(len(C));choice=np.where(idx[:,0]==site,1,0);near=idx[site,choice];dist=dist[site,choice];q=1-dist/r
            ids=np.argsort(-q);i=ids[0];summary.append(dict(sign=sign,penetration=float(max(0.,r-dist[i])),pair=[int(i),int(near[i])],chord=float(np.linalg.norm(self.X[i]-self.X[near[i]]))))
            if self.cols is None:continue
            used=set();cnt=0
            for i in ids:
                j=near[i];key=(i%self.nbase,j%self.nbase,i//self.nbase==j//self.nbase)
                if key in used or dist[i]<1e-10:continue
                a=(self.X[j]-C[i])/dist[i]
                g=(self.column(self.cols[:,0],i)-self.column(self.cols[:,0],j)+sign*r*self.column(self.dN,i))@a/r
                if dr is not None:g=g+dr*(sign*(a@self.N[i])/r+dist[i]/r**2)
                if np.linalg.norm(g)<1e-9:continue
                rows.append((q[i],g));used.add(key);cnt+=1
                if cnt>=cap:break
        return summary,rows
    def identity(self):
        return dict(finite_diameter=self.D,witness=[int(self.i),int(self.j)],points=self.X[[self.i,self.j]].tolist(),candidate_extreme_count=self.head,
                    samples=len(self.X),radius=self.r)

def geometry(world,grid,o,diff):
    field,R=world.evaluate(grid.x,grid.phi)
    if np.min(R)<=.025:raise ValueError('The spatial radius does not stay positive on the measured layout')
    f=field.reshape(6,-1,3)
    cols=world.columns(grid.x,grid.phi) if diff else None
    budget=Budget(f,cols,grid.fixed,o['necessary_reach']);r=budget.r
    balls,rows=budget.balls(r,budget.dr,o['dynamic_contact_rows']);peak=float(abs(budget.k).max());wp=o['dynamic_ball_weight']
    info=dict(**budget.identity(),peak=peak,curvature_budget=r*peak,balls=balls,minimum_radial=float(R.min()),origin_radius=float(np.linalg.norm(f[0],axis=1).max()))
    if not diff:return info,None
    k,dk,_=fit.W.curvature_rows(f,cols);cr=[]
    for j in (0,1):
        for sign in (-1.,1.):
            val=sign*r*k[:,j];ids=np.argsort(-val)[:o['dynamic_curvature_rows']]
            for i in ids:cr.append((val[i],sign*(r*dk[:,j,i]+k[i,j]*budget.dr)))
    cr.append((r*o['fixed_shoulder_peak'],o['fixed_shoulder_peak']*budget.dr))
    return info,(f,cols,cr,[(1+wp*val,wp*grad) for val,grad in rows])

def proposal(world,p,lab,physical,v,G,fan,fanJ,weight,trust,o):
    f,cols,cr,br=physical;ns=len(cols);nl=len(p);n=ns+nl;M=[];rhs=[]
    def block(vals,grad,j):
        A=np.zeros((len(vals),n+4));A[:,:grad.shape[1]]=grad;A[:,n+j]=-1;M.append(A);rhs.append(-np.asarray(vals))
    v=v.ravel();G=G.reshape(len(v),n);block(v,G,0);block(-v,-G,0)
    for j,rows in [(1,cr),(2,br)]:
        if rows:
            y,g=zip(*rows);block(y,np.array(g),j)
    block(fan,fanJ,3);block(-fan,-fanJ,3)
    T=trust_rows(f,cols,o['combined_jet_trust'],o['trust_sites']);T=np.pad(T,((0,0),(0,nl+4)))
    M.extend((T,-T));rhs.extend((np.ones(len(T)),np.ones(len(T))))
    bound=np.r_[np.full(ns,trust[0]),np.full(nl,trust[1])]
    nb=world.family.reference.size;bound[nb-2]*=2;bound[nb-1]*=7
    lb=-bound;ub=bound.copy();lb[nb-2]=max(lb[nb-2],-.045-world.v[nb-2]);ub[nb-2]=min(ub[nb-2],.14-world.v[nb-2]);lb[nb-1]=max(lb[nb-1],-world.v[nb-1]);ub[nb-1]=min(ub[nb-1],1-world.v[nb-1])
    sol=linprog(np.r_[np.zeros(n),weight],A_ub=np.vstack(M),b_ub=np.concatenate(rhs),bounds=list(zip(lb,ub))+[(0,None),(0,None),(1,None),(0,None)],method='highs')
    if not sol.success:raise ArithmeticError(sol.message)
    ds,dl=sol.x[:ns],sol.x[ns:n];jet,s0=fit.trust(f,np.tensordot(ds,cols,axes=1),o['combined_jet_trust'])
    # This full-rectangle norm controls displacement in the normalized material cylinder.
    if lab.bound(p+s0*dl)[0]>o['label_operator_bound']:
        lo,hi=0.,s0
        for _ in range(40):
            mid=(lo+hi)/2
            if lab.bound(p+mid*dl)[0]<=o['label_operator_bound']:lo=mid
            else:hi=mid
        s0=lo
    return s0*ds,s0*dl,dict(epigraph=sol.x[n:].tolist(),six_jet=jet,scale=float(s0),rows=[2*len(v),len(cr),len(br),2*len(fan),2*len(T)],shape_columns=ns,label_columns=nl)
