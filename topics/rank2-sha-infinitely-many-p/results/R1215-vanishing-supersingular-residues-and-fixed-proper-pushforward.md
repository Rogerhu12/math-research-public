# R1215 — Vanishing of every supersingular residue and the fixed modular pushforward

**Status: proved intermediate result.** Date: 2026-12-07 (Asia/Taipei).
Session: Astra-rank2-Sha-405cb21f-20261207.

This strengthens the geometric realization in [R1214](R1214-a-single-coleman-residue-on-e289-for-the-original-whole-derivative.md). The source differential has zero residue at every supersingular end, so it has a unique class on the fixed proper modular curve. Its pushforward uses the fixed modular parametrization alone. The result does not prove the required nonvanishing as the study prime varies.

## 1. Objects and statement

Retain the actual sources, fixed old selector, fixed tame depletion and the notation of [R1205](R1205-the-full-original-mellin-derivative-on-the-fixed-e289-line.md), [R1207](R1207-the-original-scalar-through-two-fully-depleted-cm-theta-factors.md) and [R1213](R1213-the-full-original-measure-on-the-complementary-weight-cm-theta-product.md). Thus
$$
E:y^2=x^3+289,\quad \omega=dx/(2y),\quad\eta=x\omega,\quad
\alpha\beta=p,\quad v_p(\alpha)=0,\quad v_p(\beta)=1,
$$
and
$$
D_p=G_H(0)G'_S(0),\qquad A_p=12\alpha^3(\alpha^b-1).
$$
The positive integer $b$ and tame level $L$ are fixed. Exclude the same finite bad primes as R1214. Let $X=X_1(L)$ be the proper modular curve and $\phi:X\to E$ the fixed nonconstant map with
$$
\phi^*\omega=c\,\mathcal D_M f_E\,dq/q,\qquad c\in\mathbf Q^\times. \tag{1}
$$
One may construct $\phi$ from the $X_0$ parametrization and old degeneracy maps as in R1214. In particular it is invariant under the tame diamonds relevant to (1).

Write $Y$ for the ordinary special-fiber locus, including the cusps, and use its overconvergent de Rham cohomology. The original weight-two cusp differential is
$$
\theta_p=(\mathcal D_M\dot P)\,dq/q. \tag{2}
$$
It is overconvergent by R1213 on a strict neighborhood for each fixed $p$. Its construction gives an actual overconvergent differential $\psi_p$ such that
$$
\theta_p=(U-\beta)\psi_p. \tag{3}
$$
Explicitly, $\psi_p$ is obtained by differentiating
$U^2(U+R)\sum_{i=0}^{b-1}U^{b-1-i}R^i B_\Lambda(f)$ at the trivial character, applying $\mathcal D_M$, and multiplying by $dq/q$. The finite operators preserve a sufficiently small common strict neighborhood. Equation (3) is an equality of forms, not just a factorization of a scalar.

**Theorem.**

1. The residues of $\theta_p$ and $\psi_p$ at every supersingular annulus are zero.
2. There are unique classes $\vartheta_p,\Psi_p\in H^1_{\mathrm{dR}}(X_{\mathbf Q_p})$ restricting to $[\theta_p],[\psi_p]$.
3. With the fixed map (1),
$$
\boxed{\quad
\phi_*\vartheta_p
=A_p(1-\beta/\alpha)\frac{\deg\phi}{c}\,D_p[\omega].
\quad} \tag{4}
$$

No multiplication by the moving isogeny $[\beta^m-1]$ occurs in (4). In particular its factor $\alpha^m-1$ from R1214 has disappeared. The form $\theta_p$ and its class still depend on $p$.

## 2. Residues and the ordinary projector

The residue sequence for a smooth proper curve with the finite supersingular set removed gives an injection
$$
H^1_{\mathrm{dR}}(X_{\mathbf Q_p})
 \longrightarrow H^1_{\mathrm{rig}}(Y/\mathbf Q_p)
$$
whose image is the kernel of the boundary residue map. After a finite unramified scalar extension the residue target is a subspace of
$\bigoplus_{s\in\mathrm{SS}}\mathbf Q_p(-1)$, subject to the sum-of-residues relation. Frobenius acts on it as $p$ times a permutation of the finite set of ends.

The normalization of weight-two forms is
$$
U=p\Phi^{-1} \quad\text{on rigid cohomology}. \tag{5}
$$
Consequently $U$ induces an operator of finite order, denoted $R_{\partial}$, on the residue target. On a fine marked model one can include the finite tame diamond permutation in $R_{\partial}$. Equivalently work after the finite unramified extension with all markings and then descend. These changes do not affect the argument. If only the part seen by $\phi$ is retained, diamond averaging commutes with all operations and $\phi$ is diamond invariant.

For completeness, (5) is the Fourier normalization $\Phi=pV$ and $UV=1$; see Darmon–Rotger, *Diagonal cycles and Euler systems I*, §2.2, the relation preceding Lemma 2.2. The residue map is compatible with Frobenius.

Let $e=\lim_{n\to\infty}U^{n!}$ be the ordinary projector on a common overconvergent Banach space for the forms in question. Compactness gives its convergence: the positive slopes tend to zero; on the finite-dimensional unit-slope part, every unit eigenvalue to the factorial power tends to one and the nonconstant Jordan terms tend to zero. The residue map on this space is continuous, since each residue is a Laurent coefficient on a fixed sufficiently outer annulus. For every sufficiently large $n$, $R_{\partial}^{n!}=1$. Hence
$$
\operatorname{res}(\theta_p)=\operatorname{res}(e\theta_p). \tag{6}
$$

R1205's coefficient limit, after the fixed factor $U^b-1$ in R1207, identifies this ordinary projection:
$$
e\theta_p=A_pD_p\,(\mathcal D_M f_{E,\alpha})\,dq/q,
\qquad f_{E,\alpha}=(1-\beta V)f_E. \tag{7}
$$
Indeed $\alpha^{n!}\to1$; continuity and injectivity of the Fourier expansion identify the Banach-space limit with the uniform coefficient limit already proved there.

The right side of (7) has a proper cohomology class. The un-stabilized differential in (1) is a pullback from $E$, and its $V$-class is $\Phi/p$ applied to that proper class. Proper cohomology is stable under Frobenius. Thus the residue of (7) is zero. Equation (6) proves the first assertion for $\theta_p$.

Apply residues to (3):
$$
0=(R_{\partial}-\beta)\operatorname{res}(\psi_p).
$$
The operator $R_{\partial}-\beta$ is invertible because its eigenvalues are roots of unity minus a number of positive valuation. More explicitly, if $R_{\partial}^h=1$, its inverse is
$$
\frac{R_{\partial}^{h-1}+\beta R_{\partial}^{h-2}+\cdots+\beta^{h-1}}
     {1-\beta^h}.
$$
Therefore $\operatorname{res}(\psi_p)=0$ as well. The residue sequence proves existence and uniqueness of both proper lifts. This step is necessary: a pushforward from the proper curve is not applied to a class with unremoved residues.

## 3. Fixed proper pushforward and the two eigenlines

On proper cohomology put $U_X=p\Phi_X^{-1}$ and $U_E=p\Phi_E^{-1}$. The injection in the residue sequence is Frobenius equivariant, so uniqueness gives
$$
\vartheta_p=(U_X-\beta)\Psi_p. \tag{8}
$$
Functoriality of proper trace now applies to $\phi$ and yields
$$
\phi_*\vartheta_p=(U_E-\beta)\phi_*\Psi_p. \tag{9}
$$

The two $U_E$ eigenvalues are the distinct numbers $\alpha,\beta$. Since $E$ has split CM, the holomorphic line is the $\alpha$-eigenline of $U_E$: its $\Phi_E$ eigenvalue is $\beta$. Thus (9) lies in $\mathbf Q_p[\omega]$. It follows that
$$
\phi_*\vartheta_p=e_E\phi_*\vartheta_p
 =\phi_*e_X\vartheta_p
 =\phi_*[e\theta_p]. \tag{10}
$$
The middle commutation can be checked by the factorial powers of $U$, or directly on the two finite-dimensional slope decompositions.

Using (1), (5) and $\Phi_E[\omega]=\beta[\omega]$ gives
$$
[(\mathcal D_M f_{E,\alpha})dq/q]
=(1-\beta/\alpha)\,\phi^*[\omega]/c.
$$
Insert this into (7) and (10), and use
$\phi_*\phi^*=(\deg\phi)\operatorname{id}$. This proves (4).

Every scalar outside $D_p$ in (4) is nonzero. In particular
$\alpha^b\ne1$ by the complex Weil absolute value $\sqrt p$, and
$\alpha\ne\beta$ by their different $p$-adic valuations.

## 4. The pairing which detects the coefficient

Normalize the alternating de Rham pairing so that
$\langle[\eta],[\omega]\rangle=1$. This agrees with the residue reader
$-\operatorname{res}_O(F_\eta\,\cdot)$ of R1214 on the holomorphic line, since $F_\eta=-t^{-1}+O(t)$ and $\omega=(1+O(t))dt$. Projection formula and (4) give
$$
\boxed{
\langle\phi^*[\eta],\vartheta_p\rangle
=A_p(1-\beta/\alpha)\frac{\deg\phi}{c}\,D_p.
} \tag{11}
$$
Thus the test is a pairing on one fixed proper curve with one fixed second-kind class.

In contrast, for every rational function $R$ regular on the two Frobenius eigenvalues,
$$
\langle R(\Phi_E)\phi_*\vartheta_p,[\omega]\rangle=0. \tag{12}
$$
Frobenius preserves the holomorphic CM line, and an alternating pairing vanishes on that line against itself. An algebraic correspondence on $E$, or a map to an isogenous elliptic curve, also preserves the Hodge filtration; applying it first does not change this conclusion. This is the precise scope of the obstruction to reading (11) through a reciprocity formula which only sees the quotient by $\mathrm{Fil}^1$. It does not assert that an unprojected de Rham family is equal to the present projected class.

The distinction matters for Darmon–Lauder, *Stark points on elliptic curves via Perrin-Riou's philosophy*, Conjecture 3.2: its displayed observation pairs a Frobenius transform with a holomorphic differential. It is conjectural in the stated generality and does not supply the missing second-kind pairing (11).

## 5. What is still required

R295 proves that $D_p\ne0$ is sufficient for the finiteness of the entire usual primary Sha of the rank-two curve $E_{17}$. It does not prove the converse. The infinitude required in the topic README is still unproved.

The new fact here is the vanishing of all the actual local residues and the consequent removal of the moving map in R1214. The primitive coefficient and the source retain their $p$ dependence. In particular (11) does not create a fixed rational differential whose good reductions could be fed directly into a $p$-curvature algebraicity theorem. To finish by this route one must prove that this particular pairing is nonzero at infinitely many study primes.

### References

- H. Darmon and V. Rotger, *Diagonal cycles and Euler systems I: A p-adic Gross–Zagier formula*, Ann. Sci. Éc. Norm. Supér. (4) 47 (2014), §2.2, especially the Frobenius normalization and Lemma 2.2. [Author PDF](https://www.math.mcgill.ca/darmon/pub/Articles/Research/62.DR-Diagonal1/paper.pdf).
- V. Pilloni, *Overconvergent modular forms*, Ann. Inst. Fourier 63 (2013), Proposition 6.2. [Published PDF](https://www.numdam.org/item/10.5802/aif.2759.pdf). The fixed-local-weight-disk application is made in R1213.
- H. Darmon and A. Lauder, *Stark points on elliptic curves via Perrin-Riou's philosophy*, 2021, Conjecture 3.2. [Published author PDF](https://www.math.mcgill.ca/darmon/pub/Articles/Research/74.DL-PR/paper.pdf).
