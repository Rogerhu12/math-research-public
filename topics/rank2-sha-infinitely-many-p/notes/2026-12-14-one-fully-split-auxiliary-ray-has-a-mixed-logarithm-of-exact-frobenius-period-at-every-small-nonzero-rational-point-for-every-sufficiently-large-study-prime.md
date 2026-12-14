# One fully split auxiliary ray has a mixed logarithm of exact Frobenius period at every small nonzero rational point for every sufficiently large study prime

Fix $E:y^2=x^3+225$, $K=\mathbf Q(\sqrt{-3})$ and the primitive CM function $g$ of [R3406](2026-12-14-the-fixed-simple-pole-cm-source-has-full-additive-spectrum-at-almost-every-auxiliary-conductor-and-the-translated-mixed-logarithms-span-the-whole-two-axis-subspace.md). It has $D=|(\mathcal O_K/f)^\times|$ simple poles at torsion of fixed order, where $(f)$ is the old conductor. Fix any free rank-two subgroup $\Lambda\subset E(\mathbf Q)$ and use the Néron–Tate height $\hat h$. For a split good auxiliary prime $q=\mathfrak q\bar{\mathfrak q}$ write its two coordinate groups $E[\mathfrak q],E[\bar{\mathfrak q}]$ additively as $\mathbf F_q$ using the CM markings. Given $p^a\mid q-1$ and a surjection $\ell:\mathbf F_q^\times\to\mathbf Z/p^a$, define, with $R(x,y)$ the point in this grid,
$$
 W_q(P)=\sum_{x,y\ne0}\ell(x)\ell(y)\,g(P+R(x,y)),
 \qquad U_q(P)=\sum_{x,y\ne0}g(P+R(x,y)).
 \tag{1}
$$
The first is a well-defined class modulo $p^a$ at the places of integrality. The second is an algebraic number. Fix a positive even integer $h$ divisible by the Galois degree of a field of definition of $g$, its primitive old torsion and the CM endomorphisms. At good unramified $p$ write $\sigma$ for arithmetic Frobenius to the $h$th power on the unramified local coefficients.

**Theorem.** Fix $0<\eta<1/9$. For every sufficiently large rational prime $p$, ordinary or supersingular, and every $a\ge1$ there are infinitely many good rational $q$ split completely in $K(E[p^a])$ such that simultaneously for every $0\ne P\in\Lambda$ with
$$
                        \hat h(P)\le (\log p)^{1/9-\eta},
 \tag{2}
$$
the residue of $U_q(P)$ is nonzero, and
$$
 (\sigma-1)^2 W_q(P)=2uv\,U_q(P)\ \bmod p^a,\qquad
 (\sigma-1)^3 W_q(P)=0,\qquad
 p\nmid uv.
 \tag{3}
$$
Here $u,v$ are the logarithms of the two eigenvalues of $\sigma$ on the marked $q$-torsion. The Frobenius period of $W_q(P)\bmod p^j$ is exactly $p^j$ for every $1\le j\le a$. In particular each reduction is nonzero and generates $\mathbf F_{p^{hp}}$ over $\mathbf F_{p^h}$. This last field assertion concerns reduction modulo $p$. The higher-depth assertion concerns the period in the ring modulo $p^j$.

The estimates apply also to any fixed finite collection of nontorsion rational points. Neither the auxiliary primes nor their local conditions use the original Selmer dimension. The point $P$ in (1) is an actual rational point, independent of the choice of $q$.

### A uniform elliptic intersection bound

Let $k$ be an algebraically closed field of characteristic greater than three at which the fixed curve and function have good reduction. Let $P$ have order $d$ and assume $g(P)$ finite. In $\mathbf Z/d$ put
$$
 \mathcal B(P)=
 \{n:g([n^2]P)=2g([n]P)-g(P)\}.
 \tag{4}
$$
Take the equality in $\mathbf P^1$, with the right side the affine linear automorphism of $\mathbf P^1$ applied to $g([n]P)$. Thus (4) can harmlessly contain some simultaneous poles. For every integer $t\ge2$,
$$
 |\mathcal B(P)\cap(\mathcal B(P)-t)|\le D^2(4t^2+2),
 \qquad |\mathcal B(P)|\ll_D d^{3/4}.
 \tag{5}
$$

Indeed in $E^2_k$ use the two divisors of equality
$$
 \begin{split}
 C_0:\ &g(Y)=2g(X)-g(P),\\
 C_t:\ &g(Y+[2t]X+[t^2]P)=2g(X+[t]P)-g(P).
 \end{split}
 \tag{6}
$$
A component of $C_0$ projects nonconstantly to both factors since $g$ is finite. On its smooth normalization the maps $x,y$ to $E$ have equal positive degrees $e$ by the first equality. If this were also a component of $C_t$, the second equality would give $\deg(y+[2t]x)=e$. The square root of the degree of a map from this curve to $E$ is a seminorm modulo constant maps. To see this, the theorem of the square for the symmetric divisor $(0)$ gives the parallelogram law, multiplication by an integer gives its square on degrees, and nonnegativity then gives Cauchy–Schwarz on the span of $x,y$. These statements allow inseparable maps. Therefore
$$
 \sqrt{\deg(y+[2t]x)}\ge 2t\sqrt{\deg x}-\sqrt{\deg y}
 =(2t-1)\sqrt e>\sqrt e.
$$
There is no common component. Write $F_x,F_y,F_{y+2tx}$ for the respective fiber classes. Pulling back the diagonal on $\mathbf P^1\times\mathbf P^1$ shows that the two divisor classes are numerically $D(F_x+F_y)$ and $D(F_x+F_{y+2tx})$. The intersections of the third fiber with the first two are $1,4t^2$, including scheme multiplicities. The total intersection is $D^2(4t^2+2)$. The points $([n]P,[n^2]P)$ for the common residues are distinct by their first coordinates. This proves the first bound.

For $J\ge2$ consider the $J$ translates $\mathcal B(P)+2i$ for $1\le i\le J$. Cauchy–Schwarz for their incidence function together with the first bound gives, with $B=|\mathcal B(P)|$,
$$
              J^2 B^2\le d\big(JB+O(D^2J^4)\big).
$$
Taking $J$ of order $d^{1/4}$ proves the second bound, also for bounded $d$ after increasing the fixed constant. Consequently the proportion of units modulo $d$ in (4) is at most
$$
                  O_D(d^{-1/4}\log\log(3d)),
 \tag{7}
$$
by the classical elementary totient bound. The estimate uses no choice of representatives and holds uniformly in the special fiber, the point and its order.

### One rational integer acting on all the small points

For a rational nontorsion point let $d_P$ denote its reduction order at $p$. If $[d_P]P$ reduces to the identity then its rational $x$-coordinate has negative $p$-adic valuation at a good integral model. Hence
$$
   \log p\le h(x([d_P]P))\le 2d_P^2\hat h(P)+O_E(1).
 \tag{8}
$$
We use here the fixed-model bounded difference between the naive and canonical heights. For all sufficiently large $p$, the group $E(\mathbf F_p)$ has order prime to $p$. The point $(0,15)$ has order three, so the group order is a multiple of three at good $p>3$. The Hasse interval contains no positive multiple of $p$ except $p$ itself for large $p$, and that value is excluded. Reduction orders of points in (2) tend uniformly to infinity by (8); none is an old pole or has the order of an old pole.

Put $T=(\log p)^{1/9-\eta}$. There are $O_\Lambda(1+T)$ lattice points of height at most $T$. Take $d$ to be the least common multiple of their reduction orders, so $d$ divides the exponent of $E(\mathbf F_p)$ and $p\nmid d$. Units modulo $d$ project uniformly to units modulo each $d_P$. Combining (7), (8) and $\log\log(3d_P)\ll\log\log p$ shows that the proportion of units bad for at least one of the points is
$$
       O_{E,\Lambda}\left(T^{9/8}(\log p)^{-1/8}\log\log p\right)=o(1).
 \tag{9}
$$
Choose a single unit $m\bmod d$ in the complement. For each point in (2) the expression
$$
  C_m(P)=g([m^2]P)-2g([m]P)+g(P)
 \tag{10}
$$
on the special fiber is finite and nonzero; all its arguments have exact order $d_P$. The same reasoning with only (7) proves the assertion for any fixed finite collection of nontorsion points. In particular the argument does not impose a relation on their individual reduction orders.

### Realizing (10) by auxiliary primes

Write $O=\mathcal O_K$. Choose the integer lift of $m$ coprime to $f$. Since $p\nmid df$, take a ray residue $u_0$ with
$$
       u_0\equiv m\bmod dfO,\qquad
       u_0\equiv\epsilon(m)^{-1}\bmod p^a O.
 \tag{11}
$$
At a degree-one prime $\mathfrak q$ in this ray class choose its generator $\lambda\equiv u_0\bmod dfp^a O$; $K$ has class number one. Write $q=\lambda\bar\lambda$. Then $\psi(\mathfrak q)=\epsilon(\lambda)\lambda\equiv1\bmod p^aO$, with the same property at the conjugate prime. The rational prime $q$ splits completely on $E[p^a]$ and $p^a\mid q-1$. On all the marked reductions $[\lambda]$ and $[\bar\lambda]$ act as $[m]$, while $[q]$ acts as $[m^2]$.

One may simultaneously impose that the two Frobenius logarithms are units. If $p$ splits in $K$, let $\pi_p,\bar\pi_p$ be the two CM Frobenius numbers at $p$. Their divisors are the distinct primes above $p$. Over $K(\mu_p)$ their Kummer classes are independent modulo $p$ by these two valuations, since the cyclotomic ramification index divides $p-1$. Adjoin both $p$th roots. Over $K$ the commutator contains the entire two-dimensional translation group, since the nontrivial cyclotomic action on it is scalar. The intersection with the abelian ray field of (11) is precisely $K(\mu_p)$, which lies in the latter. The prescribed ray class is trivial on $\mu_p$. Chebotarev therefore permits nonidentity translations in both coordinates at the same $\mathfrak q$, giving nonzero discrete logarithms modulo $p$ of $\pi_p,\bar\pi_p$ in $\mathbf F_q$. Residues of $\pi_p$ at the two conjugate primes give the same pair under the common rational labeling, up to interchange. If $p$ is inert, the rational Frobenius squared is $[-p]$ since $a_p=0$. Use the one-dimensional Kummer extension for $p^{1/p}$ by the identical argument. Degree-one primes of $K$ in the Chebotarev class give infinitely many rational split $q$. In either case the fixed $h$ is a $p$-unit for large $p$, so the two logarithms for $\sigma$ are nonzero mod $p$. This imposes the claimed unit conditions without changing (11).

For any $\beta\in O$ prime to the old conductor, the distribution formula for the simple-pole kernel and reindexing its old weights give the meromorphic identity
$$
 \sum_{R\in E[\beta]}g(Z+R)=\beta\epsilon(\beta)\,g([\beta]Z).
 \tag{12}
$$
Indeed the sum for $E_1^*$ itself equals $\beta E_1^*(\beta z)$, by lattice distribution and homogeneity; reindex $t\mapsto \beta t\bmod f$ in (1) of R3406. Excluding the two axes in (1) now gives
$$
 U_q(P)=q\epsilon(q)g([q]P)
      -\psi(\mathfrak q)g([\lambda]P)
      -\psi(\bar{\mathfrak q})g([\bar\lambda]P)+g(P).
 \tag{13}
$$
Each multiplier in front of $g$ reduces to $1$ by (11). The auxiliary primes may be taken prime to $dfp$; since each $P$ has reduction order tending uniformly to infinity and this order is prime to $q$, no summand in (1) meets an old pole in the special fiber. Equation (13) reduces to (10), proving the unit assertion.

### The full integral Frobenius period

All the indicated torsion samples are unramified at $p$, so the chosen arithmetic Frobenius acts on the points and on their integral evaluations. It fixes $P$, the coefficients of $g$, and the integer logarithm weights. Let $W_x,W_y$ be the two sums with only the indicated single log on the same doubly punctured grid. The two eigenvalues of $\sigma$ on that grid act by multiplying its coordinates, with logarithms $u,v$. Reindexing gives identities modulo $p^a$,
$$
 \begin{split}
 \sigma W_q&=W_q-uW_y-vW_x+uv U_q,\\
 \sigma W_x&=W_x-u U_q,\qquad
 \sigma W_y=W_y-v U_q,\qquad \sigma U_q=U_q .
 \end{split}
$$
This proves (3). For $j\le a$, if $\sigma^k W_q=W_q\bmod p^j$, applying $\sigma-1$ and using the nilpotence of degree three shows that $2kuvU_q=0\bmod p^j$. Hence $p^j\mid k$. Conversely $\sigma^{p^j}$ fixes $W_q\bmod p^j$ by the binomial expansion and odd $p$. At $j=1$ this also proves the asserted degree over the fixed base residue field.

At the original unshifted alignment the zeroth moment is a product of omitted Euler factors times $g(0)=0$. Its two quadratic Frobenius differences therefore vanish. The nonzero second difference in (3) identifies an arithmetic contribution specific to genuine point translations. The bounds above give a simultaneous nonvanishing input on a growing set of rational points. Comparing that contribution to the unshifted mixed angle, which is the one tied to the ordinary Tate–Shafarevich group, remains necessary.
