# R2130 — The global pole of the ordinary logarithm and the poles from arbitrarily many fixed algebraic directions

**状态：已证明（本文明确陈述的中间结论）；主目标尚未完成。**

完整原稿见 [来源笔记](../notes/2026-12-11-the-global-pole-of-the-ordinary-logarithm-and-the-poles-from-arbitrarily-many-fixed-algebraic-directions.md)。以下保留全部证明正文。

# The global pole of the ordinary logarithm and the poles from arbitrarily many fixed algebraic directions

Work on the strong split ray of [the two-column Hecke series](../notes/2026-12-11-the-exact-two-column-hecke-series-and-many-unit-pieces-of-each-ordinary-carry.md), in the direction completion of $K=\mathbf Q(\sqrt{-3})$ at $(\pi)$, $p=\pi\bar\pi$, $u=\bar\pi$. Let $M=720$, $H_k=(\mathbf Z/p^k)^\times$, $l_p=\log_p/\log_p(1+p)$, $w$ be the integer old table, and $w_0$ its full diamond trace. Use its weight-two residue functional $L$ and constants $c,S_p$ at that prime. Retain the full slope condition and its actual logarithm:
$$
 C_{k,j}=\sum_{\substack{\pi\nmid ab\\b/a\equiv j\bmod\pi^k}}
               w_0(a,b)\,l_p(b/a)q^{N(a)+N(b)},\qquad
              C_k(r)=L(C_{k,r\bmod\pi^k}) .                          \tag{1}
$$
The last notation uses $r\in K^\times$ prime to $\pi$. We discard fixed exceptional primes for the finitely many directions chosen. These readings concern the physical ratio logarithm, with both coordinates units as in R2116 (4). They do not require a choice of an extension of the functional to nonzero simultaneous angles.

For each fixed $r$ the series
$$
                 F_{p,r}(X)=\sum_{k\ge1} C_k(r)X^{k-1}                 \tag{2}
$$
continues meromorphically to $|X|_p<p$. Its only possible poles are simple and are of the form $u\zeta$ with $\zeta$ a root of unity of order dividing an integer fixed by $r$, independent of $p$. In particular it is regular at $X=1$. By contrast, the series formed by summing (1) over **all** directions at each depth is
$$
              \frac{2(u-1)S_p}{u}\,\frac{\Lambda_p^*}{1-X}.             \tag{3}
$$
Its pole at one is present exactly when the whole usual primary of the fixed rank-two $E_{225}/\mathbf Q$ is finite. Deleting any finite prescribed collection of $K$-rational directions at every depth preserves the principal part at one.

For each $d\ge1$ one can choose $d$ fixed $r_i\in K^\times$ and a single positive-density congruence condition on the original ray such that at every sufficiently large prime in it the genuine readings along these directions have nonzero poles. More precisely, for one common fixed $P\ge1$,
$$
 (1-X/u^P)\sum_{n\ge0} C_{1+nP}(r_i)X^n\bigg|_{X=u^P}
              =\frac{12c}{u+1}w_i\,l_p(r_i) ,                         \tag{4}
$$
where each $w_i$ is a fixed nonzero integer. The suppressed remainder is analytic on $|X|_p<p^P$. Multiplying these pole coefficients by the common $\log_p(1+p)$ and removing their common algebraic factor gives quantities linearly independent over $\overline{\mathbf Q}$, even modulo the algebraic differential readings of [R2126](../notes/2026-12-11-horizontal-rigidity-of-algebraic-differential-readings-and-the-independent-logarithms-in-the-actual-ordinary-shell.md). This does not require a non-Wieferich assertion for any $r_i$.

## The actual coefficient and its error

Write $W_k(j)$ for the untraced weight of a generator of the primitive image ideal of the line $(1,j)$ of determinant $p^k$, and $W_0=0$. From R2116 (2),
$$
 C_k(r)=\frac{12c}{u^{k-1}(u+1)}\,l_p(r)
                  (W_k(r)-u^{-1}W_{k-1}(r))+O(p^{k-1}).              \tag{5}
$$
The constant in this notation means divisibility by $p^{k-1}$ for every $k$. In fact the ratio indicator and its product with $l_p(b/a)$ are integral approximable weight-two differentials in the zero simultaneous angle, as in R2116 §2 (the two log-coordinate Hasse terms cancel). On that support $l_p(b/a)-l_p(r)\in p^{k-1}\mathbf Z_p$. The integral expansion principle on clearing Hasse, or the integral row there at the required precision, preserves the congruence under $L$. This gives (5) from the exact unweighted reading. Summing (1) without approximation instead gives $L(K_{\log})$, independent of $k$. R2116 §3 proves $U K_{\log}=2(U-1)H_0$ by the two coordinate counts and exchange symmetry. The eigenvalue $u$ of $L$ and $L(H_0)=S_p\Lambda_p^*$ give (3), including its unit scale. Finiteness is the exact split equivalence of R2082.

## Periodicity on every fixed rational direction

Choose $h=D(a,b)$ in the quaternion order $\mathscr R$ with $r=b/a$ and $n=N(a)+N(b)$; write $D(z,0)=\operatorname{diag}(z,\bar z)$. For $p\nmid nN(a)N(b)M$ take $P$ divisible by the exponent of $(\mathcal O_K/Mn)^\times$. The matrix
$$
                     g=hD(\bar\pi^P,0)h^{-1}
$$
belongs to $\mathscr R$ and is the identity modulo $M$. Indeed $D(\bar\pi^P,0)-I$ has entries divisible by $Mn$, and $h^{-1}=h^*/n$ with integral adjugate. In the direction completion $h$ is invertible. The image lattice at depth $k$ is $h(\mathbf Z_p e_1+p^k\mathbf Z_p e_2)$, so $g$ maps it onto the indicated lattice at depth $k+P$. If $D_k$ generates the image ideal at depth $k$, the quaternion $gD_k$ is integral of norm $p^{k+P}$ and has the correct image lattice. The image-ideal description gives a generator (the local primitive condition and norm leave no other ideal factor). It has the same old residue as $D_k$. At $k=0$ use $D_0=I$, whose weight is zero by the axis rule. We get the exact integral periodicity
$$
                           W_{k+P}(r)=W_k(r)\quad(k\ge0).             \tag{6}
$$
The main part of (5) therefore has generating denominator $1-(X/u)^P$. Its error gives a convergent analytic series on $|X|_p<p$. As $u$ is an algebraic number of complex absolute value $\sqrt p$, $u$ is not a root of unity. This proves (2) and regularity at one. For any finite set of distinct directions the labels are distinct at all sufficiently deep levels, even for a fixed study prime; any overlaps at the initial levels affect only a polynomial. Subtracting the corresponding series proves the assertion about the genuine complement.

There is an opposite congruence condition worth recording. For any finite list of directions as above, impose $\pi\equiv1\bmod M\prod_i n_i$. The same construction then uses $P=1$ in each case and all their $W_k$ vanish. This illustrates the role of the specific nontrivial residue conditions in (4).

## Fixed, independent directions with nonzero old weights

There is a norm-one residue $A$ modulo $M$ with $w(A)\ne0$ by [the first physical coefficient](../notes/2026-12-11-the-first-ordinary-logarithmic-coefficient-and-nonvanishing-after-every-finite-difference.md). Make the following choices successively $d$ times. Choose a fresh split rational prime $v\nmid30$ not dividing the norms of the earlier direction numerators or denominators. On a large split auxiliary prime shell of norm $\ell\equiv1\bmod Mv^2$ choose $h_0=D(a_0,b_0)$ with old residue $A$, with $a_0\equiv1,\ b_0\equiv v\bmod v^2\mathcal O_K$. Independently choose $h_1$ of the same norm $\ell$, congruent to the identity modulo $M$. Require $h_0,h_1$ to have both coordinates nonzero and take $\ell$ distinct from all previous supports and the fixed ray modulus.

Here is why these integral representatives exist. At a fixed modulus each norm-one residue occurs $\gg \ell$ times in this shell for all sufficiently large primes of the congruence. As in R2116 §3 the difference of the rank-four theta series of two such cosets is cuspidal: a local norm-one left multiplication taking one residue to the other lifts at the old primes as there. At the extra split $v$ lift the determinant-one change of matrix to $\mathrm{SL}_2(\mathbf Z_v)$. These integral isometries on the discriminant groups commute with the Fourier and norm-phase transformations and fix zero, giving equal constants at every cusp. The fixed-level weight-two cusp coefficient at $\ell$ is $O(\sqrt\ell)$ by the Ramanujan bound. The total representation number is $12(\ell+1)$ by the right image ideals. All these representatives have norm residue one, proving the individual lower bound by averaging over the fixed finite set. The prescribed extra residue has norm one modulo $v^2$. Axial representatives number $O(1)$ since an Eisenstein integer of prime norm has at most twelve choices; both coordinates can be taken nonzero. In the chosen local matrix representation $\mathscr R/\ell\simeq M_2(\mathbf F_\ell)$ the kernels of $h_0,h_1$ are then both lines of finite nonzero slope: each nonzero coordinate has norm strictly less than $\ell$ so all four matrix entries are nonzero modulo the selected place. Set $r=b_0/a_0$.

At this split auxiliary impose on $\pi\bmod\ell\mathcal O_K$ that
$$
                       D(\bar\pi,0)\ker h_1=\ker h_0
                               \quad\text{in }\mathbf F_\ell^2.       \tag{7}
$$
The two unit coordinates defining this residue implement any ratio in $\mathbf F_\ell^\times$, so a choice exists. At the different $\ell_i$ impose these conditions independently together with the strong old ray. Choosing fixed unit pairs by the Chinese remainder theorem gives a positive-density class of degree-one prime generators by the ray class prime theorem; passage to rational primes still gives positive density. In the original formulation the congruence on the old generator includes the auxiliary fixed level needed for R2116, all coprime to the added $\ell_i$. If additionally imposing complete splitting in a fixed Galois field compatible with the old ray, choose the new primes away from its ramification. Its intersection with the enlarged abelian ray field over $K$ is unramified at the new primes, hence lies in the old ray field, so the same choice is possible.

For each such $p$ the quaternion
$$
                        D'=\frac{h_0D(\bar\pi,0)h_1^*}{\ell}
$$
is integral of norm $p$. Indeed the image of $h_1^*$ modulo $\ell$ is $\ker h_1$, so (7) makes the numerator zero in the full matrix algebra modulo $\ell$. At $(\pi)$ the right factor is invertible, and the image is $h_0 e_1$, hence has slope $r$. Its residue modulo $M$ is $A$ because $\pi,\ell,h_1$ are all normalized there. We have proved $W_1(r)=w(A)$ for **every** such prime. The different $r_i$ have a triangular valuation matrix at the freshly chosen $v_i$: the new direction has valuation one at a prime over $v_i$ and no earlier direction has nonzero valuation there. They are therefore multiplicatively independent modulo roots of unity.

Choose one common $P$ in (6). At $k=1+nP$, (6) gives $W_k=w(A)$ and $W_{k-1}=0$. The remainder in (5) is then $O(p^{nP})$. The geometric series for the main term proves (4) with $w_i=w(A)$; independence follows from R2126 after multiplication by the common $L_p$. In particular for each direction its full series (2) must have at least one pole: taking a subsequence of a series analytic on $|X|_p<p$ would preserve the corresponding larger convergence radius, contrary to (4). The actual first moment in any prescribed nonzero $b$-residue in R2116 has the matching paired description at any precision $p^h$ if $k\ge h+1$: the same zero-angle projection and exchange of $a,b$ give $C_k(r)/(p-1)$ for the sum of the two inverse pieces modulo $p^h$. Thus the fixed nonvanishing directions can also be used with the raw physical logarithm there.

## The infinite family and the contribution from newly appearing directions

There is an exact way for the missing pole to arise from a varying family of rational directions. For $r=b/a\in K^\times$ choose relatively prime Eisenstein integers $a,b$ and put
$$
           H(r)=N(a)+N(b),\qquad w(r)=w(a,b).
$$
The Euclidean property gives such a pair, unique up to a common sixth root of unity; right-unit invariance preserves $w$. This defines an integer height independently of the study prime. Put
$$
 \mathcal B_{p,k}=\{r:H(r)=p^k,\ p\nmid N(a)N(b)\},\qquad
 A_{p,k}=\frac12\sum_{r\in\mathcal B_{p,k}}w(r)l_p(r),\quad A_{p,0}=0 .
$$
These sets are disjoint across every pair of distinct prime powers. Only two consecutive new sets are needed to recover the original scalar:
$$
 \boxed{\quad
   u^{-k}(A_{p,k}+A_{p,k-1})
             \equiv(1-u^{-1})\Lambda_p^*\pmod {p^{k-2}}
                   \quad (k\ge2).\quad}                               \tag{8}
$$
In particular the series $\sum_{k\ge1}(A_{p,k}+A_{p,k-1})u^{-k}X^{k-1}$ minus $(1-u^{-1})\Lambda_p^*/(1-X)$ is analytic on $|X|_p<p$. Its single possible pole is precisely the native pole, although each individual rational direction in (2) is regular there.

To see explicitly how the sets enter the actual tree, use the twelve right-unit generators of each unit-slope vertex at depth $s$. If both columns are primitive at $\pi$ then all four entries are units (the slope is nonzero and finite). The rational direction of the first column is $r$, and the other one is $-1/\bar r$; right units give exactly these two directions. The pair $(a,b)$ is coprime since any common prime norm must divide $p^s$. Both directions lie in $\mathcal B_{p,s}$. They have the same reduction through depth $s$ and separate at the next one since
$$
                   r-(-1/\bar r)=p^s/(a\bar b).
$$
Thereafter each has a unique extension along its own rational direction. For the first one right multiplication by $D(\bar\pi^j,0)$ realizes that extension to depth $s+j$ with the same old weight and with only its first column primitive. For the other first swap columns. Conversely when just one column is primitive, take it first by a right unit. Both entries $a,b$ then have a common $\bar\pi$ factor. Remove all such common factors. At the remaining norm $p^{s'}$, both entries are units at both primes: they were units at $\pi$, and divisibility of just one by $\bar\pi$ is impossible in their norm sum when $s'>0$. The case $s'=0$ cannot give a finite nonzero unit slope since a norm-one generator is axial. This recovers the unique earlier member of $\mathcal B_{p,s'}$. Thus the new directions in the formula are exactly the pairs born at the indicated depth, with no repeated earlier direction. For instance if $b_k$ counts vertices giving a new pair, the unit-slope vertex count gives $b_k+2\sum_{s<k}b_s=(p-1)p^{k-1}$, with $b_1=p-1$.

For the scalar there is a direct exact identity with the global norm-one product $Q_n$ of [the two multiplicative differences](../notes/2026-12-11-two-multiplicative-differences-of-one-global-sequence-at-every-index-and-the-complete-ordinary-symbol.md):
$$
                   l_p(Q_{p^k})=6\sum_{s=1}^k (k-s+1)^2 A_{p,s}.
                                                                    \tag{9}
$$
Indeed $Q_n^2$ is the product of $(b/a)^{w(a,b)}$ at the full shell off the axes. For $N(a)+N(b)=p^k$, both positive norms are strictly less than $p^k$ and their $p$-adic valuations agree, say $i<k$. After removing $\pi,\bar\pi$ factors in both coordinates one obtains a coprime pair in the set at $s=k-i$. For each such pair there are $(i+1)^2$ ways of assigning the factors, independently allowing $j$ copies of $\pi$ in the first coordinate and $l$ in the second, $0\le j,l\le i$. The weight is unchanged since $\pi,\bar\pi\equiv1\bmod M$. The extra ratio factor $(\pi/\bar\pi)^{l-j}$ cancels in the product over these choices, before taking any logarithm. Finally the unit multiples give six copies per rational direction. This proves (9) without taking a logarithm of a nonunit coordinate.

Write $D_k=l_p(Q_{p^k})$ and $D_0=0$. The second difference of the square weights in (9) equals two in the interior and one at their first index. Hence, with $D_{-1}=0$,
$$
           (D_k-2D_{k-1}+D_{k-2})/6
                        =A_{p,k}+2\sum_{s<k}A_{p,s}.
$$
At every $k\ge2$ the left side is $u^k\Lambda_p^*\bmod p^{k-1}$ by (1) of the two differences at $m=1$ and (1) of [the repeated shell](../notes/2026-12-11-the-repeated-prime-shell-at-its-own-study-prime-and-the-integral-ordinary-point-quotient.md); all fixed factors divided here are units. At $k=1$ the precision zero statement is integral. Subtract at $k$ and $k-1$ to obtain (8). The constants $1-u^{-1}$ and $u$ are units on the ray.

For fixed $p$ the possible poles from **all** the individual rational directions are uniformly separated from $1$. Indeed $v_p(1-u\zeta)\le v_p(u^{p-1}-1)<\infty$ for every root of unity $\zeta$. If its prime-to-$p$ part does not cancel the Teichmüller part of $u$ the valuation is zero. After cancellation a nontrivial $p$-power root contributes valuation at most $1/(p-1)$, whereas $\langle u\rangle-1$ has valuation at least one. With trivial wild part the upper bound is attained. Formula (8) thus identifies the contribution at one from the growth of the sets of directions of exactly specified heights. It remains to prove for infinitely many different $p$ that the two new sums at some $k$ do not have the enhanced divisibility $p^{k-2}$.

## The exact measure on all cylinders from three new heights

Let $\mathsf B_s=\tfrac12\sum_{r\in\mathcal B_{p,s}}w(r)\delta_r$ be the algebraic atomic measure on $\mathbf Z_p^\times$, and put $\mathsf B_0=0$ and $\mathsf T_s=\mathsf B_s+2\sum_{t<s}\mathsf B_t$. Write $v=p/u$. If $J= j\bmod p^m$ is any unit cylinder with $m\ge 1$ and $k\ge m+2$, then
$$
 L(K^0_{m,j})=
 \frac{12c\,u^{2-k}}{(u+1)(u-1)}
 \big(\mathsf B_k+(1-v)\mathsf B_{k-1}-v\mathsf B_{k-2}\big)(J).
                                                                        \tag{10}
$$
The equality takes place in characteristic zero. In particular one set of weights on just these three disjoint finite sets gives the exact ordinary integral of every test function constant modulo $p^{k-2}$, simultaneously. These atomic measures also converge against every continuous test function on $\mathbf Z_p^\times$.

In fact the pushforward of $\mathsf T_s$ to depth $s$ has mass exactly $W_s$ at each vertex. At a new vertex its two directions contribute $w/2$ each. At an older vertex its unique earlier direction contributes $w$, as shown above. At a cylinder of depth $m\le s$ one can thus sum over all of its depth-$s$ vertices and apply the projection recurrence of R2116:
$$
 \mathsf T_s(J)=a_{p^{s-m}}(B)W_m(j)-a_{p^{s-m-1}}(B)W_{m-1}(j),
$$
with the negative index interpreted as zero and the earlier weight read at the reduction of $j$. The two roots are $u,v$, so for $s\ge m+1$ this gives
$$
 \mathsf T_s(J)-v\mathsf T_{s-1}(J)
       =u^{s-m}\big(W_m(j)-u^{-1}W_{m-1}(j)\big).
$$
Take its difference at $s=k$ and $s=k-1$. Since $\mathsf T_s-\mathsf T_{s-1}=\mathsf B_s+\mathsf B_{s-1}$, the difference eliminates all earlier atoms. Multiplication by the displayed factor gives (10) using R2116 (2). The atomic measures on the right have bounded $p$-adic norms uniformly in $k$ at the fixed study prime, since their weights are integral up to the same fixed factor and every denominator in $u$ is a unit on the ray. Density of the locally constant functions proves convergence against continuous tests. In particular (10) recovers the physical logarithmic moment by such tests and retains simultaneously the local logarithmic readings along all the rational directions of (2).
