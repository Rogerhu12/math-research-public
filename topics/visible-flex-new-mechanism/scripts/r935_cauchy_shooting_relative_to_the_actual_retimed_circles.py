"""March real whole periodic Cauchy circles on the six-fifths fixed metric and weld their visited segment into the measured shell."""
import numpy as np

from r885_complete_named_scientific_operands import aid,sha,raw
from r932_common_closed_phase_flow_and_visible_stationary_caps import rotate
from r935_three_direction_meridional_endpoint_moments_on_the_true_body import BASIS
from r935_long_shoulder_and_shallow_cap_material_for_reach_one_tenth import A,B
from r937_periodic_two_route_cauchy_shooting import deriv,shot


class ShootingMetric:
    def __init__(self,source,nrad):
        self.source=source;self.F=source.base;self.shot_limits=(0.,B);self.required_radius=37/125
        self.nodes=np.unique(np.r_[0.,np.linspace(0.,A,nrad+1),np.linspace(A,B,max(8,nrad//2)+1),
                              self.F.cuts[(self.F.cuts>=0)&(self.F.cuts<=B)],B])
    def at(self,t):
        r,ry,ryy,m,my=(float(v[0]) for v in self.F.radial_data(np.array([t])))
        return 0.,m,r,ry/m,(ryy*m-ry*my)/m**3
    def integrals(self,a,b):
        if a==b:return 0.,0.
        y=np.unique(np.r_[a,self.nodes[(self.nodes>a)&(self.nodes<b)],b])
        q,w=np.polynomial.legendre.leggauss(12);half=np.diff(y)/2;mid=(y[:-1]+y[1:])/2
        t=mid[:,None]+half[:,None]*q
        m=self.F.radial_data(t.ravel())[3].reshape(t.shape)
        return 0.,float(half@(m@w))
    def raw(self,t,p):
        return self.source.orbit(np.full_like(p,t),p,0.)['six']
    def port_jets(self,t,p):
        z=self.raw(t,p);r,ry,ryy,m,my=(float(k[0]) for k in self.F.radial_data(np.array([t])))
        X,Y,P,YY,YP,PP=np.moveaxis(z,1,0)
        return np.stack((X,Y/m,P,(YY-Y*(my/m))/m**2,YP/m,PP),axis=1)
    def frenet_frame(self,t,p,Y):
        raw=self.raw(t,p);Z=Y-raw[:,0]
        # Only the change from the true physical parent circle is differentiated by Fourier collocation.
        P=raw[:,2]+deriv(Z);PP=raw[:,5]+deriv(Z,2);speed=np.linalg.norm(P,axis=1)
        if not np.all(speed>1e-8):raise ValueError('spatial circle lost its full positive speed')
        T=P/speed[:,None];v=PP-(PP*T).sum(axis=1)[:,None]*T;l=np.linalg.norm(v,axis=1)
        if not np.all(l>1e-8):raise ValueError('a signed Frenet frame is undefined')
        N=v/l[:,None];return speed,l/speed**2,T,N,np.cross(T,N)


def path(source,options):
    n,nrad,which,rules=options
    M=ShootingMetric(source,nrad)
    info,data=shot(M,n,which,rules)
    t=np.asarray(data['t']);p=data['alpha'];Y=data['position']
    original=source.orbit(t[:,None],p[None,:],0.)['six']
    m=M.F.radial_data(t)[3];rad=m[:,None,None]*data['unit_radial']
    delta=Y-original[:,:,0];dy=rad-original[:,:,1]
    dyy=np.gradient(dy,t,axis=0,edge_order=2) if len(t)>=3 else np.zeros_like(dy)
    return dict(y=t,angle=p,x=delta,dy=dy,dyy=dyy,info=info,
        guards=data['checks'],true_left_six=data['true_left_six'],true_right_six=data['true_right_six'],
        computed_right_six=data['computed_right_six'])


class CauchySurface:
    def __init__(self,source,options,section,amount):
        self.parent=source;self.base=source.base;self.book=source.book
        self.options=options;self.section=list(section);self.amount=float(amount)
        if not hasattr(source,'_cauchy_visits'):source._cauchy_visits={}
        token=sha(raw(options));visits=source._cauchy_visits
        if token not in visits:
            try:
                visits[token]=self.book.unit('original R937 whole-ring shooting on the retimed true port and radius',
                    [source.tag(),options],lambda:path(source,options))
            except (ArithmeticError,ValueError,np.linalg.LinAlgError) as exc:
                visits[token]=dict(error=repr(exc),option=options)
        self.path=visits[token]
        if 'error' in self.path:raise ValueError(self.path['error'])
        a,b=self.section;t=self.path['y'];last=int(np.searchsorted(t,min(a,t[-1]),side='right')-1)
        if last<2 or t[last]<=0. or b<=t[last] or b>B:
            raise ValueError('insufficient visited segment or no free completion width: '+str(self.path['info']))
        self.knots=np.r_[t[:last+1],b];fields=[]
        for key in ('x','dy','dyy'):
            v=self.path[key][:last+1].copy();v[0]=0.
            fields.append(np.concatenate((v,np.zeros_like(v[:1])),axis=0))
        vals=np.stack(fields,axis=2)
        self.c=np.fft.rfft(vals,axis=1)/vals.shape[1];self.end=float(t[last])
        self.report=dict(shoot=self.path['info'],accepted_profile_end=self.end,completion_end=float(b),
              actual_reconstruction_spacing=np.diff(self.knots).tolist(),angular_count=len(self.path['angle']),
              true_clamped_jets_at_waist_and_completion=True)
    def original(self,*args):return self.parent.original(*args)
    def tag(self):return [self.parent.tag(),'Cauchy shooting increment on actual registered circles and shared quintic bridge',self.options,self.section,self.end,self.amount]
    def added_displacement(self):
        h=max(np.diff(self.knots));bound=np.linalg.norm(self.c[:,:,0],axis=-1)
        bound+=h*np.linalg.norm(self.c[:,:,1],axis=-1)+h**2*np.linalg.norm(self.c[:,:,2],axis=-1)
        return self.parent.added_displacement()+4*abs(self.amount)*float(np.max(np.sum(2*bound,axis=1)))
    def orbit(self,y,p,beta):
        if self.amount==0:return self.parent.orbit(y,p,beta)
        y,p=np.broadcast_arrays(np.asarray(y,float),np.asarray(p,float))
        def read():
            out=self.parent.orbit(y,p,beta)['six'].copy()
            mask=(y>0.)&(y<self.knots[-1])
            if not mask.any():return dict(six=out)
            u=y[mask];ang=p[mask]+beta
            i=np.clip(np.searchsorted(self.knots,u,side='right')-1,0,len(self.c)-2)
            h=self.knots[i+1]-self.knots[i];v=(u-self.knots[i])/h
            P=np.concatenate((self.c[i],self.c[i+1]),axis=2)
            orders=np.array([0,1,2,0,1,2]);k=np.arange(self.c.shape[1])
            E=np.exp(1j*ang[:,None]*k)
            E[:,1:]*=2.
            if self.path['angle'].size%2==0:E[:,-1]*=.5
            rows=[]
            for r,j in ((0,0),(1,0),(0,1),(2,0),(1,1),(0,2)):
                a=np.polynomial.polynomial.polyder(BASIS.T,m=r,axis=0)
                b=np.polynomial.polynomial.polyval(v,a).T*h[:,None]**(orders-r)
                rows.append(np.einsum('nk,nj,nkjc->nc',E*(1j*k)**j,b,P,optimize=True).real)
            out[mask]+=self.amount*rotate(np.stack(rows,axis=1),beta)
            return dict(six=out)
        return self.book.unit('replay complete Cauchy-integrated circles on the true waist, shoulder, and whole end family',
            [self.tag(),aid(y),aid(p),float(beta)],read)

def candidate(source,option,amount):
    return CauchySurface(source,option['shoot'],option['section'],amount)
