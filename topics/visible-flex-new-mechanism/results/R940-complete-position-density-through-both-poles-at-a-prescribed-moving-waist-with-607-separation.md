# Complete position density through both poles at a moving waist with separation above .607

**Proved.** Here is a prescription for a signed moving equator, with no auxiliary angular velocities to fit. It permits initial diameter $2$ and required rolling radius $.2$ as far as the equator itself is concerned. We prove density of the actual three-component approximation spaces for the **entire sphere** with this equator. The result is conditional on existence of a full flex for a conclusion about convergence to an isometry. Such a flex is still sought.

## Signed data

Use $C=.70489425$ and
$$
 (b_1,\ldots,b_8)=10^{-9}(1286194120,724720778,250035300,37422756,
                   -1760711,13836,-1126132,-1045207).
$$
For $-1\le a\le1$ put
$$
 A(q,a)=q+\sum_{j=1}^8 b_j a^{j\bmod 2}\frac{\sin(2jq)}{2j},\qquad
 \gamma_a(q)=C\left(\int_q^{\pi/2}\sin A(v,a)\,dv,\
                              \int_0^q\cos A(v,a)\,dv\right).
$$
This extends to a smooth strictly convex oval by the two axial reflections. Its speed is exactly $C$ for every $a$. Exchange of the two spatial axes and $q\mapsto\pi/2-q$ realizes $a\mapsto-a$. The absolute curvature is strictly between $.320$ and $4.677$ throughout time. The support with respect to the origin in every outward normal direction is greater than $1/4.677>.2138$. Indeed, measured in the normal angle $\theta$ the radius of curvature $\rho$ exceeds this number. For the support $h$ one has $h''+h=\rho$, so
$$
     2h(\theta)=h(\theta)+h(\theta+\pi)
                    =\int_0^\pi \rho(\theta+u)\sin u\,du
$$
by central symmetry. At $a=1$ the intercepts satisfy
$$
     .959<x<.960,\qquad .351<y<.352,\qquad x-y>.607,
     \qquad \max_q|\gamma_1(q)|<.961 .                                 \tag{1}
$$
Thus if the remaining sphere stays inside the initial unit ball, there is strict space for the marked displacement condition. In any continuous family as below satisfying that initial size and the embedding condition, both displacements hold at a common time. In fact the first intercept varies strictly with $a$. Writing $A=E+aO$, the estimate $|\sin(jv)|\le j\sin v$ on $0\le v\le\pi$ gives
$$
             O\ge\frac{b_1-\sum_{j=3,5,7}|b_j|}2\,\sin(2q)>0
                 \quad (0<q<\pi/2).
$$
Thus the derivative of the first intercept is positive. Apply the critical-radius argument in the [time-moment test](R940-one-common-time-moment-and-node-tests-for-the-full-tube-of-a-signed-mirror-polynomial.md) to this strictly increasing function with nonzero derivative.

For the enclosures run the [integer script](../scripts/r940_signed_analytic_waist_for_full_position_approximation.js) in Node. All curvature extrema need only $a=1$, since the turning rate $A_q$ is affine in $a$ and the value at $-1$ is the reflected value at $1$. The script uses 4096 equal cells in a quadrant and expands the midpoint turning rate by half a cell times $\sum 2j|b_j|$. Its [sharper curvature check](R940-a-common-fourth-jet-on-the-whole-moving-waist-and-the-sharp-cost-of-the-normal-time-polynomial.md) also uses vanishing of the derivative at extrema. It expands the two trigonometric integrands by half a cell times the upper absolute turning rate there. The resulting intervals for $x,y$ are contained in $(.95921,.95965),(.35122,.35166)$ respectively. Within each cell the radius is bounded using the left abscissa and the upper ordinate from the right endpoint. This step uses positivity of the turning rate and the endpoint angles $0,\pi/2$. Arithmetic is the same as in the [pole shooting proof](R940-an-exact-alternating-resonance-in-the-seventh-rolling-window-with-polar-gain-above-12647.md), with integer scale $10^{65}$ and sine and cosine through degrees 91 and 90 on arguments reduced to modulus below four.

## The whole sphere and the equatorial conditions

Use the usual polar coordinate $t$ from $0$ to $\pi$, and $q$ modulo $2\pi$. At the north pole use the chart $(t\cos q,t\sin q)$. Let $X_a$ be any continuous map from $[-1,1]$ to $C^2(S^2,\mathbb R^3)$ with these properties.

* The three coordinate reflections act by reflections in space and on the material sphere. Exchange of the horizontal axes takes $X_a$ to $X_{-a}$ under the angular exchange above.
* At the north pole the horizontal first derivative is the identity. At $t=\pi/2$ the horizontal position is $\gamma_a$ and $\partial_t X_a=-e_3$. These are common first-order choices for the material scale there.

There are no prescribed interior parallel curves. In particular the material tensor need not be rotational, diagonal, or written in geodesic coordinates.

Write $\sigma=\sin t$, $\chi=\cos t$, $e(q)=(\cos q,\sin q)$. Define the reference and added terms by
$$
\begin{split}
 B_h &= \sigma e(q)+\sigma^3(\gamma_a(q)-e(q)),\qquad B_3=\chi,\\
 U_1 &= \sigma^3\chi^2\sum_{j\ge0}P_j(a,\cos2t)\cos((2j+1)q),\\
 U_2 &= \sigma^3\chi^2\sum_{j\ge0}Q_j(a,\cos2t)\sin((2j+1)q),\\
 U_3 &= H(a)\chi^3 +\sigma^2\chi^3\left(V_0+V_1\cos2q\right)
                 +\sigma^4\chi^3\sum_{j\ge2}V_j\cos(2jq).
\end{split}                                                               \tag{2}
$$
The sums are finite and all coefficients polynomial in $a,\cos 2t$ except $H$, polynomial in $a$ alone. Require $Q_j(a,\cdot)=(-1)^jP_j(-a,\cdot)$, $V_j(-a,\cdot)=(-1)^jV_j(a,\cdot)$ and $H$ even. Every $B+U$ satisfies the listed constraints and is continuous into spatial $C^2$. Indeed a third-order or higher power of $\sigma$ times a smooth angular factor has two continuous derivatives at the pole by loss of at most one power per derivative. The exceptional vertical harmonics zero and two have genuine Cartesian quadratic leading terms.

**Density claim.** The fields $B+U$ are dense in this class for the uniform-in-time spatial $C^2$ norm. This also holds on adding any fixed continuous-in-time $C^2$ field, obeying the homogeneous symmetry and jet conditions of $U$, to the reference. Such a field can retain a resonant first variation and its matching meridian in the numerical search.

To prove the claim subtract $B$. The horizontal second jets at the pole vanish by the half turn. Subtract also a vertical term of the form
$$
   H(a)\chi^3+\sigma^2\chi^3(V_0(a)+V_1(a)\cos2q)
$$
matching value and Hessian there. This is possible because the two mirrors give zero gradient and a diagonal Hessian. The three continuous coefficient functions can be approximated by polynomials preserving parity, so for now keep the match exact. By reflection the south jets have been matched too. The remainder near either pole has derivatives of order $j=0,1,2$ uniformly $o(t^{2-j})$ in pole distance $t$, by continuity on the compact parameter set. A radial cutoff vanishing below $\delta$ and equal to one above $2\delta$, with derivatives bounded by constants times $\delta^{-j}$, gives arbitrarily small $C^2$ error.

Away from the polar neighborhoods take angular Fejér means and polynomial approximations in time, for example vector-valued Bernstein polynomials on the parameter interval. These converge uniformly together with spatial derivatives of order at most two by uniform continuity. The operations respect reflection, exchange (use symmetric time nodes) and the vanishing equatorial value and first derivative. We have reduced the remaining approximation to finitely many radial functions. The angular symmetries give exactly the indicated cosines and sines.

In each horizontal harmonic subtract the prescribed second derivative at the equator times $\sigma^3\chi^2/2$. This leaves zero jets through order two there. For the vertical harmonics the second derivative already vanishes there by odd reflection. The newly subtracted term has zero two-jet at the poles. Repeat the cutoff at the poles and apply the same cutoff argument at the equator. The remaining radial functions now have compact support in $(0,\pi/2)$. Divide each by its displayed radial factor in (2), then change to $\cos2t$ on this interval, extending by zero near the endpoints. Approximate in $C^2[-1,1]$ by polynomials, by approximating the second derivative uniformly and integrating twice. After multiplication by the radial factors these are also $C^2$ approximations on the sphere. For powers at least three this follows from the derivative loss above. For $\sigma^2$ times harmonics zero and two use the smooth Cartesian factor $\sigma^2/t^2$ multiplying the quadratic polynomial. The reflection and exchange conditions can always be restored by averaging over the finite group. This proves the claim.

## Degree growth with a fixed limiting waist and metric

One may make the **entire** approximation polynomial in time by replacing $e^{iA}$ in the two integrals by
$$
              e^{iE}\sum_{k=0}^d \frac{(iaO)^k}{k!}.
$$
It respects axis exchange because $E(\pi/2-q)=\pi/2-E(q)$ and $O(\pi/2-q)=O(q)$. The axial reflections are also preserved. The difference in the horizontal position and its first two angular derivatives tends uniformly to zero by absolute convergence of the exponential and its derivative. Thus the extra $\sigma^3$ term in (2) preserves the convergence on the sphere. With $|O|<.686$, at $d=12$ the complex integrand error is below $1.21\cdot10^{-12}$ by the integral Taylor remainder. In particular the equatorial squared-speed error relative to the **unchanged** $C^2$ is below $2.5\cdot10^{-12}$. Here $C^2$ in the speed comparison denotes the square of the constant speed.

Consequently if the specified class admits an isometric embedding family of a fixed metric $g$ with strict uniform reach and size margins, these approximation spaces with increasing degrees permit full $C^2$ refinement with the same $g$, parameters and time interval. To see preservation of a smaller strict tube radius, take any sequence of approximating poses and extract a convergent sequence of time parameters. The maps converge spatially in $C^2$ to one true pose. For any closed normal interval strictly inside its tube, the normal offset maps converge in $C^1$ and the limit is an injective immersion on that compact domain. Local injectivity follows uniformly from invertibility of the differential in small charts, and pairs separated in the domain stay separated by compactness. This gives the claimed tube property, including embedding. The metric convergence follows immediately in an orthonormal frame of the fixed $g$.

This density statement gives no quantitative rate and does not supply the missing full isometric family. In particular the equatorial error does not estimate errors elsewhere on the material sphere.
