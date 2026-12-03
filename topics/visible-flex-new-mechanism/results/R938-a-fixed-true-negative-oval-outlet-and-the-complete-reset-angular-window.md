# A specified negative shoulder of the terminal oval and the complete angular window restarted on its actual outlet

Fix the original R938 terminal oval, including its material arclength, the vertical cylinder of half-height \(1/200\), and the five numbers
\[
 t_0=2/25,\qquad \delta=10^{-6},\qquad T=24/25,\qquad b=23/25,\qquad r=3/5.
\]
There is a closed rotational reference metric with \(D<2.38\) and reach at least \(1/4\). Its noncircular terminal waist admits an **actual entire negative-curvature shoulder of this same metric**, through the specified cutoff \(t_*=t_0+\delta\). Its two principal curvatures have absolute values below \(4.18<10/D\) there. Restart the integrated Codazzi test on the true shape traces of this entire outlet. For every later station and every nonnegative angular test, even the estimates below using only one half of the mixed-sign second-derivative allowance pass. The remaining positive-curvature annulus with this boundary and a regular pole is a two-dimensional embedding problem. No such nonaxisymmetric closed cap or motion is claimed.

## Fixed meridian and the true full-circle solution up to the cutoff

Use \(dt^2+p(t)^2du^2\), \(0\le u<2\pi\). The upper arclength starts at \(p=1,z=.005\), with \(z'=\sqrt{1-p'^2}\). Set \(p=1+.005t^4\) up to \(t_0\). With \(S_5(x)=10x^3-15x^4+6x^5\), on the next interval prescribe
\[
 p''(t)=.06t^2[1-S_5((t-t_0)/\delta)]^2 .
\]
The starting \(p,p'\) come from the quartic; integrating this polynomial once and twice gives the exact slope and radius. All earlier true labels are retained. Write \(v=p'\), \(q^2=p''/p\), \(c=pv,\ k=v/p\). For the physical orthonormal second form \((\ell,m,n)\), let \(L=p\ell\), \(M=p^2m\). Take the inward normal with positive \(\ell\) at the waist. In the [regular material equations for a vanishing \(q\)](R938-a-true-noncircular-negative-shoulder-crosses-to-a-developed-flat-cone-with-its-normal-tube.md), let \(u=y(x,t)\) follow \(y_t=V=-m/L\), and put \(P=1/L,\ G=L y_x\). Here **\(x\) initially equals the outward normal angle of the waist**, with its origin at a minimum-curvature label. Thus \(P(0,x)=\rho(x)\), \(V(0)=0\), \(G(0)=1\), and
\[
 \rho(x)=.24+\frac{c_e b_e^2}{[b_e^2+(1-b_e^2)\sin^2x]^{3/2}},\quad b_e=.035,\quad 1.189<c_e<1.195 .
\]
The arclength map initially satisfies \(y_x=\rho\). These are the [original oval and its actual normalization](R938-a-strong-negative-window-for-the-original-oval-before-the-first-characteristic-slope.md). We use \(\min\kappa_w>.0291,\ \max\kappa_w<4.143\).

Here is a uniform analytic bound with the declared cutoff width. Set \(\eta=.02,\ A=\eta P,\ F=V^2-(q/\eta)^2 A^2\). The three regular equations are
\[
 A_t=(\eta/G)V_x-cFA,\qquad V_t=(q^2/(\eta G))A_x-(2k+cF)V,\qquad G_t=cFG.                 \tag{1}
\]
No derivative of the cutoff occurs. For the weighted Fourier algebra \(\|f\|_\sigma=\sum_j|\widehat f_j|e^{\sigma |j|}\), use \(\sigma=.016-.023t\). The Fourier coefficients of \(\rho\) are nonnegative: its nonconstant term is a positive constant times \((1-h e^{2ix})^{-3/2}(1-h e^{-2ix})^{-3/2}\), \(h=(1-b_e)/(1+b_e)\). Hence \(\eta\|\rho\|_{.016}\le2\eta\rho(.016i)<1.96\) by \(\sinh(.016)<.01601,\ \sqrt{.035^2-.01601^2}>.0311\).

Throughout the two pieces \(p<1.000001,\ 0<v<.000011,\ c<.000012,\ k<.000012,\ 0\le q^2<.0004\) away from the initial endpoint. Bootstrap \(E=\|A\|_\sigma+\|V\|_\sigma\le2.01,\ \|G-1\|_\sigma\le.001\). The differentiated norm has a contribution at most
\[
 [\max(\eta,q^2/\eta)/(1-.001)-.023]\,(\|A_x\|_\sigma+\|V_x\|_\sigma)\le0 .
\]
The remaining upper derivatives satisfy \(E'\le .000012 E^3+.000024E<.00015\) and \((\|G-1\|_\sigma)'\le .000012 E^2(1.001)<.00005\). From \(t=0\) up to \(t_*\) the resulting bounds are strictly inside the bootstrap. For existence, truncate each right side after the products and invert \(G\) by its convergent geometric series in the ball. Truncation has norm at most one. On every smaller strip the derivative bounds and compactness of bounded Fourier balls into narrower strips give a subsequence converging to (1); continuity of the products gives the equations there. Reflection and half-turn symmetries are retained by the truncation. Uniqueness on smaller strips follows from the difference estimate with a decreasing strip, bounding derivatives of the known fields on a slightly larger strip. Initial periodicity and \(y_x=GP\) persist, since both \((GP)_t\) and \((y_x)_t\) equal \(V_x\).

On \(0<t\le t_0\), \(V=O(t^3)\) from (1) on the real circle, so \(m/q\to0\) at the waist. For \(r_\pm=(1\pm m/q)/L\) the [cooperative characteristic equations](R938-the-actual-noncircular-negative-shoulder-crosses-its-original-minimum-curvature-slope.md) bound both \(v^2+r_\pm^{-2}\) between the squares of the inlet curvature extrema. Initially \(P>0\); on the open quartic segment \(q\) is increasing and \(v<.0291\), so by continuation \(P>0,\ r_\pm>0\), and
\[
 \sqrt{.0291^2-v^2}\le L\le4.143,\quad |m|<q<.0196,\qquad
 |n|=\frac{2p''r_+r_-}{r_++r_-}\le\frac{p''}{\sqrt{.0291^2-v^2}}<.0133 .
\]
On the cutoff the real derivative bounds \(\|A_x\|_\infty,\|V_x\|_\infty\le2.01/(e\sigma)<54\) yield \(|P_t|<55,\ |V_t|<1.1\) from (1), with \(|P|\le 2.01/.02\). At fixed Lagrangian label, \(P\) changes by at most .000055, \(V\) by .0000011. Dividing \(m=-V/P\) then gives, throughout the fixed cutoff,
\[
 .028<L<4.15,\qquad |m|<.020,\qquad |M|<.021,\qquad
 |n|=p|m^2-q^2|/L<.015 .
\]
The shape eigenvalues are bounded by the maximum absolute row sum, less than 4.18. Positivity of \(GP\) makes \(y\) an orientation-preserving periodic change of material coordinate. The initial closed curve and vertical frame extend by the Gauss–Weingarten equations. Equations (1) give exactly Gauss and both Codazzi equations where \(q>0\); the regular equations and the shape extend continuously across \(q=0\). Periodic frame transport retains the initial trivial monodromy and the closed latitude positions. This yields the stated real immersion up to the full outlet. The band is embedded. Let \(Y\) be its horizontal projection. Along a true meridian \(|T-e_z|<.0013,\ |e-e(0)|<.0017\) by \(T_t=nN,\ e_t=mN\). Thus \(|Y-\gamma(u)|<.00011\). The original oval is the planar boundary parallel at radius .24 of a smooth convex ellipse. Its signed planar normal coordinate has a unique foot for distances less than .24 by the positive convex parallels, and the foot arclength differential there has norm at most \(1/(1-.00011\max\kappa_w)<1.001\) on the straight line from \(\gamma(u)\) to \(Y\). Write that foot arclength as \(U(u,t)\). Its tangent differs from \(\gamma'(u)\) by less than .0005. The formula \(dU=\langle dY,e_{\rm foot}\rangle/(1\pm d\kappa_{\rm foot})\) gives \(U_u>.99,\ |U_t|<.002\); also \(Z_t>.998,\ |Z_u|<.002\). Each \(u\mapsto U(u,t)\) is a degree-one diffeomorphism. At a fixed \(U\), \(Z_t-Z_u U_t/U_u>.99\), so the whole band has no repeated point. Reflection gives the disjoint lower band since the upper height increases from .005.

## The actual traces in every angular test

Write \(a=v(t_*)\), \(p_*=p(t_*)\), \(s=t-t_*\). Use the physical \(L(u),M(u)\) on the entire outlet. For \(0\le s\le T\) set
\[
 v=a-(a+b)S(s/T),\quad S(x)=21x^5-35x^6+15x^7,\quad p=p_*+\int_0^s v .
\]
Here \(S'=105x^4(1-x)^2\), \(0<a<.000011,\ 1\le p_*<1.000001\). Integration of \(L_t=m_u+v n,\ M_t=p n_u\) gives the reset test. For \(\int\phi=1,\ \phi\ge0\), introduce \(P_+=\int (D^2\phi)_+=\|D^2\phi\|_{\rm TV}/2\) and
\[
 H(s)=\int_0^s p^{-2},\qquad X(s)=\int_0^s p(y)^{-2}\int_0^y p .
\]
In the positive branch a necessary inequality for the curvature budget \(B\) has left side \(pK/B\). Its right side is \(\int L\phi+H\int M_u\phi+2BX P_++B\,\mathrm{TV}(p)\) by the mixed-sign estimate. When the radial shape is known nonnegative along the interval, the second-derivative allowance can be reduced to \(BX P_+\). Below we use just \(BX P_+\) and discard all the variation allowance, even on a mixed interval. We prove every such test passes with \(B=4\). By half-periodicity it suffices to use the half-turn average of \(\phi\), since this averaging cannot increase \(P_+\).

Put \(\lambda=.028,\ U=4.15\) and let \(\mu\) be the arclength-coordinate mean of \(L\). Fenchel's inequality for the closed outlet curve gives \(1\le\langle\sqrt{L^2+a^2}\rangle\le\mu+a^2/(2\lambda)\), hence \(\mu>.999\). For completeness its unit tangent satisfies \(e_u=-aT+LN\). For almost every direction \(w\) the scalar \(w\cdot e\) takes both signs by closure, so the tangent indicatrix has at least two crossings of the great circle \(w^\perp\). Integrating this crossing count over \(w\in S^2\) gives \(4\int |e_u|\,du\), by parametrizing \(w\) on the normal circle of each tangent; the normal-circle integral of \(|w\cdot e_u|\) is \(4|e_u|\). Thus \(\int |e_u|\ge2\pi\).

Let \(J''=L-\mu\) on a circle of length \(\pi\). Then
\[
 \operatorname{osc}J\le\frac{\pi^2(\mu-\lambda)(U-\mu)}{8(U-\lambda)}<.95\mu .
\]
Indeed the difference of two translates of the periodic Green kernel of \(\partial_u^2\), at separation \(d\) on a circle of length \(P\), is a centered pair of linear ramps of total oscillation \(d(P-d)/P\le P/4\). Its value is uniformly distributed between its extremes. A density \(0\le L-\lambda\le U-\lambda\) of mean \(\mu-\lambda\) maximizes the integral by filling the top fraction \(\alpha=(\mu-\lambda)/(U-\lambda)\); the resulting bound is \(P^2(U-\lambda)\alpha(1-\alpha)/8\). The displayed ratio decreases for \(\mu\ge.999>\sqrt{\lambda U}\). Consequently \(\int L\phi\ge\max(\lambda,\mu-.95\mu P_+)\). The centered-difference formula gives \(\|\phi'\|_1\le2/h+(h/4)\|D^2\phi\|_{\rm TV}\) for every \(h>0\); minimizing gives \(2\sqrt{P_+}\). Mollification covers measure-valued angular second derivatives.

Throughout the positive turn, \(.668<p<1.00002\) and \(p(y)\ge p(z)-.000011\) for \(y<z\), whence \(X>.4999s^2,\ H\le s/.668^2\) for \(s>0\). By Young's inequality the unknown sign of \(H\int M_u\phi\) costs at most \(.1 BX P_++(.021 H)^2/(.1 BX)\); the latter constant is below .012. Minimizing in \(P_+\) gives
\[
 \int L\phi+H\int M_u\phi+BX P_+
 \ge \lambda+(\mu-\lambda)\min(1,.9BX/(.95\mu))-.012
 \ge \min(.987,.016+1.83s^2).
\]
Independently \(-p''/4<.56\) and \(-p''/4<1.71s^2\) for \(s>0\), because \(\max S'=105(2/3)^4(1/3)^2\) and \(x^2(1-x)^2\le1/16\). The strict reset test follows, including \(s=0\) directly.

Reflection gives zero mean of \(M\). Choose its periodic primitive \(S_M\); \(\operatorname{osc}S_M\le(\pi/2).021<.034\). Thus \(H\int M_u\phi\ge-.034 HP_+\). The ratio \(X/H\) is a weighted mean of the increasing function \(y\mapsto\int_0^y p\), hence nondecreasing. At \(s=T\), \(4X-.034H>1.76\) and this lower bound persists afterwards. The same minimization gives an angular floor of at least \(\min(\mu,\lambda+(1-\lambda/\mu)1.76/.95)>.999\). In particular the spherical tail is controlled even while \(H\) diverges at the pole; the pointwise pole follows by its regular round limit.

## The closed reference and the remaining boundary value

After the turn use the cone \(v=-b\), followed by a transition of width \(d=1/250\) and the sphere of radius \(r=3/5\). Write \(\theta_b=\arcsin b,\ c_b=\sqrt{1-b^2}\). The [cone-to-sphere matching prescription](R938-a-finite-negative-entrance-and-a-thick-closed-reference-passing-every-mixed-waist-test.md) is exact: on the transition \(\theta' = S_5(y/d)/r,\ \theta(0)=\theta_b,\ v=-\sin\theta\). The cone ends at radius \(r\cos(\theta_b+d/(2r))+\int_0^d\sin\theta\,dy\). Continue from its far rim by \(\theta'=1/r\) to \(\pi/2\), so the actual sphere closes smoothly. Reflect below the central cylinder. On this entire tail \(|p''|\le1/r<2\), within the reset floor.

Here is a finite rational certificate for the initial reference's positive-turn radius and curvature. It gives an entire-interval bound by monotonicity, with \(\sqrt{1-v^2}\le1-v^2/2\) for the upper height. In the code \(P,Z\) are envelopes for all \(0\le a\le11/10^6\).

~~~python
from fractions import Fraction as Q
b,T,e=Q(23,25),Q(24,25),Q(11,10**6)
S=[0,0,0,0,0,21,-35,15]
def val(c,x): return sum(v*x**i for i,v in enumerate(c))
def integ(c,x): return sum(v*x**(i+1)/(i+1) for i,v in enumerate(c))
S2=[sum(S[i]*S[j] for i in range(8) for j in range(8) if i+j==k) for k in range(15)]
def Z(x): return Q(86,1000)+T*(x-b*b*integ(S2,x)/2+b*e*integ(S,x))
def P(x): return Q(1000001,10**6)+T*(e*x-b*integ(S,x))
for j in range(256):
    lo,hi=Q(j,256),Q(j+1,256)
    pm=P(lo)+e*T*(hi-lo)
    assert pm**2+Z(hi)**2<Q(119,100)**2
    u=min(hi,max(lo,Q(2,3)))
    ds=105*u**4*(1-u)**2
    vmax=max(e,b*val(S,hi))
    assert ((b+e)*ds)**2<16*T*T*(1-vmax*vmax)
assert Z(Q(1))<Q(936,1000)
~~~

The entrance has \(p<1.000001,z<.086\), the turn ends at \(.668<p_e<.670\), and \(z_e>.73\) by \(\sqrt{1-v^2}\ge1-v^2,\ \int_0^1 S^2\le\int_0^1S=3/8\). With \(k_b=c_b/b<.427\), the pole height is bounded by
\[
 z_P\le z_e+k_b p_e-(1-b)r/b+d(k_b/2+c_b)<1.174.
\]
The sphere center is positive since \(z_e>.73\), the cone adds at least \(.42(.668-r c_b-.004)>.17\), and \(r<.61\). Norm on the spherical piece is maximal at its pole. Every transition point is within distance \(d\) of its spherical end; the cone's norm maximum is at an endpoint. Thus \(D=2\max\sqrt{p^2+z^2}<2.38\). Both reference principal curvatures are below 4 in absolute value: the displayed certificate controls \(|\theta'|\), and the circumferential bound on the rounded cone is \(c_b/(rc_b-d/2)<2\) (before it use \(1/.668\)). The signed parallels \(p_d=p+d\cos\theta,\ z_d=z+d\sin\theta\) for \(|d|<1/4\) have \(z'_d=\cos\theta(1+d\theta')>0\) and \((\partial p_d/\partial d)_{z_d}=1/\cos\theta>0\). At each upper height above the cylinder the admissible signed offsets form the interval \(z\le z_P+d\); its possible tip is a single axis point. The cylinder and reflected lower piece occupy their respective heights, giving the full initial normal tube.

The negative outlet is registered by the actual map \(y(x,t_*)\), full position/frame, and \(L,M,n\), not just by scalar kernel estimates. This reference has one specific spherical meridian. Transplanting a positive end previously computed for a different \(p\) would change its intrinsic metric. A genuinely constructive next boundary-value solve can use this inlet and a regular disk of this reference's radius, making the disk pose and admissible disk shape part of the one stationary problem. It must match the entire position and normal and the three shape traces, solve pointwise Gauss and Codazzi on the positive region, and check the resulting full-cap thickness. The [waist witness](R938-a-thick-closed-source-and-the-true-boundary-of-an-exact-moving-polar-disk.md) is conditional on completing the original registered motion; it would give material ratio larger than \(.718175/2.38>.3017\).
