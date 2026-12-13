# R2983 — A two-conductor algebraicity test for the original wild derivative in the fully labelled third CM layer

**状态：已证明（本文明确陈述的中间结论）；主目标尚未完成。**

完整原稿见 [来源笔记](../notes/2026-12-13-a-two-conductor-algebraicity-test-for-the-original-wild-derivative-in-the-fully-labelled-third-cm-layer.md)。以下保留全部证明正文。

# A two-conductor algebraicity test for the original wild derivative in the fully labelled third CM layer

Fix a sufficiently large split study prime $p$ for $K=\mathbf Q(\sqrt{-3})$ and the old $\mu_B$-test $D$ for $B:y^2=x^3+2025$. Let $P(T)=D(\mathcal G_p(T))$ for [the original weight-one angular family](../notes/2026-12-13-the-original-wild-central-order-in-one-overconvergent-weight-one-cm-reading-at-the-study-prime-itself.md), $P(0)=0$, $h_p=P'(0)$. Its constant and first coefficient forms are $g^{[p]}$ and $D_p$ for $g=\theta(\Omega)$, with $\Omega$ cutting out $K(\sqrt[3]3)/K$. Let $q\ne p$ be good, split in $K$, with $\Omega((z_q))\ne1$ for $(z_q)(\bar z_q)=(q)$. Choose $N=p^b\mid q-1$, let $\Delta$ be the cyclic quotient of order $N$ of the local split torus on units modulo scalars and $q$, and write $\mathcal N=\sum_{\delta\in\Delta}[\delta]$.

On the single stratum of strictly descending paths of length three at $q$, retain the $\Delta$ label of the first edge. Denote the resulting group-valued toric evaluation on $\mathcal G_p(T)$ by $F_3(T)$, and the first layer by $F_1(T)$. Fix coordinates by a first descending edge; the same origin is used for both layers in the given packet. Each coefficient of $F_1(0)$ is algebraic. Write $a'_q=(\Omega((z_q))-\Omega((z_q))^{-1})\log_p(z_q/\bar z_q)/\log_p(1+p)$. For every label $\delta$ one has the exact equality
$$
 \frac{[\delta]F_3'(0)}{a'_q}
    =-2[\delta]F_1(0)+\frac{q-1}{qN}\,\frac{h_p}{a'_q}.                  \tag{1}
$$
In this notation $[\delta]F$ means the coefficient at $\delta$. Two different auxiliary primes suffice for the following test. The original $h_p$ is zero if and only if for two such primes the left side of (1), at one arbitrary label for each, is algebraic over $\mathbf Q$. If $h_p\ne0$, then at every auxiliary prime with at most one exception the normalized first derivative at **every** label is transcendental. A transcendental reading at a single label therefore implies finiteness of the entire usual $p$-primary group of $A:y^2=x^3+225$.

For a relative-density-one set of split study primes there are also infinitely many auxiliary primes of each chosen depth at which the analogous third-layer first derivative for the fixed $\mu_9$ reference is an integral group-ring unit. Dividing by this genuine reference gives the entirely integral version below.

## Keeping the backtracking terms of each label

The first descending edges form a torsor under the split torus on units modulo scalars and $q$, of cardinality $q-1$. Fixed choices of representative for each old translate give the labels; old global units have trivial image in the odd $p$-group for $p>3$. The old level is spherical at $q$. The family has weight one, fixed central diamond at $q$, and eigenvalue
$$
   a(T)=\Omega((z_q))(1+T)^{b_q}+\Omega((z_q))^{-1}(1+T)^{-b_q},
    \qquad b_q=\log_p(z_q/\bar z_q)/\log_p(1+p).
$$
In particular $a(0)=-1$ and $a'(0)=a'_q$. The fixed-weight Hecke sum with differential transported through the isogenies has backtracking factor $1/q$ for each pair of reverse edges. This is the tree calculation in [the strictly descending trace](../notes/2026-12-13-a-fixed-split-prime-with-a-simple-zero-in-the-purely-descending-cm-trace-for-the-original-wild-derivative.md).

When applying the Hecke operator to $F_1$, each initial edge has exactly one reverse, leading back to the old CM point. Every label occurs $(q-1)/N$ times. At the next stage each first edge has $q$ children, all with its label. Consequently, as equalities of integral group-valued ordinary evaluations,
$$
 \begin{split}
   F_2 &=aF_1-\frac{q-1}{qN}\mathcal N P,\\
   F_3 &=aF_2-F_1=(a^2-1)F_1-\frac{q-1}{qN}\,a\mathcal N P.              \tag{2}
 \end{split}
$$
A geometric verification applies $T_q$ at the terminal point of each path with its inherited label. It includes all outgoing edges; removal of the unique reverse gives precisely the next strictly descending stratum. Since $P(0)=0$, (2) gives $F_3(0)=0$ in the entire group ring. Differentiation gives (1). Algebraicity of $F_1(0)$ follows by classicality of $g^{[p]}$ at finite level with the canonical CM subgroup algebraic, and by the algebraic old weights and fixed differential normalizations.

For any two distinct $q$ the numbers $a'_q$ are linearly independent over $\overline{\mathbf Q}$. Indeed the logarithm arguments have disjoint nonzero prime ideal divisors and are $p$-adic units. Their logs are rationally independent, and hence algebraically linearly independent by [Brumer's $p$-adic logarithm theorem](https://doi.org/10.1112/S0025579300003703), as in [the fixed-divisor comparison](../notes/2026-12-13-unbounded-algebraic-linear-rank-of-the-original-wild-first-derivative-on-fixed-old-cm-isogeny-divisors.md). If $h_p\ne0$ and (1) is algebraic for two $q$, both $a'_q$ belong to the same one-dimensional $\overline{\mathbf Q}$-space generated by $h_p$, a contradiction. If $h_p=0$ the assertion follows directly from (1). The implication for the usual primary uses the original simple-zero criterion.

## An integral reference on every tame character

For $B_0:y^2=x^3+9$ take the fixed translated $\mu_9$-toric test $D_0$ of [the nonzero comparison on the pure strata](../notes/2026-12-13-a-fixed-split-prime-with-a-simple-zero-in-the-purely-descending-cm-trace-for-the-original-wild-derivative.md). Use a subscript $0$ for its readings, put $P_{0,p}=D_0(g^{[p]})\ne0$ and $h_{0,p}=D_0(D_p)$. Exclude finitely many primes for the integral models and old weights. Then $P_{0,p}$ is a unit with at most $O(\sqrt X)$ exceptions among split study primes up to $X$. Indeed $D_0(g)$ is a fixed nonzero algebraic number and the two canonical Euler factors have the form $1-v/\bar\pi$ with $v\in\mu_6$, $(\pi)$ the Lie prime over $p$. Failure to be a unit forces $p\mid N(\bar\pi-v)$. For large $p$ that integer is between $(\sqrt p-1)^2$ and $(\sqrt p+1)^2$, so it equals $p$. Thus the algebraic integer $\bar\pi/v$ has trace one and norm $p$, giving $4p=1+3u^2$ for some integer $u$. This proves the count.

Take such a study prime with $P_{0,p}$ a unit. Select $q\equiv1\bmod N$ so $a'_q$ and $1+a_q(B_0)$ are units. There are positive-density choices, for each fixed $p,b$, with $\Omega((z_q))\ne1$, the same residual Frobenius trace for $B_0,B$, nonscalar for $B$ and regular for both $A$ and $C:y^2=x^3+25$. Here is a direct ray-class construction. Impose $\sqrt[3]{15}$ splitting in $K$ and a nontrivial cubic Frobenius for $\sqrt[3]3$. The two Kummer classes are independent by valuations at $5,3$. This makes the twists $B/B_0$ agree at $q$ and permits the chosen nontrivial $\Omega$. Fix representatives modulo all old conductors refining these conditions. At the two primes above $p$ prescribe residues of the generator $z_q$ independently, via the Chinese remainder theorem. Prescribe their product to be $1$ modulo $p^b$, their ratio to have principal-unit logarithm of valuation one, and choose their residual values mutually inverse. These choices are compatible since squaring on the principal units is invertible. One can require the product to equal $1+p^b$ modulo $p^{b+1}$ for exact $q$-depth $b$. The Frobenius root of $B_0$ is $z_q$ times a fixed old unit in the chosen embedding. Thus the residual root can avoid $\pm1$, the nontrivial cube roots, and the finitely many values giving a unit root $1$ for $A$ or $C$. These exclusions are proper for all sufficiently large $p$. The congruences specify a ray class, and its degree-one prime ideals give the required auxiliary primes.

Set $h=a_q(B_0)/q$. The scalar third-stratum multiplier is $J_3(a)=U_3(a)-hU_2(a)+q^{-1}U_1(a)$ where $U_1=a,\ U_2=a^2-1,\ U_3=a^3-2a$. Its derivative at $a=-1$ is $1+2h+q^{-1}$. The augmentation of $F_{3,0}'(0)$ is therefore
$$
  u_q=(1-1/q)h_{0,p}+(1+2h+q^{-1})a'_qP_{0,p}.                          \tag{3}
$$
It is a unit since the second multiplier reduces to $2(1+a_q(B_0))$ and the first term is $0\bmod p$. The augmentation of $F_{1,0}(0)$ is $(-1-h)P_{0,p}$, also a unit. The integral group ring of the finite $p$-group over the local coefficient ring is local, so both elements are units. In particular the true reference third-layer wild derivative is a unit at every tame character, even the trivial one.

Now form
$$
          Q_q=F_3'(0)/F_{3,0}'(0),\qquad
          Q_q^{\rm alg}=F_1(0)/F_{1,0}(0)
$$
in the integral group ring. The latter has algebraic coefficients: the inverse of its denominator is calculated in the finite dimensional algebraic group algebra since its determinant is nonzero. Fix the first-edge coordinate in each of the two packets. For every nontrivial $\Delta$-character, (2) and its reference version give $Q_q=Q_q^{\rm alg}$ on that character. At augmentation $Q_q^{\rm alg}$ vanishes and $Q_q$ has value $(1-1/q)h_p/u_q$. Fourier inversion in characteristic zero gives the exact integral equality
$$
             Q_q-Q_q^{\rm alg}=
               \frac{q-1}{qN}\,\frac{h_p}{u_q}\,\mathcal N .               \tag{4}
$$
Thus $h_p=0$ gives equality of the entire two tables. Conversely if $h_p\ne0$, a single algebraic coefficient of $Q_q$ forces $u_q\in\overline{\mathbf Q} h_p$. By (3), $a'_q$ must then lie in $\overline{\mathbf Q} h_p+\overline{\mathbf Q} h_{0,p}$. The coefficient of $a'_q$ in (3) is nonzero and algebraic. Brumer's theorem gives linear independence for any three distinct such auxiliary primes, so at most two can have any algebraic coefficient in the reference-normalized table.

Equations (1) and (4) isolate the contribution of the original augmentation. All nontrivial tame Fourier coordinates annihilate $\mathcal N$; a residue computation only in those coordinates cannot decide its coefficient. The existence of the required transcendental reading at infinitely many distinct study primes remains open.
