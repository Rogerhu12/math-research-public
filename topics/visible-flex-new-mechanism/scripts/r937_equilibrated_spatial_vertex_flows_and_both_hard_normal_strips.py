"""Hard positions, hard normal strips and equilibrated vector flows on the actual eight-angle annulus."""
from fractions import Fraction as Q
from functools import lru_cache
import numpy as np
from scipy.optimize import linprog
from scipy.sparse import coo_matrix
from r894_certified_mass_energy_on_registered_tangent_boxes import PI,interval,hull
from r937_directed_two_open_collars_and_frozen_target import source,T,END,cross,norm2,tensor_data
from r937_two_real_hard_rim_chords_on_the_original_eight_angle_metric import LEFT,RIGHT,PORT,FROZEN,boxes,mesh

ZERO=interval(0);ONE=interval(1);RH=Q(17,200)
LEVELS=(LEFT,Q(1,20),Q(3,40),Q(3,20),Q(3,10),Q(43,100),Q(3,5),Q(19,25),T,Q(81,100),RIGHT)

def dot(a,b):return sum((x*y for x,y in zip(a,b,strict=True)),ZERO)
def mid(x):return (x.lo+x.hi)/2
def rational_direction(u,bits=23):
    return tuple(Q(round(float(x)*(2**bits)),2**bits) for x in u)

def norm(x):return norm2([interval(v) for v in x]).sqrt()

@lru_cache(None)
def hard(t,p):
    if t not in (LEFT,RIGHT):raise ValueError('expected a marked rim')
    y=source('bridge' if t==LEFT else 'return',(t,t,p,p),(),(),PORT)
    u=cross(y[1],y[2]);nn=norm2(u).sqrt()
    if nn.lo<=0:raise ArithmeticError('hard normal is unresolved')
    return tuple(y[0]),tuple(v/nn for v in u)


class PathTable:
    def __init__(self,levels,panels):
        self.levels=levels;self.ends=[];self.spans=[]
        for t in levels:
            C=tensor_data(FROZEN,'return' if t>=T else 'bridge',t,t)[0][2]
            self.ends.append(C.sqrt())
        edges=mesh()
        for a,b in zip(levels[:-1],levels[1:],strict=True):
            cuts=sorted({a,b}|{z for z in edges if a<z<b})
            cells=[]
            for l,r in zip(cuts[:-1],cuts[1:],strict=True):
                for j in range(panels):
                    for lo,hi,m,D,B in boxes(l+(r-l)*j/panels,l+(r-l)*(j+1)/panels):
                        dm=(hi-lo)*m;cc=D.sq()
                        cells.append((dm,dm/cc,(hi-lo)*B/cc,D))
            self.spans.append(cells)

    @lru_cache(None)
    def sums(self,i,j):
        data=[row for segment in self.spans[i:j] for row in segment]
        return tuple(sum((row[k] for row in data),ZERO) for k in range(3)),data

    @lru_cache(None)
    def length(self,i,j,angle):
        if j<i:return self.length(j,i,-angle)
        if i==j:
            delta=(angle+Q(1,2))%1-Q(1,2)
            return (2*PI*self.ends[i]*abs(delta)).hi
        (H,J,twist),data=self.sums(i,j)
        if H.lo<=0 or J.lo<=0:raise ArithmeticError('unresolved positive meridional measure')
        turn=int(round(float(angle+mid(twist/(2*PI)))))
        best=None
        for k in (turn-1,turn,turn+1):
            d=2*PI*(angle-k)+twist
            Jensen=(H*H+H*d.sq()/J).sqrt().hi
            integral=sum((mu*(ONE+(d/(D*J)).sq()).sqrt() for mu,_,_,D in data),ZERO).hi
            bound=min(Jensen,integral);best=bound if best is None else min(best,bound)
        return best


class Network:
    def __init__(self,points,positions,levels,n,table,eta):
        self.points=points;self.xyz=positions;self.levels=levels;self.n=n;self.table=table
        self.hard={i:hard(t,p) for i,(t,p) in enumerate(points) if t in (levels[0],levels[-1])}
        self.free=[i for i in range(len(points)) if i not in self.hard]
        self.slot={v:i for i,v in enumerate(self.free)};self.edges=[];self.rows=[];self.eta=Q(eta)
        m=len(levels);seen=set()
        def link(i,j):
            if i>j:i,j=j,i
            if i==j or (i,j) in seen:return
            seen.add((i,j));a,p=points[i];b,q=points[j]
            u=table.length(i//n,j//n,q-p)
            self.edges.append((i,j,u))
            d=positions[j]-positions[i];dn=np.linalg.norm(d)
            if dn>0:directions=[rational_direction(d/dn)]
            else:directions=[]
            directions.extend(tuple(int(v==k) for v in range(3)) for k in range(3))
            for vec in directions:
                z=tuple(map(Q,vec))
                if not any(z):continue
                self.add(i,j,z,u*norm(z).hi,Q(0),'chord')
            for v in (i,j):
                if v not in self.hard:continue
                normal=self.hard[v][1];z=rational_direction([mid(x) for x in normal])
                eps=norm2([interval(j)-x for j,x in zip(z,normal,strict=True)]).sqrt().hi
                self.add(i,j,z,eps*u,u*u/(2*RH),'hard_normal')
        for a in range(m):
            for x in range(n):
                i=a*n+x
                for shift in (1,2):link(i,a*n+(x+shift)%n)
                for b in range(a+1,m):
                    shifts=(-3,-2,-1,0,1,2,3) if a==0 or b==m-1 else (-2,-1,0,1,2)
                    if a!=0 and b!=m-1 and b-a>2:continue
                    for z in shifts:link(i,b*n+(x+z)%n)

    def add(self,i,j,z,a,b,kind):
        self.rows.append((i,j,z,a,b,kind))
        self.rows.append((i,j,tuple(-v for v in z),a,b,kind))

    def matrix(self):
        ii=[];jj=[];vv=[];rhs=[];c=(ONE+self.eta).sqrt().hi
        for k,(i,j,z,a,b,kind) in enumerate(self.rows):
            v=float(a*c+b*(1+self.eta))
            for point,sign in ((i,-1),(j,1)):
                if point in self.hard:
                    v-=sign*sum(float(m)*float(mid(h)) for m,h in zip(z,self.hard[point][0],strict=True))
                else:
                    for d,w in enumerate(z):
                        if w:
                            ii.append(k);jj.append(3*self.slot[point]+d);vv.append(sign*float(w))
            rhs.append(v)
            ii.append(k);jj.append(3*len(self.free));vv.append(-1.)
        return coo_matrix((vv,(ii,jj)),shape=(len(rhs),3*len(self.free)+1)).tocsr(),np.asarray(rhs)

    def certificate(self,proposed):
        div=[[Q(0)]*3 for _ in self.points];A=Q(0);B=Q(0);nonzero=[]
        for k,w in enumerate(proposed):
            if not np.isfinite(w) or w<=0:continue
            q=Q(round(float(w)*2**38),2**38)
            if q<=0:continue
            i,j,z,aa,bb,kind=self.rows[k];A+=q*aa;B+=q*bb
            for d,v in enumerate(z):div[i][d]-=q*v;div[j][d]+=q*v
            nonzero.append([k,str(q)])
        repairs=[]
        for i in self.free:
            flow=tuple(div[i])
            if not any(flow):continue
            _,p=self.points[i]
            length,h=min((self.table.length(i//self.n,h//self.n,self.points[h][1]-p),h) for h in self.hard)
            for d,v in enumerate(flow):div[i][d]-=v;div[h][d]+=v
            A+=length*norm(flow).hi;repairs.append([i,h,[str(-w) for w in flow],str(length)])
        if any(any(div[i]) for i in self.free):raise ArithmeticError('the vector flow is not in exact equilibrium')
        W=sum((dot(div[i],self.hard[i][0]) for i in self.hard),ZERO)
        def lower(eta):return W.lo-(ONE+eta).sqrt().hi*A-(1+eta)*B
        lo=Q(0);hi=Q(10)
        if lower(lo)>0:
            for _ in range(50):
                midpt=(lo+hi)/2
                if lower(midpt)>0:lo=midpt
                else:hi=midpt
        return dict(stored_nonzero_multipliers=nonzero,balancing_edges=repairs,hard_work=[str(W.lo),str(W.hi)],
                    length_cost_upper=str(A),normal_cost_upper=str(B),target_margin_lower=str(lower(self.eta)),
                    directed_eta_lower=str(lo),excludes_at_requested_eta=lower(self.eta)>0)

    def solve(self):
        M,rhs=self.matrix();n=3*len(self.free)
        obj=np.r_[np.zeros(n),1.]
        result=linprog(obj,A_ub=M,b_ub=rhs,bounds=[(None,None)]*(n+1),method='highs')
        if not result.success:raise ArithmeticError('hard-port vector flow LP: '+result.message)
        cert=self.certificate(-result.ineqlin.marginals)
        # Among positions with essentially the optimum additive relaxation, minimize
        # the largest coordinate displacement from the actual physical state.
        from scipy.sparse import eye,hstack,vstack
        cap=float(result.fun)+max(1.e-10,1.e-9*abs(result.fun))
        old=self.xyz[self.free].reshape(-1)
        A=M[:,:n];I=eye(n,format='csr')
        rest=vstack((hstack((A,np.zeros((A.shape[0],1)))),
                     hstack((I,-np.ones((n,1)))),hstack((-I,-np.ones((n,1))))),format='csr')
        y=linprog(obj,A_ub=rest,b_ub=np.r_[rhs+cap,old,-old],
                  bounds=[(None,None)]*n+[(0,None)],method='highs')
        raw=y.x[:n] if y.success else result.x[:n]
        target=self.xyz.copy();target[self.free]=raw.reshape(-1,3)
        return target,dict(additive_optimum=float(result.fun),nearest_projection_succeeded=bool(y.success),
                           maximum_coordinate_change=float(np.max(abs(raw-old))),
                           rigorous=cert,inequalities=len(self.rows),free_points=len(self.free),hard_points=len(self.hard))


def physical_grid(surface,chart,levels,n):
    points=[(t,(Q(j,n) if k%2==0 else Q(2*j+1,2*n))) for k,t in enumerate(levels) for j in range(n)]
    x=np.array([float(t) for t,p in points]);a=2*np.pi*np.array([float(p) for t,p in points])
    active=np.array([t not in (levels[0],levels[-1]) for t,p in points])
    u=x.copy();v=a.copy()
    if np.any(active):u[active],v[active]=chart.inverse(x[active],a[active])
    X=surface.field(u,v)[:,0]
    if not np.isfinite(X).all():raise ArithmeticError('not a finite real physical operand')
    return points,X,u,v


def propose(surface,chart,table,n,eta):
    pts,X,u,v=physical_grid(surface,chart,table.levels,n)
    G=Network(pts,X,table.levels,n,table,eta);Y,report=G.solve()
    cols=surface.columns(u,v,0)
    keep=np.arange(len(X))//n
    weights=np.where((keep==1)|(keep==len(table.levels)-2),2.,1.)
    A=cols*weights[:,None];B=(Y-X)*weights[:,None]
    directions=[]
    for damping in (.02,.08):
        q=np.linalg.lstsq(np.vstack((A,damping*np.eye(A.shape[1]))),
                          np.vstack((B,np.zeros((A.shape[1],3)))),rcond=1.e-12)[0]
        report.setdefault('projection_errors',[]).append(float(np.linalg.norm(A@q-B)))
        directions.append(q)
    return directions,report
