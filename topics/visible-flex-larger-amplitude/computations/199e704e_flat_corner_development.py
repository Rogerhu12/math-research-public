"""Develop the opposite-roll corner on its central ray in true 8bb coordinates."""
from math import acos, cos, hypot, sin, sqrt
from scipy.integrate import solve_ivp

R = .08858973425077611
A0, B, C = 1.794866829721391, 2.2800109009609906, 147.83134292355282
edge, width, a = .002, .0015, .017
b = sqrt(R*R-a*a)
K0 = 2520*(B*edge**3-C*edge**4/4)/(width**5*(A0+C*edge**3)**5*R)

def core(s):
    """Return alpha, alpha_s, K and five true height jets on the marked ray."""
    z = s/(A0+C*edge**3)
    for _ in range(3):
        r = z*(A0+C*edge**3+1.5*C*edge**2*z+C*edge*z*z+C*z**3/4)
        z -= (r-s)/(A0+C*(edge+z)**3)
    x = edge+z
    v, av = z/width, A0+C*x**3
    f, fp, fpp = x**3*(B-C*x/4), 3*B*x*x-C*x**3, 6*B*x-3*C*x*x
    gate = v**5*(126-420*v+540*v*v-315*v**3+70*v**4)
    dg = 630*v**4*(1-v)**4/width
    ddg = 2520*v**3*(1-v)**3*(1-2*v)/width**2
    r, rs = R+s+f*gate, 1+(fp*gate+f*dg)/av
    rss = (fpp*gate+2*fp*dg+f*ddg)/av**2-(fp*gate+f*dg)*3*C*x*x/av**3
    hs=ht=hss=hst=htt=0.
    for w,wp,delta,kap,flip in [(a/R,-b/R,.02975,.58,1),(-b/R,-a/R,a*a/(2*(R+b)),.125,-1)]:
        # Exactly zero cap clearance at this ray when s=0.
        dp = s*abs(w)
        u = min(dp/delta,1.)
        antiderivative = delta*(2.5*u**4-3*u**5+u**6)+max(0.,dp-delta)
        angle = (-1 if w>0 else 1)*kap*antiderivative
        g1 = flip*sin(angle)
        g2 = -flip*kap*u**3*(10-15*u+6*u*u)*cos(angle)
        q1 = (R+s)*wp/R
        hs += g1*w
        ht += g1*q1
        hss += g2*w*w
        hst += g2*w*q1+g1*wp/R
        htt += g2*q1*q1-g1*(R+s)*w/R**2
    return r/R, rs/R,-rss/r,hs,ht,hss,hst,htt

def develop(S,corner):
    """Dimensionless curvature integrals retain the near-rim Gram differences."""
    def data(s):
        alpha, ap, K, hs, ht, hss, hst, htt = core(s)
        if corner:
            d = sqrt(K0)*s**1.5
            ht -= 2*d*s/5
            hst -= d
        P = sqrt(1-hs*hs)
        Q = -hs*ht/P
        T = sqrt(alpha*alpha-ht*ht-Q*Q)
        D = hss*(htt+alpha*ap*hs)-(hst-ap*ht/alpha)**2-K*alpha**2*(1-hs*hs-ht*ht/alpha**2)
        curv = -D*alpha**2/(P*T)**3
        return P,Q,T, -ht*hss/(P**3*T),curv,alpha,hs,ht
    def rhs(u,Y):
        theta, F, I, j, E, H = Y
        P,Q,T,omega,curv,alpha,hs,ht = data(S*u)
        c,z = cos(theta),sin(theta)
        return S*omega, P*c, P*z, curv/(K0*S**3), -P*z*j, P*c*j
    sol = solve_ivp(rhs,(0,1),(0,)*6,method='DOP853',rtol=3e-12,atol=1e-16)
    if not sol.success:
        raise RuntimeError(sol.message)
    theta,y,z,j,E,H = sol.y[:,-1]
    P,Q,T,omega,curv,alpha,hs,ht = data(S)
    c,z0 = cos(theta),sin(theta)
    e1,e2 = K0*S**5*E,K0*S**5*H
    # e=(E,H)*K0*S**5 is the true t-derivative minus the rotated target coframe.
    off = P*(c*e1+z0*e2)/alpha
    diag = (2*((c*Q-z0*T)*e1+(z0*Q+c*T)*e2)+e1*e1+e2*e2)/alpha**2
    gram = (hypot(diag,2*off)+abs(diag))/2
    # True axial height is the old corner height along t=0, with its exact zero two-jet.
    height = solve_ivp(lambda u,H:[core(S*u)[3]],(0,1),[0.],method='DOP853',rtol=3e-12,atol=1e-29)
    return S*height.y[0,-1],S*y,S*z,gram
if __name__=="__main__":
    print("s x y z relativeGram rawGram")
    for s in (.0001,.00003,.00001,.000003,.000001):
        made = develop(s,True)
        print(s,*made,develop(s,False)[-1])
