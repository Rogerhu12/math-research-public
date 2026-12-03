# A broad fixed polar receiver pays all the projected moments of the moving hairpin

There is a new fixed smooth material sphere and a smooth family of registered **whole-sphere normal fields** for the closed planar hairpins. They pay the three orders of the projected parallel-area identity, including the actual changing area enclosed by each waist. Their tangent-plane isometries have the true periodic cylindrical waist differential and the true round polar differential on open sets. One explicitly given scalar equation on the intervening annulus remains. We give its complete linearization with fixed ends, and an independent integral for the defect in the developed physical position. We do not have a solution of that equation or a thickness or diameter certificate for a full spatial sphere.

## Fixed material and the maps at both ends

Use the periodic plane curves $\gamma_\lambda$, $d=2.56$, period $2d$, from [the hairpin belt](R938-a-periodic-shared-metric-hairpin-belt-and-two-closed-polar-receivers-preserve-all-intrinsic-distances-of-the-belt.md). Take their exact cylindrical continuation $X=\gamma_\lambda(x)+t e_z$, $|t|\le .18$, as a **new** starting material. No finite positive-$\varepsilon$ shoulder is used. Its metric is $dt^2+dx^2$; its two registrations and all their derivatives are exact at all phases. The strengthened [two-tip bound](R938-one-Gauss-map-torsion-equation-and-an-exact-flat-ruling-solution-for-the-registered-hairpin-cap.md) exceeds $.828$ on this cylinder as well, since the labelled waist curves are unchanged. Put $R=d/\pi\in(.814,.816)$ and $u=x/R$ of period $2\pi$. Orient $u$ so that the outward normal longitude $\alpha$ increases. Write $u=\alpha+A_0(\alpha,\lambda)$ for its inverse on the waist, with compatible lifts at a mirror. The smooth $A_0$ is $\pi$-periodic and $1+(A_0)_\alpha>0$. All these statements are uniform on the compact phase interval although the inverse derivative can be large.

Measure $s$ upwards from the end of the solved cylinder. The new upper metric is $ds^2+p(s)^2du^2$. Reflect it for the other half. Choose a fixed smooth nondecreasing step $S$ on $[0,1]$, flat at its ends, with $S(1-z)=1-S(z)$, $\|S'\|_\infty<1.15$. For example, convolve the indicator of $[.05,.95]$ with a nonnegative even smooth kernel of radius $.02$, normalize its integral to one and take its primitive. Write $v=-p'$.

* On the first interval of length $.32$, let $z=s/.32$, $p=R+\delta S(z)(1-S(z))$. Choose one fixed $\delta>0$ small as specified below. This interval contains open true cylinders at its ends.
* A pulse of length $2l+m$ raises $v$ from $0$ to $a= .58$ by $aS$, holds it there, and returns it to zero by $a(1-S)$, with $l=.08$ on each ramp and $m=.10$ between them. Integrate $p'=-v$. Its final value is $p_m=R-a(l+m)>.709$.
* Hold $p=p_m$ for length $.90$. Use a second pulse with $v_2(\sigma)=-v_1(2l+m-\sigma)$. It restores $p=R$ and $p_2(\sigma)=p_1(2l+m-\sigma)$.
* At that end use $p=R\cos(\zeta/R)$ with $\zeta(0)=0$, $\zeta'=S(s/.04)$ for the first $.04$, and $\zeta'=1$ afterwards until $\zeta=\pi R/2$. The entire final open cap is a smooth piece of a genuine round sphere of radius $R$. At its actual pole $p'=-1$ with the round polar jet.

The material has $|K|<12$ for small $\delta$: the large ramps have $|v'|/p< .58(1.15)/(.08\cdot .709)<12$ and the final transition has $|K|\le R^{-2}+1.15\tan(.04/R)/(.04R)<4$. The upper material area including its half cylinder is less than $13.8$. Bound the pieces by $2\pi[.18R+.32(R+\delta/4)+.52R+.90p_m+.04R+R^2]$ and use $R<.816$. In particular the intrinsic area already fits the earlier necessary whole-sphere bound $107\pi(2.50)^2/75$. This is an area test only.

The upper receiver cannot shorten a path through the cylinder. Up to distance $\pi R/2$ from the seam one has $p(s)\ge R\cos(s/R)$. This is immediate on the expanding entrance and when $\cos(s/R)\le0$. On $[.32,.40]$ the possible drop $.58(.08)$ is smaller than $R(1-\cos(.32/R))$. On $[.40,.44]$ use $.58(.12)<R(1-\cos(.40/R))$. Between $.44$ and $\pi R/2$ use $R-p\le .58(.18)<R(1-\cos(.44/R))$. The map into the standard round hemisphere with radial distance $\min(s,\pi R/2)$ and fixed $u$ is 1-Lipschitz. The original shorter boundary arc is the round-hemisphere distance. Replacement of excursions gives the statement for all pairs on the retained cylinder.

## Exact elimination of the entire Gaussian area equation

Let $u=\alpha+A(s,\alpha)$ with $1+A_\alpha>0$ and period $\pi$ for $A$. Define
\[
 P(s,\alpha)=\int_0^s v'(\sigma) A(\sigma,\alpha)\,d\sigma,\qquad
 Y=v+P_\alpha,\qquad \phi=vA-P .
\]
The integration constants have been chosen on the true cylindrical inlet, where $v=0,\ P=0,\ Y=0$ and $\phi=0$. Indeed
\[
 Y_s=v'(1+A_\alpha),\quad
 \phi_\alpha=v(1+A_\alpha)-Y,\quad
 \phi_s=v A_s .
\]
They solve all the equal-curvature and parallel-connection equations of the [registered normal construction](R938-one-Gauss-map-torsion-equation-and-an-exact-flat-ruling-solution-for-the-registered-hairpin-cap.md) exactly. In particular, setting $A=P=0$ before the round piece gives its actual normal and its unique registered tangent-plane isometries. The physical translation of that cap is free.

Here are such functions for the whole family. Set
\[
 g(\alpha)=\frac{2\cos(2\alpha)}{1+\cos^2(2\alpha)},\qquad
 h_\alpha=g,\quad \langle h\rangle=0.
\]
The circle averages are $\langle g\rangle=0,\ \langle g^2\rangle=1/\sqrt2$: use $4[(1+\cos^2)^{-1}-(1+\cos^2)^{-2}]$ for the square and integrate the two terms. In particular $|g|\le1$. Write $b_0=.64$.

On the $.32$ entry take $A=(1-S)A_0+S b_0h$. It is a convex combination of increasing degree-one registrations. At its right end $P=0$: $\int v'=0$ and $\int v'S=-\int vS_s=0$, the last integrand being odd about the midpoint. The entire entry has $|Y|<.01$ for sufficiently small fixed $\delta$ by compactness of the true $A_0$ family. Only its signed Gaussian field is used after leaving the initial true cylindrical opening.

On the first pulse take $A=k h$ with $k=b_0$ on the up-ramp, $k=-b_0$ on the down-ramp, and a smooth interpolation on the intervening constant $v$. Thus $P=G(s)h$, $G' =v'k$ and $G_*=2ab_0=.7424$ on the long middle interval. On the reverse pulse use $k_2(\sigma)=-k_1(2l+m-\sigma)$. Then $G_2(\sigma)=G_1(2l+m-\sigma)$ and $G$ returns to zero. At the end of this second pulse $A=-b_0h$. Keep $p=R$ for an **additional $.02$ flat interval** on which $k$ goes smoothly from $-b_0$ to zero, with flat endpoint jets. Since $P=v=0$, its projected horizontal area is zero. Its area adds less than $.103$ to the preceding separate estimate; using the displayed upper bounds including this interval still gives less than $13.8$. The polar transition follows. Throughout the pulses $|Y|\le a(1+b_0)<.952$: while $v$ goes down, $G=b_0(2a-v)$, and the bound follows at both endpoints. The negative reverse pulse obeys the same absolute bound.

On the $.90$ section choose $k=k_{\rm odd}+\tau_\lambda\eta$. The smooth odd part about the section midpoint starts from the constant $-b_0$ and ends at $b_0$, supported in the two edge strips of width $.04$. Take $0\le\eta\le1$ supported away from those strips, equal to one on a central subinterval of length $.70$, and flat off its support. Then $1+A_\alpha\ge1-.72$ if $|\tau_\lambda|\le.72$. Also $|Y|=|G_*g|<.743$ there. The map is a fully smooth normal on the half sphere, including the finite cylinder and the regular pole, and agrees with the horizontal genuine Gauss map near the waist.

## The full vector moment and the other two Steiner coefficients

With $N=(\sqrt{1-Y^2}\cos\alpha,\sqrt{1-Y^2}\sin\alpha,Y)$ the horizontal components of $\int N\,dA$ vanish by the half-turn. The exact vertical component is
\[
 \int N_z\,dA=\pi R^2+\int p(s)\int_0^{2\pi}P_\alpha A_\alpha\,d\alpha\,ds .
\]
This follows from $dA=p(1+A_\alpha)d\alpha\,ds$ and $\int pv\,ds=R^2/2$. The two pulses cancel in the second term since $p,G$ reverse unchanged and $k$ reverses sign. The contribution of $k_{\rm odd}$ vanishes. The contribution $C_\lambda$ of the $.32$ entry has $\sup_\lambda|C_\lambda|<.005$ after decreasing the fixed $\delta>0$: $A,A_\alpha$ are uniformly bounded and $P_\alpha=O(\delta)$ uniformly. The middle interval therefore changes the total by
\[
 \tau_\lambda\, 2\pi p_mG_*\,\langle g^2\rangle\int\eta\,ds .
\]
At $|\tau_\lambda|=.72$ the magnitude is greater than $1.17$, by the values above. The actual signed enclosed waist area $A_\lambda^{\rm waist}$ satisfies
\[
 .25(2d)-\pi(.25)^2\le A_\lambda^{\rm waist}\le \pi R^2 .
\]
The upper inequality is the planar isoperimetric inequality. The lower follows from the nonnegative area of the inner parallel body: the entire strictly convex closed oval has curvature $<3.96$, so its inward offset at $.25$ is a convex regular curve. The difference between $\pi R^2$ and this interval is at most $1.01$. Thus the unique $\tau_\lambda$ that pays the actual area is strictly inside $[-.72,.72]$, smoothly for every phase. Fix $\delta$ once, also requiring the earlier curvature and area margins; it is never changed in a refinement.

All three projected moments actually hold as vector identities. If $\mathcal E$ is the normalized parallel isometry and $D=\mathcal E^{-1}dN$, ordinary world divergence gives $\operatorname{div}_g\mathcal E=-(\operatorname{tr}D)N$ by tracing the normal derivative in an orthonormal source frame. This requires no symmetry of $D$. The divergence theorem on the entire upper piece thus fixes $\int (\operatorname{tr}D)N\,dA=2d\, e_z$ from the true outward conormal at the lower waist. Finally $\int K N\,dA=\pi e_z$: on the chart use $K\,dA=Y_s\,d\alpha\,ds$ and integrate in $Y$ between 0 and 1 at each $\alpha$. The horizontal components vanish and $\int_0^{2\pi}\int_0^1 Y\,dY\,d\alpha=\pi$. These exact identities include the stationary physical waist and round pole, and distinguish this fixed receiver from the previous narrow excluded one.

## What remains to solve, and how to measure the true physical error

Let $r=\sqrt{1-Y^2}$ and set
\[
 L=r\cos\phi+(P_{\alpha\alpha}/r)\sin\phi,\quad
 M=-r\sin\phi+(P_{\alpha\alpha}/r)\cos\phi .
\]
The whole free-annulus equation is the one scalar
\[
 {\cal T}=pL A_s-p(1+A_\alpha)^2v'\sin\phi/r+M=0 .
\]
It vanishes identically on each true unmodified cylindrical end and on the true polar open set. A nonconstant relabelling on an intrinsically flat strip generally has nonzero $\mathcal T$; the displayed moment calibration does not remove it. Controls $\xi=\delta A$ keep the entire angular seam if $\xi$ is supported away from the ends and $\int v'\xi\,ds=0$ as a function of $\alpha$. Put $P_1=\int v'\xi,\ y_1=(P_1)_\alpha,\ \phi_1=v\xi-P_1,\ r_1=-Y y_1/r$, and $w=P_{\alpha\alpha}/r$, $w_1=(P_1)_{\alpha\alpha}/r-wr_1/r$. The full derivative at any such field is
\[
\begin{split}
 L_1&=r_1\cos\phi+w_1\sin\phi+M\phi_1,\qquad
 M_1=-r_1\sin\phi+w_1\cos\phi-L\phi_1,\\
 {\cal T}_1&=pL\xi_s+pL_1A_s+M_1
 -pv'\left[2(1+A_\alpha)\xi_\alpha\sin\phi/r
 +(1+A_\alpha)^2(\cos\phi\,\phi_1/r-\sin\phi\,r_1/r^2)\right].
\end{split}
\]
The derivative of the calibrated scalar area is $\int p\int[(P_1)_\alpha A_\alpha+P_\alpha\xi_\alpha]$. One extra interior scalar can restore that area when its coefficient is nonzero, as it is at the field above.

For all smooth controls in the chart, integrate the **actual** world meridian at fixed original material $u$: $X(s,u)=\gamma_\lambda(Ru)+.18e_z+\int_0^s f(b,u)\,db$, where $f$ is the registered radial tangent. From $X_u-p e=0$ at the inlet,
\[
 \partial_s(X_u-p e)=f_u-(p e)_s
             =-\frac{{\cal T}}{1+A_\alpha}\,N .
\]
Indeed its normal component is $-M/(1+A_\alpha)+p[Y_s\sin\phi/r-A_sL/(1+A_\alpha)]$, which equals $-\mathcal T/(1+A_\alpha)$. Equivalently the physical defect is
\[
                p e-X_u=\int_0^s\frac{{\cal T}}{1+A_\alpha}\,N\,db .
\]
All integrands are evaluated at the unique $\alpha(b,u)$ with $u=\alpha+A(b,\alpha)$. A zero terminal vector integral at every $u$ makes the developed endpoint circle equal to the prescribed round one up to a single translation, so the actual round disk can be attached with its full jets if the residual vanishes in an open seam collar. The numerator is an actual angular position error, and hence bounds the three entries of the relative Gram matrix after division by $p$ where $p>0$. The vector period for one full angular circuit vanishes since all fields and the initial $\gamma_\lambda$ are periodic. This formulation has a genuine central and polar physical anchor. The variable-width positive and negative curvature strata, the remaining scalar residual on the intervening full annulus, and bounds on physical principal curvatures, normal tubes and diameter still have to be treated for any complete spatial solution.


## The calibrated seed cannot be frozen on the long flat section

Whenever $p=p_m$ on an interval and $\mathcal T=0$, $P,Y,\phi,L,M$ are independent of $s$. While $r>0$, one has $L^2+M^2=r^2+(P_{\alpha\alpha}/r)^2>0$. Hence a regular solution in this longitude chart requires $L\ne0$, and it obeys exactly
\[
       A(s,\alpha)=A_{\rm in}(\alpha)
            -(s-s_{\rm in})\,M(\alpha)/(p_m L(\alpha)).
\]
This is the straight ruling of the real developable surface. In particular its area contribution uses the arithmetic mean of the two actual end densities. Holding the seed's opposite end densities fixed makes its extra integrated area on this section zero.

There is even a finite focal obstruction at its specific incoming longitude $\alpha=0$. There $g=1$, $g'=g''=0$, $h=0$, $Y=G_*$, $\phi=0$, and $P=G_*h$. Thus $M=0$, $L=r>0$ and $M_\alpha/L=G_*$ by differentiating $M$. The forced angular density there is $1+A_\alpha=1-b_0-(s-s_{\rm in})G_*/p_m$. It vanishes after $(1-b_0)p_m/G_*<.346$ within the section of length $.90$. Since $|N_\alpha|=r>0$, the physical $|N_u|$ diverges when approaching that longitude from the regular side. This excludes every smooth continuation that keeps this particular incoming $A,P$. Varying the first pulse changes both functions, while leaving the prescribed material $p(s)$ fixed.

On every genuine isometric embedded completion of this one rotational material the changing waist alone would ensure noncongruence. The connected isometry group of the metric sphere is the latitude circle. Indeed the nonconstant $K(s)$ has a regular latitude point; at that point the connected stabilizer fixes the nonzero gradient and hence has trivial oriented tangent action, while the orbit dimension is at most one by preservation of $K$. The given circle action therefore exhausts the identity component. Its two fixed points are the two poles; any isometry permutes that unordered pair. The set of points equidistant from the poles is precisely the central waist by unit radial arclength and north-south symmetry. The initial waist has minimum curvature $1/2$ while the terminal one has curvature below $.022$ on the true outer constant arc. These unlabelled plane curves cannot be congruent. If both whole spatial surfaces were embedded and congruent, the induced intrinsic isometry would carry waist to waist, a contradiction; compactness of the rigid registration gives a strictly positive image distance.
