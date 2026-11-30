"""A whole annulus built from bounded-curvature meridians, coupled by the physical bearing."""
import numpy as np
from scipy.interpolate import BPoly
from numpy.polynomial.legendre import leggauss
from r935_free_rotational_profile_on_an_annulus_between_two_actual_planar_ports import Rotor as Original, meridian
from r935_separated_upright_disk_and_swept_circular_annulus import hard


def step(t):
    t=np.clip(t,0.,1.);return t**3*(10.+t*(-15.+6.*t))


def angle_clock(t,e):
    low=t*t/(2*e*(1-e))
    mid=(t-e/2)/(1-e)
    high=1.-(1-t)**2/(2*e*(1-e))
    return np.where(t<e,low,np.where(t>1.-e,high,mid))


def primitive(t,a,b,length,e,nodes,weights):
    t,a,b,length=np.broadcast_arrays(t,a,b,length)
    val=np.zeros(t.shape,dtype=complex)
    for lo,hi in [(0.,e),(e,1.-e),(1.-e,1.)]:
        ymax=np.clip(t,lo,hi)
        scale=(ymax-lo)/2;centre=(ymax+lo)/2
        u=centre[...,None]+scale[...,None]*nodes
        alpha=a[...,None]+(b-a)[...,None]*angle_clock(u,e)
        val+=length*scale*(np.exp(1j*alpha)@weights)
    return val


class MeridianField:
    def __init__(self,body):
        self.body=body;self.a,self.b=body['radii'];self.gap=self.b-self.a
        self.theta,self.cx,self.cy,self.height=body['seed_pose']
        self.rho=body['meridian_radius'];self.ramp=body['curvature_ramp'];self.e=body['open_fraction']
        self.nodes,self.weights=leggauss(body['gauss_order'])
    def position(self,y,p,details=False):
        y,p=np.broadcast_arrays(y,p);sh=y.shape;y=y.ravel();p=p.ravel()
        co=np.cos(p);si=np.sin(p)
        b=self.body;alpha=self.theta;e=self.e;r0=self.a+e*self.gap;outer=self.b-e*self.gap
        # A positive family of circle maps. At the last open collar, the actual horizontal bearing equals p.
        g0,g1=b['bearing_clock'];aspect=1+(np.cos(alpha)-1)*step((y-g0)/(g1-g0))
        nn=np.hypot(co,aspect*si);cv=co/nn;sv=aspect*si/nn
        ee=np.hypot(np.cos(alpha)*cv,sv);hx=np.cos(alpha)*cv/ee;hy=sv/ee
        vert=-np.sin(alpha)*cv;initial=np.arctan2(vert,ee)
        ell1=self.rho*(np.pi/2+initial)/(1-self.ramp);ell2=self.rho*np.pi/2/(1-self.ramp)
        one=np.ones_like(y)
        part=lambda t:primitive(t,initial,-np.pi/2,ell1,self.ramp,self.nodes,self.weights)
        last=lambda t:primitive(t,-np.pi/2,0.,ell2,self.ramp,self.nodes,self.weights)
        A=r0*ee+1j*(self.height+r0*vert)
        first=part(one);end=last(one)
        vertical=A.imag+first.imag+end.imag
        straight=outer-A.real-first.real-end.real
        if np.min(vertical)<=0 or np.min(straight)<=0:raise ValueError('a real straight meridian segment has negative length')
        initial_open=e*self.gap;final_open=e*self.gap
        total=initial_open+ell1+vertical+ell2+straight+final_open
        ymid=np.clip((y-e)/(1-2*e),0.,1.)
        arc=self.gap*y+(total-self.gap)*step(ymid)
        t1=np.clip((arc-initial_open)/ell1,0.,1.)
        used=np.clip(arc-initial_open-ell1,0.,vertical)
        t2=np.clip((arc-initial_open-ell1-vertical)/ell2,0.,1.)
        horizontal=np.clip(arc-initial_open-ell1-vertical-ell2,0.,straight+final_open)
        value=A+np.minimum(arc-initial_open,0)*(ee+1j*vert)+part(t1)-1j*used+last(t2)+horizontal
        X=np.stack([value.real*hx,value.real*hy,value.imag],axis=1).reshape(*sh,3)
        if details:return X,dict(minimum_vertical=float(vertical.min()),minimum_final_plane=float(straight.min()),
                                    shortest_s=float(total.min()),longest_s=float(total.max()))
        return X


class NumericMeridians:
    def __init__(self,body,*,restored=None):
        self.body=body
        if restored is not None:self.exact=restored
        elif body['route']=='bearing':self.exact=MeridianField(body)
        else:
            from r935_two_positive_spatial_turn_handles_between_the_actual_material_endpoint_frames import SpatialTurns
            self.exact=SpatialTurns(body)
            if self.exact.floor<=0:raise ValueError('no positive independent 3D handle branch: '+str(self.exact.stats))
        self.count=body['angular_modes_table'];self.p=np.arange(self.count)*2*np.pi/self.count
        e=body['open_fraction'];self.ys=np.unique(np.r_[e,1-e,np.linspace(e,1-e,body['radial_table_nodes'])])
        def sample(y):
            q=self.exact.position(y,self.p)
            return np.fft.rfft(q,axis=0)/self.count
        # A single, shared radial Hermite and angular Fourier field defines all six reported derivatives.
        jets=[]
        delta=body['radial_difference'];a,b=body['radii'];gap=b-a;th=body['seed_pose'][0]
        for i,y in enumerate(self.ys):
            z=sample(y)
            if i==0 or i==len(self.ys)-1:
                cp=np.cos(self.p);sp=np.sin(self.p)
                tangent=np.stack((np.cos(th)*cp,sp,-np.sin(th)*cp),axis=1) if i==0 else np.stack((cp,sp,np.zeros_like(cp)),axis=1)
                d=gap*np.fft.rfft(tangent,axis=0)/self.count;dd=np.zeros_like(z)
            else:
                ll,l,r,rr=(sample(y+k*delta) for k in (-2,-1,1,2))
                d=(ll-8*l+8*r-rr)/(12*delta);dd=(-ll+16*l-30*z+16*r-rr)/(12*delta**2)
            jets.append([z,d,dd])
        self.poly=BPoly.from_derivatives(self.ys,jets);self.k=np.arange(len(jets[0][0]))
    def eval(self,y,p):
        y,p=np.broadcast_arrays(y,p);y=y.ravel();p=p.ravel();e=self.body['open_fraction']
        v=np.zeros((len(y),6,3));mask=(y>e)&(y<1-e)
        if np.any(mask):
            x=y[mask];ang=p[mask];indices=np.flatnonzero(mask)
            for batch in np.array_split(np.arange(len(x)),max(1,(len(x)+255)//256)):
                if not len(batch):continue
                yy=x[batch];phase=np.exp(1j*ang[batch,None]*self.k);phase[:,1:]*=2
                knots,idx=np.unique(yy,return_inverse=True)
                cs=[self.poly(knots,j)[idx] for j in range(3)]
                for slot,(i,j) in enumerate(((0,0),(1,0),(0,1),(2,0),(1,1),(0,2))):
                    v[indices[batch],slot]=np.einsum('nk,nkj->nj',phase*(1j*self.k)**j,cs[i]).real
        cp=np.cos(p);sp=np.sin(p);a,b=self.body['radii'];gap=b-a;rr=a+gap*y
        for ix,th,h in [(np.flatnonzero(y<=e),self.body['seed_pose'][0],self.body['seed_pose'][3]),
                        (np.flatnonzero(y>=1-e),0.,0.)]:
            if not len(ix):continue
            zero=np.zeros(len(ix));c=cp[ix];s=sp[ix];r=rr[ix,None]
            u=np.stack((np.cos(th)*c,s,-np.sin(th)*c),axis=1);t=np.stack((-np.cos(th)*s,c,np.sin(th)*s),axis=1)
            v[ix,0]=r*u;v[ix,0,2]+=h;v[ix,1]=gap*u;v[ix,2]=r*t;v[ix,4]=gap*t;v[ix,5]=-r*u
        return v


class Rotor(Original):
    def __init__(self,body,*,restored=None):
        super().__init__(body);self.table=NumericMeridians(body,restored=restored)
        self.template=super().seed(body['seed_pose'])
        self.spatial={}
    def field(self,kind,x,p,q,columns=False):
        if kind=='disk':return super().field(kind,x,p,q,columns)
        x,p=np.broadcast_arrays(x,p);x=x.ravel();p=p.ravel()
        key=x.shape,x.tobytes(),p.tobytes()
        if key not in self.spatial:
            if len(self.spatial)>40:self.spatial.clear()
            self.spatial[key]=self.table.eval(x,p)-super().field(kind,x,p,self.template)
        val=super().field(kind,x,p,q,columns)
        if columns:return val[0]+self.spatial[key],val[1]
        return val+self.spatial[key]
    def frozen(self,y,q,columns=False):
        # A declared angular cubature defines this rotational target for this non-polynomial base.
        # The radial length floor includes the worst projected endpoint turning budget at the chosen design radius.
        y=np.asarray(y);key=y.shape,y.tobytes(),q.tobytes(),columns
        if key in self.profiles:return self.profiles[key]
        p=np.arange(self.cfg['material_angles'])*2*np.pi/self.cfg['material_angles'];yy,pp=np.meshgrid(y,p,indexing='ij')
        val=self.field('bridge',yy,pp,q,columns)
        X,J=val if columns else (val,None);T=X[:,1:3]
        def avg(a):return a.reshape(len(y),len(p),*a.shape[1:]).mean(axis=1)
        M=avg(T@T.swapaxes(1,2));E,F,G=M[:,0,0].copy(),M[:,0,1].copy(),M[:,1,1].copy()
        m0=np.sqrt(E-F**2/G)
        tau=self.cfg['budget_radius'];c=np.sqrt(np.dot(q[1:3],q[1:3])+1e-12);H=np.hypot(self.b+c,q[3])
        B=self.a+tau*(1.5*np.pi-1)+H
        e=self.cfg['open_fraction'];ramp=self.cfg['length_window'];t=(y-e)/(1-2*e)
        w=step(t/ramp)*step((1-t)/ramp)/((1-2*e)*(1-ramp))
        floor=self.gap+w*(B-self.gap)
        diff=m0-floor;den=np.hypot(diff,1e-5*w)
        m=(m0+floor+den)/2;M[:,0,0]=m*m+F*F/G
        if columns:
            A=np.einsum('niv,njvk->nijk',T,J[:,1:3],optimize=True);dM=avg(A+A.swapaxes(1,2))
            dE,dF,dG=dM[:,0,0].copy(),dM[:,0,1],dM[:,1,1]
            dm0=(dE-2*(F/G)[:,None]*dF+(F/G)[:,None]**2*dG)/(2*m0[:,None])
            dB=np.zeros(len(q));dB[1:3]=(self.b+c)/H*q[1:3]/c;dB[3]=q[3]/H
            fraction=np.divide(diff,den,out=np.ones_like(den),where=den>0)
            dm=((1+fraction)[:,None]*dm0+((1-fraction)*w)[:,None]*dB)/2
            dM[:,0,0]=2*m[:,None]*dm+2*(F/G)[:,None]*dF-(F/G)[:,None]**2*dG;out=M,dM
        else:out=M
        if len(self.profiles)>20:self.profiles.clear()
        self.profiles[key]=out;return out
