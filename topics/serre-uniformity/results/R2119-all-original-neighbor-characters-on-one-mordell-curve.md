# The quadratic characters of all the neighbor sums on one original Mordell curve

Let $E/\mathbf Q$ be non-CM and let $T$ be a finite set of distinct actual nonsplit-normalizer primes $p>37$ for $E$. Write $K_p$ for the Cartan quotient field, $\Delta$ for the discriminant of a rational Weierstrass equation, $J=j(E)$, and $t=|T|$. The fields $K_p$ need not be distinct. For each $p$ write $\epsilon_p=1$ or $-1$ according as $p=1$ or $-1\bmod 6$, and put
$$
  D_p=p^*\,d_{K_p}^{\,\mathbf1_{p=3\bmod4}}\pmod{\mathbf Q^{\times2}},
  \qquad p^*=(-1)^{(p-1)/2}p .
$$
Here $d_{K_p}$ denotes its quadratic class. The $D_p$ are the actual **real** characters of the [marked neighbor sums](R2119-a-rational-quadratic-mordell-twist-from-all-original-isogeny-neighbors.md). The character of a sum is determined before making any torsion test. Set
$$
   F_T=\mathbf Q(\sqrt{D_p}:p\in T),\qquad
   L=\mathbf Q(\sqrt[3]{\Delta})\subset\mathbf R,\qquad
   B:Y^2=X^3-1728\Delta .
$$
The real cube root is taken. Changes in the original rational equation and quadratic twisting multiply $\Delta$ by a sixth power, leaving $L$ unchanged and inducing the usual rational scaling of the Mordell curves.

1. The fields $\mathbf Q(\sqrt{D_p})$ are pairwise distinct. If $s$ is the dimension of the span of these characters over $\mathbf F_2$, then $s^2\ge t$. In fact, writing $t_1=\#\{p\in T:p=1\bmod4\}$ and $t_3=t-t_1$, one has
$$
                          s\ge t_1+\lceil\sqrt{t_3}\rceil.        \tag{1}
$$
2. The original rational point $R=(c_4,c_6)$ on $B$ has infinite order if $T$ is nonempty, whether or not $J$ is integral. The field $L$ is contained in the actual field of the four order-three subgroups of $E$. Over $L$ the two possible Mordell curves attached to $\epsilon_p$ are isomorphic.
3. For every $p\in T$ for which the actual neighbor sum $Y_p$ has infinite order, there is a nonzero point in $B(LF_T)\otimes\mathbf Q$ with character $D_p$ for $\operatorname{Gal}(LF_T/L)$. These points and $R$ are linearly independent. If $H=\operatorname{den}(J)>1$, all primes of $T$ below its largest have this property, and
$$
                             \operatorname{rank} B(LF_T)\ge t
                                  \qquad (t\ge1).                \tag{2}
$$
One can include the largest prime when even one pole order is a multiple of its square. For integral $J$ let $t'$ be the number of primes of $T$ above the absolute threshold of the [complex-disk theorem](R2119-the-complex-disk-total-height-and-actual-Cartan-depths-of-the-quadratic-neighbor-test.md). Then for $t\ge1$ one has
$$
                         \operatorname{rank} B(LF_T)
                                \ \ge\ 1+\max(0,t'-2).           \tag{3}
$$
In fact any $p$ above that threshold with at least three actual layers at primes $\ge p$, counted with multiplicity, contributes its own point. These lower bounds do not assume that particular quadratic twists have analytic rank zero or one.

## 1. Arithmetic of ramification at a second original prime

The local inputs already occur in [R15, (1.1) and §§3,6](../results/R15-ramification-splitting-and-cube-numerator.md), [R1318 §1](../results/R1318-original-all-primes-inertia-sign-and-two-division-discriminant.md), and the mutual-ramification step in [R2073 II §1](../results/R2073-cyclotomic-disjointness-of-small-and-large-towers-and-joint-large-prime-independence.md). They apply to containment in the actual normalizer. We recall their short proof here to track which row of the matrix belongs to which prime.

For distinct $p,r\in T$, suppose $p$ ramifies in $K_r$. Potentially multiplicative reduction at $p$ gives scalar inertia in the residual normalizer at $r$ since $r\nmid |N_r|$, so cannot give this ramification. In the potentially good case, the prime-to-$p$ good-fiber inertia acts faithfully on $E[r]$ since its order has only the prime divisors $2,3$ and $r>37$. An outer inertia element $i$ has determinant one and trace zero, hence $i^2=-I$ and it has order four. The good special fiber at $p>37$ must have $j=1728$ since only that fiber has an automorphism of order four in characteristic $p>3$. Its inertia is tame and cyclic of order four, since all its automorphisms are fourth roots of unity. At an original nonsplit prime $p$ the reduction is potentially supersingular (R15 §6, or the ordinary inertia obstruction there). For the fiber $j=1728$ this forces $p=3\bmod4$. One elementary check uses the coefficient of $X^{p-1}$ in $(X^3+aX)^{(p-1)/2}$: it is nonzero for $p=1\bmod4$ and $a\ne0$.

At $r$, arithmetic Frobenius $f$ for the place $p$ satisfies $\det f=p$ and $fif^{-1}=i^p=-i$. Thus $f$ and $fi$ have trace zero and determinant $p$; multiplication by $i$ exchanges the two normalizer cosets, so exactly one of them is in the nonsplit Cartan. A trace-zero semisimple element of determinant $p$ there cannot have two roots over $\mathbf F_r$, and its characteristic polynomial is $X^2+p$. Consequently $(-p/r)=-1$. Equivalently this is R15 (3.4) with the inertia and representation primes properly exchanged. If $r=3\bmod4$ this implies $(p/r)=1$. In particular $p,r=3\bmod4$ cannot both ramify in each other's Cartan quotient field: the opposite implication would give $(p/r)=(r/p)=1$ contrary to reciprocity. If $p=1\bmod4$ it cannot ramify in any $K_r$ for $r\ne p$ by the preceding supersingularity argument.

## 2. Rank of the ramification matrix

Let $A_{pr}=v_p(D_r)\bmod2$. The prime $p$ is unramified in its own $K_p$, so $A_{pp}=1$. A column indexed by a prime $r=1\bmod4$ is a coordinate column. A row indexed by such a prime is also a coordinate row by §1. In the remaining block $A_3$ of size $t_3$, no two opposite off-diagonal entries are simultaneously $1$. Thus $A_3\circ A_3^{\rm t}=I$, where $\circ$ is entrywise multiplication over $\mathbf F_2$. If $A_3$ has rank $a$, expand it and its transpose each as a sum of $a$ outer products of column and row vectors. Their entrywise product is a sum of $a^2$ outer products, giving $t_3\le a^2$. The valuations at the primes in $T$ define a linear map on squareclasses. Therefore the dimension $s$ is at least the rank of $A$ and (1) follows. Equality of two of the squareclasses would give equal columns. Their two diagonal entries would then force both opposite off-diagonal entries to be one. This proves pairwise distinction. The argument does not replace these facts by linear independence of all the squareclasses. R2073 concerns division-field disjointness over $\mathbf Q^{\rm ab}$; these particular real quadratic fields are inside that base.

## 3. Original rational direction at every attained prime

For a rational $b\ne0$, rational torsion on $B_b:Y^2=X^3+b$ is killed by six. At primes $q\ge5$ of good reduction with $q=2\bmod3$, the bijection $X\mapsto X^3$ on $\mathbf F_q$ shows $\#B_b(\mathbf F_q)=q+1$. For each prime $\ell>3$, choose such a $q\ne\ell$ with $q\not\equiv-1\bmod\ell$ by the prime-number theorem in arithmetic progressions (Dirichlet suffices). The prime-to-$q$ torsion injection excludes $\ell$. Choosing $q=5\bmod12$ bounds its two-primary exponent by $2$, and $q=5\bmod9$ bounds the three-primary exponent by $3$. All choices avoid the finitely many bad primes.

Apply this to $b=-1728\Delta$ and $R$. Order two forces $c_6=0$ and $J=1728$. The third-division polynomial has roots $X=0$ or $X^3=-4b$, giving $J=c_4^3/\Delta$ equal to $0$ or $6912$. If there is a point of order six, a rational point of order two implies $b=-t^3$. A rational point of order three with $X^3=-4b$ would then have $(X/t)^3=4$, impossible; hence it has $X=0$ and $b$ is square. Thus $b$ is a positive sixth power. Scaling to $Y^2=X^3+1$ gives the six points consisting of the identity, $(-1,0),(0,\pm1),(2,\pm3)$, as follows also from doubling the order-three points and adding $(-1,0)$. They exhaust the rational torsion since there is at most one rational two-torsion point and since rational full three-torsion would require $\mu_3\subset\mathbf Q$ by the Weil pairing. The order-six case gives $J=-13824$. Our curve is non-CM, excluding $0,1728$.

For $J=6912$ use the representative $y^2=x^3-x/4-1/24$ of discriminant $1/4$. Its two-division sign is trivial. The odd-ramification containment in R1318 §1 and the imaginary nature of $K_p$ leave only $\mathbf Q(i)$ and $\mathbf Q(\sqrt{-2})$. The curve has good reduction at $5,7$, with traces $-3,-1$, respectively. Five is inert in $\mathbf Q(\sqrt{-2})$, and seven is inert in $\mathbf Q(i)$, excluding both possibilities. For $J=-13824$ take $y^2=x^3-6x+6$, of discriminant $-1728$. The two-division sign field is $\mathbf Q(\sqrt{-3})$. By the odd-ramification containment of R1318 and the imaginary nature of $K_p$, the only possible fields are $\mathbf Q(\sqrt{-d})$ for $d=1,2,3,6$. Direct counting on the displayed equation gives the good traces $a_5=-2,\ a_7=-3,\ a_{13}=3$. The prime $5$ is inert in the fields $d=2,3$, the prime $7$ is inert for $d=1$ and $13$ is inert for $d=6$. At an inert good prime the mod-$p$ trace must be zero, contradicted in all cases. Quadratic twisting preserves this normalizer character and vanishing or nonvanishing of a trace in the projective representation. Thus using the displayed representatives suffices even when the original twist has bad reduction at a testing prime. This proves the claim about the original rational point for integral as well as nonintegral $J$.

## 4. A single target over the actual three-division field

In a rational short model $y^2=x^3+a x+b$, the $x$-coordinates of the four lines in $E[3]$ are the roots of
$$
       X^4+2aX^2+4bX-a^2/3.
$$
For a quartic $X^4+uX^2+vX+w$ the three pair partition sums $x_1x_2+x_3x_4$ and their permutations are the roots of $Y^3-uY^2-4wY+4uw-v^2$. Substitution $Y=Z+2a/3$ gives $Z^3+\Delta/27$ for our quartic, using $\Delta=-16(4a^3+27b^2)$. Thus $\sqrt[3]{\Delta}$ belongs to the field of all four actual lines, and one may choose the real root. A differential change replaces $\Delta$ by a rational twelfth power multiple, which preserves this cubic field.

Write $C_-=B_{-1728/\Delta}$. Scaling coordinates on $C_-$ by $(u^2,u^3)$ with $u=\sqrt[3]{\Delta}$ gives $B$ over $L$ since $u^6=\Delta^2$. If $[L:\mathbf Q]=3$, the multiquadratic $F_T$ and $L$ are linearly disjoint by coprime degrees and normality of $F_T/\mathbf Q$. Consequently $\operatorname{Gal}(LF_T/L)=\operatorname{Gal}(F_T/\mathbf Q)$ in both cubic and trivial cases. A nontorsion point of the actual $D_p$-twist of $B$ or $C_-$ obtained from the neighbor construction transfers over $\mathbf Q(\sqrt{D_p})$ to its anti-invariant vector, then to $B(LF_T)$ by the indicated $L$-scaling when necessary. Tensoring with $\mathbf Q$ leaves a nonzero vector. The distinct nontrivial characters of §2 and the trivial character of $R$ have disjoint rational eigenspaces. This proves the independence assertions.

For $H>1$, if $r>p$ are in $T$, at any $q\mid H$ the positive order $v_q(H)$ is a multiple of $pr$, and $q\ge 2r-1$. Thus $H^{1/p}\ge (2r-1)^r>(p+1)^{(p-1)/4}$. The marked-neighbor theorem gives the required nontorsion. If $p^2$ divides even one pole order, the same conclusion follows from $(2p-1)^p>(p+1)^{(p-1)/4}$. For integral inputs the complex-disk theorem and its R1838 comparison apply to three actual layers at primes at least $p$, with their quotient fields of total compositum degree at most eight. In particular all but the two largest of the $t'$ primes contribute. This proves (2) and (3). An upper bound for the rank on these varying fields and curves, uniform enough to contradict these inequalities, has not been obtained here.


## Root review and exact dependency boundary

The source is commit `2ba4f7183f0383d67f9354eedd82a3daec98e57d`, blob `f3f5986c3f9e37292d1ecc39e1a8eec73a2fcb95`. Root and height_recover independently read all 11,437 characters. Root also read the complete R1318 dependency. The one simplification in this formal version is the direct pair of good traces at $5,7$ for $J=6912$, so that only the odd-ramification statement of R1318 §1 is needed for its list of candidate quadratic fields.

Root independently enumerated the finite fields on both displayed rational models. For $J=6912$, the numbers of points at $5,7$ are both $9$, giving traces $-3,-1$. For $J=-13824$, the numbers at $5,7,13$ are $8,11,11$, giving traces $-2,-3,3$. Denominators of the first model are units at both testing primes. These are fixed proof certificates; no search over original exceptional primes is involved.

The second-original-prime inertia and reciprocity statements in §1 are already proved in R15/R2073 and are not counted as new results. Their new consumers are the actual character matrix, the correct dimension bound (1), and the independent actual points on one Mordell curve. The Hadamard-rank argument does not prove that all $D_p$ are linearly independent. The distinction between that dimension bound and pairwise distinctness is essential: the latter suffices for the different rational eigenspaces in §4.

The field $L$ need not be Galois over $\mathbf Q$. The action used in §4 is precisely that of the Galois extension $LF_T/L$, whose group is unchanged by the degree-three base extension. No assertion about an absolute rank bound over these varying fields is used or proved. The rank lower bounds and the height tests retain the original uniformity gap.
