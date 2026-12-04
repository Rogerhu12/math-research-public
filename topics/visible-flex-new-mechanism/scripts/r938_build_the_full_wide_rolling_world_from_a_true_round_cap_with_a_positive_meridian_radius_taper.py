"""Continue a true spherical polar cap across its open rim and join the whole wide shoulder in spatial coordinates."""
import numpy as np
import r938_choose_a_round_upper_polar_donor_for_the_real_wide_shoulder_by_both_support_orders_and_registered_meridian_lengths as port
import r938_insert_rolling_centers_to_clear_certified_spatial_chain_obstacles_in_the_supported_wide_world as original

mix=original.mix
S=mix.S
jets=original.jets

def compose_scalar(x,value,first,second):
    d=x-x.val()
    return S.Jet.scalar(value)+d*first+(d*d)*(second/2)

class RoundWorld(mix.Model):
    def __init__(self,old,ends,taper,o):
        self.r=old.r;self.rims=[old.rims[0],S.Rim(ends[1],self.r,o['boundary_angles'])]
        self.curve=old.circles[0];self.corner=old.corner[0];self.within=old.within
        self.width=o['round_smooth_width'];self.taper=taper;self.info={};self.stats={}
    def block(self,x,a):
        N,elevation=self.normal(x,a);n=mix.vals(N)
        curve=self.curve;q,k,gap=curve.peaks(n);A,pr=curve.branch(N,q)
        active=(gap<1.15*self.within+5.e-4) if self.within>0 else np.zeros(len(x),bool)
        if active.any():
            B,other=curve.branch(N,np.where(active,k,q));C,_=mix.mix(A,B,N,self.within)
            A=[mix.select(active,c,b) for c,b in zip(C,A)]
        t=np.pi/2-elevation
        R,Z,Rt,Zt,Rtt,Ztt=self.taper.value(t.val(),True)
        radial=compose_scalar(t,R,Rt,Rtt);vertical=compose_scalar(t,Z,Zt,Ztt)
        B=[radial*S.trig_jet(a,1),radial*S.trig_jet(a,1,True),vertical]
        center,upper=mix.mix(A,B,N,self.width)
        mask=x<.19
        w=S.Jet.scalar(np.zeros(len(x)))
        if np.any(mask):
            sub=tuple(S.Jet({key:np.broadcast_to(v,x.shape)[mask] for key,v in z.c.items()}) for z in N)
            dw=self.corner.correction(sub);dd={}
            for key,v in dw.c.items():
                y=np.zeros(len(x));y[mask]=v;dd[key]=y
            xx=S.Jet({(0,0):x,(1,0):np.ones_like(x)})
            z=(xx-.09)*10;t=mix.select(z.val()<0,0.,mix.select(z.val()>1,1.,z))
            w=S.Jet(dd)*(1-t**3*(10-15*t+6*t*t))
        f=jets.arr([c+(self.r+w)*n for c,n in zip(center,N)])
        normal,lo,hi=original.figure.combine(f);Q=np.zeros((len(x),2,2))
        for j,value in enumerate((lo,hi)):
            ok=abs(value)>1e-12;Q[:,j,j]=np.where(ok,1/np.where(ok,value,1)-self.r,np.nan)
        return Q,f[0]-self.r*normal,f

class SphereHard:
    def __init__(self,H,Sr,cut,L):self.H=H;self.S=Sr;self.cut=cut;self.L=L
    def coefficients(self,x):
        theta=self.cut+(1-x)*self.L/self.S
        c=port.sphere_co(self.H,self.S,theta)
        return tuple(c[:,i]*self.L**i for i in range(3))
    def __call__(self,x,u):
        th=self.cut+(1-x)*self.L/self.S;ct=np.cos(th);st=np.sin(th)
        e=np.column_stack((np.cos(u),np.sin(u),np.zeros(len(x))))
        eu=np.column_stack((-np.sin(u),np.cos(u),np.zeros(len(x))))
        axial=np.array([0.,0.,1.]);n=st[:,None]*e+ct[:,None]*axial
        T=-self.L*(ct[:,None]*e-st[:,None]*axial)
        return np.stack((self.S*n+(self.H-self.S)*axial,T,self.S*st[:,None]*eu,
                         -self.L**2/self.S*n,-self.L*ct[:,None]*eu,-self.S*st[:,None]*e))
