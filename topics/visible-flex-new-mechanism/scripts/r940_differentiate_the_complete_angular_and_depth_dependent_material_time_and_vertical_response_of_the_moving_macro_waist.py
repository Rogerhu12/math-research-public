"""Two-dimensional material-time profiles in the actual equal-perimeter waist transport."""
import numpy as np
from r940_transport_the_macro_waist_at_a_depth_dependent_time_on_the_attained_full_world_with_both_actual_partial_derivatives import cap_slice,time_profile,raw,normalized,TAU
from r940_cover_the_entire_registered_material_disk_with_two_independent_physical_spline_fields_against_both_finite_gram_pencils import cardinal

def multiply(a,b):
    x,y,u,yy,yu,uu=np.moveaxis(a,1,0)
    z,v,w,vv,vw,ww=np.moveaxis(b,1,0)
    return np.stack((x*z,y*z+x*v,u*z+x*w,yy*z+2*y*v+x*vv,
        yu*z+y*w+u*v+x*vw,uu*z+2*u*w+x*ww),axis=1)

class AngularTime:
    def __init__(self,world,y,u,outer):
        self.world=world;self.y=y;self.u=u;self.end=world.extended
        self.original=world.patch(y,u)
        self.weights=self.original.sites.w
        self.initial=raw(self.weights,self.original.left)
        self.one=np.zeros((len(y),6));self.one[:,0]=1
        self.base=time_profile(y,world.window[0],outer,0,1)
        self.reference=cap_slice(world.p,self.initial,u,self.end*self.one)
        ny,nu=4,8
        centers=np.array([(i,j) for i in range(-1,ny+2) for j in range(nu)])
        x,dx,ddx=cardinal(ny*y[:,None]/outer-centers[None,:,0])
        v,dv,ddv=cardinal((u[:,None]*nu/TAU-centers[None,:,1]+nu/2)%nu-nu/2)
        ly,lu=ny/outer,nu/TAU
        values=np.stack((x*v,ly*dx*v,lu*x*dv,ly*ly*ddx*v,ly*lu*dx*dv,lu*lu*x*ddv),axis=1)
        mask=multiply(self.base,self.one-self.base)
        self.functions=multiply(mask[:,:,None],values)
        self.n=len(centers)
    def displacement(self,t,control,carry,gap,derivative=False):
        dt=t-self.end
        K=self.base+self.functions@control[0]
        if K[:,0].min()<-1e-12 or K[:,0].max()>1+1e-12:raise ArithmeticError('physical support time out of range')
        def sample(age,offset):
            q=self.end*self.one+age*K
            q[:,0]+=offset
            return cap_slice(self.world.p,self.initial,self.u,q)
        a=sample(dt,0)-self.reference
        secant=carry*dt/gap
        if secant:a+=secant*(sample(-gap,0)-self.reference)
        a[:,:,2]+=dt*(self.functions@control[1])
        actual=normalized(self.weights,a)
        if not derivative:return actual,None
        h=2e-6
        # Adding a constant to the scalar time gives all six spatial derivatives of its physical sensitivity.
        U=(dt/(2*h))*(sample(dt,h)-sample(dt,-h))
        if secant:U-=(secant*gap/(2*h))*(sample(-gap,h)-sample(-gap,-h))
        cols=[normalized(self.weights,multiply(U[:,:,ax,None],self.functions)) for ax in range(3)]
        D=np.stack(cols,axis=2)
        vertical=np.zeros_like(D);vertical[:,:,2]=dt*normalized(self.weights,self.functions)
        return actual,np.concatenate((D,vertical),axis=3)

def independent_derivatives(S):
    u=np.array([.38,1.078,2.431,3.804,4.73]);y=np.array([.13114,.21713,.31921,.47319,.58629])
    A=AngularTime(S,y,u,.78);rng=np.random.default_rng(6412)
    C=rng.uniform(-.53,.53,(2,A.n));d=rng.normal(size=C.shape)/6
    t=S.extended+.006;h=2e-5
    field,D=A.displacement(t,C,.37,.0032,True)
    p=A.displacement(t,C+h*d,.37,.0032)[0];m=A.displacement(t,C-h*d,.37,.0032)[0]
    analytic=np.einsum('nijk,k->nij',D,d.ravel())
    first=float(abs(analytic-(p-m)/(2*h)).max()/max(1e-8,abs(analytic).max()))
    def position(y,u):
        b=AngularTime(S,y,u,.78)
        return b.displacement(t,C,.37,.0032)[0][:,0]
    v=position(y,u);yp=position(y+h,u);ym=position(y-h,u);up=position(y,u+h);um=position(y,u-h)
    yu=(position(y+h,u+h)-position(y+h,u-h)-position(y-h,u+h)+position(y-h,u-h))/(4*h*h)
    numerical=np.stack((v,(yp-ym)/(2*h),(up-um)/(2*h),(yp-2*v+ym)/h**2,yu,(up-2*v+um)/h**2),axis=1)
    six=raw(A.weights,field)
    second=float(abs(numerical-six).max()/(1+abs(six).max()))
    if first>4e-4 or second>5e-5:raise ArithmeticError(('true angular-time and material partials',first,second))
    return first,second
