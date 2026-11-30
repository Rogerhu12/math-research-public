"""Finite full-ring arclength projection using the actual Cartesian two-jets, on the same R=.90 material."""
import numpy as np
from scipy.interpolate import BPoly
from numpy.polynomial.legendre import leggauss
from r885_complete_named_scientific_operands import aid,raw,sha
from r933_two_positive_area_inverses_and_physical_pullback import periodic_inverse
from r935_arclength_on_the_pointwise_short_raw_reference import pull
from r935_actual_broad_shoulder_and_shared_closed_material import A,B,WAIST,Z0,step1,Seed
from r935_closed_latitude_curvature_and_all_cartesian_columns import material_rate
from r935_whole_core_sparse_cartesian_spline_differential import Basis


def target(F,y):
    r=F.reference(y)['material_radius'];dy=material_rate(F,y);ddy=np.empty_like(y)
    left=y<=A;mid=(y>A)&(y<B);end=y>=B
    z=F.height(y[left]);t=(z-Z0)/F.dz;ty=F.height(y[left],1)/F.dz;tyy=F.height(y[left],2)/F.dz
    ddy[left]=(F.r1-WAIST)*(60*t*(1-t)*(1-2*t)*ty**2+step1(t)*tyy)
    ddy[mid]=F.turn((B-y[mid])/(B-A),2)[:,0]/(B-A)**2
    ddy[end]=F.flat(y[end])[2]
    return r,dy,ddy


def quotient(x,xy,xyy,m,my,myy):
    u=x/m;du=(xy-u*my)/m
    return u,du,(xyy-u*myy-2*du*my)/m


def make_tables(S,knots,panels,gauss,modes,exact_flat=False):
    if 2*modes>=panels or modes<1:raise ValueError('aliasing of the finite angular chart')
    q,w=leggauss(gauss);ph=2*np.pi*np.arange(panels)/panels;h=2*np.pi/panels
    pp=ph[:,None]+h*(1+q[None,:])/2;weight=h*w/2
    radial,rd,rdd=target(S.base,knots)
    coeff=[];dilation=[];centers=[];debit=[];smallest=np.inf;all_length=[]
    angles=np.r_[ph,pp.ravel()]
    block=6
    for nr,y in enumerate(knots):
        if nr%block==0:
            section=knots[nr:nr+block]
            values=S.orbit(section[:,None],angles[None,:],0.)['six']
        zs=values[nr%block]
        edges=zs[:panels];F=zs[panels:].reshape(panels,gauss,6,3)
        x,vy,p,yy,yp,p2=np.moveaxis(F,-2,0)
        l=np.linalg.norm(p,axis=-1)
        if not np.isfinite(F).all() or l.min()<=1e-10:raise ArithmeticError('actual latitude speed vanishes in a fit sample')
        smallest=min(smallest,float(l.min()))
        T=p/l[...,None];ly=np.sum(T*yp,axis=-1);tp=(p2-T*np.sum(T*p2,axis=-1)[...,None])/l[...,None]
        vperp=yp-T*ly[...,None];second=np.sum(vperp*vperp,axis=-1)/l-np.sum(tp*yy,axis=-1)
        tpnode=edges[:,2];speed=np.linalg.norm(tpnode,axis=1)
        if min(speed)<=1e-10:raise ArithmeticError('invalid latitude panel endpoint')
        boundary=np.sum(edges[:,3]*tpnode/speed[:,None],axis=1)
        def primitive(X):
            vals=(X@weight)
            return np.r_[0.,np.cumsum(vals)]
        L=primitive(l);Ly=primitive(ly);Lyy=primitive(second)+np.r_[boundary,boundary[0]]-boundary[0]
        m,my,myy=(a[-1]/(2*np.pi) for a in (L,Ly,Lyy));all_length.append(m)
        ang,angy,angyy=quotient(L[:-1],Ly[:-1],Lyy[:-1],m,my,myy)
        signed=np.stack([ang-ph,angy,angyy]);fourier=np.fft.rfft(signed,axis=1)[:,1:modes+1]/panels
        j0=np.einsum('ngd,ng,g->d',x,l,weight)
        j1=np.einsum('ngd,g->d',vy*l[...,None]+x*ly[...,None],weight)
        j2=np.einsum('ngd,g->d',yy*l[...,None]+2*vy*ly[...,None]+x*second[...,None]-
                     p*np.sum(T*yy,axis=-1)[...,None],weight)
        ctr=quotient(j0,j1,j2,2*np.pi*m,2*np.pi*my,2*np.pi*myy)
        a,ay,ayy=quotient(radial[nr],rd[nr],rdd[nr],m,my,myy)
        ds=np.array([np.log(a),ay/a,ayy/a-(ay/a)**2])
        if y in (0.,1.) or (exact_flat and y>=B):
            debit.append(dict(y=float(y),angle_before_hard=float(np.max(abs(fourier))),log_scale_before_hard=ds.tolist()))
            fourier[:]=0.;ds[:]=0.
        coeff.append(fourier);centers.append(np.array(ctr));dilation.append(ds)
    data=lambda seq:BPoly.from_derivatives(knots,seq)
    chart=data(coeff);scale=data(dilation);centroid=data(centers)
    # Real trig derivative at every radial Bernstein control. The mesh remainder uses its angular Lipschitz bound.
    controls=chart.c.reshape(-1,modes);ks=np.arange(1,modes+1)
    test_n=max(256,12*modes);arg=np.exp(2j*np.pi*np.outer(ks,np.arange(test_n))/test_n)
    pos=1+2*np.real((controls*(1j*ks))@arg)
    lip=2*np.sum(abs(controls)*ks**2,axis=1)
    lower=float(np.min(np.min(pos,axis=1)-np.pi*lip/test_n))
    return dict(chart=chart,scale=scale,centroid=centroid,modes=modes,knots=knots,lower=lower,
                raw_speed_min=smallest,real_hard_fit_debit=debit,mean_lengths=all_length,
                conversion_and_roundoff_certified=False)


class Projected:
    def __init__(self,parent,tables,angle_fraction,scale_fraction,settings):
        self.parent=parent;self.base=parent.base;self.book=parent.book;self.tables=tables
        self.angle=float(angle_fraction);self.scale=float(scale_fraction);self.settings=settings
        lower=1.-self.angle*(1.-tables['lower'])
        if not 0<=self.angle<=1 or not 0<=self.scale<=1 or lower<=.08:raise ValueError('whole coordinate orientation lower guard')
        self.floor=lower;self._tag=['actual latitude projected on prescribed broad-shoulder circumference',
                parent.tag(),settings,self.angle,self.scale,aid(np.ascontiguousarray(tables['chart'].c).view(float)),aid(tables['scale'].c),aid(tables['centroid'].c)]
    def tag(self):return self._tag
    def original(self,*args):return self.parent.original(*args)
    def added_displacement(self):
        parent=self.parent.added_displacement()
        radius=2.+parent
        center=np.linalg.norm(self.tables['centroid'].c,axis=-1).max()
        dil=np.expm1(np.max(abs(self.tables['scale'].c))*self.scale)
        return parent+2*radius+float(dil)*(radius+center)
    def orbit(self,y,p,beta):
        y,p=np.broadcast_arrays(np.asarray(y,float),np.asarray(p,float));shape=y.shape
        def read():
            x=y.ravel();want=p.ravel()+beta;F=self.tables;ks=1j*np.arange(1,F['modes']+1)
            h,hy,hyy=(self.angle*F['chart'](x,nu=i) for i in range(3))
            def forward(v):return v+2*np.real(np.sum(h*np.expm1(v[:,None]*ks),axis=1))
            u=periodic_inverse(forward,want);e=np.exp(u[:,None]*ks);em=np.expm1(u[:,None]*ks)
            val=lambda a,b:2*np.real(np.sum(a*b,axis=1))
            ap=1+val(h,e*ks);ay=val(hy,em);appy=val(hy,e*ks)
            ay2=val(hyy,em);ap2=val(h,e*ks**2)
            if not np.isfinite(ap).all() or min(ap)<=0:raise ArithmeticError('invalid positive ring chart evaluation')
            uy=-ay/ap;up=1/ap
            uyy=-(ay2+2*appy*uy+ap2*uy**2)/ap
            uyp=-(appy+ap2*uy)*up/ap;upp=-ap2*up**2/ap
            # The stored ideal hard sections use the shared identity chart and scale.
            hard=(x==0.)|(x==1.)
            if self.settings.get('exact_flat'):hard|=x>=B
            u[hard]=want[hard];uy[hard]=uyy[hard]=uyp[hard]=upp[hard]=0.;up[hard]=1.
            sx=self.parent.orbit(x,u,0.)['six']
            log,ly,lyy=(self.scale*F['scale'](x,nu=i) for i in range(3))
            log[hard]=ly[hard]=lyy[hard]=0.
            a=np.exp(log)[:,None];b=a*ly[:,None];c=a*(ly*ly+lyy)[:,None]
            C,Cy,Cyy=(F['centroid'](x,nu=i) for i in range(3))
            X,t,q,tt,tq,qq=np.moveaxis(sx,1,0);P=X-C
            scaled=np.stack([C+a*P,Cy+a*(t-Cy)+b*P,a*q,
                    Cyy+a*(tt-Cyy)+2*b*(t-Cy)+c*P,a*tq+b*q,a*qq],axis=1)
            scaled[hard]=sx[hard]
            out=pull(scaled,uy,up,uyy,uyp,upp,beta).reshape(*shape,6,3)
            return dict(six=out,angle_residual=float(np.max(abs(forward(u)-want))))
        return self.book.unit('finite actual projected latitude and complete material two-jet',
                              [self._tag,aid(y),aid(p),beta],read)


class RestoreFlat:
    def __init__(self,parent,start):
        self.parent=parent;self.base=parent.base;self.book=parent.book;self.start=float(start)
        if not A<=start<B:raise ValueError('transition must be inside the real turn')
        self.donor=Seed(self.base,1)
    def tag(self):return ['exact source flat return with a finite clamped shoulder interpolation',self.parent.tag(),self.start,B]
    def original(self,*args):return self.parent.original(*args)
    def added_displacement(self):return max(self.parent.added_displacement(),self.donor.added_displacement())
    def orbit(self,y,p,beta):
        y,p=np.broadcast_arrays(y,p)
        def read():
            raw=self.parent.orbit(y,p,beta)['six']
            if np.all(y<=self.start):return dict(six=raw)
            ref=self.donor.orbit(y,p,beta)['six'];u=np.clip((y-self.start)/(B-self.start),0.,1.);w=B-self.start
            f=u**4*(35+u*(-84+u*(70-20*u)));df=140*u**3*(1-u)**3/w
            ddf=420*u*u*(1-u)**2*(1-2*u)/(w*w)
            change=ref-raw;ans=raw+f[...,None,None]*change
            ans[...,1,:]+=df[...,None]*change[...,0,:]
            ans[...,3,:]+=2*df[...,None]*change[...,1,:]+ddf[...,None]*change[...,0,:]
            ans[...,4,:]+=df[...,None]*change[...,2,:]
            ans=np.where((y>=B)[...,None,None],ref,ans)
            return dict(six=ans)
        return self.book.unit('known isometric outer flat return and actual smoothed turn',
                              [self.tag(),aid(y),aid(p),beta],read)


def make_projection(surface,settings):
    cuts=list(np.linspace(0.,1.,settings['radial']+1))+list(surface.base.cuts)
    node=surface
    while node is not None:
        if hasattr(node,'basis'):cuts.extend(node.basis.breaks)
        if hasattr(node,'start'):cuts.append(node.start)
        if hasattr(node,'end'):cuts.append(node.end)
        for p in getattr(node,'patches',[]):cuts.extend((p['y']-p['wy'],p['y'],p['y']+p['wy']))
        node=getattr(node,'parent',None)
    a=np.unique(cuts);a=np.array([a[0]]+[a[i] for i in range(1,len(a)) if a[i]-a[i-1]>1e-12])
    if a[0]!=0 or a[-1]!=1:raise ValueError('invalid radial projection partition')
    return make_tables(surface,a,settings['panels'],settings['gauss'],settings['modes'],settings.get('exact_flat',False))
