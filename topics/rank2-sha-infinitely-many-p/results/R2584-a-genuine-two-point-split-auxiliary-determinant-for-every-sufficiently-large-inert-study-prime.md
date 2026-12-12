# R2584 — A genuine two-point split auxiliary determinant for every sufficiently large inert study prime

**状态：已证明（本文明确陈述的中间结论）；主目标尚未完成。**

完整原稿见 [来源笔记](../notes/2026-12-12-a-genuine-two-point-split-auxiliary-determinant-for-every-sufficiently-large-inert-study-prime.md)。以下保留全部证明正文。

# A genuine two-point split auxiliary determinant for every sufficiently large inert study prime

Let $E/\mathbf Q$ be one of the fixed Gaussian or Eisenstein rank-two curves of [R2572](../notes/2026-12-12-an-unconditionally-nonzero-oriented-mixed-artin-product-of-two-independent-rational-points.md), with CM field $K$. Fix independent rational points $P,Q$. For **every sufficiently large rational prime $p$ inert in $K$**, there is a constant $C_p$ with the following property. For every $e>C_p$ there exist a good ordinary rational prime $q$ split in $K$, an orientation over $q$, and an ordering $(P_1,P_2)$ of $(P,Q)$ such that:

* The $p$-part of $\bar P_1$ is primitive in $E[p^{2e}]$ as a module over $\mathcal O_K/p^{2e}$. Its prime-to-$p$ part has one of two fixed orders. In particular $q$ splits completely in $\mathbf Q(E[p^{2e}])$.
* Let $A$ be the $p$-part of $[(-p)^e]\bar P_1$ and let $B$ be the usual $[p^e]$-Kummer Frobenius of $P_2$ over $\mathbf F_q$. In any integral $\mathbf Z/p^e$-basis of $E[p^e]$,
$$
 v_p(\det(A,B))+v_p(w_q(P_1))\le C_p .
$$
The first row uses an ordinary rational integer multiple of $P_1$. Both rows come from the same rational prime. The conclusion holds without a congruence or density restriction inside the inert study primes.

## Choosing the two fixed torsion orbits

Choose once a good rational prime $\ell$ split in $K$, with prime factor $\mathfrak l$. Choose $T_1$ and $T_2$ generating $E[\mathfrak l]$ and $E[\mathfrak l^2]$ respectively. Over a finite Galois extension containing them, choose a rational function with divisor $d([T_1]-[T_2])$, $d=\operatorname{ord}(T_1-T_2)$. Norm it to $K(E)$ to obtain $F$. Its positive and negative divisor orbits are disjoint by their different orders. They are also disjoint from the conjugate divisor because the conjugate points are in the other $\ell$-slot. In particular $F$ is a unit at $O$. Write $G=D\log F$ in the fixed rational Néron differential. The difference $G-G^c=D\log(F/F^c)$ has a pole, by the disjoint divisor supports, and is nonconstant. Exclude a fixed finite set of primes for these models, divisor multiplicities, and the given points.

For each remaining inert $p$, put $L=K_p$, the unramified quadratic extension of $\mathbf Q_p$, and $\pi=-p$. The Frobenius on $E/\mathbf F_p$ has trace zero, so Frobenius over $\mathbf F_{p^2}$ is $[-p]$. In particular $[\pi]$ permutes the fixed divisor of $F$, with multiplicities: on its prime-to-$p$ torsion support it acts as an element of $\operatorname{Gal}(\overline K/K)$ by the good-reduction Frobenius at $(p)$. This proves the distribution $\prod_{S\in E[\pi]}F(X+S)=d_\pi F([\pi]X)$ without requiring $\pi$ to fix each geometric section. The formal $\mathcal O_L$-module at $p$ is a Lubin–Tate formal module for $\pi$: the endomorphism has linear term $\pi$ and reduces to the $p^2$-power series on the parameter. Here the ordinary height of the formal group over $\mathbf Z_p$ is two; its height as a formal $\mathcal O_L$-module is one.

Let $S_e$ be compatible primitive generators of $E[\pi^e]$. All $p$-power torsion is formal. The local Lubin–Tate torsion field is totally ramified and its image is all of $(\mathcal O_L/p^e)^\times$. The global field $M_e=K(E[p^e])=K(S_e)$ has the same Galois group over $K$ and a unique place above $p$.

## The global product in quadratic coefficients

Use
$$
 b_e(P)=F([\pi^e]P+S_e)/F(S_e)\in M_e^\times .
$$
At good places outside $p$ take the negative sum of the valuations of this number times the usual arithmetic Frobenius translation of a $\pi^e$-division of $Q$, divided by $S_e$ in the free rank-one module over $\mathcal O_L/p^e$. Denote the sum by $U_e(P,Q)$. As in R2572, the sign uses the arithmetic Artin convention. Division by $\pi^e$ and division by $p^e$ differ by the rational sign $(-1)^e$, which does not affect the determinant assertion.

The unique prime-to-$p$ torsion lift $H_P$ of the rational reduction of $P$ belongs to $E(\mathbf Q_p)$ and is fixed by $[\pi]$. Indeed its reduction is in $E(\mathbf F_p)$ of order dividing $p+1$, and the prime-to-$p$ torsion reduction map is injective. Put $z_Q=\log_E(Q-H_Q)\in p\mathbf Z_p$. The approximation, norm-compatibility and Wiles reciprocity arguments of R2572 work over $L$ with coefficient ring $\mathcal O_L$. More explicitly the local quotient of $b_e(P)$ by the value of $g(X)=F(H_P+X)/F(X)$ at $S_e$ lies in $1+p^{e+1}\mathcal O_{M_{e,p}}$ and is a $p^e$-th power. All terms are regular units on the appropriate residue disks for large $p$, since the reduction order of the fixed nontorsion point eventually exceeds any fixed bound. The distribution constants in the numerator and denominator of $g$ cancel. The sum of its invariant logarithmic derivatives at the primitive $\pi^e$-torsion is $(\pi^e-\pi^{e-1})(G(H_P)-G(O))$, by subtraction of the imprimitive orbit. [Wiles's norm-compatible reciprocity formula](https://doi.org/10.2307/1971143) over the unramified quadratic local field thus evaluates the original Artin symbol. The other fixed bad places give zero by local divisibility of $Q$ for large $p$. Global reciprocity gives
$$
 U_e(P,Q)=(1+p^{-1})z_Q\,(G(H_P)-G(O))\pmod {p^e}.
$$

Let $\iota$ act on the quadratic coefficient ring by conjugation. Since $H_P,H_Q$ and the formal logarithms are rational over $\mathbf Q_p$, set
$$
 D(H)=(G-G^c)(H)-(G-G^c)(O).
$$
The antisymmetric two-point sum $(1-\iota)\{U_e(P,Q)-U_e(Q,P)\}$ is the reduction of
$$
 C=(1+p^{-1})\bigl(z_QD(H_P)-z_PD(H_Q)\bigr).
$$
For all sufficiently large inert $p$ the algebraic torsion points $H_P,H_Q$ avoid the fixed finite zero and pole sets of the nonconstant function $D$: their orders tend to infinity, and the torsion points in any fixed finite set have bounded orders. The two logarithms are linearly independent over $\overline{\mathbf Q}$ by the $p$-adic analytic subgroup theorem, as justified in R2572 for the same independent rational points. Thus $C\ne0$. Its valuation $C_p$ is nonnegative and fixed as $e$ varies.

## Identification at the same split auxiliary prime

Outside the fixed exceptions $F(S_e)$ is a unit; the reduction of $S_e$ has $p$-power order, whereas the divisor points have order $\ell$ or $\ell^2$. When the numerator has nonzero valuation, the prime-to-$p$ component of $[\pi^e]\bar P$ equals a divisor point $T$ of $F$, and its $p$-part equals $-\bar S_e$. As $\pi$ is a rational integer and $P$ is rational, this prime-to-$p$ component is fixed by the rational residue Frobenius. An inert rational auxiliary would send the nontrivial $\mathfrak l$-component to the disjoint conjugate slot, which is impossible. Thus $q$ splits in $K$. At the resulting degree-one prime, Frobenius fixes the primitive $p^{2e}$-component of $\bar P$: multiplication by $(-p)^e$ sends it to a generator of the free rank-one $\mathcal O_L/p^e$-module. Its own $\mathcal O_L$-annihilator is exactly $p^{2e}$. CM-linearity gives the full splitting asserted in the statement.

At an oriented prime of $K$ the only conjugate torsion point that can contribute is $S_e=-A$, giving a unique place of $M_e$ above it in the product. Let $B$ be the ordinary Kummer translation of the other rational point. Its contribution before conjugation is a common signed divisor multiplicity times $w_q(P)$ times $B/(-A)$, up to the rational sign for $\pi^e$. The weight identity follows by multiplying the formal intersection with $T$ by its prime-to-$q$ order and using the $q$-adic logarithm. Subtracting conjugation gives, up to a unit and that same integer weight,
$$
 \frac{B}{A}-\overline{\frac{B}{A}}.
$$
Choose an integral CM basis identifying $E[p^e]$ with $\mathcal O_L/p^e$. The last expression is $(B\bar A-\bar B A)/N(A)$, with $N(A)$ a unit. In a $\mathbf Z_p$-basis $1,\omega$ for the unramified quadratic ring the numerator equals the ordinary two-row determinant times $\pm(\omega-\bar\omega)$, a unit. This yields the same determinant valuation in every integral basis. Since the fixed divisor multiplicities are $p$-units, the nonzero original value modulo $p^{C_p+1}$ forces at least one weighted determinant, in one of the two orderings, of valuation at most $C_p$.

The mixed determinant supplies a strong second-point reading for every sufficiently large supersingular study prime in this CM setting. The genuine usual Kummer row of $P_1$ at $q$ further multiplies $A$ by the generally nonrational CM Frobenius quotient $(\psi(v)-1)/(p^e(-p)^e)$. The center of R2580 reads that ordinary determinant. These two readings have not been identified with the original integer moment.
