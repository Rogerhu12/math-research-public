# R2923 — A nonzero fixed oriented CM divisor and the distribution of its residual Weyl marking on the bare norm-prime arrows

**状态：已证明（本文明确陈述的中间结论）；主目标尚未完成。**

完整原稿见 [来源笔记](../notes/2026-12-13-a-nonzero-fixed-oriented-cm-divisor-and-the-distribution-of-its-residual-weyl-marking-on-the-bare-norm-prime-arrows.md)。以下保留全部证明正文。

# A nonzero fixed oriented CM divisor and the distribution of its residual Weyl marking on the bare norm-prime arrows

Use the oriented cubic target for $A:y^2=x^3+225$, the companion $B:y^2=x^3+2025$, $K=\mathbf Q(\sqrt{-3})$, and the fixed definite quaternion algebra $D$ of the [horizontal packet](../notes/2026-12-13-the-full-integral-torus-ratio-tower-at-non-scalar-split-primes-is-exhausted-by-cm-forms-with-a-fixed-old-packet-for-the-isolated-native-central-value.md). At the fixed old level retain the actual $\Omega$-weighted target CM packet, its compactly supported old local test operators, and a fixed nonzero polynomial $P_0$ in good spherical Hecke operators projecting the original old spherical space to $B$. Use a projectively neat old marking. The good primes in $P_0$ may be chosen away from the old compact data and the conductor of the original CM packet. Take the fixed old local test operator in the torically visible direction: at every old place its composition with the local $\Omega$-toric functional of the original representation is nonzero. Integral multiples and the finitely many archimedean coefficient constants used below are fixed independently of both primes.

Move the fixed old tests and $P_0^2$ to the target by adjunction. Before forgetting the CM orientations, the result is a collection of finite divisors
$$
                 Z_a=\sum_i c_i[P_i]
$$
indexed by the fixed old definite vertices $a$. Here $P_i$ are the oriented eigenlines over $K$ in a fixed global splitting $D\otimes K\simeq M_2(K)$, expressed in the old coordinate chart at $a$. Combine equal flags first. Then
$$
                       \deg Z_a=0\quad\hbox{for every }a,\qquad
                       Z_a\ne0\quad\hbox{for at least one }a.              \tag{1}
$$
In the degree assertion the old central input is $L(\psi_A,1)=0$. The second assertion is in characteristic zero and is independent of any successful ordinary study prime.

Fix such a nonzero divisor and the compatible split auxiliary primes $q$ at which its distinct flags stay distinct in $\mathbf P^1(\mathbf F_q)$. Only finitely many good split $q$ need be removed for this condition. Let $p$ be sufficiently large, $n=p^b\mid q-1$, and take an additive quotient index $\operatorname{ind}_n:\mathbf F_q^\times\to\mathbf Z/n$. In a scalar coefficient realization, clear the fixed denominators and assume a retained coefficient is a unit modulo $p$. For the cubic coefficients one can use the chosen split $p$-adic embedding. More generally one can take a $\mathbf Z_p$-linear coordinate of the coefficient ring for which a nonzero coefficient remains a unit. For the bare arrows through $L$ at $a$ outside the finitely many marked flags, the marking after summing the target flags, up to a common additive constant and a uniform orientation sign, is
$$
                M_a(L)=2\sum_i c_i\operatorname{ind}_n\det(P_i,L).
                                                                         \tag{2}
$$
Use nonzero vector lifts inside the determinants. Every residue $t\bmod n$ satisfies the uniform estimate
$$
      \#\{L: M_a(L)=t\}
             =\frac{q+1}{n}+O_{\#\mathrm{supp}Z_a}(\sqrt q+1).             \tag{3}
$$
In particular for $q\gg_{Z_a} n^2$ every residue occurs. If one retains only the arrows from $a$ to one available old vertex $c$, they still take $\gg_U\min(n,\sqrt q)$ distinct values, with an implied constant depending also on the fixed divisor. A gauge depending only on the old ordered endpoints cannot make (2) constant on those arrows. These conclusions concern the individual residual markings; a signed sum against the old endpoint values can still vanish.

## The fixed divisor before and after forgetting the flags

An old representative can be chosen trivial at almost every place. For the finitely many target representatives and fixed Hecke translates, comparisons at the finitely many old vertices use rational elements of $D^\times$, up to central factors and old compact factors. Away from their fixed denominators the horizontal flags are reductions of the corresponding characteristic-zero $K$-eigenlines. The stabilizer in $D^\times(\mathbf Q)$ of one such eigenline is the embedded $K^\times$. In fact writing an element as $u+v j$, $u,v\in K$, $jz=\bar z j$, its two off-diagonal entries over $K$ are nonzero multiples of $v,\bar v$. Preserving the eigenline forces $v=0$. This identifies oriented objects with the torus quotient by $K^\times$, even when their unmarked old vertices coincide.

Here are details ensuring nonvanishing after an old local test. Before forgetting orientation, the coefficient of a right-translated compact test $h=\otimes h_v$ at a class $K^\times gU$ is, up to the fixed stabilizer and volume normalization, the unfolded toric orbital integral of $h(t^{-1}g)\Omega(t)$ over the finite adelic torus modulo the center. Indeed summing over the rational identifications for this coefficient only sums over the rational stabilizer of the oriented flag, which is the torus. Unfolding this sum converts the global torus quotient integral to the product of local orbital integrals. At an old place, if every such local orbital integral at every translate were zero, the convolution of the toric functional with $h_v$ would be zero in every representation, in particular on the original chosen toric test. Thus choose old translates with nonzero orbital integrals and use the original unramified ones away from the old data. This gives a nonzero fixed oriented divisor after the old adjoint tests. It avoids any inference from a nonzero global period on $B$ at augmentation.

Choose a nonzero coordinatewise maximal Hecke monomial in $P_0^2$, with exponents $m_l$. At every good $l$ of this monomial, the original local embedding has maximal quadratic order. Take $m_l$ successive outward steps of its Bruhat–Tits tree away from the maximal-order locus. The resulting order has exact local conductor $l^{m_l}$. If the quadratic algebra is unramified quadratic this locus is the central vertex; if it is split it is the apartment. In both cases a vertex at positive distance has a unique neighbor closer to the locus, and hence a unique ancestor at distance zero. The chosen primes avoid the ramified old ones. For an oriented target of this simultaneous conductor, fewer than $m_l$ steps at any $l$ cannot contribute. A different monomial which reaches all these distances would dominate the chosen maximal monomial. At its exact distances all steps of the chosen monomial must be outward. The unique ancestors recover the initial oriented object at every good place and leave all other places unchanged. Distinct initial oriented classes therefore cannot cancel the outer coefficient. Stabilizer multiplicities, if retained, are positive constants. This proves the nonzero assertion in (1).

Forgetting the flags acts by summing $c_i$ at each old vertex. The resulting functional on every old vertex test is the old $\Omega$ period after projection by $P_0^2$ and the fixed compact tests. The target period on the $B$ packet at trivial moving character is zero by its actual central factor $L(\psi_A,1)$. Hence the forgotten divisor is zero on the whole fixed old vertex space, which proves the first assertion of (1).

## The relative marking of a compact Weyl step

At a vertex take its residue plane $V$ with a volume vector $\nu$. The ratio marking at a line $P$ is modeled by the nonzero elements of $P^{\otimes2}/\det V$ modulo the chosen angular quotient, with inversion if the opposite convention is used. If $p_i$ and $v$ lift distinct lines $P_i,L$, respectively, the compact Bruhat correspondence gives the standard joint marking on the pair up to its fixed sign:
$$
              \frac{p_i^{\otimes2}\otimes v^{\otimes2}}{(p_i\wedge v)^2}.
$$
Indeed applying the matrix with columns $p_i,v$ to the two standard basis flags gives precisely this expression. If the first marking is fixed instead, the induced marking at $L$ thus has logarithm equal to $-2\operatorname{ind}_n((p_i\wedge v)/\nu)$ plus a term depending only on $i$ and a term depending only on the chosen marking at $L$. Reversing the arrow subsequently takes differences to their negatives and adds only a term for that common arrow. The sum of the coefficients at each vertex vanishes by (1). Thus every term depending only on the common arrow cancels, while the terms belonging to the initial markings give a constant independent of $L$. This proves (2). Changing the vector lift at $L$ has no effect for the same degree-zero reason.

In the [one-slot calculation](../notes/2026-12-13-a-same-sign-integral-steinberg-cycle-for-every-bounded-nonzero-horizontal-source-and-the-two-alternatives-at-a-genus-packet.md) the spherical source value at the other end is a function $f(c_L)$ of the neighboring old vertex. On nonexceptional arrows this multiplies the marking just obtained. The term without a compact Weyl step and the collisions $L=P_i$ only use the finitely many separately marked edges. No assertion that the resulting total over all $L$ is a pointwise table is needed for (2).

## Counting the labels on the original set of arrows

In an affine coordinate, every nontrivial character of order $p^j$ of the output of (2) is a multiplicative character sum of a product of the linear factors corresponding to the $P_i$. The exponents enter only modulo $p^j$. At least one exponent $2c_i$ is prime to $p$, so the product is not a $p^j$th power over the algebraic closure, including at infinity if the unit exponent is there. The multiplicative character bound for a rational function is $O_t(\sqrt q+1)$ where $t$ is the number of distinct marked points, independently of the exponents, the character order and $q$. This is the Kummer character bound of [A. Weil, On some exponential sums](https://doi.org/10.1073/pnas.34.5.204); equivalently the nontrivial tame rank-one character sheaf on the punctured line has compactly supported first cohomology of dimension at most $t-2$. Removing marked points causes a bounded error. Orthogonality of the $n$ quotient characters, including the trivial one, proves (3).

Every available endpoint color has $\gg_U q$ parallel edges by the fixed Brandt adjacency bound in the linked one-slot calculation. Each residue occurs at most $O_t(q/n+\sqrt q)$ times even before specifying the color. Dividing gives the asserted support bound in that color. Where the fixed source weight $f(c)$ is nonzero, multiplication by it preserves the bound after omitting its fixed nonunit coefficient primes. The calculation allows genuinely different labels on parallel arrows even if all prescribed old constants are put in a fixed splitting field. It leaves open the total weighted correlation needed to force the original primary nonvanishing.
