# An exact positive angular band at thirty-three percent with both axial rate pairs of the common Jacobi profile

**Proved.** On the common metric in the [nine-condition construction](R940-a-single-positive-jacobi-profile-pays-both-planar-mirrors-the-codazzi-moment-and-the-six-coordinate-hull.md) take the midpoint of interval 21 in zero-based numbering, at distance $1.2255$ from the pole in its block coordinates. On a fixed positive-width annulus about this parallel there is an analytic-in-space motion with the **same exact metric** at all times, with
$$
        D_0<2.97,\qquad \operatorname{reach}\ge .303,\qquad
               \delta_{\rm mat}>.33D_0,\qquad \delta_{\rm E}>0 .
$$
The two displacement tests hold at the same times arbitrarily close to the final time. The entire annulus has positive Gauss curvature. Reach refers to the compact annulus including its edges.

At the initial time the two original principal rates at each of the two types of mirror station on that parallel are retained, with mixed entry zero. At the last time these data are interchanged. The construction replaces the positions and the radial continuations of the meridians. It does not match the positions or frames of the old spherical pieces. It gives no closed surface, no lower bound on the allowed width, and no connection from this belt to the two poles.

The same construction applies to a smooth common profile agreeing there with the block equations, for example by keeping a closed neighborhood of the midpoint untouched in smoothing the endpoints. The strict inequalities also allow sufficiently small further changes of the data there, with local analytic coefficients.

## 1. One angular control

Use $s$ for the radial material coordinate from the pole and $\theta=\sigma u$ for normalized angle of period $2\pi$. Write the metric as $ds^2+R(s)^2d\theta^2$, where $R=J/\sigma$ in the notation of the cited construction. At the chosen parallel write $R=R(s_*)$, $p=R'(s_*)$. The local constant curvature is $K=-R''/R$. In the positive normal convention denote the angular, mixed and meridian rates by $n,m,k$ respectively.

Start the parallel in the horizontal plane with tangent $E=(-\sin\psi,\cos\psi,0)$ where $\psi(0)=0$ and $\psi_\theta=Q$. The speed of the curve is $R$. Use $Q$ even and $\pi$-periodic with mean one and $Q>|p|$. The curve closes by the half-turn, has positive turning and is a convex oval. Center it by that symmetry. Write $H=(\cos\psi,\sin\psi,0)$, $c=p/Q$ and $w=\sqrt{1-c^2}$. Set its meridian tangent and normal to
$$
                T=cH+w e_z,\qquad N=wH-c e_z.
$$
Then $E_\theta=-pT-RnN$ and $T_\theta=pE-RmN$ give
$$
       n=\frac{\sqrt{Q^2-p^2}}R,\qquad
       m=\frac{pQ_\theta}{R Q\sqrt{Q^2-p^2}},\qquad
       k=\frac{K+m^2}{n}.                                                   \tag{1}
$$
At both mirror axes $m=0$. For prescribed positive meridian rates $a,b$, take the values of $Q$ at $0,\pi/2$ to be
$$
                  q_x=\sqrt{p^2+(RK/a)^2},\qquad
                  q_y=\sqrt{p^2+(RK/b)^2}.
$$
Thus all three entries on these axes are fixed at the chosen stations. In the old script $(a,b,K)$ are entries 63 through 65 of the array of controls. The two rates are near $.003422516$ and $.016933159$.

For analytic $Q$ these data always extend to a sufficiently narrow full angular band with this prescribed analytic metric. Indeed
$$
           (Rn)_s=m_\theta+R'k,\qquad (R^2m)_s=R k_\theta
$$
with $k=(K+m^2)/n$ are in analytic Cauchy form since $n>0$. Apply Cauchy–Kowalevski, using uniqueness to patch the solutions around the circle. Integrate the flat frame system and position from the initial circle. Its frame and position are already periodic, so integration in $s$ preserves periodicity and the angular equations hold by compatibility. The symmetries persist as well. For a compact interval of controls analytic in the parameter one can apply the same theorem with the parameter as an extra variable and take a common width by compactness.

## 2. A piecewise input and validated bounds

The [Node calculation](../scripts/r940_control_the_angular_speed_in_the_twenty_second_positive_interval_of_the_jacobi_profile.js) uses the neighboring script of the nine-condition proof as a source of the old data. It encloses the entire old box of radius $.00004$ on its nine free entries. It finds
$$
 \begin{gathered}
   1.05894<R<1.05900,\quad .06621<p<.06627,\quad .00709<K<.00710,\\
   2.19595<q_x<2.19607,\qquad .44855<q_y<.44860 .
 \end{gathered}
$$
Only the normalized radial equation is needed, starting at $R=0$, $R'=1$.

Put $W=1/Q$ in this calculation. On a quarter circle go in succession from $1/q_x$ to $1/3.25$, hold, then go to $1/.15$, hold, then return to $1/q_y$. The absolute speed $|W_\theta|$ on each moving part is specified by the following intervals.

| endpoints for $W$ | speed |
|---|---:|
| $1/3.25,\ .38$ | 9 |
| $.38,\ 1.4$ | 18 |
| $1.4,\ 2.65$ | 14 |
| $2.65,\ 4.2$ | 11 |
| $4.2,\ 5.5$ | 9.5 |
| $5.5,\ 1/.15$ | 8 |

The two holding times are determined by total parameter length and total turning, both $\pi/2$. For a moving segment with signed speed $v$ the turn from $x$ to $y$ in $W$ is $\log(y/x)/v$. For both moving and holding parts the position integral is
$$
          \int e^{i\psi}\,d\theta
                        =\frac{[W e^{i\psi}]_{\rm start}^{\rm end}}{v+i}.
$$
The script gives holding times in $(.35992,.35993)$ and $(.16743,.16746)$. The axial radii are
$$
 A=R\int_0^{\pi/2}\sin\psi\,d\theta\in(1.46250,1.46319),\qquad
 B=R\int_0^{\pi/2}\cos\psi\,d\theta\in(.47732,.47799),\qquad A-B>.9845 .
$$

The decisive mixed-rate bound at $M=3.25$ is
$$
    K/M<n<M,\qquad
                 m^2<(M-n)(n-K/M).                                        \tag{2}
$$
It puts the positive matrix of normal derivatives strictly below $M I$ by (1). On each of the six intervals $m^2=p^2 v^2/(R^2(1-p^2 W^2))$. The script checks the stronger bound with the minimum denominator and the minimum of the concave quadratic in $n$ using the two endpoints of the enclosing interval. The strict tests include all one-sided values. Reflecting evenly across the two axes gives the periodic Lipschitz input.

For reproduction the arithmetic uses closed intervals with padding $10^{-13}(1+|x|)$ at scalar endpoints after operations, as well as on input decimal constants. This dominates round-to-nearest binary64 error for the finite elementary operations here. Each square root is verified by squaring enlarged endpoints. In the normalized radial propagation use the rotation for $(R,R'/\sqrt K)$ with angle $\sqrt K$ times length. The sine and cosine series keep 19 terms and add $10^{-20}$ at absolute argument below $1.8$, more than the next term. The logarithm uses the odd expansion in $(y-x)/(y+x)$ through degree 145 and adds $10^{-22}$, since the absolute ratio is below $.61$. The elementary bracket on $\pi/2$ can also be checked by the Machin formula with 15 terms of each alternating arctangent series.

## 3. Analytic motion

Use positive trigonometric approximation kernels on $Q$ respecting the two reflections, for instance Fejér kernels. They preserve the mean and converge uniformly on this input. Condition (2) has strict slack and can be written as
$$
      p^2 Q_\theta^2<R^2\mathcal D(Q),\qquad
          \mathcal D(q)=q^2(q^2-p^2)(M-n)(n-K/M),\quad
          n=\sqrt{q^2-p^2}/R .                                              \tag{3}
$$
It persists under sufficiently fine convolution. Indeed the derivatives are bounded and the upper bound on the absolute derivative is a continuous function of the value of $Q$, with uniform slack. Split the convolution into small distances and the vanishing kernel mass outside. Restore the two prescribed values at the axes by adding small multiples of $\cos(2\theta),\cos(4\theta)$, which have independent pairs of endpoint values and zero mean. Thus there is a trigonometric polynomial $Q_*$ preserving the stations with $A-B>.983$, $A>1.461$ and range inside $(.149,3.26)$.

The straight interpolation $Q_t=1+t(Q_*-1)$, $0\le t\le1$, also satisfies (2). Here are bounds for (3). For $.149\le q\le1$ the function $\mathcal D$ increases since $n\le .946$ and the quadratic increases there. For $1<q\le3.26$ set $r=q^2/(q^2-p^2)$. Then
$$
    q\frac{\mathcal D'}{\mathcal D}
       =2+2r+r\frac{n}{n-K/M}-r\frac{n}{M-n}
       <5.02-\frac{q}{3.45-.997 q}<\frac{2q}{q-1}.
$$
Indeed $r<1.0047$, $n>.94$, $rn\ge q/R$ and $n\ge.997 q/R$. The last comparison follows on clearing positive denominators by a quadratic with negative discriminant. Thus $\mathcal D(q)/(q-1)^2$ decreases above one. These two monotonicities prove (3) along the interpolation as the derivative is multiplied by $t$.

Run from $Q_*$ to $1$, then from $1$ to $Q_*(\theta+\pi/2)$ by these interpolations. This is one continuous family in $C^2$ on a fixed sufficiently narrow annulus by Section 1. The last parallel is the initial one with the axes exchanged. In particular the pair of opposite marks at $0,\pi$ changes its half-chord from $A$ to $B$.

## 4. Diameter, reach and image change

On every central oval the planar curvature is at most $3.26/R$, so its radius of curvature exceeds $\rho=.324$. In particular there is a planar interior tangent disk of radius $\rho$ at each point. To see the needed facts directly, write $h(\alpha)$ for the planar support value in normal angle and $r(\alpha)$ for the radius of curvature. The identity
$$
                   h(\alpha)=\frac12\int_0^\pi
                              |\sin(\eta-\alpha)|r(\eta)\,d\eta
$$
follows by integrating the projection of the tangent over a half-turn and using central symmetry. Subtracting $\rho$ replaces $r$ by $r-\rho$, so the difference is itself a convex support function by the same integral of line-segment supports. The original oval is the boundary of the resulting convex set plus the radius-$\rho$ disk. Also $h\le\rho+\pi(R-\rho)/2$. Consequently the diameter on all the central ovals is less than $2.961$, and on sufficiently thin closed bands it is below $2.97$. The two marks therefore give displacement greater than $.33 D_0$ since $.983>.33\cdot 2.97$.

We prove the claimed reach uniformly as the half-width decreases to zero. The bands are embedded for small width by compactness, local regularity and the simple central curves. If the claim fails, take bands of widths tending to zero with two nearest points $P,Q'$ to a center of distance less than $.303$. Take a convergent subsequence of phase and labels. With unit direction $v$ from $P$ to the center and $d=Q'-P$ we have
$$
                           v\cdot d\ge |d|^2/(2\cdot .303).
$$
By stationarity $v$ is normal in the interior. On a boundary it is a linear combination of the surface normal and the outward unit meridian conormal, with nonnegative conormal coefficient. At two distinct limiting central points the horizontal projection of the limiting $v$ is parallel to the planar normal with magnitude at most one. Convexity and the interior disk then give $v\cdot d\le |d|^2/(2\rho)$ in the limit, impossible.

For coinciding limiting points take the short angular coordinate difference and radial coordinate difference. The first-order contribution to $v\cdot d$ is nonpositive. If the limiting conormal coefficient is zero, Taylor expansion and (2) bound the upper limit of $2v\cdot d/|d|^2$ by $M$. If it is strictly positive, the radial parameter difference must be $O(|d|^2)$ by the sign and the displayed nearest-point inequality. Thus the limiting second-order estimate uses only the total curvature of the central parallel, at most $1/\rho$. Local metric comparability and continuity of the second derivatives justify these expansions uniformly. Both cases contradict the nearest-point bound. This proves reach at least $.303$.

The middle band is close to the round central circle of diameter $2R$, while the initial diameter is at least $2A$. Their diameter difference alone gives positive unmarked change. To see the simultaneous assertion near the end, use the sum of the integrals of squared spatial curvature over both boundary curves. It is invariant under rigid motions of these embedded annuli. At zero width this sum is twice $R^{-1}\int Q_t^2\,d\theta$ and has strictly positive derivative at $t=1$ on each interpolation with parameter increasing away from the circle. This persists for sufficiently small fixed positive width by analytic dependence. The final band is congruent to the initial one by the angular shift and the aligning spatial rotation, using uniqueness in Section 1. Hence times just before the last have a different sum from the initial one and therefore positive unmarked distance. The strict marked bound persists there by continuity.
