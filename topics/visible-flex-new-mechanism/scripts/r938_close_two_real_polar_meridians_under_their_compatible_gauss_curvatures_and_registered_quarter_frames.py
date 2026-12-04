"""Construct two actual positive polar mirror meridians with one source radius and read their coupled quarter frames."""
from math import comb
from fractions import Fraction as Q
import numpy as np
from scipy.optimize import least_squares,minimize
from scipy.spatial.transform import Rotation
import r938_bound_the_free_pole_height_and_the_common_length_by_every_actual_shoulder_endpoint_and_both_signed_turns as gates
paid=gates.paid
d=paid.d
TAU=2*np.pi
def restricted(a,l,r):
    n=len(a)-1
    powers=[sum(a[j]*comb(j,i)*l**(j-i) for j in range(i,n+1))*(r-l)**i for i in range(n+1)]
    return [sum(powers[i]*Q(comb(k,i),comb(n,i)) for i in range(k+1)) for k in range(n+1)]
def exact_profile(F,z,nodes):
    K=[Q.from_float(float(v)) for v in F.coeff(z)]
    K[0]=2*(F.degree+1)*(1+Q.from_float(float(F.v)))-sum(K[1:])
    q=F.degree;v=[sum(K[i]*(comb(q,i)*comb(q-i,j-i)*(-1)**(j-i)) for i in range(j+1)) for j in range(q+1)]
    k=[Q(0)]*(2*q+1);a=[Q(0)]*(2*q+3);a[0]=1
    for j,y in enumerate(v):k[2*j]=y;a[2*j+2]=-y/Q((2*j+2)*(2*j+3))
    R=Q(paid.exact_clock(F,z)['R_fraction']);boxes=[]
    for lo,hi in zip(nodes,nodes[1:]):
        l,r=Q.from_float(float(lo)),Q.from_float(float(hi))
        kk=restricted(k,l,r);aa=restricted(a,l,r)
        if min(aa)<=0:raise ValueError('Radius quotient failed on a meridian interval')
        boxes.append((max(Q(0),min(kk))/(R**2*max(aa)),max(kk)/(R**2*min(aa))))
    return R,K[0]/R**2,boxes
def curve_basis(x,nodes):
    x=np.ravel(x);ix=np.clip(np.searchsorted(nodes,x,side='right')-1,0,len(nodes)-2)
    t=(x-nodes[ix])/(nodes[ix+1]-nodes[ix]);s=t*t*(3-2*t)
    b=np.zeros((len(x),len(nodes)));b[np.arange(len(x)),ix]=1-s;b[np.arange(len(x)),ix+1]=s
    return b
def norm(v):return np.linalg.norm(v,axis=-1)
class Mirrors:
    def __init__(self,F,source,opt,B,order,subdivisions):
        self.F=F;self.source=source;self.H=F.opt['initial_pole_height']+source[-1];self.B=B;self.opt=opt
        self.nodes=np.array(opt['nodes']);self.nn=n=len(self.nodes)
        nr,K0,boxes=exact_profile(F,source,self.nodes);self.exactK0=K0;self.R=float(nr);self.K0=float(K0);self.boxes=boxes
        end=F.true(F.collar,np.array([0.,np.pi/2]))
        self.end=end;N=paid.d.old.frame(end)[:,:,2]
        ell=-d.old.dot(N,end[0,2])/F.pj**2;self.endc=1/ell
        if min(ell)<=0:raise ValueError('The actual registered rim is outside the positive branch')
        er=np.array([[1.,0.,0.],[0.,1.,0.]]);T=-gates.unit(end[1,0])
        self.angles=np.arctan2(-T[:,2],d.old.dot(T,er))%TAU
        self.target=np.stack((self.angles,d.old.dot(end[0,0],er),self.H-end[0,0,:,2]),axis=1)
        maxk=np.array([float(np.nextafter(float(v[1]),np.inf)) for v in boxes])
        nodek=np.maximum(np.r_[maxk[0],maxk],np.r_[maxk,maxk[-1]])
        self.lower=np.full(1+2*(n-3),np.nextafter(1/B,np.inf));up=np.nextafter(B/np.maximum(nodek,1e-14),-np.inf)
        self.upper=np.r_[min(up[:2]),np.tile(up[2:-1],2)]
        self.lower[0]=max(self.lower[0],1/(self.K0*min(up[:2])))*(1+2e-12)
        self.upper[0]=min(self.upper[0],B/self.K0)*(1-2e-12)
        if min(self.endc)<1/B or max(self.endc)>up[-1] or np.any(self.lower>=self.upper):
            raise ValueError('Physical curvature boxes are empty at this particular bound')
        absc=np.linspace(0,1,subdivisions+1);x=np.unique(np.concatenate([l+(r-l)*absc for l,r in zip(self.nodes,self.nodes[1:])]))
        self.x=x;self.P=F.clock(source,x)[1];self.v=F.clock(source,x)[2];self.K=F.clock(source,x)[4];self.K[0]=self.K0;self.K[-1]=0.;self.Cnode=curve_basis(x,self.nodes)
        t,w=np.polynomial.legendre.leggauss(order);t=(1+t)/2;w=w/2;dt=np.diff(x);xx=x[:-1,None]+dt[:,None]*t
        self.w=self.R*dt[:,None]*w;sb=curve_basis(xx,self.nodes).reshape(*xx.shape,n)
        K=F.clock(source,xx.ravel())[4].reshape(xx.shape)
        incr=np.einsum('ij,ij,ijk->ik',self.w,K,sb)
        self.turn=np.vstack((np.zeros(n),np.cumsum(incr,axis=0)))
        loc=x[:-1,None,None]+dt[:,None,None]*t[None,:,None]*t[None,None,:]
        bb=curve_basis(loc,self.nodes).reshape(*loc.shape,n)
        kk=F.clock(source,loc.ravel())[4].reshape(loc.shape)
        tail=np.einsum('k,ijk,ijkd->ijd',w,kk,bb)*self.R*dt[:,None,None]*t[None,:,None]
        self.GLturn=self.turn[:-1,None,:]+tail
        p=self.P[1:];h=(B+self.K[1:]/B)/2
        body=np.column_stack((np.zeros_like(p),p*h,self.v[1:]));nu=norm(body);quarter=np.pi/2
        self.back=Rotation.from_rotvec(-quarter*body).as_matrix()
        cx=np.cross(body,[1.,0.,0.])/np.maximum(nu[:,None],1e-14)
        g1,weights=np.polynomial.legendre.leggauss(20);times=quarter*(1+g1)/2
        def integral(t):
            t=np.atleast_1d(t)[None,:];az=nu[:,None]*t
            return ((t*np.sinc(az/np.pi))[:,:,None]*[1.,0.,0.]+
                (.5*nu[:,None]*t*t*np.sinc(az/(2*np.pi))**2)[:,:,None]*cx[:,None,:])
        ip=integral(times);self.ip_end=integral([quarter])[:,0];self.ip_mean=np.einsum('j,ijk->ik',weights/2,ip)
        self.ip_sigma=np.sqrt(np.einsum('j,ijk,ijk->i',weights/2,ip-self.ip_mean[:,None],ip-self.ip_mean[:,None]))
        if min(self.ip_sigma)<1e-6:raise ValueError('Degenerate reference displacement variance')
    def controls(self,y):
        n=self.nn;cc=np.empty((2,n));J=np.zeros((2,n,len(y)))
        cc[0,:2]=y[0];cc[1,:2]=1/(self.K0*y[0]);J[0,:2,0]=1;J[1,:2,0]=-cc[1,0]/y[0]
        for i in range(2):
            a=1+(n-3)*i;cc[i,2:-1]=y[a:a+n-3];J[i,2:-1,a:a+n-3]=np.eye(n-3)
        cc[:,-1]=self.endc;return cc,J
    def seed(self,polar):
        t=self.nodes[2:-1];c0=np.clip(polar/np.sqrt(self.K0),self.lower[0]+2e-7,self.upper[0]-2e-7)
        z=[c0]
        for i,first in enumerate((c0,1/(self.K0*c0))):
            ang=self.angles[i]
            z.extend((1-t)*first+t*self.endc[i]+.5*np.sin(np.pi*t)*(ang-1))
        return np.clip(z,self.lower+1e-8,self.upper-1e-8)
    def state(self,y):
        cc,j=self.controls(y);theta=self.turn@cc.T;hjac=np.einsum('jn,ind->jid',self.turn,j)
        zz=[];der=[]
        for i in range(2):
            th=self.GLturn@cc[i];co=np.cos(th);si=np.sin(th)
            rg=np.sum(self.w*co,axis=1);dn=np.sum(self.w*si,axis=1)
            qs=np.zeros((len(self.x),2));qs[1:,0]=np.cumsum(rg);qs[1:,1]=np.cumsum(dn)
            deriv=np.zeros((len(self.x),2,len(y)))
            deriv[1:,0]=np.cumsum(np.einsum('ij,ijd->id',-self.w*si,self.GLturn),axis=0)@j[i]
            deriv[1:,1]=np.cumsum(np.einsum('ij,ijd->id',self.w*co,self.GLturn),axis=0)@j[i]
            zz.append(qs);der.append(deriv)
        return cc,theta,hjac,np.stack(zz,axis=1),np.stack(der,axis=1)
    def metrics(self,y):
        cc,th,hj,pos,jp=self.state(y)
        term=np.column_stack((th[-1],pos[-1]))-self.target
        tj=np.concatenate((hj[-1,:,None,:],jp[-1]),axis=1).reshape(6,len(y))
        # Body axes (e,Tin,N); the reference angular velocity is (0,P h,P_rho).
        s=np.sin(th);c=np.cos(th);P=self.P[1:];v=self.v[1:]
        a=(self.B+self.K[1:]/self.B)/2;dwide=(self.B-self.K[1:]/self.B)/2;Qtr=np.pi/2
        zero=np.zeros(len(th));q=pos;dx=np.column_stack((-q[:,0,0],q[:,1,0],q[:,0,1]-q[:,1,1]))[1:]
        dj=np.stack((-jp[:,0,0],jp[:,1,0],jp[:,0,1]-jp[:,1,1]),axis=1)[1:]
        dn=np.column_stack((-s[:,0],s[:,1],c[:,1]-c[:,0]))[1:]
        dnd=np.stack((-c[:,0,None]*hj[:,0],c[:,1,None]*hj[:,1],
            -s[:,1,None]*hj[:,1]+s[:,0,None]*hj[:,0]),axis=1)[1:]
        dt=np.column_stack((c[:,0],-c[:,1],s[:,1]-s[:,0]))[1:]
        dtd=np.stack((-s[:,0,None]*hj[:,0],s[:,1,None]*hj[:,1],
            c[:,1,None]*hj[:,1]-c[:,0,None]*hj[:,0]),axis=1)[1:]
        cols=np.stack((dn-a[:,None]*dx,dt+(v/P)[:,None]*dx),axis=2)
        du=np.stack((dnd-a[:,None,None]*dj,dtd+(v/P)[:,None,None]*dj),axis=2)
        U,S,V=np.linalg.svd(cols,full_matrices=False)
        frame=S[:,0]/(Qtr*P)-dwide
        fder=np.einsum('ij,ijkl,ik->il',U[:,:,0],du,V[:,0,:])/(Qtr*P[:,None])
        el=norm(dx);ch=el/(Qtr*P)-1
        cj=np.einsum('ij,ijk->ik',dx/np.maximum(el[:,None],1e-14),dj)/(Qtr*P[:,None])
        mid=(th[1:,0]+th[1:,1])/2;dif=(th[1:,1]-th[1:,0])/2
        da=(hj[1:,0]+hj[1:,1])/2;db=(hj[1:,1]-hj[1:,0])/2
        ang=np.hypot(P*a,v);factor=np.sin(Qtr*ang/2)/np.maximum(ang,1e-14)
        ry=P*a*factor;rz=v*factor;rw=np.cos(Qtr*ang/2)
        dotq=(np.sin(mid)*ry+np.cos(mid)*rz+np.cos(dif)*rw)/np.sqrt(2.)
        dq=((np.cos(mid)*ry-np.sin(mid)*rz)[:,None]*da-(np.sin(dif)*rw)[:,None]*db)/np.sqrt(2.)
        scale=np.maximum(P*P,.001);spin=(np.cos(Qtr*P*dwide/2)-dotq)/scale
        F0=[];Fg=[]
        for i,(er,et) in enumerate(((np.array([1.,0.,0.]),[0.,1.,0.]),(np.array([0.,1.,0.]),[-1.,0.,0.]))):
            ez=np.array([0.,0.,1.]);normal=s[1:,i,None]*er+c[1:,i,None]*ez
            tangent=-c[1:,i,None]*er+s[1:,i,None]*ez
            F0.append(np.stack((np.broadcast_to(et,normal.shape),tangent,normal),axis=2))
            Fg.append(np.stack((np.zeros_like(normal),normal,-tangent),axis=2))
        last=F0[1]@self.back;A=last-F0[0]
        AA=(Fg[1]@self.back)[:,:,:,None]*hj[1:,1,None,None,:]-Fg[0][:,:,:,None]*hj[1:,0,None,None,:]
        v4=(dx/P[:,None]-np.einsum('ijk,ik->ij',last,self.ip_end)+np.einsum('ijk,ik->ij',A,self.ip_mean))/self.ip_sigma[:,None]
        J4=(dj/P[:,None,None]-np.einsum('ijk,ik->ij',Fg[1]@self.back,self.ip_end)[:,:,None]*hj[1:,1,None,:]+
            np.einsum('ijkd,ik->ijd',AA,self.ip_mean))/self.ip_sigma[:,None,None]
        extended=np.concatenate((A,v4[:,:,None]),axis=2)
        ej=np.concatenate((AA,J4[:,:,None,:]),axis=2)
        U4,S4,V4=np.linalg.svd(extended,full_matrices=False)
        se3=S4[:,0]/(Qtr*P)-dwide
        dse=np.einsum('ij,ijkl,ik->il',U4[:,:,0],ej,V4[:,0,:])/(Qtr*P[:,None])
        return term.ravel(),tj,np.stack((ch,frame,spin,se3)),np.stack((cj,fder,-dq/scale[:,None],dse)),dict(theta=th,position=q,
            n=(self.Cnode@cc.T)*self.K[:,None],ell=1/(self.Cnode@cc.T),C=cc)
    def report(self,y):
        e,_,h,_,a=self.metrics(y);pk=np.argmax(h,axis=1)
        rr=a['position'][:,:,0];z=self.H-a['position'][:,:,1];ss=np.sin(a['theta']);co=np.cos(a['theta'])
        support=rr*ss+(z-self.F.O[2])*co
        return dict(endpoint_errors=e.tolist(),maximum_endpoint_error=float(max(abs(e))),
            quarter_hard_max=np.max(h,axis=1).tolist(),quarter_peak_radii=self.x[1:][pk].tolist(),
            polar_curvatures=a['n'][0].tolist(),profile_maximum=float(max(a['n'].max(),a['ell'].max())),
            minimum_axis_support=float(support.min()),full_radius=float(max(np.hypot(rr,z).ravel())))
    def waves(self,y):
        _,_,_,_,a=self.metrics(y);rr=a['position'][:,:,0];zz=self.H-a['position'][:,:,1]-self.F.O[2]
        ss=np.sin(a['theta']);co=np.cos(a['theta']);su=rr*ss+zz*co
        f=(rr**2+zz**2)/2;fr=rr*co-zz*ss;frr=1-su*a['n']
        fuu=self.P[:,None]**2*(1-su*a['ell'])-self.P[:,None]*self.v[:,None]*fr
        return dict(x=self.x,radius=self.P,rho=self.R*self.x,theta=a['theta'],axes=a['position'],normal_curvature=a['n'],
            latitude_curvature=a['ell'],f=f,f_rho=fr,f_rhorho=frr,f_uu=fuu)
    def certificate(self,y):
        c,_=self.controls(y);B=Q.from_float(self.B);cc=[[Q.from_float(float(v)) for v in row] for row in c]
        cc[1][0]=cc[1][1]=1/(self.exactK0*cc[0][0]);margin=[]
        for row in cc:
            for i,(klo,khi) in enumerate(self.boxes):
                margin.extend((B*min(row[i:i+2])-1,B-khi*max(row[i:i+2])))
        if min(margin)<0:raise ValueError('The true rational shape control escaped its physical bound')
        return dict(exact_polar_product=True,all_meridian_curvatures_nonnegative=True,
            all_latitude_curvatures_positive=True,whole_shape_margin=float(min(margin)),intervals=len(self.boxes),
            right_trace_convention='Reciprocals of the two recovered finite native circumferential curvatures.')

def solve(M,polar,maxeval):
    seed=M.seed(polar);active={}
    def calc(y):
        if 'y' not in active or not np.array_equal(y,active['y']):
            _,theta,hj,pos,jp=M.state(y)
            term=(np.column_stack((theta[-1],pos[-1]))-M.target).ravel()
            jac=np.concatenate((hj[-1,:,None,:],jp[-1]),axis=1).reshape(6,len(y))
            active.update(y=y.copy(),r=(term,jac))
        return active['r']
    result=least_squares(lambda y:calc(y)[0],seed,jac=lambda y:calc(y)[1],bounds=(M.lower,M.upper),
        method='trf',ftol=5e-14,xtol=5e-14,gtol=5e-14,max_nfev=maxeval)
    return result.x,dict(nfev=int(result.nfev),message=str(result.message),report=M.report(result.x))
def improve(M,y,maxiter):
    z0=M.metrics(y);start=np.r_[y,max(0.,np.max(z0[2]))+.001];active={}
    def data(q):
        if 'y' not in active or not np.array_equal(q[:-1],active['y']):
            active.update(y=q[:-1].copy(),r=M.metrics(q[:-1]))
        return active['r']
    def eq(q):return data(q)[0]
    def ej(q):return np.column_stack((data(q)[1],np.zeros(6)))
    def iq(q):return (q[-1]-data(q)[2]).ravel()
    def ij(q):
        j=data(q)[3].reshape(-1,len(y));return np.column_stack((-j,np.ones(len(j))))
    result=minimize(lambda q:q[-1]+1e-7*np.sum((q[:-1]-y)**2),start,
        jac=lambda q:np.r_[2e-7*(q[:-1]-y),1.],bounds=list(zip(M.lower,M.upper))+[(0,None)],
        constraints=[dict(type='eq',fun=eq,jac=ej),dict(type='ineq',fun=iq,jac=ij)],
        method='SLSQP',options={'maxiter':maxiter,'ftol':2e-11})
    return result.x[:-1],dict(success=bool(result.success),message=str(result.message),iterations=int(result.nit),
        reported_epigraph=float(result.x[-1]),read=M.report(result.x[:-1]))
