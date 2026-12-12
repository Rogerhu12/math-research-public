# A large isogeny on every five-cycle and the limiting law on individual cycles

**Theorem (proved).** In the [fixed-degree cycles](R2119-the-fixed-degree-twenty-five-cycles-and-a-uniform-isogeny-class-criterion.md) at level $n>1$ choose any one surface $A$ as origin, and define
$$
               s(B)=\min_{f:A\to B}\sqrt{\deg f}
$$
over $F$-isogenies. Orient the cycles by $u=2+i$. The following hold.

1. On **each** cycle some edge $B,B'$ satisfies $5s(B)s(B')\ge n^2$. In particular every cycle contains a surface of least isogeny degree at least $n^2/5$ from $A$. Every run of edges on which the displayed inequality fails has length at most $2\log_5(2n/\sqrt3)$.
2. At a single prime $n=p$ and real $0<T<p$ one has the exact count
$$
       \#\{B:s(B)\le T\}
         =\tfrac14\#\{(x,y)\in\mathbf Z^2:\gcd(x,y)=1,\ x^2+y^2\le T\}.
                                                                    \tag{1}
$$
3. As $p$ grows, on a proportion tending to one of the **individual cycles** the empirical distribution of $s(B)/p$ approaches the law of $1/y$ for $z=x+iy$ in the standard modular fundamental region with probability measure $3\,dx\,dy/(\pi y^2)$. More precisely, for any continuous test on $[0,2/\sqrt3]$ the mean square discrepancy of its cycle averages tends to zero. The maximum on a randomly chosen cycle converges in probability to $2/\sqrt3$. For a uniformly chosen starting vertex, any fixed number of successive normalized values has the joint limit given by a stationary nonbacktracking walk on the degree-five Hecke correspondence, evaluated by $1/y$.

All statements are uniform in the choice of origin. The limit assertions concern the abstract graph arithmetic at prime levels, so no infinitude of actual exceptional primes is presumed.

## 1. The isogeny lattices

Write $O=\mathbf Z[i]$. Label $B$ relative to $A$ by a Gaussian residue $v$ invertible modulo $n$, up to rational units and Gaussian units, via the [class torsor](R2119-the-entire-large-prime-principally-polarized-isogeny-class-over-two-fixed-fields.md). Then
$$
               \Lambda_v=\{w\in O:w\bmod n\in (\mathbf Z/n)v\}
                    =\operatorname{Hom}_F(A,B)                       \tag{2}
$$
in the graph coordinates, and $s(B)$ is the least nonzero squared length in this index-$n$ lattice. Indeed the integral Gaussian matrices are the only possible maps on the column lattices. The condition on $w$ is that $v^{-1}w$ preserve the original graph modulo $n$. The calculation $y(1+a^2)=0$ for $x+iy$ makes this equivalent to being scalar, even for nonunits. The square root of the degree is $w\bar w$ by the pullback polarization. Changing representatives rotates the lattice by a unit. Planar lattice reduction gives
$$
                            s(B)\le 2n/\sqrt3 .                       \tag{3}
$$

If $n=p$ and $T<p$, any nonzero Gaussian integer of norm at most $T$ is a unit modulo $p$. Divide its coordinates by their gcd without changing its projective direction. Two primitive pairs in this disk with the same direction modulo $p$ have determinant divisible by $p$ of absolute value at most $T$, so are equal up to sign. The extra unit $i$ identifies the two perpendicular directions without a fixed point here. This proves (1).

## 2. A deterministic obstruction on every cycle

On an oriented segment take representatives $v_j=u^jv_0$ and shortest vectors $w_j$ of their lattices. Both $uw_j$ and $w_{j+1}$ lie in $\Lambda_{v_{j+1}}$. If $5s(B_j)s(B_{j+1})<n^2$, the absolute determinant is less than $n$ and must vanish. The vectors are then rational multiples of each other. A full cycle with this property is impossible: after one period the endpoint lattice differs by a Gaussian unit, and the shortest direction is unique up to sign whenever its squared length is $<n$. To see the latter hypothesis here, along a full such cycle it suffices to start at a vertex of minimum length, which is $<n$ by the strict product bound. Consequently $u^{\ell(n)}$ would be a rational number times a unit, impossible by its unequal valuations at the two primes over five.

More generally throughout a run of $r$ strict inequalities $w_r$ is a rational multiple of $u^r w_0$. If $d_j$ is the valuation at $u$ minus the valuation at $\bar u$ of $w_j$, then $d_r-d_0=r$. Each $|d_j|\le\log_5 s(B_j)$ by unique factorization, giving the run bound by (3).

## 3. Marked Hecke points

For $n=p$ the lattices before the identification by $i$ run through all index-$p$ sublattices of $O$ except the at most two lines belonging to zero divisors. The two representatives of each vertex have identical lengths along their entire oriented walks. For a fixed $k\ge1$ consider the path of overlattices
$$
                 \Lambda_v\ \subset\ u^{-1}\Lambda_{uv}\ \subset\
             \cdots\ \subset\ u^{-k}\Lambda_{u^k v}.                 \tag{4}
$$
These are exactly the unique lifts of the chain $O\subset u^{-1}O\subset\cdots\subset u^{-k}O$ with starting lattice of index $p$ and the given prime-to-five condition: locally at $p$ all the terms of (4) coincide with $\Lambda_v$, and at every other prime they agree with the original chain. In particular the last quotient by the first term is cyclic of order $5^k$. Taking the squared shortest length divided by covolume at every step gives the desired $s(B_j)/p$.

Up to oriented similarity the space of these marked paths is the modular curve $Y_0(5^k)$, since a cyclic quotient of order $5^k$ determines all its intermediate groups. Allowing all $p+1$ lines gives the Hecke average of index $p$ at the fixed marked chain, with the usual multiplicities. Explicitly, in a basis adapted to the cyclic marking this is the double coset of $\operatorname{diag}(p,1)/\sqrt p$ for the congruence subgroup stabilizing the marking, conjugate to $\Gamma_0(5^k)$. The matrix commensurates the group and its double coset has degree $p+1$ since the reduction of that subgroup acts transitively on lines modulo $p$ (already the principal level-$5^k$ subgroup surjects modulo $p$). By [Eskin–Oh, Theorem 1.2](https://arxiv.org/abs/math/0409507) these averages converge to normalized hyperbolic measure for each fixed $k$. Omitting at most two lines changes no limit.

The projection to the first lattice pushes this measure to the standard probability measure on the modular curve. Over a generic lattice the cyclic paths of length $k$ have equal weight. They are precisely choices of one of six initial neighbors followed by one of five choices at each step, omitting the step back up to homothety, by the elementary divisor description of cyclic quotients. On a reduced lattice of shape $x+iy$ the normalized shortest squared length is $1/y$, a bounded continuous function of shape. This proves the joint assertion.

## 4. From windows to individual cycles

For completeness let $T$ be the averaging operator on the six neighbors on the modular curve with probability measure as above. It is a self-adjoint contraction by symmetry of the correspondence. On the orthocomplement of constants it has no eigenvalue $1$ or $-1$. Indeed equality in the averaging inequality for such an eigenfunction forces its values on almost every neighbor to equal the original value times the fixed sign. Lifting to the upper half-plane, it is invariant under $\mathrm{SL}_2(\mathbf Z)$ and under $z\mapsto25z$, the square of the neighbor operation $z\mapsto5z$. These transformations generate a dense subgroup of $\mathrm{PSL}_2(\mathbf R)$ by conjugating the integral upper and lower unipotents. Invariance almost everywhere implies constancy by continuity of translation in local $L^2$ on the group.

Let $T_j$ average over nonbacktracking paths of length $j$. We have $T_0=I,T_1=T$ and
$$
                  T T_j=\tfrac56 T_{j+1}+\tfrac16 T_{j-1}\quad(j\ge1)
$$
by separating the immediate backtrack. Thus $T_j$ are polynomials in $T$ bounded in operator norm by one. At each spectral parameter $|t|<1$ these polynomials tend to zero by the recurrence, since both roots of $5x^2-6tx+1$ have modulus less than one. The spectral theorem gives $\langle f,T_j f\rangle\to0$ for every real mean-zero observable $f$ in $L^2$. Stationarity then gives convergence to zero of the mean square of averages of $k$ consecutive values of $f$ as $k\to\infty$, by expanding the square.

Apply this to a centered continuous function of normalized shortest length. On each finite cycle the square of its full mean is at most the average square of its $k$-term window means, by Jensen. All cycles have equal length, so upon averaging over cycles and letting $p$ grow, §3 bounds the limsup by the preceding stationary mean square for each fixed $k$. Now take $k\to\infty$. This proves the claimed cycle assertion. A nonnegative test supported just below $2/\sqrt3$ with positive hyperbolic integral then gives the statement on maxima, using (3). The argument does not give equidistribution on every individual cycle or an absolute bound on their lengths.
