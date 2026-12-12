# R2736 — One fixed anticyclotomic tower and a common orbit parameter for arbitrary simultaneous split angular labels

**状态：已证明（本文明确陈述的中间结论）；主目标尚未完成。**

完整原稿见 [来源笔记](../notes/2026-12-12-one-fixed-anticyclotomic-tower-and-a-common-orbit-parameter-for-arbitrary-simultaneous-split-angular-labels.md)。以下保留全部证明正文。

# One fixed anticyclotomic tower and a common orbit parameter for arbitrary simultaneous split angular labels

In the [integral CM point realization of the whole Brandt array](../notes/2026-12-12-a-single-integral-torus-character-and-the-full-brandt-array-in-global-cm-point-reductions.md) the small norm representatives can ramify at moving places. There is another realization over a single fixed anticyclotomic ring class tower. It permits completely independent labels at any finite collection of switching primes, with a common outer CM orbit parameter. The two CM orientations of each pair must be used without ordering in this statement.

Keep the fixed definite algebra $D$ containing $K=\mathbf Q(\sqrt{-3})$ and the fixed old table and marked level. There exist fixed $F$ imaginary quadratic, $r$ an odd rational prime, and $c_0\ge1$ prime to $r$ such that all four-point divisors of the integral realization can be taken over
$$
                    H_\infty=\bigcup_n H_{c_0r^n}(F) .                    \tag{1}
$$
Here $r$ is inert in both $K,F$, and $H_c(F)$ denotes the ring class field of conductor $c$. For any squarefree product $Q$ of sufficiently large primes $q$ split in $K$ and inert in $F$, and **any** tuple $g_q\in\mathbf F_q^\times$, one norm-one rational quaternion integral away from $r$ gives the prescribed two unordered pairs at every $q$ simultaneously. These switched Jacobians, generally different as $q$ varies, retain their own fixed integral torus characters. The common quaternion has $r$-tree displacement an even integer $n$ with
$$
                 r^n\ll Q^6\log^2(2Q).                                  \tag{2}
$$
One may take the same such $n$ for all tuples at this $Q$. At each of the two fixed CM embeddings and each orientation, the resulting points at all $q\mid Q$ and all old packet labels are given by the same $r$-idele Artin translate of their respective depth-$n$ base points. The translates for the two embeddings are both specified by one vertex of a radius-$n$ sphere at $r$. All $q\mid Q$ split completely over $F$ throughout (1).

## Two unordered pairs and the determinant

Present $D=K+Kj$, with $j^2=-d_0$ and $d_0>0$ integral as in the integral realization. We may arrange that $F=\mathbf Q(j)\ne K$. Indeed replacing $j$ by $k j$ multiplies $d_0$ by $N(k)$, and a fresh rational prime split in the class-number-one field $K$ occurs as such a norm. Use the two embeddings with $u_1=0$ and with $u_2$ a nonzero rational point on $d_0+3u_2^2=s^2d_0$, $s\notin\{0,\pm1\}$. The conic is rational through $(0,1)$. Their fixed lines in the global matrix coordinates at a split prime of $K$ are
$$
        z_1^\pm=\pm\sqrt{-d_0},\qquad
        z_2^\pm=u_2\sqrt{-3}\pm s\sqrt{-d_0}.
$$
The geometric convolution proof applies unchanged with $u_1=0$: the two products of the coordinates equal $d_0$, and the ratio of the two nonzero kernel constants is $s^2$. At every indicated $q$ write $a_{i,q}^\pm$ for the two reductions. They are distinct conjugate nonsplit points on the component. The common involution
$$
                               w:z\longmapsto d_0/z
$$
exchanges the elements of each pair. Its determinant $-d_0$ is a nonsquare at every $q$ inert in $F$. Thus exactly one of the projective matrices $\operatorname{diag}(g_q,1)$ and $\operatorname{diag}(g_q,1)w$ has square determinant, and both give the required two unordered pairs $g_q\{a_{i,q}^+,a_{i,q}^-\}$. Choose the square-determinant target **independently at each prime**. This avoids any compatibility condition on the quadratic characters of the labels.

Choose a fixed $r$ inert in both distinct quadratic fields, avoiding the finitely many old bad primes, denominators and the discriminant of $D$. This is possible by quadratic Chebotarev. Both embeddings identify the unramified quadratic field $F_r$ with an integral maximal nonsplit torus stabilizing the standard vertex at $r$. Use a fixed compact open projective level at places other than $r$, sufficiently small to preserve all old marked representatives: locally include it in the intersection of their finitely many conjugated level groups. Include a small neat level, and take the maximal compact at good unmarked places. Let $\Gamma$ be the rational norm-one subgroup integral away from $r$ satisfying these projective conditions.

## A uniform even sphere with prescribed reductions

Adjoin principal projective level at every $q\mid Q$ to this last fixed level. The resulting definite set has at most a fixed constant times $\prod_{q\mid Q}|\mathrm{PGL}_2(\mathbf F_q)|\ll Q^3$ vertices. The projective masses are constant at neat level; uniformly comparable masses would give the same argument. Use the base vertex and the vertex obtained from its level markings by the chosen tuple of local targets, with all other components unchanged. They belong to the same reduced-norm class since every target has square determinant and can be represented locally by an element of determinant one.

At the fixed unramified prime $r$, the unnormalized spherical operator counting the exact radius-$n$ sphere has degree $(r+1)r^{n-1}$ for $n\ge1$. On norm characters it acts by this degree times the $n$th power of the norm-class shift. At even $n$ that shift is trivial in the projective norm quotient. Thus the norm-character contribution to the number of paths between the two displayed vertices is $\gg r^n/Q^3$. On the remaining space every eigenvalue is $O((n+1)r^{n/2})$, with an absolute constant independent of the varying level: use weight-two Jacquet–Langlands and the Ramanujan bound at the good $r$, then the nonbacktracking sphere recurrence (equivalently the two unit Satake parameters after unitary normalization). In counting measure each entry error is at most the operator norm. Use the same Brandt spectral decomposition as in the integral CM realization. Taking an even
$$
                n=6\log_r Q+2\log_r\log(2Q)+O(1)
$$
with the constant sufficiently large gives a positive entry for all target tuples at once, in the sense that each has some exact-radius path at this same $n$.

By the adelic double-coset description an exact-radius path gives a rational quaternion of the desired projective markings modulo $Q$ (use the inverse target vertex if required by the right-action convention), the fixed compact conditions elsewhere, and displacement $n$ at $r$. Its positive rational reduced norm has even valuation away from $r$ by projective integrality, and even valuation at $r$ because the tree distance is even. It is a rational square. Central scaling therefore gives $\gamma\in\Gamma$ of norm one, integral as an actual unit at every finite prime other than $r$. This proves (2) and the simultaneous reduction claim.

## The common field and orbit

At $q\mid Q$ take the four global CM points represented by the fixed lines of the two conjugated embeddings $\gamma F\gamma^{-1}$ in their two orientations, and the fixed away-from-$q$ entries $h_x$. The original pairwise distinct embeddings are understood separately before conjugation. Their reductions give the stipulated pairs; all formulas for the toric evaluations of the four-point divisors in the integral realization are consequently identical to the original ones. The divisor uses the **sum** of both orientations at each embedding, so exchanging them at some $q$ leaves it unchanged.

Outside $r$ the old local conductor and level costs are uniformly bounded because $\gamma$ is a unit in the fixed integral groups there. The marked conjugate level groups have been fixed at the outset. At $r$ the true order conductor exponent is exactly $n$ for both embeddings. To see this, the maximal unramified quadratic order stabilizes the standard lattice, and its units act transitively on each radius-$n$ sphere: their action on primitive lines modulo $r^n$ is multiplication on $\mathcal O_{F_r}/r^n$, in which every primitive vector is a unit. A representative lattice on the sphere is $\mathbf Z_r+r^n\mathcal O_{F_r}$ in the quadratic space, up to homothety and a quadratic unit; its multiplier order is exactly that order. After conjugation by $\gamma_r$ the distance to the old standard vertex is $n$. At the switching $q$ the order stays maximal. The CM points thus have conductor dividing $c_0r^n$, with fixed old $c_0$. Since the fixed level is projective it contains the rational local scalar units; enlarging $c_0$ once at the old places puts the old principal torus units inside that level. CM reciprocity now gives (1), also with the fine old markings. At $q$ inert in $F$, the unique ideal above $q$ is the principal ideal $(q)$ generated by a rational integer prime to the conductor. It has trivial ring class, proving complete splitting over $F$ at all levels. The tower is a $\mathbf Z_r$-extension up to its fixed finite part: its further local quotient is the unramified quadratic unit group modulo rational units and deeper principal units, of pro-$r$ rank one.

For the stronger orbit statement move the rational $\gamma^{-1}$ to the left in the adelic uniformization. This restores the original lines. Outside $r,q$ the old entry $\gamma^{-1}h_x$ agrees with $h_x$ at the fixed level by the choice of $\Gamma$. At $r$ every $h_x$ is trivial there, and the only changed entry is the one common vertex $v=\gamma_r^{-1}v_0$ of the radius-$n$ sphere. Choose a single base vertex $t_nv_0$ on that sphere. For each original embedding $\iota_i:F\hookrightarrow D$ the transitivity just proved gives a local unit $a_i(v)\in\mathcal O_{F_r}^\times$ sending $t_nv_0$ to $v$ under $\iota_i$, modulo its stabilizer. Therefore the relevant entries differ from their respective base entries precisely by the torus idele supported at $r$ and equal to $a_i(v)$ there. By the Heegner reciprocity law on the switched uniformization (see [Bertolini–Darmon, §5](https://www.math.mcgill.ca/darmon/pub/Articles/Research/17.Heegner-Cerednik/pub17.pdf#page=25)), its Artin action, or the inverse with the opposite CM orientation, gives all the indicated points. This idele is the same for every $q,x$ at that embedding and orientation. The two $a_i(v)$ are parametrized by the same $v$, rather than being two independently chosen orbit parameters. The local sphere has $(r+1)r^{n-1}$ points; passing to global ring classes can also divide by fixed old units. No transitivity assertion on a product of independent global class groups is required.

## A lower bound for these common transports

There is a cost even for unrestricted search in this fixed $\Gamma$. Except for the finitely many excluded $q$, the only projective transformations preserving both original unordered pairs separately are $1$ and $w$. Indeed a transformation fixing three of the four points is trivial, the double interchange is already $w$, and a single interchange fixing the other pair individually would have cross ratio $-1$. With $A=\sqrt{-d_0}$ and $z_2^+z_2^-=d_0$, the sum of the numerator and denominator of the cross ratio
$$
                   \frac{(A-z_2^+)(-A-z_2^-)}
                        {(A-z_2^-)(-A-z_2^+)}
$$
is $-2A^2+2d_0=4d_0\ne0$. This excludes the remaining possibility integrally away from fixed primes.

Take the tuples for which every $g_q$ is a square. Any norm-one transport yielding their ordered list of unordered pairs must be projectively diagonal at every $q\mid Q$, since the other choice has nonsquare determinant. Let its displacement be $n$ and write, after a fixed clearing of coordinate lattices,
$$
                  c\,r^{n/2}\gamma=a+bj,\qquad
                  a,b\in\mathcal O_K,\qquad N(a)+d_0N(b)=c^2r^n .
$$
One fixed $c$ suffices by integrality away from $r$ and by the determinant-one Cartan decomposition at $r$. The diagonal condition forces $b\in Q\mathcal O_K$: in the split matrix the two off-diagonal entries involve $b$ and $\bar b$, so both components modulo each $q$ vanish. If $b=0$, then $\gamma\in K^\times$; its norm is one, it is integral away from $r$ and it has valuation zero also at $r$ because $r$ is inert in $K$. There are just finitely many possibilities. Otherwise $r^n\gg Q^2$. For a single $q$ and a nonsquare label the only possible matrix is antidiagonal, so $q$ divides $a$ instead. The case $a=0$ again leaves finitely many norm-one elements of $Kj$ with the fixed local integrality, by the same inert-prime argument. Hence aside from boundedly many obvious labels, already one indicated local label needs conductor $\gg q^2$ in this transport model.

More quantitatively, among all-square tuples the number realized with $r^n\le Y$ is
$$
                       O_\epsilon(1+Y^{1+\epsilon}/Q^2).
$$
For each admissible $n$ the nonzero $b$ range over a planar sublattice of index $Q^2$ in a disk with area $O(r^n)$, leaving $O(r^n/Q^2)$ possibilities once $r^n\gg Q^2$. For each such $b$ the remaining fixed nonnegative norm for $a$ has $O_\epsilon((r^n)^\epsilon)$ representations, by the divisor bound in $\mathcal O_K$ (zero has one). Sum along the geometric progression in $r^n$. There are $\prod_{q\mid Q}(q-1)/2^{\omega(Q)}=Q^{1-o(1)}$ all-square tuples, so covering any fixed positive proportion of *this* set as $Q$ grows needs $Y\ge Q^{3-o(1)}$. This is a lower bound for the norm-one transports of the two fixed embeddings, not an assertion about all presentations of a given Jacobian class.

The bounded-conductor fixed-field construction and the original, individually smaller moving-conductor representatives give the same special-fiber arrays. The shared outer orbit does not give an upper bound on the original Selmer dimension or force the split first coefficient to survive.
