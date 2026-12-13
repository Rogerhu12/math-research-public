# An exact image-changing continuous isometric motion of one thick Airy sphere

**Proved.** There are a fixed sufficiently small $e\ne0$ and $d_*>0$ with the following property. For each sufficiently small **fixed** $0<|d|<d_*$ there is one metric $g_d$ on a material sphere and a continuous path of $C^2$ embeddings $F_t^d$, $0\le t\le1$, in the spatial $C^2$ topology, with
$$
 \begin{aligned}
       (F_t^d)^*g_{\mathbb R^3}&=g_d &&(0\le t\le1),\\
       \operatorname{diam}F_t^d(M)&<4.4,\qquad
            \operatorname{reach}F_t^d(M)\ge .53 &&(0\le t\le1),\\
       \delta_{\rm mat}(F_s^d,F_t^d)&>.52|e|(t-s),&
       \delta_{\rm E}(F_s^d,F_t^d)&\ge c|d|(t-s) &&(0\le s<t\le1).
 \end{aligned}                                                          \tag{1}
$$
Here $c>0$ is independent of $s,t,d$ for this fixed background. In particular **no two different times have congruent unmarked images**, even allowing improper rigid motions. The reach bound alone is larger than $0.12D_0$. The material metric perturbation has one leading angular mode and a convergent correction. Neither small parameter tends to zero during solution at the selected input.

This result closes the fixed nonzero perturbation question of the [all-orders motion](./R940-one-all-orders-deformation-changing-the-images-around-a-fixed-exact-angular-motion.md) using a new pole and a phase inverse. The guaranteed marked amplitude is small. We have no $0.3D_0$ estimate or numerical generator attaining that threshold here.

## One choice of background and input spaces

Use the [four-function nonlinear construction](./R940-four-analytic-scalar-functions-on-the-critical-strip-suffice-for-the-whole-nonlinear-closed-sphere.md) including its analytic negative-side tuning profile and physical sine gauge. Fix sufficiently small $e\ne0$, the retuned parameters and the corresponding actual solution once and for all. Denote the metric by $g$ and the nonrotational immersion by $X$. Write $A$ for its polar second form in the rotating coordinates, $\mu$ for its positive anisotropy parameter, and $s_*=\frac12\log(1/\mu)$. Use the bounded holomorphic phase map $b(h)$ in that construction. Make the choices of sufficiently small complex-angle exponent $\gamma$ and sufficiently large localization exponent $P$ called for in the [uniform expansions](./R940-polar-expansions-uniform-on-the-closed-critical-strip-for-varying-metrics-and-codazzi-stresses.md) and [moving stress theorem](./R940-four-moving-stress-rows-have-a-common-polar-matrix-and-small-unscaled-errors-on-both-edges.md). In addition take $P$ a multiple of six sufficiently large for (8) of the [phase Newton theorem](./R940-a-phase-Newton-theorem-for-four-moving-rows-of-different-polar-orders.md). These choices are compatible: after the sphere and $\gamma$ are fixed the polynomial losses in the two leading matrix bounds are independent of increasing $P$, and the error orders in (4) of the moving stress theorem use no extra power of the frequency. The inner radius of the chart can be fixed before raising the high-frequency threshold.

Use the completed polar input norm (1) of the uniform expansions at index zero, with angular translation $U_v=T_{-v}^*$. This controls the smaller norm used for the nonlinear sphere. In particular each harmonic is controlled through forty scaled radial derivatives with the factor $\rho^{-40}$ and the summation weight $(1+|m|)^{40}$. In the polar chart these estimates give classical continuous derivatives to the finite orders needed for the equations: a Cartesian derivative costs at most one angular or scaled radial derivative and a factor $C/\rho$, including derivatives of the radial projector. Lower derivatives extend through zero by their vanishing bounds and uniform summation. Use the closure of finite sums of smooth annular modes, so real translation is strongly continuous. The input space also includes finitely many smooth tensors on the prepared strip band, in finite angular modes, closed under real shifts and angle reversal. Use a translation-invariant norm there. We specify the finite list below. The metric perturbations always include the reflected southern copy.

## Application of the phase inverse

For $m>0$ sufficiently large use the four columns (1) in the moving stress theorem with scale $\ell_m=m^{-P}/3$. They have precisely angular character $e^{2imv}$ under $U_v$. Choose the row basis of its matrix $M(h)(\tau)$ in the order singular ratio, singular direction, regular diagonal and regular mixed. By (2)–(4),(11) there, the moving matrix, both pairs of edge bounds and translation equivariance are exactly the hypotheses (7),(8) of the phase Newton theorem. The two coefficient matrices with their radial powers removed have inverse costs bounded by $\mu^{-m}$ times a fixed polynomial, by the [four-row determinant proof](./R940-pole-direction-and-eigenvalue-ratio-separate-at-the-first-fractional-order-of-the-singular-stresses.md) and the [regular fractional determinant](./R940-a-single-exponential-price-for-two-phase-rows-at-a-pole-with-fractional-radial-curvature.md). The same proof gives the polynomial upper bounds times $\mu^m$. The gauge change to the physical sine coefficient was justified in the four-function construction.

Consequently the input normalization and the small final frozen matrix correction in the phase theorem give its columns $\Gamma_m$. For the required input norm their costs are polynomial in $m$: before normalization the radial weights cost at most $C(1+m)^{40}\ell_m^{-42}$ by rescaling. The normalized columns still have at most a fixed polynomial cost by the two block estimates there. Use conjugates at negative indices. The first two rows of $M$ and the last two each contain one even and one odd row under simultaneous angular and phase reflection. At zero input the matrix is constant, and the actual column normalization respects these symmetries by uniqueness within the span of the four real radial weights.

For the remaining finite list of frequencies use the prepared-band controls of the four-function theorem. At $m=0$ precisely the two even rows are wanted and these are independent. At each remaining positive $m$ the four complex coefficients can be given, respecting reality and the diagonal reflection parities by projection. Multiply by the constant inverse matrix and weights required for (1) of the phase theorem. Include those finitely many profiles and their translations in the input list. The low columns satisfy (2) of that theorem by the closed-strip analyticity and uniform boundedness on a smaller ball. Enlarging the finite strip list by any fixed test and its translates preserves all these assertions: the high-frequency leading coefficients are unchanged and the bounds follow on decreasing the ball. More explicitly the high-frequency threshold for the *frozen* normalization need only be chosen at zero input before selecting the low list. For the varying estimates the constant in (2) may be any finite constant, since the small factor in (5) of the phase theorem comes from subtracting the frozen value. This avoids any dependence of the size of the finite list on a neighborhood selected after that list.

## A direction producing a genuine change of image

Use meridian arclength $v$ on the prepared band. On a strictly smaller interval where $R_g'(v)\ne0$ take five linearly independent real smooth bumps with disjoint supports. On their span consider
$$
                 H=p(v)\cos(2\theta)\,dv^2 .
$$
Under $Db(0)$ the four output functions have just phase frequency two by equivariance. Each has only one real coefficient by its parity. There are thus at most four real conditions. Take any nonzero element of their common kernel. Include the bumps and their translates in the finite input list.

No nontrivial combination of $p(v)\cos(2\theta)\,dv^2$ and $p(v)\sin(2\theta)\,dv^2$ can equal a Lie derivative of $g$ on the larger band. Indeed the two zero entries for a field $W=b_0\partial_v+c_0\partial_\theta$ give $c_{0,\theta}=-(R_g'/R_g)b_0$, $R_g^2 c_{0,v}=-b_{0,\theta}$. Thus for either real second harmonic coefficient $u$ of $b_0$,
$$
             ((R_g'/R_g)u)'=-4u/R_g^2,\qquad 2u'=\text{constant}\cdot p .
$$
Just outside the support $u$ is constant. A nonzero such constant would give $R_g R_g''-(R_g')^2=-4$ on an open interval, impossible on the chosen prepared interval since this smooth ODE would imply smoothness there. This uses the same positive-band preparation as in the [unmarked displacement test](./R940-an-invisible-stress-moment-with-a-uniform-first-order-unmarked-displacement-test.md). The homogeneous first equation and $R_g'\ne0$ then force $u=0$ throughout. This argument uses only nonvanishing and compact support of $p$, so adding the other three linear conditions costs no nondegeneracy in the displacement test.

## Exact solution at a fixed nonzero parameter

All hypotheses of the phase Newton theorem now hold. Choose its order $D$ large enough to control, in addition, at least ten translation derivatives in the input space through the bound on $\Gamma_m$. For each sufficiently small fixed $d\ne0$ that theorem gives
$$
      h(d)=dH+\Gamma x(d),\qquad
      b(h(d))=0,\qquad [h(d)-dH]_{10}=O(|d|^{19/12}).
$$
Here the brackets are the translation derivative norms of that proof. The input is real, invariant by angular reflection, and independent of phase. Its metric $g_d=g+h(d)$ is positive by smallness. No derivative of the chosen cutoffs with respect to $d$ is used.

Let $G_\tau^d$ be the embedding in rotating coordinates given by the four-function construction at this load. Its metric is exactly $g+T_{-\tau}^*h(d)$, since all four auxiliary coefficients vanish. This construction has matched the **true** disk, including the two polar constraints, and the [nonlinear period argument](./R940-the-missing-mixed-mean-is-forced-nonlinearly-by-two-periods-of-the-waist.md) supplies the last mixed mean. In particular it is a real embedding on the closed sphere, including the waist and both poles. Since $T_\tau$ preserves $g$,
$$
     F_t^d=G_{\pi t/2}^d\circ T_{\pi t/2}
          \quad\Longrightarrow\quad (F_t^d)^*g_{\mathbb R^3}=g_d .
$$
The full normal layers and diameter bounds of the four-function construction hold unchanged by composition.

For clarity we justify the differentiability in phase required to compare **all pairs** of images. On the real axis the rotating-frame solution at $\tau$ can be computed at phase zero with load $U_\tau h(d)$. This follows from the equivariance of the strip solve and the real unshifted polar equations. The strip tensors are analytic functions of the input in the high norms there. The solved material assignment has a uniformly nonsingular Jacobian. Inversion and composition are continuously differentiable through at least two input derivatives with values in spatial $C^2$ on the strip, by differentiating the inverse identity and using the spare spatial derivatives. On the disk one uses the ordinary real chart at phase zero. The interior contraction and exterior polar response are analytic in the indicated data into continuous Cartesian second forms, also at zero by their weighted bounds. In particular input derivatives are bounded there: the center is prescribed, the remainder vanishes with a positive radial power and the algebraic last entry uses a denominator bounded away from zero. The metric and connection have more than the needed spatial regularity by the input bounds. The compatible frame and position integration with a fixed placement is smooth as a map to $C^2$ immersions along the solved data. Indeed the path integrals along coordinate lines are ordinary linear integral equations with continuous coefficients, differentiable by their uniformly convergent successive-integral series. The first derivatives of the frame and second derivatives of position then follow from the equations themselves. Use finite regular charts and the common traces at the joins. One may take the same normalization for the augmented real family even before setting $b=0$, as it too consists of genuine closed immersions. These facts give the uniform Taylor expansion with one phase derivative
$$
            G_\tau^d=X+d\,U_\tau^{(1)}+o(d)
                \quad\text{in } C^1_\tau C^2_{\rm space},\qquad
   2\operatorname{sym}(dX^{\mathsf T}dU_\tau^{(1)})=T_{-\tau}^*H .        \tag{2}
$$
Here $dX$ and $dU_\tau^{(1)}$ inside the metric formula denote spatial differentials.

To specify the normalization, use the centroid in arclength of the waist circle as origin, its positive unit meridian as vertical and the ray from the centroid to the waist label $\theta=0$ as positive first horizontal axis. Choose the remaining axis using increasing angle. These are smooth choices near the reference. The half-period symmetry has a common ambient half turn: its waist turn is near $\pi$, and twice this turn is $2\pi$ since the full frame closes. The centroid is fixed by this half turn. Reflection at the waist is now a fixed ambient reflection. The simultaneous angle and phase reversal holds by the reflection equivariance of the solve and this normalization. All rotating-frame maps are $\pi$ periodic in phase.

Finally the argument of the unmarked displacement test applies to (2). The curvature minimum set of the base remains the waist: on the negative portion $k_{\rm mat}=(1-\beta)t$ in material longitude, strictly increasing from the negative initial value, $f$ decreases from one and $A_{\rm metric}\ge1$ in the notation of the strip proof. The positive side and both poles have positive curvature away from the parabolic circle. The base waist curvature has a nonzero second harmonic with leading term $e\cos(2\theta)/\sqrt{8/5}$, as in the closed construction. These facts give exactly the finite stabilizer used in the displacement test. Its divided-difference argument needs only the absence of tangential compensation established above and (2). It gives the lower bound $c|d|(t-s)$ against every rigid alignment. The opposed waist chords in the same proof give the marked lower bound in (1), since $2/(3\sqrt{8/5})>.527$ and the perturbation is taken sufficiently small after fixing $e$. This proves (1).

The metric and the entire time interval are fixed in this existence result. The smallness conditions and the selection of a resonance root do not provide a numerical instance at the requested macroscopic displacement. Increasing the marked motion while retaining a single true common metric and the quantitative tube bound remains necessary.
