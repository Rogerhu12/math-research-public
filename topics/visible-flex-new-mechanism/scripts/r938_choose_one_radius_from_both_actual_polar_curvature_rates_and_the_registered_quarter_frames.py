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
