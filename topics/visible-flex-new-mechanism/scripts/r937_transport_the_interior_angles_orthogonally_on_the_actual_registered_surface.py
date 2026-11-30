"""Shoot the two opposed material angular flows of the actual registered surface."""
import numpy as np
from scipy.interpolate import CubicHermiteSpline,BSpline
from r937_positive_meridian_arclength_maps_on_the_actual_material_labels import Family,angular
from r937_two_positive_material_maps_and_their_full_frozen_metric_variations import LEFT,RIGHT,SPAN,mesh
from r937_positive_triangular_coordinates_from_full_normal_circles import NormalMap


class Connection:
    def __init__(self,S,C,M,parent,count=56):
        read=Family(S,C,parent);base=np.array(list(map(float,mesh())))
        t=np.unique(np.r_[np.linspace(LEFT,RIGHT,109),LEFT+SPAN*np.array([.003,.007,.013,.022,.035,.052,.075,.10]),
                          .051875,base[(base>LEFT)&(base<RIGHT)]])
        t=np.r_[t[0],t[1:-1][(np.diff(t)[:-1]>1.e-11)&(t[-1]-t[1:-1]>1.e-11)],t[-1]]
        p=np.arange(count)*2*np.pi/count
        tt,pp=np.meshgrid(t,p,indexing='ij');Z=read.field(tt,pp)
        U,V,UU,UV=Z[:,:,1],Z[:,:,2],Z[:,:,3],Z[:,:,4]
        dot=lambda a,b:np.einsum('tpc,tpc->tp',a,b)
        F,G=dot(U,V),dot(V,V);Ft=dot(UU,V)+dot(U,UV);Gt=2*dot(V,UV)
        if np.min(G)<=0 or not np.isfinite(Z).all():raise ArithmeticError('invalid circumference tangent')
        b=-F/G;bt=-Ft/G+F*Gt/G**2
        a=np.fft.rfft(b,axis=1)/count;da=np.fft.rfft(bt,axis=1)/count
        self.real=CubicHermiteSpline(t,a.real,da.real);self.imag=CubicHermiteSpline(t,a.imag,da.imag)
        self.freq=np.arange(len(a[0]));self.factor=np.full(len(a[0]),2.);self.factor[0]=1.
        if count%2==0:self.factor[-1]=1.
        G0,first=M.matrix(t,True,True);c=G0[:,0,1]/G0[:,1,1]
        cp=(first[:,0,1]-c*first[:,1,1])/G0[:,1,1]
        self.twist=CubicHermiteSpline(t,c,cp).antiderivative()
        self.nodes=t;self.count=count
    def speed(self,t,p):
        c=self.factor*(self.real(t)+1j*self.imag(t))
        return np.real(np.exp(1j*p[:,None]*self.freq)@c)
    def sample(self,anchor,angles):
        t=np.unique(np.r_[self.nodes,anchor]);k=int(np.searchsorted(t,anchor))
        p=2*np.pi*np.arange(angles)/angles;y=np.empty((len(t),angles));y[k]=p
        for ix in (range(k,len(t)-1),range(k,0,-1)):
            step=ix.step
            for i in ix:
                j=i+step;u,v=t[i],t[j];h=v-u;mid=(u+v)/2;z=y[i]
                a=self.speed(u,z);b=self.speed(mid,z+h*a/2);c=self.speed(mid,z+h*b/2);d=self.speed(v,z+h*c)
                y[j]=z+(h/6)*(a+2*b+2*c+d)
        x=p[None,:]-self.twist(t)[:,None]+self.twist(anchor)
        return t,x,y


def orthogonal_maps(S,C,M,parent,modes=6):
    field=Connection(S,C,M,parent)
    knots=np.r_[[0.]*3,np.unique(np.r_[0.,1.,np.linspace(0,1,25),.001,.004,.016,.04,.08,.14,.72,.94,.98,.996]),[1.]*3]
    spline=BSpline(knots,np.eye(len(knots)-4)[:,4:-4],3,extrapolate=False)
    freq=np.r_[0,np.repeat(np.arange(1,modes+1),2)];sin=np.r_[False,np.tile([False,True],modes)]
    for origin in (.18,.43,.68):
        t,p,y=field.sample(LEFT+origin*SPAN,48);x=(t-LEFT)/SPAN
        l=np.clip((x-.02)/.12,0,1);r=np.clip((1.-x-.025)/.17,0,1)
        win=(l**3*(10+l*(-15+6*l)))*(r**3*(10+r*(-15+6*r)))
        disp=(y-p)*win[:,None];br=spline(x)
        harmonics=np.array([np.linalg.lstsq(angular(a,freq,sin,0),d,rcond=1.e-10)[0] for a,d in zip(p,disp,strict=True)])
        co=np.linalg.lstsq(br,harmonics,rcond=1.e-9)[0]
        for scale in (1.,.55,.28,.12,.05):
            try:reg=NormalMap(LEFT,RIGHT,knots,np.zeros_like(co),scale*co)
            except ValueError:continue
            yield reg,dict(source='true metric angular orthogonality',anchor=origin,scale=scale,faces=len(t)-1,
                           fitted_angle_modes=modes,connection_donor_angles=field.count,
                           angle_derivative_floor=str(reg.angular_floor))
