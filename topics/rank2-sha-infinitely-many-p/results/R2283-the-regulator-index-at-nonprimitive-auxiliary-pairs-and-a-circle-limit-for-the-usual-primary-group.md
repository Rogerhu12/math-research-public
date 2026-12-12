# R2283 — The regulator index at nonprimitive auxiliary pairs and a circle limit for the usual primary group

**状态：已证明（本文明确陈述的中间结论）；主目标尚未完成。**

完整原稿见 [来源笔记](../notes/2026-12-12-the-regulator-index-at-nonprimitive-auxiliary-pairs-and-a-circle-limit-for-the-usual-primary-group.md)。以下保留全部证明正文。

# The regulator index at nonprimitive auxiliary pairs and a circle limit for the usual primary group

Keep $E=389\mathrm a1$, its basis $P,Q$, the honest mixed modular-symbol integer $M(q,r)$ and the ordinary non-anomalous study range of [the single-conductor length formula](../notes/2026-12-12-one-mixed-modular-symbol-integer-reads-the-usual-primary-lengths-at-several-primes-on-the-same-conductor.md). Put $h_p=\log_p\#\Sha(E/\mathbf Q)[p^\infty]$, with value $\infty$ for an infinite primary group. We compute the truncated valuation of the same integer even when the two known rational points fail to generate the auxiliary groups. If their localization matrix has one unit entry, its determinant enters with multiplicity **two**. This accounts for a proportion $1-p^{-4}$ of pairs conditional on the two specified Frobenius classes. For the remaining matrices a finite alternating form measures the difference from the square of the full index.

We also remove the point-matrix test completely from a limiting criterion. Fix a study prime $p$ and increase its conductor precision $e$. On the clean auxiliary pairs with $\gcd(q-1,r-1)=20p^e$, with both Frobenius matrices single Jordan blocks and with the specified $5$-adic nonzero normalization, vary one primitive root uniformly. The true angle $4M(q,r)/\gcd(q-1,r-1)$ tends to Haar measure on the circle if $h_p<\infty$. It is exactly uniform on the four primitive fifth roots, in additive notation, if $h_p=\infty$. This statement concerns the actual two-prime period. The proof also identifies the limitation of using a sieve or changing primitive roots to make new primes appear.

## The image of the relaxed Selmer group

Fix $e\ge1$, put $R=\mathbf Z/p^e$ and $T=E[p^e]$, and suppose each auxiliary Frobenius on $T$ is conjugate to $J=\left(\begin{smallmatrix}1&1\\0&1\end{smallmatrix}\right)$. These are exactly two primes of [Sakamoto's](https://ems.press/content/serial-article-files/29299) $\mathcal P_{e,0}$. At the two primes together put $L=H^1_{\rm ur}(\mathbf Q_q,T)\oplus H^1_{\rm ur}(\mathbf Q_r,T)\simeq R^2$. Identify the sum of the two transverse groups with $L^\vee=\operatorname{Hom}(L,\mathbf Q_p/\mathbf Z_p)$ by local duality. The complete local group is then the hyperbolic group $L\oplus L^\vee$ with symmetric pairing
$$
   ((x,u),(y,v))\longmapsto u(y)+v(x).
$$
The sum of the local Weil–Tate pairings is symmetric because exchanging the two degree-one cocycles and exchanging the two arguments in the alternating Weil pairing each contributes a minus sign. The unramified subgroup is isotropic since unramified classes are inflated from a procyclic unramified quotient of $p$-cohomological dimension one. A transverse class is killed on the maximal local cyclotomic $p$-subextension of $\mathbf Q_\ell(\mu_\ell)$; this is totally ramified. Inflation–restriction represents it by a cocycle with values in the fixed points of the absolute group of that extension. As $T$ is unramified and its Frobenius is one Jordan block, the fixed points form a cyclic $R$-line. The Weil pairing is trivial on that line, proving transverse isotropy. The direct sum and freeness of the local lines are Sakamoto, Section 2.3.

Let $S=\operatorname{Sel}_{p^e}(E/\mathbf Q)$ be the usual Selmer group. Write $S_0,S^{\rm rel},S_{\rm tr}$ for strict, relaxed and transverse conditions at the two primes, with classical conditions elsewhere. Write
$$
 I=\operatorname{loc}S\subset L,\qquad W=\operatorname{loc}S^{\rm rel}
           \subset L\oplus L^\vee,\qquad A=(L/I)^\vee.
$$
Then $W\cap L=I$. The group $W$ is isotropic by global reciprocity, since the local conditions away from the two selected primes are self-orthogonal. By (3) of the preceding proof,
$$
  \operatorname{length}(S^{\rm rel}/S)=\operatorname{length}(L/I).
$$
The projection of $W$ into $L^\vee$ therefore equals $A$: it is contained in the annihilator of $I$ by isotropy and has that group's full order. Consequently $W/I$ is the graph of a homomorphism $b:A\longrightarrow L/I=A^\vee$. Its associated pairing $A\times A\longrightarrow\mathbf Q_p/\mathbf Z_p$ is alternating. Indeed isotropy makes it skew-symmetric, and two is invertible. The image of $S_{\rm tr}$ under localization is $W\cap L^\vee=\ker b$: if the first coordinate of a representative maps to zero in $L/I$, subtract an element of $I$. In each case the kernel of localization to the complete two-place group is $S_0$.

Let $s=\operatorname{length}\Sha(E/\mathbf Q)[p^e]$. The rational points give $\operatorname{length}S=2e+s$. As $\operatorname{length}I=2e-\operatorname{length}A$, one obtains the exact equality
$$
  \operatorname{length}S_{\rm tr}
          =s+\operatorname{length}A+\operatorname{length}\ker b.       \tag{1}
$$
In particular $A$ needs at most two generators. If its elementary divisors are $p^a,p^b$ with $0\le a\le b\le e$, the alternating form is determined by its value on the two generators. If that value has order $p^t$, $0\le t\le a$, the map has image of order $p^{2t}$, by evaluation against the two individual generators. Thus (1) equals $s+2(a+b-t)$. For cyclic $A$ the form is identically zero.

No assumption on the rational-point localization was used in the integral Fitting comparison of the preceding proof, only in the subsequent identification of the transverse group with the primary truncation. More explicitly, Sakamoto's Theorem 2.20(2), Theorem 3.17 and Proposition 3.19 apply to these same Jordan auxiliaries and give
$$
 \min(e,v_p(M(q,r)))=\min(e,\operatorname{length}S_{\rm tr}).          \tag{2}
$$
The integral cyclotomic main conjecture is supplied by multiplicative ramification at $389$, and the stabilization and transfer factors are checked at every $e$ in the preceding note. In particular (1) computes a length governing the original two-prime modular symbols, rather than a different Selmer structure that merely has the same parity.

## The exact square of a cyclic point-lattice defect

Let $U:R^2\to L$ be the matrix of reductions of $P,Q$. Write $I_0=\operatorname{im} U$ and $D=\operatorname{length}(L/I_0)$. Since $I_0\subset I$, (1) gives for all matrices
$$
         s\ \le\ \operatorname{length}S_{\rm tr}\ \le\ s+2D.           \tag{3}
$$
Suppose at least one entry of $U$ is a unit. Then $L/I_0$ is cyclic of length $k=\min(e,v_p(\det U))$, where a zero determinant in $R$ means $k=e$. We claim
$$
 \boxed{\qquad\min(e,v_p(M(q,r)))=\min(e,h_p+2k).\qquad}             \tag{4}
$$
If $h_p\ge e$, including infinity, $s\ge e$ and (3) proves the formula. If $h_p=h<e$ then $s=h$. The Kummer sequence has the form $0\to R^2\to S\to B\to0$ with $B=\Sha[p^e]$ of length $h$. The ring $R$ is self-injective: a map $p^iR\to R$ sends $p^i$ into $p^iR$ and hence extends to $R$. By Baer's criterion applied to both coordinates the inclusion of $R^2$ splits. A complementary copy of $B$ is killed by $p^h$, so its localized image lies in $p^{e-h}L$. Hence
$$
       I_0\subset I\subset I_0+p^{e-h}L.
$$
If $k<e-h$, then $p^{e-h}L\subset I_0$, so $I=I_0$. The cyclic case of (1) gives $h+2k$. If $k\ge e-h$, then $L/I$ surjects onto $L/(I_0+p^{e-h}L)$ of length $e-h$. Again $A$ is cyclic, so (1) gives at least $h+2(e-h)\ge e$. This proves (4), including the loss of precisely two powers per step before saturation. In particular the formula does not assume triviality of the finite part of $\Sha[p^\infty]$.

For arbitrary $U$ write the elementary divisor lengths of its cokernel as $a_0\le b_0$. If $h<e$ and the coefficient is nonzero in $R$, then the preceding containment forces $b_0<e-h$. Otherwise $L/I$ has largest elementary-divisor length at least $e-h$ and $s+2(a+b-t)\ge h+2(e-h)\ge e$. Thus every nonzero coefficient already has $I=I_0$, and on it the valuation lies between $h+2b_0$ and $h+2(a_0+b_0)$ inclusive with parity $h\bmod2$. The possible intermediate correction is the order of the alternating form in (1). This explains the special role of a single unit entry in (4).

## Distribution of the point matrix and cost of removing its test

For every sufficiently large $p$ in the stated ordinary range, conditional on the two Jordan classes, the two rows of $U$ are independent uniform vectors in $R^2$, up to independently changing local generators. This follows from the full simultaneous affine Kummer image of the two points established in the preceding note. All the Smith conditions used here are independent of these local generators. The same matrix distribution holds when one fixes the old $5$-adic classes and requires $\gcd(q-1,r-1)=20m$ with $p^e\parallel m$. The extra determinant-lift condition, excluding simultaneous congruence to one modulo $p^{e+1}$, concerns the **linear torsion** representation. It is independent of the affine translations at depth $e$. The external prime sieve in (10) of that note uses cyclotomic fields of disjoint ramification and its tail estimate applies after any fixed finite affine conditions.

In particular the probability that $U$ has a unit entry is $1-p^{-4}$ at every depth. Its probability of residual rank two is $(1-p^{-1})(1-p^{-2})$. Its probability of residual rank one is $(p^2-1)^2/[(p-1)p^4]$, by counting nonzero rank-one outer products up to common rescaling. Given a fixed rank-one residual matrix, choose a unit pivot. After fixing the other three entries, the complementary entry at higher levels gives a uniform multiple of $p$ as determinant. Thus for $1\le k<e$ its conditional probability of valuation $k$ is $(1-p^{-1})p^{-(k-1)}$, and that of $k=e$ is $p^{-(e-1)}$. This gives positive densities for every value in (4) allowed by the elementary divisors; the joint densities multiply for different study primes at the same actual conductor. In particular on the clean pairs simultaneous local Smith data with one unit entry give the exact order
$$
       \operatorname{ord}_{m}(M(q,r))
            =\prod_{p^e\parallel m}p^{(e-h_p-2k_p)_+}.                \tag{5}
$$

We also need a bound that includes matrices with all entries in $pR$. For $1\le j\le e$ a uniform matrix satisfies
$$
 \Pr(\det U\in p^jR)=(1+p^{-1})p^{-j}-p^{-2j-1}.                    \tag{6}
$$
To see this, let $i$ be the minimum valuation of the two first-column entries. The probability $i\ge j$ is $p^{-2j}$. For $0\le i<j$ its probability is $(1-p^{-2})p^{-2i}$, and a unimodular row transformation makes the determinant $p^i$ times a uniform entry from the other column. Summing the conditional probability $p^{-(j-i)}$ yields (6). On $\det U\notin p^jR$ one has $D=v_p(\det U)<j$ by Smith form. Thus when $h_p=h<e$, the $p$-primary order of (1) modulo $p^e$ is at least $p^{e-h-2(j-1)}$ on that event by (2)–(3). No information about the unknown alternating form is required.

## All primitive roots at one auxiliary, on the actual coefficient

For a clean pair from the preceding note let $G=\gcd(q-1,r-1)=20m$, with the nonzero normalization at $5$. Put $x=4M(q,r)/G\bmod\mathbf Z$. Its additive order is $5K$ with $K=\operatorname{ord}_m(M(q,r))$: multiplication by $4$ kills the full possible $2$-part, and $5\nmid M$. Let $g_q$ range uniformly over all primitive roots, keeping $g_r$ fixed. If $g_q$ changes to $g_q^u$ its indices are multiplied by $u^{-1}$ modulo $q-1$. Formula (1) in the preceding note implies that the residue of $M$ is multiplied by $u^{-1}$ modulo $G$. The reduction map $(\mathbf Z/(q-1))^\times\to(\mathbf Z/(5K))^\times$ is surjective, since any unit on a divisor lifts to a unit by Chinese remaindering. Thus the roots give the uniform orbit on the primitive elements of order $5K$. Varying both roots does not enlarge this orbit.

For any integer $a$, the orbit average of $\exp(2\pi i a x)$ is the Ramanujan sum $c_{5K}(a)/\varphi(5K)$. Indeed the orbit is the reduced residue system divided by $5K$. Taking $a=5$ gives exactly
$$
     \mathbb E_{g_q}\cos(2\pi\cdot20 M/G)=\frac{\mu(K)}{\varphi(K)}. \tag{7}
$$
Here the component of order five contributes one, since $m$ is prime to $5$. Thus (7) is exactly one when $K=1$. If every prime dividing $m$ exceeds $Y>2$ and $K>1$, its absolute value is at most $1/(Y-1)$. In particular this specific bounded Fourier test has a fixed separation between the allowed old angles and any new sufficiently large prime order. This computation also shows why merely changing the generators or choosing their values by CRT cannot force a new prime into the order.

## A circle limit without screening the rational point reductions

Fix now $m=p^e$. For each $e$ average on ordered prime pairs satisfying the following conditions only:

- the two Frobenius classes in the fixed auxiliary field at $5$ and the indicated old places of the preceding note,
- the two linear Jordan classes modulo $p^e$ and $\gcd(q-1,r-1)=20p^e$.

Call this set $\mathcal B_{p,e}$. Its density is given by (10) in the preceding note after replacing $d_{p,e}$ by $[p^{2e-1}(p-1)]^{-2}$; the point-matrix probability has been removed. Take $q,r\le X$, average uniformly on $\mathcal B_{p,e}$, and independently average over $g_q$. For every continuous real or complex function $f$ on $\mathbf R/\mathbf Z$ these averages have the following two-step limit, meaning that their upper and lower limits in $X$ both approach the displayed value as $e\to\infty$ (use real and imaginary parts separately):
$$
 \begin{cases}
 \displaystyle\int_{\mathbf R/\mathbf Z} f(x)\,dx,&h_p<\infty,\\[4pt]
 \displaystyle\frac14\sum_{a=1}^{4}f(a/5),&h_p=\infty.
 \end{cases}                                                         \tag{8}
$$
In the second case the assertion is exact for each pair and every $e$. Indeed (2)–(3) give $p^e\mid M$, hence $K=1$. In the first case let $h=h_p$. For $e>h$ the distribution bound (6) applies to the actual prime pairs in $\mathcal B_{p,e}$ as $X\to\infty$. If $K=p^d$, then the $p$-component of the Ramanujan sum at a fixed nonzero frequency $a$ vanishes as soon as $d>v_p(a)+1$. Choosing $j\ge1$ with $e-h-2(j-1)>v_p(a)+1$ ensures this vanishing when $\det U\notin p^jR$. The complementary contribution has absolute upper limit at most $(1+p^{-1})p^{-j}$ by (6). One can take $j$ tending to infinity linearly in $e$ for fixed $h,a$. All nonconstant Fourier coefficients consequently tend to zero, while the constant coefficient is one. Uniform approximation by trigonometric polynomials proves (8). In particular the bounded observable in (7) tends to zero if $h_p$ is finite and is one identically if it is infinite. This conclusion permits finite nontrivial primary groups of arbitrary length.

Equations (7)–(8) reduce an infinite-prime result for this curve to a genuine cancellation statement for one bounded observable, with no reduction matrix for $P,Q$ in the statistic. For example, if there are arbitrarily large study primes for which the lower limit in $e$ of the lower limit in $X$ of (7) on $\mathcal B_{p,e}$ is strictly less than one, then each of these primes has finite whole primary group. The sieve used to construct $\mathcal B_{p,e}$ measures its frequency and exactly preserves the matrix distribution. By itself its Euler product assigns positive density under either alternative in (8).

There is a further limitation specific to linear relations on finite augmentation quotients. Fix a finite set $S$ of known successful study primes. Every finite abelian group $B$ carries a canonical projection onto the sum of its $S$-primary parts. The projections commute with all homomorphisms of finite abelian groups, including transition maps and changes of primitive roots. Applying them at every finite conductor preserves all linear compatibilities among positive-degree graded coefficients that take values in such groups, and preserves the coefficients at the finitely many chosen primes. Outside $S$ it gives zero. Equivalently these projections are multiplication by the same idempotent in $\widehat{\mathbf Z}$. This observation is limited to the finite coefficient systems. The projected family has not been shown to come from a common rational modular-symbol class on $X_0(389)$. A proof of the cancellation required by (8) must use an arithmetic property of the true periods beyond these linear compatibilities and the local sieve probabilities.
