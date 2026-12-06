"""Two-sided rotational-torus m=2 and its self-forced m=4 second variation."""
import numpy as np
from scipy.integrate import solve_ivp
from scipy.optimize import root

COEFFICIENTS = (
    0.64394815922639448,
    0.17212064112402092,
    -0.039914920476428514,
    0.14957205975018478,
    0.057307627431699801,
    0.089846608250893148,
    0.01481314564791286,
    0.037981414240290751,
    -0.021931391927962698,
    0.0054230196876807468,
    -0.023142080210029722,
    -0.0076271877938851318,
    -0.012432218437885948,
    -0.0071361149144943898,
    -0.0049364830219300725,
    -0.004894467982095807,
    -0.00048853797782398708,
    -0.0027066932571769035,
    0.0023015382116601531,
    -0.00079727090458664299,
    0.0036127953045515249,
    0.00095604541722724189,
    0.0024727029586159412,
    0.0010911339152242202,
    0.00094124831701661229,
    6.0450211672399429e-05,
    1.9824519712423381e-05,
    -0.00095824675822223776,
    -0.00012599047787313752,
    -0.0010337034446200846,
    -0.00047926037737167006,
    -0.0004793526712904585,
    -0.00070287645323823542,
    -7.2347626718256044e-05,
    -0.00062819169491769148,
    0.00013629131377418123,
    -0.00029287777947661409,
    0.00010981641132517683,
    -4.5549902106070671e-05,
    6.9731369986499676e-05,
    1.788696716379184,
)
def parameters():
    return np.array(COEFFICIENTS)

class SecondOrder:
    def __init__(self, values, wstart=3e-6, tolerance=2e-11):
        self.values = np.array(values)
        self.Z = Z = values[-1]
        self.c = c = np.asarray(values[:-1])
        self.k = k = np.arange(1, len(c)+1)
        self.branches = []
        self.start = wstart
        for side in (-1, 1):
            def profile(w, side=side):
                angle = np.asarray(np.pi/2 + side*w)[..., None]*k
                return 1 + np.cos(angle) @ c, -side*np.sin(angle) @ (k*c)
            r, d = profile(0.)
            r2 = -np.cos(k*np.pi/2) @ (k*k*c)
            p1 = 1.5*d/r
            W0, W1, W2 = -r/(4*Z), -d/Z, -(r2+d*p1)/Z
            u0, u1 = -r/(40*Z*Z), -d/(4*Z*Z)
            J0 = W0*W0/r
            J1 = (2*W0*W1 - d*J0)/r
            J2 = (2*W1*W1+2*W0*W2 - 2*d*J1 - r2*J0)/r
            B1 = r*J2 - r2*J0 - 4*(W1*W1+W0*W2)
            E1 = -W1*W2/2
            u2 = (B1-16*d*u1-15*r2*u0)/r
            uH2 = 16*Z/r
            w1 = (r2*u1+d*u2-E1)/Z
            wH1 = d*uH2/Z
            e = wstart
            def germ(w, p1=p1,W0=W0,W1=W1,W2=W2,u0=u0,u1=u1,u2=u2,uH2=uH2,w1=w1,wH1=wH1):
                w=np.asarray(w)
                return np.stack([-w*w/2-p1*w**3/3, W0+W1*w+W2*w*w/2,
                                 u0+u1*w+u2*w*w/2, w1*w, uH2*w*w/2,
                                 1+wH1*w])
            def rhs(w,Y,pf=profile):
                U,W,u,a,uh,ah = Y
                r,d = pf(w)
                dz = -Z*np.sin(w)
                Ud = (-3*d*U-4*dz*W)/r
                Wd = -d*Ud/dz
                J = (.5625*U*U+W*W)/r
                Jd = (1.125*U*Ud+2*W*Wd-d*J)/r
                B = r*Jd-d*J-3*U*Ud-4*W*Wd
                E = -3*Ud*Ud/16-Wd*Wd/4
                ud = (B-15*d*u-16*dz*a)/r
                ad = (E-d*ud)/dz
                uhd = (-15*d*uh-16*dz*ah)/r
                ahd = -d*uhd/dz
                return (Ud,Wd,ud,ad,uhd,ahd)
            sol = solve_ivp(rhs,(e,np.pi/2),germ(e),rtol=tolerance,
                            atol=tolerance*.003,method="DOP853",dense_output=True)
            if not sol.success:
                raise ArithmeticError(sol.message)
            self.branches.append((sol,germ))
        self.end = np.array([sol.y[:,-1] for sol,_ in self.branches])
        flux, force = self.end[:,5], self.end[:,3]
        self.launch = -np.dot(flux,force) / np.dot(flux,flux)

    def residual(self):
        flux, force = self.end[:,5], self.end[:,3]
        return np.r_[self.end[:,0],(force[0]*flux[1]-force[1]*flux[0])/np.linalg.norm(flux)]

    def radial_fields(self,s):
        s=np.asarray(s)%(2*np.pi)
        sign=np.where(s>np.pi,-1.,1.)
        folded=np.where(s>np.pi,2*np.pi-s,s)
        r=1+np.cos(s[...,None]*self.k)@self.c
        U=np.empty(s.shape);W=U.copy();u=U.copy();a=U.copy()
        for (sol,germ),mask in zip(self.branches,[folded<=np.pi/2,folded>np.pi/2]):
            w=np.abs(folded[mask]-np.pi/2)
            if not w.size:
                continue
            t=sol.sol(np.maximum(w,self.start))
            if np.any(w<self.start):
                t[:,w<self.start]=germ(w[w<self.start])
            U[mask]=sign[mask]*t[0];W[mask]=t[1]
            u[mask]=t[2]+self.launch*t[4]
            a[mask]=sign[mask]*(t[3]+self.launch*t[5])
        V=-U/2
        v=((.5625*U*U+W*W)/r-u)/4
        return r,U,V,W,u,v,a

    def world(self,s,q,mu):
        s,q=np.broadcast_arrays(s,q)
        r,U,V,W,u,v,a=self.radial_fields(s)
        R=r+mu*U*np.cos(2*q)+mu**2*u*np.cos(4*q)
        T=mu*V*np.sin(2*q)+mu**2*v*np.sin(4*q)
        z=self.Z*np.sin(s)+mu*W*np.cos(2*q)+mu**2*a*np.cos(4*q)
        return np.stack([R*np.cos(q)-T*np.sin(q),R*np.sin(q)+T*np.cos(q),z],axis=-1)

def refine(values):
    ids=[0,1,11]
    values=values.copy()
    def test(x):
        values[ids]=x
        return SecondOrder(values).residual()
    out=root(test,values[ids].copy(),tol=1e-10)
    if np.linalg.norm(out.fun)>2e-9:
        raise ArithmeticError(str(out.fun))
    values[ids]=out.x
    return values

if __name__=="__main__":
    m=SecondOrder(parameters())
    print("two fundamental returns and normalized forced return",m.residual())
    print("two meridian preferred launches",-m.end[:,3]/m.end[:,5])
