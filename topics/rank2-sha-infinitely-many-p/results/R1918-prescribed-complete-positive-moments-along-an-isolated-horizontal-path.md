# R1918 — Prescribed complete positive moments along an isolated horizontal path

**状态：已证明（本文明确陈述的中间结论）；主目标尚未完成。**

完整原稿见 [来源笔记](../notes/2026-12-11-prescribed-complete-positive-moments-along-an-isolated-horizontal-path.md)。以下保留全部证明正文。

# Prescribed complete positive moments along an isolated horizontal path

Use $E:y^2=x^3+225$, $N=24300$, and the fixed rational modular parametrization $Y:X_0(N)\to E$ multiplied to clear cuspidal images. At a prime $w\equiv-1\bmod 120p$ put
$$
                  f_w(y)=[(w+1)/p]\big(Y(y)+\pi_w Y(y)\big)
                                    \in E(\mathbf F_w)[p] .
$$
Here $\pi_w$ acts on the target elliptic curve, and $y$ is a marked supersingular vertex. For $K=\mathbf Q(\sqrt{-w})$ take the actual sources $x$ of discriminant $-w$ and the one marking root $\nu(\pi_x)=1\bmod60$ of [the isolation theorem](../notes/2026-12-11-isolated-actual-terminal-vertices-for-many-complete-ramified-logarithm-sums.md). At a prime $q\equiv-1\bmod120p$ inert in $K$, use a nonzero logarithm on $(\mathcal O_K/q)^\times/\mathbf F_q^\times$ and the complete moment
$$
                 M_{w,q}(x)=\sum_{U\subset x[q]}
                                 \ell_q(U)f_w(y(x,q,U)).
$$
This includes every line and uses the positive Frobenius projection. The origin has no effect since $a_q(E)=0$.

**Theorem.** For every sufficiently large prime $p$ and every $b\ge1$ there exist distinct primes $q_1,\ldots,q_b\equiv-1\bmod120p$, all $1\bmod7$, and a further prime $t\equiv3\bmod4$, with the following property. For every $a\ge1$ and every matrix
$$
             (m_{j,i})\in\mathbf F_p^{\,2a\times b},
                 \qquad 1\le |j|\le a,\quad 1\le i\le b ,
$$
there are infinitely many primes $w\equiv-1\bmod120p$, $w\equiv1\bmod7$ with all $q_i$ inert and $t$ split in $K$, such that
$$
                  \boxed{ M_{w,q_i}(x_{\mathfrak t^j})=m_{j,i} .}    \tag{1}
$$
The prime $\mathfrak t$ above $t$ gives one actual horizontal path starting at the marked $j$-invariant $1728$ source $x_0$. Negative powers use the conjugate ideal. The coordinate of the one group $E(\mathbf F_w)[p]$ and the logarithms for the $b$ primes are obtained by the transports in the proof, fixed simultaneously for all rows. The path vertices are distinct. Every terminal occurring in (1) is isolated from all other edges of all the rational sources and all these primes, with just the indicated pair if terminal Frobenius orbits are used.

## 1. A Kummer calculation for the positive projection

Let $H/\mathbf Q$ be finite Galois, containing the CM field $K_E=\mathbf Q(\sqrt{-3})$, and unramified at $p>11$. Write $V=E[p]$. Then $\operatorname{Gal}(H(V)/H)$ acts by the full CM Cartan. For split $p$, the two idempotent lines give the ordinary connected and étale factors locally. Inertia acts on the former by the cyclotomic character and trivially on the latter, with the lines interchanged at the other prime. The unramified hypothesis gives both complete factors.

For inert $p$ the local inertia assertion follows from the height-two formal group. We record also its higher-power version for $X:v^2=u^3-u$ at primes $s\equiv3\bmod4$, where $X$ has CM by $\mathbf Z[\iota]$, $\iota^2=-1$. At a good inert prime $s$ for either CM curve, the formal multiplication series has linear term $sZ$, all intermediate coefficients through degree $s^2-1$ divisible by $s$, and unit coefficient in degree $s^2$. Every torsion point of exact order $s^d$ reduces to zero and has parameter of valuation
$$
                       \frac{1}{(s^2-1)s^{2(d-1)}} .
$$
For $d=1$ compare the linear and degree $s^2$ terms. For each subsequent division the valuation must be below $1/(s^2-1)$ and multiplication multiplies it by $s^2$. Thus the inertia orbit has at least the denominator many elements. Inertia commutes with CM and the local CM module is free of rank one. The unit group modulo $s^d$ has exactly that size, proving surjectivity. This proof also works over an unramified local extension.

Suppose $g\in\operatorname{Gal}(H(V)/\mathbf Q)$ acts on $V$ by complex conjugation $c$ and fixes each of $P_1,\ldots,P_d\in E(H)$ individually. Assume their classes in $E(H)/p$ are independent over $\mathbf F_p$. Then one can prescribe independently the Kummer differences
$$
                  \widetilde g Q_i-Q_i\in V,\qquad [p]Q_i=P_i ,
                                                                    \tag{2}
$$
for a lift of $g$ to the field with the division points adjoined, taking a normal closure if necessary. Indeed $[H(V):H]$ is prime to $p$, so independence persists there by the trace. The Kummer image in $V^d$ is an $\mathbf F_p$-space stable under the Cartan and under $c$ since $g$ fixes the points. The algebra these generate is $\operatorname{End}_{\mathbf F_p}(V)$: in the split case use diagonals and interchange, and in the inert case use multiplications and the semilinear involution. A proper stable subspace would therefore satisfy a nonzero scalar linear relation among the $d$ coordinates, by applying the matrix units. This would divide the same nonzero combination of the $P_i$ by $p$ in $H(V)$, a contradiction.

At a prime $w$ of good reduction inert in $K_E$ with arithmetic Frobenius the chosen lift, write $F$ for Frobenius on the reduction of $E$. Then $F^2=[-w]$, and for $\delta_i=FQ_i-Q_i$ one has exactly
$$
              [(w+1)/p](P_i+FP_i)=-2(1+c)\delta_i .                 \tag{3}
$$
Indeed $FP_i=P_i$, and $[w+1]Q_i=(1-F^2)Q_i$. This gives arbitrary independent values on the plus line of $c$ by (2). The coordinate is fixed on that line before the Frobenius choice. We use Chebotarev with a choice of prime above the rational prime to obtain the specified representative. No bound on $v_p(w+1)$ is needed.

## 2. One auxiliary reduction with two different old markings

There exists a prime $\lambda\equiv-1\bmod 2Np$ such that **both** functions
$$
         (Z,C,D)\longmapsto f_\lambda(Z,C)\ \pm\ f_\lambda(Z,D)      \tag{4}
$$
are nonconstant on supersingular curves with ordered complementary cyclic markings of order $N$. Here the two markings give a direct sum decomposition of $Z[N]$.

To see this, use the complex lattices $\mathbf Z+\mathbf Z\tau$ at $\tau=im$ for positive integers $m$, with markings generated by $1/N,\tau/N$. The first image is $Y(\tau)$ and the second is $Y(-1/\tau)$, which is the full Fricke sign times $Y(\tau/N)$ by cuspidal normalization. Both sums and differences therefore have infinitely many values, by the leading term at infinity of the nonconstant map in a parameter of $E$ at zero. All the points are real, being represented by conjugation-stable data. They lie in the maximal abelian extension of $\mathbf Q(i)$: the lattices and markings are obtained by isogenies and torsion of $X$ over this field, and its torsion action there commutes with $\mathbf Z[i]$.

For clarity, $E$ has finite torsion over this abelian extension. Choose good primes $r,s$ splitting in $\mathbf Q(i)$, with $r$ inert and $s$ split in $K_E$. On torsion of order prime to $rs$, Frobenius at $s$ acts by a CM element $\pi_s$ of norm $s$ and Frobenius at $r$ conjugates CM. Their commutator thus acts by $\bar\pi_s/\pi_s$ or its inverse. The CM description at $s$ also follows by centralizing the maximal CM order on the ordinary reduction. Both Frobenius lifts belong to the absolute group of $\mathbf Q(i)$. Torsion there defined over the abelian extension is fixed by the commutator, hence away from $rs$ is killed by the nonzero integer $4s-a_s(E)^2$. A second disjoint pair bounds the remaining primary parts.

For each sign choose a difference of two of the real values of infinite order. All choices are fixed independently of $p$. Work in a common finite Galois field containing these data, $K_E$, the $2N$ torsion of $X$ and $\mu_7$. For every large $p$ the field is unramified at $p$ and both differences are individually nonzero modulo $p$ by finite generation. Apply Section 1 with $g=c$. Choose a basis from the two classes, and prescribe the plus values to avoid the at most two proper hyperplanes on which either difference vanishes. A relation modulo $p$ over this field also gives the corresponding relation after positive projection at the chosen prime if the dividing point reduces in the quadratic residue field. This holds since the chosen Frobenius restricts to complex conjugation on the whole field. We obtain $\lambda$ as asserted, excluding any bad reduction of the fixed data. The reductions are supersingular since $\lambda\equiv3\bmod4$. This proves (4).

## 3. The two finite graphs used at $\lambda$

We use [Codogni–Lido, *Spectral theory of isogeny graphs*, Theorems 1.4 and 1.6](https://doi.org/10.1016/j.jnt.2026.02.006). For the ordered complementary markings use diagonal level subgroup at $N$. Its determinant is unrestricted. For additional ordered bases at primes dividing a squarefree $Q$ prime to $N\lambda$, use the identity level subgroup there. For an isogeny prime $s\equiv1\bmod Q$ the connected components are the fixed Weil pairings at $Q$, and the eigenvalues on the complement of constants in each have absolute value at most $2\sqrt s$. This applies also with $Q=1$. The matrices are symmetric here by duality, since the scalar $s$ preserves this level and automorphism orders are constant. Indeed even a single cyclic marking of order $N$ excludes extra automorphisms by the obstructions at three and nine. Thus at fixed level in a component of size $D$ each ordered pair has at least $(s+1)/D-2\sqrt s$ edges between it. In particular the number exceeds any fixed bound as $s$ grows in this progression.

Take $b$ distinct sufficiently large $q_i$ in the indicated progressions, away from $\lambda$. Applying the graph assertion at $Q=1$, from every vertex the lists at $q_i$ for each function (4) are nonconstant. Each list has sum zero by the Hecke relation for $Y$ and $a_{q_i}=0$. Set $Q=\prod_i q_i$. Take $t$ large with
$$
                       t\equiv3\bmod4,\qquad t\equiv1\bmod Q ,
$$
away from $2N\lambda p\cdot7$. In the graph with the additional $Q$ bases there are at least three edges between any ordered pair in the same component. In particular one may exclude the incoming reverse edge and still realize each terminal frame.

Fix the complex conjugation $c$ on $X$. On $X[q_i]$ choose
$$
                   \tau_i=u_i c,\qquad
               u_i\in(\mathbf Z[\iota]/q_i)^\times
                         \text{ of nonsquare norm}.
$$
Thus $\tau_i^2$ is nonsquare scalar and $\iota$ conjugates $\tau_i$ to $-\tau_i$. Use a nonzero logarithm of the nonsplit torus of $\tau_i$ on the lines. Center it so that $\ell_i(\iota U)=-\ell_i(U)$, possible since $\iota$ inverts the torus projectively. Also $\ell_i(\tau_i U)=\ell_i(U)$ since $\tau_i$ is projectively of order two in the torus. Lift to the symmetric integer representatives $L_i(U)$ of its values. These last two identities hold integrally.

For either sign in (4), varying the transported $q_i$ basis at any one vertex within its compatible Weil pairing gives at least two different values of the sum with weights $L_i$. Indeed the list and the logarithm are nonzero in the simple module
$$
       \{v\in\overline{\mathbf F}_p^{\mathbf P^1(\mathbf F_{q_i})}:
                          \sum v=0\}/\overline{\mathbf F}_p\mathbf1
$$
of [the prime-fiber calculation, Section 1](../notes/2026-12-11-full-difference-rank-on-the-prime-logarithm-fibers-and-the-one-missing-total.md). The dot product is nondegenerate there. The differences of the $\mathrm{PSL}_2$ translates of the logarithm span this module by simplicity and nontriviality. This proves the assertion.

## 4. Independent global points on both sides of a path

Use the real connected marking $C$ on $X$ of order $N$ and $D=\iota C$. These are complementary since the real period and its multiple by $i$ form a basis of the square period lattice of $v^2=u^3-u$. Choose any cyclic subgroup $B_a$ of order $t^a$ and its nested subgroups $B_j$ of order $t^j$ for $1\le j\le a$. Set $B_{-j}=\iota B_j$. For a marking $A$ let $Z(B,U,A)$ denote the quotient of $X$ by $B+U$ with the image of $A$. Define the actual points
$$
           P_{j,i}=\sum_{U\subset X[q_i]}L_i(U)Y(Z(B_j,U,C)),
                                 \qquad 1\le |j|\le a.              \tag{5}
$$
Take $H$ to be the compositum of $\mathbf Q(i,K_E,X[2N],\mu_7)$ with the projective torsion fields of $X$ at $t^a$ and each $q_i$. The notation means adjoining $i$, $K_E$, the indicated torsion, and roots of unity. This field is Galois, contains (5) and is unramified at $p$. At $\lambda$ the residue degree divides two: Frobenius squares to the scalar $-\lambda$ on the $X$ torsion, which is the identity at $2N$, and the roots of unity of order seven are covered by the choice in Section 2. Thus $p$ multiples in $E(H)$ have zero positive projection at $\lambda$ since $1+\pi_\lambda$ lands in $E(\mathbf F_\lambda)$.

We claim all $2ab$ points (5) are independent modulo $p$ over $H$. At $q_i$ the inertia element acting by $\iota$ on this torsion and trivially on the other data exists by Section 1 and good reduction. It changes the sign of the entire $i$-th column and fixes the others. At $t$ the analogous element exchanges the two sides. Since $p$ is odd, a relation can therefore be separated by column and by the two combinations $P_{j,i}\pm P_{-j,i}$ for $j>0$. Transport through the automorphism $\iota$ of $X$ gives
$$
           P_{j,i}\pm P_{-j,i}
             =\sum_U L_i(U)
                  \big(Y(Z(B_j,U,C))\mp Y(Z(B_j,U,D))\big).          \tag{6}
$$

Take the largest $j$ with nonzero coefficient in one separated relation. The subgroup of inertia at $t$ fixing the previous cyclic subgroup acts transitively on the cyclic lifts of order $t^j$ of that subgroup. For $j=1$ these are all $t+1$ lines. For $j>1$ they are the $t$ nonreturning extensions. Indeed local CM units act transitively on primitive vectors of the rank-one module at $t$, and they commute with $\iota$. All earlier terms on both sides are fixed. Reducing at $\lambda$, these lifts are exactly the allowed $t$ edges out of the previous marked vertex, with $Q$ bases transported from $X$. By Section 3 two of these edges give different values of the positive projection of (6), using the two compatible terminal frames for the chosen sign. Apply the two corresponding inertia elements to the relation and subtract. This contradicts the zero projection of every $p$ multiple in $E(H)$. The claim follows.

## 5. Frobenius and the actual marking at $w$

Start with $c$ on $H(V)$. Multiply by inertia at each $q_i$ to make its projective action $\tau_i$ there. At $t$ choose a primitive generator $z$ of $B_a$, read it in the free rank-one local CM module, and multiply by inertia acting by $z/c(z)$. The resulting action preserves $B_a$ and also $\iota B_a$, hence every earlier subgroup. Use inertia at seven to give the identity on $\mu_7$. These changes are independent and fix $V$ and $X[2N]$, by good reduction and the choices of distinct primes. The resulting $g$ acts on $V$ and $X[2N]$ by $c$, and fixes every $P_{j,i}$ exactly by the $\tau_i$ invariance of the weights. Sections 1 and 4 now give infinitely many $w$ with (3) prescribed arbitrarily for the entire matrix. The determinant on $X[2N]$ forces $w\equiv-1\bmod2N$, the determinant on $V$ gives $w\equiv-1\bmod p$, and the prescription at seven gives $w\equiv1\bmod7$.

At such $w$, the reduction of $X$ is the base source of the isolation theorem. Its Frobenius $\pi$ has square $-w$ and preserves the real marking with the required root. In more detail $c$ is $+1$ on the real period and $-1$ on its imaginary multiple. Agreement on $X[2N]$ makes $(\pi-1)/2$ preserve the marking as well. At $t$ the projective Frobenius fixes both complementary cyclic lines, so $-w$ is square modulo $t$. The two lines are precisely the two split eigenspaces modulo $t^a$, since the eigenvalues are distinct modulo $t$. Their reductions give the ideal kernels for $\mathfrak t^j$ and $\bar{\mathfrak t}^j$ for the appropriate choice of $\mathfrak t$. At $q_i$ projective Frobenius is $\tau_i$, so $-w$ is nonsquare there. The logarithm on the Frobenius torus is transported from $\ell_i$ and is the same on every row by the horizontal isogenies. Thus (3) for (5) is precisely (1).

Finally choose $w$ large enough that $(\max q_i)^2 t^a<\sqrt w$ and $t^{2a}<w/4$. The proof of the isolation theorem applies unchanged to any $J=\mathfrak t^j$ or $\bar{\mathfrak t}^j$ in this range: all prime factors of $qr\,\mathrm N J$ are still $3\bmod4$, so the primitive sum of two squares in that proof is one. Distinctness of the classes including the center follows by the same small norm argument, since $J\bar J'$ generated by a rational integer forces equality among these pure powers. This finishes the proof.

## 6. Simultaneous prescription on a box of ideal classes

More generally fix any $d\ge1$ and positive bounds $a_1,\ldots,a_d$. One can replace the path in (1) by **every noncentral vertex** of the box
$
             J=\prod_{k=1}^d\mathfrak t_k^{j_k},
                 \qquad |j_k|\le a_k,\quad (j_1,\ldots,j_d)\ne0 .
$
Use the conjugate ideal for each negative exponent. All entries including all choices of signs can be prescribed simultaneously. The primes $t_k$ are chosen successively, before $w$, and can depend on the bounds.

Indeed take distinct large primes $t_k\equiv3\bmod4$ as in Section 3, now requiring
$
        t_k\equiv1\bmod Q\prod_{l<k}t_l^{a_l},
                       \qquad t_k\not\equiv-1\bmod p .
$
Demand the same three-edge bound with additional bases also at every earlier prime power. Theorem 1.6 applies to these levels as well. Take one nested chain of cyclic subgroups for each prime, use its $\iota$ image on the other side, and replace $B_j$ in (5) by the direct sum of the indicated groups. Enlarge $H$ by the corresponding projective fields. As before inertia separates the columns and then separates all sign characters under the commuting exchanges at the $t_k$.

In a separated relation choose a componentwise maximal tuple of absolute exponents $m=(m_k)$ occurring with nonzero coefficient. Write $S=\{k:m_k>0\}$. At every $k\in S$ apply the operator $1-A_k$, where $A_k$ averages over the projective local CM subgroup trivial at exponent $m_k-1$, with the full local group taken for $m_k=1$. Its order on the chosen maximal level is a power of $t_k$ times either $1$ or $t_k+1$, prime to $p$. These operators commute, and their product kills every other tuple in the separated relation because it has some exponent smaller than $m_k$. On the chosen term $A_k$ is exactly averaging the chosen cyclic subgroup over its last-step siblings, including itself. In a sum with two signs this is valid for each summand separately by linearity. At exponent one it averages over all lines.

Let $j=\max S$. Pair each sign tuple with its simultaneous negative by using the automorphism $\iota$ as in (6). This leaves only the positive chain at $j$, all sign choices at earlier active primes with coefficients given by a sign character, and one fixed sum or difference of the two old markings. We explain why the resulting expression, after the operators $1-A_k$ at the earlier active primes, is nonconstant on the compatible terminal frames of the last $t_j$ step at $\lambda$.

In general consider the same expression on a vertex carrying the two markings, the $Q$ bases and the lower prime-power bases, with arbitrary fixed Weil pairings. With no earlier primes it is nonconstant by Section 3. Induct on the number of earlier active primes, taking their largest one $k$. The $t_k$ frame specifies two complementary cyclic subgroups of order $t_k^{m_k}$ for the two signs. Keep the negative one fixed. For $m_k>1$ fix the positive prefix of length $m_k-1$ and vary the positive final edge among its siblings. For $m_k=1$ vary the positive line away from the negative one. These frame choices are possible at the fixed pairing because any ordered complementary pair can be realized by a basis of specified determinant by scaling one generator, and the basis lifts with specified determinant to the full exponent. The two averages in $A_k$ stay fixed: for each sign the set of siblings is unchanged. The unaveraged negative term also stays fixed. At the positive final edge, after all smaller operators, the remaining value is exactly the expression of the induction hypothesis on the transported smaller frames. Indeed the prime-to-$t_k$ quotient transports all smaller lines and their complete sibling sets bijectively. The graph bound for $t_k$ realizes both distinct values furnished by induction, even after omitting a reverse or forbidden edge. This proves nonconstancy, since the coefficient of the positive term is a unit.

Finally at $j$ vary the last positive edge by inertia as in Section 4. The $A_j$ average is fixed and the just-proved nonconstancy distinguishes two siblings. Thus the separated relation is impossible. This proves independence for the entire box. Section 5 applies by taking the local multiplier at each $t_k$ independently. For isolation and distinctness replace $t^a$ in its bounds by $\prod_k t_k^{a_k}$. Each ideal still has only one side above each split prime, so $J\bar J'$ rational principal still forces equality. 

The complete moments here are paired with the specified $Y$ and include all the actual line contributions. The full class sum over discriminant $-w$ also contains the center and the sources outside this path. Their combined contribution remains uncontrolled.
