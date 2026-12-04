"""Co-design the two signed meridian turn rates and the physical polar metric on one arclength."""
import numpy as np
from scipy.interpolate import BSpline
from scipy.optimize import least_squares
from r938_construct_both_signed_mirror_meridians_and_their_common_signed_gauss_radius_for_the_larger_marked_waist import gauss, cumulative, quarter, world
from scipy.spatial import cKDTree


class CommonArc:
    def __init__(self,ends,angles,nhard,Pj,vj,Kj,r,nc,nw,stations,order):
        self.ends=np.asarray(ends);self.angles=np.asarray(angles);self.nhard=np.asarray(nhard)
        self.Pj=Pj;self.vj=vj;self.Kj=Kj;self.r=r;self.nc=nc;self.nw=nw
        self.x=np.unique(np.r_[0.,1.,stations])
        self.V=2+2*(nc-3)+(nw-3)
        self.press=None
        self.eye=np.eye(self.V);self.wstart=2+2*(nc-3)
        def basis(n):
            breaks=np.linspace(0,1,n-2)
            return BSpline(np.r_[np.zeros(3),breaks,np.ones(3)],np.eye(n),3)
        Tb=basis(nc);Wb=basis(nw);Ti=Tb.antiderivative()
        self.edges=np.unique(np.r_[self.x,Tb.t,Wb.t])
        self.ix=np.searchsorted(self.edges,self.x)
        t,weight=gauss(order);h=np.diff(self.edges)
        self.weights=h[:,None]*weight;quad=self.edges[:-1,None]+h[:,None]*t
        self.nq=quad.size;self.u=np.r_[quad.ravel(),self.x]
        self.Tb=Tb(self.u);self.Ti=Ti(self.u)-Ti(0.);self.Wb=Wb(self.u)
        self.w_linear_derivative=Wb.t[4]/3
        self.coeff0=np.zeros((2,nc));self.Dcoeff=np.zeros((2,nc,self.V))
        mass=Ti(1)-Ti(0);pivot=nc//2
        self.free=np.array([j for j in range(nc-1) if j not in (1,pivot)])
        for i in range(2):
            A=self.Dcoeff[i];J=2+i*(nc-3)+np.arange(nc-3)
            A[self.free,J]=1;A[1]=A[0];A[-1,0]=nhard[i]
            self.coeff0[i,pivot]=angles[i]/mass[pivot]
            A[pivot]=-mass@A/mass[pivot]
        self.rates0=self.Tb@self.coeff0.T;self.ratesD=np.einsum('ij,ajv->iav',self.Tb,self.Dcoeff)
        self.angles0=self.Ti@self.coeff0.T;self.anglesD=np.einsum('ij,ajv->iav',self.Ti,self.Dcoeff)
        self.wend=Pj*Kj/np.prod(nhard)
        self.Wstatic=np.zeros(nw);self.Wstatic[1]=self.w_linear_derivative
        self.WD=np.zeros((nw,self.V));self.WD[2:-1,self.wstart:]=np.eye(nw-3)

    def integral(self,val):
        g=val[:self.nq].reshape((*self.weights.shape,*val.shape[1:]))
        block=np.einsum('ij,ij...->i...',self.weights,g)
        return cumulative(block)[self.ix]

    def seed(self,L,H,bends,phase):
        p=np.zeros(self.V);p[:2]=[L,H]
        from numpy.polynomial import Polynomial
        y=Polynomial([0.,1.])
        for i in range(2):
            init=(self.angles[i]*y*(3-y*y)/2+bends[i]*(4*y*(1-y))**3
                  +L*self.nhard[i]*y**3*(y-1))
            # Fit the heading by its integral, keeping its required terminal value and curvature exact.
            J=2+i*(self.nc-3)+np.arange(self.nc-3)
            th=self.angles0[self.nq:,i]+self.anglesD[self.nq:,i]@p
            fix=np.linalg.lstsq(self.anglesD[self.nq:,i][:,J],init(self.x)-th,rcond=1e-9)[0]
            p[J]=fix
        z=np.linspace(0,1,self.nw)[2:-1]
        p[self.wstart:]=z*(1+phase*np.exp(-((z-.56)/.24)**2))*(1-z**8)+(self.wend/L)*z**9
        return p

    def evaluate(self,p):
        L,H=p[:2];eL,eH=self.eye[:2]
        wcoef=self.Wstatic+self.WD@p;wcoef[-1]=self.wend/L
        wcD=self.WD.copy();wcD[-1,0]=-self.wend/L**2
        wt=self.Wb@wcoef;dw=self.Wb@wcD
        rates=self.rates0+np.einsum('iav,v->ia',self.ratesD,p);dnu=self.ratesD
        angles=self.angles0+np.einsum('iav,v->ia',self.anglesD,p);da=self.anglesD
        c=np.cos(angles);s=np.sin(angles)
        xrad=L*self.integral(c);drop=L*self.integral(s)
        dx=self.integral(c)[:,:,None]*eL-L*self.integral(s[:,:,None]*da)
        dd=self.integral(s)[:,:,None]*eL+L*self.integral(c[:,:,None]*da)
        prod=np.prod(rates,axis=1);dp=rates[:,0,None]*dnu[:,1]+rates[:,1,None]*dnu[:,0]
        dens=wt*prod;dz=dw*prod[:,None]+wt[:,None]*dp
        mass=self.integral(dens);dm=self.integral(dz)
        moment=self.integral(dens*self.u);dmo=self.integral(dz*self.u[:,None])
        x=self.x;P=L*(x*(1-mass)+moment);v=1-mass
        dP=P[:,None]/L*eL+L*(dmo-x[:,None]*dm);dv=-dm
        j=slice(self.nq,None);wt=wt[j];dw=dw[j];rates=rates[j];dn=dnu[j];angles=angles[j];da=da[j]
        n=rates/L;nd=(dn-n[:,:,None]*eL)/L
        T=wt[:,None]*rates[:,::-1];dT=dw[:,None,:]*rates[:,::-1,None]+wt[:,None,None]*dn[:,::-1]
        z=H-drop;dzaxis=eH-dd
        eq=np.r_[xrad[-1]-self.ends[:,0],z[-1]-self.ends[:,1],P[-1]-self.Pj,v[-1]+self.vj]
        deq=np.vstack((dx[-1],dzaxis[-1],dP[-1],dv[-1]))
        values=[];derivs=[]
        def group(a,b):
            values.append(np.atleast_1d(a).ravel());derivs.append(np.asarray(b).reshape(-1,self.V))
        # These rate-control inequalities bound the true meridian curvature over the complete spline.
        cturn=self.coeff0+np.einsum('ikv,v->ik',self.Dcoeff,p)
        for sg in (-1,1):
            group(sg*self.r*cturn-L,sg*self.r*self.Dcoeff-eL)
            group(sg*self.r*T[1:]-P[1:,None],sg*self.r*dT[1:]-dP[1:,None,:])
        group(.025*x[1:]-P[1:],-dP[1:])
        group(-xrad[1:],-dx[1:]);group(-z,-dzaxis)
        radius=np.hypot(xrad,z)
        group(radius-5*self.r,(xrad[:,:,None]*dx+z[:,:,None]*dzaxis)/np.maximum(radius[:,:,None],1e-8))
        prodn=n[:,0]*n[:,1];dprod=n[:,0,None]*nd[:,1]+n[:,1,None]*nd[:,0]
        aw=np.maximum(-wt,0);ap=np.maximum(-prodn,0)
        group(self.r*aw*ap,self.r*(-dw*(wt<0)[:,None]*ap[:,None]-dprod*(prodn<0)[:,None]*aw[:,None]))
        # The physical radial lines are geodesics. Each fixed quarter has intrinsic length pi*P/2.
        difference=np.column_stack((-xrad[:,0],xrad[:,1],z[:,1]-z[:,0]))
        deriv=np.stack((-dx[:,0],dx[:,1],dzaxis[:,1]-dzaxis[:,0]),axis=1)
        chord=np.linalg.norm(difference,axis=1)
        group(chord[1:]-np.pi/2*P[1:],np.einsum('ij,ijv->iv',difference[1:],deriv[1:])/np.maximum(chord[1:,None],1e-10)-np.pi/2*dP[1:])
        hess=np.concatenate(values);jac=np.vstack(derivs)
        return dict(P=P,v=v,dP=dP,dv=dv,n=n,dn=nd,angles=angles,angleD=da,w=wt,wcoef=wcoef,
                    turncoef=cturn,ellnum=T,ellnumD=dT,xrad=xrad,xradD=dx,z=z,zD=dzaxis,drop=drop,
                    eq=eq,deq=deq,ineq=hess,dineq=jac,cuts=tuple(map(len,values)))

    def physical(self,p):
        V=self.evaluate(p);P=V['P'];T=V['ellnum'];n=V['n']
        ell=np.empty_like(n);ell[0]=n[0,::-1];ell[1:]=T[1:]/P[1:,None]
        K=n[:,0]*ell[:,0]
        return dict(x=self.x,rho=p[0]*self.x,P=P,v=V['v'],K=K,ell=ell,n=n,theta=V['angles'],
                    pos=np.stack((V['xrad'],V['drop']),axis=2),turn_controls=V['turncoef'],omega_controls=V['wcoef'],
                    endpoint_residual=V['eq'],inequality_max_by_family=np.array([np.max(t) for t in np.split(V['ineq'],np.cumsum(V['cuts'])[:-1])]),
                    lengths=np.array([p[0],p[0]]))


def source_columns(D,q,hard,idx):
    n=len(D.x);count=n*4+len(hard[0]);base=idx%count
    mir=np.where(idx<count,1.,-1.)
    X=np.zeros((len(idx),3));N=np.zeros_like(X)
    DX=np.zeros((len(idx),3,D.V));DN=np.zeros_like(DX)
    sel=base>=4*n
    X[sel]=hard[0][base[sel]-4*n];N[sel]=hard[1][base[sel]-4*n]
    for b in range(4):
        ax=b//2;sg=(-1,1)[b%2];mask=base//n==b;j=base[mask]%n
        X[mask,ax]=sg*q['xrad'][j,ax];X[mask,2]=q['z'][j,ax]
        DX[mask,ax]=sg*q['xradD'][j,ax];DX[mask,2]=q['zD'][j,ax]
        th=q['angles'][j,ax];da=q['angleD'][j,ax]
        N[mask,ax]=sg*np.sin(th);N[mask,2]=np.cos(th)
        DN[mask,ax]=sg*np.cos(th)[:,None]*da;DN[mask,2]=-np.sin(th)[:,None]*da
    X[:,2]*=mir;N[:,2]*=mir;DX[:,2]*=mir[:,None];DN[:,2]*=mir[:,None]
    return X,N,DX,DN


def select_physical_constraints(D,p,hard,count):
    A=D.physical(p);X,N=world(A,p[1],hard);tree=cKDTree(X);pairs=[]
    for sign in (-1,1):
        dist,near=tree.query(X+sign*D.r*N,k=12)
        l2=np.sum((X[near]-X[:,None])**2,axis=2)
        bad=(D.r**2-dist**2)/np.maximum(l2,.04**2)
        bad[l2<.00001**2]=-1e5
        row=np.arange(len(X));col=np.argmax(bad,axis=1)
        for a in np.argsort(bad[row,col])[::-1]:
            b=near[a,col[a]]
            if bad[a,col[a]]<.0001:break
            if (a,b,sign) not in pairs:pairs.append((int(a),int(b),sign))
            if sum(pair[2]==sign for pair in pairs)>=count:break
    sign_consistent=bool(np.min(A['P'][1:])>.000001)
    if sign_consistent:
        vals=quarter(A,D.r)
        active=np.unique(np.concatenate([1+np.argsort(vals[g])[-2:] for g in range(1,4)]))
    else:active=np.array([],int)
    D.press=(hard,np.asarray(pairs,int).reshape(-1,3),active)
    return dict(pairs=pairs,quarter_stations=D.x[active])


def physical_rows(D,q):
    hard,pairs,I=D.press;out=[];grad=[]
    if len(pairs):
        a,b,sg=pairs.T
        X,N,DX,DN=source_columns(D,q,hard,a);Y,_,DY,_=source_columns(D,q,hard,b)
        diff=Y-X;dd=DY-DX;l2=np.einsum('ij,ij->i',diff,diff)
        dl2=2*np.einsum('ij,ijv->iv',diff,dd)
        val=2*sg*D.r*np.einsum('ij,ij->i',N,diff)-l2
        jac=(2*sg*D.r)[:,None]*(np.einsum('ij,ijv->iv',diff,DN)+np.einsum('ij,ijv->iv',N,dd))-dl2
        den=np.maximum(l2,.04**2)
        out.append(.22*val/den)
        grad.append(.22*(jac-(val/den)[:,None]*dl2*(l2>.04**2)[:,None])/den[:,None])
    if len(I):
        # A frozen active model uses the directional derivatives of the actual physical fields.
        # Keep K inside its curvature budget only in this proposal. The physical report uses the unmodified K.
        n=q['n'][I];dn=q['dn'][I];P=q['P'][I];dP=q['dP'][I]
        en=q['ellnum'][I,0];de=q['ellnumD'][I,0]
        k=n[:,0]*en/np.maximum(P,.001)
        dk=(dn[:,0]*en[:,None]+n[:,0,None]*de-k[:,None]*dP*(P>.001)[:,None])/np.maximum(P,.001)[:,None]
        pos=np.stack((q['xrad'][I],-q['z'][I]),axis=2)
        dp=np.stack((q['xradD'][I],-q['zD'][I]),axis=2)
        eps=2e-6
        def row(j,h):
            def data(a,b):
                v=a if j is None else a+h*b[...,j]
                return np.concatenate((np.zeros_like(v[:1]),v),axis=0)
            aa=dict(theta=data(q['angles'][I],q['angleD'][I]),pos=data(pos,dp),P=np.maximum(data(P,dP),.001),
                v=data(q['v'][I],q['dv'][I]),K=np.clip(data(k,dk),-.999/D.r**2,.999/D.r**2),n=data(n,dn))
            return (D.r*quarter(aa,D.r)[1:]).ravel()
        base=row(None,0.)
        out.append(base);grad.append(np.stack([(row(j,eps)-row(j,-eps))/(2*eps) for j in range(D.V)],axis=1))
    return (np.concatenate(out),np.vstack(grad)) if out else (np.empty(0),np.empty((0,D.V)))


def optimize(D,p,eq_scale,penalty,budget):
    n=D.V;anchor=p.copy();stored={}
    def calc(x):
        if 'x' in stored and np.array_equal(x,stored['x']):return stored['f'],stored['J']
        q=D.evaluate(x);gi=q['ineq'];gj=q['dineq']
        if D.press is not None:
            a,b=physical_rows(D,q);gi=np.r_[gi,a];gj=np.vstack((gj,b))
        active=gi>0
        f=np.r_[eq_scale*q['eq'],penalty*np.maximum(gi,0),.00002*(x-anchor)]
        J=np.vstack((eq_scale*q['deq'],penalty*gj*active[:,None],.00002*np.eye(n)))
        stored.update(x=x.copy(),f=f,J=J);return f,J
    lo=np.full(n,-np.inf);hi=np.full(n,np.inf);lo[:2]=[1.78,.78];hi[:2]=[3.75,5*D.r]
    a=least_squares(lambda x:calc(x)[0],np.clip(p,lo,hi),jac=lambda x:calc(x)[1],bounds=(lo,hi),
                    x_scale='jac',max_nfev=budget,ftol=1e-11,xtol=2e-11,gtol=2e-11)
    return a.x,dict(evaluations=a.nfev,cost=a.cost,optimality=a.optimality,status=int(a.status))
