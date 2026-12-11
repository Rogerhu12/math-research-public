# R1847 — The complete prime coefficient at one explicit quaternary lattice and one vector

**状态：已证明（本文明确陈述的中间结论）；主目标尚未完成。**

完整原稿见 [来源笔记](../notes/2026-12-11-the-complete-prime-coefficient-at-one-explicit-quaternary-lattice-and-one-vector.md)。以下保留全部证明正文。

# The complete prime coefficient at one explicit quaternary lattice and one vector

Use $E:y^2=x^3+225$ and put
$$
 N=24300,\qquad D=4N,\qquad a=7D .
$$
Take sufficiently large distinct primes
$$
 p\equiv q\equiv-1\bmod120,\qquad
 p\equiv q\equiv1\bmod7,\qquad q\equiv-1\bmod p.                    \tag{1}
$$
These choices exist by Dirichlet, with $p$ chosen first. Both primes are inert in the elliptic CM field and $(a/p)=(a/q)=-1$ since the square class of $a$ is $21$. Choose the same type, marking character and auxiliary logarithm as in [the complete neighbor transfer](../notes/2026-12-11-one-fixed-lattice-map-for-the-full-neighbor-trace-and-its-exact-overlap-at-every-index.md), changing $a$ as above. Use $G_j$ of (5) there.

Here is the fixed lattice and the only vector needed for the transferred coefficient:
$$
 \begin{split}
 L(X,Y,Z)&=X^2+Y^2+YZ+2Z^2,\\
 M_*&=\langle1\rangle\perp D L,\qquad b=(1,0,0,0).
 \end{split}
$$
The convention $\langle1\rangle$ means the form $t^2$. Use as old functional the first coordinate modulo $60$. For each $v\in\mathbf F_q^3$ with $D L(v)=-1$ let $P_v$ be the line of $(1,v)$, $M_v$ the $q$-neighbor at that line and $P_v^*$ the reverse direction. Use the covector $\mathcal A$ in (4) of the transfer, with the old functional transported unchanged. We prove
$$
 \boxed{\displaystyle
            G_q=\frac{q\eta(q)}8
                \sum_{\substack{v\in\mathbf F_q^3\\D L(v)=-1}}
                         \mathcal A_{M_v}(P_v^*)(b) .}             \tag{2}
$$
All $q(q-1)$ directions on the indicated affine quadric enter. Each summand uses a neighbor at the fixed lattice, with $b$ evaluated in the unchanged $p$-adic completion. There is no sum over other test vectors of the same norm or other lattice classes on the receiving side. Nonzero (2) implies $\Sha(E/\mathbf Q)[p^\infty]=0$ by the actual orbit implication of the transfer.

## 1. Prime vectors and the old functional

Retain (1) of the [prime shell construction](../notes/2026-12-11-all-supersingular-markings-and-their-hecke-graph-as-prime-shells-of-one-fixed-quaternary-genus.md). The lattice determinant is $64N^2a$ as there. The finite genus is fixed on (1), with local form at the old primes and $7$ given by
$$
                       pQ_M=-u^2-Dvw+a n^2 .
$$
At all other odd primes use the unimodular classification, including $p$. The exact shell at every $M$ now has just the conditions
$$
                   Q_M(e)=ap,\qquad B(e,M)\subset 2a\mathbf Z .     \tag{3}
$$
We check its local sufficiency, since $a$ now shares large prime powers with the level.

At $t\mid D$ the diagonal coordinate $u$ of $e$ is divisible by $D$ locally. At odd such $t$, the norms of $e\pm e_x$ add to $4ap$ of valuation $v_t(D)$. Both norms are divisible by $D$ and at least one has exactly this valuation. The polar functional is divisible by $D$ so integral reflection and if necessary negation work. The same argument at $7$ uses divisibility by $7$ and $v_7(a)=1$. At $p$ use the unimodular plane argument of the prime shell calculation and at the remaining primes the unit reflection there.

At $2$, (3) gives $D\mid u$ and $v,w$ even. Dividing the norm equation by $D$ shows $n$ odd. Remove $u$ by the integral rotation
$$
          (u,n)\longmapsto (1-a s^2)^{-1/2}(u-a s n,n-su),
                      \qquad s=u/(a n)\in\mathbf Z_2 .
$$
The square root exists since $16\mid a$. With $n$ now denoting the new odd coordinate we have $7n^2-vw=7p^2$. Hence $8\mid vw$, so after interchange we have $4\mid v$. Use the isometry
$$
          (v,w,n)\longmapsto(v,w+14h n+7h^2v,n+h v).
$$
Choose $h$ so the second entry vanishes by solving $w/2+7h n+7h^2 v/2=0$. This is linear modulo two with odd derivative. The last coordinate is now $\pm p$ and the analogous isometry with $v,w$ exchanged kills the remaining even entry. This proves the local identification with $e_x$. In particular every vector is primitive, and the entire decorated inverse and multiplicity in the prime shell calculation apply.

The old scalar satisfies $pQ_M(z)\equiv-\nu_M(z)^2\bmod120$ since $120\mid D$. The same proof as in Section 1 of the transfer makes the choices unique up to the independent endpoint signs, fixed across the genus by choosing one functional per lattice. This verifies all local inputs for the transfer formula with this $a$.

## 2. Exactly one class can contribute at index one

If $M$ represents one by $b'$, the polar pairing on $M$ is even, hence $M=\mathbf Zb'\perp K$. We show $Q_K$ is divisible by $D$. In local coordinates at each $t\mid D$, the diagonal coordinate $u'$ of $b'$ is a unit by its norm. For $z\perp b'$ one has $2u'u(z)\equiv0\bmod D$. Hence $D\mid u(z)^2$ also at $2$ since $v_2(D)=4$. The local formula gives the claim. Thus $K/D$, meaning the lattice with its form divided by $D$, is positive integral ternary of Gram determinant
$$
                        \frac{64N^2a}{2D^3}=14 .
$$

There is just one such ternary isometry class. Here are details of the small determinant argument. By the ternary Hermite bound $\gamma_3=2^{1/3}$ a shortest vector has even Gram length at most $28^{1/3}<4$, so length two. Call it $r$. If its polar divisor is two, it splits off and the complementary positive even binary lattice has determinant seven. Reduction gives the unique binary form $Y^2+YZ+2Z^2$. Otherwise the divisor is one, the orthogonal binary complement has determinant $28$ and the ternary lattice is an index-two extension of its sum with $\mathbf Zr$. Binary reduction gives only $Y^2+7Z^2$ and $2Y^2+2YZ+4Z^2$. Indeed in a reduced form $A Y^2+B YZ+C Z^2$, $|B|\le A\le C$ and $3A^2\le28$, so testing $A=1,2,3$ gives the list. The gluing class must be $r/2$ plus half a binary vector of norm $3\bmod4$, by integrality. The second form has only even norms. In the first one only the class of the second basis vector works. The first basis vector splits off with norm one and the remaining binary determinant is seven again. This proves uniqueness.

The lattice $M_*$ is indeed in the genus. At $t\mid D$, $-p$ is a unit square and the required ternary form after division by $D$ is equivalent to a hyperbolic plane plus $\langle-7\rangle$. At the odd primes use unimodularity and determinant for $L$. At $2$ the binary part of $L$ is an integral hyperbolic plane since its discriminant $-7$ is a unit square and its polar determinant is odd. The remaining coefficient $1$ is also equivalent to $-7$. At $7$ diagonalize $L$ as $\langle1,1,7/4\rangle$. Since $p$ is a unit square there, the two valuation-one lines of $M_*$ and the model (one in each lattice) agree. Their unimodular complements agree by determinant. The other local checks follow by unimodularity and the real signature.

Finally $M_*$ has just $\pm b$ of norm one. Its isometry group has order $16$. Indeed $L$ has exactly two pairs of vectors of norm one, the $X$ and $Y$ axes, distinguished by polar divisors two and one. The $X$-axis splits off. The binary factor has four isometries, with either sign on its unique shortest line and either sign on the perpendicular, all realized by the sign and $Y\mapsto-Y-Z$. This gives eight for $L$ and sixteen for $M_*$.

## 3. Transfer and deletion of the perpendicular directions

Apply (1) of the transfer at $u=1$. The lower-index term is absent. In the fixed map $\mathcal T$ only $M_*$ contributes by Section 2. The two signs of $b$ give the same product of the odd character and the linear evaluation, giving the factor $1/8$. The first coordinate gives the normalized marking since $-p\equiv1\bmod120$.

On reversing the edges, the directions perpendicular to $b$ are exactly the edges where $b$ belongs to both neighboring lattices. Their entire contribution is zero by the anisotropic circle overlap of Section 4 of the transfer, which uses the two horizontal permutations at split shells and no Selmer assumption. Here this cancellation is already on the single receiving lattice and even for the positive representative $b$ since the negative gives identical contributions. All remaining lines have a unique representative $(1,v)$ with $D L(v)=-1$. The nonsplit quaternary quadric has $q^2+1$ points and its perpendicular conic $q+1$, proving (2) and the count.

The formula tests a full coefficient, with no freedom to change the direction weights in its sum. Nonvanishing of that complete sum for infinitely many different $p$ is still needed.
