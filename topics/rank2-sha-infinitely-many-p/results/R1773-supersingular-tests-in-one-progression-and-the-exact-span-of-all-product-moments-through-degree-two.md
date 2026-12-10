# R1773 — Supersingular tests in one progression and the exact span of all product moments through degree two

**状态：已证明（本文明确陈述的中间结论）；主目标尚未完成。**

完整原稿见 [来源笔记](../notes/2026-12-10-supersingular-tests-in-one-progression-and-the-exact-span-of-all-product-moments-through-degree-two.md)。以下保留全部证明正文。

# Supersingular tests in one progression and the exact span of all product moments through degree two

Take $F=\mathbf Q(\sqrt{-11})$, $K=\mathbf Q(\sqrt{-3})$ and the marked map $f:X\to E$, $E:y^2=x^3+225$ and $f(x)=0$ as in [the split Cartan tower](../notes/2026-12-10-a-geometrically-connected-split-cartan-tower-and-the-exact-density-of-lifts-of-one-rational-cm-point.md). Use a good conductor prime $q$ split in $F$ and inert in $K$, $m=q-1$, and $M\mid m$ containing the entire powers in $m$ of its prime divisors, all sufficiently large. Write $d,e$ for the parts supported on $M$ of the two integral orbit denominators in that theorem.

In the rational prime progression conditions
$$
                 \ell\text{ inert in }F,K,\qquad
                              \ell\equiv -1\bmod M                 \tag{1}
$$
the relative natural densities of the lifts of the distinguished CM point $x_0$ to $Z_1$ and to $Z_2$ **over $\mathbf F_{\ell^2}$** are respectively
$$
                              \boxed{\quad d^{-1},\qquad (de)^{-1}.\quad}   \tag{2}
$$
In either test one just evaluates the indicated weighted $q$-neighbor sums from the single supersingular marked center at $\ell$ and checks divisibility by $M$ in $E(\mathbf F_{\ell^2})$. Only finitely many primes need to be omitted for the fixed data. In particular (1) does not require a splitting condition in any Kummer field or even in the ring class field over $\mathbf Q$.

## The square of a reflection

Write $H=F[q]$ and $B=H(E[M])$. A rational Frobenius $g$ at any prime in (1) has image of order two on $H$ since it is a reflection. Also $a_\ell(E)=0$ and $\ell\equiv-1\bmod M$, so on $E[M]$ this image has square one and has a free rank-one space of each sign. Consequently $g^2$ acts trivially on $B$. The projective marking over the chosen pair of horizontal lines and the $M$-torsion are defined over $\mathbf F_{\ell^2}$.

Use the subgroups $W$ of $E(H)/M$ generated successively by $A_1(y)$ and by both $A_1(y),A_2(y)$ as in the tower theorem. Their orders are $d,de$. They are stable under any reflection, and over $B$ the Kummer translation image for each is the full group
$$
                                L=\operatorname{Hom}(W,E[M]).
$$
The corresponding division field is Galois over $\mathbf Q$. Fix the restriction $g_0$ of $g$ to $B$ satisfying (1), and choose one lift $g_*$ to this division field. Conjugation by $g_*$ on $L$ is the natural action of $g_0$. As $u$ varies through $L$, the squares of $u g_*$ in additive notation are
$$
                              g_*^2+(1+g_0)u .
$$
Here $g_*^2$ is invariant, and $1+g_0$ surjects onto the invariant subgroup since $M$ is odd. Hence the squares are uniform on $L^{g_0}$. This group has order $|W|$. Indeed $W$ decomposes into two signs, and an equivariant map from either sign lands in one free copy of $\mathbf Z/M$, so the number of choices is the order of that sign.

The required reduction lifts exist precisely when the Frobenius square has zero translation. By the fiber equations this just asks that the weighted sums for the given layer and all earlier layers be divisible by $M$. The condition is independent of the choice of prime over $\ell$ by normality. The count is constant on every admissible $g_0$ and the conditions in (1) are determined on $B$. This proves (2) by Chebotarev.

## A fixed graph and all squarefree products

Now fix $\ell$ inert in both fields and a sufficiently large $p\mid\ell+1$. Let $k=\mathbf F_p$ and use primes $q$ split in $F$, inert in $K$, with $q\equiv1\bmod p$, away from the old level. The reduction of $x$ is supersingular because $\ell$ is inert in $F$. Let $\mathcal S$ be the set of geometric supersingular points of $X$ at $\ell$ and $V=k[\mathcal S]$. They are all defined over $\mathbf F_{\ell^2}$. Indeed a supersingular elliptic curve has a model over $\mathbf F_{\ell^2}$ with scalar Frobenius $-\ell$, which preserves the projective markings. Let $T_r$ denote the Hecke operator of summing over cyclic $r$-isogenies on $V$ for any prime $r$ prime to the old level and $\ell$. Evaluation on vertices gives
$$
           \Phi:V\longrightarrow E(\mathbf F_{\ell^2})/p,\qquad
           [y]\longmapsto f(y)\bmod p .
$$
The map kills $(T_r-a_r(E))V$ by the Hecke relation and the fixed cusp normalization. Write $v_x=[\bar x]$.

For a finite set $J$ of the allowed primes take a downward line at each prime, transporting the old markings and quotienting at all of them. Label the downward lines at $q$ cyclically by $i_q\bmod q-1$ using the split Cartan. Write $v_J(\mathbf i)\in V$ for the resulting vertex after reduction. Define
$$
          W_{J,\alpha}=\sum_{\mathbf i}
                 \Big(\prod_{q\in J}i_q^{\alpha_q}\Big)v_J(\mathbf i),
                 \qquad \alpha_q\ge0,\qquad |\alpha|\le2 .
$$
The exponents here denote ordinary powers, with exponent zero giving the constant one. These moments span exactly the same space as the binomial moments of the same degrees. We can also use the moments of single cyclic quotients at every slope, by expanding the first and second powers of the linear forms in the $i_q$ and polarizing. All vertices come from the corresponding ring class orbits, by class number one and the product of the local split Cartan quotients. The prime of $F$ over $\ell$ is principal generated by the rational integer $\ell$, hence splits completely in those ring class fields.

The exact span of these $W_{J,\alpha}$ is generated by
$$
 v_x,\quad W_{\{q\},1},\quad W_{\{q\},2},
                  \quad W_{\{q,r\},(1,1)}\quad(q\ne r),               \tag{3}
$$
together with products of $T_u-2$ on each displayed vector for pairwise distinct allowed $u$ disjoint from its indicated support. In the quotient by
$$
                 \mathcal I=\sum_{r\nmid \ell N}
                                   (T_r-a_r(E)) V
$$
with $r$ ranging over primes away from $\ell$ and the old level $N$, just the images of (3) suffice. On applying $\Phi$ even the first vector in (3) disappears.

Indeed, add a prime $u$ of exponent zero. Among all $u$-neighbors the two horizontal neighbors return to the original center before the other quotients by class number one. They translate the other labels by opposite vectors $\mathbf b,-\mathbf b$. These vectors are the ratios of a generator of the prime above $u$ to its conjugate in the split residue factors at the other primes, in cyclic coordinates. This follows by commuting the coprime isogenies and using the inducing endomorphism on the source torsion. It holds on the geometric graph after reduction. If $h(\mathbf i)$ is the monomial of the moment at $J$, then
$$
           h(\mathbf i+\mathbf b)+h(\mathbf i-\mathbf b)
                       =2h(\mathbf i)+2h_2(\mathbf b),
$$
where $h_2$ is its homogeneous degree-two part. Therefore
$$
   W_{J\cup\{u\},(\alpha,0)}
      =(T_u-2)W_{J,\alpha}-2h_2(\mathbf b)W_{J,0}.                    \tag{4}
$$
This includes the empty support. Induction proves the containment in the claimed span. Reading the identity in the other direction proves the reverse containment since the correction has zero degree and every applied prime is fresh. The resulting quotient assertion follows from $a_u(E)=0$. In particular at $\Phi$ the unweighted factors act by $-2$ and the correction vanishes.

## A quantitative vertex criterion

Write $\mathcal W$ for the span of (3) and $\deg(f)=D$. If
$$
          \#\{y\in\mathcal S:[y]\in\mathcal W+\mathcal I\}
                        >D\left(\frac{\ell+1}{p}\right)^2,             \tag{5}
$$
then $\gamma_p$ is a unit. In particular the original usual primary at this prime is finite.

To prove the assertion assume $\gamma_p\equiv0\bmod p$. By [simultaneous square divisibility](../notes/2026-12-10-one-integral-split-scalar-and-simultaneous-square-divisibility-of-all-tame-traces.md), all first and second moments of the actual points at every slope vanish modulo $p$ upstairs. The norm terms are zero. Reducing at the fixed split prime of each ring class field gives vanishing of $\Phi$ on (3) by polarization. Consequently every vertex counted in (5) maps into $pE(\mathbf F_{\ell^2})$. But Frobenius squared acts by $-\ell$ on $E$, so $E(\mathbf F_{\ell^2})=E[\ell+1]$ and the number of such possible images is $((\ell+1)/p)^2$. Each has at most $D$ geometric preimages for the fixed nonconstant reduction of $f$. This contradicts (5).

There are infinitely many pairs $\ell,p$ in this setting with $p>\ell^{.67}$ and a fixed nontorsion rational point $P$ primitive modulo $p$ in $E(\mathbf F_\ell)$. Indeed use the shifted-prime estimate with the fixed progression for inertia in $F,K$ in [the published-bounds argument](../notes/2026-12-10-published-average-bounds-suffice-for-the-fixed-progression-and-many-conductors-per-study-prime.md). It gives $\gg Y/\log Y$ primes $\ell\le Y$ with $p\mid\ell+1$, $p>Y^{.67}$. If $P$ is a multiple of $p$ on reduction then $[(\ell+1)/p]P$ reduces to zero. All these exceptions divide denominators of the nonzero points $[n]P$ for $n\le 2Y^{.33}$. Their total logarithmic denominator height is $O(\sum n^2)=O(Y^{.99})$ by the canonical height comparison. Removing them leaves the claim. For these pairs the threshold in (5) is $O(\ell^{.66})$.

For such a primitive pair the actual values of the single-prime first moments alone span
$$
                   (\gamma_p\bmod p)\, E(\mathbf F_\ell)/p
                                \ \subset\ E(\mathbf F_{\ell^2})/p .  \tag{6}
$$
In fact the first moment is the reduction of the old rational class $\eta_p\mathcal J(l_q|_M)$ by the simultaneous split formula, up to a nonzero normalization of the cyclic labeling. Here $M$ in the row restriction denotes the old rational point plane, and $v_p(\eta_p)=v_p(\gamma_p)$. The rational rows range through all lines by [the joint denominator calculation](../notes/2026-12-10-independent-prime-divisors-of-the-same-integral-heegner-orbit-denominator.md), with $q$ inert in $K$ and split in $F$. The primitive point gives surjectivity onto the one-dimensional $E(\mathbf F_\ell)/p$, which injects into the quadratic extension quotient by the norm. This proves (6). Thus at these pairs nonvanishing from any product moment through degree two already implies nonvanishing of some single-prime first moment at the very same $\ell$. The graph containment count in (5) remains to be established on an infinite sequence.

## A single low-conductor vertex suffices on the same sequence

For infinitely many of the preceding pairs $\ell,p$ with $p>\ell^{.67}$ the following stronger assertion holds simultaneously. For every prime $r$ split in $F$, inert in $K$, above a fixed constant and at most $\ell^{.004}$, **every** downward $r$-neighbor $y$ of the old center has
$
                              \Phi([\bar y])\ne0 .
$
Here the test vertices are chosen without $p\mid r-1$. In particular it would suffice to place just one of these vertices in $\mathcal W+\mathcal I$ at infinitely many of the pairs. There are $\gg\ell^{.008}/\log\ell$ distinct such vertices for each retained $\ell$. Their distinctness also follows from the degree bound on non-CM endomorphisms below since the product of any two of these conductors is smaller than $\ell/121$.

To verify this, the points $P_r$ on the fixed curve are nontorsion for all sufficiently large $r$. Indeed the torsion in $E(F^{\rm ab})$ is finite by the class-number-one orbit calculation, $f$ is finite and the downward centers have different orders. We have
$
                                    \widehat h(P_r)\ll\log^2(2r).
$
Here are details of the height bound. The singular moduli have discriminant $-11r^2$ and are algebraic integers. In reduced form the lattice has imaginary part $\sqrt{11}r/(2a)$ with $1\le a\le\sqrt{11/3}\,r<2r$. For fixed $a$ the choices of the middle coefficient satisfy $b^2\equiv-11r^2\bmod 4a$ with $|b|\le a$. There are $O(\tau(a))$ choices, with $\tau$ the divisor function. Indeed at odd primes outside $11r$ there are at most two roots per prime power, the factor at $2$ is bounded, at $11$ a solution requires exponent at most one, and $r\mid a$ forces $a=r$ and $b\equiv0\bmod r$. The expansion of $j$ on the fundamental domain bounds the positive logarithm by $O(1+r/a)$. Summing gives $O(r\log^2(2r))$ by the divisor sum, and the class number is $r-1$ by the split conductor formula. This proves the absolute height bound for $j$. The two nonconstant maps $j$ and $f$ on the fixed curve give the stated bound for canonical height by comparison of ample heights.

For each such $r$ the point is defined over $H_r=F[r]$ of absolute degree $2(r-1)$. If any one conjugate reduces into $pE(\mathbf F_{\ell^2})$, then $[n]P_r$ with $n=(\ell+1)/p$ reduces to zero at a prime above $\ell$, since $E(\mathbf F_{\ell^2})$ has exponent $\ell+1$. Thus $\ell$ divides the absolute norm of the denominator ideal of its elliptic abscissa. This counts all conjugates without a further orbit-size factor. For $r\le Y^{.004}$ and $n\le2Y^{.33}$ the sum of the logarithms of these ideal norms is
$
             \ll\sum_{r\le Y^{.004}}r\log^2(2r)\sum_{n\le2Y^{.33}} n^2
                 \ll Y^{.998}\log^2 Y=o(Y/\log Y).
$
Hence we may remove all such exceptions in the preceding shifted-prime argument. The number of vertices follows by summing $r-1$ in the fixed prime progressions. We have not shown the required containment of a low-conductor vertex.

## A uniform obstruction to isolating a vertex before the Hecke quotient

There is a size constraint on a direct isolation argument in $V$. Fix $\varepsilon>0$. For each $\ell$ take any family $\mathcal A$ of distinct squarefree products $n>1$ of the allowed primes with
$$
                               \sum_{n\in\mathcal A} n\le\ell^{1-\varepsilon}.
$$
We use the product $n$ as an index in place of its set of prime factors. For each $n$ take a polynomial $h_n$ of total degree at most two over $k$ in the cyclic coordinates at its primes. Then, uniformly in this choice, the support size in $V$ of
$$
                     c v_x+\sum_{n\in\mathcal A}\sum_{\mathbf i}
                                       h_n(\mathbf i)v_n(\mathbf i)
$$
is at least
$$
             (1-2/p-o_\varepsilon(1))
                              \sum_{\substack{n\in\mathcal A\\h_n\ne0}}\varphi(n)
                         \qquad (\ell\to\infty).                     \tag{7}
$$
In particular such sums cannot isolate a single noncentral vertex. This assertion concerns direct linear combinations before passing to $\mathcal I$. It allows all product slopes and all the distinct-prime Hecke translates in (4) as long as their expanded supports meet the size bound.

We count coincidences on the underlying elliptic curves, so marking conditions can only reduce the count. Let $C$ be the reduction of the old CM elliptic curve, taken in its model over $\mathbf Q$ with $j=-32768$. It contains the old $\mathcal O_F$ in its endomorphism ring. Its $\ell$-Frobenius $\pi$ satisfies $\pi^2=-\ell$ and $\pi u=\bar u\pi$ for $u\in F$, since $\ell$ is inert in $F$. Thus the rational endomorphisms have basis $F+F\pi$ over $\mathbf Q$ in the sense that each has a unique expression $a+b\pi$ with $a,b\in F$. Indeed these four dimensions already attain the elliptic endomorphism dimension bound. The degree form is $N_{F/\mathbf Q}(a)+\ell N_{F/\mathbf Q}(b)$.

For an integral endomorphism $\alpha=a+b\pi$ we have $11a,11b\in\mathcal O_F$. In fact the reduced traces against $\mathcal O_F$ are integral, putting $a$ in the trace dual of $\mathcal O_F$. Then $11b\pi$ is integral, so $\ell(11b)$ is an integral endomorphism in $F$ and belongs to $\mathcal O_F$. At $\ell$ the integrality of $\ell N_{F/\mathbf Q}(11b)$ and the even valuation of the norm at the inert prime give integrality of $11b$ there as well. It follows that the number of endomorphisms outside $F$ of degree $D'$ is
$$
                         \ll_\eta (D')^{1+\eta}/\ell
                               \qquad\text{for every }\eta>0 .         \tag{8}
$$
Indeed there are $O(D'/\ell)$ choices of the nonzero lattice vector $11b$ of norm at most $121D'/\ell$, including the case of none below norm one. For each, $11a$ has prescribed norm at most $121D'$, giving $O_\eta((D')^\eta)$ choices by counting ideals and units in the fixed quadratic field. Norm zero contributes at most one.

For a pair of labeled quotients of degrees $n,n'$ write $\psi,\psi'$ for the isogenies. Include $n'=1$ for the old center. A coincidence gives an isomorphism $u$ between the targets and
$$
                               \alpha=\widehat{\psi'}u\psi
$$
has degree $nn'$. Let $d'$ be the product of primes $r$ for which $\alpha$ is divisible by $r$ in the endomorphism ring. Such primes divide both $n,n'$ by the degree and squarefreeness. Write $\beta=\alpha/d'$. At any $r\mid n/d'$ the endomorphism $\beta$ acts nontrivially on $C[r]$, since a map killing $C[r]$ factors through $[r]$. Its determinant is zero modulo $r$, so the kernel recovers the chosen line from $\psi$. The dual map recovers the lines for $r\mid n'/d'$ in the same manner. At $r\mid d'$ the map $\beta$ is invertible on $C[r]$ and carries the chosen line to the other chosen line by
$$
                              \psi'\beta=(n'/d')u\psi .
$$
Thus for fixed $d',\beta$ the number of ordered label pairs is at most $d'$.

If $\beta\in F$, any recovered kernel at a prime in $n/d'$ or $n'/d'$ would be one of the two horizontal lines, impossible for these labels. Hence $n=n'=d'$, and $\beta$ has norm one and is $\pm1$. The two labels must then be identical. For all coincidences of distinct labels we can therefore apply (8). The number for a fixed pair $n,n'$ is at most
$$
              \ll_\eta \sum_{d'\mid(n,n')} d'\,
                              (nn'/(d')^2)^{1+\eta}/\ell
                     \ll_\eta (nn')^{1+\eta}/\ell.                  \tag{9}
$$
For each $n$ the sum over $n'\in\mathcal A\cup\{1\}$ is $O_\eta(n\ell^{-\varepsilon+2\eta})$. Since there are $\varphi(n)\gg_\eta n^{1-\eta}$ labels, taking $0<3\eta<\varepsilon$ shows that only a uniformly vanishing fraction collide with any other label or the center.

Finally the labels reduce uniformly onto the product of copies of $k$ because every $q-1$ is divisible by $p$. A nonzero degree-at-most-two polynomial vanishes on at most a $2/p$ fraction of this product, by induction using the univariate root bound on the last variable and the degree bound on its leading coefficient. Every nonzero value on a noncolliding label survives in the support. This proves (7).