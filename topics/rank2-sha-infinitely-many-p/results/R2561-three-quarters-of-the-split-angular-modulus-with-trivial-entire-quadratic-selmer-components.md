# R2561 — Three quarters of the split angular modulus with trivial entire quadratic Selmer components

**状态：已证明（本文明确陈述的中间结论）；主目标尚未完成。**

完整原稿见 [来源笔记](../notes/2026-12-12-three-quarters-of-the-split-angular-modulus-with-trivial-entire-quadratic-selmer-components.md)。以下保留全部证明正文。

# Three quarters of the split angular modulus with trivial entire quadratic Selmer components

Fix $E:y^2=x^3+225$, $K=\mathbf Q(\sqrt{-3})$. Let $\mathcal P_+$ be the density-$1/32$ Chebotarev set in the [genus calculation](../notes/2026-12-10-quadratic-genus-characters-and-the-index-two-window-of-the-original-hankel-grid.md). In particular $q\equiv1\bmod12$ and $L(E^{(q)},1)\ne0$ there. More generally we can take **all** primes $q\equiv1\bmod12$ with this nonvanishing, with the same exceptional-set bound.

Let $H_q$ be the ring class field of conductor $q$, $\Delta_q=\operatorname{Gal}(H_q/K)$ cyclic of size $(q-1)/3$, $\eta$ its order-two character, and $F_{q,r}/K$ its maximal $r$-power subextension. For a generator write $a_i$ for the fixed integral quaternionic eigenfunction on the actual orbit, as in the [integer moment calculation](../notes/2026-12-12-one-rational-integer-moment-at-a-split-prime-for-the-entire-usual-primary-at-arbitrary-depth.md). Put
$$
 A_q(X)=\sum_i a_i X^i,\qquad
 D_B(q)=\prod_{\substack{r\parallel q-1,\ r>(\log q)^B\\
                 r\nmid \#E(\mathbf F_q)A_q(-1)}} r.
$$
Here $B>0$ is fixed. For every $\epsilon>0$, with $o(X/\log X)$ exceptions through $X$ in the indicated set,
$$
                       D_B(q)\ge q^{3/4-\epsilon}.                     \tag{1}
$$
For every sufficiently large such $q$, **each** $r\mid D_B(q)$ has all of the following properties.

* The projection of $A_q(-X)$ to $\mathbf Z_r[\operatorname{Gal}(F_{q,r}/K)]$ is a unit. Every $\eta\chi$ with $\chi$ of $r$-power order gives a nonzero toric period and nonzero degree-one CM central values in both orientations.
* The entire usual $\operatorname{Sel}_{r^\infty}(E^{(q)}/F_{q,r})$ is zero. Thus restriction identifies
$$
 \operatorname{Sel}_{r^\infty}(E/F_{q,r})
       \ \simeq\ \operatorname{Sel}_{r^\infty}(E/F_{q,r}(\sqrt q)).
                                                                    \tag{2}
$$
The two conclusions on the projections and Selmer groups also hold if $r\parallel q-1$ is relaxed to $r\mid q-1$ in the definition. In that version all orders $2r^j$ up to the full power in $2(q-1)/3$ occur. The field $K(\sqrt q)$ is exactly the quadratic subfield over $K$ by the norm calculation for $\eta$.

## The cost of the quadratic period

Write $b_q=c\sqrt q\, L(E^{(q)},1)/\Omega^+$ with the fixed integral clearing of the [half-index calculation](../notes/2026-12-12-one-half-index-hermite-unit-is-equivalent-to-the-nonzero-quadratic-twist-central-value.md). Then
$$
                      A_q(-1)^2=C b_q^2
$$
with a fixed nonzero rational constant $C$. Indeed the same unaveraged split Waldspurger computation as in (2) of the integer moment calculation applies to the primitive angular character $\eta$. At $q$ the two unit characters are nontrivial, both of conductor one. The unaveraged period squared is a fixed multiple of $q$ times the two CM central values divided by fixed periods. The conjugate ideals give the same quadratic twist and the two central values both equal $L(E^{(q)},1)$. At the old places the test line is the original toric line (the ramified prime over three has trivial genus value since $(q/3)=1$). The quotient of the two integer squares for one nonzero example is rational.

For all sufficiently large primes $r\ne q$,
$$
               v_r b_q=\log_r|\Sha(E^{(q)}/\mathbf Q)[r^\infty]|
                          \in 2\mathbf Z_{\ge0}.                     \tag{3}
$$
Use [Rubin, Inventiones 103 (1991), Theorem 11.1](https://doi.org/10.1007/BF01239508) over $K$. The twist still has full CM over the class-number-one field and the central value over $K$ is the square of the rational one. We use the rank-zero theorem away from the roots of unity at good primes, for both decomposition types. In the BSD formula over $K$ the complex volume is a fixed multiple of $(\Omega^+)^2/q$ up to factors supported above $2,3,5,q$ from minimal differentials. Indeed the isomorphism to $E$ rescales a differential by $\sqrt q$ or its inverse according to direction, and the discriminant factor is fixed. The component numbers are bounded, as all bad reductions are potentially good. Torsion is uniformly bounded by the fixed degree. Consequently the $r$-valuation of the predicted order is $2v_r b_q$. The two eigenspaces of the actual finite group over $K$ have equal $r$-order by $[\sqrt{-3}]$, and restriction identifies the positive part with the rational group by restriction and corestriction including at local places. The Cassels–Tate pairing now gives (3).

On $X<q\le2X$ one has for every $\delta>0$
$$
                  \sum_{q\equiv1\bmod12}|L(E^{(q)},1)|^2
                       \ll_{\delta,E} X^{1+\delta}.                   \tag{4}
$$
Indeed splitting the Mellin integral at the symmetry point gives the sum of $a_n(E)\chi_q(n)n^{-1}\exp(-2\pi n/(q\sqrt{N_E}))$ times $1+w_q$, with $w_q$ the sign, since the level is $N_E q^2$. Truncate at $Y=\lceil X\log^2 X\rceil$ with negligible error, using $|a_n(E)|\le\sqrt n\,\tau(n)$. Partial summation bounds the absolute value by twice the maximum of the unweighted partial sums through $Y$. Subdivide the next power of two into dyadic blocks. Each initial segment is a disjoint union of at most $O(\log Y)$ blocks, so Cauchy bounds the squared maximum by $O(\log Y)$ times the sum of all squared block sums. Apply [Heath-Brown, Corollary 2](https://matwbn.icm.edu.pl/ksiazki/aa/aa72/aa7234.pdf) to each block with zero extension and conductor bound $2X$. At a fixed scale the square-product cost summed over blocks is at most
$$
 \sum_{mn=\square,\ m,n\le Y}\frac{\tau(m)\tau(n)}{\sqrt{mn}}
 \ll_\nu Y^{2\nu}\sum_{d\le Y}\frac{1}{d}
             \left(\sum_{k\le\sqrt{Y/d}}\frac1k\right)^2
 \ll_\nu Y^{2\nu}\log^3(2Y),
$$
by writing the two arguments with a common squarefree part. Taking all small exponents sufficiently small proves (4).

It follows that outside $o(X/\log X)$ primes the product of the distinct sufficiently large $r\ne q$ dividing the nonzero $A_q(-1)$ is at most $O(|b_q|^{1/2})\le X^{1/4+\nu}$ for any fixed $\nu>0$, by (3) and (4).

## Remaining losses and descent

We may increase $B$ to at least $3$ and on this interval use $Y_0=(\log(2X))^B$. The mean log of the part of $q-1$ supported on primes at most $Y_0$ is $O_B(\log\log X)$ over primes in the interval. For $r^j\le X^{1/2}$ this follows by Brun–Titchmarsh and $\sum_{r\le Y_0}\log r/(r-1)\ll\log Y_0$, summing the powers. For larger powers the integer bound $O(X/r^j)$ up to $2X$ gives a negligible contribution even after summing over all these bases. Markov therefore bounds this part by $X^\nu$ with $o(X/\log X)$ exceptions. The number with $r^2\mid q-1$ for some $r>Y_0$ is $O(X/Y_0)$ by the integer bound.

Finally write $\pi=\psi(\mathfrak q)$ for a CM Frobenius with norm $q$. If $r$ divides both $q-1$ and $\#E(\mathbf F_q)$, the characteristic polynomial modulo $r$ is $(T-1)^2$. Since $\mathcal O_K/r$ is reduced, $\pi\equiv1\bmod r\mathcal O_K$. In particular $r\ll\sqrt X$, and the number of candidates for $\pi$ for each $r$ is $O((1+\sqrt X/r)^2)=O(X/r^2)$ in the translated lattice. Hence there are $O(X/Y_0)$ further exceptions. Combining these losses with the cost of the quadratic period, taking $\nu$ small and summing dyadically proves (1).

For the unit assertion the augmentation of the translated projection is $A_q(-1)$, and the group ring of a finite $r$-group over $\mathbf Z_r$ is local. The primitive period formula at the same conductor applies to each $\eta\chi$ since it is still ramified at both places with unchanged old toric types.

Put $A=E^{(q)}$. Equation (3) and its proof give $\operatorname{Sel}_{r^\infty}(A/K)=0$ for every retained $r$, and $A(K)[r]=0$. For $F=F_{q,r}$, also $A(F)[r]=0$ since nonzero invariants over $F$ would have nonzero invariants under the $r$-group over $K$. Inflation–restriction thus descends invariant global classes uniquely. At every finite place away from $q$ the local field extension is unramified, and the local restriction on the $r$-primary Weil–Châtelet group is injective. The norm is onto on the $r$-completion by Lang's theorem on the connected reduction, formal traces on successive principal quotients and the prime-to-$r$ component numbers. At $q$ inertia still contains the scalar $-1$ on $A[r^\infty]$ after an odd-degree extension. Reduction is additive and potentially good with bounded component number, so the local point completion at $r$ is zero and the local Weil–Châtelet $r$-primary is zero by duality. Thus invariants upstairs satisfy every original local condition. A nonzero discrete $r$-primary Selmer group upstairs would have nonzero invariant $r$-torsion, a contradiction. Splitting by the quadratic idempotents gives (2).

The estimate concerns the same $a_i$ that enter the [untwisted quadratic coefficient](../notes/2026-12-12-one-integral-point-pairing-scalar-for-every-quadratic-coefficient-of-the-true-quaternionic-sums.md). It supplies no unit assertion for $\sum_i\binom i2 a_i$ at $r\mid D_B(q)$.
