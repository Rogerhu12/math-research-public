"""A single linear physical support under two-sided bending, origin-ball and chain-separation constraints."""
import numpy as np
from scipy.interpolate import BSpline
from scipy.optimize import linprog
from scipy.spatial.distance import cdist

jets=((0,0),(1,0),(0,1),(2,0),(1,1),(0,2))

class Model:
    def __init__(self,lo,hi,knots,modes,decay):
        self.lo=lo;self.hi=hi;self.span=hi.z-lo.z
        t=np.r_[np.zeros(6),knots,np.ones(6)];self.b=BSpline(t,np.eye(len(t)-6)[:,3:-3],5)
        self.nrad=len(knots);self.freq=np.r_[0,2*np.arange(1,modes+1),2*np.arange(1,modes+1)]
        self.sin=np.r_[False,np.zeros(modes,bool),np.ones(modes,bool)]
        self.n=self.nrad*len(self.freq);self.decay=decay
    def hard(self,side,z,d):
        obj=self.lo if side==0 else self.hi;sg=1-2*side
        l=((z-obj.z)*sg)[:,None];x=l/self.span;f=obj.m[None];k=self.decay*np.maximum(0.,f-3)/self.span
        C=obj.C.copy();C[1]*=sg
        a=C[0];b=C[1]+k*a;c=C[2]/2+k*C[1]+.5*k*k*a
        P=a+b*l+c*l*l;Pd=b+2*c*l;Pdd=2*c
        gate=1+x**3*(-10+x*(15-6*x));gd=-30*x*x*(1-x)**2/self.span
        gdd=-60*x*(1-x)*(1-2*x)/self.span**2
        u=np.exp(-k*l)
        if d==0:return gate*u*P
        if d==1:return sg*u*(gd*P+gate*(Pd-k*P))
        return u*(gdd*P+2*gd*(Pd-k*P)+gate*(Pdd-2*k*Pd+k*k*P))
    def table(self,z,phi):
        f=self.lo.m;waves=np.exp(1j*f[:,None]*phi[None]);u=np.asarray(phi)
        base=[];D=[]
        for a,c in jets:
            co=self.hard(0,z,a)+self.hard(1,z,a);base.append((co@(waves*(1j*f[:,None])**c)).real)
            rad=self.b((z-self.lo.z)/self.span,a)/self.span**a
            v=self.freq[None,:]*u[:,None]+c*np.pi/2
            ang=self.freq[None,:]**c*np.where(self.sin,np.sin(v),np.cos(v))
            D.append(np.einsum('yr,uf->yurf',rad,ang).reshape(len(z),len(phi),self.n))
        return np.array(base),np.array(D)

def point(h,u,z):
    a=np.cos(u)[None];b=np.sin(u)[None]
    return np.stack((h[0]*a-h[2]*b,h[0]*b+h[2]*a,np.broadcast_to(z[:,None],h[0].shape)),axis=-1)

def measures(h,u,z,r,a0=None):
    val,d,k,dd,b,pp=h;rho=val+pp;aa=np.hypot(1.,d)
    if a0 is None:a0=np.ones_like(d)
    A=a0*rho/r-1;D=a0**2+r*dd/a0
    con=.5*(A+D-np.hypot(A-D,2*b))
    w=np.maximum(abs(rho),1e-12)
    # Normal form evaluated in the material orthonormal basis (horizontal section tangent, complementary tangent).
    hh=-1/(aa*w);mh=b/(aa**2*w);mm=dd/aa**3-b*b/(aa**3*w)
    cen=(hh+mm)/2;spread=np.hypot((hh-mm)/2,mh)
    X=point(h,u,z);normal=np.stack((np.broadcast_to(np.cos(u)[None],rho.shape),np.broadcast_to(np.sin(u)[None],rho.shape),-d),axis=-1)/aa[:,:,None]
    return dict(h_min=float(val.min()),rho_min=float(rho.min()),support_slack=float((val-r/aa).min()),minimum_matrix_eigenvalue=float(con.min()),
        upper_acceleration_slack=float((a0**3-r*dd).min()),radius=float(np.linalg.norm(X,axis=-1).max()),
        k=float(np.maximum(abs(cen-spread),abs(cen+spread)).max()) if rho.min()>0 else None),X,normal

def stack(X,names):
    steps=[];score=np.zeros(len(X[0]))
    for a,b in zip(X,X[1:]):
        d=cdist(a,b);cost=score[:,None]+d;arg=cost.argmin(axis=0);score=cost[arg,np.arange(len(b))];steps.append(arg)
    last=int(score.argmin());ids=[last]
    for prev in steps[::-1]:last=int(prev[last]);ids.append(last)
    return float(score[ids[0]]),ids[::-1]

def fit(model,z,u,hard,L,r,iterations,cap):
    base,D=model.table(z,u);value,rd,ap,dd,mix,qq=base
    val,dz,angle,acc,both,duu=D;rho=val+duu
    xy=len(z)*len(u);n=model.n;cur=np.zeros(n);log=[];best=None
    V=point(base,u,z);axis=np.stack((np.cos(u),np.sin(u),0*u),axis=-1);rot=np.stack((-np.sin(u),np.cos(u),0*u),axis=-1)
    XD=val[:,:,:,None]*axis[None,:,None,:]+angle[:,:,:,None]*rot[None,:,None,:]
    pick=np.unique(np.rint(np.array([.19,.39,.58,.79])*(len(z)-1)).astype(int))
    aff=[];rhs=[]
    for cycle in range(iterations):
        h=base+D@cur
        A0=np.hypot(1.,np.maximum(0.,abs(h[1])-.34)*.92) if cycle>=2 else np.ones_like(rd)
        a=A0;sg=np.sign(h[1]);K=a*(value+qq)/r-1;M=a**2+r*dd/a
        H=[];g=[]
        def constraint(work,constant,group,select=None):
            v=work.reshape(-1,n);y=np.asarray(constant).reshape(-1)
            if select is not None:v=v[select];y=y[select]
            cut=np.zeros((len(v),n+4));cut[:,:n]=v;cut[:,n+group]=-1
            H.append(cut);g.append(-y)
        def worst(work,value,group):
            ww=work.reshape(-1,n);vv=np.broadcast_to(value,work.shape[:-1]).ravel()
            at=vv+ww@cur;ix=np.argsort(at)[-cap:]
            constraint(ww,vv,group,ix)
        for a1 in np.linspace(0,np.pi,17,endpoint=False):
            v,w=np.cos(a1),np.sin(a1)
            grad=-(v*v*a[:,:,None]*rho/r+2*v*w*both+w*w*r*acc/a[:,:,None])
            constant=-(v*v*K+2*v*w*mix+w*w*M)
            worst(grad,constant,0)
        worst(r*acc,r*dd-a**3,0)
        worst(-rho,r/4-(value+qq),0);worst(-val,r+.003-value,1)
        # These slope guards are necessary to use the chosen a0 at those sites.
        if np.any(a>1):
            ids=np.flatnonzero(a.ravel()>1)
            d0=np.sqrt(np.maximum(0.,a*a-1))-sg*rd
            V0=(-sg[:,:,None]*dz).reshape(-1,n)[ids];d00=d0.ravel()[ids]
            box=np.zeros((len(ids),n+4));box[:,:n]=V0;H.append(box);g.append(-d00)
        # World origin radius uses all horizontal support derivatives as well as the physical height.
        sec=np.hypot(h[0],h[2]);rad=np.maximum(np.sqrt(np.maximum((5*r-.001)**2-z*z,1e-10)),1e-7)
        for turn in (0.,.14,-.14):
            ang=np.arctan2(h[2],h[0])+turn;v=np.cos(ang);w=np.sin(ang)
            worst(v[:,:,None]*val+w[:,:,None]*angle,v*value+w*ap-rad[:,None],1)
        X=point(h,u,z)
        stations=[hard[0],*[X[i] for i in pick],hard[1]]
        dist,ids=stack(stations,pick)
        row=np.zeros(n);cost=0.
        for j,(aa,bb) in enumerate(zip(stations,stations[1:])):
            sep=bb[ids[j+1]]-aa[ids[j]];nor=sep/max(np.linalg.norm(sep),1e-12)
            if j<len(pick):row+=XD[pick[j],ids[j+1]]@nor
            if j:row-=XD[pick[j-1],ids[j]]@nor
        # Duration slack of a finite representative path. The affine support of its norm sum is a lower bound.
        aff.append(-row);rhs.append(L-dist+row@cur)
        for row0,base0 in zip(aff,rhs):constraint(row0[None],np.array([base0]),2)
        for weight,i in [(1,0),(9,1),(2.7,2)]:
            q=np.zeros((1,n+4));q[0,n+i]=weight;q[0,-1]=-1;H.append(q);g.append([0.])
        aeq=np.vstack(H);ineq=np.concatenate(g);tr=.105 if cycle else .18
        sol=linprog(np.r_[np.zeros(n),.25,2.25,.675,.75],A_ub=aeq,b_ub=ineq,bounds=[(x-tr,x+tr) for x in cur]+[(0,None)]*4,method='highs')
        if not sol.success:log.append(dict(cycle=cycle,issue=sol.message));break
        trials=[]
        for frac in (1.,.56,.25,.10):
            q=cur+frac*(sol.x[:n]-cur);H0=base+D@q;diag,Y,_=measures(H0,u,z,r,a)
            length,_=stack([hard[0],*[Y[i] for i in pick],hard[1]],pick)
            loss=max(0,-diag['minimum_matrix_eigenvalue'],-diag['upper_acceleration_slack'],(r/4-diag['rho_min'])/r)+9*max(0.,diag['radius']-5*r,r+.003-diag['h_min'])+2.7*max(0.,L-length)
            trials.append((loss,frac,q,diag,length))
        grade,frac,cur,diag,length=min(trials,key=lambda t:t[0])
        log.append(dict(cycle=cycle,objective=float(sol.fun),amplitude=frac,physical=diag,sampled_separating_chain=length,working_loss=grade))
        # Keep the physical curvature and radius, consistently graded across different slope cells.
        valK=abs(diag['k'])*r if diag['k'] is not None else 3+20*max(0.,-diag['rho_min'])
        score=max(0,valK-1)+9*max(0,diag['radius']-5*r)+1.4*max(0,L-length)
        if best is None or score<best[0]:best=(score,cur.copy(),cycle)
    if best is None:return cur,log,None
    return best[1],log,best[2]
