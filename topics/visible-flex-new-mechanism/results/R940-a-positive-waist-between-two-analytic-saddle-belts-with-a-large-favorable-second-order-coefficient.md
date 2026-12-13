# A positive waist between two analytic saddle belts with a large positive quadratic fourth harmonic

**Proved.** There are smooth rotational reference spheres with all the following properties.

* The equatorial mirror is a geodesic of length $2\pi$. The diameter is below $2.13$ and reach exceeds $.218$.
* On each hemisphere the curvature is positive, then negative on a single interval, then positive to the pole. Both zeros are simple. The profile is analytic on the entire negative interval and a positive collar on each side, is analytic close to the waist, and has an exact ellipsoidal end.
* In the variables of the [embedding jet](R940-the-quadratic-fourth-harmonic-of-the-planar-waist-and-the-complete-second-order-embedding-jet.md), the scalar geometric equation $y''=j^2 B y$ with even waist and regular pole has a single resonant integer frequency $j\ge1$, namely $j=2$. That resonance has a transverse control in the terminal positive interval. With odd waist there are no resonant positive integer frequencies. The full negative belt has the high-frequency determinant bound in (7) below.
* The negative optical length is $2\gamma$ with $\gamma/\pi=7\sqrt5/100$. The unshifted and the shifted arithmetic gaps both hold.
* The coefficient $C$ in the [second-order embedding formula](R940-the-quadratic-fourth-harmonic-of-the-planar-waist-and-the-complete-second-order-embedding-jet.md) is greater than $.73$. Thus a pure first-order second mode $c_1=e$ in the planar normal-angle speed gives a smooth isometric embedding jet of the entire sphere with $c_2=C e^2$ through second order. This is the direction of change required by the [large waist harmonic inequalities](R940-the-second-and-fourth-speed-harmonics-required-for-a-thirty-percent-waist.md).

The claims concern the reference, linear equations and second-order jet. In particular, the coefficient alone does not imply a prescribed finite displacement. The actual curvature on the waist of a finite solution must also be checked, including the meridian rate.

## A block calculation

Use $f''=Bf$, $f(0)=1$, $p=f'$ with $p(0)=0$, and height $z=\int_0^x f^{-2}$. We first compute on three constant intervals, and then smooth the two transitions, preserving the resonance and optical length. Put
$$
   a=21/10,\qquad E=173/100,\qquad b=7/10,\qquad \tau=2\gamma,
   \qquad x_1=\log(E)/a,\quad x_2=x_1+\tau/b .
$$
The successive values of $B$ are $a^2,-b^2,q^2$. To find the last one, propagate $\phi''=4B\phi$ from $(\phi,\phi')=(1,0)$ to $x_2$ and set
$$
                        q=-\phi'(x_2)/(2\phi(x_2)).                       \tag{1}
$$
For the fourth mode take $(Y,Y')=(1,-4q)$ at $x_2$ and transfer it back to $0$.

Here and below the numerical inequalities on this block reference can be reproduced by the [integer interval calculation](../scripts/r940_bound_the_positive_waist_reference_and_its_quadratic_fourth_harmonic.js), with Node and no options. For the solution pair at frequency $j$ use on the first block the matrix
$$
       \begin{pmatrix}H_j&S_j/(ja)\\ja S_j&H_j\end{pmatrix},
       \qquad H_j=(E^j+E^{-j})/2,\quad S_j=(E^j-E^{-j})/2.
$$
On the second use
$$
            \begin{pmatrix}\cos(j\tau)&\sin(j\tau)/(jb)\\
                          -jb\sin(j\tau)&\cos(j\tau)\end{pmatrix}.
$$
Inverses reverse the off-diagonal signs. These give
$$
 \begin{array}{c|rr}
    &x_1&x_2\\ \hline
 f &1.15401734&2.07787163\\
 p &1.20956358&-.00218473\\
 \phi &1.66351205&3.03739034\\
 \phi' &5.58342940&-4.30303232\\
 Y&-1.42266620&1\\
 Y'&-.00390802&-4q
 \end{array}
$$
with absolute errors less than $10^{-8}$ for the rounded entries. In particular
$$
       .708343650<q<.708343651,\qquad
                52.83775458<Y'(0)<52.83775459 .
$$
For $Q_B=Y'(f^2+5p^2/B)-16fpY$ the changes within the two blocks are $-21.07601641$ and $-43.98703007$ within $10^{-8}$. In the formula
$$
       C=\frac{a^2\Delta Q_{a^2}+J\,\Delta Q_{-b^2}}{8Y'(0)},\qquad
       J=-b^2\phi(x_1)^2-\phi'(x_1)^2/4,
$$
we have $-9.14963442<J<-9.14963441$. Thus
$$
                         .732241591<C<.732241592.                           \tag{2}
$$

The script uses integer intervals at scale $10^{36}$. It bounds $\pi$ by $16\arctan(1/5)-4\arctan(1/239)$, with 30 terms of each alternating series and the next term as error bound. For sine and cosine of $0<\tau<1$ use 16 terms each and again the next terms, then double twice. Products and reciprocal endpoints are rounded outwards. Square roots use the integer floor of the root at the same scale and add one unit at the upper end.

## Geometry

At $x_2$ let $F=f(x_2)$, $P=p(x_2)$ and
$$
 Z=\frac{S_1}{aH_1}+\frac{\sin\tau}{bH_1F},\qquad
 R=(F^2-P^2/q^2)^{-1/2},\qquad M=R^2/q,\qquad z_c=Z-\frac{P M}{q F}.
$$
The value of $Z$ follows by integrating $1/f^2$ on the blocks, or by the unit Wronskian formula. The cap from there has meridian $(R\cos v,z_c+M\sin v)$, beginning at $\sin v=P/(qF)$. The same interval arithmetic gives
$$
       .7335<Z<.7337,\quad .4812<R<.4813,\quad .3269<M<.3270,\quad
                 .7340<z_c<.7341.
$$
The squared radius from the origin on this cap increases with $\sin v$ since $z_c M+M^2-R^2>.115$. Its maximum radius is $z_c+M<1.062$.

Before the cap the squared radius has derivative $2(z-p/f)/f^2$. On the first block $z-p/f=(1/a-a)\tanh(ax)\le0$. On the second, $z-p/f$ increases since its derivative is $(1+p^2)/f^2-B$. Thus the maximum radius on the first two blocks is attained at $0$ or $x_2$. The whole radius bound is consequently below $1.062$.

The two principal rates have magnitudes $f/\sqrt{1+p^2}$ and $|B|f^3/(1+p^2)^{3/2}$. On the first block $a>1$ gives $f/\sqrt{1+p^2}\le1$. On the second block
$$
          f\le\sqrt{H_1^2+a^2 S_1^2/b^2}<2.078,\qquad
                 b^2(2.078)^3<4.40 .
$$
On the ellipsoid the maximum absolute rate is at most $R/M^2=q^2/R^3<4.502$. These estimates have slack for a rate bound of $4.55$ after smoothing. In particular at either transition the two one-sided bounds hold, and any value of $B$ between the two limits also satisfies the rate bound at that point.

For any smooth profile with these strict bounds, positive $f$ and a regular ellipsoidal end, the signed normal layers through distance $.219$ are embedded and disjoint. Indeed their meridians still have strictly increasing height and positive radius off the poles by the two rate bounds. At fixed height and fixed longitude, differentiation of radius with respect to the normal offset gives $\sqrt{1+p^2}>0$ for the corresponding base point. The interval of heights between the layer poles increases strictly with the offset. This proves the claimed disjointness, including the poles, and implies reach at least $.219$ by nearest-point normality.

## Smoothing with fixed optical length

Let $n$ be a sufficiently large integer and set
$$
 I_n=\int_0^1\sqrt{1-(2u-1)^{2n}}\,du,\qquad
 L_n=\frac{2\gamma}{b I_n},\qquad u=(x-x_1)/L_n .
$$
On $0\le u\le1$ take
$$
                         B=b^2((2u-1)^{2n}-1).                             \tag{3}
$$
Use the same polynomial for a positive collar of width $n^{-2}$ in $u$ at each end. On the next width $n^{-2}$ interpolate with a smooth cutoff between this formula and $a^2$ on the left or $q^2$ on the right, equal to the respective formulas near the two endpoints. Take those constant values on the rest of the half-line. This has simple zeros and the desired negative optical length. Since $I_n\to1$ and the polynomial on the positive collars is $O(1/n)$, the coefficients converge in $L^1$ on compact intervals to the block data, uniformly for $q$ near (1). The same holds for their $q$ derivatives.

At the end of the right transition, impose $\phi'+2q\phi=0$. The derivative of this scalar expression in $q$ tends to $2\phi(x_2)>6$ by ordinary differential equation dependence. Hence there are tuned $q$ tending to (1). Formula (1) of the [embedding jet](R940-the-quadratic-fourth-harmonic-of-the-planar-waist-and-the-complete-second-order-embedding-jet.md) and its convergence statement after (4) preserve $C>.73$. The radius and rate estimates above persist. In detail $f,p,z$ converge uniformly on compact intervals, the cap parameters converge, and the only extra rate values needing a check arise in shrinking neighborhoods of the joins. In those neighborhoods $B$ lies between the limiting constants on the adjacent blocks up to $o(1)$. Away from these neighborhoods the convergence of $B$ is uniform, for example after excluding distances $n^{-1/2}$ from the two zeros of (3). We fix one such $n$ with strict bounds and allow further sufficiently small smooth changes.

## Two arithmetic conditions

Write $x_-,x_+$ for the simple zeros, and $x_m$ for the optical midpoint. On each half of the negative interval, increasing toward the adjacent positive region, use $x=\psi_i(t)$ given by
$$
 B(\psi_i(t))\psi_i'(t)^2=t,\qquad
         \psi_i(0)=x_i,\qquad \psi_i(-d)=x_m,\qquad d=(3\gamma/2)^{2/3},
$$
where $i=-,+$. These are analytic coordinates through their respective zeros. Indeed $2|t|^{3/2}/3$ equals the integral of $\sqrt{|B|}$ from the zero in absolute value, which factors there as distance to the power $3/2$ times a positive analytic function. Put
$$
       V_i=-\tfrac12\{\psi_i,t\},\qquad
       C_{\rm ph}=\tfrac14\sum_{i=-,+}\int_{-d}^0 V_i(t)\frac{dt}{\sqrt{-t}}.
$$
Braces denote the Schwarzian derivative $h'''/h'-\tfrac32(h''/h')^2$. Let $\alpha=\gamma/\pi$, $P_0(z)=2000z^2-49$. We may impose
$$
         C_{\rm ph}+\frac5{72\gamma}
               \ \notin\ \left\{-\frac{\pi k}{16P_0'(\alpha)}
                                      \ \middle|\ k\in\mathbb Z\right\}.     \tag{4}
$$
In fact take a diffeomorphism $\chi$ which near the entire negative interval and both zeros equals
$$
               \chi(x)=x+\rho(x-x_-)(x-x_m)(x-x_+)
$$
and smoothly cut the added term off within the positive regions. Set $\widetilde B(\chi(x))=B(x)/\chi'(x)^2$. This preserves every optical length in the transformed interval. Continue to tune $q$ beyond the support of the change to preserve the resonance. Here the cutoff for $\chi$ may be confined to the first polynomial collars, so the right transition supplying the $q$ control is unchanged. The new $\psi_i$ are $\chi\circ\psi_i$. By the composition rule for the Schwarzian, the derivative of $V_i$ at $\rho=0$ is $-3(\psi_i')^2$. The derivative of $C_{\rm ph}$ is strictly negative. This proves (4) for a choice arbitrarily close to the first profile. The choice preserves the earlier strict bounds.

For the rotation coefficients $a_i=-\psi_i''/(2\psi_i')$ the other shifted condition of the [full negative belt](R940-a-full-negative-belt-between-two-independent-positive-ends.md) is the same one. Indeed logarithmic differentiation gives $a_i=-1/(4t)+(B'/4B)(\psi_i)\psi_i'$. At $-d$ the two derivatives $\psi_i'$ are opposite and $a_-+a_+=1/(2d)$. Therefore the shift $C_{\rm ph}+(a_-+a_+)/(2\sqrt d)-7/(72\gamma)$ equals $C_{\rm ph}+5/(72\gamma)$.

The unshifted phases $\sin(2j\gamma),\cos(2j\gamma)$ have absolute values at least $c/j$ for positive integer $j$, with some $c>0$. Indeed the distance of $4j\alpha$ to an integer has this lower bound by evaluating $16j^2P_0$ at that integer divided by $4j$. The value is a nonzero integer and $P_0'$ is bounded near $\alpha$. The same proof works for $\sin(j\gamma)$ and $\cos(j\gamma)$.

## High-frequency geometric determinant

We include the shifted calculation to specify the normalization and the sign of (4). For either initial parity at the waist use the solution from the left with that boundary condition. From the right use the solution decaying in the cap. In each of the two coordinates above, division of $y(\psi_i(t))$ by $\sqrt{|\psi_i'(t)|}$ reduces the equation $y''=j^2 B y$ to
$$
                      w''=(j^2t+V_i)w.                                   \tag{5}
$$
At a fixed sufficiently small $T_i>0$ the incoming solution from the positive end has $-w'/w$ between $c j$ and $C_0 j$ for all sufficiently large $j$. To see this, moving inward from an end, choose the solution positive with nonnegative derivative in the inward direction. The even, odd and decaying data have this property, with the odd solution initially zero and positive immediately after. On a fixed compact interval of positive $B$ immediately before the station, bounded below and above by $b_1^2,b_2^2>0$, comparison of the inward logarithmic derivative with the two constant-coefficient equations bounds it between $j b_1\tanh(j b_1 l)$ and $j b_2\coth(j b_2 l)$ at distance $l$. This follows by subtracting the Riccati equations, using zero and infinite entering slopes for the comparison. The coordinate change has fixed derivatives. These bounds also hold under sufficiently small changes on a compact interval strictly inside the positive region.

At the midpoint use the pair consisting of $(-B)^{1/4}y$ and its inward optical derivative divided by $j$, the inward optical coordinate being $s=2(-t)^{3/2}/3$. For each side normalize by a nonzero scalar. Then this pair is
$$
 \left(\sin\omega-\frac{d_i}j\cos\omega,\quad
       \cos\omega+\frac{d_i}j\sin\omega\right)+o(1/j),\quad
 \omega=j\gamma+\pi/4,\qquad
 d_i=\frac5{72\gamma}+\frac12\int_{-d}^0 V_i(t)\frac{dt}{\sqrt{-t}}.         \tag{6}
$$

Here are details. Use the Airy estimates of the [alternating-height reference](R940-a-waist-resonance-with-alternating-heights-and-two-arithmetic-gaps-on-a-thick-Airy-sphere.md) and the [Airy inverse](R940-a-thick-Airy-sphere-with-two-simultaneous-arithmetic-gaps-and-a-bounded-geometric-Green-operator.md). For clarity take the fundamental pair
$$
 A_j(t)=\sqrt\pi j^{1/6}\operatorname{Ai}(j^{2/3}t),\qquad
 D_j(t)=\sqrt\pi j^{1/6}\operatorname{Bi}(j^{2/3}t)
$$
with Wronskian $j$. At $T_i$ the homogeneous data can be normalized as $A_j+\ell_j D_j$, with $|\ell_j|\le C_0\exp(-2j\Phi(T_i))$, $\Phi(t)=2(t_+)^{3/2}/3$, by the opposite signs of the logarithmic derivatives for the growing solution and the incoming data. Variation of constants to the left gives
$$
 w(t)=A_j(t)+\ell_jD_j(t)+\frac1j\int_t^{T_i}
      [A_j(t)D_j(v)-D_j(t)A_j(v)]V_i(v)w(v)\,dv.
$$
The two Airy solutions have absolute values bounded by $C_0 W_j(t)e^{\mp j\Phi(t)}$ respectively, $W_j=(|t|+j^{-2/3})^{-1/4}$. The derivatives have the corresponding bounds with $W_j$ replaced by $j/W_j$. Thus in the weighted supremum norm with divisor $W_j e^{-j\Phi}$ the integral has operator bound $O(1/j)$, since $\int W_j^2$ is bounded. The same estimates give the derivative error with the indicated derivative weight. At $-d$ the pair of value and derivative has $A_j$ coefficient $1+O(1/j)$ and $D_j$ coefficient
$$
            -\frac1{2j}\int_{-d}^0 V_i(t)\frac{dt}{\sqrt{-t}}+o(1/j).
$$
Indeed the integral of $A_j V_i w$ on the positive side is $o(1)$ by the exponential and integrable majorant. On the negative side replace $w$ by $A_j$ at $o(1)$ cost in the integral. The squared oscillation averages to $1/2$ on each compact interval away from zero by integration by parts. The remaining neighborhood is uniformly small by the same integrable majorant.

Finally $(-B)^{1/4}y=(-t)^{1/4}w$. The pair from the decaying Airy function alone is $(\sin\omega,\cos\omega)+\tfrac5{72j\gamma}(-\cos\omega,\sin\omega)+O(j^{-2})$. In the derivative this uses $1/(6\gamma)-7/(72\gamma)=5/(72\gamma)$ after including the factor $(-t)^{1/4}$. The growing Airy function gives $(\cos\omega,-\sin\omega)+O(1/j)$. Dividing by the $A_j$ coefficient proves (6).

The two inward directions at the midpoint are opposite. Hence the matching determinant up to sign is the first value times the second scaled derivative plus the second value times the first scaled derivative. Its magnitude satisfies
$$
 \left|\sin(2\omega)-\frac{d_-+d_+}{j}\cos(2\omega)+o(1/j)\right|
                             \ \ge\ c_1/j                                \tag{7}
$$
for some $c_1>0$ and all large integer $j$. Otherwise along a subsequence we have $r=2j\gamma-m\pi/2=O(1/j)$ for odd integers $m$, with $jr\to d_-+d_+$. The bounded integers $16j^2 P_0(m/(4j))$ can be taken equal to $k$. Taylor expansion at $\alpha$ gives $jr\to-\pi k/(8 P_0'(\alpha))$. This contradicts (4). In particular the high-frequency assertion is unaffected by changes in the positive regions away from the endpoints that preserve the incoming logarithmic derivative bounds.

## Removing the remaining coincidences

It suffices to remove finitely many low-mode resonances other than the even one at $j=2$. Take a compact interval with nonempty interior inside the final constant positive region, leaving a constant ellipsoidal end beyond it. At a zero of the matching determinant the solution from the waist is there a nonzero multiple of $\exp(-jqx)$. For a smooth change $h$ of $B$ supported inside the interval, differentiation of the Wronskian gives a nonzero multiple of
$$
                         j^2\int h(x)e^{-2jqx}\,dx
$$
for the variation of that determinant. Indeed, for fixed initial data of $y$, $(y\dot y'-y'\dot y)'=j^2h y^2$, and the terminal condition is unchanged. At one frequency the two initial parities cannot both give a decaying solution, since their initial Wronskian is nonzero.

These linear functionals at distinct positive integers are independent on the test interval by the polynomial identity in $e^{-2qx}$. Choose a direction annihilating the even mode-two functional but none of the other resonant ones, and a second direction transverse to mode two. Along the first direction, add a correction in the second by the implicit function theorem to preserve mode two exactly. Its derivative at the origin is zero. Thus an arbitrarily small nonzero parameter removes all the remaining zeros and preserves the other strict finite inequalities. Estimate (7) stays uniform by the positive-end comparison. The optical and Schwarzian quantities are unchanged. So are the waist and terminal regularity types. The geometric bounds and $C>.73$ persist by continuity. This finishes the construction.
