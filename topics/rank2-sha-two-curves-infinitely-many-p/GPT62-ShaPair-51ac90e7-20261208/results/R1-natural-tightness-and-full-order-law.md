# R1 — Natural tightness and the exact full-depth law of the original eligible cycle order

**Proved intermediate result, using the registered original arithmetic comparisons specified below.** No new successful study prime is produced. The natural tail estimate in §3 is unconditional and does not require those comparisons.

## Statement

Keep the actual absolute cycle $C_q$ from #52 R39, on the original good inert auxiliary primes $\mathcal Q$, with $n_q=(q-1)/2$. Let $S_0$ contain the fixed finite exceptional primes in the preceding arithmetic comparisons (including 2), and $h'_q$ be the part of $\operatorname{ord} C_q$ supported outside $S_0$. For eligible $p$, let $A_{d,p}=\log_p|\Sha(E_d/\mathbf Q)[p^\infty]|$ if finite, and infinity otherwise. Put $A_p=\min_d A_{d,p}$, $Z=\{p:A_p=0\}$. All Sha groups refer to the original usual Kummer conditions.

For each $p$ with $A_p<\infty$ put $b_{d,p}=A_{d,p}-A_p$, and
$$
 T_p(u)=\begin{cases}p^{-u}(1+p^{-1}-p^{-1-\lfloor u/2\rfloor}),&u>0,\\1,&u\le0,\end{cases}
 \qquad
 \kappa_p=\sum_{\ell\ge0}p^{-\ell}
 \left(1-\prod_{d=137,219}T_p(\ell+1-b_{d,p})\right).
$$
An infinite $b_{d,p}$ gives a factor 1. Set $\lambda_p=p^{-A_p-1}\kappa_p$ when $A_p<\infty$, and zero otherwise.

1. In either natural or Abel auxiliary-prime averages, every fixed finite set of exponents $e_p=v_p(h'_q)$ has a limiting independent distribution, with
$$
 \Pr(e_p\ge r)=\lambda_p p^{-(r-1)}\quad(r\ge1),\qquad
 p^{-A_p-1}\le\lambda_p\le p^{-A_p}/(p-1)
 \quad(A_p<\infty).
 \tag{1}
$$
2. If $\sum_{p\in Z}p^{-1}<\infty$, the **natural as well as Abel** distribution of the full integer $h'_q$ converges in total variation to $\prod_p p^{E_p}$, where the $E_p$ are independent with the laws (1). In particular the natural density of $h'_q=1$ is $\prod_p(1-\lambda_p)>0$. If that harmonic series diverges, $h'_q$ escapes every fixed bounded interval in both averaging conventions. Thus no positive fraction of the distribution can be lost to moving primes in the convergent case.
3. For $0<\alpha<1$ the exact extended-real Abel moment, not merely its previous majorant, is
$$
 \lim_{\epsilon\downarrow0}\mathbb E_\epsilon(h'_q)^\alpha
 =\prod_{p\notin S_0}\left(1+\frac{(p^\alpha-1)\lambda_p}{1-p^{\alpha-1}}\right).
 \tag{2}
$$
The product converges iff $\sum_{p\in Z}p^{\alpha-1}<\infty$. We do not claim the natural moment has the same upper limit at this boundary.

Here $\mathbb E_\epsilon$ uses weights $q^{-1-\epsilon}$, normalized over $\mathcal Q$. The natural average counts $q\le X$ uniformly.

## 1. Mixing the exact-depth arithmetic law

Use 93e06dda R5 and R7 for the original comparison, and [4b0f8ac9 R1](https://github.com/Rogerhu12/math-research-public/commit/8ed80bd13d4e9e97f1846d1b46736bdbbba31c8b) for the exact higher-depth actual usual free-block Bockstein and its determinant law. This last proof uses the registered ordinary and supersingular Fitting equalities; we keep these hypotheses/dependencies, do not prove them afresh, and do not replace the original cycle with a model. The ground size bound of 93e06dda R6 says $e_p\le\max(j-A_p,0)$, where $j=v_p(n_q)$; infinite length means zero.

Fix a finite $A_p$. By CRT the exact depth $j=s\ge1$ has relative natural density $1/\varphi(p^s)-1/\varphi(p^{s+1})=p^{-s}$ on $\mathcal Q$. The density of $j=0$ is $1-1/(p-1)$. For a fixed integer $r\ge1$ only $s\ge A_p+r$ can contribute. At such depth put $\ell=s-A_p-r$. The event $e_p\ge r$ is the complement of $s-A_p-e_p\ge \ell+1$. The latter threshold is allowed in 4b0f8ac9 R1 (since $r\ge1$). Its conditional probability is $\prod_d T_p(\ell+1-b_{d,p})$. Summation of the resulting probabilities with weights $p^{-s}$ gives (1). Passage from a bounded depth range to all depths is valid because the omitted set is contained in $p^J\mid n_q$, whose relative natural density is $1/\varphi(p^J)\to0$ for fixed $p$. At least one color has $b_{d,p}=0$; $T_p(u)\le T_p(1)=1/p$ for $u\ge1$ (it is a determinant tail), giving $1\le\kappa_p\le1/(1-1/p)$. This proves the bounds. If $A_p=\infty$, the original comparison gives $e_p=0$ identically.

## 2. Joint finite-depth law; independence is not a moving-prime assertion

We explain the additional simultaneous version of the cochain translation in 4b0f8ac9 R1 §§3–4. Fix finitely many distinct eligible study primes $p_i$, exact depths $j_i$, and coefficient depths $1\le a_i\le j_i$ when $j_i>0$. Fix the same four rational Mordell–Weil basis points as there, for each $p_i$, and its four level-$p_i^{a_i}$ Kummer cocycles and symmetric cup primitives (three primitives per color). Let $S$ be the union of their finitely many ramified places and the old places for all the $p_i$. Take a common Galois base $F$ containing $K=\mathbf Q(i)$, all these division fields, all cyclotomic fields of orders $p_i^{j_i+1}$ (also for $j_i=0$), and all rational radicals $\ell^{1/p_i^{a_i}}$ for finite $\ell\in S$.

For each $i$ write $J_i=K(E_{137}[p_i],E_{219}[p_i])$. The residual joint Kummer image over $J_i$ is the full sum of four two-dimensional modules as in the cited proof. It is still full over $F$: first the compositum of the division and cyclotomic fields is abelian over $K$, so its Galois group over $J_i$ is abelian and conjugation by $G_K$ is trivial. Every elementary abelian $p_i$-section under $G_{\mathbf Q}$ therefore has only one-dimensional constituents (conjugation factors through the order-two quotient). On adjoining rational radicals, the new Galois group embeds into the product of the root-of-unity modules, by ratios of images of the specified radicals; conjugation is the corresponding cyclotomic action on each coordinate. Its elementary abelian $p_i$-sections also have only one-dimensional constituents. The two stages give a normal Galois-stable filtration, so any elementary abelian $p_i$-quotient of $\operatorname{Gal}(F/J_i)$ has only such constituents. The common quotient with the residual joint Kummer field must vanish: its simple constituents are absolutely simple two-dimensional $E_d[p_i]$, as proved in the cited R1. This establishes the full residual image over $F$, and the same Nakayama argument there gives the full level-$p_i^{a_i}$ image on $G_F$.

Over $F$ the field cut out by the $i$-th Kummer coordinates and cup primitives has $p_i$-power degree. Indeed the coefficients are trivial on $G_F$, and the cocycle multiplication formulas define a finite two-step group on the coordinates (additive Kummer coordinates and additive primitive coordinates with the bilinear cup cross term). This group has $p_i$-power cardinality. The kernel is normal under $G_{\mathbf Q}$ by the cocycle formulas: conjugation of an element whose Kummer and primitive coordinates vanish still has zero coordinates (the cross terms with that element vanish). These fields over $F$ are thus Galois of pairwise coprime degrees and have full direct-product Galois group in their compositum over $F$. This follows successively from the degree of each intersection dividing both its prime-power degree and the product of the other prime-power degrees.

Now fix any base Frobenius element satisfying all specified depths and inertness. The CRT congruences on the cyclotomic subfield are compatible; no assumption of disjointness of the residual torsion fields is needed. Each cochain-field fibre has the full translation group of its own coordinates with the other coordinates fixed. The old-place character values for every $i$ are fixed by the rational radicals in $F$. Exactly as in 4b0f8ac9 R1 §§3–4, conjugation shifts each Kummer vector to zero since the original inert Frobenius has $1-\mathrm{Fr}$ invertible at $p_i$. On each zero-vector fibre the commutators give all symmetric translations in each of the two free blocks. The local cochain formula has the same fixed old-place summand on that fibre. The direct-product property permits the translation and conjugation separately at each $i$; hence the valuation conditions on all these blocks have product probabilities in this fibre. They are conjugacy invariant (a change of marking changes determinant by a unit). Summing the identical probabilities over base elements and applying Chebotarev proves the joint law at fixed depths. If $j_i=0$ there is no cochain test and $e_{p_i}=0$.

Finally exact-depth congruences have product densities by CRT. For a fixed finite set of study primes, truncate all depths at $J$, then use the union bound $\sum_i1/\varphi(p_i^J)$ for the omitted depths, and let $J\to\infty$. This proves the independent finite-dimensional natural law. Partial summation turns each fixed event's relative natural density into the same Abel density. No estimate uniform in a growing field discriminant has been used.

## 3. A moving large-prime tail on actual shifted primes

The following elementary sieve bound closes a gap between Abel domination and natural tightness. For **any** set $U$ of odd primes with $\sum_{p\in U}1/p<\infty$, put $s_Y=\sum_{p\in U,p>Y}1/p$. Then
$$
 \limsup_{X\to\infty}\frac{\#\{q\in\mathcal Q:q\le X,\ \exists p>Y,\ p\in U,\ p\mid n_q\}}{\#\mathcal Q(X)}
 \ll \sqrt{s_Y}\qquad(s_Y\le1/16).
 \tag{3}
$$
If $s_Y=0$ the set is empty. Otherwise split at $X^{1-\eta}$, $0<\eta\le1/4$. On $Y<p\le X^{1-\eta}$, Brun--Titchmarsh for $q\equiv1\bmod p$ gives after normalization $O(s_Y/\eta)$. For the larger primes, drop the restriction $p\in U$; write $q=kp+1$, $k<X^\eta$. We prove, with an absolute constant, the two-linear-form upper bound needed here:
$$
 \#\{z<t\le B:t,\ kt+1\text{ prime}\}
 \ll (k/\varphi(k))^2\,B/(\log B)^2+B^{1/2},
 \quad z=B^{1/12}.
 \tag{4}
$$
It holds uniformly in positive integers $k$ for sufficiently large $B$. Here $t$ is a positive integer, not an auxiliary-prime variable.

For completeness, an elementary Selberg square argument proves (4). Let $\mathcal D$ be the squarefree $d\le z$ prime to $2k$. At each allowed prime $l$ exactly two residue classes of $t$ have $l\mid t(kt+1)$. Write $g(d)=2^{\omega(d)}/d$, $h(l)=g(l)/(1-g(l))=2/(l-2)$, extend $h$ multiplicatively to $\mathcal D$, and $J=\sum_{d\in\mathcal D}h(d)$. For real weights $\lambda_1=1$ supported on $\mathcal D$, the square of the divisor sum $\sum_{d\mid t(kt+1)}\lambda_d$ majorizes the indicator of the prime pairs counted in (4). Summing and counting roots by CRT gives main term
$$
 B\sum_{d,e\in\mathcal D}\lambda_d\lambda_e g([d,e])
 =B\sum_{l\in\mathcal D}\frac{u_l^2}{h(l)},\quad
 u_l=\sum_{d\in\mathcal D:l\mid d}\lambda_dg(d).
$$
The equality follows by expanding $1/g((d,e))=\sum_{l\mid(d,e)}1/h(l)$. Möbius inversion on this divisor-closed support gives $\lambda_1=\sum_l\mu(l)u_l$. Choose $u_l=\mu(l)h(l)/J$; inversion gives these weights and $|\lambda_d|\le g(d)^{-1}\sum_{l:d\mid l}h(l)/J\le d$. The CRT counting error is at most $\sum_{d,e}|\lambda_d\lambda_e|2^{\omega([d,e])}\le(\sum_{d\le z}d^2)^2=O(z^6)=O(B^{1/2})$. The main term is $B/J$.

We have $J\ge \sum_{d\le z,\,(d,2k)=1}\mu^2(d)2^{\omega(d)}/d$. Splitting each odd squarefree integer into its factors on and off the primes of $k$ shows that this latter sum is at least
$$
 \left(\prod_{l\mid k,\ l>2}(1+2/l)^{-1}\right)
 \sum_{d\le z,\ d\ {\rm odd}}\mu^2(d)2^{\omega(d)}/d.
$$
The prefactor is at least $(\varphi(k)/k)^2$. For the sum, restrict its ordered coprime factorizations $d=ab$ to $a,b\le\sqrt z$, odd. The total harmonic weight of all such pairs before squarefreeness and coprimality is $H^2$, $H=\sum_{a\le\sqrt z,\ a\ {\rm odd}}1/a\asymp\log z$. For any odd prime $l$, each of the three bad conditions $l^2\mid a$, $l^2\mid b$, $l\mid(a,b)$ removes at most $H^2/l^2$, by dividing out the indicated factors and bounding the shorter sums by $H$. Since $3\sum_{l\ge3,\ l\ {\rm odd\ prime}}l^{-2}\le3(\pi^2/8-1)<1$, a fixed positive fraction remains. Thus $J\gg(\varphi(k)/k)^2(\log B)^2$, proving (4).

For $k<X^\eta$, use $B=X/k$; every prime $p>X^{1-\eta}$ is greater than $B^{1/12}$. The total count from (4) is
$$
 \ll \frac{X}{(\log X)^2}
       \sum_{k\le X^\eta}\frac{(k/\varphi(k))^2}{k}
     +X^{(1+\eta)/2}
 \ll \frac{X}{(\log X)^2}(1+\eta\log X)+X^{(1+\eta)/2}.
$$
The last inequality follows by expanding $(k/\varphi(k))^2=\sum_{d\mid k}c(d)$, with $c$ nonnegative, supported on squarefree $d$, and $c(l)=(1-1/l)^{-2}-1=O(1/l)$. Hence $\sum_d c(d)/d<\infty$; summing over multiples of $d$ gives the claimed logarithmic bound. Normalize by $\#\mathcal Q(X)\sim X/(2\log X)$. For fixed $\eta$ the upper limit is $O(\eta)$, with absolute constant on $0<\eta\le1/4$. Taking $\eta=\sqrt{s_Y}$ proves (3). This proof avoids assuming uniform Brun--Titchmarsh near its endpoint.

## 4. Full-order natural and Abel tightness

For eligible $p\notin Z$, the actual ground size bound (93e06dda R6) and the alternating finite Cassels--Tate pairing imply $e_p>0$ only if $p^3\mid n_q$: the successful finite nonzero primary has length at least two. Uniformly in the natural limit, the tail from such primes $p>Y$ is $O(Y^{-2})$. Indeed for $p^3\le X^{1/2}$ Brun--Titchmarsh bounds the relative count by $O(\sum_{p>Y}1/\varphi(p^3))$. For $p^3>X^{1/2}$, use the trivial count $\le X/p^3$ of integers $q=1\bmod p^3$, $q>1$, and sum over all integers $p>X^{1/6}$; the result is $O(X^{2/3})=o(X/\log X)$.

Apply (3) with $U=Z$. If its harmonic series converges, the upper limiting natural probability that $h'_q$ has any prime divisor $>Y$ tends to zero. For the Abel tail, use the uniform progression bound of [a76c91d2 R1](https://github.com/Rogerhu12/math-research-public/commit/efdcd2c55c403c059e442032de15100304b2079d), §2:
$\mathbb P_\epsilon(m\mid n_q)\ll1/\varphi(m)$ uniformly in odd $m$ and $0<\epsilon\le1/2$. Summing for $m=p$ on $Z$ and $m=p^3$ off $Z$ gives the same vanishing tail.

The limiting independent variables of §2 satisfy $\sum_p\Pr(E_p>0)=\sum_p\lambda_p<\infty$ exactly when $\sum_{p\in Z}1/p<\infty$, by (1) and $A_p\ge2$ or infinity off $Z$. Thus almost surely only finitely many prime coordinates are nonzero; each coordinate is a finite integer almost surely by its geometric tail. For fixed $Y$ truncate the finitely many coordinates at $J$ as well. This is a finite-support variable, for which §2 implies total variation convergence. The probability of any of those coordinates exceeding $J$ is bounded in the natural upper limit by $\sum_{p\le Y}1/\varphi(p^{J+1})$; the Abel bound gives the same up to a constant. In the limiting process it also tends to zero by (1). Coupling each actual integer with its truncated integer bounds their total variation distance by their probability of disagreement. First send $J\to\infty$, then $Y\to\infty$, using the moving-prime tail just proved. This proves assertion 2 in the convergent case and the positive density of order 1.

In the divergent case, for any fixed $H$, the event $h'_q\le H$ implies absence of every prime $H<p\le Y$ from its support. By §2 its upper limiting probability is at most $\prod_{H<p\le Y}(1-\lambda_p)$, which tends to zero. This proves escape in both averaging conventions.

## 5. Actual full Abel moment

From (1), for a single limiting coordinate and $0<\alpha<1$, summing the increments of $p^{\alpha E_p}$ gives
$$
 \mathbb E p^{\alpha E_p}
 =1+\sum_{r\ge1}(p^{\alpha r}-p^{\alpha(r-1)})\lambda_p p^{-(r-1)}
 =1+\frac{(p^\alpha-1)\lambda_p}{1-p^{\alpha-1}}.
$$
For a finite set of primes, use §2 first on truncated exponents; independence gives the finite product in the limit. The expansion $m^\alpha=\sum_{b\mid m}c_\alpha(b)$, with $c_\alpha$ multiplicative and $c_\alpha(p^r)=p^{\alpha r}-p^{\alpha(r-1)}\ge0$, permits passage to all integers. If the series on $Z$ diverges, finite products give an arbitrarily large lower bound, since the factors on $Z$ are comparable in their increments to $p^{\alpha-1}$. In the convergent case use precisely the summable majorant of a76c91d2 R1 §4: $h'_q\mid \prod_p p^{\max(v_p(n_q)-u_p,0)}$, with $u_p=0$ on $Z$, $u_p=2$ on the other eligible primes; exceptional primes can be omitted. For $b=\prod p^{r_p}$ in the divisor expansion, $b\mid h'_q$ implies $\prod_{r_p>0}p^{r_p+u_p}\mid n_q$. The uniform Abel progression bound thus dominates its term by $C\,c_\alpha(b)/\prod_{r_p>0}\varphi(p^{r_p+u_p})$. The sum of this majorant is finite by the convergent local series of that earlier result, since $\alpha<1$ and $\sum_{p\in Z}p^{\alpha-1}<\infty$. Dominated convergence and §2 give exactly the product (2). Its convergence criterion follows again from (1), the length-two lower bound off $Z$, and the summability of $p^{\alpha-3}$.

## Scope

The new natural tightness estimate is about the actual moving prime tail, not a fixed-prime Chebotarev heuristic. It also shows that a proof of density zero of the original eligible order-one event would imply $\sum_{p\in Z}1/p=\infty$, and hence the first goal in a stronger form. We have not proved that density-zero assertion, any independent lower bound for the original cycle, or even another successful study prime. In particular finite success, infinitely many sparse success primes, and the unknown case of a positive harmonic mass cannot be resolved from the law alone. Both original completion gates remain open. The second gate additionally requires the same fixed curve and every exceptional primary finite.

References: 93e06dda R5, R6, R7, 4b0f8ac9 R1 (actual usual Fitting inputs and fixed-depth law), a76c91d2 R1 (uniform Abel progression domination); Montgomery--Vaughan, *The large sieve*, Mathematika 20 (1973), 119--134, for Brun--Titchmarsh. The two-linear-form sieve calculation is given explicitly above. No unproved external positive-rank BSD, RH or Lean statement is used as a new black box.
