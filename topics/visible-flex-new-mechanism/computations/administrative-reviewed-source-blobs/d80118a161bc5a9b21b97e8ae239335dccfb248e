"""Floating physical quartic and secondary cubic cofactor pairings on one actual analytic trial meridian."""
import numpy as np
from scipy.integrate import cumulative_trapezoid
from scipy.linalg import solve_banded


class Works:
    def __init__(self,grid,angles,modes,indices):
        self.g=grid;self.p=2*np.pi*np.arange(angles)/angles
        self.cp=np.cos(self.p);self.sp=np.sin(self.p)
        self.y={j:grid.mode(j,i)[1] for j,i in zip(modes,indices,strict=True)}
        self.ys={j:self.der(y,1) for j,y in self.y.items()}
        self.first={j:self.first_field(j) for j in (3,13)}
        self.even=(0,2,4,6,8,10,12,14,16,18,24,26,28)

    def der(self,v,parity):
        e=np.concatenate((parity*v[::-1],v))
        return np.gradient(e,self.g.dx,edge_order=2)[len(v):]

    def wave(self,j,abc):
        a,b,c=abc
        co=np.cos(j*self.p);si=np.sin(j*self.p)
        prod=lambda v,h:v[:,None]*h
        def xyz(r,t,h):
            return np.stack((r*self.cp-t*self.sp,r*self.sp+t*self.cp,h),axis=-1)
        dx=xyz(prod(self.der(a,1),co),prod(self.der(b,1),si),prod(self.der(c,-1),co))
        dp=xyz(prod(-j*a-b,si),prod(a+j*b,co),prod(-j*c,si))
        return np.stack((dx,dp))

    def first_field(self,j):
        g=self.g;a=g.u*self.y[j];b=-a/j
        c=(g.rho*self.der(b,1)-g.rhox*(j*a+b))/(j*g.u**2)
        return self.wave(j,(a,b,c))

    @staticmethod
    def strain(V,W,P,pure=False):
        x,p=V;v,w=W
        dot=lambda a,b:np.einsum('ijk,k,ijk->ij',a,P,b,optimize=False)
        if pure:return dot(x,x),dot(x,p),dot(p,p)
        return 2*dot(x,v),dot(x,w)+dot(p,v),2*dot(p,w)

    def h(self,T,j):
        co=np.cos(j*self.p);si=np.sin(j*self.p)
        c=(2 if j else 1)/len(co)
        return T[0]@(c*co),T[1]@(c*si),T[2]@(c*co)

    def second(self,T):
        g=self.g
        field=np.zeros_like(self.first[3])
        for j in self.even:
            E,J,G=self.h(T,j)
            if j==0:
                a=-G/(2*g.rho);b=np.zeros_like(a)
                cx=(-E/2-g.rhox*self.der(a,1))/(g.u**2)
                c=cumulative_trapezoid(cx,dx=g.dx,initial=0)+.5*g.dx*cx[0]
            else:
                # H(beta) has the opposite sign to the prescribed linear strain.
                rhs=(j*(E+(g.potential-1)*G)/2+self.der(J,-1)+2*g.z*J)/(g.V*g.u**2)
                band=np.zeros((3,g.n));band[0,1:]=g.off;band[1]=g.diagonal(j);band[2,:-1]=g.off
                b=g.u*solve_banded((1,1),band,rhs,check_finite=False)
                a=-G/(2*g.rho)-j*b
                c=(g.rho*self.der(b,1)-g.rhox*(j*a+b)+J)/(j*g.u**2)
            field+=self.wave(j,(a,b,c))
        return field

    def pair(self,T,j):
        g=self.g;E,J,G=self.h(T,j);y=self.y[j]
        numer=j*y*(E+(g.potential-1)*G)/2+(g.l*y-self.ys[j])*J
        return float(g.dx*np.sum(numer/(g.V*g.u**2)))

    def quartic(self,P):
        modes=[self.first[3],self.first[13]]
        out=np.zeros((2,4))
        for k,(a,b) in enumerate(((0,0),(0,1),(1,1))):
            W=self.second(self.strain(modes[a],modes[b],P,a==b))
            for i,V in enumerate(modes):
                T=self.strain(V,W,P)
                for h,j in enumerate((3,13)):out[h,k+i]+=(j*j-1)*self.pair(T,j)/j
        C=(np.r_[out[0],0]+np.r_[0,out[1]])/4
        consistency=np.r_[out[0]-np.arange(4,0,-1)*C[:4],out[1]-np.arange(1,5)*C[1:]]
        return C,float(np.max(np.abs(consistency))/max(1.e-20,np.max(np.abs(out))))

    def radius_check(self,q):
        g=self.g;rho,rx,u,z=g.rho,g.rhox,g.u,g.z
        # Meridional principal values on the two reflection axes, and the central diameter.
        scales=(1/np.sqrt(1+q),1/np.sqrt(1-q));peak=0.
        for a,b in (scales,scales[::-1]):
            L=np.hypot(a*rx,u*u)
            rad=np.abs(a*rho*u**2*(g.potential-1)/(L**3))
            circ=a*u*u/(b*b*rho*L)
            peak=max(peak,float(np.max(rad)),float(np.max(circ)))
        D=2*max(1.,float(np.sqrt(np.max(max(scales)**2*rho**2+z**2))))
        return dict(sampled_diameter=D,sampled_axis_curvature=peak,sampled_tau_curvature=.1*D*peak)

    def data(self,extra):
        A,err1=self.quartic(np.array([1.,1.,1.]))
        B,err2=self.quartic(np.array([1.,-1.,0.]))
        a0,_,b0,_,c0=A;a2,D,b2,_,c2=B
        pol=np.array([-a0*D,2*(b0*a2-a0*b2),b0*D,4*(c0*a2-a0*c2),3*c0*D,2*(c0*b2-b0*c2)])
        roots=[]
        for r in np.polynomial.polynomial.polyroots(pol):
            if abs(r.imag)>1.e-7*(1+abs(r.real)):continue
            x=float(r.real);div=np.polynomial.polynomial.polyval(x,B)
            if abs(div)<1.e-15:continue
            s=float(-np.polynomial.polynomial.polyval(x,A)/div)
            if not 0<s<1:continue
            V=self.first[3]+x*self.first[13];axes=[]
            for q in (np.sqrt(s),-np.sqrt(s)):
                P=np.array([1+q,1-q,1.]);W=self.second(self.strain(V,V,P,True))
                T=self.strain(V,W,P);pairs={str(j):self.pair(T,j) for j in (3,13,*extra)}
                axes.append(dict(q=float(q),pairings=pairs,**self.radius_check(q)))
            Pxx=2*(b0+s*b2)+12*(c0+s*c2)*x*x
            roots.append(dict(x=x,s=s,divisor=float(div),Pxx=float(Pxx),axes=axes))
        return dict(mean=A.tolist(),traceless=B.tolist(),quartic_reciprocity=[err1,err2],roots=roots)
