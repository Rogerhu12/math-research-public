# R2605. A common time denominator for spatially closed meridian and latitude corrections on the actual movie

On the fixed R2151 material sphere the two full-meridian steps of R2601 can be modified to keep **one time denominator on the entire sphere**. Both waist closures and both poles are exact, and the two all-material/all-time radial Gram bounds remain $8.1\,10^{-12}$ and $2.5\,10^{-18}$. A subsequent R2581 angular primitive on this very same position now has a finite full-time test for **all three** Gram entries. One realization has numerator degree at most 30,843 for the final position and at most 61,686 for the fixed-direction squared-speed defect after clearing its denominator. Its coefficients are piecewise polynomial in time on a fixed time partition. The result provides a test, and does not assert that the other two entries pass it.

**Exact endpoint compensation.** Retain the material, polar affine alignment, fixed cutoff $w$, orientation, $U,E_0,\theta,K(U),c=.444$ and the bounds of R2601. In the formulas below $ds$ is a positive native parameter increment along the oriented waist-to-pole meridian. Write
$$
 P=\tfrac12\int\theta U_z\,ds,\qquad
 M=\int w(|U|^2-U_z^2)/\sqrt{E_0}\,ds,\qquad
 H_0=\int w\sqrt{E_0}\,ds,\qquad \beta=w\sqrt{E_0}/H_0 .
$$
Here $H_0>.444$ by the waist-to-inner-disk horizontal excursion on the initial sphere. At each step take a real scalar $J(t,q)$ satisfying $|1-MJ|\le\tau=10^{-12}$. Put
$$
 \lambda=JP,\quad C=P-M\lambda,\qquad
 U'=(1-\theta/2)U+w\lambda K(U)+\beta C e_z .
$$
Since $\int\beta ds=1$, the integral of the vertical component is preserved **identically**, even at times between interpolation knots. Integrate backwards from the original pole and reflect across the waist. All factors have the correct arclength densities under the disk/shoulder change of parameter. Take the same $J$ at reflected longitudes. The scalar weight $\beta$ has the required waist evenness, matches across the material seam, and vanishes on a neighborhood of the pole. At the waist the pure vertical correction has no horizontal component. The $O(r^3)$ position correction near each pole, matching two-jets, strong spatial-$C^2$ time continuity and fixed initial position therefore follow as in R2601. In particular, this construction is on the original closed physical material, without an extra spatial dimension.

For $e=\sup|\theta|\le1.481\,10^{-8}$ the physical length $L$ is below 8.66. Put $A=\int w(1-T_z^2)dl$ with $T=U/|U|$. The bounds $A\ge c^2/L$ and $M\ge\sqrt{1-e}\,A$ imply $.0227<M<8.67$. The two orthogonal terms in the update before adding $\beta C e_z$ have signed squared-speed error bounded in magnitude by
$$
 \left(\tfrac34+\tfrac e4+
 \frac{(1+\tau)^2(1+e)^2 L^4}{4(1-e)c^4}\right)e^2<36500e^2 .
$$
Also $|C|\le\tau eL/2$ and $|\beta C|/\sqrt{E_0}<9.8\tau e$. The cross term with the preceding tangent and the square of this final correction give
$$
 e'\le 36500e^2+20\tau e .
$$
This gives the two claimed numbers from the R2259 initial Gram after polar alignment. For the position bound of R2601 the transverse-pressure contribution acquires a factor at most $1+\tau$, and the new displacement from the last term is at most $\tau eL/2$ on every partial meridian. The first position change is still below $1.33\,10^{-6}$. The waist radius exceeds $.44555$ initially and the horizontal distance to the axis at $r=.00025$ stays below $.000772$. Thus the same $c$ applies again at the second step. The total displacement including alignment remains below $1.5\,10^{-6}$.

**A physically continuous piecewise-linear pressure operator.** Within each native time slab take common time knots for all longitudes. At a knot $t_i$ tabulate $1/M(t_i,q)$ as a fixed function of $q$ and interpolate these functions linearly in $t$ to define $J$. Use the same knot value at the two sides of a time seam. If $m$ is a positive lower bound for $M$ and $B$ bounds $|\partial_t M|$ on the pieces, a maximum mesh step $\Delta$ with $B\Delta\le m\tau$ suffices. Indeed, $1-M(t)J(t)$ is the linear interpolation of the errors $1-M(t)/M(t_i)$ with $t$ held fixed. The interpolants and their first two longitude derivatives are continuous at all time knots. Compute the next knot set from the **updated** tangent and refine the joint partition. No approximation of the material variable or change of reference metric enters this definition.

This prescription is finite with computable bounds. For example, if the current denominator $Q$ is independent of space and the numerator and denominator degrees are at most $d$, then $M=p/Q^2$ with $\deg p\le2d$. On a time piece of length $\ell$ with $0<h\le|Q|\le k$, the Markov inequality for $p$ and $Q^2$ on this interval yields $B=16d^2(8.67)(k/h)^2/\ell$. The original nonvanishing rational time word supplies $h,k$, with arbitrary subdivision allowed. A practical variant interpolates on a coarser mesh giving $|1-MJ_0|\le\eta<1$ and uses $J=J_0\sum_{j=0}^{n-1}(1-MJ_0)^j$ with $\eta^n\le\tau$. There is also a mesh-free choice on the original time slabs. For $a=.0227,b=8.67$, use the polynomial of degree 319
$$
 J(x)=\frac{1-T_{320}((a+b-2x)/(b-a))/T_{320}((a+b)/(b-a))}{x}
$$
at $x=M$. Its numerator vanishes at zero. Its uniform inverse residual on $[a,b]$ is at most $2((\sqrt{b/a}-1)/(\sqrt{b/a}+1))^{320}<10^{-12}$. Each alternative gives identical closure and error bounds. The degree counts below use linear interpolation.

**The complete position, including a subsequent angular step.** If the current position has common denominator $Q(t)$ and degree bound $d$, then $U,P,M,K$ have denominators $Q,Q^3,Q^2,Q^2$, respectively. The fixed material weight $\beta$ has no time denominator. The time-linear $J$ gives the new encoded tangent and physical position global denominator $Q^5$ and degree bound $5d+1$. The factor $Q$ also clears the old pole position. Time-knot functions $1/M(t_i,q)$ are coefficients independent of the variable $t$. There is no division by $M(t,q)$ during either spatial integration.

Starting with R2581's $d=411$ and $Q=H(t)$ after polar alignment gives degree bounds 2,056 and 10,281 with denominators $H^5,H^{25}$. Now take the R2581 cubic angular correction of this twice-meridian-corrected position. For angular tangent $u$ in the regular frame use $(3u-|u|^2u/G_0)/2$, take its centered physical angular primitive and keep the old longitude mean. The three reflection parities make its mean velocity zero. The polar two-jet and the material seam regularity were retained above. Both the primitive and every first spatial derivative have common denominator $H^{75}$ and degree bound 30,843. For any material point and any fixed initial unit vector $v$, $H^{150}(|dYv|^2-1)$ is a polynomial of degree at most 61,686 on the same refined time pieces. Applied on such a piece, the R2581 Chebyshev norming inequality uses the factor $(\max|H|/\min|H|)^{150}\sec(61686\pi/(2N))$ from $N+1$ nodes, $N>61686$. The pre-angular two-step surface alone uses power 50 and degree 20,562. These algebraic tests concern the actual positions in their displayed order. In particular the pre-angular radial bound is not inherited automatically after the angular correction. Full spectral error, immersion and reach of the composite are still to be checked.

[R2601 meridian steps](R2601-two-fixed-reference-meridian-steps-give-full-time-radial-gram-error-below-double-precision.md) · [R2581 angular primitive](R2581-fixed-initial-cubic-latitudes-and-a-finite-full-clock-gram-test.md) · [R2259 all-time physical input](https://github.com/Rogerhu12/math-research-public/actions/runs/48908561029).
