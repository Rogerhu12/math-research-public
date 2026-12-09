# The coefficient and the index cannot coincide in the four original Mordell sequences

Use the four fixed Mordell curves $M=M_d:y^2=x^3+27d^3$, $d=19,43,67,163$, their integral generators $G=G_d$, and $B_r^2=\operatorname{den}x([r]G)$. Suppose $B_r=Z^p>1$ for primes $r,p$. For sufficiently large $p$ one has **$r\ne p$**. There is an effective bound for $p$ on the diagonal with $p\equiv5\bmod6$. For the other residue class, the [split-prime-index theorem](R2119-the-split-prime-index-of-an-original-mordell-denominator-and-its-full-rotation-representation.md) gives $r\gg_d p\log p$ when $r\equiv1\bmod3$; it excludes $r=p$ for sufficiently large $p$ under that theorem's large-prime convention.

Here is the more general assertion proved below. Fix $D>0$, assume $r\le Dp$, and take $\epsilon\in\{1,-1\}$ with $\epsilon r\equiv1\bmod6$. Set

$$
             n=|\epsilon r-1|/6,\qquad
             t=\operatorname{ord}_{M(\mathbf F_p)}(\bar G).

$$
For sufficiently large primes $r,p$ in this range,

$$
                         \gcd(n,t)\le C_{d,D}.                          \tag{1}

$$
Here all fixed exclusions may be taken as in the [divisor-gap theorem](R2119-a-divisor-gap-for-the-four-original-mordell-indices-and-the-reduction-order-at-the-coefficient-prime.md). In particular, $\#M(\mathbf F_p)/\gcd(\#M(\mathbf F_p),|\epsilon r-1|)$ must tend to infinity along any such unbounded sequence. The bounded ratio $r/p$ is needed for (1). The unequal-prime case with an unbounded complementary factor remains open.

## 1. The exact contribution of the fixed primes

Put $k=\mathbf Q(\sqrt{-d})$, $c=9d\sqrt{-d}$, and

$$
                         V(P)=\frac{y(P)-c}{y(P)+c},\qquad V(O)=1 .

$$
For rational nontorsion $P$, this is a nonzero norm-one element of $k$. The equality $V(G)=1$ would give $c=0$, and $V(G)=-1$ would give $y(G)=0$. Thus the fixed element $V(G)$ is distinct from both signs.

We spell out the local information used from §§2–3 of the divisor-gap theorem. There is a fixed finite set $S$ of split rational primes of $k$ such that for every $u\mid n$, if $q\notin S$ and $v_{\mathfrak q}V([u]G)\ne0$ at $\mathfrak q\mid q$, then the generator $\pi_q$ of $\mathfrak q$ coming from ordinary CM Frobenius is a nonzero rational scalar modulo $p$. Hence $\pi_q/\bar\pi_q\equiv1\bmod p$. This exact scalar, including the sign of the local comparison, comes from the six $k$-marked sections used there. A projectively small Frobenius of unspecified order would not suffice for this assertion. The coefficient prime $p$ is inert in $k$ by [R1336](R1336-original-marked-level-six-and-prime-index-perfect-power-equivalence.md). All inert and ramified prime valuations of each norm-one element vanish. Enlarge $S$ to include the finite support of $V(G)$. Every $q\in S$ is prime to $6d$, since 2 and 3 are inert and $d$ is ramified.

Let $\mathcal P$ be the fixed finite set comprising 2, 3, all $q\in S$, and all prime factors of $\#M(\mathbf F_q)$ for $q\in S$. Take $u\mid n$ with all its prime factors outside $\mathcal P$, allowing $u=1$. Write $e_u=1$ when $u=1\bmod3$ and $e_u=-1$ when $u=-1\bmod3$. Then

$$
                    V([u]G)\ \equiv\ \pm V(G)^{e_u}\pmod p.            \tag{2}

$$
In particular the left side cannot be either sign for sufficiently large $p$, uniformly in $u$.

To prove (2), fix $q\in S$ and either prime $\mathfrak q\mid q$. At this place the zeros and poles of $V$ are simple and have disjoint reductions: their ordinates are $c,-c$ and their abscissae satisfy $x^3=-108d^3$. They are precisely the six non-kernel three-torsion points in the divisor-gap theorem. The ordinates separate the two triples, negation interchanges the triples, and $3x^2$ is a unit there. Multiplication by $u$ is bijective on $M(\mathbf F_q)$, so $[u]\bar G$ is one of these six points if and only if $\bar G$ is. In that case multiplication acts on it by $e_u$. The residual point lifts uniquely as a three-torsion section $T$ over the unramified base, and $G-T$ belongs to the formal group. Since $q\nmid u$, the unit linear term in formal multiplication gives the same depth to $G-T$ and $[u](G-T)$. The simple divisor calculation therefore gives the signed equality of integers

$$
                  v_{\mathfrak q}V([u]G)=e_u\,v_{\mathfrak q}V(G) .
                                                                         \tag{3}

$$
When neither reduction is in the divisor, both sides are zero. This also explains why the signs in (3) agree at **all** the fixed primes, including the primes at which $V(G)$ is a unit.

It follows that $W=V([u]G)V(G)^{-e_u}$ has trivial ideal valuations on $S$. Every nonzero valuation outside $S$ is over a split prime with $\pi_q/\bar\pi_q\equiv1\bmod p$. The field $k$ has class number one and units $\{\pm1\}$. Pairing conjugate valuations in its principal fractional ideal yields

$$
                 W=\pm\prod_{q\notin S}(\pi_q/\bar\pi_q)^{b_q}

$$
with finite support and integer exponents, after choosing one orientation at each split prime. This proves (2). Excluding the fixed primes over the nonzero $V(G)-1,V(G)+1$ proves the last assertion.

## 2. Bounding the common divisor

We use the following two outputs of the divisor-gap theorem, with constants independent of $u$.

* There are fixed $B,c_1>0$ such that $n$ has no divisor $v$ with $B<v<c_1\sqrt{\log p}$.
* For every $v\mid n$, either $[2v]\bar G=O$ or $[v]\bar G$ is the reduction of one of a fixed finite set of rational points of $M$. Write the latter points as $bG+T'$, with $b$ in a fixed finite integer set and $[2]T'=O$.

The first output implies the $\mathcal P$-smooth part of $n$ is bounded by a fixed integer. Indeed, enlarge $B$ to be at least one. If that part exceeded $B$, multiply its prime factors with multiplicity until first exceeding $B$. The resulting divisor is at most $B\max\mathcal P$, which lies below $c_1\sqrt{\log p}$ for sufficiently large $p$.

Write $\gcd(t,n)=g_0u$, where all primes dividing $g_0$ lie in $\mathcal P$ and $u$ is prime to $\mathcal P$. We have just bounded $g_0$. Since $u\mid n$, (2) excludes $[2u]\bar G=O$: the origin has $V=1$ and every finite two-torsion point has $y=0$, $V=-1$. In the second output we must therefore have $b\ne0$. It yields $t\mid2(u-b)$. Since $u\mid t$, this implies $u\mid2b$, so $u$ too is uniformly bounded. This proves (1). The elementary divisibility

$$
 \frac{t}{\gcd(t,n)}
 \ \Bigm|\ \frac{\#M(\mathbf F_p)}{\gcd(\#M(\mathbf F_p),n)}
 \ \le\ 6\,\frac{\#M(\mathbf F_p)}{\gcd(\#M(\mathbf F_p),|\epsilon r-1|)}

$$
and $t\to\infty$ prove the complementary-factor assertion. For the limit, each fixed nonzero multiple of $G$ specializes to the origin at only finitely many good primes.

When $r=p\equiv5\bmod6$, cubing permutes $\mathbf F_p$, so $\#M(\mathbf F_p)=p+1=6n$. The complementary factor in the last display is one. Equivalently $t/\gcd(t,n)\le6$ and (1) bounds $t$, a contradiction for sufficiently large $p$. A direct reading avoids even the general bound: the divisor-gap theorem gives the growing prime $\ell=t/(t,2)\mid n$; every sufficiently large such $\ell$ is coprime to $\mathcal P$; (2) at $u=\ell$ contradicts $[2\ell]\bar G=O$. Both proofs use the same signed valuations, and neither requires any splitting condition on $\ell$ or any hypothesis on the number, size, or depths of the primes dividing $Z$.

## 3. The exact residue of every prime outside a fixed set

The sign in (2) can be settled on the four actual curves. Enlarge $\mathcal P$ and $S$ as above if necessary; enlarging only adds finitely many places. For **every** positive divisor $u\mid n$ supported outside $\mathcal P$,

$$
                  [u]\bar G=[e_u]\bar G,\qquad
                  t\mid u-e_u,\qquad e_u=(u/3)\in\{1,-1\}.               \tag{4}

$$
In particular each prime $s\mid n$ outside this one fixed set has $s\equiv(s/3)\bmod t$, simultaneously for all its multiplicities and all other factors. The complementary $\mathcal P$-part $n_0$ of $n$ is bounded by §2. Thus $n\equiv ( (n/n_0)/3 )\,n_0\bmod t$. In the inert Eisenstein case $p=5\bmod6$, this also excludes every bounded-ratio pair with $p+1\mid C|\epsilon r-1|$ for any fixed positive $C$. For example, this excludes $r=2p+1$ whenever both indices are prime and $p\equiv5\bmod6$: then $r\equiv5\bmod6$ and $r+1=2(p+1)$. More generally it excludes $r=a(p+1)-1$ for every fixed positive integer $a$. These statements do not assume infinitely many such prime pairs. The analogous example $r=p+2$ was already covered by the split-prime-index theorem and is not counted again.

By (2), the finite-two-torsion and origin alternatives in the rational-point reconstruction of §2 are impossible at all sufficiently large $p$. Hence $[u]\bar G$ is the reduction of a rational point $P_*$ from a fixed finite set, for every such $u$. Write $y_0=y(G)$ and $x(G)=3dA$ with $A=8,80,440,53360$ for the four $d$ in order. Formula (2) and the inverse fractional linear transformation for $V$ give exactly two choices for its ordinate,

$$
                 y(P_*)\equiv e_u y_0
                  \quad\text{or}\quad e_u c^2/y_0\pmod p .

$$
All the candidate points and all four possible rational ordinate values are fixed. After removing their finitely many false coincidences modulo $p$, this is an equality over $\mathbf Q$ with the chosen ordinate. If the second value were realized by any rational point of $M$, its abscissa would satisfy

$$
              \left(\frac{x(P_*)}{3d}\right)^3
                    =\frac{8-A^3}{1+A^3},

$$
because $y_0^2=(3d)^3(1+A^3)$ and $c^2=-81d^3$. The four values of $(1+A^3)/d$ are respectively $27,11907,1271403,932094313227$; their residues modulo the corresponding $d$ are respectively $8,39,11,130$, all nonzero. The numerator $8-A^3$ is $9\bmod d$. The valuation at $d$ of the displayed ratio is therefore $-1$, whereas the left side is a rational cube. Only $y(P_*)=e_u y_0$ is possible. The curve equation gives $x(P_*)^3=x(G)^3$, hence $x(P_*)=x(G)$ over $\mathbf Q$. This proves (4).

Finally $t\gg_d\sqrt{\log p}$: if the nonzero point $[t]G$ specializes to the origin at the good prime $p$, then $p\mid B_t$ and $2\log p\le h(x([t]G))=2t^2\widehat h(G)+O_d(1)$. Consequently the complementary factor in the main assertion is $\gg_{d,D}\sqrt{\log p}$ for every genuine pair in the bounded-ratio range.

## 4. Arbitrary indices with the same largest prime factor

Let $m$ be any positive integer with $P^+(m)=p$, and suppose
$B_m=Z^p>1$. Then no such pair exists for sufficiently large $p$.
Indeed the fixed-sequence conclusion in [R1336, §5](R1336-original-marked-level-six-and-prime-index-perfect-power-equivalence.md) gives $B_p>1$ for large $p$, and all its prime divisors are good odd primes of $M$. At every $q\mid B_p$, the reduction of $G$ has exact order $p$. The rational two-torsion point $(-3d,0)$ and Hasse's bound give $q>p$ once $p$ is large. Thus $q\nmid m$, since $p$ is the largest prime factor of $m$. In the formal group, multiplication by $m/p$ is a unit, and

$$
                 v_q(B_m)=v_q(B_p).

$$
Every prime exponent in $B_p$ is consequently divisible by $p$; hence $B_p$ is itself a nontrivial $p$-th power, contrary to the diagonal conclusion. In particular this treats all indices $m=p^a$, $a\ge1$, simultaneously.

This closes the full same-prime-index branch of the four fixed sequences, including the previously retained inert-$\ell$ reduction-order cases and every own-prime local digit in that branch. It does not bound all prime exponents in the four sequences: pairs with $r\ne p$ and unbounded $r/p$, and bounded-ratio pairs satisfying the new common-divisor and residue restrictions, remain. The reduction from arbitrary original curves to these four fixed sequences itself has fixed-data hypotheses; no absolute bound for all non-CM curves follows from this result alone.

## 5. The actual coefficient prime is supersingular on one of finitely many fixed non-CM fibres

For each fixed $d,D$ one can form a finite set $\mathcal E_{d,D}$ of non-CM elliptic curves over $\mathbf Q$. Every sufficiently large true pair $B_r=Z^p>1,\ r\le Dp$ has

$$
           a_p(E_*)=0\quad\text{for some }E_*\in\mathcal E_{d,D}.

$$
Thus the coefficient primes of all such pairs have upper natural density zero among the primes, even when the index is allowed to vary with $p$. At a given sufficiently large $p$ this is a finite test independent of the candidate index. This assertion supplies no finiteness theorem for the supersingular primes of a fixed non-CM curve.

Indeed, in §3 write $n=n_0u$ with $n_0$ supported in the fixed set $\mathcal P$ and $u$ prime to it. We proved $n_0\le B$ for a fixed bound and $[u]\bar G=[e_u]\bar G$, $e_u=(u/3)\in\{\pm1\}$. On the actual marked curve $C=X_A(6)$ the point giving $F_r$ is $Q=\eta([(\epsilon r-1)/6]G)$, where $f(Q)=G+\phi(Q)$ and $\phi\eta=[6]$. Put $b=\operatorname{sgn}(\epsilon r-1)e_u n_0$. Then $1\le |b|\le B$ and

$$
            Q\bmod p=\eta([b]G)\bmod p,\qquad
            f(\eta([b]G))=[1+6b]G.

$$
Take $\mathcal E_{d,D}$ to consist of the universal fibres at $\eta([b]G)$ for this fixed finite set of nonzero integers $b$, enlarging the set to every $1\le |b|\le B$ if desired. All these rational points are noncuspidal since $[1+6b]G\ne O$. Remove the finitely many primes of bad reduction of these curves or of the fixed charts and their maps at those centres. The fine six-mark and the common point on the reduced chart then give an actual common geometric fibre modulo $p$; equality of the reduced invariants would already imply equal reduction type. The genuine $F_r[p]\simeq A[p]$ at the inert $p$ forces supersingularity: it has niveau-two inertia, incompatible with good ordinary reduction. It follows that the indicated fixed fibre is supersingular at $p$.

For completeness, all the fixed comparison curves used here are non-CM. Write $j_b=(-4x([1+6b]G)/d)^3$; the identity $j_b-1728=-d(8y([1+6b]G)/d^2)^2$ gives its nonzero square class $[-d]$. Neither 0 nor 1728 arises, since their inverse images on $M$ are torsion. In the complete list of thirteen rational CM invariants all the positive values other than 1728 exceed 1728. Among the negative values, $-3375,-32768,-12288000$ have $j-1728$ of square classes $[-7],[-11],[-3]$ respectively, and the remaining four are the $j(A_{d'})$, with the distinct classes $[-d']$ for $d'=19,43,67,163$. Consequently $j_b$ could only be $j(A_d)$. Equality of the rational cubes, then of the abscissae, would give $[1+6b]G=\pm G$. This is impossible because $b\ne0$, $|1+6b|\ge5$, and $G$ has infinite order. See the [rational CM list in the proof of Proposition 3.9, p. 177](https://www.numdam.org/item/10.5802/aif.3520.pdf#page=16).

Finally choose an auxiliary prime $l$ large enough for every member of this fixed finite set to have full mod-$l$ image, by [Serre's open image theorem, Theorem 2 in §4.2](https://wstein.org/sage_summer/bsd_comp/Serre-properties_galoisiennes_des_points_dordre_fini_des_courbes_elliptiques.pdf#page=37). For one such curve, $a_p=0$ implies trace zero modulo $l$ at every good $p\ne l$. There are $l^3-l^2$ invertible trace-zero matrices: among the $l^3$ trace-zero matrices the singular ones are the zero matrix and the nonzero nilpotent orbit of size $l^2-1$. Chebotarev and the union bound give upper natural density at most $|\mathcal E_{d,D}|\,l/(l^2-1)$. Letting $l$ tend to infinity proves the assertion without an independence assumption on the fixed curves.

## 6. Quantitative rotation restrictions for variable index-to-exponent ratio

Keep the same four fixed sequences and let the large prime indices $r,p$ satisfy $B_r=Z^p>1$, now **without fixing an upper bound on $r/p$**. Set $X=1+(r/p)^2$, $n=|\epsilon r-1|/6$, $t=\operatorname{ord}(\bar G)$, and

$$
       L_p(r)=\frac{\#M(\mathbf F_p)}
                       {\gcd(\#M(\mathbf F_p),|\epsilon r-1|)} .

$$
There exists one fixed effective $C_d>0$ such that with $W=\exp(C_d X)$, every divisor $u\mid n$ having no prime factor $\le W$ satisfies

$$
             [u]\bar G=[(u/3)]\bar G,\qquad t\mid u-(u/3).                \tag{5}

$$
Here $(u/3)$ is the quadratic character modulo three and the empty product is allowed. Thus every prime of $\gcd(t,n)$ is $\le W$. More precisely, with constants depending only on $d$,

$$
  \log p>C'_d W^4\quad\Longrightarrow\quad
  n_{\le W}\le W,\qquad \gcd(t,n)\le W,\qquad
  L_p(r)\gg_d\sqrt{\log p}/W,                                           \tag{6}

$$
where $n_{\le W}$ is the full part of $n$ supported on primes at most $W$. In particular

$$
         1+(r/p)^2+\log\!\big(2+L_p(r)\big)\gg_d\log\log p.               \tag{7}

$$
When $p=5\bmod6$ the numerator in $L_p(r)$ is $p+1$. For example, if $p+1\mid C|\epsilon r-1|$ with fixed positive integer $C$, then $r\gg_{d,C}p\sqrt{\log\log p}$. The same order bound holds if $L_p(r)\le(\log p)^\beta$ for fixed $\beta<1/2$. Conversely $r=o(p\sqrt{\log\log p})$ requires $L_p(r)\ge(\log p)^{1/2-o(1)}$. These assertions concern the actual reconstructed pair even when $r/p$ tends slowly to infinity.

**Local budget.** Return to (2) in §1 of the [divisor-gap theorem](R2119-a-divisor-gap-for-the-four-original-mordell-indices-and-the-reduction-order-at-the-coefficient-prime.md), before inserting its parameter $D$. With its same fixed $\delta,j,l$, $l\asymp_d p^2$, $j\log(el/j)\ll_d p^2$, and $H=h(j(F_r))=6r^2\widehat h(G)+O_d(1)$. At every split prime with nonscalar CM Frobenius the cost $c_d l s\log q$ of one local agreement of thickness $s$ is therefore bounded by $C_d'(p^2+r^2)$. Its §§2–3 use actual six-marked identifications for both $P=[v]G$ and $P=[v]G+T_M$, $T_M=(-3d,0)$, at every $v\mid n$. The finitely many fixed exceptional charts cost only fixed $q$-adic losses. Consequently for either point,

$$
           |v_{\mathfrak q}(V(P))|\log q\le C_d''X                       \tag{8}

$$
at every split $q$ with nonscalar Frobenius modulo $p$. This is the point where the dependence on $r/p$ enters.

Choose $C_d$ large once. For a nonzero valuation in (8), $q$, every prime dividing $\#M(\mathbf F_q)$, and $q$ itself in the formal-multiplication test are bounded above by $W$, since $\#M(\mathbf F_q)\le(\sqrt q+1)^2$. Include in that same bound all split primes in the fixed supports of $V(G)$ and $V(G+T_M)$ and the prime factors of their group orders, as well as 2 and 3. If $u$ is supported on primes $>W$, multiplication by $u$ is invertible both on the residue group and on the formal group at each of these places. The proof of (3) now compares valuations of $V([u]P_0)$ with exactly $(u/3)\,v_{\mathfrak q}(V(P_0))$ for $P_0=G,G+T_M$. All other prime ideal pairs that occur are scalar modulo $p$. The class-number-one factorization gives, in both cases,

$$
                 V([u]P_0)\equiv\pm V(P_0)^{(u/3)}\pmod p .

$$
The two right sides range over a fixed finite set **independent even of $W$**. Since $u$ is odd, these are the two ordinates for $[u]\bar G$ and $[u]\bar G+T_M$. Apply the fixed rational two-coordinate inversion (9) of the divisor-gap theorem to these fixed candidates: in the singular algebraic case it would give a rational square $243d^3$, and all false congruences of the fixed candidates can occur at only finitely many $p$. The first congruence already excludes a two-torsion point or the origin. The same nonsquare-cube calculation of §3 above then gives (5). Applying it to each prime $s>W$ dividing $n$ shows $\gcd(t,n)$ has no such prime.

**Small factors.** For an arbitrary $v\mid n$, remove all scalar prime pairs from the principal norm-one element $V([v]G)$. What remains, up to a sign, is a product $\widetilde w$ of factors $(\pi_q/\bar\pi_q)^{b_q}$ as in (8). Its reduction equals that of $V([v]G)$. The absolute logarithmic height $h(\pi_q/\bar\pi_q)=\tfrac12\log q$: the two infinite absolute values are one and the only denominator ideal has norm $q$. Thus $h(\widetilde w)\ll_d X\exp(C_d''X)$. Enlarge the constant in $W$ once more. The inverse fractional linear map $Y=c(1+\widetilde w)/(1-\widetilde w)$, with the point at infinity included, gives $Y\in\mathbf P^1(\mathbf Q)$, $h(Y)\le W$, and $y([v]G)\equiv Y\bmod p$.

Suppose $W<v\le W^2$. The fixed ordinate height estimate
$h(y([v]G))=3v^2\widehat h(G)+O_d(1)$ bounds it above by $O_d(W^4)$ and below by more than $W$, by ensuring $W$ exceeds a fixed minimum. Two distinct rational projective coordinates reducing to the same point at $p$ have sum of heights at least $\log p-\log2$, by the determinant of primitive integral coordinates. If $\log p>C'_dW^4$ with the displayed constant sufficiently large, the two coordinates must coincide over $\mathbf Q$, contradicting their heights. If $n_{\le W}>W$, multiply its prime factors with repetition until first exceeding $W$; the resulting divisor lies in the forbidden interval. This proves the first two conclusions of (6). Finally $\log p\le t^2\widehat h(G)+O_d(1)$ and $t/\gcd(t,n)\le6L_p(r)$, as before, prove the third. If the size premise of (6) fails, $\log\log p\le 4C_dX+O_d(1)$; otherwise take logarithms in its last bound. This yields (7). For the fixed-$\beta$ assertion apply the two cases of (6) directly, using $(1/2-\beta)\log\log p\le C_dX+O_d(1)$ in its large-$p$ case.
