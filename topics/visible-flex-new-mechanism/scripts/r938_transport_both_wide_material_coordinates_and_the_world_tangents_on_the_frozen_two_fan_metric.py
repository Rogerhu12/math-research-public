"""Apply an interior two-coordinate material diffeomorphism to the two-ended wide geodesic chart."""
import numpy as np
from scipy.interpolate import BPoly,BSpline
from r938_register_the_wide_world_by_the_two_opposed_normal_fans_and_a_positive_physical_arclength_clock import Registration,AnAngle,Clock,pull
from r938_vary_the_true_cartesian_wide_surface_at_the_two_fan_labels_and_their_frozen_rotational_metric import paired,position_columns
from scipy.interpolate import make_interp_spline

def restore(world,opt,z):
    a=AnAngle.__new__(AnAngle);a.modes=np.arange(z['angular_bernstein'].shape[-1]);a.poly=BPoly(z['angular_bernstein'],z['angular_breaks'])
    c=Clock.__new__(Clock);c.floor=.002;c.c=z['density_coeff'];c.modes=np.arange(c.c.shape[-1]);c.t=z['density_knots']
    n=len(c.t)-6;c.B=BSpline(c.t,np.eye(n),5);c.I=c.B.antiderivative();c.total=c.I(1)-c.I(0)
    c.fixed=np.array([0,1,n-2,n-1]);c.free=np.arange(2,n-2)
    r=Registration.__new__(Registration);r.world=world;r.angle=a;r.clock=c;r.edge=opt['chart_edge'];return r

def scalar_pull(f,x,u):
    return pull(f[:,:,None],x,u)[:,:,0]

class Labels:
    def __init__(self,knots,modes):
        self.knots=np.asarray(knots);self.t=np.r_[[knots[0]]*5,knots,[knots[-1]]*5];n=len(self.t)-6
        self.B=BSpline(self.t,np.eye(n)[:,3:-3],5,extrapolate=False);self.n=n-6;self.m=modes
        self.na=self.n*(modes+1);self.nb=self.n*modes;self.size=self.na+self.nb
    def cols(self,x,u,i,j):
        b=np.nan_to_num(self.B(x,nu=i));w=2*np.arange(self.m+1)
        c=w[:,None]**j*np.cos(w[:,None]*u+np.pi*j/2)
        s=w[1:,None]**j*np.sin(w[1:,None]*u+np.pi*j/2)
        return np.einsum('ni,kn->ikn',b,c).reshape(self.na,-1),np.einsum('ni,kn->ikn',b,s).reshape(self.nb,-1)
    def map(self,p,t,u,L,l):
        tau=(t-l)/L;A=[];V=[];basis=[]
        for i,j in ((0,0),(1,0),(0,1),(2,0),(1,1),(0,2)):
            x,y=self.cols(tau,u,i,j);a=x*L**(1-i);v=y/L**i;basis.append((a,v))
            A.append(p[:self.na]@a);V.append(p[self.na:]@v)
        A=np.stack(A);V=np.stack(V);A[0]+=t;A[1]+=1;V[0]+=u;V[2]+=1
        return A,V,basis
    def bound(self,p):
        # Rowwise trigonometric absolute sums and all derivative B-spline controls.
        w=2*np.arange(self.m+1)
        data=[];n=len(self.t)-6
        for c,m in ((p[:self.na].reshape(self.n,-1),w),(p[self.na:].reshape(self.n,-1),w[1:])):
            v=np.pad(c,((3,3),(0,0)));den=self.t[6:6+n-1]-self.t[1:n]
            d=5*np.diff(v,axis=0)/den[:,None]
            data.append([np.max(np.sum(abs(d),axis=1)),np.max(np.sum(abs(v*m),axis=1))])
        return float(np.linalg.norm(np.array(data),ord=2)),np.array(data).tolist()

class Registered:
    def __init__(self,chart,labels,clock,stations,angles):
        self.chart=chart;self.labels=labels;self.t=np.asarray(stations);self.u=np.asarray(angles)
        self.M=np.exp(make_interp_spline(clock[:,0],np.log(clock[:,1:3]),bc_type='natural')(self.t))
        self.l=chart.world.P.t;self.L=chart.world.Q.t-self.l
    def read(self,world,p,table=None,jac=False,archive=False):
        vals=[];gr=[];fields=[];maps=[];loc=[];minjac=np.inf;err=0
        for t,m in zip(self.t,self.M):
            tt=np.full_like(self.u,t);a,b,bc=self.labels.map(p,tt,self.u,self.L,self.l)
            x,ph,rep=self.chart.map(a[0],b[0]);base=table.field(x[0],ph[0]) if table is not None else paired(world,x[0],ph[0])
            source=pull(base,x,ph);F=pull(source,a,b);D=F[1:3]/np.sqrt(m)[:,None,None]
            G=np.einsum('ani,bni->nab',D,D);v,R=np.linalg.eigh(G)
            vals.append(v-1);loc.append(G[:,0,1])
            det=(x[1]*ph[2]-x[2]*ph[1])*(a[1]*b[2]-a[2]*b[1]);minjac=min(minjac,float(det.min()));err=max(err,rep['maximum_clock_inverse_residual'])
            xx=scalar_pull(x,a,b);uu=scalar_pull(ph,a,b)
            if jac:
                qx,qp=position_columns(world,x[0],ph[0]);d=[]
                for j in (1,2):
                    ds=source[3]*a[j,:,None]+source[4]*b[j,:,None];du=source[4]*a[j,:,None]+source[5]*b[j,:,None]
                    shape=qx*xx[j,:,None]+qp*uu[j,:,None]
                    lab1=bc[0][0][:,:,None]*ds+bc[j][0][:,:,None]*source[1]
                    lab2=bc[0][1][:,:,None]*du+bc[j][1][:,:,None]*source[2]
                    d.append(np.concatenate((shape,lab1,lab2))/np.sqrt(m[j-1]))
                ray=R[:,0,:,None]*D[0,:,None,:]+R[:,1,:,None]*D[1,:,None,:]
                var=R[None,:,0,:,None]*d[0][:,:,None,:]+R[None,:,1,:,None]*d[1][:,:,None,:]
                gr.append(2*np.einsum('nij,knij->nik',ray,var))
            if archive:fields.append(F);maps.append((xx,uu))
        v=np.stack(vals);i,j,_=np.unravel_index(abs(v).argmax(),v.shape)
        if minjac<=0:raise ValueError('The composite material chart changed orientation')
        info=dict(maximum=float(abs(v).max()),rms=float(np.sqrt(np.mean(v*v))),maximum_normalized_shear=float(np.max(abs(np.stack(loc)))),
                  minimum_eigenvalue=float(1+v.min()),maximum_eigenvalue=float(1+v.max()),peak=[float(self.t[i]),float(self.u[j])],
                  chart_jacobian=minjac,inverse_residual=err)
        return info,v,np.stack(gr) if jac else None,(np.stack(fields),np.array(maps)) if archive else None
