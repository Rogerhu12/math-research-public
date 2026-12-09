# R1458 — 两组三进秩一旁分支的完整普通纯wild分布恒零

**状态：已证明（本文明确陈述的中间结论）；主目标尚未完成。**

完整原稿见 [来源笔记](../notes/2026-12-09-the-complete-split-ordinary-wild-distributions-of-the-two-rank-one-ternary-components.md)。以下保留全部证明正文。

# Vanishing of both complete wild distributions in the rank-one sectors of the two ordinary ternary neighbours

Use the two marked lifts of the [three ordinary projective periods](../notes/2026-12-08-three-ordinary-projective-periods-and-the-two-ternary-neighbours-of-the-reference-pairs.md). Put $K=\mathbf Q(\sqrt{-3})$, $\delta=\sqrt{-3}$, and write $\psi_d=\varphi_d|\cdot|^{1/2}$ for the unitary normalization of the CM character of $E_d:y^2=x^3+d$, with the absolute-value convention giving center $1/2$ for $\psi_d$ and $1$ for $\varphi_d$. Let $p=\pi\bar\pi>5$ belong to the same ordinary split ray, in the original physical embedding $v_p(\pi)=1$. The unit root is $\alpha=\bar\pi$. The split ray is taken as in the original fixed old normalization, so the finite parts on the chosen principal generator are one; equivalently the square roots $\varphi_{-50}$ and $\varphi_{10}$ have this same ordinary unit root on this ray. One may also use their individual ordinary roots in the argument below. All the boundedness and vanishing statements are unchanged by this latter convention.

Use the compact quaternionic algebra $(-3,-5)$ and its indicated copy of $K$. Retain the dyadic line, the choice between the two quinary inducing lines, the archimedean test and the entire ternary character including its uniformizer. If $\eta_9$ is the ternary cubic in that calculation, the negative-determinant high components have full toric characters $\Omega=\nu_-\eta_9^{-1}$ and $\Omega=\nu_+\eta_9^{-1}$, respectively. Their central factors over $K$ are the ordered pairs
$$
(-72,-1620000),\qquad(36,2025).
\tag{1}
$$
This statement concerns precisely these old components of the coefficient $-50$ and $10$ lifts. There is no assertion here about the positive-determinant high components or their residual low terms. If a second old place is moved, its toric decomposition must also be taken before applying the assertion.

On each component the entire trivial-tame ordinary projective Mellin measure on $\Gamma=1+p\mathbf Z_p$ is zero. In particular its unit mass, its integral against $\log_p t$, and all of its continuous wild moments vanish. This is an assertion about the original split study place and these fixed marks.

## The primitive cell and the toric character

For the selected old factors write $f$ for the corresponding global automorphic vector with the spherical vector at $p$, in the marked quaternionic transfer. An old isotypic projection can be taken over a fixed coefficient extension. Identify the split torus at $p$ with diagonal matrices modulo scalars, with $t$ acting by $\operatorname{diag}(t,1)$. For $n\ge1$ and $c\in(\mathbf Z/p^n)^\times$, write $C_{n,c}$ for the ball $[t:1]$, $t\equiv c\bmod p^n$. Its vertex $v_{n,c}$ has lattice
$$L_{n,c}=\mathbf Z_p(c,1)+p^n\mathbf Z_p^2.$$
The full inverse image of this ball in the primitive vectors is exactly $L_{n,c}\setminus pL_{n-1,c}$, with $L_{0,c}=\mathbf Z_p^2$. In the common split chart the normalized ordinary boundary value is
$$
\eta_f(C_{n,c})=\alpha^{-n}\{f(v_{n,c})-\alpha^{-1}f(v_{n-1,c})\}.
\tag{2}
$$
Vertex values here retain the other adelic coordinates of $f$. In the split Schrödinger lattice description one takes the characteristic function of the indicated lattice and subtracts the characteristic function of its imprimitive sublattice. The two indices are $p^n$ and $p^{n+1}$, giving exactly the two unit-root multipliers in (2). Equivalently apply the ordinary spherical recursion with $a_p=\alpha+p/\alpha$ to the oriented edge and its refinements. It gives (2) for the marked vector at every vertex and additivity on its children. This local calculation is the [ordinary primitive-vector formula (14)](../notes/2026-12-08-the-arithmetic-unitary-group-and-a-finite-ordinary-brandt-model-for-the-three-original-logarithmic-periods.md). The polarization coefficient $5$ is a unit here: replacing the second coordinate in a self-dual split basis by its polar dual changes that coordinate by a fixed unit. Using the original basis throughout fixes $[t:1]$ and the Weyl marks. No class-number-one assertion about the new quaternion order is needed. The spherical values at fixed old level range over a finite definite class table. Thus (2) is bounded, as is also direct from the original bounded theta measure.

Let $\chi$ be a nontrivial finite character of $\Gamma$ extended trivially on $\mu_{p-1}$. Its conductor exponent is $n\ge2$. Summing (2) gives
$$
\int_{\mathbf Z_p^\times}\chi(t)\,d\eta_f([t:1])
 =\alpha^{-n}\sum_{c\in(\mathbf Z/p^n)^\times}\chi(c)f(v_{n,c}).
\tag{3}
$$
For each parent the sum of $\chi$ over its $p$ children is exactly zero. The remaining sum runs through the entire set of unit labels. It uses the same base vertex $v_{n,1}$ since $v_{n,c}=\operatorname{diag}(c,1)v_{n,1}$.

The right-hand side is proportional by nonzero Haar and stabilization factors to the global toric period with character $\Omega\chi$ (or its inverse with the contragredient convention) on the translate with $p$-vertex $v_{n,1}$. To see the complete labeling, insert the local compact torus projectors at $2,3,5$ with the old characters already specified. At unramified places outside $p$ the integral unit groups fix the spherical vectors, and at infinity one uses the original weight-two torus test. Since the ideal class group of $K$ is trivial, the finite integral units and the infinite torus surject onto $K^\times\backslash\mathbf A_K^\times/\mathbf A_{\mathbf Q}^\times$. In this description one divides by the diagonal global unit action; $\chi$ is trivial on $\mu_6$. The relation coming from the principal element $\delta$ preserves the already chosen ternary switch sign, since its $p$-unit ratio $\delta/\bar\delta=-1$ has trivial $\chi$. The local characters at the two places above $p$ are inverse. The $p$-unit integral on the translate is the finite normalized counting sum in (3), and its index is nonzero in characteristic zero. In particular vanishing of the full toric functional implies vanishing of (3).

## The sign at every pure wild character

The exact [54-curve certificate](../notes/2026-12-08-actions-certificate-for-the-fifty-four-fixed-cubic-twists.md) gives sign $-1$ for each of $E_{-72},E_{-1620000},E_{36},E_{2025}$, with conductors $15552,388800,972,24300$ in that order. We need the signs themselves as well as the rank identifications. For each one and each such $\chi$ the weight-normalized Hecke character $\psi_d\chi^{\pm1}$ remains conjugate self-dual. Its sign equals that of $\psi_d$. Here are all local contributions.

The old places $2,5$ are inert: their primes are generated by rational integers and the unramified anticyclotomic character there is trivial. At the ramified prime over $3$ its square is rational; the value of an unramified character of odd $p$-power order there is consequently one. Thus the entire old epsilon factors, including their uniformizer terms, are preserved. At infinity nothing changes. Other finite places away from $p$ are unramified with additive conductor zero. At the split place write $\xi,\xi^{-1}$ for the two local wild characters on $\mathbf Q_p^\times$. Both have conductor $p^n$. With the trace additive character the two standard additive characters agree. The product of their normalized Gauss sums is $\xi(-1)=1$, as follows by the ordinary primitive Gauss sum and its inverse-character Gauss sum. The extra unramified factors are powers with the same exponent of the product $\psi_{d,\pi}(p)\psi_{d,\bar\pi}(p)=1$; the wild unramified uniformizer values likewise cancel. The two original unramified epsilon factors at $p$ have product one. Thus the total sign is still minus, including when $\chi$ is replaced by $\chi^{-1}$. The untwisted case is exactly the cited sign table.

The functional equation forces the central values of these twisted CM factors to vanish. Factorization of base change with $\Omega\chi$ gives the two factors of the appropriate row in (1) with reciprocal twists. Waldspurger's toric-period formula on the indicated algebra therefore makes the global functional zero, on every choice of vector in that marked representation. There is no need to compare the phases of two local square roots. This proves that (3) is zero at every nontrivial wild character. At the trivial character one should not drop the parent term of (2).

## The augmentation and all lower layers

Push the restricted measure on $\mathbf Z_p^\times$ to $\Gamma$ by $t\mapsto t/\omega(t)$, summing over the complete tame fiber, and call the result $\mu$. For a unit generator $\gamma$ of $\Gamma$ write $\Gamma_r=\Gamma/\Gamma^{p^r}$. Its Fourier coefficients are the character values of this same bounded measure. Write $M=\mu(\Gamma)$. Finite Fourier inversion on each $\Gamma_r$ now gives the mass $M/p^r$ on each of its $p^r$ cosets: the trivial character is the only Fourier coefficient still unaccounted for. These coset values are uniformly bounded by (2), in one fixed finite extension after the chosen old normalizations. Therefore $M=0$, and every coset mass is exactly zero. More generally, if one only uses toric vanishing above a fixed conductor, inversion at successively higher levels gives equal masses on every collection of lifts of a fixed lower coset. Boundedness then gives zero for each lower coset by the same argument. All locally constant functions are accounted for, and their uniform density gives vanishing on every continuous function. This proves the assertion also at $\chi=1$ and for the logarithmic integral.

The positive-determinant components of the same ternary transfer still contain rank-two factors, and the coefficient $10$ packet has the residual low term described in the cited calculation. Nothing in this vanishing removes those terms or transfers a nonzero supersingular rank-one augmentation to this ordinary branch.
