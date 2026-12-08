# The order of the complete four-colour product on the original auxiliary primes

Let $\mathcal B_q\in\mathbf F_q^\times$ be the complete original R57.54 product for $E_{219}$. For a finite set $S$ enlarged by all fixed exceptional study primes and by $2,3$, write $q=\pi\bar\pi$, $\pi=a+bi$ primary, and $h_\ell=v_\ell(q-1)$. Define an ordinary positive integer
$$
 M_S(q)=\prod_{\ell\mid q-1,\ \ell\in S\ {\rm or}\ \pi\equiv\pm1\bmod\ell\mathbf Z[i]}\ell^{h_\ell}
 \prod_{\ell\mid q-1,\ \ell\notin S,\ \pi\not\equiv\pm1\bmod\ell\mathbf Z[i]}
                 \ell^{\lfloor h_\ell/2\rfloor}.
$$
For $\ell\mid q-1$ the congruence $\pi\equiv\pm1$ in one study embedding is equivalent to this Gaussian congruence: conjugation sends $\pi$ to $\pi^{-1}$ modulo $\ell$, so both embeddings give the same sign. There are infinitely many study primes at which the usual primary for $E_{219}$ is finite if and only if, for every such $S$, some original $q$ satisfies
$$
                             \mathcal B_q^{M_S(q)}\ne 1.              \tag{1}
$$
For the forward implication, take a successful $\ell\notin S$ of finite usual length $t$. R57.87--88 give a generic $q$ at any precision $h>t$ with unit reading of their integral point, including the two study-place splitting conditions when $\ell$ splits. Thus $2v_\ell(j_q(\mathcal B_q))=t<h$ at this $q$. The same valuation results on passing to the full quotient modulo $\ell^{h_\ell}$, with $h_\ell\ge h$. Hence the $\ell$-part of the multiplicative order is $\ell^{h_\ell-t/2}>\ell^{\lfloor h_\ell/2\rfloor}$, as required. Conversely the failure of the power identity gives a generic $\ell\notin S$ with order exponent $e>\lfloor h_\ell/2\rfloor$. If $h_\ell$ is even this gives $2v_\ell(j_q(\mathcal B_q))=2(h_\ell-e)<h_\ell$. For odd $h_\ell$ it gives the same strict inequality. Use R57.55 (1) at a split study prime, or R57.87 (1) at an inert study prime where the study place splitting is automatic. Either gives a finite usual primary at $\ell$. The exponent is computed from the marked Gaussian prime and the rational integer $q-1$.

## A positive-density set for a direct nonidentity test

There is a simpler sufficient condition with a positive-density supply of primes *before* testing the product. For any fixed $S$ there is a set $\mathcal Q(S)$ of positive relative natural density among rational primes $q$ on the original ray with the following properties:
$$
 q\equiv13\bmod24,\quad v_3(q-1)=1,\quad
 q\not\equiv1\bmod\ell\ \ (\ell\in S,\ell>3),
$$
and for every $\ell>3$ outside $S$,
$$
 \ell^2\nmid q-1,\qquad \pi\not\equiv\pm1\bmod\ell\mathbf Z[i].
$$
On this set, (1) reduces to the single inequality $\mathcal B_q\ne1$ in the full residue field. In fact $v_2(q-1)=2$, $v_3(q-1)=1$, so the R57.100 twenty-fourth-power statement kills the entire $2,3$-part of $\mathcal B_q$. Every other prime divisor of its order is generic, is outside the stipulated set, and occurs to precision one. Each such divisor yields $\Sha(E_{219}/\mathbf Q)[\ell^\infty]=0$. This last consequence asks for more than mere finiteness wherever (1) could have a positive finite-length witness.

Here are the density details. Take the marked Gaussian primary prime modulo the conductor at 2. The old conditions $(3/q)=1$ and $(219/q)=-1$ on the indicated $q$ progression reduce to $(q/73)=-1$. One may take $q\equiv13\bmod72$ at $2,3$. At $73$ take a nonzero quadratic nonsquare for $q$. At every other fixed odd $\ell\in S$ take a nonzero norm class different from $1$; the norm on $(\mathbf Z[i]/\ell^j)^\times\to(\mathbf Z/\ell^j)^\times$ is surjective. The norm condition at $2$ and primary condition are compatible, for example $13=\mathrm N(3+2i)$ with a primary associate. These are nonempty fixed unions of ray classes. They can be chosen stable under conjugation. The prime ideal theorem in fixed ray classes supplies positive density on the marked degree-one ideals, hence on rational split primes.

For $\ell>3$ outside this fixed modulus write $\chi=(-4/\ell)$. The exact good fraction modulo $\ell^2\mathbf Z[i]$ is
$$
                  1-\frac1{\ell(\ell-1)}-\frac2{\ell(\ell-\chi)} .
$$
Indeed the incidence $\mathrm N\pi=1\bmod\ell^2$ has proportion $1/\varphi(\ell^2)$. The incidence $\pi=\pm1\bmod\ell$ has proportion $2/((\ell-1)(\ell-\chi))$, and precisely $1/\ell$ of the lifts of either sign have norm $1\bmod\ell^2$ by the trace on the first principal units. These two subtractions with the overlap removed give the displayed factor. Finite sets of these factors multiply by the Chinese remainder theorem. Each is positive and their deficits have convergent sum.

For the tail in the disk $\mathrm N\pi\le X$, first take $Y<\ell\le X^{1/8}$. Classical rational Bombieri--Vinogradov for moduli $\ell^2$ and the imaginary-quadratic ray-class Bombieri--Vinogradov estimate for moduli $\ell\mathbf Z[i]$ bound the union by
$$
 O\left(\frac X{\log X}\sum_{\ell>Y}\frac1{\ell^2}\right)+o(X/\log X).
$$
For the second estimate use Huxley's prime-ideal ray-class theorem, as in R57.16, commit cbcac5042e895afa312525dd9c3aad1d720ef316, proof blob 427ef3423ff985cde71db3ea7737dc4bd42c5a7d. It bounds the sum over ideal moduli of norm at most $X^{1/2}/(\log X)^{B(A)}$ of the maximum count error per ray class, with weight $h(\mathfrak q)/\varphi_K(\mathfrak q)$, by $O_A(X/(\log X)^A)$. In $K$ the weight is at least $1/4$ by the ray class exact sequence. The moduli $(\ell)$ have norm $\ell^2\le X^{1/4}$. The two signs are covered by at most two ray classes, each with main term at most $4\operatorname{li}(X)/((\ell-1)(\ell-\chi))$. The rational moduli $\ell^2$ are also within the classical range and give main terms $\operatorname{li}(X)/\varphi(\ell^2)$. Taking $A>2$ proves the estimate, unconditionally. See [Huxley, Theorem 1](https://doi.org/10.1112/jlms/s2-3.2.233), [Akbary, Theorem 2.2](https://www.cs.uleth.ca/~akbary/greatestrevised2.pdf) and [Darbar--Mukhopadhyay--Viswanadham, §3, Lemma 7](https://doi.org/10.1007/s40993-022-00421-x). For larger $\ell$, the norm congruence contributes at most $\sum_{\ell>X^{1/8}}^{\sqrt X} (X/\ell^2+1)$. The two Gaussian cosets contribute $O(\sum_{\ell>X^{1/8}}^{\sqrt X}(X/\ell^2+\sqrt X/\ell+1))$ by lattice counting in the disk; here $0<|b|\le\sqrt X$. Both bounds are $o(X/\log X)$. Letting $Y$ grow proves the asserted natural density and positivity of the product, without a uniformity requirement on $S$.

## A qualitative order-growth criterion

Write $\overline\delta_{\mathscr R}$ for upper natural density among the original split auxiliary primes $\mathscr R$. For fixed $S$ the numbers $M_S(q)$ are tight in density:
$$
       \lim_{T\to\infty}\overline\delta_{\mathscr R}
                      \{q:M_S(q)>T\}=0.                              \tag{2}
$$
To see this, take $Y>\max S$. A prime $\ell>Y$ can enter $M_S(q)$ only when $\ell^2\mid q-1$ or $\pi\equiv\pm1\bmod\ell$. The two-range tail estimates just proved apply to all of $\mathscr R$ by the upper bound on all primes and the fixed positive density of $\mathscr R$. The upper density of this union tends to zero with $Y$. For the finitely many $\ell\le Y$ the upper density of $v_\ell(q-1)>A$ tends to zero as $A\to\infty$, by the prime number theorem in the fixed progression $1\bmod\ell^{A+1}$. If none of these finite or infinite tail events occurs, $M_S(q)\le\prod_{\ell\le Y}\ell^A$. Taking $Y$, then $A$, then $T$ proves (2). The same argument proves tightness if at every prime satisfying $\ell^2\mid q-1$ the *full* factor $\ell^{h_\ell}$ is kept.

It follows that the raw order-growth condition
$$
 \lim_{H\to\infty}\overline\delta_{\mathscr R}
       \{q:\operatorname{ord}_{\mathbf F_q^\times}(\mathcal B_q)>H\}>0       \tag{3}
$$
is sufficient for the original infinite-study-prime assertion, even on $E_{219}$ alone. In particular it suffices to have any positive-upper-density subset of $\mathscr R$ on which the orders tend to infinity, at arbitrarily slow speed. If only finitely many study primes had finite usual primary, they could all be placed in $S$, and (1) would give $\operatorname{ord}(\mathcal B_q)\mid M_S(q)$ for every original $q$. This contradicts (2) and (3).

In fact (3) forces infinitely many study primes with *trivial* usual primary. Suppose these primes were all in a fixed finite $S$ together with the fixed omissions. For $\ell\notin S$ with $h_\ell=1$ and generic $\pi$, R57.55 or R57.87 at precision one implies $j_q(\mathcal B_q)=0$, since the usual length is at least one or is infinite. Thus every prime divisor of the order belongs to $S$ or satisfies one of the two exceptional tail conditions. The product keeping their full prime powers is tight by the preceding proof, again contradicting (3). The ordinary implication here is R57.55, valid without complete splitting at the two ordinary study places; the inert study place splits automatically in R57.87.

The positive-density Miller agreement of R57.90 implies (3). To verify this implication even for upper density, fix $H$. At primes of agreement with order at most $H$, the $\ell$-angular reading of $\mathcal B_q$ is zero for every study prime $\ell>H$. The forbidden Frobenius condition used in R57.90 applies unchanged to these primes: it gives a nonzero reading of $Y_q$, $\ell\mid q-1$, and both $a-1$ and $b$ units. For any finite collection of the eligible large split $\ell>H$ the upper density of such agreements is bounded by the product of $1-(\ell-3)/(\ell(\ell-1))$ over that collection, by the verified independence for the fixed semiabelian point in R57.90. The product tends to zero since the reciprocals of the split primes have divergent sum. This shows that, for each fixed $H$, deleting agreement primes of order at most $H$ does not lower their upper density. Hence (3) follows if the agreement has positive upper density. Criterion (3) itself involves only the complete original residue, without a comparison to the Miller value. Growth of that residue's order on a positive-upper-density set has yet to be established.


## A sufficient condition on a set of density zero

Let $L=\log X$. Fix $D>0$. If there are arbitrarily large $X$ for which
$$
 \#\{q\le X:q\in\mathscr R,\quad
    \operatorname{ord}(\mathcal B_q)>L^{9(D+1)}\}\gg_D X/L^{1+D}.
$
then $\Sha(E_{219}/\mathbf Q)[p^\infty]=0$ for infinitely many $p$. At the particular scale $X/L^{3/2}$ the smaller order threshold $L^6$ suffices.

Indeed, suppose the primes with trivial usual primary, together with the fixed exceptional primes, form a finite set $S$. As in the proof above, the order divides the product $K_S(q)$ of the full powers $\ell^{v_\ell(q-1)}$ for which at least one of the following holds: $\ell\in S$, $\ell^2\mid q-1$, or $\pi\equiv\pm1\bmod\ell\mathbf Z[i]$. Fix $Y=L^{D+3}$ and discard primes $q$ for which a prime $\ell>Y$ occurs in this product. For $X$ sufficiently large in terms of $S$, such an $\ell$ must satisfy one of the last two conditions. The ordinary residue class $q=1\bmod\ell^2$ and the two Gaussian lattice cosets in the disk of radius $\sqrt X$ together discard
$$
 O\left(\sum_{Y<\ell\le\sqrt X}
       (X/\ell^2+\sqrt X/\ell+1)\right)
   =O(X/Y+\sqrt X\log X)
$$
primes. The upper cutoff uses the nonzero imaginary part of the Gaussian prime in the coset case.

For every remaining $q$, partition $K_S(q)=A B C$. The factor $A$ is supported on $S$, the factor $B$ contains the powers with exponent at least two outside $S$, and $C$ is the squarefree product of the remaining rational primes for which $\pi\equiv\pm1\bmod\ell\mathbf Z[i]$. Put $T=L^{3(D+1)}$. If $A>T$, it has an $S$-smooth divisor $d$ between $T$ and $T\max S$. If $B>T$, it has a powerful divisor $d$ between $T$ and $TY^3$: build it as a product of factors $\ell^2$ and $\ell^3$, stopping on the first crossing. If $C>T$, it has a squarefree divisor $d$ between $T$ and $TY$. The first two incidences require $q=1\bmod d$. All these moduli are fixed powers of $\log X$ in size. The Brun--Titchmarsh inequality bounds their total contribution by $O(\operatorname{li}(X)\sum_{d>T}1/\varphi(d))$, with the sum restricted to the respective type. Both restricted sums are $O_S(T^{-1/3})$. This follows on multiplying each summand by $(d/T)^{1/3}$: the $S$-smooth sum has finitely many geometric local series, and in the powerful sum the local terms start at exponent two with total $O(\ell^{-4/3})$.

For the third incidence there are at most $2^{\omega(d)}$ Gaussian residue choices, one sign at each $\ell\mid d$. Their total prime-ideal main term is bounded by a fixed multiple of $\operatorname{li}(X)2^{\omega(d)}/\varphi_K((d))$. The weighted sum with an extra $d^{1/3}$ converges, since $\varphi_K((\ell))=(\ell-1)(\ell-\chi_{-4}(\ell))$. The sum of all ray-class errors for $d\le TY$ is $O_{D,A'}(X/L^{A'})$ for every $A'>0$ by the Huxley bound above, after absorbing the factor $\max_{d\le TY}2^{\omega(d)}\le TY$ into its logarithmic saving. Therefore, outside $O_{S,D}(X/L^{D+2})$ primes, $K_S(q)\le T^3$. This contradicts the asserted count. For the last statement use $Y=L^4$ and $T=L^2$ in the same proof. The exceptional count is $O_S(X/L^{5/3})=o(X/L^{3/2})$, while $T^3=L^6$. These statements concern the order of the complete product.


## Source and scope review

The root checked the full argument, including the overlap of the two local exceptional conditions and the elementary large-prime tails. The number-field Bombieri--Vinogradov normalization was read in Akbary, Theorem 2.2, page 4 of the authors' text cited above: its weight is $1/T(\mathfrak q)=h(\mathfrak q)/\varphi_K(\mathfrak q)$ for the class-number-one imaginary quadratic field. No unproved Hecke GRH is used. The thin-set bound uses only logarithmic-size moduli and the displayed convergent weighted divisor sums. All implications concern the complete original product, and none of the required order-growth hypotheses has yet been established.
