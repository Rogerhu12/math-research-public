# R935. Carrying the measured rounded annulus to uniform latitude speed on its unchanged frozen profile

The retained rounded body has frozen angular target $G(y)$, determined by the parent metric descriptor `f2ee9b72cff68b4abdc81d1d14c60533897102b656416689d239a4ed55a194a1`. Its independent relative metric error was $114.9523$, with a near-coincident material pair at one phase having a chord over $1.66$ at another. The arclength construction in [R921](R921-circumferential-arclength-and-global-mixed-metric-correction.md) distinguishes two sources of error here: variation of speed on a physical latitude, and the length of that same curve compared with the fixed intrinsic circumference.

Write $L(y)=\int_0^{2\pi}|X_p(y,p)|\,dp$. Under ideal angular arclength registration the relative angular Gram entry is exactly
$$
\frac{L(y)^2}{4\pi^2G(y)}-1.
$$
Every positive angular reparametrization preserves $L(y)$ and the original metric descriptor. The arithmetic mean of the physical angular speed and the square root of its mean square generally differ. The latter generated the parent target at its original freeze and remains part of the given data throughout this run. Two angular quadratures at separate offsets report the signed length mismatch before and after the subsequent physical changes; the numerical discrepancy between the integrals is saved. They give comparison values without intervals.

## A positive finite clock and the same two physical points

On radial Greville nodes take positive samples of $(|X_p|^2+\epsilon^2)^{q/2}$. Normalize each circular row to unit angular mean. A radial clamped cubic B-spline with these rows as coefficients preserves positivity. Set its three endpoint coefficients at either end to the constant angular row so that the inverse clock fixes both entire hard strips with full two-derivative traces. Interpolate each periodic angular cell with positive weights $1-S_5(t),S_5(t)$ and integrate this same quintic density explicitly. Divide by its angular mean at the actual radial argument; the first and second radial quotient derivatives are taken there. Convex blending with density one retains strict positivity and degree one. A radial shift with zero endpoint traces fits the mixed Gram component without modifying angular speed. In the unshifted map $\alpha(y,v)$, the two means used for fitting its added shift derivative are
$$
\bar F=\left\langle X_y\cdot X_v-\frac{\alpha_y}{\alpha_v}|X_v|^2\right\rangle_v,\qquad
\bar G=\left\langle\frac{|X_v|^2}{\alpha_v}\right\rangle_v .
$$
They include the change of integration variable $d\alpha=\alpha_v\,dv$. The code compares the actual three Gram components, including both eigenvalues, across independent finite training sets and multiple phases for every candidate clock. Density positivity and the endpoint formulas give a true annular diffeomorphism for the specified piecewise-polynomial model. Inverse evaluation and the finite weighted least-squares fit have separate numerical accuracy.

A fixed chosen clock gives the phase body
$$
 Q_\beta X\bigl(y,\alpha_y^{-1}(p-\beta)\bigr).
$$
Here the subscript on $\alpha_y^{-1}$ denotes the inverse circle map at radial label $y$. Reparametrization alone preserves every phase image. Consequently its actual reach, initial diameter, and unlabelled shape discrepancy are unchanged. Its labelled displacement can change. For the actual inherited curvature and sphere partners, the physical coordinates at phase zero are retained separately by changing their material angle to $\alpha(y,p_{\rm old})$. A raw material label at phase $\beta$ is carried physically to the new label
$$p_{\rm new}=\beta+\alpha(y,p_{\rm old}-\beta).$$
Apply that formula first at the previous short phase to both endpoints. Keep those two new labels fixed at both phases and remeasure their chords and variations. Repeat with labels anchored at the previous long phase. The resulting two tests genuinely compare the same materials across time. The observations also search fresh material pairs and both signed normal spheres.

## Changing the circumference in space

Physical circumference remains available to the spatial optimizer. From the original retained position, form clamped radial functions $s_j(y)$ approximating localized portions of $2\pi\sqrt G/L-1$ and a common finite radial centroid $C(y)$. Add the full Cartesian fields $s_j(y)(X-C(y))$ before applying the fixed clock, together with the previous complete spatial variables and compact fields at actual failed partners. For these scaling directions alone a finite coefficient vector multiplies the old circumference by $|1+\sum_j c_j s_j(y)|$. This gives a direct response of $G$ after ideal equidistribution. The two radial derivatives, the angular derivatives, and their mixed term all use the same spatial field and the same clock. Every candidate is measured on the whole sampled shell with the old material, the actual initial diameter, both rigid components of material alignment, both normal-ball signs, and the original and new same-material pairs. The final excluded grid reports the retained geometry and both circumference quadratures afresh. Reparametrizations and accepted changes of the body are counted separately.
