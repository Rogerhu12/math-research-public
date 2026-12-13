# Uniform height for every exceptional prime above 37

**Proved.** Let $p>37$ be a nonsurjective prime for a non-CM curve over $\mathbf Q$ and use $J=A/B$, $T=A-1728B$, $H=h(J)$, $W_r$ and the positive primitive triple $a+b=c$ of [the common proof of the two radical estimates](R2119-serre-uniformity-over-the-rationals-by-a-common-radical-estimate.md). All logarithms are natural. We prove the explicit estimate
$$
 H\ge10^{10}p^4(50+\log p)
 \quad\Longrightarrow\quad
 \log\operatorname{rad}(abc)\le0.874\log c .
 \tag{1}
$$
Together with [the explicit normalizer estimate](R2119-an-explicit-absolute-bound-in-serre-uniformity-over-the-rationals.md), this supplies a single height cutoff for **all** $p>37$ from the effective integer radical inequality. In particular the sharp question admits a finite decision procedure.

## 1. Exact counts at the two elliptic values

Use the local identification and notation $\mathcal B,\mathcal N,\mathcal L,g,U,C$ of §1 of the common proof, separately for $r=2,3$. Those arguments, including $B=b_0^p$ for some positive integer $b_0$, hold for every $p>37$ by Theorem 1.1 of Le Fourn and Lemos. In particular the denominator assertion does not require any lower bound on the image size. Write $u=|U|\in\{p-1,p+1\}$ and $n=p(p^2-1)$. Use just degree one. Take all tests with source $E$, one fixed point of order four and bases $\mathcal B v$ for $v\in\mathcal L$. The number of distinct tests is at most $D_r u$ with
$$
 D_2=p+3,\qquad D_3=2 .
$$
Indeed at order three the trace is $-1$ and excludes the outer coset completely. No two labels give the same marked test since the order-four point removes the sign automorphism.

Use the single target set $Z$ of marked points on the corresponding $C$, taking all order-four markings and all bases of pairing $\zeta$ on which either primitive automorphism of the required order has matrix $g$. Each of the two automorphisms supplies exactly $u$ bases, since the full centralizer has surjective determinant. The two collections are disjoint. There are twelve possible order-four points and the automorphism group of $C$ acts freely on the marked data because its action on bases is faithful. It preserves the set by commutativity. Consequently
$$
 z=|Z|=k_r u,\qquad k_2=6,\quad k_3=4
$$
by dividing by four and six respectively. Tests are disjoint from targets.

At every embedding over every prime $q$ of $W_r$ there are at least $2u$ matching tests at depth $w_r(q)/r$. Indeed the two distinct inverse automorphisms both act over the truncated ring. Apply (4) of the common proof to $\gamma_q$ and $\gamma_q^{-1}$, obtaining disjoint sets of $u$ labels. The target set allows both choices. Thus, using at most one match per test and place and averaging over embeddings as in §3 there,
$$
 \sum_{x,v} n_v d_{xv}\log q\ge (2u/r) W_r .
 \tag{2}
$$
At each test separately this sum is at most $W_r/r\le H+8$ by the numerator bound. These counts preserve the factors from taking inverse automorphisms and from passing to isomorphism classes independently.

## 2. A nearly full set of vanishing conditions

We use the derivative estimate and the small vector in the two companion proofs with a smaller free dimension. For the normal coordinate $b$ we will use
$$
 6h(b)\le h(j)+200 .
 \tag{3}
$$
To verify the constant homogenize $(1+16b+16b^2)^3$ and $b^4(1+16b)$ to two degree-six forms $F,G$ with no common zero. The integer matrix taking two forms of degree five to their respective products with $F,G$ added is invertible of size twelve, by coprimality. Its determinant $R$ is nonzero and its adjugate has entries of modulus $\le11!(10^5)^{11}$, since the coefficients of the forms are bounded by $10^5$. Applying the adjugate to the pure powers of degree eleven expresses each times $R$ as a combination of $F,G$ with degree-five forms of this coefficient bound. Evaluate at the homogeneous point of $b$ and divide by the fifth power of its maximum coordinate norm at each place. This bounds $|R|_v$ times the sixth power of that norm by $\max(|F|_v,|G|_v)$ with a factor of at most $12\cdot11!(10^5)^{11}<\exp(200)$ at infinity. The product formula proves (3).

Put
$$
 Y=50+\log p,\qquad \delta=\frac{1}{1000p^2},\qquad
 A_*=(1-\delta)n/z .
$$
The targets have $h(b)+\log p\le Y$ and the tests have $h(b)+\log p\le H/6+Y$ by (3). In the $N=n(L+1)$ functions of §2 of the common proof impose order $m=\lfloor A_*L\rfloor$ at every point of $Z$. The kernel dimension is at least $\delta n L$. As $L$ tends to infinity with all other data fixed, the explicit row bound in §1 of the constants proof is $(L+10j)(h(b)+\log p)+o(L)$ for all orders $j=O_p(L)$. Therefore the kernel vector with a coefficient normalized to one can be taken with
$$
 \limsup_{L\to\infty}\frac{h(1:\mathbf c)}{L}
 \le \frac{z(A_*+5A_*^2)}{\delta n}Y
 \le \frac{1+5n/z}{\delta}Y .
 \tag{4}
$$
Indeed the rows at each target sum to height at most $(A_*+5A_*^2)L^2Y+o(L^2)$ and the maximal minors add only $O(N\log N)$. The number field in the small-vector argument stays fixed.

Crucially, the zeros already imposed on the targets leave total order on the tests at most
$$
 \sum_x r_x\le n(L+3n)-zm\le \delta n L+O_p(1).
$$
For each test use the product formula at its first nonzero divided derivative exactly as in §2.2 of the common proof. The coefficient height enters once, the row costs $(L+10r_x)(H/6+Y)+o(L)$, and the loss at matched places is at most $r_x(H+8)$. Summing, dividing by $L$ and using (2) and (4) gives
$$
 A_*\frac{2u}{r} W_r
 \le D_r u\left(\frac H6+Y+\frac{1+5n/z}{\delta}Y\right)
   +\delta n\left(10(H/6+Y)+H+8\right).
 \tag{5}
$$

## 3. Uniform comparison, including the first prime

Assume the height condition in (1). Since $n/z\le p^2$, the two parentheses of (5) are at most $(1/6+10^{-6})H$ and $3H$. Since $rk_r/2=6$ in both cases, $u/n\le1/(p(p-1))$ and $p\ge41$, this gives
$$
 \frac{W_r}{H}\le
 \frac6{1-\delta}
   \left(\frac{D_r}{p(p-1)}(1/6+10^{-6})+3\delta\right)
 \le\frac{1.01 D_r}{p(p-1)}+\frac{0.02}{p^2}.
$$
Apply the elementary radical comparison of §4 of the common proof:
$$
 \begin{aligned}
 \frac{\log\operatorname{rad}(abc)}{H}
 &\le \frac56+\frac1p+
 \frac{1.01(p/2+17/6)}{p(p-1)}
 +\frac{7\cdot0.02}{6p^2}+\frac{4+\log(6p)}{H}\\
 &\le\frac56+\frac{1.60}p < 0.873 .
 \end{aligned}
$$
Indeed $(p/2+17/6)/(p-1)$ decreases, with value $7/12$ at $p=41$, and $(4+\log(6p))/H<10^{-4}/p$. As $\log c\ge H-\log1728$, this proves (1).

## 4. Consequences of the effective integer radical inequality

Use [the integer radical inequality, part 2](R2119-integer-radical-inequalities-with-the-full-formal-proof-sources.md) at $\eta=1/8$. Its height threshold is
$$
 T_0=2^{\,2^{\,3\cdot 2^{25\,600\,000}}}.
$$
We claim that for every such curve and nonsurjective prime $p>37$,
$$
 \boxed{\ H<T_0+8,\qquad p\le10^5 T_0.\ }
$$
Indeed if $H\ge T_0+8$ then $\log c>T_0$, so $\log\operatorname{rad}(abc)>(7/8)\log c$. If $\log\log p\ge10^6$, estimate (9) of the constants proof gives the opposite inequality. Otherwise
$$
 \log(10^{10}p^4(50+\log p))<6\exp(10^6)<\log T_0,
$$
so (1) applies, again a contradiction. The prime bound follows from the explicit Le Fourn inequality of the constants proof.

For completeness this allows a terminating procedure to decide the assertion for $37$. Enumerate rational $J=A/B$ in lowest terms with $0<B\le3^{T_0+8}$ and $|A|\le3^{T_0+8}$. Skip $0,1728$. At each other $J$ take a rational model, for instance $y^2=x^3-3u x-2u$ with $u=J/(J-1728)$. Determine whether it is CM. This test can even be made without a list of rational CM values. Run two searches in parallel. Search for an endomorphism over $\overline{\mathbf Q}$ different from all integer multiplications by enumerating rational-function maps, testing the curve equation, origin and group law, and checking against the finitely many integer multiplications of the same degree. These are finite algebraic tests, since a nonconstant rational map of smooth projective curves extends everywhere and degrees are computable from pole divisors. In the other search enumerate primes $p>37$ and compute the degrees of the fields generated by all coordinates of $p$-torsion via division polynomials and number field arithmetic. Degree $|\mathrm{GL}_2(\mathbf F_p)|$ certifies surjectivity. Every non-CM curve eventually has such a prime by Serre, *Propriétés galoisiennes des points d'ordre fini des courbes elliptiques*, 1972. For CM curves the image normalizes the quadratic endomorphism algebra modulo $p$ at unramified primes of the order. To avoid any conductor restriction in this search, observe that the Galois action preserves the full two-dimensional algebra $\operatorname{End}_{\overline{\mathbf Q}}(E)/p$ in $\operatorname{End}(E[p])$: injectivity follows by factoring an endomorphism killing $E[p]$ through $[p]$. The action on the algebra has order at most two, since the automorphisms of the characteristic-zero order have order at most two. Thus the image of $\mathrm{SL}_2$ would centralize that algebra under surjectivity, impossible because its centralizer consists of scalars. Here $\mathrm{SL}_2$ is generated by elementary unipotents of odd prime order. Exactly one of the searches therefore succeeds.

All rational curves with the chosen $J$ are quadratic twists. Surjectivity is twist invariant at these primes. If one image is full, the other multiplied by the central signs is full, so the latter has index at most two. An index-two subgroup would contain every elementary unipotent and hence $-I$, contradicting that multiplying by signs makes it full. On each non-CM model it thus suffices to test the torsion field degrees for the finitely many primes $37<p\le10^5 T_0$. This is a decision procedure only. It does not evaluate the answer at $37$.
