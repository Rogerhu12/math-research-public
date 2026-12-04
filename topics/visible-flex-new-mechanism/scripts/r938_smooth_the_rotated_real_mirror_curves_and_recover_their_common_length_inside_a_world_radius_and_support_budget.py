"""Construct smooth-curvature upward meridians by distributing dwell length subject to their actual positions and normals."""
import numpy as np
from scipy.optimize import linprog
from scipy.special import roots_legendre

def tangent(q):return np.stack((np.sin(q),np.cos(q)),axis=-1)
def normal(q):return np.stack((np.cos(q),-np.sin(q)),axis=-1)
GL={n:roots_legendre(n) for n in (12,22)}

class Bend:
    """A physical segment with cubic interpolation of signed curvature and its physical arclength."""
    def __init__(self,L,angle,k0,k1):
        self.L=L;self.angle=angle;self.a=k0;self.b=k1
    def heading(self,s):
        q=s/self.L
        return self.angle+self.L*(self.a*q+(self.b-self.a)*q**3*(1-q/2))
    def curvature(self,s):
        q=s/self.L;return self.a+(self.b-self.a)*q**2*(3-2*q)
    def relative(self,s,order):
        s=np.asarray(s);g,w=GL[order];u=s[...,None]*(g+1)/2
        return s[...,None]*np.einsum('g,...gj->...j',w,tangent(self.heading(u)))/2
    def serial(self):return [self.L,self.angle,self.a,self.b]

def bends(a,b,k0,k1,r,width):
    da=b-a
    if abs(da)<1e-11:raise ValueError('The turning headings must be distinct')
    k=np.sign(da)/r;d=min(width,r*abs(da)/6)
    middle=(da-d*(k0+2*k+k1)/2)/k
    if middle<=0:raise ArithmeticError('A nonpositive physical turning segment')
    ans=[];q=a
    for length,g,h in [(d,k0,k),(middle,k,k),(d,k,k1)]:
        f=Bend(length,q,g,h);ans.append(f);q=f.heading(length)
    if abs(q-b)>1e-12:raise ArithmeticError('The smooth segment missed its heading')
    return ans

class Curve:
    def __init__(self,origin,pieces):
        self.origin=np.asarray(origin);self.pieces=pieces;self.end=[self.origin];ts=[0.]
        for f in pieces:
            self.end.append(self.end[-1]+f.relative(f.L,22));ts.append(ts[-1]+f.L)
        self.end=np.asarray(self.end);self.time=np.array(ts);self.L=self.time[-1]
    def six(self,s):
        s=np.asarray(s);i=np.clip(np.searchsorted(self.time,s,side='right')-1,0,len(self.pieces)-1)
        X=np.zeros(s.shape+(2,));q=np.zeros(s.shape);k=np.zeros(s.shape)
        for j in np.unique(i):
            b=i==j;v=s[b]-self.time[j];f=self.pieces[j]
            X[b]=self.end[j]+f.relative(v,22);q[b]=f.heading(v);k[b]=f.curvature(v)
        return X,tangent(q),normal(q)*k[...,None]
    def check(self,dt):
        grid=np.unique(np.concatenate([np.linspace(a,b,1+max(1,int(np.ceil((b-a)/dt)))) for a,b in zip(self.time[:-1],self.time[1:])]))
        X,T,A=self.six(grid);N=np.stack((T[:,1],-T[:,0]),axis=1)
        sup=np.sum(X*N,axis=1);norm=np.linalg.norm(X,axis=1)
        return dict(max_norm=float(norm.max()),min_support=float(sup.min()),min_radius=float(X[:,0].min()),min_height_speed=float(T[:,1].min()),
            curvature=float(np.linalg.norm(A,axis=1).max()),length=float(self.L),sites=len(grid),
            shell_site=[float(grid[norm.argmax()]),*X[norm.argmax()].tolist()],support_site=[float(grid[sup.argmin()]),*X[sup.argmin()].tolist()])

class Family:
    def __init__(self,start,finish,m,M,order,r,span,width,roof,support):
        self.start=np.asarray(start);self.finish=np.asarray(finish)
        self.extrema=[m,M,order];self.r=r;self.width=width
        aa,bb=(m,M) if order>0 else (M,m)
        marks=[]
        for a,b in zip([start[2],aa,bb],[aa,bb,finish[2]]):
            if abs(a-b)<1e-7:continue
            nn=max(1,int(np.ceil(abs(a-b)/span)))
            marks.extend(np.linspace(a,b,nn+1)[:-1])
        marks.append(finish[2]);marks=np.asarray(marks);self.angles=marks
        n=len(marks)-2;self.B=[];const=[];direction=[];Q=[];self.count=n
        offset=np.array(start[:2]);self.cost=0.;D=np.zeros((2,n))
        for j,(a,b) in enumerate(zip(marks[:-1],marks[1:])):
            turns=bends(a,b,start[3] if j==0 else 0.,finish[3] if j==n else 0.,r,width);self.B.append(turns)
            for f in turns:
                # Inspect enough turning points to enter both geometric constraints and to preserve the whole true curve.
                node=np.linspace(0,f.L,2+int(np.ceil(f.L/.048)))
                const.extend(offset+f.relative(node,12));direction.extend(np.broadcast_to(D.copy(),(len(node),2,n)));Q.extend(f.heading(node))
                offset=offset+f.relative(f.L,12);self.cost+=f.L
            if j<n:D[:,j]=tangent(b)
        X=np.asarray(const);V=np.asarray(direction);Q=np.asarray(Q);N=normal(Q)
        self.eq=np.vstack((np.ones(n),D));self.end=finish[:2]-offset
        ns=tangent(np.linspace(0,np.pi/2,17))
        # Each quarter-plane polygon below is inside the physical circular shell in the first quadrant.
        cap=roof*np.cos(np.pi/64)
        self.A=np.vstack((-np.einsum('ni,nij->nj',N,V),np.einsum('ai,nij->naj',ns,V).reshape(-1,n),-V[:,0]))
        self.b=np.r_[np.einsum('ni,ni->n',N,X)-support,(cap-X@ns.T).ravel(),X[:,0]-.08]
    def solve(self,L):
        n=self.count
        if n<3 or self.cost>=L:return None
        # Signed slack is the largest geometric error. A negative solution gives positive room.
        lp=linprog(np.r_[np.zeros(n),1.],A_ub=np.column_stack((self.A,-np.ones(len(self.b)))),b_ub=self.b,
               A_eq=np.column_stack((self.eq,np.zeros(3))),b_eq=np.r_[L-self.cost,self.end],bounds=[(0,None)]*n+[(None,None)],method='highs')
        if not lp.success:return None
        d=np.maximum(0.,lp.x[:-1]);res=self.eq@d-np.r_[L-self.cost,self.end]
        if np.max(abs(res))>1e-8:return None
        return float(lp.x[-1]),d
    def realized(self,d):
        pieces=[]
        for j,turns in enumerate(self.B):
            pieces.extend(turns)
            if j<len(d) and d[j]>1e-13:pieces.append(Bend(d[j],self.angles[j+1],0.,0.))
        return Curve(self.start[:2],pieces)
    def recipe(self,d):
        return dict(origin=self.start[:2].tolist(),actual_edge=self.start.tolist(),receiving_edge=self.finish.tolist(),
               extrema=self.extrema,r=self.r,smoothing=self.width,dwells=d.tolist(),pieces=[v.serial() for v in self.realized(d).pieces])

def ports(edge):
    result=[]
    for phi in [0.,np.pi/2]:
        R=np.exp(edge.logR(phi));z=edge.z(phi);a=edge.logR_z(phi);b=edge.logR_zz(phi)
        slope=R*a;theta=np.arctan(slope);k=R*(b+a*a)/(1+slope*slope)**1.5
        result.append([R,z,theta,k])
    return np.array(result,dtype=float)

def solve_pair(left,right,source,cfg):
    L=source[0]['length'];lengths=L+np.asarray(cfg['length_increments'])
    best=[[None]*len(lengths) for _ in range(2)];counts=[0,0];feasible=[0,0]
    for i in range(2):
        old=source[i];u,v=old['extrema'];a=left[i];b=right[i]
        small=min(a[2],b[2]);large=max(a[2],b[2])
        mm=np.clip(u+np.array(cfg['heading_increments']),-np.pi/2+.012,small-.0004)
        MM=np.clip(v+np.array(cfg['heading_increments']),large+.0004,np.pi/2-.012)
        for m in np.unique(mm):
            for M in np.unique(MM):
                for order in [1,-1]:
                    trial=Family(a,b,m,M,order,cfg['bend_radius'],cfg['turn_spacing'],cfg['smoothing_length'],cfg['roof'],cfg['support'])
                    for j,x in enumerate(lengths):
                        counts[i]+=1;row=trial.solve(x)
                        if row is None:continue
                        feasible[i]+=1;loss,d=row
                        if best[i][j] is None or loss<best[i][j][0]:best[i][j]=(loss,trial,d)
    pool=[(max(p[0],q[0]),p[0]+q[0],j) for j,(p,q) in enumerate(zip(*best)) if p is not None and q is not None]
    if not pool:return dict(found=False,LPs=counts,feasible=feasible),None
    _,_,j=min(pool);pair=[best[i][j] for i in range(2)]
    curves=[a.realized(d) for _,a,d in pair];recipes=[a.recipe(d) for _,a,d in pair]
    measured=[f.check(.0035) for f in curves];fine=[f.check(.0013) for f in curves]
    residual=[[*(f.end[-1]-r[:2]).tolist(),f.L-lengths[j],f.pieces[-1].heading(f.pieces[-1].L)-r[2]] for f,r in zip(curves,right)]
    return dict(found=True,expected_length=float(lengths[j]),LPs=counts,feasible=feasible,objectives=[v[0] for v in pair],coarse=measured,fine=fine,
           residual=residual,recipes=recipes),curves
