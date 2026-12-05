"""Two-port spatial closure by bounded planar normal velocity, with an exact transported Cartesian rim correction."""
import numpy as np
from numpy.polynomial.legendre import leggauss
from scipy.interpolate import make_interp_spline,NdBSpline
import r939_join_the_quarter_shifted_wide_waists_to_counterrotated_nonround_ruled_caps_by_closed_physical_turns_at_each_world_bearing as old
from r939_join_the_quarter_shifted_wide_waists_to_counterrotated_nonround_ruled_caps_by_closed_physical_turns_at_each_world_bearing import g,binom,smooth,order


def bounded_velocity(z,R,p,acc,phi,degree,extra,harmonics):
    n=degree;D=z[1]-z[0];target=(R[1]-R[0])/D
    v=p/np.sqrt(1+p*p);K=acc/(1+p*p)**1.5
    a=v[0]+D*K[0]/n;b=v[1]-D*K[1]/n
    limit=max(.997,float(np.max(abs(np.stack((v[0],v[1],a,b)))))+.00001)
    if limit>=1:raise ValueError('End curvature violates the open normal velocity bound')
    quad,w=leggauss(80);weights=w/2;basis=binom((quad+1)/2,n);i=np.arange(2,n-1)[:,None]
    end_line=a+(b-a)*(i-1)/(n-2)
    def curves(B):
        rate=(B-.006)*D/n
        left=(i-1)*rate;right=(n-1-i)*rate
        temp=.00025
        ll=temp*np.logaddexp(-limit/temp,np.logaddexp((a-left)/temp,(b-right)/temp))
        uu=-temp*np.logaddexp(-limit/temp,np.logaddexp(-(a+left)/temp,-(b+right)/temp))
        L=np.vstack((v[0],a,.975*ll+.025*end_line,b,v[1]))
        U=np.vstack((v[0],a,.975*uu+.025*end_line,b,v[1]))
        return L,U
    def tan(q):return q/np.sqrt(np.maximum(1-q*q,1e-22))
    def valid(B):
        lo,hi=curves(B)
        alo=weights@tan(basis@lo);ahi=weights@tan(basis@hi)
        change=np.maximum(abs(np.diff(lo,axis=0)).max(axis=0),abs(np.diff(hi,axis=0)).max(axis=0))*n/D
        return ((hi-lo)[2:-2].min(axis=0)>0)&(target>alo+.001)&(target<ahi-.001)&(change<=B+1e-10)
    lo=np.maximum(np.max(abs(K),axis=0),abs(a-b)*n/(D*(n-2)))
    hi=np.maximum(2.,lo+.1)
    for _ in range(18):
        use=~valid(hi)
        if not use.any():break
        hi=np.where(use,hi*1.35+.25,hi)
    else:raise ValueError('No strict planar turn envelope closes all measured bearings')
    for _ in range(28):
        mid=(lo+hi)/2;sat=valid(mid);hi=np.where(sat,mid,hi);lo=np.where(sat,lo,mid)
    req=hi
    # The low angular envelope is raised by the full measured deficit before regenerating the controls.
    coef=np.fft.rfft(req)/len(req);m=min(harmonics,len(coef)-2)
    B=coef[0].real+2*np.real(np.exp(1j*phi[:,None]*np.arange(1,m+1))@coef[1:m+1])
    B+=np.max(req-B)+extra
    if not valid(B).all():raise ValueError('Reconstructed smooth angular turn budget has insufficient slack')
    l,h=curves(B);base=basis@l;gap=basis@(h-l)
    lo=np.zeros_like(phi);hi=np.ones_like(phi)
    for _ in range(50):
        mid=(lo+hi)/2;large=weights@tan(base+mid*gap)>target
        hi=np.where(large,mid,hi);lo=np.where(large,lo,mid)
    C=l+(h-l)*((lo+hi)/2)
    return C,dict(required_span=[float(req.min()),float(req.max())],allowed_span=[float(B.min()),float(B.max())],
        rate=float(np.max(abs(np.diff(C,axis=0))*n/D)),maximum_velocity=float(np.max(abs(C))),
        weighted_residual=float(np.max(abs(weights@tan(basis@C)-target))))


def retract(d,lock,span):
    x=np.clip((d-lock)/span,0,1);v=lock+span*(x-2.5*x**4+3*x**5-x**6)
    v=np.where(d<=lock,d,v);slope=1-smooth(x)
    return v,slope,-30*x*x*(1-x)**2/span


def multiply(q,v):
    return np.stack([(g.Jet.array(v[...,i])*q).a for i in range(3)],axis=-1)


class Whole:
    def __init__(self,lower,upper,L,opts,saved=None):
        self.lower=lower;self.upper=upper;self.L=L;self.o=opts
        u=2*np.pi*np.arange(opts['hard_angles'])/opts['hard_angles']
        self.ends=[g.Edge(u,lower(0*u,u)),g.Edge(u,upper(0*u+L,u,L))]
        self.coords=old.prev.join.old.legs.Leg(*self.ends,L,opts)
        if saved is not None:
            self.coefficients=(saved['z_knots'],saved['angle_knots'],saved['C'])
            self.radial=NdBSpline(self.coefficients[:2],self.coefficients[2],(5,5))
            self.info={'source':'archived position spline'};return
        phi=2*np.pi*np.arange(opts['bearings'])/opts['bearings']
        curves=[old.Section(e).read(phi) for e in self.ends]
        z,R,p,acc=[np.asarray([r[k][0] for r in curves]) for k in range(4)]
        C,self.info=bounded_velocity(z,R,p,acc,phi,opts['turn_degree'],opts['turn_extra'],opts['angular_budget_degree'])
        D=z[1]-z[0];nz=opts['z_cells'];v,w=leggauss(14);x=np.linspace(0,1,nz+1)
        q=binom((x[:-1,None]+(1+v[None,:])/(2*nz)).ravel(),len(C)-1)@C
        f=q/np.sqrt(1-q*q)
        inc=np.einsum('q,iqj->ij',w/(2*nz),f.reshape(nz,-1,len(phi)))
        path=np.vstack((np.zeros(len(phi)),np.cumsum(inc,axis=0)));res=R[1]-R[0]-D*path[-1]
        pred=R[0]+D*path+smooth(x)[:,None]*res
        bc=([(1,D*p[0]),(2,D**2*acc[0])],[(1,D*p[1]),(2,D**2*acc[1])])
        b=make_interp_spline(x,pred,k=5,axis=0,bc_type=bc)
        a=make_interp_spline(np.r_[phi,2*np.pi],np.vstack((b.c.T,b.c[:,0])),k=5,axis=0,bc_type='periodic')
        self.coefficients=(b.t,a.t,a.c.T);self.radial=NdBSpline(self.coefficients[:2],self.coefficients[2],(5,5))
        self.info['independent_closure']=float(np.max(abs(res)))

    def raw(self,s,u):
        L=self.L;sh=s.shape;sf=s.ravel();uf=u.ravel()
        x=g.Jet(sf/L,1/L,0.);a=g.Jet(uf,0.,1.);t,p,_=self.coords.material_chart(x,a)
        sites=np.column_stack((t.a[0],p.a[0]%(2*np.pi)))
        if t.a[0].min() < -1e-8 or t.a[0].max()>1+1e-8:raise ArithmeticError('Escaped material radial clock')
        v,vt,va,vtt,vta,vaa=[self.radial(sites,nu=d) for d in order]
        if v.min()<.1:raise ArithmeticError('A physical horizontal section reached the axis')
        T,U=t.a,p.a
        def second(i,j,k):
            return vt*T[k]+va*U[k]+vtt*T[i]*T[j]+vta*(T[i]*U[j]+U[i]*T[j])+vaa*U[i]*U[j]
        R=g.Jet(v,vt*T[1]+va*U[1],vt*T[2]+va*U[2],second(1,1,3),second(1,2,4),second(2,2,5))
        z=(1-t)*self.ends[0].z(p)+t*self.ends[1].z(p)
        W=np.stack(((R*p.cos()).a,(R*p.sin()).a,z.a),axis=-1)
        return W.reshape((6,)+sh+(3,))

    def field(self,s,u):
        # Both differences below are evaluated at the same physical point of the material chart.
        W=self.raw(s,u);L=self.L;lock=self.o['lock'];span=self.o['retraction_span'];end=self.o['extension_width']
        for top in (False,True):
            d=L-s if top else s;hit=d<end
            if not hit.any():continue
            h=d[hit];a=u[hit];v,f,ff=retract(h,lock,span)
            sv=L-v if top else v;sf=s[hit]
            truth=self.upper(sv,a,L) if top else self.lower(sv,a)
            diff=truth-self.raw(sv,a)
            # For s'=L-v(L-s), ds'/ds=f and d2s'/ds2=-v''.
            b=diff.copy();b[1]*=f[:,None];b[4]*=f[:,None]
            b[3]=diff[3]*f[:,None]**2+diff[1]*((-ff if top else ff)[:,None])
            plateau=lock+span;x=np.clip((h-plateau)/(end-plateau),0.,1.)
            ds=(-1 if top else 1)/(end-plateau)
            wt=g.Jet(1-smooth(x),-30*x*x*(1-x)**2*ds,0.,-60*x*(1-x)*(1-2*x)*ds**2)
            W[:,hit]+=multiply(wt,b)
            keep=h<=lock
            if keep.any():
                selected=np.flatnonzero(hit)[keep];W[:,selected]=truth[:,keep]
        return W
