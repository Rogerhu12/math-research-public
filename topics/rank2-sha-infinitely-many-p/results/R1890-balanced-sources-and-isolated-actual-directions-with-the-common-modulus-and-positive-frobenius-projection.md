# R1890 — Balanced sources and isolated actual directions with the common modulus and positive Frobenius projection

**状态：已证明（本文明确陈述的中间结论）；主目标尚未完成。**

完整原稿见 [来源笔记](../notes/2026-12-11-balanced-sources-and-isolated-actual-directions-with-the-common-modulus-and-positive-frobenius-projection.md)。以下保留全部证明正文。

# Balanced sources and isolated actual directions with the common modulus and positive Frobenius projection

Use [the common squarefree modulus and rational Frobenius projection](../notes/2026-12-11-the-common-squarefree-modulus-on-a-fixed-genus-and-the-rational-frobenius-projection.md). Thus $n$ is squarefree with its prime factors outside the fixed small exceptions, and
$$
       w=d_w n-1,\qquad q=d_q n-1
$$
are distinct primes, both $-1\bmod120$ and $1\bmod7$. The multipliers range over a fixed finite set. We take them sufficiently large in terms only of the fixed curve, marking and lattice constants, and then let $n$ be sufficiently large. In the prime-pair construction one can enlarge all the multipliers by a common fixed factor congruent to one modulo seven. The lower bounds for the multipliers below do not depend on the ratios between them.

Write $Y$ for the fixed multiple of the marked modular parametrization clearing cuspidal images, and $\pi_w$ for Frobenius over $\mathbf F_w$. At the supersingular marked vertices put
$$
                       f(y)=[d_w](Y(y)+\pi_w Y(y)).
$$
We use the indicated **plus** sign throughout. The values are in $E(\mathbf F_w)[n]$. All weights at an auxiliary line $U$ on a source $x$ are the actual $f(y_U)$, with $y_U$ the marked quotient. For a prime $p\mid n$ take the projection to $E(\mathbf F_w)[p]$, using multiplication by $n/p$ and a nonzero linear coordinate there. The latter group has order $p$ since $w+1=d_wn$ and $p$ is odd, as also follows from the two distinct Frobenius eigenvalues on $E[p]$.

We establish the following.

* For $\gg w$ marked sources $x$ the three successive minima of the trace-zero lattice $(L_0(x),Q_0)$ in the length $\sqrt{Q_0}$ are all comparable with $w^{1/3}$, with constants independent of the multipliers. At each such source **some** $p\mid n$ has a nonconstant projected list $(f(y_U))_U$.
* At each such $x$, for a prime $p$ chosen as above, there are $\gg d_q q$ nonreal directions giving a nonzero logarithmic sum of that list and admitting the single-pair construction below. The unary parameter $a$ can be chosen after the direction. On the constructed row $u$, the only vectors at that direction of the resulting source lattice are one pair of signs. The linear unary weight $m=B(e,b)/(2a)$ on them is $\pm1$. Here $B$ is the polar form, and $m$ distinguishes the lattice coordinate from the common modulus $n$.
* All other contributing classes can be kept in this same directional observation. With a proportion $1-o(1)$ of independent proper residual identifications of the other classes, no vector from them has this direction on the selected row. These identifications can be realized by rational isometries. Every isometric copy and both Frobenius orientations within a class are combined **before** making these identifications.

These assertions concern a single actual direction of the original norm sum. No extra Hecke continuation is used. We give the quantitative estimates to account for both primes growing together.

## 1. Many sources see a nonconstant positive projection

The number of marked supersingular vertices in characteristic $w$ is $\asymp_N w$ by the supersingular mass formula, with $N=24300$ fixed. We first use a subset of vertices defined over $\mathbf F_w$. Deuring's trace-zero class number formula and the imaginary quadratic class number lower bound give $\gg_\epsilon w^{1/2-\epsilon}$ distinct supersingular $j$-invariants over $\mathbf F_w$. Indeed $-w$ is a fundamental discriminant and the trace-zero formula includes its class number, with bounded weights and boundedly many twists at each $j$. Each gives at least one rational cyclic marking of order $N$. Frobenius satisfies $\pi_w^2=-w$ on the Tate modules and $-w$ is a square in $\mathbf Q_t$ at $t=2,3,5$. The intersection of a rational eigenline with the Tate lattice is saturated of rank one, giving a stable cyclic subgroup to the required power of $t$. This argument also works at two without distinct residual eigenvalues.

On these rational vertices $f=[2d_w]Y$. Fibers there have size at most $4d_w^2\deg Y$ for all sufficiently large $w$. Split the rational vertices into two sets $A_1,A_2$ with disjoint $f$-values and both cardinalities $\gg_{\epsilon,d_w} w^{1/2-\epsilon}$, by grouping equal values. This step does not assert bounded fibers of the positive projection on all quadratic-field vertices.

Consider the marked supersingular $q$-graph, with one edge for each individual line. The adjacency has degree $q+1$, and its operator norm on the complement of constants in the automorphism-mass inner product is at most $2\sqrt q$. This is the Brandt module description for the Eichler order of level $N$ in the algebra ramified at $w,\infty$ and the weight-two Ramanujan bound, as used in the prime-shell calculations. In particular the only one-dimensional character component is constant since the local norm groups of the order units are all full unit groups and the rational base has trivial ideal class group. The vertex masses are uniformly comparable with one. If a set $A$ is missed by the neighbors of $h$ sources, apply the bound to its indicator minus its mean. On those sources the absolute value after adjacency is $(q+1)$ times the mean. Thus
$$
                         h\ll_N \frac{w^2}{q|A|}.
$$
For $A_1,A_2$ together, only $o(w)$ sources miss either set since $q\asymp w$. Hence at all other sources the list of $n$-torsion values is nonconstant. Because $n$ is squarefree, at each such source some prime projection is nonconstant. No prime divisor of $n$ is distinguished in advance.

## 2. The shape of the ternary lattice

The polar determinant of $(L_0(x),Q_0)$ is $32N^2 w^2$ in [the integral extension](../notes/2026-12-11-a-weight-three-test-on-one-fixed-level-with-all-moving-primes-removed.md), with $w$ now the supersingular residue prime. For a sufficiently small fixed $c>0$ we can discard all sources with first minimum below $c w^{1/3}$ and still retain $\gg_N w$ sources of Section 1.

Indeed such a source admits a nonzero integral trace-zero element of norm at most $T=c^2 w^{2/3}$. The number of sources with this property is $O_N(T^{3/2})$. To see it, forget the bounded marking and use the optimal order of each element in the full endomorphism ring. Its discriminant has absolute value at most $4T$, prime to $w$ for large $w$. By the ordinary Deuring lifting and reduction correspondence for optimal embeddings at an inert prime, the number of underlying supersingular curves for each order of discriminant $D$ is at most a constant times $h(D)$. The same estimate follows by lifting the embedding to a CM elliptic curve of that order, with the two residue orientations. There are $O(T^{3/2})$ reduced positive binary forms of discriminant of absolute value at most $4T$, including nonfundamental discriminants. In fact the first coefficient $A$ is $O(\sqrt T)$, the middle coefficient has absolute value at most $A$, and the last is $O(T/A)$. Summation proves the bound. Choose $c$ small against the fixed lower mass bound. Minkowski's second theorem and the determinant then bound the third minimum above by a fixed multiple of $w^{1/3}$ at every retained source. In particular these lattices have bases of lengths $O_N(w^{1/3})$, using the bounded-rank successive-minima basis bound.

## 3. A logarithmic sum at many directions

Fix a retained $x$ and a prime projection from Section 1. Let $d(U)\in\mathbf F_p$ be the resulting list. Its sum vanishes by $T_q Y=a_q(E)Y=0$ on points, with the cuspidal constants cleared. The isogenies of degree $q$ commute with the reduction and the sum commutes with $\pi_w$. Let $\ell$ be a nonzero additive logarithm on $\mathbf F_{q^2}^{\times}/\mathbf F_q^{\times}$ with values in $\mathbf F_p$. For a nonreal point $P\in\mathbf P^1(\mathbf F_{q^2})$ the actual logarithmic sum, up to the common choice of sign, is
$$
               H_x(P)=\sum_{U\in\mathbf P^1(\mathbf F_q)}
                                  d(U)\ell(\det(X_P,X_U)),
$$
with rational representatives at $U$. This is the chart formula of [the logarithmic potential](../notes/2026-12-11-the-logarithmic-potential-on-the-quaternary-cone-and-its-tangent-correction.md).

The most frequent value of $d$ occurs at least $(q+1)/p\ge d_q$ times. Subtract it from every coefficient. This preserves both the sum-zero property and $H_x$ since the determinant classes as $U$ varies run once through the multiplicative quotient. Send a zero coefficient to infinity by a rational coordinate change. With integer representatives $0\le m_U<p$ of the new coefficients and $\chi(z)=\exp(2\pi i\ell(z)/p)$, the polynomial $\prod_U(z-U)^{m_U}$ has $h\le q+1-d_q$ distinct roots and is not a $p$-th power. The Weil bound for its multiplicative character sum over $\mathbf F_{q^2}$ is $(h-1)q$. Removing the rational arguments costs at most $q$. Comparing real parts on the $q^2-q$ nonreal arguments gives
$$
                 \#\{P:H_x(P)\ne0\}\ \ge\ (d_q-2)q/2 .             \tag{1}
$$
This estimate permits the detecting prime $p$ to grow as large as $n$.

## 4. Choosing the vector first and the unary parameter afterwards

Fix a nonzero trace-zero $\xi\in\mathbf F_{q^2}$. Each nonreal $P$ gives exactly one trace-zero matrix $A_P$ over $\mathbf F_q$ with eigenvalues $\xi,-\xi$ on $P,P^q$. These matrices run over the whole shell $A^2=\xi^2 I$. Use the matrix identification of $L_0(x)$ at $q$. For every $P$ choose $z\in L_0(x)$ with
$$
 \begin{split}
               z&\equiv A_P\bmod q,\qquad
                       \nu(z)\in(\mathbf Z/60)^\times,\\
               \bar b(z)&\ne0,\qquad
                     D=Q_0(z)\le C_1 q^2 w^{2/3}.                   \tag{2}
 \end{split}
$$
Here $\bar b$ is the residue action on the Hodge line at $w$. Indeed in the bounded basis of Section 2, solve the first two congruences with coordinates $O(q)$ by the Chinese remainder theorem. If the Hodge residue vanishes, add $60q$ times one basis element with nonzero Hodge residue, available by surjectivity onto the trace-zero line at $w$. This proves (2) with $C_1$ independent of the multipliers.

Except for $O_N(q)$ points $P$, any vector as in (2) is the only vector of that norm in its residue class modulo $q$. Otherwise write a competitor as $z+q y$ for $y\ne0$. The norm identity gives
$$
       \sqrt{Q_0(y)}\le 2\sqrt{C_1}\,w^{1/3},\qquad
                           B_0(A_P,y)=0\bmod q
$$
where $B_0$ is the polar form of $Q_0$. By the lower minimum bound only a bounded number of $y$ are possible, all nonzero modulo $q$. For each $y$ the polar plane cuts the nonzero matrix shell in at most $2q$ points, by the degree-two bound on that plane. Thus the exceptional constant is independent of $d_w,d_q$. Taking the common lower bound on the multipliers sufficiently large leaves $\gg d_q q$ points in (1) outside the exceptions.

For such a point and vector choose a positive integer $u$ and put
$$
                 a=w q u-D,\qquad
                 a\equiv0\bmod 4N,\qquad
                 a>\max(D,16N^2 w^2).                              \tag{3}
$$
These conditions are possible since $wq$ is a unit at $4N$ and $u$ can grow in its progression. One can also require $a\equiv1\bmod n$ by the same argument. By construction $a$ is nonsquare modulo both $q$ and $w$. Indeed $-D\equiv\xi^2\bmod q$ and $-D\equiv\bar b(z)^2\bmod w$ with both roots nonzero and trace-zero in the respective quadratic extensions. The marking condition gives $(D,2N)=1$. Use $\sqrt a=\xi$ at $q$ and $\kappa=\bar b(z)$ at $w$.

Now use
$$
    M_x(a)=\{(z',m)\in L_0(x)\oplus\mathbf Z:
                                  \bar b(z')=\kappa m\},\qquad
            Q(z',m)=\frac{Q_0(z')+a m^2}{w}.
$$
Its distinguished vector $e=(0,w)$ has $Q(e)=aw$ and $B(e,(z',m))=2a m$. The vector $(z,1)$ has norm $qu$ by (3). Any vector of this norm with nonzero unary weight has $m=\pm1$, since $wqu=D+a<2a$. At its direction the sign $m=1$ forces $z'\equiv A_P\bmod q$ and the same norm $D$, so $z'=z$. The other sign is its opposite. A vector with $m=0$ cannot be on this direction. In particular the two signs give the same contribution, since both the marking character and the linear factor $m$ change sign and the logarithm uses the simultaneous ratio. The actual value of the logarithmic sum is nonzero by (1) and our choice of $P$.

## 5. The class identifications and all remaining sources

We check that the isolation is preserved when combining isometric copies. For every source the orthogonal lattice $L=e^\perp\cap M_x(a)$ is the Hodge-residue kernel in $L_0(x)$ with the form divided by $w$. Its polar determinant is $32N^2w$, by index $w$ and ternary scaling. If a vector of norm $aw$ with polar functional divisible by $2a$ has nonzero projection $v$ to this ternary space, then $v\in2a L^\vee$ for the polar dual, so
$$
                  Q(v)\ge\frac{4a^2}{64N^2w}>aw
$$
by (3). The first bound uses that norms on the dual have denominator dividing twice the polar determinant. This is impossible by positivity. Hence the only such vectors are $\pm e$.

In particular an isometry of two of the lattices must carry $e$ to $\delta e'$ for $\delta=\pm1$. It acts as $(z',m)\mapsto(Tz',\delta m)$, where $T$ is an isometry of the ternary $L_0$ lattices satisfying $\bar b(Tz')=\delta\bar b(z')$. Indeed projection onto $L_0$ is surjective and has kernel $\mathbf Z e$. These conditions are also sufficient and are independent of $\kappa$ and $a$. Thus the classification with the distinguished pair and the orientation masses is the same as at $a_0=28N$ with that pair retained. The old marking functional is common since $4N\mid a$. At $q$ changing the chosen nonsquare parameter just scales the unary coordinate by the ratio of the two square roots in $\mathbf F_q^\times$ for the direction identification. The logarithm still uses the actual root $m\sqrt a$. At $w$ the preceding residue condition gives the exact gluing for the new parameter. The positive projection and the orientation factors are those of the common-modulus calculation, and the auxiliary linear factor is precisely $m$. Thus there is no separate choice of embeddings for different copies of one class. The two signs found above give a nonzero contribution after the full orientation factor and mass, which are units for the permitted large $p$.

For clarity we bound what is present at the same index in all other classes. All contributing vectors have $m=\pm1$ and $Q_0(z')=D$. The total number across the marked sources is
$$
                    O_{\epsilon,N}(D^{1/2+\epsilon})
                            \ll_{\epsilon,d_w,d_q} q^{4/3+\epsilon} \tag{4}
$$
with the exponent adjusted in the second bound. To see this, $w\nmid D$ and the optimal order containing the element has discriminant $-4D/h^2$ for some $h^2\mid4D$. The optimal embedding correspondence bounds the count, including both residue orientations, by a constant times the sum of the corresponding class numbers. A chosen embedding has at most two elements of the prescribed trace zero and norm, and the marking and automorphism factors are bounded. The standard class number upper bound $O_\epsilon(|D'|^{1/2+\epsilon})$ also follows by counting reduced binary forms of discriminant $D'$ as in Section 3 of [the equal-length calculation](../notes/2026-12-11-large-rank-after-the-final-lattice-sum-on-equal-length-paths-with-one-actual-initial-edge.md). The divisor bound and (2) prove (4).

All the classes are rationally isometric and have the same unimodular reduction type at $q$. Indeed their rational forms are the same ternary rational quaternionic norm space plus the unary line, with common scaling. Keep the selected class fixed. At every other class identify the integral space at $q$ with that of the selected class, using an independent uniform proper rotation on the reduction. The finite spin action on the quadric $\mathbf P^1(\mathbf F_{q^2})$ is already transitive. Each other contributing vector therefore has probability $1/(q^2+1)$ of landing in the observed direction. By (4) the probability that even one does so is $O_{\epsilon,d_w,d_q}(q^{-2/3+\epsilon})$. These identifications are realizable rationally by weak approximation in the proper orthogonal group, using the Cayley chart, since the local integral congruence conditions are open. This proves the claimed isolation after keeping all classes in the observed column. No change is made to the value or sign of any summand.

The other directions in the same row are still present in the unobserved sum. In particular (3) fixes a single ternary norm $D$ for the unit unary coordinates. Removing the last direction condition on that row restores the complete orbit contributions of this norm. The isolated directional value alone gives no assertion of their noncancellation.
