# R1879 — One-digit transport at the second prime for all ideal Hecke returns

**状态：已证明（本文明确陈述的中间结论）；主目标尚未完成。**

完整原稿见 [来源笔记](../notes/2026-12-11-one-digit-transport-at-the-second-prime-for-all-ideal-hecke-returns.md)。以下保留全部证明正文。

# One-digit transport at the second prime for all ideal Hecke returns

Use the primes, genus, character and fixed level of [the first incoming trace](../notes/2026-12-11-one-incoming-trace-of-the-two-logarithm-sum-recovers-every-active-line-weight.md), with $N=24300$ and $a=28N$. Write $k=\overline{\mathbf F}_p$. Take $p$ sufficiently large, then $q$ sufficiently large depending on $p$, then $r$ sufficiently large depending on $p,q$. The quadratic space has determinant square class $21$.

We include **all** first $q$ edges through the actual field
$$
             F_M(S)=V_0(M,S)=
                  \sum_{P\in X_q(M)} A_{M_P}(P^*,S)
$$
and write $c_M=\Lambda_M(F_M)$ as in [the equal-length calculation](../notes/2026-12-11-large-rank-after-the-final-lattice-sum-on-equal-length-paths-with-one-actual-initial-edge.md). In particular $F_M$ is a nonzero member of
$$
  \mathcal V_M=\left\{H:X_r(M)\longrightarrow(M/pM)^\vee\otimes k:
                          \sum_S H(S)=0\right\}.
$$
The actual sum over $M$ is $(q\eta(q))^{-1}T_q G$ by [the path formula](../notes/2026-12-11-unbounded-hecke-degree-on-the-second-direction-even-at-one-receiving-vector.md).

We allow continuation by **all good integral ideals** $\mathfrak d$ of $K=\mathbf Q(\sqrt{21})$. This changes the family of continuation indices from powers of one prime. Every full continuation will be an ordinary rational Hecke polynomial, proved below. At a fixed $M$ we take the returns with a fixed old congruence condition, as specified in Section 2. For each $\mathfrak d$ we group them by the transport **modulo $r$ alone**. There is no observation of the transport at $p$, a second digit at $r$, the first edge or any intermediate step. All contributions in a packet are added with their actual multiplicity.

**Theorem.** The span of these packet columns contains the entire image $\Lambda_M(\mathcal V_M)$. In fact the columns with
$$
                     \mathrm N\mathfrak d\ll_M (pr)^4              \tag{1}
$$
already suffice. Hence their rank is $\gg_\epsilon r^{1/2-\epsilon}$ for every $\epsilon>0$, with all the prime rows (3) of the equal-length calculation independent. The proof gives exact spanning in characteristic $p$ even after the exceptional residual transports in Section 3 are discarded.

## 1. Integral ideal continuations and their full sums

Write $V=M_{\mathbf Q}$. The even Clifford algebra $B=C^+(V)$ is a quaternion algebra over $K$, definite at both real places. Write $*$ for reversion in the Clifford algebra. On $B$ it is the quaternion involution, fixing $K$. For $z\in B^\times$ put
$$
       \rho(z)x=z x z^*,\qquad
       Q(\rho(z)x)=\mathrm N_{K/\mathbf Q}(\operatorname{nrd} z)\,Q(x).
                                                                    \tag{2}
$$
Indeed the odd part fixed by reversion is the vector space $V$ since reversion negates the degree-three part in an orthogonal basis. The norm identity follows by squaring, using $x c=\bar c x$ for $c\in K$. In particular the central action is multiplication by the field norm.

Fix a maximal order $\mathcal O$ of $B$. Exclude a fixed finite set of rational primes containing $2,3,5,7$ such that elsewhere the even Clifford order of the lattice equals this order and the form is unimodular. We can use a common excluded set for the finitely many $M$ by increasing it. The large primes $p,q,r$ are outside it. At a remaining split prime $s$ the local action is
$$
             X\longmapsto A X\operatorname{adj}(D)
$$
on integral two by two matrices, for $(A,D)$ in the two matrix factors. At an inert prime it is
$$
             X\longmapsto A X\bar A^{\,t}
$$
on integral two by two Hermitian matrices over the unramified quadratic extension. In each case the form is determinant times a unit. For example in the split determinant model use the off-diagonal Clifford blocks $X,\operatorname{adj}(X)$ for a vector, multiplying the latter by the form unit. The even blocks act diagonally and reversion takes their adjugates. On descent to Hermitian $X$ the second even block is $\operatorname{adj}(\bar A^{\,t})$, giving the second formula. These models apply by the unimodular classification at odd primes.

Let $\mathfrak d$ be integral and prime to the excluded set and to $p,r$, with $t=\mathrm N\mathfrak d$. The prime $q$ is allowed since its first-direction field has already been summed. Use all integral right $\mathcal O$-ideals $J$ of reduced norm ideal $\mathfrak d$. At each $s\mid t$ take a local generator $z_s$ on the left and put
$$
                 M(J)_s=\rho(z_s)M_s .
$$
This is independent of the generator by the unit action above. Elsewhere put $M(J)_s=M_s$. The form $Q/t$ is integral on $M(J)$ by (2). For each $J$ take the column
$$
  C_M(J)_u=
      \frac1{|\mathrm O(M)|}\sum_{\substack{b\in M(J)\\ Q(b)=tru}}
             \eta(\nu_M(b))\,F_M([b]_r)(b).                         \tag{3}
$$
The old, $p$ and $r$ completions are unchanged. The mass belongs to the starting class. These columns count each right ideal once, whether principal or otherwise.

For $\psi=\chi_a\eta$ let $T_s$ be the ordinary operator $c_u\mapsto c_{su}+s^2\psi(s)c_{u/s}$ with zero at nonintegral indices. Then
$$
                \sum_{\operatorname{nrd} J=\mathfrak d} C_M(J)
                          =P_{\mathfrak d} c_M ,                   \tag{4}
$$
where the polynomials are multiplicative for relatively prime ideals, $P_{(1)}=1$, and for a prime $\mathfrak s$ above $s$, $m=\mathrm N\mathfrak s$,
$$
 \begin{aligned}
     P_{\mathfrak s}
        &=\begin{cases}
             T_s,&s\ \text{split},\\
             T_s^2-2s^2\psi(s),&s\ \text{inert},
           \end{cases}\\
     P_{\mathfrak s^{h+1}}
        &=P_{\mathfrak s} P_{\mathfrak s^h}
                       -m^2\eta(m)P_{\mathfrak s^{h-1}}\quad(h\ge1).
 \end{aligned}                                                       \tag{5}
$$

For the split step the $s+1$ sublattices reduce to the planes in one ruling of the split determinant quadric. A primitive vector of norm divisible by $s$ is in exactly one. A multiple of $s$ occurs $s+1$ times, so division by $s$ for the excess terms adds $s^2\eta(s)c_{u/s}$. The other prime over $s$ gives the other ruling with the identical formula. Here $\chi_a(s)=1$.

For the inert step the $s^2+1$ sublattices are $s$ times the ordinary $s$-neighbors, as follows from the diagonal elementary divisors $(s,1)$ in the Hermitian model. A primitive vector of norm divisible by $s^2$ is in exactly one, determined by its line. A vector $s v$ occurs $s+1$, $1$ or $s^2+1$ times according as $v$ has anisotropic, nonzero isotropic or zero reduction. These are the numbers of isotropic lines perpendicular to $v$. The excess over counting each vector once therefore gives
$$
         c_{s^2u}
             +s^2\eta(s)\mathbf1_{s\nmid u}c_u
             +s^4\eta(s)^2 c_{u/s^2}
$$
for the full sum. This agrees with (5) since $\chi_a(s)=-1$.

The same steps apply on the intermediate lattices with the rescaled form. Locally the columns of a right ideal in the matrix algebra form a rank-two sublattice over the local quadratic-field integers at $\mathfrak s$. Composing one step and $h$ steps amounts to counting the intermediate index-$m$ lattices containing a target of colength $h+1$. There is one such intermediate lattice if the target is primitive and $m+1$ otherwise. In the latter case divide the target by the uniformizer, giving colength $h-1$. On the rational vector lattice this removes the scalar $m$ by (2), using the uniformizer $s$ at $\mathfrak s$ and a unit at the other split factor when present. The excess multiplicity $m$ and weight scaling $m\eta(m)$ give the second line of (5). Different prime ideals combine independently, also for the two split factors whose actions commute. This proves (4). Thus the full genus sum of these continuations is exactly $(q\eta(q))^{-1}P_{\mathfrak d}T_qG$.

## 2. Returns with the old congruence fixed

Choose a positive integer $L$ supported on the excluded primes and divisible by a sufficiently high power of each. Call $J$ a return if $J=z\mathcal O$ with $z\in\mathcal O$ satisfying
$$
      z\bmod L\mathcal O\ \in\
             \{c\in(\mathcal O_K/L)^\times:\ 
                             \mathrm N c=1\bmod L\}.                \tag{6}
$$
The elements on the right act centrally. For sufficiently high fixed powers, (2) ensures $\rho(z)$ preserves $M_s$ at all excluded places and acts trivially on $M/60M$ there. Indeed in fixed local bases the coefficients of the quadratic map $\rho$ have bounded denominators, and the central action is scalar by the norm. Thus
$$
                      M(J)=\rho(z)M.
$$
This similitude is independent of the choice of generator in (6). For two choices the ratio on $M$ is an integral isometry since both norm multipliers equal $t$. It acts trivially modulo three. Positivity gives finite order and the principal congruence kernel at three is torsion-free.

Our packet at index $\mathfrak d$ comprises all these returns with one given **permutation of the $r$-directions** induced by $\rho(z)$ modulo $r$. Each contributes (3). For $i=p,r$ write $G_i$ for the image of the local finite spin group, identified with $\mathrm{PSL}_2(\mathbf F_{i^2})$. In particular the action on $X_r(M)=\mathbf P^1(\mathbf F_{r^2})$ is faithful for $G_r$. When the reduced actions are $(g_p,g_r)\in G_p\times G_r$, replacing $b$ by $\rho(z)b_0$ in (3) gives precisely
$$
                   \Lambda_M\big(F_M(g_r\,\cdot\,)\circ g_p\big).
                                                                     \tag{7}
$$
No multiplier is to be included here since the $p$ action on the vector is already present and (6) preserves the marking.

## 3. Only finitely many projective planes of possibly colliding transports

For every $g_p,g_r$ choose lifts $A_p,A_r$ of determinant one in the residual matrix groups. Choose $z\in\mathcal O$ by the Chinese remainder theorem satisfying
$$
         z\equiv1\bmod L\mathcal O,\qquad
         z\equiv A_i\bmod i\mathcal O\quad(i=p,r).
$$
In a fixed integral basis take coordinates $O_M(pr)$, and put $\alpha=\operatorname{nrd} z$, $\mathfrak d=(\alpha)$. Both real values of $\alpha$ are positive and $O_M((pr)^2)$, proving (1). This ideal is prime to all the required primes. It gives one return in the desired packet.

Suppose another return in that packet is generated by $z'$ as in (6), with $\alpha'=\operatorname{nrd}z'$. Then $\alpha'/\alpha$ is a totally positive unit. We record why we can normalize $\alpha'=\alpha$ without changing the return or (6). The totally positive units of $K$ are generated by
$$
                         \varepsilon=(5+\sqrt{21})/2.
$$
Indeed the least one greater than one has trace at least five by $x^2-21y^2=4$ for its expression $(x+y\sqrt{21})/2$. Equality gives $\varepsilon$, and division by its powers gives the assertion. At the prime over seven, (6) forces both reduced norms to be one, since conjugation on the residue field is trivial and a central element has reduced norm its square. The reduction of $\varepsilon$ there is $-1$. Hence $\alpha'/\alpha=\varepsilon^{2j}$. Multiplying $z'$ by $\varepsilon^{-j}$ preserves (6), its ideal and its action (2), and gives the asserted normalization.

Now $z'$ has determinant one modulo $r$ and the same action on the directions as $A_r$. Up to sign we have
$$
                         z'=z+r\lambda,\qquad \lambda\in\mathcal O.
$$
The sign preserves (6). The equality of reduced norms and definiteness at both infinite places give $\|\lambda\|\ll_M p$ for a fixed Euclidean norm. Thus $\lambda$ ranges over a fixed finite set depending on $M,p$ and independent of $r$ and both lifts. If $\lambda\ne0$, it is invertible modulo $r$ for all sufficiently large $r$, since each such quaternion has nonzero reduced norm. Expanding the equality of norms gives
$$
                 \operatorname{trd}(A_r\lambda^*)=0
                                  \quad\text{in }\mathbf F_{r^2}.    \tag{8}
$$
Consequently outside a union $\mathcal B$ of $O_{M,p}(1)$ projective planes (8), **every** $g_p$ gives (7) as a whole packet column for some index satisfying (1). Indeed at the chosen index (8) forces $\lambda=0$ and the only ideal in the packet is $z\mathcal O$. The avoided planes are defined by invertible coefficient matrices. This last property permits exact spanning despite the exceptions.

## 4. Removing plane exceptions from a transported span

Here is an elementary observation over any coefficient field. Put $R=r^2$ and $H=\mathrm{PSL}_2(\mathbf F_R)$, viewed as a subset of the projectivized invertible matrices. For a bounded number of planes
$$
                 \operatorname{tr}(D X)=0,\qquad D\in
                              \mathrm{GL}_2(\mathbf F_R),
$$
a nonzero matrix coefficient of a representation of $H$ of dimension at most $4R$ cannot be supported on their union for sufficiently large $R$.

Indeed suppose the coefficient $f$ is supported there and $f(b)\ne0$. Make a simple undirected graph on $H$ by joining distinct $x,y$ when $x^{-1}yb$ or $y^{-1}xb$ lies on one of the planes. It has $\asymp R^3$ vertices. The neighbors of $x$ lie in $x\mathcal D$ for a union $\mathcal D$ of boundedly many planes of the same type, since inversion is projectively the adjugate, linear on two by two matrices and preserving invertibility of the dual coefficients. Thus the degree is $O(R^2)$. The neighborhood of each vertex spans only $O(R^3)$ edges. By translation it suffices to count pairs $y,z\in\mathcal D\cap H$ with $z\in y\mathcal D$. For all but boundedly many $y$, each plane of $\mathcal D$ meets each plane of $y\mathcal D$ in a projective line of $R+1$ points. Equality of two such planes determines $y$ projectively because the coefficient matrices are invertible. The bounded exceptional set therefore adds only $O(R^2)$ pairs.

For completeness this graph has an independent set of size $\gg R\log R$. There are $O(R^6)$ triangles. Sample the vertices independently with probability $\epsilon_0 R^{-3/2}$ for a sufficiently small fixed $\epsilon_0>0$. The expected number of retained vertices is $\asymp\epsilon_0 R^{3/2}$, retained triangles $O(\epsilon_0^3R^{3/2})$ and retained edges $O(\epsilon_0^2R^2)$. The expectation of vertices minus triangles minus twice the edge count divided by $\lceil\sqrt R\rceil$ is therefore $\gg R^{3/2}$. Choose such a sample, delete one vertex per triangle and all vertices of degree exceeding $D_0=\lceil\sqrt R\rceil$. The remaining triangle-free graph has $\gg R^{3/2}$ vertices.

Choose a uniform independent set $I$ of this remaining graph. Condition outside the closed neighborhood of a vertex $v$. If $h$ neighbors are still available, the conditional probability of $v\in I$ is $1/(1+2^h)$ and the expected number of selected neighbors is $h2^{h-1}/(1+2^h)$. The former times $D_0$ plus the latter is $\gg\log D_0$, by splitting at $h=\tfrac12\log_2D_0$. Sum over the vertices and remove the conditioning. The resulting left side is at most $2D_0\mathbf E |I|$, proving the required bound.

On this independent set the matrix $(f(x^{-1}yb))_{x,y}$ is diagonal with nonzero diagonal, so has rank $\gg R\log R$. But for a matrix coefficient it factors through the representation, a contradiction. This proves the observation without any division by group orders in the coefficient field.

## 5. The final span

The $G_p\times G_r$ translates of $F_M$ span $\mathcal V_M$ by the simple-module proof in Section 2 of the equal-length calculation. If a linear functional kills the translates with $g_r\notin\mathcal B$, fix $g_p$ arbitrarily. Its evaluations as $g_r$ varies form a matrix coefficient, up to inversion, of the $4r^2$-dimensional representation on $\mathcal V_M$. Inversion preserves the plane property used above. By Section 4 the coefficient vanishes on every $g_r$. This works for every $g_p$, so the functional vanishes on the full space. Equations (7) and (8) now give the claimed spanning after $\Lambda_M$, and the isolated-row estimate in Section 4 of the equal-length calculation gives the rank assertion.

The ideal index varies among the columns. The proof still distinguishes the returning subsum and its residual $r$-transport. Equation (4) controls the aggregate over **all** ideals and summing over $M$ recovers the Hecke polynomial in the original fixed-level form. The large rank proved here does not yet rule out cancellation in those aggregates.
