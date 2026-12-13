# R3024 — Elliptic addition gives an integral Jacobi transform of the original angular coproduct and a large rank for the translated mixed first derivatives

**状态：已证明（本文明确陈述的中间结论）；主目标尚未完成。**

完整原稿见 [来源笔记](../notes/2026-12-13-elliptic-addition-gives-an-integral-jacobi-transform-of-the-original-angular-coproduct-and-a-large-rank-for-the-translated-mixed-first-derivatives.md)。以下保留全部证明正文。

# Elliptic addition gives an integral Jacobi transform of the original angular coproduct and a large rank for the translated mixed first derivatives

Let $E:y^2=x^3+225$, $K=\mathbf Q(\sqrt{-3})$, $f=90$, and let $G$ be [the complete old rational Eisenstein function](../notes/2026-12-11-one-fixed-rational-function-and-four-fixed-differences-on-the-entire-division-algebra.md). In the invariant differential of that construction and lattice $\Omega\mathcal O_K$,
$$
       G(X)=\frac1f\sum_{d\in(\mathcal O_K/f)^\times}
              \overline{\epsilon(d)}\,E_1^*(T_d+X),\qquad
       T_d=d\Omega/f,\qquad \psi((a))=\epsilon(a)a .
$$
It is algebraic, invariant under the six units and has $G(0)=0$. Its pole divisor has fixed degree $D$ and consists of simple poles at the old points $-T_d$. For $P,Q,t\in E[q]$ define the genuine rational addition difference
$$
       C_t(P,Q)=G(t+P+Q)-G(t+P)-G(t+Q)+G(t).
$$
For all sufficiently large good $p,q$ with $p\ne q$, these values are integral at every prime above $p$. Indeed the $q$-torsion and the old torsion sections are étale with coprime orders there and the finitely many bad primes of the rational function are excluded. The old zeta addition formula also writes $G$ as the weighted sum of the Weierstrass chord slopes with the $T_d$. No auxiliary function on the two inputs is being chosen.

Let $q$ split in $K$ and let $p>3$ divide $q-1$. Fix a cyclic quotient $c:\mathbf F_q^\times\to\Delta$ of prime order $p$, a generator of $\Delta$ and its associated additive log $\ell:\mathbf F_q^\times\to\mathbf F_p$. Write $m=(q-1)/p$. Identify $E[q]$ with the additive group $\mathbf F_q^2$ using a generator of its rank-one $\mathcal O_K/q$-module. Put $\mathcal U=(\mathbf F_q^\times)^2$, $P_a$ for the torsion point indexed by $a$, $\rho(a)=c(a_1/a_2)$ and
$$
              F=\sum_{a\in\mathcal U}G(P_a)[\rho(a)] .
$$
In a tensor square of the angular group ring let $\Delta_*[g]=[g]\otimes[g]$. Form the two-variable tensor $B_t$ by summing $C_t(P_a,P_{a'})[\rho(a)]\otimes[\rho(a')]$ over $a,a'\in\mathcal U$.

**Theorem.** Write $X,Y$ for the two generator differences and reduce integral coefficients at a place over $p$. Up to total degree strictly less than $p-1$,
$$
 B_0(X,Y)=J_+(X,Y)J_-(X,Y)F(X+Y+XY)
              \pmod {p,(X,Y)^{p-1}},                                 \tag{1}
$$
where
$$
 J_+=\sum_{u\ne0,1}[c(u)]\otimes[c(1-u)],\qquad
 J_-=\sum_{u\ne0,1}[c(u)]^{-1}\otimes[c(1-u)]^{-1}.
$$
Both Jacobi elements already are units integrally at $p$, since their augmentations equal $q-2$.

On [the retained large-order split conductors](../notes/2026-12-13-opposite-conductor-poles-for-two-cm-curves-four-simultaneously-empty-character-components-and-the-exact-relative-index-of-two-heegner-point-lattices.md) put $b=v_\pi Z$ for the original real Heegner quotient at the totally ramified order prime. The first nonzero homogeneous piece of $B_0$ has degree exactly $2b<p-1$. Its coefficient at each $X^iY^{2b-i}$ is
$$
       (q-2)^2\binom{2b}{i}\,[X^{2b}]F\ne0\pmod p.
$$
In particular $[XY]B_0\ne0\bmod p$ is equivalent to $b=1$ and suffices for triviality of the full usual $\Sha(E/\mathbf Q)[p^\infty]$.

For all the good split pairs above, put $M(t)=[XY]B_t\bmod p$ for $t\in E[q]$. The span of all additive translates of this vector, over the algebraic closure of the residue field, has dimension at least
$$
       \left\lfloor\frac{q^2-1}{D}\right\rfloor
                    -(2q-1)-\frac{(q-1)^2}{p}.                       \tag{2}
$$
Thus the actual translated mixed reading has rank bounded below by a positive constant times $q^2$ as $p,q$ tend to infinity. Equation (1) picks out precisely the origin among these readings.

## The elliptic marking and its first surviving grade

The normalization of $F$ at a primitive angle agrees up to a $p$-unit with the single true central value $L_K(\psi\chi,1)/\Omega_E$, with simultaneous inversion of all angular characters if needed. Here is a direct check for the two-sided modulus. Write $P_a=a\Omega/q$ in the split residue coordinates, before taking rotations. Then $T_d+P_a$ has representative $(qd+fa)\Omega/(fq)$. In the absolutely convergent Hecke deformation of the defining Eisenstein sum, group lattice vectors by their residue $v=qd+fa$ modulo $fq$. The old character factor is $\overline{\epsilon(q)}^{-1}\overline{\epsilon(v)}$, and the anticyclotomic character at the two new primes equals the character of $a$, since the scalar $f$ has angular value one. At the central value the Eisenstein summand over each congruence class is $(fq/\Omega)\sum 1/v$ with its Hecke continuation. Each ideal prime to $fq$ has six generators. Consequently the evaluated marking is the corresponding imprimitive Hecke value for $\bar\psi\chi$ times $6q/(\Omega\overline{\epsilon(q)})$ in these period conventions. Conjugation of ideals replaces it by the $\psi\chi^{-1}$ convention. The old positive period and $\Omega$ differ by fixed algebraic normalization. All the scalar changes are units at the large primes $p\ne q$. At nontrivial primitive angles the new Euler factors are ramified, and at the augmentation the imprimitive central value is zero. This is the full two-sided counterpart of the one-sided CRT calculation in the fixed-function note.

The coefficients of $F$ belong locally to unramified integers at $p$ before evaluating the angle, by good reduction and prime-to-$p$ division. At a primitive angle the ratio of the normalized $A$ and $C$ central values is $Z^2$ times a fixed unit, by [the real point comparison](../notes/2026-12-13-one-real-heegner-point-quotient-generates-the-square-root-of-the-relative-usual-tate-shafarevich-order-ideal-at-all-large-coefficient-places.md). The normalized $C$ value is a unit at the order prime: [the absolute radicand order formula](../notes/2026-12-13-a-totally-positive-central-value-radicand-for-the-absolute-auxiliary-sha-ideal-and-vanishing-of-its-tautological-class-group-component.md) applies also to $C$, and its $p$-primary augmentation component vanishes. Indeed the integral spherical table of $C$ has augmentation $(a_q(C)-2)$ times its fixed nonzero old toric period, a $p$-unit by regularity. Its primitive values are then $p$-units, and the exact global toric norm for $C$ in the common two-curve comparison gives a $p$-unit order of the auxiliary group itself. Hence the primitive value of $F$ has integral valuation $2b$. We have $2b<p-1$ by [the global Weil height bound](../notes/2026-12-13-a-global-height-bound-for-the-real-heegner-point-quotient-including-the-common-auxiliary-sha-divisor-and-projective-coincidence-depths.md). In an unramified coefficient ring a primitive value of valuation below $p-1$ has exactly that initial $X$-degree modulo $p$: in the expansion of degree at most $p-1$ the first coefficient which is a unit gives its distinct valuation, and multiples of $p$ have valuation at least $p-1$. This proves the assertion for $F$.

## Jacobi factors and the two horizontal axes

For the part of $G(P_a+P_{a'})$ with both coordinates of $w=a+a'$ nonzero, write $a_i=w_i u_i$, $a'_i=w_i(1-u_i)$. Summation over $u_i\ne0,1$ gives exactly $J_+J_-\Delta_*F$ before reduction. For $w_1=0$ one has $a'_1=-a_1$. Its free nonzero coordinate contributes $mN_{\rm diag}$, where $N_{\rm diag}=\sum_{g\in\Delta}[g]\otimes[g]$ and $c(-1)=1$. The second zero-coordinate case gives the same norm by inversion. The double-zero summand is zero by $G(0)=0$. Thus the boundary terms belong to the ideal generated by the diagonal norm. The two single-input subtractions in $C_0$ give multiples of the separate norms. Modulo $p$ each separate norm is the corresponding generator difference to power $p-1$, and the diagonal norm is $(X+Y+XY)^{p-1}$. This proves (1). Taking the leading form using the valuation of $F$ proves all its asserted unit coefficients and the equivalence for $[XY]B_0$. The original Selmer dimension is at most $2b$ by the unsquared Pfaffian bound, giving the indicated usual primary consequence.

On one split division line there is also a full integral formula. Put $F_1=\sum_{a\in\mathbf F_q^\times}G(aP)[c(a)]$ for a generator $P$ of the line. The similarly labeled two-input addition difference is exactly
$$
      J_+\Delta_*F_1-m(F_1\otimes N+N\otimes F_1),\qquad
                            N=\sum_{g\in\Delta}[g] .
$$
The input sums equaling zero in the division line contribute $G(0)=0$. This version uses the same old rational function and the original one-sided marking.

## An additive Fourier calculation on the complete two-dimensional torsion

Extend $L(a)=\ell(a_1)-\ell(a_2)$ by zero off $\mathcal U$. The sum of $L$ is zero over the residue field. Therefore all three terms of $C_t$ other than $G(t+P_a+P_{a'})$ disappear in its mixed first coefficient, and $M$ is the double additive convolution with $L$ of the value vector of $G$. Reflection in both coordinates preserves $L$, so either sign convention for additive convolution gives the same row. Fix a primitive $q$th root $\xi$ in the residue algebraic closure and use the positive sign in the finite Fourier transform. For $u\ne0$,
$$
  \sum_{x\ne0}\xi^{ux}=-1,\qquad
  \sum_{x\ne0}\ell(x)\xi^{ux}=\vartheta+\ell(u),\quad
                         \vartheta=\sum_{x\ne0}\ell(x)\xi^x.
$$
At zero both sums are zero in characteristic $p$. Consequently on unit frequencies $(u,v)$ the multiplier of the first convolution is $\ell(v)-\ell(u)$, and it is zero on both axes. The second convolution squares this multiplier. Exactly $2q-1+(q-1)^2/p$ frequencies are lost. This calculation applies without any condition on the Frobenius at the order prime.

The value matrix of $G$ on translates of $E[q]$ has rank at least $\lfloor(q^2-1)/D\rfloor$. Indeed choose that many different translates. Their poles are disjoint after reduction because a difference between two old pole sections cannot be nonzero $q$-torsion. Any nonzero linear combination therefore is a nonzero rational function with at most $D\lfloor(q^2-1)/D\rfloor<q^2$ poles counted with multiplicity, and cannot vanish at all $q^2$ evaluation points. The additive Fourier transform diagonalizes this translation matrix since $p\ne q$, so its rank equals the number of nonzero additive frequencies. The squared multiplier kills at most the indicated number of frequencies. This proves (2).

For higher angular coefficients one can do the character calculation integrally. In the coefficient group ring with an additive $q$th root of unity, the two opposite one-dimensional group-valued Gauss sums multiply to $q-mN$. Evaluation at a nontrivial angular character gives $q$ by the opposite Gauss-sum formula and $c(-1)=1$, while evaluation at the trivial character gives $1$. Thus at unit frequencies the group-valued additive transform of $[\rho(a)]$ equals $[c(v/u)](q-mN)$, and on the axes it is a multiple of $N$. Every grade less than $p-1$ consequently has its exact inverse-angular binomial multiplier modulo $p$ on the unit frequencies.

In particular the translated system has many independent rows even under the hypothesis of an extra original divisible direction. The original unshifted scalar is the row $M(0)$, whose nonvanishing for infinitely many order primes does not follow solely from the rank of the whole translation matrix.
