"""Open-collar periodic material maps, their whole-domain inverse bounds, and physical three-Gram response."""
import numpy as np
from scipy import sparse
import clarabel
import r940_use_the_saved_twenty_sixth_physical_cap_to_optimize_its_complete_clamped_circumference_and_its_world_positions_in_one_step as branch
base=branch.base


def spline(t,d):
    t=np.asarray(t);z=np.clip(t,-2.,2.)
    if d==0:
        a=np.abs(z)
        y=np.where(a<1.,(4.-6*a*a+3*a**3)/6.,(2.-a)**3/6.)
    elif d==1:
        a=np.abs(z)
        y=np.where(a<1.,np.sign(z)*(-2*a+1.5*a*a),-np.sign(z)*(2.-a)**2/2.)
    elif d==2:
        a=np.abs(z);y=np.where(a<1.,-2.+3.*a,2.-a)
    else:raise ValueError("the chart has exactly two required jet orders")
    return np.where(np.abs(t)<2.,y,0.)


class Clock:
    def __init__(self,H,n=18,k=7):
        self.H=H;self.a=.055;self.b=H.circle.stop-.035;self.P=self.b-self.a
        self.n=n;self.k=k;self.centers=np.arange(2,n-1);self.nr=len(self.centers);self.m=self.nr*k
        self.waves=2*np.arange(k);self.twist=2*np.arange(1,k+1);self.sz=2*self.m
    def components(self,w,v,order=1):
        t=(w-self.a)/self.P*self.n
        b=[spline(t[:,None]-self.centers[None,:],j)*(self.n/self.P)**j for j in range(order+1)]
        even=[self.waves**j*np.cos(v[:,None]*self.waves+np.pi*j/2.) for j in range(order+1)]
        odd=[self.twist**j*np.sin(v[:,None]*self.twist+np.pi*j/2.) for j in range(order+1)]
        return b,even,odd
    def values(self,w,v,y,order):
        b,c,s=self.components(w,v,order);r,z=y.reshape(2,self.nr,self.k)
        out={}
        for a in range(order+1):
            for t in range(order+1-a):
                out[a,t]=np.stack((self.P*np.sum((b[a]@r)*c[t],axis=1),
                                    np.sum((b[a]@z)*s[t],axis=1)),axis=1)
        return out
    def apply(self,w,v,j,y,full=False,j2=None):
        a=self.values(w,v,y,2 if full else 1);n=len(w)
        local=np.stack((a[1,0],a[0,1]),axis=2)+np.eye(2)
        J=local@j
        if full:
            hh=np.stack((a[2,0],a[1,1],a[1,1],a[0,2]),axis=2).reshape(n,2,2,2)
            h2=np.einsum("nkab,nai,nbj->nkij",hh,j,j)+np.einsum("nka,naij->nkij",local,j2)
            return w+a[0,0][:,0],v+a[0,0][:,1],J,h2
        return w+a[0,0][:,0],v+a[0,0][:,1],J
    def bound(self,y):
        # Coordinates (w-start)/width and v. Derivative of the cardinal cubic is the difference
        # of its two quadratic translates, whose complete translates form a nonnegative partition.
        y=y.reshape(2,self.nr,self.k);mm=[]
        for i,waves in enumerate((self.waves,self.twist)):
            a=np.pad(y[i],((1,1),(0,0)))
            mm.append((self.n*np.max(abs(np.diff(a,axis=0)),axis=0).sum(),
                       np.sum(waves*np.max(abs(a),axis=0))))
        # Round conservatively. The coefficient arithmetic can also be replayed as exact binary fractions.
        return float(np.linalg.norm(mm)*(1+1e-12)+1e-14)
    def exact_squared_bound(self,y):
        from fractions import Fraction
        blocks=y.reshape(2,self.nr,self.k)
        bounds=[]
        for a,weights in zip(blocks,(self.waves,self.twist)):
            du=Fraction(0);dv=Fraction(0)
            for j,k in enumerate(weights):
                b=[Fraction(0)]+[Fraction(float(v)) for v in a[:,j]]+[Fraction(0)]
                du+=self.n*max(abs(t-u) for t,u in zip(b[1:],b[:-1]))
                dv+=int(k)*max(abs(v) for v in b)
            bounds.extend((du,dv))
        value=sum(t*t for t in bounds)
        if value>=Fraction(81,100)**2:raise ArithmeticError("whole-cylinder Jacobian certificate failed")
        return float(np.nextafter(float(value),np.inf))

    def column_rows(self,w,v):
        b,c,s=self.components(w,v,1)
        def mat(a,t,even):
            q=c[t] if even else s[t]
            return (b[a][:,:,None]*q[:,None,:]).reshape(len(w),self.m)
        R=self.H.circle;A=self.H.speed.speed(w);C=R.evaluate(w,self.H.coeff)
        raw=np.clip(w/self.H.speed.stop*self.H.speed.cells,0,self.H.speed.cells)
        Ap=self.H.speed.q(raw,nu=1)*self.H.speed.cells/self.H.speed.stop
        Ap[w>=R.stop]=0.
        t=np.clip(self.H.speed.length(w)*R.cells/R.L,0,R.cells)
        Cp=(R.b(t,nu=1)@self.H.coeff)*(R.cells/R.L)*A;Cp[w>=R.stop]=-self.H.speed.flat
        phi=self.P*mat(0,0,True);pw=self.P*mat(1,0,True);pv=self.P*mat(0,1,True)
        bw=mat(1,0,False);bv=mat(0,1,False)
        # In the ON coframe of H, the first two components are meridional and circular.
        G=np.zeros((len(w),2,2,self.sz));G[:,0,0,:self.m]=2*(pw+(Ap/A)[:,None]*phi)
        G[:,0,1,:self.m]=(A/C)[:,None]*pv;G[:,0,1,self.m:]=(C/A)[:,None]*bw
        G[:,1,0]=G[:,0,1];G[:,1,1,:self.m]=2*(Cp/C)[:,None]*phi;G[:,1,1,self.m:]=2*bv
        return G


class Table:
    def __init__(self,O,H,s,u,worldjets):
        self.O=O;self.H=H;self.s=s;self.u=u
        self.w,self.v,self.j,_=H.chart.full(s,u)
        self.G=np.einsum("nia,nja->nij",worldjets[:,1:3],worldjets[:,1:3])
    def price(self,state=None,full=False):
        w,v,j=(self.w,self.v,self.j) if state is None else state
        a=self.H.speed.speed(w);c=self.H.circle.evaluate(w,self.H.coeff)
        J=np.stack((a,c),axis=1)[:,:,None]*j
        inv=np.linalg.inv(J)
        # J maps a material tangent to its target ON coordinates; pull G back through J^-1.
        C=np.swapaxes(inv,1,2)@self.G@inv
        val=np.log(np.linalg.eigvalsh(C))
        stats=dict(lower=float(-val[:,0].min()),upper=float(val[:,1].max()),rms=float(np.sqrt(np.mean(val*val))))
        if full:return stats,C,val
        return stats
    def trial(self,y):return self.O.apply(self.w,self.v,self.j,y)
    def accept(self,y):self.w,self.v,self.j=self.trial(y)


def step(O,banks,trust):
    selected=[];uniform=[];peak=0.
    for b in banks:
        stats,C,vals=b.price(full=True);peak=max(peak,stats["lower"],stats["upper"])
        ids=set()
        for i in (0,1):
            v=vals[:,i]*(2*i-1)
            ids.update(base.separated(b.s,b.u,v,80,.095,.12))
        ids=np.asarray(sorted(ids),int)
        g=O.column_rows(b.w[ids],b.v[ids])
        selected.extend(zip(C[ids],g))
        ids=np.arange(0,len(b.w),max(1,len(b.w)//180))
        g=O.column_rows(b.w[ids],b.v[ids])
        uniform.extend(zip(C[ids],g))
    n=O.sz;N=n+1;t=np.exp(.88*peak);l=1./t;A=[];rhs=[];cones=[]
    def psd(g,c):
        q=np.stack([g[0,0]+g[1,1],g[0,0]-g[1,1],2*g[0,1]])
        A.append(sparse.csr_matrix(-q));rhs.extend([c[0,0]+c[1,1],c[0,0]-c[1,1],2*c[0,1]])
        cones.append(clarabel.SecondOrderConeT(3))
    eye=np.eye(2)
    for C,G in selected:
        m=np.zeros((2,2,N));m[:,:,:n]=t*G;m[:,:,n]=eye;psd(m,t*eye-C)
        m[:,:,:n]=-l*G;psd(m,C-l*eye)
    A.append(sparse.vstack([sparse.eye(n,N),-sparse.eye(n,N)],format="csc"))
    rhs.extend(np.full(2*n,trust));cones.append(clarabel.NonnegativeConeT(2*n))
    F=[];res=[]
    for C,G in uniform:
        F.extend((G[0,0],np.sqrt(2.)*G[0,1],G[1,1]))
        res.extend((C[0,0]-1.,np.sqrt(2.)*C[0,1],C[1,1]-1.))
    F=np.asarray(F);fac=.18/len(F)
    d=np.r_[np.tile(1+(O.waves/5.)**4,O.nr),np.tile(1+(O.twist/5.)**4,O.nr)]
    P=sparse.block_diag((np.diag(d*.38)+fac*(F.T@F),np.ones((1,1))*1e-8),format="csc")
    q=np.r_[-fac*(F.T@np.asarray(res)),1.]
    opt=clarabel.DefaultSettings();opt.verbose=False;opt.max_iter=100;opt.time_limit=120
    ans=clarabel.DefaultSolver(sparse.triu(P,format="csc"),q,sparse.vstack(A,format="csc"),np.asarray(rhs),cones,opt).solve()
    if ans.x is None:return None,dict(status=str(ans.status))
    y=np.asarray(ans.x)[:n]
    if not np.isfinite(y).all():return None,dict(status="nonfinite coefficient")
    return y,dict(status=str(ans.status),forecast_slack=float(ans.x[-1]),sites=len(selected),coefficients=n)
