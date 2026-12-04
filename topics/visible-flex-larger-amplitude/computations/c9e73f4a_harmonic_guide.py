"""Frozen C2 material guide compiled from an actual pole-normalized harmonic solution."""
import hashlib
import json
import numpy as np
from scipy.fft import dct,dst
from scipy import sparse
from scipy.interpolate import CubicSpline,BSpline,PchipInterpolator
from scipy.sparse.linalg import spsolve
from bbc97128_polar_conformal import Polar


def spectrum(data,angle,k):
    n=data.shape[1]-1
    if angle:
        vals=dst(data[:,1:-1],type=1,axis=1)/n
        return np.column_stack((np.zeros(len(data)),vals[:,:k]))
    vals=dct(data,type=1,axis=1)/n;vals[:,[0,-1]]*=.5
    return vals[:,:k+1]


class Guide:
    """Cubic radial splines and finite even/odd Fourier fields, fixed during world fitting."""
    def __init__(self,t,coefficients,edge,mobile):
        self.t=np.asarray(t);self.data=np.asarray(coefficients)
        self.k=2*np.arange(self.data.shape[-1])
        self.edge=edge;self.mobile=mobile
        self.spline=CubicSpline(self.t,self.data,axis=0)
        self.ends=[self.spline(edge,i) for i in range(3)],[self.spline(1.,i) for i in range(3)]

    def save(self,path):
        data=dict(radial_stations=self.t.tolist(),spline_values=self.data.tolist(),
                  angular_modes=len(self.k)-1,core=self.edge,mobile=self.mobile)
        path.write_text(json.dumps(data,separators=(',',':'))+'\n')
        return hashlib.sha256(path.read_bytes()).hexdigest()

    @classmethod
    def read(cls,path,expected):
        payload=path.read_bytes()
        if not expected or hashlib.sha256(payload).hexdigest()!=expected:raise ValueError('wrong frozen harmonic guide')
        d=json.loads(payload)
        return cls(d['radial_stations'],d['spline_values'],d['core'],d['mobile'])

    def fields(self,t,u):
        from c9e73f4a_first_gram import cut
        a=self.spline(t);d=self.spline(t,1)
        for e,side,jets in [(self.edge,1,self.ends[0]),(1.,-1,self.ends[1])]:
            z=t-e
            for field in (0,1):
                orders=(0,1,2) if self.mobile or e==1. else ((0,2) if field==0 else (1,))
                for order in orders:
                    width=(.18,.045,.0035)[order]
                    w,der,_=cut(side*z,0.,width);der*=side
                    coeff=jets[order][field]/(2. if order==2 else 1.)
                    value=z[:,None]**order*coeff
                    slope=0. if order==0 else order*z[:,None]**(order-1)*coeff
                    a[:,field]-=w[:,None]*value
                    d[:,field]-=w[:,None]*slope+der[:,None]*value
        if self.mobile:
            a[t<=self.edge]=0.;d[t<=self.edge]=0.
        else:
            a[t==0,0]=0.;d[t==0,1]=0.
        a[t==1]=0.;d[t==1]=0.
        co=np.cos(self.k[:,None]*u);si=np.sin(self.k[:,None]*u)
        return np.asarray([(a[:,0]@co).ravel(),(d[:,0]@co).ravel(),(-a[:,0]*self.k@si).ravel(),
                           (a[:,1]@si).ravel(),(d[:,1]@si).ravel(),(a[:,1]*self.k@co).ravel()])

    @classmethod
    def build(cls,g,chart,modes,factor,oversample):
        from c9e73f4a_first_gram import Bank
        polar=Polar(g,modes,factor);linear=polar.solve()
        edges=np.unique(np.r_[polar.breaks,chart.edge,chart.V.t,.17,1.])
        edges=edges[np.r_[True,np.diff(edges)>2e-10]]
        t=np.unique(np.r_[edges,*[edges[:-1]+(j+.5)*np.diff(edges)/oversample for j in range(oversample)]])
        t=t[t>=chart.edge-1e-12]
        # Include t=0 even for a fixed physical core, to normalize the harmonic regrading.
        t=np.unique(np.r_[0.,t]);n=max(80,3*modes,2*g.k)
        u=np.linspace(0.,np.pi/2,n+1)
        x=[];vbase=[];qbase=[];phase=[];flux=[];angular=[];omega=[]
        for i in range(0,len(t),4):
            ti=t[i:i+4];bank=Bank(g,chart,ti,u)
            vbase.extend(bank.base[0].reshape(len(ti),-1))
            qbase.extend(bank.base[3].reshape(len(ti),-1))
            xi,_,jt,ju,om=polar.field(ti,u);x.extend(xi);omega.extend(om)
            flux.extend(-ju)
            amps=dct(jt,type=1,axis=1)/n;amps[:,[0,-1]]*=.5
            angular.extend(amps/amps[:,:1])
            k=2*np.arange(1,n+1)
            phase.extend(u+(amps[:,1:]/(amps[:,:1]*k))@np.sin(k[:,None]*u))
        x=np.asarray(x);base=np.asarray(vbase);qbase=np.asarray(qbase);phase=np.asarray(phase)
        mean=lambda z:(z.sum(axis=1)-.5*(z[:,0]+z[:,-1]))/n
        xx,vv=mean(x),mean(base)
        if min(np.diff(xx))<=0 or min(np.diff(vv))<=0:raise ValueError('mean harmonic regrading failed')
        # Regrade genuine harmonic latitude by the mean physical meridian
        # arclength instead of forcing native radial rates into the metric.
        levels=np.unique(np.r_[np.linspace(0,xx[-1],801),xx]);om=np.asarray(omega)
        vals=np.column_stack([PchipInterpolator(x[:,j],np.log(om[:,j]))(levels) for j in range(n+1)])
        radius=np.exp(.25*(vals.max(1)+vals.min(1)))
        arc=CubicSpline(levels,radius).antiderivative();arc0=arc(0.)
        span=arc(xx[-1])-arc0
        from c9e73f4a_first_gram import cut
        vv=np.linspace(-.05,1.05,1001)
        ss=chart.L*vv+(span-chart.L)*(1.-cut(vv,.08,.92)[0])
        regrade=CubicSpline(ss,vv)
        v=regrade(arc(x)-arc0)
        m=min(n-1,max(20,2*modes))
        # Project BOTH conjugate derivatives. A radial derivative of the
        # integrated finite angular flux amplifies its unresolved harmonics.
        ds=spectrum(np.asarray(flux),True,m);angular=np.asarray(angular)
        knots=np.r_[np.zeros(4),edges[(edges>0)&(edges<1)],np.ones(4)]
        basis=BSpline(knots,np.eye(len(knots)-4),3)
        B=sparse.csr_matrix(basis(t));D=sparse.csr_matrix(basis(t,1))
        weights=np.r_[np.diff(t),0.]/2+np.r_[0.,np.diff(t)]/2
        W=sparse.diags(weights)
        BB=(B.T@W@B).tocsc();DD=(D.T@W@D).tocsc()
        theta_coef=np.zeros((len(t),m+1))
        for j in range(1,m+1):
            k=2*j
            rhs=D.T@(weights*ds[:,j])+k*B.T@(weights*angular[:,j])
            theta_coef[:,j]=B@spsolve(DD+k*k*BB,rhs)
        old_theta=spectrum(qbase-u,True,m)
        phase2=u+theta_coef@np.sin(2*np.arange(m+1)[:,None]*u)
        coef=np.stack((spectrum(v-base,False,m),theta_coef-old_theta),axis=1)
        info=dict(harmonic_modes=modes,radial_factor=factor,guide_modes=m,radial_stations=len(t),
                  weak_residual=linear,minimum_regrade_slope=float(regrade(arc(xx)-arc0,1).min()),harmonic_meridian_length=float(span),
                  initial_waist_angular_mismatch=float(abs(phase2[0]-qbase[0]).max()),
                  transverse_versus_angular_integral=float(abs(phase2-phase).max()),
                  initial_rim_angular_mismatch=float(abs(phase[-1]-qbase[-1]).max()),
                  initial_rim_latitude_mismatch=float(abs(v[-1]-base[-1]).max()))
        return cls(t,coef,chart.edge,chart.mobile),info
