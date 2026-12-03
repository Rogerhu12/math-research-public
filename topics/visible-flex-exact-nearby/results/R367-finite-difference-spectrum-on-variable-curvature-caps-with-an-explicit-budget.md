# R367. A finite difference spectrum on a positive variable-curvature cap and an explicit overhanging budget

**Proved.** On any smooth positive-curvature metric disk with a known positive Codazzi reference, any positive smooth boundary spectrum of the **traceless difference** and any one boundary phase are attained by a genuine positive Codazzi tensor with the same determinant. The difference is nowhere zero. The proof starts at the fixed reference by an explicitly justified homogeneous real-linear Beltrami boundary theorem; no metric homotopy is needed. The entire resulting phase is a unique smooth graph, with strict pointwise ordering as the anchor phase varies.

The explicit polynomial cap below has pole-to-rim length $<2.713$, rim radius $1.31$, polar slope $-.185$, and, for any positive difference half-spectrum at most $.90$, every actual principal curvature $<2.575$. These are finite-amplitude bounds for a true disk immersion. Small spectrum gives an embedded disk; at the stated full finite range, the global closed geometry is to be obtained from the hypotheses of [R364](R364-finite-belt-improved-grip-and-held-with-a-complete-closed-tube-window.md), after a genuine matching. This theorem does not yet match the actual belt in [R362](R362-finite-exact-negative-belt-with-a-fixed-open-grip-and-large-normal-balls.md).

The comparison tensor changes the winding problem: it is the **difference** Hopf coefficient that has zero global winding. The actual Hopf coefficient on a variable-$K$ disk has an inhomogeneous equation and can have the radial negative index already present in the reference. The constant-$K$ restriction of [R365](R365-finite-principal-spectrum-and-ordered-full-phase-on-overhanging-spherical-caps.md) is therefore not an obstruction to this theorem. Equality of the entire two-row Cauchy boundary still remains to be solved.


Let a smooth oriented Riemannian closed disk with Gaussian curvature $K>0$ have a known smooth positive Codazzi tensor $S_0$ of determinant $K$. Use a fixed global smooth conformal disk coordinate. The example below supplies the reference by a smooth strictly convex rotational meridian extending beyond its equator. Choose a smooth positive rim function $d$, a marked boundary point and a phase, measured in the regular conformal frame. There exists a smooth positive Codazzi tensor $S$ with determinant $K$ such that on the rim the traceless part of $S-S_0$ has positive eigenvalue $d$ and at the marked point its complex coefficient has the prescribed phase. That difference has no zero anywhere. The tensor integrates to an actual disk immersion. Same-side principal curvature and the disk length are explicitly bounded in the example below. Its immersion can be concluded embedded for sufficiently small $d$ by the small-data estimate below. A bound on focal curvature alone at larger $d$ leaves global normal pairs to check.

## Equation and proof

Write $g=e^{2\omega}|dz|^2$, $z$ on the closed unit disk, and $S=hI+\left(\begin{smallmatrix}\Re w&-\Im w\\-\Im w&-\Re w\end{smallmatrix}\right)$ in the regular orthonormal conformal frame. Put $q=e^{2\omega}w$ and $p=q-q_0$. The equations are
$$
 h(z,q)=\sqrt{K+e^{-4\omega}|q|^2},\qquad
 p_{\bar z}=e^{2\omega}\partial_z[h(z,q)-h(z,q_0)],\qquad
 |p|=e^{2\omega}d\quad\hbox{on the rim}.
$$
The positive eigenvalue of the *traceless difference* equals $|p|e^{-2\omega}$. This measurement uses the difference of the full tensors before taking a norm.

For the trace $H=2h$, Ricci commutation on a surface for a Codazzi tensor of determinant $K$ gives $\Delta S=\nabla^2 H+K(2S-Hg)$. Differentiating $\det S=K$ twice gives $\Delta K=(\operatorname{cof}S):\Delta S+2\sum\det(\nabla_i S)$. The two equalities imply
$$
 (\operatorname{cof}S):\nabla^2 H
 =\Delta K-4K^2+KH^2-2\sum\det(\nabla_i S).
$$
At an interior maximum of $H$ each $\nabla_i S$ is traceless, hence has nonpositive determinant. Since $S>0$, $H^2\le4K-\Delta K/K$ at that point. Writing $w_0=e^{-2\omega}q_0$ gives the uniform global estimate
$$
 H^2\le\max\{\sup_D(4K-\Delta K/K),\quad
 4\max_{\partial D}[K+(|w_0|+d)^2]\}.
$$

Here are the variable-coefficient details needed to apply the zero-winding boundary theorem for the round disk. At $q$ the differentiated Hopf equation reads
$$
 q_{\bar z}=\frac{e^{-2\omega}}{2h}
 (\bar q q_z+q\overline{q_{\bar z}}-4\omega_z|q|^2)
     +\frac{e^{2\omega}K_z}{2h}.
$$
Subtract the same identity at $q_0$ keeping both coefficients of the differentiated unknown at $q$. The other terms involve differences of smooth coefficient functions at $q$ and $q_0$, multiplied only by derivatives of the reference and the known metric. On the bounded range above they have modulus at most $C|p|$. The sum of the moduli of the two displayed coefficients of differentiated $p$ is $e^{-2\omega}|q|/h<1$, uniformly by the trace bound and $\min K>0$. Therefore $|p_{\bar z}|\le k|p_z|+C|p|$ with $k<1$ and $C$ independent of derivatives of the solution.

Initialize at the fixed reference, without imposing rotational symmetry on the metric or its tensor. Put $p=\lambda P$. Divide the difference equation by $\lambda$ using $[h(z,q_0+\lambda P)-h(z,q_0)]/\lambda=\int_0^1 D_qh(z,q_0+t\lambda P)P\,dt$. The system extends smoothly to $\lambda=0$, where the interior becomes the homogeneous real-linear linearization at $q_0$, with smooth coefficients, a uniformly elliptic Beltrami principal symbol and lower terms linear in $P,\bar P$. Keep $|P|=e^{2\omega}d$ and one phase fixed for this scaled start. The zero-parameter problem has a solution by the following auxiliary continuation. Solve explicitly for $P_{\bar z}$, writing $P_{\bar z}=\mu P_z+\nu\overline{P_z}+bP+c\bar P$, $|\mu|+|\nu|<1$. Multiply the four smooth coefficient functions by $t\in[0,1]$. At $t=0$ the solution is the zero-free holomorphic outer function with given positive boundary modulus, obtained by harmonic extension of its logarithm and choice of additive conjugate constant for the phase. At all $t$ the normalized linearized boundary row has the same elliptic index and reflected zero test as proved in the next paragraph. The a priori inequality $|P_{\bar z}|\le k|P_z|+C|P|$ has fixed constants, and the following uniform two-sided similarity, reflection and Schauder bounds apply verbatim to $P$ for this entire homotopy. They provide closedness and hence a zero-free solution at $t=1$. The inverse there gives local continuation to positive $\lambda$ in the scaled system. Beyond that start continue the original unscaled problem with $|p|=\lambda e^{2\omega}d$, bounding $\lambda$ away from zero on every remaining compact subinterval.

For completeness, the analytic continuation argument applies as follows. At a zero-free solution use $V=\delta p/p$. The fixed-modulus boundary row is $\Re V=0$, and the phase pins $\Im V(z_*)=0$. The principal symbol is Beltrami elliptic, the real line on the boundary satisfies complementing, and the linearized operator has index one before pinning by homotopy of its principal symbol to the Cauchy–Riemann operator. For that operator one can solve the real boundary value via the harmonic extension and its conjugate after a particular bulk solution, with exactly the imaginary constants undetermined. After pinning the index is zero. The homogeneous equation obeys $|V_{\bar z}|\le k|V_z|+C_V|V|$. Doubling by minus-conjugate and boundary circle inversion gives a complex scalar on the sphere, continuous and locally $W^{1,p'}$, $p'>2$. Generalized analytic functions with this inequality have isolated zeros of positive index unless identically zero: write $V_{\bar z}=\mu V_z+\nu V$, $|\mu|\le k, |\nu|\le C_V$, solve $\sigma_{\bar z}-\mu\sigma_z=\nu$ and use the holomorphic function in a quasiconformal coordinate of $e^{-\sigma}V$. A complex scalar on the sphere has total zero index zero. The pinned zero forces a zero kernel, giving an isomorphism and local continuation.

In the actual equation the constants for $p$ depend only on known coefficients and bounds above. The same factorization gives a uniform bound for $\sigma$ by the $L^{p'}$ inverse of $I-\mu\mathcal B$ near $p'=2$, where $\mathcal B$ is the Beurling transform. Zeros have positive index, while the continued boundary winding is zero, so $p$ is nowhere zero. Applying the maximum principle to the holomorphic factor and its reciprocal gives
$$
 e^{-2\|\sigma\|_\infty}\min_{\partial D}e^{2\omega}d
 \le |p| \le e^{2\|\sigma\|_\infty}\max_{\partial D}e^{2\omega}d .
$$
Divide $p$ on a collar by a positive smooth extension of its known boundary modulus. Reflect the result across the circle using target inversion $v\mapsto 1/\bar v$; the uniform compact annular range makes the resulting inequality $|v_{\bar z}|\le k|v_z|+C$ uniform across the boundary. A local cutoff and the same Beltrami inverse give a uniform $W^{1,p'}$ bound, hence Hölder control. In sufficiently small boundary charts apply the complementing first-order Schauder estimate to $\log v$ with known real part zero. The known coefficients and source, composed with the Hölder-bounded solution, have uniform Hölder norm there. This gives $C^{1,\alpha}$ and boots to all higher fixed orders using the metric, reference, and boundary data. Compactness yields the solution at each closed endpoint, thus at $\lambda=1$. A smooth immersion follows on the simply connected disk from Gauss–Codazzi. The analytic inputs are Ahlfors–Bers, *Riemann's mapping theorem for variable metrics*, DOI 10.2307/1970141, and Agmon–Douglis–Nirenberg, *Estimates near the boundary for solutions of elliptic partial differential equations satisfying general boundary conditions II*, DOI 10.1002/cpa.3160170104.

For fixed reference and $d$ replaced by $\epsilon d$, $0<\epsilon\le1$, the trace bound and the constants in the **upper** similarity estimate are uniform even as $\epsilon\to0$. Thus $\|p\|_\infty=O(\epsilon)$. Both the traceless and trace parts of $S-S_0$ are $O(\epsilon)$ since $h(z,q)$ is smooth on the bounded range. Integrate the frame and position equations along a bounded-length family of paths from the center after pinning the pole frame: the resulting immersions converge $C^1$ to the reference. Whenever that reference immersion is embedded, as in the explicit rotational example below, compact $C^1$ stability of embeddings makes the nearby immersions embedded for sufficiently small $\epsilon$. This does not supply a numerical full normal-pair bound at the finite spectrum of an external seam.

## An explicit overhanging meridian and a finite physical curvature budget

Take the meridian arclength $s=Rx$, $0\le x\le1$, $R=1310/483$, with
$$
 a(s)=R[x-.700x^3+.183x^5].
$$
It has $a'(0)=1$, vanishing even derivatives at zero, $a''(s)<0$ away from zero and $-1<a'(s)<1$ for $s>0$. The surface of revolution has height derivative $\sqrt{1-(a')^2}$ (choose height increasing from pole). Near zero this is $s$ times a smooth even positive function. The regular closed polar disk is strictly convex. At the rim
$$
 a_*=1.31,\quad v=-37/200,\quad
 .75018<C_0=\sqrt{1-v^2}/a_*<.75019,\qquad
 .20259<A_0=K_*/C_0<.20260,\qquad .15198<K_*<.15199.
$$
In waist normal convention its radial real Hopf center is $(C_0-A_0)/2\in(.27379,.27380)$.

Put $j=x^2$, $D=1-.700j+.183j^2$, so $K=(4.2-3.66j)/(R^2 D)$. For any radial function $f(j)$ one has $\Delta f=R^{-2}[4jf_{jj}+(2+2(1-2.1j+.915j^2)/D)f_j]$. To verify the finite upper bound, with $u=1-j$ direct substitution gives
$$
 6.63-(4K-\Delta K/K)
 =\frac{3\sum_{i=0}^5 c_i u^i}{1716100(61u+9)(183u^2+334u+483)^2},
$$
where, in increasing powers, the coefficients are
$$
 (14361504129,49204650089133,49728770540178,46252552007378,
 17350829407533,7747594451649).
$$
Every coefficient is positive. For any prescribed difference $0<d\le.90$ the boundary trace is bounded by $2\sqrt{.15199+(.27380+.90)^2}<2.48$. Consequently $H\le\sqrt{6.63}<2.575$ and every principal curvature lies in $(0,2.575)$. This leaves a normal focal radius greater than $.388$ and the pole-to-rim length is less than $2.713$. These estimates refer to the actual tensor supplied by the full disk theorem.

## Phase rank and winding at a prospective join

The real radial reference is measured at the same intrinsic cut, including its $K$, circumference, and slope. On a genuine strictly positive shoulder in the belt frame put $q_s=(A-C)/2-iM$ and $q_{0,s}=(C_0-A_0)/2$ using the negative choice of its normal. In the regular polar-cap frame the difference has angular coefficient $e^{-2i\theta}\overline{q_s-q_{0,s}}$ up to a nonzero real scale and fixed normal sign. The difference boundary theorem therefore requires $\operatorname{wind}_\theta(q_s-q_{0,s})=-2$, with no imposed value on $\operatorname{wind}_\theta q_s$. In particular an actual nonzero polar coefficient can have degree zero while its difference has degree $-2$. This removes the requirement to generate an umbilic merely to change the *actual* winding. For the polynomial disk its scalar center is the explicit interval above.

The remainder is functional. For any proposed full rim coefficient $p_{\partial}$ with winding zero in the regular frame one may impose its modulus and its argument at one marked point and obtain the entire positive disk. To join, its *entire resulting argument* must equal $\arg p_{\partial}$ along the rim. A real pair of axis equalities or the degree cannot substitute for this functional identity. Metric matching and this phase identity have not been shown for the finite negative donor. Without the join, neither whole-surface injectivity nor its full two-sided normal radius follows.


## Uniqueness and strict phase order of the whole cap graph

The proof of R365 extends to this difference equation with no sign change. Since $p$ is zero-free on the disk, write $p=e^P$. After eliminating the conjugate left derivative, its equation is a real-linear Beltrami principal pair applied to $P_z,\overline{P_z}$, with smooth lower coefficients depending on $z,P,\overline P$ and the known $q_0$. The principal coefficients are those at $q=q_0+e^P$. On any fixed bounded $P$ range and fixed smooth reference their ellipticity is strict because $K$ is bounded below. Smoothness holds even when $q_0+e^P=0$, since the positive square root $h=\sqrt{K+e^{-4\omega}|q|^2}$ does not vanish.

Take two solutions with the same modulus and anchor phase; choose their logarithms agreeing at that anchor. The difference $W=P_1-P_2$ satisfies
$$|W_{\bar z}|\le k|W_z|+C|W|,\qquad k<1,$$
by retaining the principal pair at $P_1$ and treating coefficient differences times the bounded derivatives of $P_2$ as lower terms. The real mean-value formula is applied on a bounded box containing the two $P$ images; it does not posit solutions along the intervening segment. On the boundary $\Re W=0$ and $W$ vanishes at the anchor. The doubled scalar zero-index proof given above forces $W=0$. Thus the no-zero branch is unique.

Its smooth dependence on the anchor phase $\delta$ follows from the already proved invertible linearization. Put $V=\partial_\delta P$, so $V(z_*)=i$ and $\Re V=0$ on the boundary. The same homogeneous inequality and doubled zero argument show that $V$ cannot vanish at a boundary point. Hence $\Im V>0$ at every boundary point. Uniqueness makes the solution periodic in $\delta$ with period $2\pi$, and the phase map at any boundary point has degree one, by continuity along the boundary from $z_*$. It is therefore an orientation-preserving smooth circle diffeomorphism. For the radial reference and reflection-invariant data the equivariant constructions and uniqueness give the same half-turn and axial reflection conclusions as R365. These symmetries fix the axis values of the mixed row; they do not solve its full angular match.

## Exact algebra behind the displayed physical numbers

All decimals defining the meridian and the positive-coefficient polynomial are terminating rationals. At the rim one has exactly
$$K_*={13041\over85805},\qquad C_0^2={38631\over68644},\qquad A_0={K_*\over C_0}.$$
The stated two-sided bounds for $C_0,A_0,K_*$ follow by squaring positive rational endpoints and multiplication. In particular $(C_0-A_0)/2\in(.27379,.27380)$. The positive-coefficient identity for $6.63-(4K-\Delta K/K)$ follows by putting the displayed radial $K$ over its common denominator and expanding in $u=1-x^2$; the numerator and denominator are explicit in the proof and strictly positive for $0\le u\le1$. No approximate mesh or floating-point maximum is used. Finally
$$4\bigl(.15199+(.27380+.90)^2\bigr)<(2.48)^2,
\qquad 6.63<(2.575)^2,
\qquad {1310\over483}<2.713.$$
These rational inequalities provide the complete finite principal-curvature and length budget used here.

Analytic references are the primary articles of L. V. Ahlfors and L. Bers, *Riemann's mapping theorem for variable metrics* (1960), §1 Lemmas 3–5 and the plane mapping results, [DOI 10.2307/1970141](https://doi.org/10.2307/1970141), and S. Agmon, A. Douglis and L. Nirenberg, *Estimates near the boundary for solutions of elliptic partial differential equations satisfying general boundary conditions II* (1964), [DOI 10.1002/cpa.3160170104](https://doi.org/10.1002/cpa.3160170104). The complementing real boundary line, index calculation, reflection zero test and nonlinear closedness are supplied in this proof and R365, rather than assumed as an existence theorem for the desired nonlinear cap.
