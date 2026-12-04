"""Attach signed meridians to the entire nonround polar disk using a shared simple Gaussian-curvature zero."""
import numpy as np
from scipy.interpolate import BSpline, PPoly
from scipy.optimize import least_squares
from scipy.special import ellipeinc
from r938_change_two_actual_signed_turn_rates_and_the_complete_polar_metric_in_one_physical_arclength import CommonArc
from r938_construct_both_signed_mirror_meridians_and_their_common_signed_gauss_radius_for_the_larger_marked_waist import gauss,quarter


class PolarCap:
    def __init__(self,S,h,alpha):
        if not (0<alpha<=.72 and S==.94 and h==.47):raise ValueError('Outside the proved physical disk')
        self.S=S;self.h=h;self.alpha=alpha;self.P=S*np.sin(alpha);self.v=np.cos(alpha);self.K=1/S**2
        b=np.sqrt(1-(h*np.sin(alpha))**2)
        self.radius=np.array([S*ellipeinc(alpha,h*h),S*h*np.sin(alpha/h)])
        self.drop=S*h*(1-np.cos([alpha,alpha/h]))
        self.th=np.array([np.arcsin(h*np.sin(alpha)),alpha/h])
        self.n=np.array([h*np.cos(alpha)/(S*b),1/(S*h)])

    def points(self,beta,u,H):
        b,u=np.broadcast_arrays(beta,u);s=np.sin(b);c=np.cos(b);ye=s*np.cos(u)
        eta=np.arcsin(ye);co=np.sqrt(1-ye*ye);phi=np.arctan2(s*np.sin(u),c)/self.h
        d=np.sqrt(1-(self.h*ye)**2);sn=np.sin(phi);cs=np.cos(phi)
        X=np.stack((self.S*ellipeinc(eta,self.h**2),self.S*self.h*co*sn,H-self.S*self.h+self.S*self.h*co*cs),axis=-1)
        N=np.stack((self.h*ye,d*sn,d*cs),axis=-1)
        return X,N


class AnnularArc(CommonArc):
    def __init__(self,ends,angles,nhard,Pj,vj,Kj,r,nc,nw,stations,order,cap,switch):
        self.cap=cap;self.switch=switch
        super().__init__(ends,angles,nhard,Pj,vj,Kj,r,nc,nw,np.unique(np.r_[stations,switch]),order)
        self.V=2+2*(nc-3)+(nw-2);self.eye=np.eye(self.V);self.wstart=2+2*(nc-3)
        t=np.r_[np.zeros(3),np.linspace(0,1,nc-2),np.ones(3)]
        self.factor=1-self.u/switch;self.fend=1-1/switch
        self.tau=np.linspace(0,1,nc-2)
        eye=np.eye(nc);Z=[]
        for j in range(nc):
            pp=PPoly.from_spline((t,eye[j],3))
            z=np.zeros((5,pp.c.shape[1]));z[:-1]-=pp.c/switch
            z[1:]+=pp.c*(1-pp.x[:-1]/switch)
            Z.append(PPoly(z,pp.x).antiderivative())
        mats=np.column_stack([f(self.u)-f(0.) for f in Z])
        mass=np.array([f(1.)-f(0.) for f in Z]);pivot=np.argmax(abs(mass[1:-1]))+1
        self.free=np.array([j for j in range(1,nc-1) if j!=pivot])
        self.tail=t[4:]>=switch
        self.coeff0=np.zeros((2,nc));self.Dcoeff=np.zeros((2,nc,self.V))
        for i in range(2):
            A=self.Dcoeff[i];J=2+i*(nc-3)+np.arange(nc-3)
            A[self.free,J]=1;A[0,0]=cap.n[i];A[-1,0]=nhard[i]/self.fend
            self.coeff0[i,pivot]=(angles[i]-cap.th[i])/mass[pivot]
            A[pivot]=-mass@A/mass[pivot]
        self.rates0=self.Tb@self.coeff0.T;self.ratesD=np.einsum('ij,ajv->iav',self.Tb,self.Dcoeff)
        self.angles0=cap.th+mats@self.coeff0.T;self.anglesD=np.einsum('ij,ajv->iav',mats,self.Dcoeff)
        self.wEnds=np.array([cap.P*cap.K/np.prod(cap.n),Pj*Kj*self.fend/np.prod(nhard)])
        self.WD=np.zeros((nw,self.V));self.WD[1:-1,self.wstart:]=np.eye(nw-2)
        self.rate_rows=[]
        sp=BSpline(t,np.eye(nc),3)
        for l,h in zip(self.tau[:-1],self.tau[1:]):
            a,b=sp(l),sp(h);sl=sp(l,1);sr=sp(h,1)
            from math import comb
            bez=np.stack((a,a+(h-l)*sl/3,b-(h-l)*sr/3,b))
            fac=np.array([1-l/switch,1-h/switch])
            mat=np.stack([sum(comb(3,j)*bez[j]*fac[k-j] for j in range(max(0,k-1),min(3,k)+1))/comb(4,k) for k in range(5)])
            self.rate_rows.extend(mat)
        self.rate_rows=np.asarray(self.rate_rows)

    def seed(self,L,H,bends,phase):
        p=np.zeros(self.V);p[:2]=[L,H];X=self.x
        for i in range(2):
            J=2+i*(self.nc-3)+np.arange(self.nc-3)
            theta=self.cap.th[i]+(self.angles[i]-self.cap.th[i])*X+bends[i]*(4*X*(1-X))**2
            a=self.angles0[self.nq:,i]+self.anglesD[self.nq:,i]@p
            p[J]=np.linalg.lstsq(self.anglesD[self.nq:,i][:,J],theta-a,rcond=1e-8)[0]
        x=np.linspace(0,1,self.nw)[1:-1]
        p[self.wstart:]=(1-x)*self.wEnds[0]/L+x*self.wEnds[1]/L+phase*np.sin(np.pi*x)
        return p

    def evaluate(self,p):
        L,H=p[:2];eL,eH=self.eye[:2];cap=self.cap
        coef=self.coeff0+np.einsum('ikv,v->ik',self.Dcoeff,p)
        wcoef=self.WD@p;wcoef[[0,-1]]=self.wEnds/L;wcD=self.WD.copy();wcD[[0,-1],0]=-self.wEnds/L**2
        wt=self.Wb@wcoef;dw=self.Wb@wcD
        V=self.rates0+np.einsum('iav,v->ia',self.ratesD,p);dV=self.ratesD
        angles=self.angles0+np.einsum('iav,v->ia',self.anglesD,p);da=self.anglesD
        c=np.cos(angles);s=np.sin(angles);Ic=self.integral(c);Is=self.integral(s)
        xrad=cap.radius+L*Ic;drop=cap.drop+L*Is
        dx=Ic[:,:,None]*eL-L*self.integral(s[:,:,None]*da)
        dd=Is[:,:,None]*eL+L*self.integral(c[:,:,None]*da)
        prod=self.factor*np.prod(V,axis=1);dp=self.factor[:,None]*(V[:,0,None]*dV[:,1]+V[:,1,None]*dV[:,0])
        dens=wt*prod;der=dw*prod[:,None]+wt[:,None]*dp
        M=self.integral(dens);dm=self.integral(der);Mo=self.integral(dens*self.u);dmo=self.integral(der*self.u[:,None])
        x=self.x;A=x*(cap.v-M)+Mo;P=cap.P+L*A;v=cap.v-M
        dP=A[:,None]*eL+L*(dmo-x[:,None]*dm);dv=-dm
        j=slice(self.nq,None);wt=wt[j];dw=dw[j];V=V[j];dV=dV[j];fac=self.factor[j]
        n=fac[:,None]*V/L;dn=(fac[:,None,None]*dV-n[:,:,None]*eL)/L
        T=wt[:,None]*V[:,::-1];dT=dw[:,None,:]*V[:,::-1,None]+wt[:,None,None]*dV[:,::-1]
        z=H-drop;dzaxis=eH-dd;angles=angles[j];da=da[j]
        eq=np.r_[xrad[-1]-self.ends[:,0],z[-1]-self.ends[:,1],P[-1]-self.Pj,v[-1]+self.vj]
        deq=np.vstack((dx[-1],dzaxis[-1],dP[-1],dv[-1]));gi=[];gj=[]
        def group(a,b):
            gi.append(np.atleast_1d(a).ravel());gj.append(np.asarray(b).reshape(-1,self.V))
        # Bernstein bounds for the complete signed physical curvature n=f*V/L.
        raw=self.rate_rows@coef.T;draw=np.einsum('ij,ajv->iav',self.rate_rows,self.Dcoeff)
        for sg in (-1,1):
            group(sg*self.r*raw-L,sg*self.r*draw-eL)
            group(sg*self.r*T-P[:,None],sg*self.r*dT-dP[:,None,:])
        # On f<0, nonnegative V controls on the active supports fix the sign of both meridians.
        # On f>0, nonnegative omega makes opposite signs of the two V yield negative Gaussian curvature.
        group(-coef[:,self.tail],-self.Dcoeff[:,self.tail]);group(-wcoef,-wcD)
        group(.04-P,-dP);group(-xrad,-dx);group(-z,-dzaxis)
        rad=np.hypot(xrad,z)
        group(rad-5*self.r,(xrad[:,:,None]*dx+z[:,:,None]*dzaxis)/np.maximum(rad[:,:,None],1e-8))
        d=np.column_stack((-xrad[:,0],xrad[:,1],z[:,1]-z[:,0]))
        jac=np.stack((-dx[:,0],dx[:,1],dzaxis[:,1]-dzaxis[:,0]),axis=1);chord=np.linalg.norm(d,axis=1)
        group(chord-np.pi/2*P,np.einsum('ij,ijv->iv',d,jac)/chord[:,None]-np.pi/2*dP)
        # The two-column and lifted-rotation quarter budgets are part of each coupled shape step.
        # The separate four-column read uses actual positions, frames, and the full second moment.
        safe=np.maximum(P,.04);B=1/self.r;Q=np.pi/2
        K=n[:,0]*T[:,0]/safe
        dK=(dn[:,0]*T[:,0,None]+n[:,0,None]*dT[:,0]-K[:,None]*dP*(P>.04)[:,None])/safe[:,None]
        pos=K>0;sig=np.sign(n[:,0])
        center=np.where(pos,sig*(B+K/B)/2,0);dc=np.where(pos[:,None],sig[:,None]*dK/(2*B),0.)
        room=np.where(pos,(B-K/B)/2,B);dr=np.where(pos[:,None],-dK/(2*B),0.)
        si=np.sin(angles);cs=np.cos(angles)
        dN=np.column_stack((-si[:,0],si[:,1],cs[:,1]-cs[:,0]))
        NN=np.stack((-cs[:,0,None]*da[:,0],cs[:,1,None]*da[:,1],-si[:,1,None]*da[:,1]+si[:,0,None]*da[:,0]),axis=1)
        dTq=np.column_stack((cs[:,0],-cs[:,1],si[:,1]-si[:,0]))
        TT=np.stack((-si[:,0,None]*da[:,0],si[:,1,None]*da[:,1],cs[:,1,None]*da[:,1]-cs[:,0,None]*da[:,0]),axis=1)
        frac=v/safe;df=(dv-frac[:,None]*dP*(P>.04)[:,None])/safe[:,None]
        cols=np.stack((dN-center[:,None]*d,dTq+frac[:,None]*d),axis=2)
        colJ=np.stack((NN-d[:,:,None]*dc[:,None]-center[:,None,None]*jac,
                      TT+d[:,:,None]*df[:,None]+frac[:,None,None]*jac),axis=2)
        U,sv,Vh=np.linalg.svd(cols,full_matrices=False);ds=np.einsum('ij,ijkv,ik->iv',U[:,:,0],colJ,Vh[:,0])
        group(self.r*(sv[:,0]-Q*P*room),self.r*(ds-Q*(dP*room[:,None]+P[:,None]*dr)))
        ta=P*center;dt=center[:,None]*dP+P[:,None]*dc
        nu=np.hypot(ta,v);du=(ta[:,None]*dt+v[:,None]*dv)/np.maximum(nu,1e-10)[:,None]
        mid=angles.mean(axis=1);dif=(angles[:,1]-angles[:,0])/2
        dm=da.mean(axis=1);ddif=(da[:,1]-da[:,0])/2;k=Q/2
        pref=k*np.sinc(k*nu/np.pi);safe_n=np.maximum(nu,1e-5)
        gp=np.where(nu>1e-5,(k*safe_n*np.cos(k*safe_n)-np.sin(k*safe_n))/safe_n**2,-k**3*nu/3)
        scalar=np.sin(mid)*ta+np.cos(mid)*v
        dscalar=np.sin(mid)[:,None]*dt+np.cos(mid)[:,None]*dv+(np.cos(mid)*ta-np.sin(mid)*v)[:,None]*dm
        lift=(pref*scalar+np.cos(dif)*np.cos(k*nu))/np.sqrt(2)
        dlift=(pref[:,None]*dscalar+(gp*scalar-k*np.cos(dif)*np.sin(k*nu))[:,None]*du
               -(np.sin(dif)*np.cos(k*nu))[:,None]*ddif)/np.sqrt(2)
        alpha=np.minimum(k*P*room,np.pi)
        dalpha=k*(room[:,None]*dP+P[:,None]*dr)*(k*P*room<np.pi)[:,None]
        group(np.cos(alpha)-lift,-np.sin(alpha)[:,None]*dalpha-dlift)
        return dict(P=P,v=v,dP=dP,dv=dv,n=n,dn=dn,angles=angles,angleD=da,w=wt,wcoef=wcoef,
                turncoef=coef,ellnum=T,ellnumD=dT,xrad=xrad,xradD=dx,z=z,zD=dzaxis,drop=drop,
                eq=eq,deq=deq,ineq=np.concatenate(gi),dineq=np.vstack(gj),cuts=tuple(map(len,gi)))

    def physical(self,p):
        q=self.evaluate(p);P=q['P'];n=q['n'];ell=q['ellnum']/P[:,None];K=n[:,0]*ell[:,0]
        return dict(x=self.x,rho=self.cap.S*self.cap.alpha+p[0]*self.x,P=P,v=q['v'],K=K,ell=ell,n=n,
            theta=q['angles'],pos=np.stack((q['xrad'],q['drop']),axis=2),turn_controls=q['turncoef'],
            omega_controls=q['wcoef'],endpoint_residual=q['eq'],lengths=[p[0],p[0]],switch=self.switch)


def all_quarters(A,r):
    import r938_construct_both_signed_mirror_meridians_and_their_common_signed_gauss_radius_for_the_larger_marked_waist as base
    return base.quarter({k:np.r_[v[:1],v] for k,v in A.items() if k in ('theta','P','v','pos','K','n')},r)

def fit(D,p,eqweight,iw,nfev):
    from r938_change_two_actual_signed_turn_rates_and_the_complete_polar_metric_in_one_physical_arclength import physical_rows
    anchor=p.copy();stored={}
    def calc(v):
        if 'x' in stored and np.array_equal(v,stored['x']):return stored['f'],stored['J']
        a=D.evaluate(v);g=a['ineq'];G=a['dineq']
        if D.press is not None:
            h,j=physical_rows(D,a);g=np.r_[g,h];G=np.vstack((G,j))
        f=np.r_[eqweight*a['eq'],iw*np.maximum(g,0),.000012*(v-anchor)]
        J=np.vstack((eqweight*a['deq'],iw*G*(g>0)[:,None],.000012*D.eye))
        stored.update(x=v.copy(),f=f,J=J);return f,J
    lo=np.full(D.V,-np.inf);hi=np.full(D.V,np.inf);lo[:2]=[.82,1.43];hi[:2]=[3.15,1.50]
    for i in range(2):
        J=2+i*(D.nc-3)+np.arange(D.nc-3);lo[J[D.tail[D.free]]]=0.
    lo[D.wstart:]=0.
    f=least_squares(lambda v:calc(v)[0],np.clip(p,lo,hi),jac=lambda v:calc(v)[1],bounds=(lo,hi),
                    max_nfev=nfev,x_scale='jac',ftol=2e-11,xtol=2e-11,gtol=2e-11)
    return f.x,dict(steps=int(f.nfev),cost=float(f.cost),optimality=float(f.optimality),status=int(f.status))
