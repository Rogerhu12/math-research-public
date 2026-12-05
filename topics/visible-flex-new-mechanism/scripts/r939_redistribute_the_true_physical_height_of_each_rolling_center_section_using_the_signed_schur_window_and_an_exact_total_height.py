"""Redistribute the physical height of true horizontal center sections at fixed end heights."""
import numpy as np
from scipy import sparse
from scipy.interpolate import BSpline
from scipy.optimize import linprog
from fractions import Fraction
import r939_repair_the_one_sided_center_curvature_with_positive_section_sums_and_two_independent_displacements_of_actual_section_centers as previous
op=previous.donor.op

class Height:
    def __init__(self,source,r):
        self.source=source;self.r=r;self.zl,self.zr=source.zl,source.zr;self.L=self.zr-self.zl
        t=np.unique(np.r_[np.arange(1,49)/49.,[.0008,.0016,.0033,.0055,.0085,.012,.017,.023,.028,.034,.042,.935,.951,.966,.973,.98,.987,.992,.996,.998,.9992]])
        knots=np.r_[np.zeros(6),t,np.ones(6)];self.n=len(knots)-6
        self.basis=BSpline(knots,np.eye(self.n),5);self.integral=self.basis.antiderivative()
        self.mass=(knots[6:]-knots[:-6])/6.;self.c=np.ones(self.n)
        self.spline_t=knots;self.bounds=np.tile([.54,2.65],(self.n,1))
        self.bounds[:6]=1.;self.bounds[-6:]=1.
    def close_mass(self,c):
        q=list(map(Fraction.from_float,map(float,c)))
        t=list(map(Fraction.from_float,map(float,self.spline_t)))
        mass=[(t[i+6]-t[i])/6 for i in range(self.n)]
        i=max(range(6,self.n-6),key=lambda j:float(mass[j])*min(c[j]-.54,2.65-c[j]))
        q[i]=1-sum(mass[j]*(q[j]-1) for j in range(self.n) if j!=i)/mass[i]
        if not Fraction.from_float(.54)<=q[i]<=Fraction.from_float(2.65):raise ArithmeticError('Positive clock correction exceeds its physical interval')
        c=c.copy();c[i]=float(q[i]);self.exact_pivot=(i,str(q[i].numerator),str(q[i].denominator))
        return c

    def tables(self,z):
        x=np.clip((z-self.zl)/self.L,0.,1.)
        return self.basis(x),self.basis(x,nu=1)/self.L,self.integral(x)*self.L
    def image(self,z,c=None):
        c=self.c if c is None else c
        B,D,A=self.tables(z);inside=(z>=self.zl)&(z<=self.zr)
        return np.where(inside,self.zl+A@c,z),np.where(inside,B@c,1.),np.where(inside,D@c,0.)
    def invert(self,value):
        value=np.asarray(value).ravel();out=value.copy();inside=(value>self.zl)&(value<self.zr)
        goal=value[inside]
        if len(goal):
            x=goal.copy();low=np.full_like(x,self.zl);high=np.full_like(x,self.zr)
            for _ in range(28):
                y,p,_=self.image(x);err=y-goal
                if abs(err).max()<2.5e-13:break
                low=np.where(err<0,x,low);high=np.where(err>0,x,high)
                v=x-err/p;x=np.where((v<low)|(v>high),.5*(low+high),v)
            else:raise ArithmeticError('Physical height primitive failed its inverse residual')
            out[inside]=x
        return out
    @staticmethod
    def transform(H,l,lp):
        h,p,k,v,b,rho=H
        return np.stack((h,p/l,(k*l-p*lp)/l**3,v,b/l,rho))
    def center(self,z,phi):
        Z=self.invert(z);_,l,lp=self.image(Z)
        return self.transform(self.source.center(Z,phi),l,lp)
    def table(self,z,u,H=None):
        if H is None:H=self.source.center(z,u)
        return (z,u,H,*self.tables(z))
    def evaluate(self,data,c=None):
        z,u,H,B,D,A=data;c=self.c if c is None else c
        l=B@c;lp=D@c;Z=self.zl+A@c
        V=self.transform(H,l,lp)
        p,k,b,rho=V[[1,2,4,5]]
        a=np.hypot(1.,p);h=1/(a*rho);m=b/a;q=k/a**3
        v=.5*((h+h*m*m-q)-np.hypot(h-h*m*m+q,2*h*m))
        return V,Z,v
    def report(self,data,c):
        H,z,v=self.evaluate(data,c);j=int(v.argmin());phi=data[1]
        q=H[2]/(1+H[1]**2)**1.5
        return dict(curvature=float(v[j]),factor=float(1+self.r*v[j]),original_height=float(data[0][j]),height=float(z[j]),angle=float(phi[j]),
                    height_derivative=float(1-self.r*q.max()),support=float(np.min(H[0]-.18*z*H[1])))
    def constraint(self,data,c,hard,first):
        z,u,H,B,D,A=data;l=B@c;lp=D@c;h,p,k,_,b,rho=H;R=np.hypot(l,p);K=1/(2*self.r)
        y=b/(l/R+K*rho);L=.54;active=2*p*p>L*L
        limit=np.full_like(p,np.inf);limit[active]=np.sqrt(3*(2*L*L+p[active]**2)*(L*L+p[active]**2)**2/
             (p[active]**2*(2*p[active]**2-L*L)))
        y=np.clip(y,-limit,limit)
        F=R**3-y*y*l*l/R+(2*b*y-K*rho*y*y)*l
        dF=3*l*R-y*y*l*(l*l+2*p*p)/R**3+2*b*y-K*rho*y*y
        rows=[];values=[]
        def add(matrix,rhs,sl=-1,scale=1.):
            n=len(matrix);sc=np.zeros((n,4))
            if sl>=0:sc[:,sl]=-np.broadcast_to(scale,(n,))
            rows.append(sparse.hstack((sparse.csr_matrix(matrix),sparse.csr_matrix(sc)),format='csr'));values.append(np.broadcast_to(rhs,(n,)))
        add((k-K*dF)[:,None]*B-p[:,None]*D,K*F-(k*l-p*lp),0,R**3)
        if first:
            ok=h<1.499-self.r;wall=np.sqrt(np.maximum(0.,(1.499-self.r)**2-h*h))
            add(A[ok],wall[ok]-self.zl-A[ok]@c,2)
        for sg in (-1.,1.):add(sg*np.eye(self.n),0.,3)
        # Read the two actual changing positions and the source normal in each contact inequality.
        V,Z,_=self.evaluate(data,c);C,N,_,_=op.physical.normal_data(V,Z,u);X=C+self.r*N
        contact=op.contacts(X,N,hard,self.r);ez=np.array([0.,0.,1.]);nvec=np.c_[np.cos(u),np.sin(u),0.*u]
        at=np.hypot(1.,V[1]);U=V[1,:,None]*nvec+ez
        for side,ii,jj,e,depth,ct in contact:
            row=np.zeros((len(ii),self.n))
            for ids,sg in ((ii,-1.),(jj,1.)):
                ind=ids%ct;use=ind<len(u);j=ind[use]
                weight=e[use].copy();weight[ids[use]>=ct,2]*=-1
                nterm=np.einsum('ni,ni->n',weight,U[j])*(p[j]/l[j]**2)/at[j]**3
                dx=weight[:,2,None]*A[j]+self.r*nterm[:,None]*B[j]
                if sg==-1:dx+=side*self.r*nterm[:,None]*B[j]
                row[use]-=sg*dx
            add(row,-depth,1)
        bounds=(self.bounds-c[:,None]).tolist()+[(0.,None)]*4
        sol=linprog(np.r_[np.zeros(self.n),1.,11.,12.,.0017],A_ub=sparse.vstack(rows),b_ub=np.concatenate(values),
            A_eq=np.r_[self.mass,[0.,0.,0.,0.]][None,:],b_eq=[1.-self.mass@c],bounds=bounds,method='highs-ipm')
        if not sol.success:raise ArithmeticError(sol.message)
        return sol.x[:self.n],sol.x[self.n:].tolist()
    def fit(self,work,broad,hard,first,steps):
        # Each broad point is a real donor evaluation. Promote actual failures, retaining past witnesses.
        z,u,H=work[:3];z2,u2,H2=broad[:3];history=[];saved=[];grid=work
        fullX=np.stack(((z2-self.zl)/self.L,np.cos(u2),np.sin(u2)),axis=1)
        for it in range(steps):
            c=self.c.copy();previous=self.report(broad,c)
            step,sl=self.constraint(grid,c,hard,first);results=[];best=None
            for f in (0.,.12,.29,.50,.75,1.):
                v=c+f*step
                a=self.report(work,v);b=self.report(broad,v)
                loss=max(-a['curvature'],-b['curvature'])+.17*(-a['curvature']-b['curvature'])
                if best is None or loss<best[0]-3e-9:best=(loss,f,v.copy())
                results.append([f,a['curvature'],b['curvature']])
            self.c=self.close_mass(best[2])
            _,__,ev=self.evaluate(broad,self.c)
            order=np.argsort(ev);points=[]
            for i in order:
                if not points or np.min(np.linalg.norm(fullX[points]-fullX[i],axis=1))>.040:
                    points.append(int(i))
                if len(points)>=36:break
            newpts=[i for i in points if i not in saved];saved+=newpts
            history.append(dict(fraction=best[1],slacks=sl,trials=results,new_broad_witnesses=len(newpts),before=previous))
            if not newpts and best[1]==0:break
            grid=self.table(np.r_[z,z2[saved]],np.r_[u,u2[saved]],np.column_stack((H,H2[:,saved])))
        return history
