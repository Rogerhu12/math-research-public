# R2603 — Minimal analytic rank for every primitive second wild layer at split and inert primes

**状态：已证明（本文明确陈述的中间结论）；主目标尚未完成。**

完整原稿见 [来源笔记](../notes/2026-12-12-minimal-analytic-rank-for-every-primitive-second-wild-layer-at-split-and-inert-primes.md)。以下保留全部证明正文。

# Minimal analytic rank for every primitive second wild layer at split and inert primes

Fix $K=\mathbf Q(\sqrt{-3})$ and one of the old self-dual Hecke characters of type $(1,0)$ in the [squarefree angular inverse](../notes/2026-12-11-minimal-analytic-rank-beyond-bounded-index-by-an-exact-squarefree-angular-inverse.md). On positive rational principal ideals prime to the conductor the value is $m\chi_K(m)$. For every sufficiently large prime $p$, either split or inert, fix any compatible tame character at $p$ and twist by any primitive wild character of order $p^2$ of the angular group at conductor $p^3$. For each resulting character $\Psi$,
$$
 \operatorname{ord}_{s=1} L_K(\Psi,s)=(1-W(\Psi))/2 .
$$
Here $W(\Psi)=\pm1$ is the root number. The threshold is uniform over the tame characters, including the trivial one. The [positive-sign split endpoint](../notes/2026-12-12-nonvanishing-at-conductor-p-cubed-on-the-original-pure-wild-orbit-by-sieving-the-critical-angular-shell.md) gives that part of the statement. The new points are the first derivative at the endpoint and the inert local geometry.

## The angular lattice for both types

Write $P=p^3$, $L=\log P$. The tame subgroup of the angular group has size $p-\chi_K(p)$ in either case. Galois conjugacy on the wild roots of unity is full with the old and tame information fixed, since the latter has coefficient field unramified at $p$ and $\mathbf Q_p(\mu_{p^2})$ is totally ramified. The exponent average $A(u)$ on a primitive angular numerator $V$, of height $H(u)=|V|$, is supported on the tame residue classes modulo $p^2$. Its absolute value equals one on those tame modulo $p^3$, and $1/(p-1)$ on the difference. Multiplying $V$ by a sixth root of unity has no effect on the support.

For either type, one angular class modulo $p^j$ specifies a rank-one direct summand of $(\mathbf Z/p^j)^2$ in the integral Eisenstein basis, with primitive numerators occupying its unit generators. Indeed the angular group is the quotient of $(\mathcal O_K/p^j)^\times$ by scalar units. For a representative $v$ the summand is $(\mathbf Z/p^j)v$. Its preimage is an integer lattice of determinant $p^j$. A translate by an angular unit just changes the summand. For either type the primitive count at height $T$ in this lattice is $O(1+T^2/p^j)$ by angular separation. The local exception $p\mid NV$ is excluded. All prime factors of a primitive norm are old-admissible split rational primes, since the old ramified prime and the conductor have been removed.

Thus all geometric estimates of the positive-sign split endpoint apply at inert primes as well. In particular its rough lattice upper sieve only uses the splitting of its *sieving* primes $\ell$, independent of the type of $p$. This proves the positive-sign claim for inert $p$. We give the additions needed for $W=-1$.

## The differentiated inverse polynomial

Use exactly the two disjoint prime ranges $I_1=\{\ell\le y\}$, $I_2=\{y<\ell\le p^b\}$ of eligible split primes, $b=1/200$, $y=p^\delta$, $\delta=\log\log\log p/(R\log\log p)$ and cutoffs $D=p^{2b}$ in each of the two squarefree inverses. Write $M=\sum_v m(v)x^v$ for their product and $b(u)$ for the central angular coefficient, of modulus $H(u)^{-1}$. The support of $M$ has height at most $p^{2b}$. Put
$$
 C_s(u)=\sum_v m(v)b(v^{-1}u)H(v^{-1}u)^{-2s},
 \qquad F_i(u;d)=\sum_{\substack{w\mid\operatorname{rad}_{I_i}H(u)^2\\ w\le d}}\mu(w).
$$
Then $C_0(u)=b(u)\prod_i F_i(u;D)$. To give the full log correction let $F_{i,\ell}$ be defined by omitting $\ell$ from the radical. If $e_\ell$ is the exponent of $\ell$ in $H(u)^2$, differentiation gives
$$
 \frac{C'_0(u)+2\log H(u)C_0(u)}{b(u)}
 =\sum_{i=1}^2\sum_{\ell\in I_i}
 \gamma_\ell(e_\ell)\, F_{i,\ell}(u;D/\ell)\prod_{j\ne i}F_j(u;D),
 \qquad
 \gamma_\ell(e)=
 \begin{cases}
   2\log\ell/(\ell-1)&e=0,\\
   -\log\ell&e>0 .
 \end{cases}                                                     \tag{1}
$$
For verification take the local Laurent series of the old inverse with central coefficients $\alpha_\ell^k$ in the positive direction, $\bar\alpha_\ell^k$ in the negative one and $|\alpha_\ell|^2=1/\ell$. With the factor $H(u)^{-2s}$ extracted, the two off-center summands of $U_\ell$ have opposite log corrections when $e_\ell>0$. Their sum is $(-1+1/\ell)\log\ell/(1-1/\ell)=-\log\ell$. At $e_\ell=0$ each contributes $\log\ell/(\ell-1)$. The derivative requires including that prime in its squarefree set, explaining the cutoff $D/\ell$. Every unmarked prime in that set has relative coefficient $-1$ on the support and zero off it. This proves (1).

Let $Q=p^{11/10}$. For $H(u)\le Q$, both $|C_0(u)/b(u)|$ and $|C'_0(u)/(L b(u))|$ are $O(2^{\omega(H(u)^2)})$, since $\sum_{\ell\in I_1\cup I_2}\log\ell/(\ell-1)=O(L)$ and $\sum_{\ell\mid H(u)^2}\log\ell\le 2\log H(u)$. Unless
$$
 \#\{\ell\le y:\ell\mid H(u)^2\}\le1
 \quad\text{or}\quad
 \operatorname{rad}_{I_1}H(u)^2>p^b,                                \tag{2}
$$
both coefficients vanish. In fact when the radical is at most $p^b$, even the shortened small-prime cutoff $D/\ell$ contains the entire radical for $\ell\in I_1$, and deleting at most one prime leaves a nonempty set. Finally, if $H(u)\le p^{b/2}$, all cutoff sums relevant to (1) contain the whole remaining radical since $D/\ell\ge p^b$. Every prime in the support then belongs to $I_1\cup I_2$. Thus $C_0$ is supported only at the identity on this range. The derivative equals $-\log\ell\, b(u)$ on a single nontrivial prime power, $\sum_{\ell\in I_1\cup I_2}2\log\ell/(\ell-1)$ at the identity, and zero otherwise.

## The radial derivative and short prime powers

The exact mollified exponent average of $L'_K(\Psi,1)/(2L)$ has radial factor
$$
 S_-(t)=\frac1L\sum_{(m,pf)=1}\frac{\chi_K(m)}m E_1(tm^2),
 \qquad E_1(x)=\int_1^\infty e^{-rx}\frac{dr}r ,
 \qquad t=cH(v^{-1}u)^2/P ,
$$
with fixed $c>0$, as in (7) of the squarefree angular inverse. Uniformly for $c/P\le t\le 1$,
$$
 S_-(t)=\frac{(-\gamma_{\rm E}-\log t)s_0-2s_1}{L}
                +O_f(\sqrt t/L),
 \quad s_0=\sum_{(m,pf)=1}\frac{\chi_K(m)}m,\quad
 s_1=\sum_{(m,pf)=1}\frac{\chi_K(m)\log m}{m}.                       \tag{3}
$$
The restricted periodic character has bounded partial sums uniformly in $p$ by inclusion-exclusion at the fixed primes and at $p$. After subtracting the displayed main terms the weight is $\sqrt t\,F(\sqrt t\,m)$, where $F(z)=(E_1(z^2)+\gamma_{\rm E}+2\log z)/z$. This smooth function has bounded variation on $(0,\infty)$, as its expansion is $O(z)$ at zero and its derivative is $O((1+\log z)/z^2)$ at infinity. Partial summation proves (3). Both $s_0,s_1$ are uniformly bounded and $s_0$ is bounded away from zero.

For $H(u)>Q$ the bounds for the two translated tame lattices in the positive-sign proof still give $o(1)$. At $t\ge1$ use $E_1(t)\ll e^{-t}/t$, and at smaller $t\ge c/P$ boundedness of $S_-(t)$ follows from (3). For $H(u)\le Q$, $H(v^{-1}u)\le Qp^{2b}$. The absolute angular and inverse weights summed on this range cost at most $p^{b/2+o(1)}$ by (2),(4) of the positive-sign proof and its short trivial count, whereas the error in (3) is $O(Qp^{2b-3/2}/L)$. We are left with
$$
 \sum_{H(u)\le Q} A(u)
 \left(\left[s_0+L^{-1}((-\gamma_{\rm E}-\log c)s_0-2s_1)\right] C_0(u)
                     +s_0 C'_0(u)/L\right).                         \tag{4}
$$
All shells $p^{b/2}<H\le Q$ outside $[p^{0.95}/2,2p^{1.05}]$ cost $o(1)$ by the strict power savings and the bounds after (1). Within this critical interval the translate tame only at $p^2$ still costs $o(1)$ by its Ramanujan factor.

For $H\le p^{b/2}$ the total nonconstant prime-power contribution in (4) is $o(1)$. We recall the estimate with the endpoint constants. The $p^2$-only terms have the same Ramanujan saving just noted (the dyadic bound for their absolute unnormalized mass with $C^{\omega}$ weights is $p^{-1/2+o(1)}+Qp^{-2+o(1)}$). For the remaining terms put $T=e^w$ for a dyadic upper endpoint. Fix exponent $m$ and one orientation at each prime, and count directions $\mathfrak l^m$ tame modulo $P$. With $h=\lfloor L/(2w)\rfloor$ the products of $h$ such directions occupy $O(p)$ primitive representatives since $T^{2h}\le P$. Each product determines its ordered factors up to $h!$. Thus the count on the shell at fixed $m$ is $O(h p^{1/h})$, uniformly in $h$; there are $O(1+w)$ choices for $m$. If $w\le (4/5)\log L$ the elementary lattice count $O(T^2)$ gives $O(L^{4/5}\log L)=o(L)$ after summing weights $(\log\ell)/H$. For the other $w\le (b/2)\log p+O(1)$, $p^{1/h}\le \exp(0.70w)$ for all large $p$ since $\log p=L/3$. The shell cost is $O(L(1+w)^2 e^{-0.30w})$. Its sum is $o(L)$, proving the assertion after division by $L$.

## The critical shell with one marked prime

For $H$ in the critical interval take pair products in a common orientation, put $X=H^2$ and write $n=NZ$ for their norms, so $n\ll p^5$. Every product of two inputs from the first set of (2) has at most two distinct prime factors $\le y$. For each angular class the number of primitive such products is
$$
 O\left(1+\frac{X^2}{P}(\log p)^{-1/4}(1+\log\log p)^2\right).       \tag{5}
$$
To see this, use the parallel lines along a shortest vector in the determinant-$P$ lattice as in (6) of the positive-sign proof. On a noncentral line fix one prohibited residue for each split prime $\ell\le z=\exp\sqrt{\log p}$. At most two of those chosen residues can occur. For each exceptional set $S$ of at most two such primes impose the prohibited congruences at that set and sieve out those at every other prime. For a line interval of length $J_0$ the upper bound, summed over $S$, is
$$
 \ll J_0\prod_{\ell\le z}^{\rm split}(1-1/\ell)
       \sum_{|S|\le2}\prod_{\ell\in S}(\ell-1)^{-1}
       +J_0(\log p)^{-2}(1+\log\log p)^2+p^{o(1)} .
$$
Indeed the even Bonferroni truncation at $C\log\log p$ has error at most $(\log p)^{-2}$ in density on the interval already restricted modulo $\prod_{\ell\in S}\ell$. Its integer-count error over all $S$ is at most $z^{O(\log\log p)}$. The shortest vector is nonzero in at least one split component at every such $\ell$. The central line has at most two primitive points. Summing over the others gives (5), including the line error since $X/\sqrt P\gg p^{0.39}$.

We record how to retain the multiplicities needed for this estimate. Put $E=\lceil\exp(\sqrt{\log\log p})\rceil$. Treat an input as exceptional if its norm has either small-prime radical exceeding $p^b$ or any prime exponent at least $E$. For any fixed $A,B>0$ the sum of $\tau(n)^B$ over possible primitive products having either of those properties in one specified class is $O_{A,B}(X^2 P^{-1}(\log p)^{-A})$ after increasing $R$. For large radical this is exactly the proof of (7) of the positive-sign endpoint, with the short squarefree divisor now chosen in $(p^{b/2},p^{b/2}y]$ and with $R$ increased accordingly. For a high power $\ell^E\mid n$ one has $\ell\le (Cp^5)^{1/E}$. Choose $k=\lfloor bE/10\rfloor$, so $k\to\infty$ and $\ell^k\le p^b$. Majorize $\tau(n)^B$ by a constant times $\sum_{d\mid n,\ d\le p^b}\tau(d)^{C_B}$ by the same short-divisor argument. Dividing out oriented ideals of norm $[d,\ell^k]\le p^{2b}$ gives
$$
 \ll \frac{X^2}{P}(\log p)^{C_1}(k+1)^{C_2}
                          \sum_{\ell}\ell^{-k}
$$
after summing over $d,\ell$. Indeed the extra local factor at $\ell$ in $\sum_{d\le p^b}\tau(d)^{C_B}2^{\omega(d)}(d,\ell^k)/d$ is $O((k+1)^{C_B+1})$ by first summing its powers up to $k$ and then their geometric tail. Since $k/\log\log p\to\infty$, this proves the required saving of arbitrary fixed log power.

On each of the other inputs admitted by (2) at most one prime $\le y$ occurs with exponent $<E$. All larger prime exponents together sum to $O(1/\delta)$. Thus both input weights and the orientation correction cost $(\log p)^{o(1)}$. On pair products there are at most two exceptional small primes with exponents below $2E$ and all other exponents have total $O(1/\delta)$, so their factorization multiplicities cost the same. Using (5) and also the direct $O(p)$ count of primitive inputs yields a weighted shell count bounded by
$$
 (\log p)^{o(1)}
 \min\left\{p,\sqrt p+\frac{H^2}{p}(\log p)^{-1/8}\right\}.
$$
Its dyadic sum after division by $H$ is $o(1)$. On the exceptional inputs use the arbitrary log saving for products with weight $\tau(n)^B$. In a common orientation the property in question persists on every pair product. Using weighted random orientation with correction $2^{\omega}$, all weights, including the fourth power of the normalized coefficients of (4), and all factorization multiplicities are bounded by $\tau(n)^B$ times a fixed constant. Exactly as in the positive-sign proof, the sum of either the first or the fourth powers of the input weights in the shell is $O_A(H^2p^{-1}(\log p)^{-A})$. For $H\le p$ use the former estimate; for $H>p$ combine the latter by Hölder with the unweighted $O(p)$ count. The dyadic sum after division by $H$ is again $o(1)$.

It follows that (4) equals
$$
 s_0\left(1+\frac1L\sum_{\ell\in I_1\cup I_2}
                       \frac{2\log\ell}{\ell-1}\right)+o(1).
$$
This is bounded away from zero. Thus at least one conjugate on the wild orbit has nonzero first derivative. The Gross–Zagier and character-projection argument of the squarefree angular inverse transfers nonvanishing to the full orbit. In particular the result applies at conductor $p^3$ with the tame character already fixed; nonvanishing at conductor $p^2$ on the tame-trivial original branch is a separate question.
