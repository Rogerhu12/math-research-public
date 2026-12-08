# R1446 — 原行倾斜积分的有限首变化阶

**状态：已证明（本文明确陈述的中间结论）；主目标尚未完成。**

完整原稿见 [来源笔记](../notes/2026-12-08-finite-nonflatness-of-the-actual-angular-integral-near-the-original-coefficient-225-row.md)。以下保留全部证明正文。

# Finite nonflatness of the actual angular integral near the original coefficient-225 row

Let $K=\mathbf Q(\delta)$ with $\delta^2=-3$, let $B=K+jK$ with $j^2=-1$ and $ja=\bar a j$, and put $\omega=(-1+\delta)/2$. Use the original vector $f$ in the definite transfer of $\operatorname{AI}_K(\theta_{225}\Omega^{-1})$, where $\Omega$ is the quartic dyadic character satisfying $\Omega^2=\chi_{-8}\circ N_{K/\mathbf Q}$. It has the full old character $\Omega^{-1}$, including the positive ternary uniformizer, the trivial quinary character and the spherical vectors at the remaining finite places. Its primitive factors are $E_{225}$ and $E_{-1800}$. We keep their original order. See [the corrected quartic transfer](../notes/2026-12-08-the-quartic-dyadic-tests-on-the-algebra-ramified-at-three-and-the-two-ordinary-genus-fields.md) and [the tilted apartment](../notes/2026-12-08-six-complete-even-toric-projections-and-the-two-endpoint-masses-on-a-tilted-quadratic-apartment.md).

Fix a sufficiently large inert $p$. Write $t$ for the original coordinate $N_{K_p/\mathbf Q_p}(t)=-1$, and $\mu$ for the stabilized distribution at the original spherical vertex $o$, with $\alpha^2=-p$. Its mass on a depth-$r$ shadow with last vertex $v$ is $\alpha^{-r}(f(v)-\alpha^{-1}f(\widehat v))$. The physical first integral is $M_0=\int 2\log_p(t)\,d\mu(t)$. Multiplying the entire vector by a single nonzero algebraic number has the same effect on $M_0$. For an element $g$ sufficiently near the projective identity define $M(g)=\int 2\log_p(g\cdot t)\,d\mu(t)$. When $g$ is a rational quaternion whose study component acts as a maximal-order unit, this is the actual arithmetic translate with the away-from-$p$ inverse of $g$, up to reversing $g$ if the opposite action convention is used. The marked root and its predecessors are unchanged by this identification.

## A coefficient normalization independent of the study prime

Set $L=K(i)$, $i^2=-1$. The good Hecke eigenvalues lie in $L$: at split primes the two unitary CM eigenvalues before normalization are the two arithmetic eigenvalues in $K$ multiplied by inverse fourth roots of unity, and at inert primes the trace vanishes. More precisely, with the arithmetic weight-two Hecke normalization they are $\varphi_{225}(\mathfrak l)\Omega(\mathfrak l)^{-1}$ and its complex conjugate. All the finite old right characters take values in $L$. At a fixed sufficiently deep old level the class functions and all the Hecke operators are defined over $\mathbf Q$. The entire toric eigenline is therefore defined over $L$: impose the good Hecke eigenvalues and the old torus equations on class functions, intersecting finitely many conjugate level groups if necessary. Strong multiplicity one and local toric multiplicity one give the line over $\mathbf C$; scalar extension of the rational equations gives the stated descent. The full nonsplit torus at $3$ is among these equations. One can also take the union over old levels for this argument, since the original line already occurs at finite level.

Let $\tau$ fix $K$ and send $i$ to $-i$, and let $c$ be complex conjugation on $L$. Write $\chi=\chi_{-8}\circ\operatorname{nrd}$ on the quaternionic class functions. The semilinear operations
$$
                     S_\tau f=\chi\,\tau f,\qquad
                     S_c f=R(j^{\mathrm{old}})c f
$$
preserve the line. Indeed $\tau$ changes the inducing character by $\Omega^2=\chi_{-8}\circ N$; twisting back also changes the inverse quartic right character back at every old place. The good finite eigenvalues are real so $c$ keeps their system; right translation by the normalizer $j$ changes the conjugated old toric characters back to the original ones. Away from the old places $j$ is a maximal-order unit. The center is trivial, $j^2=-1$, and $\operatorname{nrd}(j)=1$. Hence both semilinear operators square to one and commute, including on the ramified toric sign. Hilbert 90 for $L/\mathbf Q$ gives a simultaneous fixed generator. Clear the denominators of its finite old table by a single rational integer. We use that generator throughout.

By the norm-genus sign in the original comparison, $f(v)=0$ at odd-depth study vertices. The root value is zero by the primitive $E_{225}$ central factor. At every even-depth vertex choose an adelic representative trivial outside $p$, with $p$-determinant of even valuation. Its $\chi$ value is $+1$, since $\chi_{-8,p}$ is unramified. Thus every even vertex value is in $\mathcal O_K$. All masses of $\mu$ belong to $K_p$: when $r$ is even only the power $\alpha^{-r}$ contributes and when $r$ is odd only $\alpha^{-r-1}$ contributes. In particular every first shadow has zero mass, and so does the entire boundary. On the physical circle rational $j$ preserves the root and acts by $t\mapsto-1/t$. Left rational invariance and the second descent equation therefore give $\bar\mu=j_*\mu$, with the bar now the nontrivial local automorphism of $K_p$. This last statement uses the $K$-values of every even vertex; no choice of a place of $L$ over an inert study prime is required. The rational normalizing elements $\omega,\delta$ give actual invariance under $t\mapsto\omega^{\pm2}t$ and $t\mapsto-t$: the product of the old toric character values on each is one, and their good components away from the study place are spherical units. These two rotations generate $\mu_6$.

## The first possible angular degree and its coefficient

For each integer $n$ set $J_n=\int t^n\,d\mu$. Then $J_0=0$, $J_n=0$ unless $6\mid n$, and every $J_n$ lies in $\mathbf Z_p$. The rationality follows because $\bar t=-1/t$ and $\bar\mu=j_*\mu$, so the two inversions and the two signs cancel. For integrality use successively finer locally constant approximations to $t^n$: the first shadows have mass zero, and the difference on a depth-$r$ shadow from its parent's sample has valuation at least $r-1$ for $r\ge2$, for both signs of $n$. The cost of its mass is at most $\lceil r/2\rceil$. The resulting errors are integral and tend to zero with $r$, uniformly in the integer $n$.

The following detection argument also explains exactly which angular components occur. Write $e=p+1$, $t=t_*\lambda\gamma^s$ with $\lambda\in\mu_e$ and $s\in\mathbf Z_p$. For each residue $a\bmod e$ form the Amice transform
$$
                      F_a(T)=\int\lambda^a(1+T)^s\,d\mu.
$$
The distribution has order at most $1/2$, so this transform is analytic on the open unit disk (equivalently its Mahler coefficients have at most polynomial growth). It vanishes for $6\nmid a$ by the rotations above. For $n\equiv a\bmod e$ one has $J_n=t_*^nF_a(\gamma^n-1)$. If all positive $J_{6k}$ were zero, use the positive integers $n=a+e p^r$ in each remaining residue, with $0\le a<e$. Their distinct arguments accumulate at the interior point $\gamma^a-1$, giving $F_a=0$. Evaluating every $F_a$ at all $p$-power roots minus one and using finite Fourier inversion would give zero on every shadow. The arithmetic distribution is nonzero, as is also shown quantitatively below. This proves the needed detection by Laurent monomials in the locally analytic topology without inferring convergence of distributions merely from uniform convergence of tests.

Put $h=9\delta+j y_0$, $y_0=2-9\delta$, and take the local analytic arc $g(z)=1+zh$ at $z=0$ in $\mathbf Q_p$. Its scalar multiples give the same projective action. For $g=x+jy$ with $x$ a unit and $v_p(y)>0$ the convention $t\mapsto(y+\bar x t)/(x-\bar y t)$ gives the exact formula
$$
 M(g)-M_0=
 2\sum_{k\ge1}\frac{(\bar y/x)^{6k}J_{6k}-
                            (y/\bar x)^{6k}J_{-6k}}{6k}.               \tag{1}
$$
Factor the numerator by $\bar x t$ and the denominator by $x$. The constant logarithm integrates to zero. Both remaining logarithmic series converge locally analytically, and the moment bounds justify termwise integration. If $k_0$ is the first $k\ge1$ for which $(J_{6k},J_{-6k})\ne(0,0)$, the coefficient of $z^{6k_0}$ is
$$
 a_*=\frac{2}{6k_0}
       \left(\bar y_0^{\,6k_0}J_{6k_0}
                         -y_0^{\,6k_0}J_{-6k_0}\right)\ne0.           \tag{2}
$$
Indeed the two moments are rational over $\mathbf Q_p$, while $y_0/\bar y_0$ has norm one and is not a root of unity (its numerator and denominator have different valuations at a split prime dividing $247$). No positive power of this ratio can belong to $\mathbf Q_p$, since such a power would equal its inverse. Thus the numerical tilted integral is nonconstant at the original vertex with exact first degree $6k_0$. For sufficiently large $v_p(z)$ one has
$$
                   v_p(M(g(z))-M_0)=6k_0 v_p(z)+v_p(a_*).             \tag{3}
$$
Without any depth threshold other than $v_p(z)\ge1$ equation (1) already gives $v_p(M(g(z))-M_0)\ge6v_p(z)$ for sufficiently large study primes, since $6(k-1)\ge v_p(6k)$ for all $k\ge1$.

## A cutoff on the original two-sphere

The cutoff uses the fixed tame quaternionic table. At a sufficiently small fixed old level let $W=|f|^2$ as a complex function on the finite class set. Its projection onto the one-dimensional automorphic characters is the average on each reduced-norm component, with the usual stabilizer weights. This follows from the identification of such characters as characters of reduced norm and finite Fourier inversion on the norm class group. The average on the identity component is positive. For example the injectivity of restriction of the even tensor space in the tilted calculation gives a nonzero value of this very $f$ on an even study vertex at any one allowed inert prime. That vertex has square norm class; the central rational idele scalars have already been quotiented, so every norm component has exponent at most two. This establishes positivity on the fixed component once for all. Equivalently one may use the nonzero even-conductor primitive toric periods of the original vector.

Sum $W$ over the primitive $p$-sphere of radius two. The character contribution at $o$ is $p(p+1)$ times this positive fixed average. At every good $p$ each cuspidal constituent in the fixed weight-two definite space has eigenvalue $a_p^2-(p+1)$ for this unnormalized sphere, with $|a_p|\le2\sqrt p$ by Jacquet–Langlands and the weight-two Ramanujan bound, as in [the fixed-level second-sphere estimate](../notes/2026-12-08-a-positive-proportion-of-the-second-hamilton-sphere-and-the-closure-of-the-neighbour-tests.md). There are finitely many constituents, and the Hecke operators diagonalize unitarily in the fixed finite space. Thus the total remaining value is $O_f(p)$. For all sufficiently large inert $p$ there is a depth-two vertex $v$ with $f(v)\ne0$. All nonzero values in the fixed integral table are units after omitting a fixed finite set of rational primes. In particular the six first-direction rotations of this $v$ have equal mass $-f(v)/p$, of valuation $-1$.

For the elementary bound normalize $t$ by the fixed origin $t_*$ and put $x=t/t_*$. Choose the first digit $a\in\mu_e$ of this vertex. Then
$$
                   S(t)=\frac{x^e-1}{p\delta}
$$
takes integral values; its reduction lies in $\mathbf F_p$ since $(x^e-1)/p$ is trace zero modulo $p$. In a fixed first direction its reduction is an affine bijective second-digit coordinate. Indeed $x=\lambda\gamma^s$ gives $\overline{S}=\overline{e(\gamma-1)/(p\delta)}\,\bar s$, with the displayed coefficient nonzero. Let $b$ be the residue corresponding to $v$, lifted to $\mathbf Z_p$. The polynomial
$$
 P(t)=\left(\frac6e\sum_{h=0}^{e/6-1}(x/a)^{6h}\right)
                          \big(1-(S(t)-b)^{p-1}\big)                   \tag{4}
$$
reduces to the indicator of the six depth-two vertices on the whole physical circle. Its degree is $ep-6$, and all its powers have exponents divisible by six.

Although the coefficients of $S$ have a denominator, two-sphere sampling computes the integral of (4) modulo $\mathcal O_{K,p}$. On depth two the pointwise discrepancy from the indicator is in $p\mathcal O_{K,p}$, against masses in $p^{-1}\mathcal O_{K,p}$. At the next refinement choose representatives in each parent of the form $t_2(1+p^2\delta u+O(p^3))$, where $u$ runs over all residues of $\mathbf F_p$, with the same center $t_2$ as its previous sample. Modulo $p^2$ the changes in $P$ then have the form $p C u$ with $C$ constant in that parent. This follows by Taylor expansion in the integral variable $S$ and the unit variable $x$; the changes of $x$ are already zero modulo $p^2$. The $p$ child masses are all the same, $-p^{-2}f(\widehat v_3)$, since the child values themselves are zero. Summing $u$ gives zero in $\mathbf F_p$, so this potentially nonintegral correction is integral. At any depth $r\ge4$ the change of the sample of $P$ has valuation at least $r-2$, its mass costs at most $\lceil r/2\rceil$, and $r-2-\lceil r/2\rceil\ge0$ tends to infinity. The sampling assertion follows. In particular $\int P\,d\mu$ has valuation exactly $-1$. Some moment of positive degree in (4) must be nonzero, proving the uniform bound
$$
                             6k_0\le p(p+1)-6.                          \tag{5}
$$

There is a refinement using the same two-sphere. In the fixed first direction $a$ write $f_s=f(v_{a,s})$, $s=0,\ldots,p-1$ the coordinate above, and $G(Z)=\sum_s f_sZ^s$. Its coefficients belong to $\mathcal O_K$ and their complex absolute values are bounded by one fixed number $C\ge1$. Its value at $1$ is zero: the sum over these $p$ children is $-f(o)$ by $T_p f=0$. Some $f_s$ is nonzero. Since $K\cap\mathbf Q(\zeta_p)=\mathbf Q$, $G(\zeta_p)\ne0$: divisibility by $\Phi_p$ would force all the coefficients equal, and their sum zero would force them all zero.

Write $\pi=\zeta_p-1$ and $r_0=v_{\pi}G(\zeta_p)$, normalized by $v_\pi(\pi)=1$. There is just one place over $p$ in $K(\zeta_p)$, of residual degree two. Thus its absolute integer norm is divisible by $p^{2r_0}$. The archimedean norm is $\prod_{u=1}^{p-1}|G(\zeta_p^u)|^2$, since the second set of embeddings is complex conjugate to the first. Parseval and the geometric-arithmetic mean inequality give
$$
      p^{2r_0}\le\left(\frac{C^2p^2}{p-1}\right)^{p-1}.
$$
In particular $r_0<p-1$ for sufficiently large $p$. Expand at $Z=1$ with integral coefficients $c_j=\sum_s\binom{s}{j}f_s$. A coefficient divisible by $p$ contributes at least $p-1+j$ to the $\pi$-valuation; the first $j<p-1$ with $c_j$ a unit contributes $j$, and all the other contributions have strictly larger valuation. Consequently this first $j$ exists and is exactly $r_0$. For $j<p$, the polynomials $\binom{s}{j}$ give a triangular change of basis with unit diagonal relative to the powers after multiplying by $j!$. Therefore the first nonzero mod-$p$ ordinary moment in this direction is also $j=r_0$. The same is true with $s$ replaced by any invertible affine change of its reduction, including $S$.

In (4) retain the first factor and use $S^{r_0}$ as the second. The same third-sphere cancellation and tail estimate apply. The contribution of the six directions at depth two is now nonzero after multiplying by $p$ and reducing, since their moment sums coincide, the other directions contribute zero, and $p>3$. This gives
$$
 6k_0\le e(r_0+1)-6\le \left(\frac12+O_f(1/\log p)\right)p^2.         \tag{6}
$$
This concerns the first change of the numerical integral under the tilted motion. The value $M_0$ at its center can still vanish: (3), (5) and (6) then give the precise finite order of vanishing of this additional one-variable function up to the indicated bound, without deciding that of the original principal signed series.
