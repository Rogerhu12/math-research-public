# A quadratic lower bound for the pole factors missing any odd auxiliary prime

Let $E/\mathbf Q$ be non-CM, let $J=j(E)$, and suppose that one original nonsplit-Cartan prime $p>37$ satisfies the simultaneous five-field comparison
$$
 K_p=\mathbf Q(\sqrt{J-1728})=k=\mathbf Q(\sqrt{-d}),\qquad
 E[2p]\simeq A[2p],\qquad d\in\{11,19,43,67,163\},
$$
where $A/\mathbf Q$ has CM by $\mathcal O_k$. Write $n_s=-v_sJ$ at a genuine pole, $N=\gcd_{s\ {\rm pole}}n_s$, and for each odd prime $r\nmid N$ put
$$
 T_r=\prod_{\substack{s\ {\rm pole}\\r\nmid n_s}}s,\qquad
 H_r=\left\lfloor {d(d+1)\over6}\prod_{s\mid T_r}(s+1)\right\rfloor.
$$
The pole set is nonempty by the [five-field theorem](../results/R2118-dyadic-lifts-and-odd-class-numbers-for-the-five-CM-fields.md). Each $T_r$ is squarefree and nontrivial. Then
$$
 \boxed{\quad N^2\le16H_r\le {8\over3}\,d(d+1)\prod_{s\mid T_r}(s+1)
                 \quad\text{for every odd prime }r\nmid N.\quad}             \tag{1}
$$
Both the level $N$ and the pole orders in each product are those of the same $E$. This includes $r=d$, $r$ itself a pole, and arbitrarily large $r$. For example, whenever only one pole $s$ has order prime to $r$, it satisfies $s+1\ge3N^2/(8d(d+1))$, including when $s$ is inert in $k$. The other poles can be arbitrarily numerous in the statement. An inert pole by itself carries only the congruence $s\equiv-1\bmod N$ in the earlier norm formula. With $B=\prod s^{n_s/(2p)}$, the case $r=3$ applies exactly when $B$ is not a cube. In particular it covers a single nontriple pole among poles whose orders are otherwise all multiples of three.

The [exact simultaneous CM level theorem](../results/R2119-the-exact-largest-simultaneous-cm-level-in-the-five-fields.md) identifies all $m$ with $E[m]\simeq A[m]$ as exactly the divisors of $N$. Every prime factor of $N$ is inert in $k$, and $2p\mid N$. We use that theorem at two different moduli: the complete common level $N$, and the missing comparison at the arbitrary prime $r$. The same quadratic normalization of $E,A$ makes $A$ good away from $d$, and makes $E$ good away from $d$ and the true multiplicative poles. The conductor of $E$ is $d^2\prod_{s\ {\rm pole}}s$, and $v_s(\Delta_{\min}(E))=n_s$ at those poles. These facts and the split/inert pole formulas are unchanged as inputs throughout the proof. All traces below refer to this single normalization.

## 1. A distinction already on the index-two subgroup

For every odd prime $r$, $E[r]$ is absolutely irreducible. Indeed a rational invariant line is a rational cyclic isogeny, excluded in the presence of the original exceptional $p>37$ by [Lemos, Theorem 1.3](https://doi.org/10.1007/s00209-018-2189-8). A representation irreducible over $\mathbf F_r$ but reducible over its algebraic closure would have image in the multiplicative group of a quadratic extension of $\mathbf F_r$. Complex conjugation has two distinct rational eigenvalues $1,-1$, excluding that case.

Let $G_k$ be the absolute Galois group of $k$. We claim that for each $r\nmid N$ in the theorem,
$$
 (E[r]|_{G_k})^{\rm ss}\not\simeq (A[r]|_{G_k})^{\rm ss}
                 \quad \text{over }\overline{\mathbf F}_r.                 \tag{2}
$$
Restriction of the absolutely irreducible $E[r]$ to the normal subgroup $G_k$ is semisimple: the span of all conjugates of a simple $G_k$-submodule is the whole representation, and a sum of simple submodules is semisimple. Over $G_k$ all CM endomorphisms are defined, and its action on $A[r]$ is by units of $\mathcal O_k/r$ (the CM lattice is locally free of rank one). Thus its semisimplification consists of two characters. For $r=d$ the algebra $\mathcal O_k/d$ has only one residue embedding, so the two characters coincide. More generally, in the coincident-character case equality in (2) would make $G_k$ scalar on $E[r]$. The scalar subgroup and one complex conjugation then preserve an eigenline, contradicting absolute irreducibility.

In the distinct-character case equality would give the same pair of character lines on both representations. Indeed the CM representation on $G_k$ is diagonalizable in this case ($r\ne d$ and the CM algebra is étale). On $E[r]$ complex conjugation interchanges the two lines by irreducibility. The conjugation permutation on the unordered pair of characters depends just on the characters, so it also interchanges the lines on $A[r]$. Both whole representations are the induction of either common character from $G_k$. The isomorphism over $\overline{\mathbf F}_r$ descends to $\mathbf F_r$: the intertwiner space is the kernel of linear equations over $\mathbf F_r$ and is one-dimensional after extension, with every nonzero member invertible. This contradicts $r\nmid N$ by the exact simultaneous level theorem.

The determinants coincide everywhere. Consequently (2) implies that at some element of $G_k$ the traces differ: otherwise all characteristic polynomials coincide and Brauer–Nesbitt identifies the semisimplifications. Apply finite Chebotarev to the finite image of the product representation together with the quotient of $k$. There is a prime $\ell$ split in $k$, away from $dr$ and all poles, such that $a_\ell(E)\not\equiv a_\ell(A)\bmod r$.

## 2. A level with only the missing pole factors

The normalized $E$ is modular and $E[r]$ is irreducible. Weight-two level lowering gives a normalized weight-two eigen-newform $f$ of trivial character and level dividing $L=d^2T_r$, with coefficient prime $\lambda\mid r$ and residual representation $E[r]$ after extending scalars. The formula removes each multiplicative pole $s$ of order divisible by $r$. It keeps the displayed $d^2$ as an allowable factor even when $r=d$. When $s=r$ has $r\mid n_r$, its multiplicative Tate parameter class has a unit representative modulo $r$th powers after the unramified splitting twist; this is the finite-flat removal at the residual prime. When $s=r$ has $r\nmid n_r$, retain $r\mid T_r$. The precise weight and formula, with no residual-prime exception in the product, are in [Bennett–Mihăilescu–Siksek, *The generalized Fermat equation*, Theorem 8 and (25), p. 20](https://personal.math.ubc.ca/~bennett/BeMuSi-Springer-2016.pdf#page=20). Let $g$ be the normalized weight-two form of $A$ at level $d^2$.

For $\chi=\chi_k$ the quadratic character of conductor $d$, and $\mathbf1_d$ the principal Dirichlet character modulo $d$ (zero at multiples of $d$), consider the form
$$
     F=(f-g)\otimes\mathbf1_d+(f-g)\otimes\chi .
$$
It is in $S_2(\Gamma_0(L))$ with trivial character. To see the level directly let $h=f-g$, $\tau_a=\left(\begin{smallmatrix}1&a/d\\0&1\end{smallmatrix}\right)$ and $\gamma=\left(\begin{smallmatrix}A_0&B_0\\C_0&D_0\end{smallmatrix}\right)\in\Gamma_0(L)$. Because $d^2\mid C_0$, $\tau_a\gamma\tau_{-b}$ is integral of determinant one with lower-left entry $C_0$ whenever $b\equiv aD_0^2\bmod d$. Thus the action on the translates permutes $a$ by a square multiplier. The quadratic Gauss-weighted average of $h|\tau_a$ gives $h\otimes\chi$ and is invariant. Subtracting the unweighted average over all $a\bmod d$ from $h$ gives $h\otimes\mathbf1_d$, likewise invariant. The translates vanish at cusps since rational translations take rational cusps to rational cusps. Their indicated Fourier coefficients lie in the integer ring of the coefficient field:
$$
                  a_n(F)=(\mathbf1_d(n)+\chi(n))(a_n(f)-a_n(g)).            \tag{3}
$$
In particular, even for $r=d$ the possible denominator of the translation average never enters any application of Sturm. At the good split prime $\ell$ from (2), excluding additionally all primes dividing $L$, (3) is nonzero modulo $\lambda$, since $2$ is invertible in characteristic $r$. Sturm's congruence theorem for integral coefficients at infinity on $\Gamma_0(L)$ therefore gives an $n\le H_r$ with $a_n(F)\not\equiv0\bmod\lambda$, where $H_r=\lfloor[\mathrm{SL}_2(\mathbf Z):\Gamma_0(L)]/6\rfloor$. The congruence theorem allows primes dividing the level. See [Sturm's theorem and proof in Stein, *Modular Forms, a Computational Approach*, §9.4](https://www.wstein.org/msri06/refs/stein-book-on-modular-forms.pdf#page=182).

## 3. The first such coefficient has index at least $N^2/16$

Fix a prime $v$ of good reduction for both normalized curves with $v<N^2/16$. If $v\nmid N$, the full common module at $N$ gives congruent integer traces modulo $N$. The Hasse difference is at most $4\sqrt v<N$, so the two traces agree. If $v\mid N$, then $v$ is inert in $k$ and $A$ is good supersingular at $v$. For $v\ge5$, the local equality $E[v]\simeq A[v]$ implies that the good $E$ is supersingular too: in the ordinary case the inertia characters are $1,\omega$, unlike the fundamental-character pair of niveau two in the supersingular case. Both traces are zero by the supersingular divisibility and Hasse bound ($v\ge5$). For $v=2,3$, use the common $p$-module instead, since $p>37$ and $4\sqrt3<p$. This gives actual equality at those small primes without asserting that all supersingular traces there vanish. In all cases the common trace vanishes when $v$ is inert in $k$, by CM for $A$.

At these good $v$ we have $v\nmid L$, and
$$
                            a_v(f)\equiv a_v(g)\pmod\lambda .
$$
For $v\ne r$ this follows from the equality of the two actual traces and the residual representation of $f$. For $v=r$ use the local description at the residual prime of a weight-two form of level prime to $r$. In the nonordinary case the local representation is irreducible and the Hecke coefficient is zero modulo $\lambda$. In the ordinary case it has exactly one unramified constituent, whose arithmetic Frobenius value is the reduction of the Hecke coefficient. The other constituent has cyclotomic inertia, nontrivial for odd $r$. This applies to $f$ and the form of the good $E$, including $r=3$ in weight two. See [Edixhoven, *The weight in Serre's conjectures on modular forms*, Theorems 2.5–2.6](https://doi.org/10.1007/BF01232041). Thus the Hecke recurrence gives agreement modulo $\lambda$ at every power $v^j$ of these good primes. At good inert $v$ both coefficients at $v^j$ vanish modulo $\lambda$ for odd $j$.

Consider any $n<N^2/16$. If $d\mid n$ or $\chi(n)=-1$, (3) is zero. Suppose now $(d,n)=1$ and $\chi(n)=1$. A split genuine pole satisfies
$$
          s\ge(d+1)N^2/4-N+1\ \ge dN^2/4>N^2/16
$$
by the norm formula of the exact simultaneous level theorem. This applies equally to poles removed in forming $L$ and to retained poles. Every inert pole satisfies $s\equiv-1\bmod N$, hence $s\ge N-1$. As $(N-1)^2>N^2/16$, at most one pole can divide $n$, and it can occur only once. If no pole divides $n$, multiplicativity and the good-prime comparison give $a_n(f)\equiv a_n(g)$. If there is one pole, its character is negative. Since $\chi(n)=1$, a second inert prime occurs with odd exponent in $n$. This second prime is good, and its prime-power coefficient vanishes modulo $\lambda$ for both forms. Multiplicativity again gives $a_n(f)\equiv a_n(g)$, without prescribing either Hecke coefficient at the pole. This proves the claimed vanishing for all $n<N^2/16$. Combining it with the distinguishing Sturm coefficient proves (1).

[R1297](../results/R1297-original-all-auxiliary-exponents-and-Heegner-eleven-cube-exclusion.md) and the exact-level theorem characterize common divisors of all pole orders. Here the supports where each missing divisor fails carry separate bounds throughout the full original range. [R1931](../results/R1931-original-three-torsion-cover-and-full-height.md) and [R2004](../results/R2004-original-Cartan-discriminant-bound-for-all-rational-cubes.md) study the original three-division or rational-cube conditions. The [four small levels result](../results/R2118-four-small-division-levels-bound-all-original-Cartan-depths.md) uses selected auxiliary levels on a general original curve. Formula (1) retains precisely the pole factors depending on each varying $r$ in this simultaneous family. It leaves open original inputs with large products on those supports.
