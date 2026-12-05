"""A true displacing polar family, large original material waist motion and one physical section per bearing."""
import numpy as np
from numpy.polynomial.legendre import leggauss
from scipy.interpolate import make_interp_spline,NdBSpline
from scipy.special import comb
import r939_restore_the_three_ruled_polar_belts_and_fit_their_complete_joining_surfaces_to_local_curvature_and_cross_time_registered_chords as prev
import r938_close_every_earlier_wide_meridian_with_two_ordered_bernstein_fields_of_bounded_planar_curvature as bounded
g=prev.join.g
order=((0,0),(1,0),(0,1),(2,0),(1,1),(0,2))


def smooth(t):return t**3*(10-15*t+6*t*t)


class RuledEnd(prev.donor.straight.Taper):
    def __init__(self,phase,saved,label_factor=1.):
        self.cp=prev.donor.donor(phase);self.width=.004;self.flat=.20
        if saved is None:
            sh=prev.donor.Shell(phase,384,24,self.width)
            q=sh.final.copy();p,v=sh.p0,sh.v
        else:q=saved['Q'];p=float(saved['p0']);v=float(saved['v'])
        self.final=q;self.p0=p;self.v=v;self.uniform=2*np.pi*np.arange(len(q))/len(q)
        ell=q[:,0]/p;m=q[:,1]/p**2;beta=m/ell
        S=prev.donor.straight.Series
        self.base=S(np.column_stack((q[:,2:14],beta,ell)));self.bspec=S(beta)
        beta=phase*np.pi/2;self.phase=label_factor*beta
        cs,sn=np.cos(-beta),np.sin(-beta)
        self.R=np.asarray(((cs,-sn,0.),(sn,cs,0.),(0.,0.,1.)))
        self.shift=.18-.38*smooth(phase)

    def pose(self,W):
        v=W@self.R.T;v[0,...,2]+=self.shift
        return v

    def at(self,d,u):
        phi=u+self.phase
        if d<=0:return self.pose(prev.donor.cap_field(self.cp,np.full_like(phi,d),phi))
        if d<self.width-1e-13:raise ValueError('Use either interface or the complete ruled field')
        return self.pose(self.reading(d-self.width,phi)[0])

    def upper(self,s,u,L):
        sf=s.ravel();uf=u.ravel();out=np.empty((6,len(sf),3))
        for a in np.unique(sf):
            ids=sf==a;out[:,ids]=prev.donor.invert_radial(self.at(self.width+self.flat+L-a,uf[ids]))
        return out.reshape((6,)+s.shape+(3,))

    def sample(self,angles):
        poses=[];normals=[]
        for d in np.r_[np.linspace(-self.cp.S*self.cp.cut,0.,20),self.width+np.linspace(0.,self.flat,19)]:
            if d<=-self.cp.S*self.cp.cut+1e-10:
                X,N=self.cp.samples(np.zeros(1),np.zeros(1));poses.append(self.pose(X)[0]);normals.append(N@self.R.T)
            else:
                w=self.at(d,angles);n=np.cross(w[1],w[2]);n/=np.linalg.norm(n,axis=1)[:,None]
                poses.append(w[0]);normals.append(n)
        return np.concatenate(poses),np.concatenate(normals)


def binom(t,n):
    t=np.asarray(t)[...,None];i=np.arange(n+1)
    return comb(n,i)*t**i*(1-t)**(n-i)


class Section:
    def __init__(self,edge):self.edge=edge;self.cache={}
    def read(self,phi):
        p=g.Jet(phi,0.,1.);e=self.edge
        R=e.logR(p).exp();hz=e.logR_z(p);zz=e.logR_zz(p)
        def three(x):return np.stack((x.a[0],x.a[2],x.a[5]/2))
        return [three(x) for x in (e.z(p),R,R*hz,R*(zz+hz*hz))]+[None]


def hyperbolic(curves,n):
    """All interior Bernstein slopes share one scalar, fixed by the exact horizontal displacement."""
    z,r,p,acc=curves;span=z[1]-z[0];goal=(r[1]-r[0])/span
    h=np.arcsinh(p);v=span*acc/np.sqrt(1+p*p)
    controls=np.zeros((n+1,len(span)));controls[0]=h[0];controls[1]=h[0]+v[0]/n
    controls[-2]=h[1]-v[1]/n;controls[-1]=h[1]
    y,w=leggauss(80);b=binom((1+y)/2,n);w=w/2
    a=b@controls;gate=b[:,2:-2].sum(axis=1)[:,None]
    def f(m):return w@np.sinh(a+gate*m)
    lo=np.full(len(span),-8.);hi=-lo
    for _ in range(5):
        if (f(lo)<goal).all() and (f(hi)>goal).all():break
        lo*=1.5;hi*=1.5
    else:raise ArithmeticError('Unbounded physical slope bracket')
    for _ in range(48):
        mid=(lo+hi)/2;positive=f(mid)>goal;hi=np.where(positive,mid,hi);lo=np.where(positive,lo,mid)
    m=(lo+hi)/2;controls[2:-2]=m
    return controls,dict(basis='hyperbolic',degree=n,closure=float(np.max(abs(f(m)-goal))))


class Whole:
    def __init__(self,lower,upper,L,option,mode):
        self.lower=lower;self.upper=upper;self.L=L;self.options=option
        u=2*np.pi*np.arange(option['input_angles'])/option['input_angles']
        self.ends=[g.Edge(u,lower(0*u,u)),g.Edge(u,upper(0*u+L,u,L))]
        self.coords=prev.join.old.legs.Leg(*self.ends,L,option)
        phi=2*np.pi*np.arange(option['bearings'])/option['bearings']
        P,Q=[Section(e) for e in self.ends];f=[a.read(phi) for a in (P,Q)]
        curves=[np.asarray([a[i][0] for a in f]) for i in range(4)]
        z,r,p,acc=curves;span=z[1]-z[0]
        if span.min()<=0:raise ArithmeticError('Physical polar and shoulder rims cross')
        info=None;C=None;records=[]
        if mode=='bounded':
            for turn in option['turns']:
                n=option['degree']
                obj=bounded.Sections(P,Q,n,turn,.035,.993,.00018,.09,64)
                try:d=obj.data(phi)
                except ValueError as e:
                    records.append(dict(turn=turn,issue=str(e)));continue
                C=d['C'][0];info=dict(basis='bounded',degree=n,closure=d['residual'],planar_budget=d['turn_control'],room=d['room'],transversality=d['transversality'])
                break
        if C is None:C,info=hyperbolic(curves,option['hyperbolic_degree'])
        self.info={**info,'attempted_turns':records,'widths':self.coords.certificate}
        nz=option['z_cells'];v,w=leggauss(12);t=np.linspace(0,1,nz+1)
        nodes=t[:-1,None]+(.5+.5*v[None,:])/nz;h=binom(nodes.ravel(),len(C)-1)@C
        f=np.sinh(h) if info['basis']=='hyperbolic' else h/np.sqrt(1-h*h)
        inc=np.einsum('j,ijk->ik',w/(2*nz),f.reshape(nz,-1,len(phi)))
        path=np.vstack((np.zeros(len(phi)),np.cumsum(inc,axis=0)))
        err=r[1]-r[0]-span*path[-1];self.info['independent_closure']=float(np.max(abs(err)))
        R=r[0]+span*path+smooth(t)[:,None]*err
        bc=([(1,span*p[0]),(2,span**2*acc[0])],[(1,span*p[1]),(2,span**2*acc[1])])
        b=make_interp_spline(t,R,k=5,axis=0,bc_type=bc)
        a=make_interp_spline(np.r_[phi,2*np.pi],np.c_[b.c,b.c[:,:1]].T,k=5,axis=0,bc_type='periodic')
        self.radial=NdBSpline((b.t,a.t),a.c.T,(5,5));self.coefficients=(b.t,a.t,a.c.T)

    def field(self,s,u):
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
        seam=self.options['seam'];Y=W.copy();lo=sf<=2*seam;hi=sf>=L-2*seam
        if lo.any():Y[:,lo]=self.lower(sf[lo],uf[lo])
        if hi.any():Y[:,hi]=self.upper(sf[hi],uf[hi],L)
        W=prev.join.old.legs.maskblend(Y,W,sf,L,seam,2*seam)
        W=prev.join.old.legs.maskblend(W,Y,sf,L,L-2*seam,L-seam)
        return W.reshape((6,)+sh+(3,))
