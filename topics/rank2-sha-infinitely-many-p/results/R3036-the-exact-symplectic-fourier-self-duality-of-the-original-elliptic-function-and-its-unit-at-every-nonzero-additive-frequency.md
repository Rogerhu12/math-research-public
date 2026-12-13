# R3036 — The exact symplectic Fourier self-duality of the original elliptic function and its unit at every nonzero additive frequency

**状态：已证明（本文明确陈述的中间结论）；主目标尚未完成。**

完整原稿见 [来源笔记](../notes/2026-12-13-the-exact-symplectic-fourier-self-duality-of-the-original-elliptic-function-and-its-unit-at-every-nonzero-additive-frequency.md)。以下保留全部证明正文。

# The exact symplectic Fourier self-duality of the original elliptic function and its unit at every nonzero additive frequency

Let $E:y^2=x^3+225$, $K=\mathbf Q(\sqrt{-3})$, $f=90$, $\Lambda=\Omega\mathcal O_K$ in the differential $dz=dx/(2y)$, and $T_d=d\Omega/f$. Write $t(d)=\overline{\epsilon(d)}$ for $\psi((d))=\epsilon(d)d$. The character is primitive of conductor $(f)$ by [the full conductor calculation](../notes/2026-12-09-prime-power-reductions-of-a-fixed-mordell-weil-point-with-its-full-conductor-ninety-marking.md). We use [the fixed rational function on the original curve](../notes/2026-12-11-one-fixed-rational-function-and-four-fixed-differences-on-the-entire-division-algebra.md)
$$
 G(Z)=\frac1f\sum_{d\in(\mathcal O_K/f)^\times}t(d)E_1^*(Z+T_d).
$$
It is defined over $K$, regular at $O$, with $G(O)=0$. Its simple poles are the $-T_d$ above, with residues $t(d)/f$ relative to $dz$. Write $e_q$ for the Weil pairing in the convention specified below. Its inverse gives the same result here since $G$ is even.

**Theorem.** At every good split prime $q\nmid f$ the following identity holds in characteristic zero on the complete additive group $E[q]$, including $P=O$:
$$
            \sum_{U\in E[q]} e_q(U,P)\,G(U)
                     = q\,G([f]^{-1}P).                                  \tag{1}
$$
Here $[f]^{-1}$ is the inverse of scalar multiplication by $90$ on $E[q]$ itself. In particular the Fourier kernel, invariant differential, elliptic curve and old rational function on the two sides are all specified.

Fix $2/3<\beta<0.6759$. On the [short split conductors](../notes/2026-12-13-opposite-conductor-poles-for-two-cm-curves-four-simultaneously-empty-character-components-and-the-exact-relative-index-of-two-heegner-point-lattices.md), $q\asymp X$ and $p=P^+(q-1)>X^\beta$, discard a further $O_\beta(X^{1-\eta})$ conductors for a fixed $\eta>0$. For every remaining pair, every $P\ne O$ in $E[q]$, and every place of the values over $p$, both $G(P)$ and its additive Fourier coefficient are $p$-adic units. This holds at both splitting types of the study prime. At the trivial frequency the value is exactly zero.

Consequently convolution by $G$ is an integral automorphism on the additive augmentation summand after adjoining the prime-to-$p$ torsion values and pairing. For the genuine translated mixed first coefficients $M(t)$ of [the elliptic addition difference](../notes/2026-12-13-elliptic-addition-gives-an-integral-jacobi-transform-of-the-original-angular-coproduct-and-a-large-rank-for-the-translated-mixed-first-derivatives.md), the rank of the entire characteristic-$p$ translation matrix is exactly
$$
                      (q-1)^2(1-1/p).                                   \tag{2}
$$
Its nullspace is described by the two coordinate axes and $(q-1)/p$ further lines of additive frequencies. Each of these directions gives a vanishing sum on every parallel affine line in the physical plane, with no further directions giving identically vanishing line sums.

## Fourier transformation of the old poles

Put $A_\Lambda=\operatorname{area}(\mathbf C/\Lambda)/\pi$ and $\chi_w(z)=\exp((z\bar w-w\bar z)/A_\Lambda)$. Use $e_n(U,P)=\chi_P(nU)$ for $n$-torsion, with arbitrary complex lifts. For $V\notin\Lambda$ write
$$
 K_1(V,W,s)=\sum_{\gamma\in\Lambda}
 \frac{\overline{V+\gamma}}{|V+\gamma|^{2s}}\chi_W(\gamma)
$$
by continuation in $s$, and $E_1^*(V)=K_1(V,0,1)$. We use the functional equation at $s=1$ and the meromorphic Kronecker formula in [Bannai–Furusho–Kobayashi, Proposition 2.1 and Theorem 2.5](https://arxiv.org/pdf/0807.4007). In these conventions
$$
 K_1(V,W,1)=\chi_W(V)K_1(W,V,1).
$$
When $V,W$ are off the lattice, the second formula makes $K_1(V,W,1)$ meromorphic in $V$ for fixed $W$, with residue one at $V=0$.

For old torsion $T=T_d$ and nonzero $P\in E[q]$, partition the defining lattice sum by its classes modulo $q\Lambda$. In a half-plane of absolute convergence this gives
$$
 \sum_{U\in E[q]}e_q(U,P)K_1(T+U,0,s)=q^{2s-1}K_1(qT,P,s).
$$
Indeed $qU$ ranges over $\Lambda/q\Lambda$ and $\chi_P$ is trivial on $q\Lambda$. No input point is a pole. Continue to $s=1$. Choose $V\in E[q]$ with $fV=P$ and use $fV$ as the actual lift of $P$ in this sum. The phase $\chi_{fV}(qT)$ in the functional equation equals one: its alternating exponent is that of $fT$ and $qV$, both in $\Lambda$. Thus the contribution of $T$ to the transformed function at $P$ is exactly $qK_1(fV,qT,1)$.

Set
$$
       H(V)=\frac1f\sum_{d\in(\mathcal O_K/f)^\times}
                                t(d)K_1(fV,T_d,1).
$$
The second argument is periodic modulo $\Lambda$, so reindexing $d$ shows that the full transform at $P\ne O$ is $q\,t(q)^{-1}H(V)$. The function $H$ is meromorphic and elliptic in $V$. Translation of $fV$ by $\gamma\in\Lambda$ multiplies each summand by $\chi_{T_d}(-\gamma)$, and $\chi_{T_d}$ is trivial on $f\Lambda$. At $V=T_s$ its residue in $dV$ is
$$
             f^{-2}\sum_d t(d)e_f(-T_s,T_d).                            \tag{3}
$$
There are no poles elsewhere.

To identify (3), the additive pairing on $\mathcal O_K/f$ is perfect and $e_f([u]T_s,T_d)=e_f(T_s,[\bar u]T_d)$. If $s$ is a nonunit, the additive character in $d$ factors through a proper ideal divisor of $(f)$, since multiplication by $s$ has a nontrivial ideal kernel. Primitivity provides a unit congruent to one modulo that divisor on which $t$ is nontrivial. Reindexing by it shows that the sum vanishes. For $s$ a unit substitute $d'=\bar s d$. Since the curve descends to $\mathbf Q$, $\epsilon(\bar s)=\overline{\epsilon(s)}$ (equivalently conjugate the principal ideals in the CM ideal character). Thus $t(\bar s)^{-1}=t(s)$, and the sum at $s$ is $t(s)$ times the sum at $1$. This last sum is nonzero by invertibility of the finite Fourier transform, applied to $t$ extended by zero on the nonunits. The residue of $G$ at $T_s$ is $t(-s)/f$ when $s$ is a unit. Consequently $H=\kappa G+C$ for a nonzero constant $\kappa$ and a constant $C$.

Both old functions have zero trace under the translations by $E[f]$. For $H$ this follows termwise from the nontrivial character of the translations. For $G$, translation by $T_d$ simply permutes this full trace of the single completed zeta function, and $\sum_d t(d)=0$. Thus $C=0$. At the remaining Fourier frequency $P=O$, the untwisted lattice distribution gives $\sum_U G(U)=q t(q)^{-1}G(0)=0$ directly. We have proved the desired formula up to $\kappa t(q)^{-1}$ at every frequency. The scalar $t(q)$ is one at all the split primes here, since $\psi((q))=\varepsilon_K(q)q$ and $\varepsilon_K(q)=1$.

## The sign is fixed by an actual central value

Let $\mathcal F_q$ be the additive transform on the left of (1). The alternating pairing gives $\mathcal F_q^2=q^2$ and conjugates any scalar change of variables to the inverse scalar change. These facts applied to $G$ give $\kappa^2=1$ by taking $q$ large enough that the restriction of $G$ is nonzero. To fix the sign, use one split conductor with nonzero actual primitive central value as in [the prime-order angular mean](../notes/2026-12-12-power-saving-fourier-moments-of-the-actual-central-values-on-large-prime-order-angular-orbits.md). At that conductor write the split coordinates $(x,y)$ and extend $w_\chi(x,y)=\chi(x/y)$ by zero on the axes, for a nontrivial character in the indicated orbit. The Weil pairing is $\xi^{c(xv-yu)}$ against $(u,v)$ for some fixed $c\ne0$ in $\mathbf F_q$. The ordinary two Gauss sums give $\mathcal F_q w_\chi=q w_\chi$. Indeed on unit frequencies the two scalings contribute $\chi(-u/v)$ and the opposite Gauss product is $\chi(-1)q$. On either axis one nontrivial complete character sum vanishes. Also $w_\chi(-U)=w_\chi(U)$ and $w_\chi(fU)=w_\chi(U)$. Thus summing $(\mathcal F_qG)w_\chi$ first in either variable gives
$$
          q\sum_U G(U)w_\chi(U)=q\kappa\sum_U G(U)w_\chi(U).
$$
The sum on the right before the scalar is a nonzero multiple of the primitive central value by the two-sided CRT calculation in the elliptic addition note above. It follows that $\kappa=1$. The old residue comparison makes this the sign for every split conductor.

## Reduction at all nonzero frequencies

Remove finitely many study primes so that the fixed function has a nonconstant reduction with its old pole divisor and the original curve has good reduction. The $q$-torsion is étale at $p$ and its nonzero points miss both $O$ and the old poles. For ordinary $p$ discard the power-saving exceptional set in [the moving Frobenius theorem](../notes/2026-12-13-no-short-relation-among-the-two-moving-study-prime-frobenius-labels-and-fixed-split-labels-at-large-angular-conductors.md) with fixed coefficient range $1$. The orders of both CM multipliers $\pi_p,\bar\pi_p$ in the two split coordinates modulo $q$ are divisible by $p$. Any nonzero vector has a nonzero coordinate, so its orbit under study Frobenius has length divisible by $p$. This applies at both places of $K$ above $p$. For inert $p$, Frobenius over the degree-two residue field acts by $-p$, whose residue modulo $q$ likewise has order divisible by $p$ outside the cyclotomic exceptional set of that theorem. For both types, any zero of the reduced $G$ on nonzero $q$-torsion would give at least $p$ distinct zeros, since $G$ is defined over the residue field of $K$. Its degree on $E$ is the fixed $|(\mathcal O_K/f)^\times|$. For $p$ larger than this degree, such a zero is impossible. Integrality follows from avoiding the poles. Equation (1) now proves the unit assertion for every frequency.

Over the integers of the unramified local field containing these values and the pairing, $q^2$ is invertible and the Fourier transform diagonalizes additive convolution. The constant character has eigenvalue zero and all the other eigenvalues are units. In particular the integral inverse on the augmentation summand has multipliers $1/(qG([f]^{-1}P))$ for $P\ne O$.

Finally the mixed reading in the elliptic addition theorem convolves the value vector of $G$ twice with $L(x,y)=\ell(x/y)$ on the unit coordinates and zero elsewhere, where $\ell:\mathbf F_q^\times\longrightarrow\mathbf F_p$ is a surjective additive discrete logarithm. Its squared Fourier multiplier modulo $p$ is $\ell(u/v)^2$ on the unit frequencies and zero on the axes (an overall sign before squaring depends on the pairing convention). The exact unit theorem leaves precisely the frequencies claimed in (2). The remaining null directions are the two axes and the lines $u/v\in\ker\ell$. Sums on all translates of a line are identically zero exactly when all its dual-line Fourier coefficients vanish, by ordinary Fourier inversion on the quotient. The alternating pairing identifies a line with its own annihilator. This proves the line-sum assertion. In particular any point of the nonzero support of $M$ has at least one other support point in each of $(q-1)/p+2$ distinct directions, giving at least $(q-1)/p+3$ support points. The unshifted mixed reading $M(O)$ is the original first permitted angular test. Determining whether that specified value survives for infinitely many distinct $p$ remains open.
