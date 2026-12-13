# R2982 — All eight native cubic characters of the ordinary division field and the nonatomic relative class number distribution

**状态：已证明（本文明确陈述的中间结论）；主目标尚未完成。**

完整原稿见 [来源笔记](../notes/2026-12-13-all-eight-native-cubic-characters-of-the-ordinary-division-field-and-the-nonatomic-relative-class-number-distribution.md)。以下保留全部证明正文。

# All eight native cubic characters of the ordinary division field and the nonatomic relative class number distribution

This is a supplement to R2622 and R2614. R2622 already proves density-one vanishing of the whole exponent-three tame subgroup and the propagation for genuinely mixed characters, inside its stronger, auxiliary-marked sextic theorem. R2614 already proves the nonatomic Euler-product and discrete-value argument, including the density-one class-number conclusion for $K T_p$. The proofs of these statements below are included for verification. The additional input here is the fixed class with $p\equiv4\bmod9$ on which the **actual CM unit correction at 5** makes the opposite cubic Frobenius nontrivial. R2622 uses $p\equiv1\bmod36$ and obtains trivial opposite cubic Frobenius. This difference removes the four pure cubic positions on both entire wild axes and gives the transfer identification for the whole cubic packet at every pair of wild depths.

Let $K=\mathbf Q(\zeta_3)$ and $E:y^2=x^3+225$. For a large split rational prime $p=\pi\bar\pi$, put $D_{a,b}=K(E[\pi^a],E[\bar\pi^b])$. Let $J\subset D_{1,1}$ be the maximal elementary abelian cubic subextension over $K$. Then

1. For relative natural density one of these $p$, the **entire ordinary ideal $p$-class group of $J$ is zero**. Consequently all eight nontrivial tame characters of its group $C_3^2$ have zero component in the $p$-class group of $D_{1,1}$.
2. The four genuinely mixed cubic characters remain zero in every $D_{a,b}$ on the same set. There is a fixed nonempty union of old ray classes of positive rational prime density, with $p\equiv4\bmod9$, on which **all eight** remain zero at every depth, apart from a subset of density zero.
3. On that latter set let $V_{a,b}$ retain the cubic tame quotient and both whole wild axes of $D_{a,b}$, and let $V^0_{a,b}$ retain just the two wild axes. Transfer identifies $\operatorname{Cl}(V^0_{a,b})[p^\infty]$ with $\operatorname{Cl}(V_{a,b})[p^\infty]$ for all $a,b$. This allows arbitrary growth of the tame-trivial component.

Here all eight labels are specified in advance as the nontrivial cube-order labels. The originally designated elliptic character has order $p-1$ and is outside this set for large $p$.

## The four cyclic cubic subfields over $K$

The ordinary inertia and disjointness of R2978 give $\operatorname{Gal}(D_{1,1}/K)=(\mathbf F_p^\times)^2$, with complex conjugation interchanging the two coordinates in the common scalar convention. Raising each coordinate to $(p-1)/3$ gives the two native cubic characters. Their coordinate fields $J_\pi,J_{\bar\pi}$ have one moving ramified prime each. The product character belongs to the cyclotomic determinant and gives $J_+=KT_p$, where $T_p$ is the real cyclic cubic field of conductor $p$. The ratio gives $J_-$ with $\operatorname{Gal}(J_-/\mathbf Q)=S_3$: conjugation inverts its cyclic cubic kernel. These four fields exhaust the four lines. The characters of $J_\pi,J_{\bar\pi}$ over $K$ have conductor dividing a fixed old modulus times their single moving prime. Those belonging to $J_-$ have conductor dividing the same fixed modulus, enlarged if necessary, times $p\mathcal O_K$. This follows from the fixed Hecke character of $E$, whose finite unit correction has fixed conductor, and tame inertia at the moving primes.

We use the following consequence of the log-free zero density estimate of Thorner and Zaman, Theorem 1.2, as proved by the contour shift in R2970. For $p\in[X,2X]$, every one of the finitely many primitive nontrivial characters just specified, and the rational characters $\chi_p,\epsilon\chi_p$ below, has
$$
        |L(1)|\ll_\nu(\log\log X)^2
$$
apart from $O_\nu(X^\nu)$ primes, for each fixed $\nu>0$. Different moving primes are distinguished by their primitive conductors, of norm $O(X^2)$ at most. The fixed ground field for each invocation is $\mathbf Q$ or $K$. We also use the sharper form of the approximation from that proof: at $Y=(\log X)^{12/\lambda}$, for a suitably small fixed $\lambda>0$ and outside the same exceptional set, the difference of the logarithm and the exponentially smoothed prime-power series at 1 is $o(1)$. Indeed the new vertical line costs $O_\lambda(Y^{-\lambda/4}\log X)$ and the horizontal integrals decay exponentially at height $(\log X)^3-3$.

The absolute discriminants of $J_\pi$ and $J_{\bar\pi}$ are $O_E(p^2)$ by conductor-discriminant. Their unit ranks are two. Every nontorsion unit $u$ in either generates the cubic field over $K$, since $\mathcal O_K^\times$ is finite. Its rational field must ramify at $p$, or its compositum with $K$ would be unramified at $p$. Thus $p$ divides its rational field discriminant. In bounded degree the polynomial discriminant of an integral generator is at most a fixed constant times a fixed power of its multiplicative height, by the product of root differences. Consequently every such unit has logarithmic height $\gg\log p$. The shortest vectors of the two-dimensional logarithmic unit lattice have length $\gg\log p$, so its covolume is $\gg(\log p)^2$. The same argument applies to the cyclic cubic $T_p$ of discriminant $p^2$: every nontorsion unit generates this prime-degree real field. The analytic class number formula now gives
$$
       h(J_\pi),\ h(J_{\bar\pi}),\ h(T_p)
                         \ll_\nu p(\log\log p)^4/(\log p)^2<p
$$
for large nonexceptional $p$. Indeed the variable zeta factors in each case are precisely the pair of conjugate cubic Hecke or Dirichlet $L$-functions.

Let $F=J_-^{\langle c\rangle}$ for a complex conjugation $c$. The action on three letters gives signature $(1,1)$. Its discriminant is $O_E(p^2)$ by tame inertia of order three at $p$ and bounded old conductor. Its regulator is $\gg\log p$ by the unit-generator argument. Its zeta function is $\zeta(s)L_K(s,\lambda_p)$ for either of the cubic characters of $J_-/K$ by induction of the standard representation. Hence $h(F)\ll_\nu p(\log\log p)^2/\log p<p$. Every irreducible representation of $S_3$ in characteristic $p>3$ has invariants under $\langle c\rangle$ or $C_3$: the standard representation has a conjugation-fixed line and both one-dimensional representations are trivial on $C_3$. Prime-to-$p$ transfer therefore gives $\operatorname{Cl}(J_-)[p^\infty]=0$ from $F$ and $K$.

## The remaining CM sextic field

Write $\epsilon$ for the quadratic Dirichlet character of $K$, and $\chi_p$ for either of the primitive cubic characters of conductor $p$. Coprimality of the conductors gives $|d_{J_+}|=3^3p^4$ and $d_{T_p}=p^2$. The factors in $\zeta_{J_+}/\zeta_{T_p}$ are $L(\epsilon)$ and $L(\epsilon\chi_p),L(\epsilon\bar\chi_p)$. For all sufficiently large $p$ there are exactly six roots of unity in $J_+$: any extra one would give one of finitely many fixed cyclotomic fields in degree six, while the cubic subfield varies and the quadratic subfield is $K$. The Hasse unit index $Q_p=[\mathcal O_{J_+}^\times:\mu_6\mathcal O_{T_p}^\times]$ is one or two, by $u\mapsto u/\bar u\in\mu_6$, and $R_{J_+}/R_{T_p}=4/Q_p$. Using $L(1,\epsilon)=\pi/(3\sqrt3)$, the exact relative class number formula is
$$
          \frac{h(J_+)}{p\,h(T_p)}
               =\frac{3 Q_p}{4\pi^2}|L(1,\epsilon\chi_p)|^2.          \tag{1}
$$
Here $\pi$ in archimedean constants denotes the usual real number. The quotient $h(J_+)/h(T_p)$ is an integer: the ordinary Hilbert class field of $T_p$ is totally real and disjoint over $T_p$ from its imaginary quadratic extension $J_+$. Chebotarev in their compositum represents every class by a prime splitting in $J_+$, so ideal norm to $\operatorname{Cl}(T_p)$ is onto. Since $h(T_p)<p$ off the previously discarded set, $p\mid h(J_+)$ would force $|L(1,\epsilon\chi_p)|^2$ to belong to the fixed discrete set
$$
                   \bigcup_{Q=1,2}\frac{4\pi^2}{3Q}\,\mathbf Z_{>0}.   \tag{2}
$$
The denominator $p$ in (1) is essential to this conclusion.

## A limiting Euler product with no atoms

For each degree-one prime ideal $\mathfrak p$ of $K$, $p=N\mathfrak p$, write $\chi_{\mathfrak p}(\ell)=(\ell/\mathfrak p)_3$ for the cubic residue symbol. This gives one of the above primitive Dirichlet characters, and the conjugate prime gives its conjugate. Work among prime ideals in any one fixed ray class. For rational primes $\ell$ outside its fixed modulus and $3$, these symbols have independent uniform values in $\mu_3$ on every finite set of indices: the Kummer compositum $K(\sqrt[3]{\ell})$ has the full product group and intersects the given ray field trivially. Every nontrivial product character is ramified at a prime dividing one of its distinct indices, by its nonzero valuation there. One may include the finitely many old symbols by refining into finitely many ray classes; the same independence holds over every resulting class for all other indices. Removing degree-two prime ideals costs $O(\sqrt X)$ in a dyadic interval.

On such a refined class the random model has the prescribed old symbols and independent uniform $Z_\ell\in\mu_3$ elsewhere. The real random series
$$
        B=\sum_\ell -\log|1-\epsilon(\ell)Z_\ell/\ell|
$$
converges in $L^2$ and almost surely by the centered independent linear terms of square-summable variance and the absolutely summable higher terms. The prime values $\log|L(1,\epsilon\chi_{\mathfrak p})|$ converge in distribution to $B$. Here are the uniform tail details. In the preceding smoothed approximation the terms of degree at least two beyond $\ell>W$ cost $O(1/W)$, uniformly. The linear terms beyond $\ell>Y^2$ have negligible smoothed tail. On the fixed ray class the mean square of
$$
       \sum_{W<\ell\le Y^2}
          \frac{\epsilon(\ell)e^{-\ell/Y}}{\ell}(\ell/\mathfrak p)_3
$$
is bounded by $\sum_{\ell>W}\ell^{-2}+o_W(1)$ as $X\to\infty$, choosing $W$ past the fixed primes. In fact any off-diagonal correlation for $\ell,r$ is the prime average of the cubic Kummer character of $\ell/r$, twisted in the ray-class indicator by one of finitely many fixed characters. Its conductor norm is $\ll(\ell r)^{O(1)}$ times a fixed factor: at primes over $3$ the local cube-class group is fixed and finite, and elsewhere a ramified cubic part is tame of conductor exponent one. It remains nonprincipal by ramification at $\ell$. The fixed-base-field Siegel–Walfisz theorem for Hecke characters gives arbitrary fixed logarithmic saving uniformly over this polylogarithmic range of conductors. Thus even after summing the two harmonic weights the off-diagonal terms are $o(1)$. The diagonal bound follows directly. For fixed $W$ the finite unsmoothed Euler terms have limiting distribution by the finite Kummer calculation, and smoothing tends to one there. First letting $X$ and then $W$ tend to infinity proves the asserted convergence by truncation. This dyadic proof also implies the natural-density version by summing dyadic intervals.

This limiting law has no atoms. Use any $N$ of the infinitely many remaining primes with $\epsilon(\ell)=1$. At each such prime the real summand takes two values, and the larger occurs with probability $1/3$. Conditional on all other terms, subsets of the $N$ larger choices yielding one specified total form an antichain, because all the increments are strictly positive. Counting maximal chains of the subset lattice gives $\sum_j a_j/\binom Nj\le1$, where $a_j$ counts the subsets of size $j$ in the antichain. Its probability is at most the largest atom of $\mathrm{Binomial}(N,1/3)$, which is $O(N^{-1/2})$. Let $N\to\infty$. A finite mixture over the old symbols is also nonatomic. The logarithms of the square roots of the set in (2) form a closed subset of $\mathbf R$ with zero limiting probability. Weak convergence consequently shows that (2) holds with relative natural density zero on any fixed ray class, including the family without an imposed ray condition. Passing from ideals to rational split primes is valid since the absolute $L$-value is unchanged by conjugation. This finishes the estimate for $J_+$.

Every character of $C_3^2$ is trivial on the subgroup fixing at least one of the four cyclic subfields. Transfer in degree prime to $p$ and semisimplicity of the tame action now show $\operatorname{Cl}(J)[p^\infty]=0$ at the stated relative density one.

## The two opposite Frobenius values

Mixed characters pass both inertia tests of R2978. For pure cubic characters it suffices to impose that the cubic character of the $\pi$ axis see nontrivial Frobenius at $\bar\pi$, and conversely. These two requirements are conjugate. We exhibit one fixed ray condition achieving them.

Take a primary generator $\alpha$ of $\pi$ with $\alpha\equiv 2\bmod9\mathcal O_K$. Then $p\equiv4\bmod9$ and $\bar\alpha$ is primary too. Cubic reciprocity gives $(\bar\alpha/\alpha)_3=(\alpha/\bar\alpha)_3$, whereas conjugation interchanges these two symbols and inverts $\mu_3$. Hence both are one. On primary generators the CM Hecke value at $(\bar\alpha)$ is $u(\bar\alpha)\bar\alpha$ in the orientation of the $\pi$-axis character, with a fixed finite character $u$ supplying the unit correction (inverting the Frobenius convention preserves the test). Its cubic part can be prescribed nontrivial while keeping the displayed congruence and all other old local residues fixed away from $5$. Indeed $E$ is the cubic twist of $y^2=x^3+1$ by $15$ over $K$. The latter curve has good reduction at $5$, whereas $K(\sqrt[3]{15})/K$ has full tame cubic inertia at the prime over $5$, from valuation one. Varying the primary generator modulo the old conductor at $5$ varies the three possible cubic unit corrections, also after conjugation. The Chinese remainder theorem gives a fixed invertible ray class with the required residues. Since $v_3(p-1)=1$, the nontrivial cubic component of $u(\bar\alpha)\in\mu_6$ has nontrivial residue modulo cubes of $\mathbf F_p^\times$. The factor $\bar\alpha$ is a cube there by reciprocity. The Frobenius thus passes the opposite-axis test, as does its conjugate. The union with the conjugate ray class cuts out a positive natural density set of rational primes; the preceding class estimates hold with relative density one on it.

R2978 now propagates vanishing along both full wild axes for all eight characters. The decomposition by the order-nine tame group, and transfer on its trivial character, give the claim for $V_{a,b}$. R2970 treats an inert, single-prime cubic branch. R2974 and R2978 give aggregate bounds on larger sets of characters. Here every nontrivial character of a specified two-axis cubic packet has been removed together.

Primary analytic sources: J. Thorner and A. Zaman, [An unconditional GLn large sieve](https://doi.org/10.1016/j.aim.2020.107529), Theorem 1.2; L. J. Goldstein, [A generalization of the Siegel–Walfisz theorem](https://doi.org/10.2307/1995404), Transactions AMS 149 (1970), 417–429.
