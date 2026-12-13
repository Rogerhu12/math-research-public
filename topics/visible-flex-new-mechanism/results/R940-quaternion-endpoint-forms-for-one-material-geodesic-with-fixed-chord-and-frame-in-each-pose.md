# Quaternion endpoint forms for one material geodesic with fixed chord and frame in each pose

**Proved.** A common-metric filling puts a family of explicit quadratic inequalities on a **single** pair of material tangent angles and a **single** length for each pair of marked feet. These inequalities involve the complete tangent frames as well as the chord. Below, a test with an arbitrary finite number of subintervals applies to continuous geodesics. It uses a four by four quadratic form at the end of the calculation. Interior geodesics, angular rates and curvatures need no sampling hypothesis.

This is a necessary test for an exact common metric. It can be used in designing the missing pieces of the [transverse-strip surface](R940-longer-flat-leads-on-the-two-pole-meridians-close-four-diagonal-strips-past-a-direction-reversal.md), in particular for endpoints that pass the [midpoint comparisons](R940-seven-critical-transverse-chords-admit-one-length-each-and-simultaneous-midpoint-direction-witnesses-through-the-entire-motion.md). No sufficiency claim is made.

## One geodesic and the signs of its lifts

Suppose a geodesic of a common metric joins the two marks and has length $L$ in units of a lower reach bound. Use a consistently oriented material surface and its marked orthonormal frames. In any pose, write $T,B,N$ for the directed tangent of this same geodesic, $N\times T$, and the unit normal, respectively. For an application to a smooth closed material surface one may choose any one minimizing geodesic, allowing nonuniqueness. It suffices that the geodesic and the surface along it be $C^2$ and that the two marked frames be specified by the same material vectors throughout the motion.

The endpoint tangent angles $\alpha,\beta$ in those frames are independent of time. Chord length $d$ in the chosen units, unit chord direction $e$, and the frames in space may vary. Assume $0<d\le L$ and $L<\pi$. With $s$ arclength, the equations in space are
$$
 T'=aN,\qquad B'=bN,\qquad N'=-aT-bB,\qquad a^2+b^2\le1 .
$$
The last inequality uses the norm bound for the shape operator on the unit tangent. Lift the frame to a unit quaternion $q$, so $T=q i\bar q$, $B=q j\bar q$, $N=q k\bar q$. Such a lift follows directly by solving $q'=q(bi-aj)/2$ with the desired initial value. In Euclidean four-coordinates let $Kq=qk$. Then
$$
 |q|^2=1,\qquad q'\cdot Kq=0,\qquad |q'|^2\le 1/4,\qquad
                          \int_0^L q i\bar q\,ds = d e.                 \tag{1}
$$
The endpoint lifts have scalar product at least $\cos(L/2)>0$. Thus for either choice of the first lift the sign at the second end is uniquely determined when such a geodesic exists. For angle boxes one can also keep both sign choices and test them separately.

## A quadratic restriction on the mean of the lift

For a world vector $w=(w_1,w_2,w_3)$ define the symmetric matrix
$$
 P_w=\begin{pmatrix}
 w_1&0&-w_3&w_2\\
 0&w_1&w_2&w_3\\
 -w_3&w_2&-w_1&0\\
 w_2&w_3&0&-w_1
 \end{pmatrix}.
$$
Then $q^{\mathsf T}P_wq=w\cdot(q i\bar q)$ and $P_w^2=|w|^2 I$. Put
$$
 \Pi_\pm=(I\pm P_e)/2,\qquad z=(L-d)/(L+d),\qquad D_z=\Pi_-+z\Pi_+ .
$$
On the fixed interval $[0,X]$ for any $X>0$ write $Q(t)=q(Lt/X)$. In these coordinates
$$
 \left|\int_0^X Q\,dt\right|_{D_z}^2
          \le X^2\,\frac{L-d}{2L},\qquad |p|_D^2=p^{\mathsf T}Dp.          \tag{2}
$$
More generally in (2) one may integrate $Q\bar f$ for a complex scalar function $f$ with imaginary unit $i$, replacing $X^2$ on the right by $X\int_0^X |f|^2$.

To prove this rotate the world axes, acting on the left of $Q$, so $e=i$. The matrix $D_z$ in the new coordinates is $\operatorname{diag}(z,z,1,1)$. Write $Q=u+v j$ with $u,v$ complex. Since
$$
 Q i\bar Q=(|u|^2-|v|^2)i-2iuv j,
$$
the two functions $u,\bar v$ are orthogonal in complex $L^2$, with squared norms $X(L+d)/(2L)$ and $X(L-d)/(2L)$. Apply Bessel's inequality to $f$ using this pair after normalization. The two complex components of $Q\bar f$ are $u\bar f,v f$, giving exactly the assertion. If $L=d$, $v$ vanishes and the conclusion still holds. This restriction couples all three chord coordinates while keeping a quadratic dependence on the unknown lift.

## The quadratic functional

Fix $w$ in space and $\kappa\ge0$. On each subinterval of a partition of $[0,X]$ take constant multipliers $\rho>0,\gamma,\lambda$ of one's choice and put $M=P_w+\lambda I$. Write $R(t)=\int_0^t Q$. Equations (1) and (2) imply
$$
 \begin{aligned}
 0\ \ge\ \mathcal F={}&
 \int_0^X\!\left[\rho|Q'|^2+2\gamma Q'\cdot KQ+Q^{\mathsf T} M Q\right]dt
    +\kappa|R(X)|_{D_z}^2\\
 &-\int_0^X\left(\lambda+\frac{\rho L^2}{4X^2}\right)dt
       -X(w\cdot e)\frac{d}{L}-\kappa X^2\frac{L-d}{2L}.                \tag{3}
 \end{aligned}
$$
Here and below primes on $Q$ are in $t$. No feasibility search for the multipliers is required to justify an inequality. One only needs to verify the positivity conditions below for any proposed list.

### A local bound that keeps the exact integral

On one interval of length $h$ write $p_0,p_1$ for its endpoint values of $Q$ and $r_0,r_1$ for the corresponding values of $R$. Use
$$
 u=(p_0+p_1)/2,\quad v=p_1-p_0,\quad A=r_1-r_0-hu,\quad
 \delta=\rho-\frac{h|\gamma|}{\pi}
             +\frac{h^2}{\pi^2}\min(0,\lambda-|w|).
$$
Require $\delta>0$, which can always be achieved for fixed multipliers by subdivision. The contribution of the first integral in (3) on this interval is at least
$$
 \begin{aligned}
 &\frac{\rho}{h}|v|^2+2\gamma v\cdot Ku
  +h u^{\mathsf T}Mu+\frac h{12}v^{\mathsf T}Mv\\
 &\hspace{4mm}+\frac{12\delta}{h^3}|A|^2
   +2A\cdot\left(Mu-\frac{2\gamma}{h}Kv\right)
   -\frac{h^3}{720\delta}|Mv|^2 .                                      \tag{4}
 \end{aligned}
$$

Indeed, reset the interval origin to zero, write $x=t/h-1/2$ and $Q=u+xv+\eta$. The residual $\eta$ has zero endpoints and integral $A$. By the Dirichlet inequality, $\int|\eta|^2\le(h/\pi)^2\int|\eta'|^2$. Also
$$
 \left|2\int\eta'\cdot K\eta\right|
 =\left|2\int\eta'\cdot K(\eta-A/h)\right|
 \le (h/\pi)\int|\eta'|^2.
$$
For this estimate use periodic extension and the mean-zero inequality with constant $h/(2\pi)$ in norm. Both inequalities follow by Fourier expansion, using odd extension for the first. The quadratic part in $\eta$ is therefore at least $\delta\int|\eta'|^2$. The constant part is the first line of (4) and integration by parts gives the linear part
$$
                 2A\cdot(Mu-2\gamma Kv/h)+2\int x\,\eta\cdot Mv .
$$
For fixed $A$ the minimum-energy zero-endpoint function with integral $A$ is $6t(h-t)A/h^3$, with energy $12|A|^2/h^3$. It pairs to zero with $x$ and is orthogonal in derivative inner product to the remaining zero-mean variations. Solve $-g''=x$, $g(0)=g(h)=0$, obtaining $g=h^2(x/24-x^3/6)$. Its mean vanishes and $\int|g'|^2=h^3/720$. Completing the square in the remaining derivatives now gives the last term of (4). This argument is independent of the frequency of changes in $a,b$.

### Reduction to the material endpoint angles

Sum (4), impose $r_0=0$ at the left end of the whole partition, and add the terminal quadratic penalty in (3). Eliminate all variables except the two endpoint quaternions by completing squares. Only accept a list for which the quadratic block in the eliminated variables is positive definite. This can be verified by positive pivots. One can also merge consecutive interval forms by eliminating their common intermediate pair $(p,r)$ before imposing the outer conditions. Each merge requires only an eight by eight block.

For fixed reference angles $\alpha_0,\beta_0$ choose reference lifts $q_0,q_1$. At the two ends the required quaternions are
$$
 q_0\cos a+(Kq_0)\sin a,\qquad q_1\cos b+(Kq_1)\sin b,\qquad
 a=(\alpha-\alpha_0)/2,\quad b=(\beta-\beta_0)/2
$$
with the permissible signs incorporated in $q_0,q_1$. Substitution in the reduced form yields a symmetric four by four matrix $H_z$. Let $Z=(\cos a,\sin a,\cos b,\sin b)^{\mathsf T}$. A necessary inequality for that sign choice is
$$
 Z^{\mathsf T} H_z Z \ \le\
 \int_0^X\left(\lambda+\frac{\rho L^2}{4X^2}\right)dt
     +X(w\cdot e)\frac{d}{L}+\kappa X^2\frac{L-d}{2L}.                  \tag{5}
$$
Every accepted test in every pose must hold with the same $\alpha,\beta,L$. The reference angles can vary across tests. The sign choice must describe the same endpoint lifts in tests at a given pose after adjusting for the changes of reference.

### Testing whole length intervals

For fixed $X,w$, multipliers, chord and reference frames, the only $z$ dependence of the unreduced quadratic part is an affine terminal form. If the eliminated block is positive definite at two lengths it remains so between them. The reduced form is the infimum of affine functions of $z$ and hence concave at each fixed $Z$. For the left side of (5) minus its right side the term proportional to $-L^2$ is also concave since $L=d(1+z)/(1-z)$. The last two subtracted terms combine to
$$
          -X(w\cdot e)+(2X(w\cdot e)-\kappa X^2)\,\frac{z}{1+z}.
$$
On an interval of width $\Delta z$, linear interpolation of the two residuals therefore gives a lower bound after subtracting at most
$$
                  \max(0,\kappa X^2-2X(w\cdot e))\,(\Delta z)^2/4 .
$$
This follows by bounding the positive part of the second derivative of the last display and using the linear interpolation remainder. It permits a strict positive violation to be tested over intervals without monotonicity in length.

As a separate initial restriction on either endpoint angle take $y=B\cdot e$ along the geodesic. The frame equations give $y'^2\le(N\cdot e)^2$ in arclength. Hence
$$
 L-d\ge\frac12\int_0^L(y^2+y'^2)\,ds
 \ge \frac{(y_0^2+y_1^2)\cosh L-2 y_0y_1}{2\sinh L}.
$$
The first inequality uses $2(1-T\cdot e)\ge1-(T\cdot e)^2$. The last integral is minimized by the solution of $y''=y$ with the given endpoints, as is seen by subtracting it and integrating by parts. This last test already couples the two angles before one computes the matrices in (5).

All statements concern a geodesic in the completed material. They do not assume that the open strip itself contains it. Conversely these forms do not provide an obstruction for an arbitrary single moving curve with no requirement of common material geodesics.
