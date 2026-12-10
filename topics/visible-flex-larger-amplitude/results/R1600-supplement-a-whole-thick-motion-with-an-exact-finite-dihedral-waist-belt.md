# R1600 supplement. A closed thick motion with an exactly isometric waist belt and both isometric polar disks

**Status: proved.** On the specific rational initial sphere of [R1600](R1600-a-thick-dihedral-sphere-with-a-macroscopic-material-relabelling.md) there is a closed embedded movie continuous in spatial $C^2$, with material displacement at least $.664>.20243D_0$, a genuine change of image and whole-surface reach at least $.329>D_0/10$ at every time. On one fixed, positive-width neighborhood of the whole waist and on a fixed open material disk about each pole its three Gram entries are the initial entries at every time. The two intervening compact annuli still require a common full metric and a convergent finite representation. The three certified neighborhoods have positive sizes without explicit numerical lower bounds.

## A closed physical family with a uniform geometric margin

Use exactly the functions $X,Y$ and constants of R1600 and let $F_\alpha=X+\alpha Y$, $0\le\alpha\le e=.332$. At the waist $F_\alpha(0,q)=(\cos q+\alpha\cos^3q,\sin q-\alpha\sin^3q,0)$. Its speed is
$$
 v_\alpha(q)=\sqrt{1+(9/4)\alpha^2\sin^22q},\qquad
 \ell_\alpha=\int_0^{2\pi}v_\alpha(q)\,dq,\qquad s_\alpha=\ell_e/\ell_\alpha\ge1 .
$$
The entire family of closed images $s_\alpha F_\alpha$ satisfies the strict bounds
$$
 |\kappa_i|<3.035,\qquad
 W(s_\alpha F_\alpha)\cdot n>.329(n_1^2+n_2^2+.12n_3^2),\qquad
 W(y)=(y_1,y_2,.12y_3).
 \tag{1}
$$
Here $n$ is the outward unit normal. The family includes the same initial $F_e$ and the rotational image $s_0X$. These are bounds for the whole two-dimensional surfaces, all angles and the whole physical parameter interval. The proof uses the [directed family source](../scripts/r1600/all_free_parameters.py) with Python 3.12 and python-flint 0.8.0. The polynomial ODE propagation, compact coordinates, projective polar arrays and exterior enclosure are the ones in the main theorem. The new variable $\alpha$ ranges over twelve closed parameter intervals, with further subdivisions of amplitude, angle or meridian where required. On each interval use the lower bound
$$
 s_\alpha\ge\max\left(1,
 \frac{1+\frac{9e^2}{8(1+\sqrt{1+(9/4)e^2})}}
 {1+\frac9{16}(\sup\alpha)^2}\right).
$$
It follows from the chord lower bound and the tangent upper bound for the square root on the relevant interval and the exact mean of $\sin^22q$. If the lower bound is $b$, the program checks the maximum curvature of $F_\alpha$ below $3.035b$ and the weighted support quotient above $.329/b$. A homothety by $s_\alpha$ divides curvature and multiplies the support quotient by that factor. The scaled inequalities (1) follow. All three [original native jobs](https://github.com/Rogerhu12/math-research-public/actions/runs/48567533552) completed.

| SCIENCE_INPUT | Whole region | Successful boxes | arc_family.json SHA-256 |
|---|---|---:|---|
| waist | $0\le x\le4$ | 118729 | b8ea3a709d7ae6689eab56c6ca98a2e5540ee58ba0aa294b84216bf5a7fb7f09 |
| shoulder | $4\le x\le16$ | 73728 | 1c73ed8878ae8ca7c20164abeebaa1425dfb0897f629433c153592b7a672c2c3 |
| tail | $16\le x\le\infty$, including the pole | 1536 | e648be3bcb77c9bda9da14b58c9a1c6c7e7747ffa08c29d4db77d5ec05320a53 |

The initial diameter bound always refers to the full $F_e$ and stays $D_0<3.28$. The inequalities in (1) have a uniform strict margin by continuity on the compact space of parameters and surface points. In particular $3.035\cdot.329<1$. The orbit projection and normal speed proof in R1600 yields an injective signed normal tube and reach at least $.329$. The same strict inequalities hold after any sufficiently small uniform spatial-$C^2$ perturbation of the family on the compact material sphere.

## Fixed material labels and the Cauchy data on the waist

Use the strictly increasing lifts
$$
 A_\alpha(q)=\frac{2\pi}{\ell_\alpha}\int_0^qv_\alpha(\eta)d\eta,
 \qquad Q_\alpha(q)=A_\alpha^{-1}(A_e(q)).
$$
Their periodic increments are the ordinary $2\pi$ increments. They commute with the quarter rotation and the material reflections $\sigma_0$ and $\sigma_1$. The actual waist curve
$$
 \gamma_\alpha(q)=s_\alpha F_\alpha(0,Q_\alpha(q))
$$
therefore has exactly the initial material speed $v_e(q)$. Each of these plane curves is embedded and strictly convex. In its original angular coordinate the unscaled curvature is $(U_\alpha+3\alpha\cos2q)/U_\alpha^{3/2}$, where $U_\alpha=v_\alpha^2$. Its numerator is at least $1-3e>0$. Its tangent has degree one, as may also be seen directly from the explicit Cartesian formula.

For the closed extension take any smooth even cutoff $\chi(x)$, equal to one near the waist and zero outside a fixed compact interval, nonincreasing on $x\ge0$. Define
$$
 \tilde x=x+(1/s_\alpha-1)x\chi(x),\quad
 \tilde q=q+\chi(x)(Q_\alpha(q)-q),\qquad
 B_\alpha(x,q)=s_\alpha F_\alpha(\tilde x,\tilde q).
$$
The derivatives $\tilde x_x\ge1/s_\alpha>0$ and $\tilde q_q>0$ give a global material diffeomorphism, equal to the identity at both poles. This keeps (1). The end $\alpha=e$ is the original labelled sphere. The other end $B_0$ has the rotational image $s_0X$ and realizes both material mirrors. At the waist all $B_\alpha$ have position $\gamma_\alpha$, derivative $(B_\alpha)_x=L e_z$ and $(B_\alpha)_{xx}=(B_\alpha)_{xq}=0$. Their second $q$ derivatives there are $\gamma_\alpha''$.

## An exact analytic isometric strip at every parameter

The waist is a geodesic of the original fixed metric $g=F_e^*\mathrm{Eucl}$, as the fixed locus of its equatorial reflection. Use signed equatorial Fermi distance $s$ and the original waist label $q$ in a neighborhood of the waist. The metric is analytic there and has form $ds^2+\lambda(s,q)^2dq^2$, where $\lambda(0,q)=v_e(q)$ and $\lambda_s(0,q)=0$. Prescribe the position $\gamma_\alpha(q)$ and the transverse unit vector $e_z$ along this closed curve. With the outward horizontal unit normal the second-form Cauchy data are $M=II_{sq}=0$ and $N=II_{qq}=\gamma_\alpha''\cdot n<0$. Their absolute $N$ has a positive uniform lower bound. The Gaussian curvature of this fixed metric is zero at the waist.

Set $J=K_g\det g$ and $L_2=(J+M^2)/N$. The two Codazzi equations solve for $\partial_s N,\partial_s M$, with analytic right sides depending on $s,q,N,M,\partial_qN,\partial_qM$ while $N\ne0$. The analytic Cauchy theorem gives a unique solution near the waist with these data. Analytic dependence applies jointly to $\alpha$ since $v_\alpha,Q_\alpha,\gamma_\alpha$ and the frame are jointly analytic, also in an open neighborhood of the compact parameter range. Finitely many initial neighborhoods cover the full circle times that parameter range; uniqueness glues their solutions and gives a common width $\delta>0$. Gauss holds by the elimination. Integrating the Euclidean frame equations with the actual waist positions and frames gives an isometric map $H_\alpha$ on the strip. The flat equations have trivial period on the waist with these actual initial data, so the development is single valued around the entire strip. The equatorial reflection gives the corresponding lower portion. At $\alpha=e$ the solution agrees with the given original $F_e$ by uniqueness. At $\alpha=0$ the circular waist, the transverse vector and the second form are equivariant for the adjacent material reflection and its fixed spatial vertical mirror. Uniqueness gives that spatial symmetry on the whole terminal strip.

In the original coordinates at $x=0$ the metric has $g_{xx}=L^2$, $g_{xq}=0$, all $\partial_x g_{ij}=0$ and $\partial_q g_{xx}=0$. Thus the Christoffel vectors for $xx,xq$ there vanish. The second form has $II_{xx}=II_{xq}=0$ since $K_g=0$, $M=0$ and $N\ne0$. It follows that $H_\alpha$ and $B_\alpha$ agree in every position derivative through order two along the waist, including the prescribed transverse derivative.

## Closing the surface and completing the material clock

Take a fixed smooth even bump equal to one on $[-1,1]$ and zero outside $[-2,2]$. For $\epsilon>0$ small enough, use it at $x/\epsilon$ to interpolate in Cartesian space between $H_\alpha$ in the inner strip and $B_\alpha$ outside. The strip fits within the common domain above. Uniform equality of all waist two-jets and bounded third derivatives there give differences $O(|x|^{3-j})$ for derivatives of order $j\le2$. The product rule shows the interpolated closed maps $\widetilde F_\alpha$ tend uniformly in spatial $C^2$ to $B_\alpha$ as $\epsilon\downarrow0$, jointly for all $\alpha$. Choose one sufficiently small positive $\epsilon$ and fix it. The strict bounds in (1) survive for the reach criterion on every time slice. The initial map is exactly $F_e$. For $|x|<\epsilon$ every $\widetilde F_\alpha$ has the full fixed material metric $g$.

The unperturbed images $B_e(M)$ and $B_0(M)$ have positive Hausdorff distance modulo $E(3)$. An ambient congruence would give $F_e$ the continuous rotation group of $s_0X$ as intrinsic isometries, contrary to the finite group proved in R1600. Distance zero would give a congruence by compactness of the orthogonal group and boundedness of the translations in any minimizing sequence. Taking $\epsilon$ smaller once if necessary therefore keeps the terminal image distinct from the initial one. Meanwhile $\widetilde F_0$ realizes the same $\sigma_1$ because both pieces and the cutoff are equivariant. Append the reversed segment composed with the prescribed ambient and material reflections as in R1600. This keeps the signed tube, gives material displacement at least $2e=.664$ and preserves the full initial $g$ on the same positive-width material belt throughout the closed-surface movie. Both polar ends can be made exactly isometric as well, while retaining this belt and the whole-surface geometric margin.


## Both actual polar curvatures on the same input

Let $k_\infty=\lim_{x\to\infty}hG^2$ on this exact R1600 sphere. In the material chart $y=(r\cos q,r\sin q)$ at the north pole, the tangent derivative of the horizontal position is the identity. The unperturbed height has Hessian $-(L/B)I$. Since $b/r^2\to3Bk_\infty/(2L)$, the two diagonal entries of the actual height Hessian of $F_e$ are
$$
 d_1=-L/B+3eBk_\infty/L,\qquad d_2=-L/B-3eBk_\infty/L.
$$
Both are negative, with $-.510<d_2<-.509$ and $-.338<d_1<-.337$. In particular $K_p=d_1d_2\in(.1718,.1720)$. To verify these bounds normalize $G$ on the tail by $e^{-B(x-16)}$, put $J=\max(G(16),G'(16)/B)$, and use $0\le B^2-V\le(40B^2+20B)e^{-2x}$ from the proof of R1600. Variation of constants bounds the normalized limit from below by
$$
 (G(16)+G'(16)/B)/2-J(10B+5)e^{-32}.
$$
Use $f(x)-f(16)\le x-16$ for the lower enclosure of $k_\infty$ and the original R1600 upper enclosure for its upper end. The [directed pole source](../scripts/r1600/polar_curvatures.py) uses the same original input with Python 3.12 and python-flint 0.8.0, SCIENCE_INPUT=both-poles. The [full-ray computation](https://github.com/Rogerhu12/math-research-public/actions/runs/48569815140/job/149234438693) encloses $k_\infty$ in $.0365644\pm1.49\,10^{-8}$ and $K_p$ in $.1718578\pm7.60\,10^{-8}$. Output polar.json has SHA-256 89f635361f083d5e5cccb2bf45122cf9351594aa3846d5b4e6fd294a23ac4286.

## A continuous family of exact polar disks

Near the north pole the fixed $g$ in the $y$ chart has $g(0)=I$, $\partial g(0)=0$ and is invariant under the two linear material reflections. The Frobenius expansions in the main result give the Hölder regularity required below: the ordinary expansions in $r^2$ are accompanied by powers $r^{2/B}$, with $2/B>3$. In particular the immersion has $C^{3,\gamma}$ regularity there for some $0<\gamma<1$, and $K_g$ is $C^{0,\gamma}$. Write $z_e(y)$ for the actual initial height with its pole value subtracted and put $S_e=\operatorname{diag}(d_1,d_2)$.

Choose a diagonal negative definite matrix $S_\alpha$ of determinant $K_p$ for each $\alpha$. Take its first entry to be $-\sqrt{K_p}(|d_1|/\sqrt{K_p})^{\alpha/e}$ and its other entry to be $K_p/(S_\alpha)_{11}$. All these entries have absolute value below $.510$; $S_0=-\sqrt{K_p}I$. Fix a sufficiently small physical radius $d>0$. With $\xi=y/d$ on the unit disk solve for the height $d^2w(\xi)$ with Dirichlet data
$$
 w|_{\partial\mathbb D}=\tfrac12\xi^{\mathsf T}S_\alpha\xi+
 \frac{\alpha}{e}\left[d^{-2}z_e(d\xi)-\tfrac12\xi^{\mathsf T}S_e\xi\right].
$$
The precise Darboux equation is
$$
 \det\left[D_{ij}w-d\,\Gamma^k_{ij}(d\xi)D_kw\right]
 =K_g(d\xi)\det g(d\xi)\left[1-d^2g^{ij}(d\xi)D_iwD_jw\right].
$$
At $d=0$ the solution is the indicated quadratic polynomial. Its linearization with Dirichlet data is the constant definite operator $\operatorname{cof}(S_\alpha):D^2$ with the boundary trace. The usual Dirichlet Schauder isomorphism from $C^{2,\gamma}$ to $C^{0,\gamma}$ times the $C^{2,\gamma}$ boundary data applies. The coefficients, the boundary correction, and the equation in a fixed ball about the quadratic solution converge uniformly in $\alpha$ in the corresponding Hölder spaces as $d\downarrow0$ (reduce $\gamma$ if needed). In particular the maps and their first derivatives in $w$ converge in operator norm on that ball. The implicit function theorem with parameters, using compactness of the $\alpha$ interval, gives solutions close to the quadratics in $C^{2,\gamma}$ on one fixed closed disk. They are unique in this neighborhood and continuous in $\alpha$. At $\alpha=e$ the true initial height is precisely that solution. Half-turn symmetry gives $\nabla w(0)=0$; at $\alpha=0$ the solution has the full intrinsic dihedral symmetry since the boundary is constant and the coefficients transform tensorially.

Subtract the center value and denote the physical height by $Z$. For $d$ small the metric $k=g-dZ^2$ is positive and flat by the Darboux equation. Its planar development on the disk is fixed by $U(0)=0,\ dU(0)=I$. It depends continuously on $\alpha$ in $C^2$, by integrating its flat orthonormal frames. At the initial parameter this is the original horizontal position. At the final parameter equivariance of the unique normalized development gives $U(Ay)=AU(y)$ for every material dihedral symmetry $A$. The north cap map $(U,B_\alpha(\mathrm{pole})_3+Z)$ is an actual isometric embedding on a sufficiently small disk. Indeed $k=I+O(|y|^2)$, $Dk=O(|y|)$ uniformly by the height Hessian bound and $\nabla Z(0)=0$. The development equation $D_{ij}U=\Gamma(k)^a_{ij}D_aU$ gives $D^2U=O(|y|)$ and $DU=I+O(|y|^2)$ in the ball. The vertical Hessians are uniformly as close as desired to $S_\alpha$ by choosing $d$ small. Reflect this construction in the equatorial plane to supply the south disk.

## Sewing the polar disks without losing the full normal tube

Near each pole reparameterize the free surface to use $y/s_\alpha$ in its original $F_\alpha$ chart. A radial cutoff decreasing outward blends this with the identity outside a small disk. Its radial derivative is positive by the same monotonicity estimate used for $\tilde x$. The gauged free surface now agrees with the new polar map to first order at the pole, including the world position and first material derivative. Its horizontal Hessian is $O(|y|)$ there. Its vertical Hessian at the pole is the analogous diagonal pair $(-L/B\pm 3\alpha B k_\infty/L)/s_\alpha$, of norm below $.510$. Thus for a sufficiently small outer radius $d$ the two vertical Hessians have norm below $.55$ throughout this disk and parameter interval. Both horizontal Hessians are uniformly small. All first derivatives are uniformly close to the same orthonormal frame.

Take a radial cutoff $\chi_p$, one on $r\le d_0$ and zero on $r\ge d$, where $d_0>0$ can be chosen much smaller than $d$. A smooth cutoff in $\log(r/d_0)/\log(d/d_0)$ has $\sup(r|\chi_p'|+r^2|\chi_p''|)$ as small as desired. The difference of the two maps is $O(r^2)$ and its first derivative is $O(r)$ by equality of their one-jets. The Hessian of their cutoff interpolation is therefore the convex combination of the two Hessians plus a uniform term as small as desired by the logarithmic choice. The first form stays close to the identity. For example the local curvature norm is below $2$ after sufficiently small uniform choices: the vertical Hessian norms start below $.55$, horizontal Hessians can be made arbitrarily small and the first form tends to $I$. The weighted support inequality of (1) survives because this insertion is uniformly small in $C^1$ as $d\downarrow0$, and (1) had strict margin on the entire compact free family. The rest of the already constructed movie retains its bounds. At $\alpha=e$ both pieces are the exact original surface with its original material coordinates. All terminal pieces and cutoffs retain $\sigma_1$. The additional uniform $C^0$ change can be made small enough to preserve the previously proved separation from the initial image in the rigid-motion quotient.

The reflected return now carries one closed embedded movie on which the entire waist belt and both open polar disks have the same original metric $g$ pointwise for every time. Only the two intervening compact annuli need their full Gram tensors and the original same-input refinement.


## Full-cap numerical Cauchy transport

The [direct cap source](../scripts/r1600/cap_transport.py) tests extension beyond the positive analytic waist strip on exactly the same rational input. It integrates the two full nonlinear Codazzi equations from the explicitly rescaled curves $\gamma_\alpha$, eliminating $II_{xx}$ by Gauss. The unknowns are the differences from the actual initial $II_{xq},II_{qq}$ divided by $r^2$. The entire original metric and connection are held fixed on each integration. For angular orders 12, 24, 36, 48 the [four native jobs](https://github.com/Rogerhu12/math-research-public/actions/runs/48568777624) each tested $\alpha=.33199,.331,.32,.29,.24,.16,.08,0$, with the scalar interpolation and step guards in the source. All 32 trials returned at the physical curvature guard 4.2 before the prescribed polar audit at $x=16$. The circular end stopped at $x=1.98,2.03,1.99,2.01$ respectively (rounded); the near-initial $.33199$ endpoint moved from $3.31$ to $2.23$ across the angular refinements. The discarded higher-frequency equation residuals are significant. These finite trials give no nonexistence or exact continuation to either pole.

| SCIENCE_INPUT | cap_transport.json SHA-256 |
|---|---|
| 12 | 808ece6b84af184c35af4fca1ff350694a73ecc533c8d7f86a63375b3234dd86 |
| 24 | 140d663190169f176c5f48ad590cc34609a0bb88f90f7c9c77deb3d06116f164 |
| 36 | dc79cd29280b28286ed556e089348279717dafb8f2ba23865da5890327f94d11 |
| 48 | aa2583c0642135fa4d47360a870df1525527c1d1640baa1f42b676f917876cf0 |
