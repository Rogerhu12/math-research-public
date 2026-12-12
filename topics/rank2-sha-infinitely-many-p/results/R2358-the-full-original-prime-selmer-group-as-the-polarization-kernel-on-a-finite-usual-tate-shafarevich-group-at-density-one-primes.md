# R2358 — The full original prime Selmer group as the polarization kernel on a finite usual Tate–Shafarevich group at density-one primes

**状态：已证明（本文明确陈述的中间结论）；主目标尚未完成。**

完整原稿见 [来源笔记](../notes/2026-12-12-the-full-original-prime-selmer-group-as-the-polarization-kernel-on-a-finite-usual-tate-shafarevich-group-at-density-one-primes.md)。以下保留全部证明正文。

# The full original prime Selmer group as the polarization kernel on a finite usual Tate–Shafarevich group at density-one primes

Let $E=E_{225}:y^2=x^3+225$, $K=\mathbf Q(\sqrt{-3})$. The same construction works simultaneously for $E_{5625}$. The prime $r$ below is the prime in the **usual Selmer group of this fixed curve**; a different prime $p$ supplies a degree-$r$ auxiliary field. Write $\Sha$ for the entire usual Tate–Shafarevich group.

**Theorem.** Fix $32/17<A<2$. For all but $o(R/\log R)$ of the primes $R<r\le2R$, there are $\gg_A R^{A-1}/\log R$ primes $R^A<p\le2R^A$, $p\equiv1\bmod 6r$, giving the following construction. Take the degree-$r$ quotient $F/K$ of the anticyclotomic tame ring class field of conductor $p$ and its degree-$r$ reflection subfield $L/\mathbf Q$, the fixed field of a complex conjugation in $F$. Put
$$
 R_L=\operatorname{Res}_{L/\mathbf Q} E,\qquad
 B=\ker(N:R_L\longrightarrow E),\qquad
 \lambda:B\longrightarrow B^\vee=R_L/E .
$$
Here $E$ in the quotient is diagonal. Then $B$ is an abelian variety of dimension $r-1$ and analytic rank zero, $\lambda$ is its natural polarization of degree $r^2$, and $\Sha(B/\mathbf Q)$ and $\Sha(B^\vee/\mathbf Q)$ are finite. There is a natural identification
$$
 \operatorname{Sel}_r(E/\mathbf Q)
 \ \simeq\
 \ker\left(\Sha(B/\mathbf Q)\xrightarrow{\lambda_*}
                      \Sha(B^\vee/\mathbf Q)\right).
 \tag{1}
$$
Thus the finite group on the right contains the original rational points modulo $r$ and has quotient $\Sha(E/\mathbf Q)[r]$ by those points. For $E_{225}$ it has size at least $r^2$. It is the radical of the Cassels–Tate pairing on $\Sha(B)$ formed with $\lambda$ in the second variable. If the radical has order $r^2$ for $E_{225}$, the rank lower bound already forces $\Sha(E_{225}/\mathbf Q)[r^\infty]=0$. The construction leaves the size of the radical to be bounded.

## Choosing many ordinary auxiliaries for most original primes

Put $X=R^A$. Apply [Fouvry, *On binary cyclotomic polynomials*, Lemma 7](https://msp.org/ant/2013/7-5/ant-v7-n5-p07-p.pdf) to the moduli $6r$, residue one, and the interval $(X,2X]$. Choose any $1/A<\theta<17/32$ so $6R<X^\theta$ for large $R$. Apart from $O(R/(\log R)^2)$ integer moduli in the relevant dyadic block the lower bound is $\gg_A X/(R\log R)$. In particular it holds outside that many prime indices $r$.

For every candidate $p$ let $g=(p-1)/(6r)\ll X/R$. Use the true integral full derivatives $Dc_{6g},Dv_{6g}$ and their Gaussian height bound from [large-order tame nonvanishing](../notes/2026-12-12-large-order-tame-nonvanishing-at-almost-every-study-prime-and-unmasked-descent-of-the-native-numerator-order.md), with $D$ fixed. Here $g\gg X/R$ and lies beyond the finite missing indices. The product over $g\ll X/R$ of the nonzero entries of both rows has logarithmic size $O((X/R)^2\log X)$. At most $O((X/R)^2)$ primes of $(X,2X]$ divide this product. Each such $p$ belongs to at most one candidate prime $r$ since $R^2>2X$ for large $R$. Hence the number of indices $r$ losing at least half the lower bound is
$$
                 O\big((X/R)\log R\big)=o(R/\log R).
$$
At the remaining pairs, the interior generator of tame order $r$ with label $6g$ is a unit branch for both rows. The ordinary square, genuine individual interpolation and equivariance of complex vanishing give central nonvanishing for both curves at *all* nontrivial characters of this degree-$r$ quotient. Here $r>3$, so $K\cap\mathbf Q(\mu_r)=\mathbf Q$. More generally all characters with tame order divisible by $r$ in the full degree-$M$ angular group, $M=(p-1)/6$, can be ensured nonvanishing at every finite wild twist: in the preceding product use all nonzero derivatives up to $O((X/R)\log X)$ instead. This costs $O((X/R)(\log R)^3)$ exceptional $r$, still $o(R/\log R)$. For each tame order $d$ divisible by $r$, apply the two small coprime multipliers of the cited theorem at $M/d\le g$ to cover both possible Galois orbits.

## The field and the rank-zero factors

The ring class description over this class-number-one field uses reduction of $\alpha/\bar\alpha$ for principal ideals $(\alpha)$, modulo $\mu_6$. This kills the ambiguity of the Eisenstein generator and rational local scalars. At a split prime the local unit ratio is surjective onto the cyclic group of order $(p-1)/6$ on the tame quotient: one split coordinate can be varied with the other held fixed. The finite sixth-root factors in the CM characters disappear on this quotient. Thus the degree-$r$ field used here is the one read by the original ordinary angular measure. It is cyclic over $K$, unramified outside $p$, totally ramified at both places over $p$, and dihedral of order $2r$ over $\mathbf Q$, since complex conjugation inverts the angular quotient.

For any ring class quotient in this construction write $\Gamma$ for its cyclic group over $K$. The rational Tate module of $\operatorname{Res}_{F/\mathbf Q}E$ decomposes over an algebraic coefficient field as the sum, with multiplicities, of
$$
       \operatorname{Ind}_{G_K}^{G_{\mathbf Q}}(\phi_E\chi),\qquad
       \operatorname{Ind}_{G_K}^{G_{\mathbf Q}}(\bar\phi_E\chi),
                  \qquad \chi\in\widehat\Gamma ,
 \tag{2}
$$
with avatars in the chosen Tate convention. This is induction in stages applied to the two CM lines over $K$. Each is an eigensystem of a weight-two CM newform of trivial nebentype, because the angular character is trivial on rational ideles and the base elliptic form has trivial nebentype. Conjugating ideals interchanges the conjugate line with the first line and inverts $\chi$, so the central nonvanishing established on the first line suffices on both. Rational Galois orbits are the corresponding modular abelian factors, by the construction of the newform quotients and Faltings' isogeny theorem. In particular, for $[F:K]=r$, the complement of $\operatorname{Res}_{K/\mathbf Q}E$ in $\operatorname{Res}_{F/\mathbf Q}E$ up to isogeny has rank zero and finite entire $\Sha$ by the [Kolyvagin–Logachev rank-zero theorem](https://www.mathnet.ru/eng/aa47) for modular abelian varieties, applied to CM theta newforms as in [Miller and Yang, Lemma 2.3](https://arxiv.org/pdf/math/0003114). In the degree-$r$ reflection permutation representation the trivial representation occurs once, and its complement has only nontrivial characters after restriction to $\Gamma$. Consequently $B$ is made up of the same analytic-rank-zero factors. The claim also follows by inducing the nontrivial characters in this permutation representation directly. The isogenous dual likewise has finite points and finite $\Sha$.

These finite-level assertions use Shapiro's identification for Weil restriction, including local factors place by place, to identify its usual $\Sha$ with that over the original field. Passing through an isogeny changes points and usual $\Sha$ only by finite kernels and cokernels. For the latter statement the kernel is bounded by a finite isogeny Selmer group and the cokernel by the quotient by a fixed integer, finite on $\Sha$ since each primary component is cofinitely generated.

## Torsion and rational points

In these anticyclotomic ring class quotients the torsion is exactly $E(K)_{\rm tors}$. For $\ell\ne p$, all $\ell$-power torsion fields of $E/K$ are unramified at the good prime $p$, whereas the quotient is totally ramified there. For $\ell=p$, any nonzero $p$-torsion point in a Galois anticyclotomic quotient over $\mathbf Q$ would yield all of $E[p]$: over $K$ its $\mathcal O_K$-span is stable and at an ordinary prime complex conjugation interchanges the two CM lines. At an inert prime the CM module is a line over $\mathbf F_{p^2}$. The Weil pairing would put $\mu_p$ in this field, impossible since its maximal subfield abelian over $\mathbf Q$ has Galois group over $K$ of exponent at most two, whereas $[K(\mu_p):K]=p-1$. This also proves the torsion claim in the higher finite angular quotients used below.

We know $E(F)/E(K)$ is finite by (2). For $P\in E(F)$, $\gamma P-P$ is then a torsion point for each $\gamma\in\Gamma$. The torsion is fixed, so $\gamma\mapsto\gamma P-P$ is a homomorphism from the order-$r$ group to the fixed torsion. For large $r$ it is zero. Hence $E(F)=E(K)$ and $E(L)=E(\mathbf Q)$. In particular $B(\mathbf Q)=E(\mathbf Q)[r]=0$.

## All local norms and the exact Selmer kernel

The extension $L/\mathbf Q$ has locally surjective norm on $E$ at every place. At $p$ it is totally ramified. The inequalities $r>2\sqrt p+2$ and $p\equiv1\bmod r$ show that $r\mid\#E(\mathbf F_p)$ would force the Frobenius trace to equal two by Hasse's bound. A norm-$p$ Eisenstein integer of trace two has norm $1+3b^2$ for an integer $b$. Then $r>3$ dividing $p-1$ would force $r^2\mid p-1$, impossible here. Thus $E(\mathbf Q_p)$ is $r$-divisible by good reduction, since $p\ne r$. Multiplication by $r$ is the norm of a diagonal local point.

At a finite prime other than $3,p$ the dihedral closure is unramified. A Frobenius reflection has a fixed letter in the degree-$r$ coset permutation action, giving a base local factor. The identity does also. In the remaining case $L$ is locally an unramified extension of degree $r$. The norm on the connected smooth reduction is onto by Lang's theorem and cyclic cohomology over finite fields. On the formal filtration, the successive residue-field traces are onto; successive lifting and completeness give surjectivity on the formal group. At the finitely many bad reduction primes, choose $r$ prime to every geometric component-group order. The local norm also covers the remaining quotient since on diagonal classes it acts by $r$. At $3$, the inertia is a reflection of order two since $K/\mathbf Q$ ramifies there and $F/K$ is unramified there. Its normalizer in the odd dihedral group is itself, so the decomposition group fixes a letter. At the real place complex conjugation fixes a letter as well. This proves local surjectivity, including at $r$.

Over a splitting field the norm is sum on $E^r$, so its kernel is connected. The principal product polarization on $R_L$ identifies the dual of the norm with the diagonal, giving $B^\vee=R_L/E$ and $\ker\lambda=E[r]$ diagonally. Over $F$, write $B$ using its first $r-1$ coordinates. An integral unimodular change of coordinates takes its diagonal $E[r]$ to $E[r]$ in the first factor only. Therefore $B^\vee_F\simeq E^{r-1}$, as $E/E[r]\simeq E$. In particular $B^\vee(F)[r]=0$ by torsion stability. The group $B^\vee(\mathbf Q)$ is finite of order prime to $r$. It follows from the isogeny exact sequence that
$$
                H^1(\mathbf Q,E[r])\ \longrightarrow\
                                      H^1(\mathbf Q,B)
 \tag{3}
$$
is injective and its image is the kernel of the map to $H^1(\mathbf Q,B^\vee)$: the boundary from the finite prime-to-$r$ rational group is zero.

At each place the diagonal map from the multiplication-by-$r$ sequence of $E$ into the norm sequence $0\to B\to R_L\to E\to0$ identifies the image of a local Kummer class in $H^1(B)$ with the norm boundary. This vanishes by local surjectivity. Conversely, if a class of $H^1(E[r])$ maps locally to zero in $H^1(B)$, its image in $H^1(E)$ restricts to zero in $H^1(R_L)$, by the same diagram. This restriction is injective by local Tate duality, since its dual norm on the principally polarized elliptic curve is onto. The **preimage** of $\Sha(B)$ under (3) is therefore exactly $\operatorname{Sel}_r(E/\mathbf Q)$. Exactness gives (1). The Cassels–Tate pairing of $B$ with its dual is perfect on these finite groups, and the polarization is self-dual, giving the radical interpretation.

## Point stability above the tame layer

Write $F_{d,j}/K$ for the $d p^j$-degree angular quotient for $d\mid(p-\chi_{-3}(p))/6$, with $j=0$ allowed. For the good ordinary pairs just selected, at every $j\ge0$ one has
$$
              E(F_{M,j})=E(F_{M/r,j}),
 \qquad
 \Sha(E/F_{M/r,j})\hookrightarrow\Sha(E/F_{M,j})
                \ \text{with finite cokernel}.
$$
Indeed $r^2>M$, and every character outside the old subspace has tame order divisible by $r$. The corresponding part of (2) has rank zero and finite entire $\Sha$, at every wild depth. The preceding fixed-torsion argument gives equality of point groups. Inflation–restriction gives injectivity even on the full Weil–Châtelet groups, since $H^1(\mathbf Z/r,E(F_{M,j}))=E(F_{M,j})[r]=0$. Taking unions gives equality of the Mordell–Weil groups in the corresponding two infinite angular towers.

There is also a two-field statement at the inert primes and large divisors $r$ supplied by the large-order theorem. For odd $j\ge1$ put $F=F_{M,j}$, $F_1=F_{M/r,j}$, $F_2=F_{M,j-1}$. The unaccounted characters have tame order divisible by $r$ and primitive wild order $p^j$, hence the allowed even local conductor exponent. Their factors in (2) all have rank zero and finite entire $\Sha$. It follows that $\Sha(E/F)$ modulo the sum of the two restricted old groups is finite. In fact
$$
                        E(F)=E(F_1)+E(F_2).
$$
To see the integral equality, divide the point group by its fixed torsion. For generators $a,b$ of the subgroups of orders $r,p$ with fixed fields $F_1,F_2$, the operator $(a-1)(b-1)$ kills this torsion-free lattice by the rational character decomposition. Thus $(1-b^i)x$ is fixed by $a$, and summing shows that $px$ is the sum of an $a$-invariant and a $b$-invariant lattice point. The same argument with the two groups exchanged puts $rx$ in this sum. Coprimality gives the full lattice. Invariants in the lattice lift to invariant points since the fixed torsion has both $r$ and $p$ prime to its order. This proves the assertion with its full old groups.
