# Unit tame branches on a density-one set of split primes

Keep the actual rank-zero curve $E_-:y^2=x^3-17$, the rational source $g_-$, and any fixed decimation parameter $D$ divisible by six. For a large split prime $q$, write $e=q-1$, $l=\gcd(e,D)$ and $h=e/l$. The preceding [two-place Fourier estimate](2026-12-05-many-actual-tame-branches-have-a-unit-rank-zero-denominator.md) proves that at least $c_Dq/\log q$ of the $h$ tame branches visited by $D^{Dn}g_-(O)$ are units at every such $q$. We strengthen the count, retaining the same original measure.

There is a relative density-one set of split primes along which the number $M$ of nonzero characteristic-zero Fourier coefficients is $(1-o(1))h$. On this set at least $(3/4-o(1))h$ tame branches are units at the selected place, and at least $(1/2-o(1))h$ ordered branches have both themselves and their inverses units. In particular the conclusion for $D=24$ applies to the denominators of the actual fourth-subsequence Euler quotient. All density limits concern the primes, and do not assert that the individual remaining branches have bounded denominator.

## A primitive-orbit average

Use the integral Fourier sum and the grid point $Q$ near a fixed simple pole as in the cited proof:
$$
 F_\chi=\sum_{a\in\mathbb F_q^\times}\chi(a)g_-([a]Q),\qquad
 |g_-(Q)|\ge c\sqrt q .
$$
For every fixed multiple $b$ of $6$ dividing $e$, the sum on $\mu_b(\mathbb F_q)$ equals $6g_-(Q)+o_b(\sqrt q)$. In fact for $a$ in that group outside the six CM scalars the grid-distance estimate proved there gives $|g_-([a]Q)|\ll_b q^{1/2-1/(2b)}$. The statement also holds simultaneously when $b$ belongs to a fixed finite set. For any set $J$ of $m$ grid points the same simple-pole geometry gives
$$
 \sum_{P\in J}|g_-(P)|\ll\sqrt{qm}+m .
$$
Indeed the number of grid points within distance $r$ of a pole is $O(1+qr^2)$ and the minimum distance is at least $c/\sqrt q$. Ordering the absolute values thus bounds the $j$th largest by $O(1+\sqrt{q/j})$.

Fix an integer $t\ge1$, and consider primes with $t\mid h$. Put $r=h/t$. The characters of exact order $r$ form either one Galois orbit over $K$ or the two primitive-numerator orbits modulo three discussed in the preceding note. Fix one such orbit $\mathcal O_r$ and let
$$
 A(a)=|\mathcal O_r|^{-1}\sum_{\chi\in\mathcal O_r}\chi(a).
$$
If $a$ has order $s$ in $\mathbb F_q^\times/\mu_{lt}$, then $A(a)=1$ for $s=1$, and $|A(a)|\le(1+\sqrt3)/\varphi(s)$ for $s>1$. For a full orbit this is the normalized Ramanujan sum on primitive $s$th roots. For a half orbit, projection of the primitive numerators modulo $r$ to the units modulo $s$ is uniform on all units when $3\nmid s$, and on one class modulo three when $3\mid s$. In the latter case the normalized sum is the sum or difference of an ordinary Ramanujan sum and the Gauss sum twisted by the nontrivial character modulo three, divided by $\varphi(s)$. At a primitive additive argument the ordinary sum has absolute value at most one. For the twisted sum write $s=3v$ and apply Möbius inversion to the coprimality condition, extending the character modulo three by zero. Only squarefree divisors $a\mid s$ prime to three occur. In the resulting complete sum modulo $s/a$, summing first along a class modulo three gives zero unless $s/a=3$, since the additive argument is primitive. The remaining primitive Gauss sum has absolute value $\sqrt3$. This proves the uniform bound, also when $3^2\mid s$ and the imprimitive twisted sum vanishes.

The orbit average of $F_\chi$ is $\sum_a A(a)g_-([a]Q)$. Its terms with $s=1$ sum to $6g_-(Q)+o_{D,t}(\sqrt q)$. For any fixed $L$, the terms with $1<s\le L$ contribute $o_{D,t,L}(\sqrt q)$: every such $a$ has bounded order dividing $lts$ and is outside $\mu_6$. There are $lt\varphi(s)$ scalar lifts of the elements of order $s$. The grid subset estimate and the bound on $A(a)$ show that the tail is at most
$$
 C_{D,t}\sqrt q\sum_{\substack{s\mid q-1\\s>L}}\varphi(s)^{-1/2}.
$$
Here $lt\varphi(s)\le q-1$, so the $m$ term of the subset bound is also absorbed.

## Averaging the divisor tail

For $L<s\le\sqrt X$, the Brun–Titchmarsh inequality gives $\pi(X;s,1)\ll X/(\varphi(s)\log X)$. Hence the upper mean over primes $q\le X$ of the displayed divisor tail without $\sqrt q$ is
$$
 \ll \sum_{s>L}\varphi(s)^{-3/2}+o(1).
$$
For $s>\sqrt X$ every individual divisor contributes at most $X^{-1/4+o(1)}$, and there are at most $X^{o(1)}$ divisors of $q-1$. We use the elementary bounds $\varphi(n)=n^{1-o(1)}$ and $\tau(n)=n^{o(1)}$. The series converges and its tail vanishes with $L$. Passing to split primes costs at most a fixed constant by the prime number theorem in the two classes modulo three. See H. L. Montgomery and R. C. Vaughan, *The large sieve*, Mathematika 20 (1973), Theorem 2, [author copy](https://personal.science.psu.edu/rcv4/personal/Publications/large_sieve.pdf).

Markov's inequality now proves the following assertion for each fixed $t$. Among split primes $q$ with $t\mid h$, the set on which either primitive orbit of order $h/t$ has zero average has density zero, measured within all split primes. Indeed the fixed-order terms tend to zero after division by $\sqrt q$, and a zero average requires the tail to cancel a main term of absolute value at least $6c\sqrt q$. Letting $L$ tend to infinity makes the upper density of that event zero. A nonzero average implies that one member of the orbit is nonzero. Galois transitivity up to roots of unity, proved in the cited note, makes the entire orbit nonzero.

It remains to sum over the index $t$. The proportion of the $h$ admissible characters having index $t>T$ is bounded by
$$
 \frac1h\sum_{\substack{t\mid h\\t>T}}\varphi(h/t)
 \le\sum_{\substack{t\mid q-1\\t>T}}\frac1t .
$$
The same prime average, now with weight $1/t$, bounds the upper mean by a constant times $\sum_{t>T}1/(t\varphi(t))$, which tends to zero. For $t\le T$ take the finite union of the density-zero exceptional sets from the preceding paragraph. Markov's inequality and then $T\to\infty$ show that $(h-M)/h$ tends to zero in prime density. Equivalently one may discard a single relative density-zero set so that this ratio tends to zero along the remainder, by successive thresholds and a diagonal choice.

Finally the exact two-place bound in the cited note gives total selected valuation at most $(1/4+o(1))M$ for the nontrivial, nonzero branches. Their valuations are nonnegative integers. This gives the stated $3/4$ bound among all $h$ branches. The union of the nonunit set and its inverse has size at most twice the nonunit count, proving the reciprocal conclusion even when $3\mid h$. More generally the intersection of the inverse images of the unit set under any three permutations of the $h$ angular classes has size at least $(1/4-o(1))h$. Such cardinality statements supply integrality on the indicated classes; they do not by themselves give a determinant rank drop or control a particular untested class.


The same argument applies separately to the original $E_+$ source, which also has simple nonzero finite-conductor poles, rational coefficients and the exact Gauss reciprocity. Its principal Mellin constant vanishes by the rank-two input. Dropping the trivial character throughout costs at most one in all counts. Intersecting the two relative density-one prime sets, at least $(1/2-o(1))h$ angular branches are units for both raw sources, so on those branches the actual projective quotient is a unit as well.