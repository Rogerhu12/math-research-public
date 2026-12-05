# R435. A macroscopic exact polar disk with a genuine fixed open grip

**Proved, intermediate.** There is one rotational metric on a closed material disk and one embedded $C^2$ realization with an exactly horizontal open polar disk, a complete outer flat annulus ending at material radius $1.55$, and the following properties. Its full image and its rotation by $\pi/4$ have Hausdorff distance $>.3208$. Every ordered pair of its points satisfies
$$
 |Q-P|^2\ge .32\,|\langle N(P),Q-P\rangle|.
 \tag{1}
$$
Conjugating the spatial rotations by the material rotations gives a $C^2$-continuous family of exact isometric disk embeddings that fixes the open polar patch pointwise. The original nonflat pole of R433 has been replaced by the genuine flat Hu grip; no finite angular ansatz is imposed on the replacement or the matching annulus.

This is still a disk. Its fixed patch need not have diameter $.2D$, and its unmarked images remain congruent under spatial rotations. Closing the outer boundary through an actual finite nonconvex shoulder, paying all new point pairs, and placing the distinguishing fixed marks on that same closed member remain necessary. The result below is intended to remove the open-grip defect from the macroscopic disk input.

## 1. A nonlinear exterior problem uniform in the hole radius

The complete proof of the exterior estimate is in [the shrinking-hole response lemma](../notes/2026-12-06-e68bc6c3-nonlinear-exterior-hole-response.md). Here are its hypotheses and estimates, including the treatment of the constant mode.

On a fixed strictly positive part of the R433 graph let $z_*$ be its height and $g=E_*dr^2+r^2d\theta^2$ its metric. At the umbilic pole the upward curvature is $H\in(.989, .991)$. For the curvature residual $N(z)$ per Cartesian material area,
$$
 D_zN(z)V=\operatorname{div}(A_z\nabla V),\qquad
 A_z=E_*D_z^{-3/2}\operatorname{cof}(\nabla_g^2z).
 \tag{2}
$$
Here $D_z=E_*(1-z_\theta^2/r^2)-z_r^2$; the covariant Hessian in (2) is expressed in the Euclidean orthonormal polar frame. In particular $A_{z_*}(t\,\cdot)\to HI$ on fixed unit annuli in every fixed smooth norm as $t\to0$. This last statement follows from the smooth autonomous tail system of R433 and its iterated logarithmic derivatives; no unjustified rate $O(t^2)$ is needed.

On $\rho<r<R$ prescribe the outer height and only the mean-free inner height difference $\rho^2b$. Leave its inner constant free and require the true horizontal-development period to stay $2\pi$. The identity (3.10) of [Hu, Proposition 3.1](https://hexagonmath.org/pdf/2611.00534v1#page=18), valid at every admissible height, is
$$
 \delta\alpha=d(\cdots)+(aV_r+b_0V_\theta)d\theta
 -(b_0V_r+cV_\theta)dr .
 \tag{3}
$$
Thus the exact period change is the total normal flux. For
$$
 G(V)=\int_0^1(A_{z_*+\tau V}-A_{z_*})\nabla V\,d\tau,\quad
 F(V)=N(z_*+V)-N(z_*)-L_*V,
$$
one has $F=\operatorname{div}G$. The variational equation
$$
 \int A_*\nabla U\cdot\nabla\psi=-\int G(V)\cdot\nabla\psi
 \tag{4}
$$
uses all test functions whose outer trace is zero and whose inner trace is an arbitrary constant. Its natural scalar condition is precisely zero total flux of $A_*\nabla U+G(V)$. There is no division by the logarithmic capacity of the hole.

Fix $k\ge5$, $s=k-\tfrac12$, sufficiently large also for the later Hu trace map. On enlarged dyadic bands of radius $t\ge\rho$ put
$$
 \|V\|_{X_\rho}=\rho^{-2}\|\nabla V\|_2+
 \sup_t\|\nabla_y[V(ty)/\rho^2]\|_{H^{k-1}} .
$$
The harmonic exterior lift of $b$ costs $C\rho^2\|b\|_{H^{1/2}}$ in energy. Elliptic energy and local scaled Dirichlet estimates, with the unknown boundary constant subtracted, give
$$
 \rho^{-2}\|G(V)\|_2+
 \sup_t\|(t^2/\rho^2)F(V)(t\,\cdot)\|_{H^{k-2}}
 \le C\|V\|_{X_\rho}^2,
$$
$$
 \|T(b,V)\|_{X_\rho}\le C(\|b\|_{H^s}+\|V\|_{X_\rho}^2),
 \qquad \|D_VT(b,V)\|\le C\|V\|_{X_\rho}.
 \tag{5}
$$
The scalar Taylor remainder $F$ involves no third derivatives; $G$ is used only for energy. Its first two derivatives obey the corresponding product estimates. Contraction therefore gives a uniform $C^2$ Dirichlet-to-Neumann map $H^s\to H^{s-1}$. The actual inner constant can be $O(\rho^2\|b\|\log(R/\rho))$, which does not affect these derivative or period estimates.

At zero input, comparison with $\rho^2\sum_{j\in4\mathbb N}b_j(\rho/r)^j\cos j\theta$ gives the energy error
$$
 C\{\sup_{r<\eta}|A_*-HI|+(\rho/\eta)^4\}\|b\|_{H^{1/2}}.
$$
Rescaling near the inner circle and applying the high-order Dirichlet estimate upgrades this to operator-norm convergence of the radial response to $-|D_\theta|$ from $H^s$ to $H^{s-1}$. Formula (5), rather than a nonuniform fixed-domain implicit-function theorem, supplies the uniform nonlinear neighborhood.

## 2. A gentle radial sleeve outside the unchanged Hu body

The full construction and estimates are in [the positive-sleeve lemma](../notes/2026-12-06-e68bc6c3-temperate-positive-sleeve-hole.md). Normalize the original R430 Hu cut to radius one and slope $W_H(y)=cy$ near it. Its fixed retained reference has finite
$$
 M=\max(|W_H'|,|W_H/y|).
$$
Choose one fixed $\lambda>0$ so $\lambda M<\min(H/2,1/2)$, and one sufficiently small fixed $\alpha>0$. Give that unchanged Hu body spatial scale $\sigma=\alpha\rho$ and shallow parameter $d=\lambda\sigma$. Its physical curvature ratios $|k_i|/N_z$ are below one for sufficiently small sources and $\rho$. The constants $\lambda,\alpha$ and the original Hu inverse are fixed before $\rho$ tends to zero.

Outside this body, in $x=r/\rho$, choose a strictly positive slope $W$ equal to $\lambda cx$ near $\alpha$ and $Hx$ for $x\ge1/2$, with $0<W'<2H$ and $0<W/x<2H$. A sufficiently long transition in $\log x$ gives these bounds with strict margins. Near $x=1$ replace it by
$$
 W_\rho(x)=\sqrt{E_*(\rho x)-1}/\rho.
$$
This is a small change in all fixed scaled norms. Indeed $(E_*(r)-1)/r^2\to H^2$, including the required logarithmic derivatives. The new metric agrees exactly with the Hu metric near $r=\sigma$ and the original donor metric for $r\ge3\rho/4$. No Hu return control or negative component is altered.

The radial graph with slope $\rho W(r/\rho)$ is an exact solution on this sleeve, with
$$
 |k_m|/N_z=|w'|/(1+w^2),\qquad |k_\theta|/N_z=|w|/r.
$$
On $\rho<r<2\rho$ interpolate its height, after a constant shift, to the true donor height. Their difference is $o(\rho^2)$ with every scaled derivative. The auxiliary residual $F_0$ has this compact scaled support and zero integral: both boundary connection periods are $2\pi$, so Stokes applies to (3). Solve the zero-Neumann Poisson equation there to write $F_0=\operatorname{div}G_0$, with $\|G_0\|_2=o(\rho^2)$ and zero normal trace at both ends. Inserting $F_0,G_0$ in the two estimates (5) gives a genuine period-correct exterior solution with an $o(1)$ base error and the same uniform first two derivative bounds.

In the limit the exterior Jacobi tensor is a fixed positive radial tensor on $r/\sigma\ge1$, equal to $\lambda c I$ near the inner cut and $HI$ sufficiently far out. Its finite-energy Fourier response has multipliers $\ell_j<0$, with $\ell_j=-j+O(je^{-\delta j})$. Positivity follows from the energy identity; the exponential estimate follows by propagating $Ay^j+By^{-j}$ through the fixed initial positive cone. The comparison proof of Section 1 gives convergence to this entire limiting response in the same operator norm.

## 3. Solving all Cauchy rows, including the scalar period

Use R351's discarded-side sources $J_j$ on the unchanged Hu model, restricted to $j=4,8,\ldots$ as in R430. At the unit cut their actual linear responses $(f_j,f'_j)$ satisfy
$$
 (f_j,f'_j)=(1+O(e^{-\delta'j}),j+O(e^{-\delta'j}))
$$
for large $j$. Finitely many remaining sources are exact cutoffs of nonzero natural left-end solutions. A vanishing Dirichlet value causes no problem, because a nonzero solution cannot have both Cauchy values zero.

Only finitely many rows $f'_j-\ell_jf_j$ could vanish. Remove these by a small radial variation of the exterior sleeve, leaving unchanged positive cone germs next to the sewing cut. On an exact cone, the variation density for a matched $f=Ax^j+Bx^{-j}$ is
$$
 f'^2-j^2(f^2/x)'.
$$
Its coefficients of $x^{2j-2}$ and $x^{-2j-2}$ are $2j^2(1-j)A^2$ and $2j^2(1+j)B^2$. Thus it is not identically zero for $j\ge4$. One bump near a point avoiding the zeros of all finitely many densities makes each bad row transverse. A sufficiently small generic coefficient removes them simultaneously. Previously nonzero finite rows persist; the fixed unvaried cone preserves the high-frequency separation. The limiting full derivative is consequently a bounded diagonal isomorphism $S:H^s\to H^{s-1}$. Smallness of these variations preserves the numerical sleeve curvature margin.

Let $B_d(b),C_d(b)$ be the mean-free Hu height and radial trace, divided by $\sigma^2$ and expressed at $r/\sigma=1$. The fixed-positive-cylinder argument of R351 II.2 and R430 gives their uniform fixed-Sobolev first-derivative bounds through $d=0$: low global tame bounds control two boundary collars, interior elliptic bootstrap controls those traces, and the whole fixed cylinder uses $J:H^s\to H^{s-3/2}$. This does not assert a derivative-free global inverse on the degenerating Hu core.

The complete mean-free mismatch is
$$
 \mathcal M_\rho(b)=C_d(b)-\mathcal D_\rho(B_d(b)).
$$
It has $\mathcal M_\rho(0)=o(1)$ and derivative uniformly close to $S$ on one fixed small ball. Hence $b\mapsto b-S^{-1}\mathcal M_\rho(b)$ is a contraction for small $\rho$, giving $b_\rho=o(1)$. Smooth-input approximation and the finite-order bounds pass the actual metrics and embeddings to at least $C^2$ at this solution.

Shift the inner height by a constant to match its boundary value. Its radial derivative now differs from the exterior derivative only by one scalar $m$. Both developments have period $2\pi$ on the same metric germ. Formula (3) applied along the interpolated boundary jets gives
$$
 0=m\int_0^1\int_0^{2\pi}a_\tau\,d\theta\,d\tau.
$$
The coefficient $a_\tau$ remains strictly positive near the common positive cone, so $m=0$. The Darboux equation has a nonzero radial second-derivative coefficient there; it identifies the entire two-jets. One aligned horizontal frame and point then glue the two actual developments in $C^2$. The whole Cauchy trace, not merely finitely many Fourier observations, has now been matched.

## 4. Keeping a fixed analytic outer buffer and the finite flat collar

To retain the macroscopic R433 shoulder, first extend its original analytic radial ODE a fixed small distance beyond $r=1$. Its initial denominators, positive curvature and positive vertical normal are strict, so this extension exists on $r\le R_+=1+\delta$ for some fixed $\delta>0$. Take the auxiliary outer Dirichlet boundary in Sections 1–3 at $R_+$. The true grafted solution is then defined on a fixed positive annulus containing $r=1$, and converges there in every fixed smooth norm to the original height. The radial metric on this annulus is exactly the original analytic one.

Interior analytic elliptic regularity applies to the actual fully nonlinear height equation on this fixed annulus; see [Morrey, interior analyticity](https://doi.org/10.2307/2372830), or his *Multiple Integrals in the Calculus of Variations*, Section 6.7. Uniform ellipticity, a common finite low norm and common analytic coefficient bounds give uniform factorial interior derivative estimates. Consequently the two Cauchy traces at $r=1$ have uniformly bounded holomorphic extensions to one common angular strip.

Their difference tends to zero on every strictly smaller strip. Explicitly, if their Fourier coefficients have a common bound $Ce^{-\tau |j|}$, split the norm $\sum e^{\tau'|j|}|\widehat u_j|$ at $|j|=N$, where $0<\tau'<\tau$. The finite part tends to zero by the already proved real-circle convergence; the tail is bounded by a geometric series tending uniformly to zero as $N\to\infty$. The same argument includes the finite trace derivatives used below.

Choose once a sufficiently small positive transition width $\epsilon$ for the R433 construction. R429's analytic Cauchy majorant and continuous dependence on the smaller common strip apply to the grafted trace at $r=1$ for all sufficiently small $\rho$. Decrease the unchanged metric derivative from its original positive value to zero across this fixed transition and then keep the radial metric coefficient constant. This is the full unrestricted Darboux equation. It preserves complete Euclidean monodromy and gives the same $C^2$ seam arguments as R429.

The actual ruled extension from this flat exit to material radius $1.55$ depends continuously on its complete initial Cauchy data and their needed angular derivatives. The strict R433 area-Jacobian, normal and finite-ray margins persist. Thus the entire grafted disk, including the finite flat shoulder, exists for one fixed sufficiently small positive pair $(\epsilon,\rho)$. On every fixed outer compact region it converges in $C^2$ to the corresponding original R433 disk. The small replacement itself has horizontal diameter $O(\rho)$ and height difference $o(1)$, so the complete disk images also converge in Hausdorff distance.

## 5. Normal balls, visibility, and the stationary patch

On the true Hu core the section-curvature ratio is below one; on the sleeve and transition to the donor its limit is at most $2H<2.04$. On the fixed positive donor part it is below $6.2$ for small $\rho$, by the R433 bound $6.19350$ and the uniform physical Hessian estimates. The distant flattening layer retains its positive-semidefinite ordering bound, and the finite flat collar retains the strict R433 bound below $5.8493$. In particular everywhere
$$
 \max(|k_1|,|k_2|)/N_z<6.25.
$$
The horizontal Jacobian stays positive. The outer projected boundary is a positively oriented strictly convex Jordan curve by convergence of its spatial two-jets. The degree of the projected disk is therefore one inside this curve and zero outside. Positivity of the local degree excludes multiple preimages; openness excludes an interior point mapping to the boundary. Thus the entire modified disk is a graph over this convex domain. R426's vertical-section tangent-circle proof gives (1), including the center and outer boundary. Negative curvature in the Hu insertion does not invalidate that argument.

Fix the original R433 transition with strict displacement greater than $.3208$ and use the preceding whole-image convergence. Support functions are Lipschitz in the Hausdorff distance, so for small enough fixed $\rho$ the quarter-sector rotated images still have displacement $>.3208$. No convex-height assumption is made about the new Hu core.

The inner Hu patch is exactly flat and horizontal, with a rotational Euclidean material metric. Align its center with the vertical axis. If $P_\tau$ is material rotation and $R_\tau$ is spatial rotation about this axis, then
$$
 F_\tau=R_\tau\circ F_0\circ P_{-\tau}
$$
has exactly the same induced metric for every $\tau$, fixes that open patch pointwise, and is continuous in the $C^2$ topology. All normal-ball bounds are preserved by the spatial rotation. Its image is the rotated complete disk image, so the stated visible displacement occurs at $\tau=\pi/4$.

The order of choices is essential: fix the Hu model, $\lambda,\alpha$, the sleeve, its finite exceptional-mode perturbation, the Sobolev order, the auxiliary outer circle, and the positive flattening width first; then take one sufficiently small positive $\rho$ and solve the full mismatch. All large inverse constants are fixed before that last choice. This removes the genuine open-grip obstruction on the macroscopic disk while leaving the explicitly identified closed-surface problem open.
