# Changing the real waist amplitude on a fixed thick sphere through fourth order

**Proved.** There is a smooth rotation sphere with a positive waist, a negative band and an ellipsoidal end in each half, diameter below $3.201$ and reach greater than $.36$, with the following property. There are smooth coefficients through order four away from the poles and $C^2$ on the whole sphere, giving a polynomial family
$$
                          X(e)=\sum_{j=0}^4 e^j X_j
$$
of embeddings for small $|e|$ with the three coordinate mirrors. With the **same** material parametrization and **same** metric $g=X_0^*g_{\rm Eucl}$ at every amplitude,
$$
                           X(e)^*g_{\rm Eucl}=g+O(e^5)
$$
uniformly relative to $g$. The waist has length $2\pi$ at zero. Its speed as a function of outward normal angle has expansion
$$
 W(e,\eta)=1+e\cos(2\eta)+C e^2\cos(4\eta)+O(e^3),
                \qquad .584<C<.586 .
$$
Thus the parameter changes a signed real amplitude while keeping its principal directions fixed. The two antipodal waist marks on the first axis give, between $-e$ and $e$, an aligned material displacement of at least $2|e|/3-O(|e|^3)$. This follows from the first support harmonic $-e\cos(2\eta)/3$ by $W=h+h''$ and the reverse triangle inequality. The positive fourth coefficient is relevant to the [large-amplitude moment requirements](R940-the-second-and-fourth-speed-harmonics-required-for-a-thirty-percent-waist.md).

The point is to remove the first compatibility equation for an amplitude change at a **fixed** rotational metric. The order-five compatibility, extension to a true motion and a large finite amplitude remain open here. Evaluating this polynomial at a smaller amplitude does not provide fixed-amplitude refinement.

## Scaled reference and cubic equation

Use the [second-order jet equations](R940-the-quadratic-fourth-harmonic-of-the-planar-waist-and-the-complete-second-order-embedding-jet.md). Write the unscaled reference coordinate as $\xi$, let primes denote $\xi$ derivatives, and use
$$
  f''=B f,\qquad f(0)=1,\quad p=f',\quad p(0)=0 .
$$
Assume $B$ is even around zero, positive constant $q^2$ at the far end, and $f>0$ with growing exponential coefficient positive there. Introduce $b>0$, $x=\xi/b$, so the physical angular radius is $1/f$ and the physical height is $\int_0^\xi f^{-2}d\xi/b$. The physical profile coefficient and derivative in $x$ are $b^2B$ and $bp$. Put $g_0=1+b^2p^2$. In the meridian and angular orthonormal frame the angular and mixed entries of the outward normal derivative are $f(1+g_0 u)/\sqrt{g_0}$ and $f^2v$. Taking the last entry from Gauss gives the two Codazzi equations
$$
     u_x=v_\theta-bfpH,\qquad v_x=-b^2B u_\theta+g_0 H_\theta,
                  \qquad H=\frac{b^2Bu^2+v^2}{1+g_0u}.                   \tag{1}
$$
These are coefficient equations over truncated power series in $e$, with $u,v$ starting at order one.

For a mode-two resonance let
$$
 F'=2T,\qquad T'=2BF,\qquad F(0)=1,\quad T(0)=0,
                 \qquad T=-qF\quad\text{on the last interval}.
$$
Assume no even-waist resonance at frequencies $4,6,8$. All these linear conditions are independent of $b$. Use first-order coefficients $-F\cos(2\theta),-bT\sin(2\theta)$ in $u,v$. Set
$$
           J=BF^2-T^2,\qquad D=p^2F^2-4fpFT+f^2T^2 .
$$
Here $D$ is a scalar field local to this calculation. The second-order coefficients from (1) are
$$
 \begin{aligned}
 u^{(2)} &= b^2 D/12 + (F^2+b^2R)\cos(4\theta),\\
 v^{(2)} &= b(FT+b^2S)\sin(4\theta),\\
 R' &=4S-fpJ/2,\qquad S'=4BR-2p^2 J .                                    \tag{2}
 \end{aligned}
$$
Use $S(0)=0$ and $S=-qR$ on the last interval. By nonresonance this fixes $R(0)$, hence $C=-b^2R(0)$ by the angle change in the second-order jet. No free second mode is inserted at this order.

The order-three cosine-two coefficient of $H$ is $b^2 h_0+b^4 h_1$, where
$$
 \begin{aligned}
 h_0&=-F(BF^2+3T^2)/4,\\
 h_1&= p^2 F(3BF^2+T^2)/4-BFD/6-BFR-TS .
 \end{aligned}                                                            \tag{3}
$$
Indeed, the order-two mean and fourth coefficients of $H$ are $b^2(BF^2+T^2)/2$ and $b^2J/2$. Expand the quotient using (2), including the reciprocal term $-g_0 u^{(1)}H^{(2)}$.

Write $U,V$ for the order-three cosine and sine coefficients of $u,v$ at frequency two. Their Wronskian satisfies
$$
              (FV-bTU)_x=(-2F+b^2 M)(b^2h_0+b^4 h_1),
                      \qquad M=-2p^2 F+fpT .                              \tag{4}
$$
It vanishes at both ends for the desired solution. The order-$b$ contribution to the integral vanishes since $-2Fh_0=(F^3T)'/4$. Thus the full condition is exactly
$$
 \begin{aligned}
  0&=b^3(A+b^2 Z),\\
  A&=\int_0^\infty (M h_0-2F h_1)\,d\xi,\qquad
  Z=\int_0^\infty M h_1\,d\xi .                                           \tag{5}
 \end{aligned}
$$
In particular opposite strict signs suffice and give a simple root. On the ellipsoidal end $F,T$ decay as $\exp(-2q\xi)$, $R,S$ as $\exp(-4q\xi)$. The integrals converge even with the growing $f,p$ factors.

## Why the scalar condition suffices through order four

At each order the nonzero frequencies solve a linear two-dimensional system with known source from earlier orders. At the pole there is one condition per nonzero frequency. We give the finite-order details here, including the treatment of the mean.

Use $y=\exp(-bq(x-x_d))$ at the start $x_d$ of the constant end. The [polar equations (3)–(7)](R940-an-exact-nonlinear-boundary-map-on-the-entire-ellipsoidal-cap-with-all-even-frequencies.md) are identities with their $q$ replaced by $bq$ and $f=\alpha/y+\beta y$. No fixed numerical smallness bound from that example is needed at finite order. In their notation $Q=u/y^2+i v/(bq y^2)$ and the source is quadratic at zero. Coefficient by coefficient take
$$
       Q_*=\frac{\sqrt{1+d_0^2 a^2}-1}{d_0}+a\exp(-2i\theta),
                          \qquad d_0=(bq\alpha)^2 .
$$
Here $a$ is a series with zero constant term. At order $n$ the quotient $|Q|^2/(1+d\operatorname{Re}Q)$ uses only earlier orders, with $d=y^2 g_0$. If $Q-Q_*=O(y)$ through those orders, the quotient at order $n$ equals a constant in angle plus $O(y)$ by the identity for $Q_*$ at $y=0$. In particular the source at frequency two has zero limit. The displayed integrals (7) of the polar equations therefore construct that order with any chosen negative-frequency input at $y=1$, one number per positive even frequency. More explicitly the mean and positive-frequency residuals are integrated up from zero with exponents $2,j+2$, and the negative-frequency residual with $j\ge4$ is integrated down from one with exponent $j-2$. Each sends an $O(y)$ source to $O(y)$. For $j=2$ integrate the residual from zero with exponent zero, choosing the coefficient of $a$ to attain the prescribed input at one. This gives the induction with finitely many harmonics at each order.

The normal derivative extends continuously at the pole at each order. For clarity, with $d_0$ as above and $c=(\sqrt{1+d_0^2a^2}-1)/d_0$, its limiting angular and mixed entries are
$$
        \frac{1+d_0c+d_0 a\cos(2\theta)}{bq},
             \qquad -\frac{d_0a\sin(2\theta)}{bq}.
$$
The meridian term by Gauss is $(1+d_0c-d_0 a\cos(2\theta))/(bq)$, since $(1+d_0c)^2-(d_0a)^2=1$. The meridian points inward toward the pole in the material disk. Unwinding the frame yields a fixed diagonal tensor there. These finite-order formulas use $f$ and $p$ in their unscaled convention throughout (1)–(5).

The polar free input at each order changes only the decaying homogeneous solution at that frequency. Continue from the pole to the waist through the regular finite interval by ordinary linear equations. At the waist impose $v=0$ for the horizontal reflection. For every nonresonant frequency the free input achieves this uniquely. At frequency two the homogeneous variation has zero mixed value there, and the mixed value of any polar solution at zero vanishes precisely when (4) integrates to zero. The mean has no mixed sine coefficient, so it poses no boundary equation. At orders one and two this agrees with the given data by the second-order jet. At order three choose the remaining free second-mode coefficient arbitrarily. The only further mode at that order is six. At order four the only nonzero frequencies are four and eight since order $n$ uses frequencies $2j$ with $j\equiv n\bmod 2$ and $|j|\le n$. This follows inductively from the analytic quotient and from using no additional homogeneous modes. Thus there is no new condition at order four.

Reflect across the waist using uniqueness of (1) coefficient by coefficient, with $u$ even and $v$ odd. The flat connection argument of the second-order jet now works modulo $e^5$. To justify integration at the poles, in smooth Cartesian disk coordinates the connection coefficients extend continuously there. Parallel transport around a circle of radius $\delta$ differs from the identity by $O(\delta)$ in each coefficient. On the punctured disk the connection is flat, and transport on radial segments and its inverse are uniformly bounded. Conjugation and passage to the limit show the monodromy is the identity. The parallel frame extends continuously by the radial limits and the vanishing circle lengths. Its first derivatives extend by the connection equation, so integrating the resulting tangent form gives a $C^2$ immersion jet on the entire sphere. Normalizing the reflection group as in the second-order jet gives the fixed mirrors. Multiplication of the polynomial gives the order-five metric estimate. Openness in $C^2$ gives embeddings and preserves the strict diameter and reach inequalities for small amplitudes. For reach one can use the tangent balls up to any radius strictly between the desired lower bound and the reference reach. The uniform strict curvature slack controls close pairs by Taylor expansion, and compactness controls separated pairs.

## An explicit thick example

Start with an unscaled block profile
$$
 B=25,\ -1,\ q^2,\qquad
 \xi_1=\frac15\log(31/20),\quad
 \xi_2=\xi_1+\arctan(39/20),
$$
with successive intervals $[0,\xi_1],[\xi_1,\xi_2],[\xi_2,\infty)$. Choose $q=-T(\xi_2)/F(\xi_2)$. Let $d_j$ be the value of $Y'/j+qY$ at $\xi_2$ for $Y''=j^2BY$, $Y(0)=1,\ Y'(0)=0$.

The [integer interval script](../scripts/r940_cancel_the_cubic_obstruction_to_a_pure_waist_amplitude_on_a_fixed_metric.js) runs under Node with no dependencies. It gives
$$
 \begin{array}{c|c@{\qquad}c|c}
 F(\xi_2)&(3.21006,3.21008)& q &(1.25923,1.25924)\\
 d_4&(-19.55,-19.54)& d_6 &(52.07,52.08)\\
 d_8&(-29.74,-29.73)& -R(0)&(5.35804,5.35806)\\
 A&(-135.603,-135.602)& Z &(1242.239,1242.240)\\
 b=\sqrt{-A/Z}&(.33039302,.33039303)& C &(.58488,.58489)\\
 f(\xi_1)&(1.09758,1.09759)&p(\xi_1)&(2.26209,2.26210)\\
 f(\xi_2)&(2.51369,2.51370)&p(\xi_2)&(.05558,.05559)\\
 z(\xi_2)&(1.22567,1.22569)& z(\infty)&(1.59950,1.59952)
 \end{array}
$$
Here $z$ is the physical height. To reproduce the enclosure, the finite-interval linear transfers use $\cosh,\sinh$ or $\cos,\sin$ of $j$ times the phase. On a constant nonzero block $J$ is constant, and a particular solution of (2) is
$$
                   R=J(f^2+5p^2/B)/8,\qquad S=Jfp/2 .
$$
The rest transfers by frequency four. Starting (2) from $R(0)=S(0)=0$ and dividing the terminal $S+qR$ by $d_4$ gives the displayed $-R(0)$ of the required solution. For the finite integrals every transfer uses a power series on a unit interval through degree 83. The arguments have magnitude below nine, so twice the absolute next exponential term bounds the tail. Put this interval error in the constant coefficient before polynomial arithmetic. This gives a pointwise enclosure even though the actual remainder varies with the interval variable. Termwise integration of intervals works because all powers are nonnegative there. The logarithm uses the odd series in $(E-1)/(E+1)$ for $E=31/20$, bounded by a geometric tail. The arctangent uses the complementary angle and alternating series. On the last interval the script uses polynomials for $yf,yp,F/y^2,T/y^2,R/y^4,S/y^4$. In (5) the two integrands then carry factors $y^6,y^4$ before multiplication by $|d\xi|=dy/(qy)$.

We check the reference geometry before smoothing. The function $p$ is positive away from the waist, by the endpoint signs and the transfers. The angular curvature is $n=f/\sqrt{1+b^2p^2}$ and the meridian curvature $k=b^2 B n^3$. On each block the monotonicity of $n$ is given by the sign of $1+b^2(p^2-B f^2)$. On the first block this sign is negative, on the saddle positive, and on the last block negative with the constant in $(-.094,-.093)$. Hence $n<2.514$ and $|k|<2.75$ using $25 b^2<2.73$, $(bq)^2 f(\xi_2)^3<2.75$ and the weaker saddle bound. The derivative of $1/f^2+z^2$ in the height variable is $2(z-bp/f)$, and the derivative of $z-bp/f$ is that same block constant. On the first block the squared norm decreases, on the second it is convex, and on the last it increases since the final value of $z-bp/f$ is $z(\infty)-bq>0$. Thus the largest norm is below $1.6$.

Smooth each jump over a sufficiently short interval, using a monotone smooth interpolation between its adjacent values, including the unknown final coefficient $q^2$. The terminal resonance $T+qF=0$ still fixes $q$ by the implicit function theorem. At vanishing interpolation length the derivative in $q$ is $F(\xi_2)>0$ and the transfers together with their $q$ derivatives converge by the integral equation on a fixed compact interval. The same convergence gives (2) and (5) continuously, with the tails depending on the final data by explicit exponential transfer. Choose $b$ anew from (5). This gives a **fixed smooth profile**, with the same strict bounds for $C$ in the statement, nonresonance at $4,6,8$, diameter below $3.201$ and curvatures strictly below $1/.36$ in absolute value. The curvature bounds persist at either transition by the bounded interpolation range and uniform convergence of $f,p$ there.

Finally the normal offsets of signed length $\lambda$ with $|\lambda|\le .36$ are embedded and disjoint. On the open meridian the offset radius is $(1+\lambda n)/f>0$, and height is strictly increasing since the derivative is multiplied by $1+\lambda k>0$. At fixed height the derivative of radius in $\lambda$ is the reciprocal of the positive radial component of the normal. The height range expands at both poles with $\lambda$, so the graphs are ordered, including their endpoints on the axis. All these estimates also hold for some slightly larger radius. Every closest segment is normal, giving the asserted reach.
