"""Choose the radial acceleration from the true overlap of the two restored physical meridional curvatures."""
import numpy as np
from scipy.optimize import linprog
import r938_overlap_the_bending_of_two_closed_meridians_on_one_physical_interval_and_integrate_a_shared_metric as prev
m=prev.m
def restore(z):
    R,H,B,P,v=map(float,[z[k] for k in ('R','H','B','Pj','vj')]);a,c=float(z['A']),float(z['C']);axes=[]
    for j in range(2):
        f=str(j);nodes=z['nodes'+f];start,rate,theta=[float(z[key+f]) for key in ('angle0','curvature','angle1')];end=start+rate*(c-a)
        pieces=[prev.Piece(0,nodes,0.,start,B),prev.Piece(1,nodes,end,theta-end,B)]
        axes.append(dict(pcs=pieces,grid=nodes,base=z['base'+f],b=z['speed'+f],weights=z['weights'+f],basis=z['basis'+f],
            start=start,rate=rate,end=end,theta=theta,D=z['positions'+f],A=a,C=c,R=R,B=B))
    return axes,R,H,B,P,v,z['ell'].copy()
def rates(ax,s):
    th=np.empty(len(s));n=np.empty(len(s));a,c=ax['A'],ax['C']
    for j,I in enumerate((s<a,s>c)):
        if I.any():
            pc=ax['pcs'][j];b=ax['b'][j];y=pc.inverse(s[I]-(c if j else 0),b)
            th[I]=pc.heading(y);n[I]=pc.turn(y)/pc.speed(y,b)
    mid=(s>=a)&(s<=c);th[mid]=ax['start']+ax['rate']*(s[mid]-a);n[mid]=ax['rate']
    return th,n
def physical_corners(axes):
    return np.array([rho+(ax['C'] if i else 0.) for ax in axes for i,pc in enumerate(ax['pcs']) for rho in pc.integrals(pc.nodes,ax['b'][i],8)[:,0]])
def hats(x,t):
    k=np.clip(np.searchsorted(t,x,side='right')-1,0,len(t)-2);y=(x-t[k])/(t[k+1]-t[k])
    b=np.zeros((len(x),len(t)));b[np.arange(len(x)),k]=1-y;b[np.arange(len(x)),k+1]=y;return b
def ulimit(Pmax,delta,N0,N1,B):
    unit=(2/B)*(N1-N0);big=(np.pi/2)*Pmax
    def ok(z):
        return np.linalg.norm(unit-(1+z[:,None])*delta,axis=1)<=big*(1-z)
    lo=np.zeros(len(delta));hi=np.ones(len(delta))
    none=~ok(lo)
    for i in range(38):
        mid=(lo+hi)/2;good=ok(mid);lo=np.where(good,mid,lo);hi=np.where(good,hi,mid)
    return B*B*hi,none
class Source:
    def __init__(self,geometry,controls,station,order):
        self.axes,self.R,self.H,self.B,self.Pj,self.vj,self.end=geometry;self.controls=controls
        R=self.R;a,c=self.axes[0]['A'],self.axes[0]['C']
        s=np.unique(np.clip(np.r_[0.,station,physical_corners(self.axes),controls,(self.Pj+self.vj*R)/(1+self.vj),R],0,R))
        self.s=s=s[np.r_[True,np.diff(s)>2e-13]];self.s[-1]=R
        self.S=s;self.U=np.minimum(s,self.Pj+self.vj*(R-s))
        read=[prev.read_axis(v,s) for v in self.axes];self.turn=np.stack([v[0] for v in read],axis=1);self.n=np.stack([v[1] for v in read],axis=1)
        self.pos=np.stack([v[2] for v in read],axis=1);self.basis=hats(s,controls);self.nmin=np.min(self.n,axis=1)
        nodes,w=m.gauss(order);h=np.diff(s);xx=s[:-1,None]+h[:,None]*nodes;flat=xx.ravel();gg=hats(flat,controls)
        n=np.minimum(*[rates(ax,flat)[1] for ax in self.axes]);co=n*np.minimum(flat,self.Pj+self.vj*(R-flat))
        rate=(co[:,None]*gg).reshape(*xx.shape,len(controls))
        mass=h[:,None]*np.einsum('j,ijk->ik',w,rate);mom=h[:,None]*np.einsum('j,ij,ijk->ik',w,xx,rate)
        self.M=np.vstack((np.zeros(len(controls)),np.cumsum(mass,axis=0)));self.G=np.vstack((np.zeros(len(controls)),np.cumsum(mom,axis=0)))
        self.J=self.G-s[:,None]*self.M;self.Q=(self.U*self.nmin)[:,None]*self.basis
        self.eq=np.vstack((self.M[-1],self.G[-1]));self.target=[1+self.vj,self.Pj+self.vj*R]
        ex=np.eye(3)[0];ey=np.eye(3)[1];ez=np.eye(3)[2]
        dx=self.pos[:,1,0,None]*ey-self.pos[:,0,0,None]*ex+(self.pos[:,0,1]-self.pos[:,1,1])[:,None]*ez
        ns=[np.sin(self.turn[:,i,None])*er+np.cos(self.turn[:,i,None])*ez for i,er in enumerate((ex,ey))]
        self.kcap,self.none=ulimit(self.U,dx,*ns,self.B)
        self.ordinary=self.U[:,None]*self.basis-self.B*self.J
        self.ordinary_rhs=self.B*self.s
        self.col=self.Q-self.kcap[:,None]*self.J;self.colrhs=self.kcap*self.s
        self.bounds=[(1e-7,self.B*1.002)]*len(controls)
        for j,value in [(0,max(self.n[0])),(1,max(self.n[0])),(-1,max(self.end)),(-2,max(self.end))]:self.bounds[j]=(value,value)
    def field(self,w):
        P=self.s+self.J@w;v=1-self.M@w;mu=self.Q@w;K=np.zeros(len(P))
        if min(P[1:])<=0:raise ValueError('The common positive radius collapsed')
        K[0]=np.prod(self.n[0]);K[1:]=mu[1:]/P[1:];rel=self.basis@w
        ell=np.zeros_like(self.n);inter=(self.s>0)&(self.s<self.R)
        ell[inter]=((self.U[inter]/P[inter])*rel[inter])[:,None]*self.nmin[inter,None]/self.n[inter]
        ell[0]=self.n[0,::-1];ell[-1]=self.end
        return P,v,K,ell
    def quarter(self,P,v,K):
        return m.quarter(self.s/self.R,P,v,K,self.turn,self.pos,self.B)
    def report(self,w):
        P,v,K,ell=self.field(w);qr=self.quarter(P,v,K)
        return dict(radius_end=[P[-1],v[-1]],two_moment_error=self.eq@w-self.target,
            K_range=[min(K),max(K)],shape_peaks=np.max(ell,axis=0),shape_locations=self.s[np.argmax(ell,axis=0)],
            normal_curvature_peaks=self.n.max(axis=0),four_quarter_peaks=qr.max(axis=1),
            quarter_peaks_rho=self.s[1:][np.argmax(qr,axis=1)],kcap_zero=np.count_nonzero(self.none),
            working_actual_max=max(max(qr.max(axis=1)),np.max(ell)-self.B))
    def program(self,columns):
        rows=self.ordinary[1:];rhs=self.ordinary_rhs[1:];scale=np.maximum(self.U[1:],1e-12)
        if columns:
            rows=np.vstack((rows,self.col[1:]));rhs=np.r_[rhs,self.colrhs[1:]];scale=np.r_[scale,np.maximum(self.U[1:],1e-12)]
        # One common excess in physical curvature units is charged on every actual support.
        A=np.column_stack((rows,-scale));objective=np.r_[np.zeros(len(self.controls)),1.]
        eq=np.column_stack((self.eq,[0.,0.]));res=linprog(objective,A_ub=A,b_ub=rhs,A_eq=eq,b_eq=self.target,bounds=self.bounds+[(0,None)],method='highs')
        if not res.success:return None,dict(success=False,message=res.message)
        return res.x[:-1],dict(success=True,excess=res.x[-1],actual=self.report(res.x[:-1]))
    def direction(self,w,step):
        P,v,K,ell=self.field(w);Q=self.quarter(P,v,K);d=2e-6
        # The three arguments are independent at each physical station. Near the pole,
        # suppress the ill-conditioned first P perturbation, which has no curvature workload.
        dP=d*np.maximum(P,.01);dP[0]=0.;dP[1:]=np.minimum(dP[1:],.002*P[1:])
        Jp=(self.quarter(P+dP,v,K)-self.quarter(P-dP,v,K))/(2*dP[None,1:])
        Jv=(self.quarter(P,v+d,K)-self.quarter(P,v-d,K))/(2*d)
        Jk=(self.quarter(P,v,K+d)-self.quarter(P,v,K-d))/(2*d)
        DK=(self.Q[1:]-K[1:,None]*self.J[1:])/P[1:,None]
        J=Jp[:,:,None]*self.J[None,1:]-Jv[:,:,None]*self.M[None,1:]+Jk[:,:,None]*DK[None]
        rows=[];rhs=[]
        for mat,b,fac in ((self.ordinary,self.ordinary_rhs,self.U),(self.col,self.colrhs,self.U)):
            rows.extend(np.column_stack((mat[1:],-fac[1:])));rhs.extend(b[1:]-mat[1:]@w)
        for j in range(4):
            for i in np.flatnonzero((Q[j]>-.40)&(self.s[1:]>2e-4)):
                rows.append(np.r_[J[j,i],-1.]);rhs.append(-Q[j,i])
        bounds=[(max(l-v,-step),min(h-v,step)) for v,(l,h) in zip(w,self.bounds)]+[(0,None)]
        res=linprog(np.r_[np.zeros(len(w)),1.],A_ub=rows,b_ub=rhs,A_eq=np.column_stack((self.eq,[0.,0.])),b_eq=np.array(self.target)-self.eq@w,bounds=bounds,method='highs')
        return (res.x[:-1],float(res.x[-1])) if res.success else (None,res.message)

def weighted_closures(axis,terminal,subdivisions):
    # Bound each direction column around its own exact angular mean. The first
    # Taylor term integrates to zero and the variance is at most (angle span)^2/4.
    from fractions import Fraction as Q
    ar=prev.arc;ex=ar.exact;Z=(Q(0),Q(0))
    def scal(v,a):return ar.mul(v,(a,a))
    B,theta,R,A,C,n,alpha=map(ex,[axis[z] for z in ('B','theta','R','A','C','rate','start')])
    beta=alpha+n*(C-A);delta=theta-beta
    t4=[(A-alpha/B,)*2,(R-C-delta/B,)*2,*[(ex(x),)*2 for x in axis['D']]]
    for lo,hi,den in [(Q(0),alpha,B),(alpha,beta,n),(beta,theta,B)]:
        c0,s0=ar.trig(lo);c1,s1=ar.trig(hi)
        for j,p in enumerate((ar.add(s1,ar.minus(s0)),ar.add(c0,ar.minus(c1)))):
            t4[j+2]=ar.add(t4[j+2],ar.minus(scal(p,1/den)))
    acc=[[[Q(0),Q(0)] for j in range(5)] for i in range(4)]
    for side in (0,1):
        grid=list(map(ex,axis['grid']));base=[(ex(v),ex(v)) for v in axis['base'][side]]
        if side==0:base[-2:]=[(alpha*(1/n-1/B),)*2]*2
        else:base[:2]=[(3*delta*(1/n-1/B)/2,)*2]*2;base[-2:]=[terminal]*2
        th=lambda y:alpha*y if side==0 else beta+delta*y*(3-y*y)/2
        for k,(u,v) in enumerate(zip(grid,grid[1:])):
            h=v-u
            for j in range(subdivisions):
                aa,bb=Q(j,subdivisions),Q(j+1,subdivisions)
                points=[aa+(bb-aa)*Q(t,6) for t in range(7)]
                weight=[41,216,27,272,27,216,41];angles=[th(u+h*x) for x in points];delta_angle=angles[-1]-angles[0];tail=delta_angle**2/8
                blend=[x*x*(3-2*x) for x in points]
                for off in (0,1):
                    cw=[v*(x if off else 1-x) for v,x in zip(weight,blend)]
                    total=sum(cw);mass=h*(bb-aa)*total/840
                    if not mass:continue
                    mu=sum(a*w for a,w in zip(angles,cw))/total
                    c,s=ar.trig(mu);d=[Z,Z,*( (ar.down(l-tail),ar.up(r+tail)) for l,r in (c,s))]
                    d[side]=(Q(1),Q(1))
                    for col,coeff in [(0,base[k+off])]+[(i+1,(Q(1),Q(1))) for i,(part,node) in enumerate(axis['basis']) if part==side and node==k+off]:
                        for idx in (side,2,3):
                            l,r=ar.mul(scal(d[idx],mass),coeff);acc[idx][col][0]+=ar.down(l);acc[idx][col][1]+=ar.up(r)
    cols=[row[1:] for row in acc];rhs=[ar.add(b,ar.minus(row[0])) for b,row in zip(t4,acc)]
    w=list(map(ex,axis['weights']));M=[[scal(o,c) for o,c in zip(row,w)] for row in cols]
    mid=np.array([[(float(l)+float(r))/2 for l,r in row] for row in M])
    L=[[ex(n) for n in v] for v in np.linalg.inv(mid)];zvec=[ar.add(b,ar.minus((sum(v[0] for v in row),sum(v[1] for v in row)))) for row,b in zip(M,rhs)]
    def sumint(vals):
        vals=list(vals);return sum(v[0] for v in vals),sum(v[1] for v in vals)
    e=Q(0);r=Q(0)
    for i,row in enumerate(L):
        dz=sumint(scal(v,c) for v,c in zip(zvec,row));r=max(r,abs(dz[0]),abs(dz[1]));bound=Q(0)
        for j in range(4):
            a,b=sumint(scal(M[k][j],row[k]) for k in range(4));c=int(i==j);bound+=max(abs(a-c),abs(b-c))
        e=max(e,bound)
    if e>=1 or r>=1-e:return None,dict(subdivisions=subdivisions,relative_operator_error=float(e),relative_right_error=float(r))
    err=ar.up(r/(1-e));boxes=[(ar.down(v*(1-err)),ar.up(v*(1+err))) for v in w]
    return boxes,dict(subdivisions=subdivisions,relative_operator_error=float(e),relative_right_error=float(r),
        relative_radius_upper=float(err),positive_intervals=[[float(a),float(b)] for a,b in boxes])
