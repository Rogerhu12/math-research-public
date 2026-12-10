# A trace plane and a near-linear discriminant bound for every nonprincipal rotation field

**Proved.** Fix a non-CM $E/\mathbf Q$ and an actual rotation field $K$ of ordinary class number greater than one. Put $D=|\operatorname{disc}K|$, $H=\log(2D)$. For any original exceptional prime $p>37$ with this quotient and attained normalizer depth $h_p$, write $d_E$ for the gcd of the pole orders of $j(E)$ (zero when there are no poles), and put
$$
       k_p=\max\{h_p,\min(2h_p,v_p(d_E))\}.
$$
Then, with an effective absolute constant,
$$
                          p^{k_p}\ll D H^6.                               \tag{1}
$$
This holds for every residue class of $p$ with no torsion-comparison assumption. In particular for integral $j$ the actual individual level satisfies $p^{h_p}\ll\sqrt D H^3$. No restriction on the *other* fields of the same curve is made.

There is a simultaneous version: for any nonempty finite set of primes of this same quotient such that
$$
                   \gcd(12,\{p+1:p\text{ selected}\})=2,                  \tag{2}
$$
the entire product of the selected $p^{k_p}$ satisfies (1) in place of a single power. The individual assertion itself does not assume (2).

## The trace rows in an ideal lattice

Use the [same-class supply, (3)](R2119-archimedean-grouping-of-same-class-primes-at-all-actual-depths.md) with a fixed minimum count of 144. It gives $t\ge144$ distinct split rational primes $5\le q_i\le2T$, with oriented ideals $\mathfrak q_i$ in one nonprincipal class, and
$$
             T\ll D H^6,\qquad T/t\ll\sqrt D H^3 .                         \tag{3}
$$

Write $P$ for the power or product to be bounded. If at least half the primes are true poles, two of those poles differ by $O(T/t)$. The split Tate-line argument in [R2118, §4](R2118-effective-same-class-primes-and-all-original-Cartan-depths.md) gives $p^{h_p}\mid q_i-1$ for each pole and every selected $p$. Hence $P\ll(T/t)^2$, as required. Discard all poles otherwise. Use the common good-reduction Frobenius lifts of the same reference and their integer traces $a_i$, with $|a_i|\le2\sqrt{q_i}$.

Take $\mathfrak b$ in the inverse class to the $\mathfrak q_i$, integral with norm $B$ prime to $P$: the conjugate of one of the oriented primes suffices because the coefficients are inert. Choose $\gamma_i$ with $\mathfrak b\mathfrak q_i=(\gamma_i)$ and put
$$
             \Lambda=\mathfrak b/\sqrt B\subset\mathbf C,\qquad
             z_i=\gamma_i/\sqrt B\in\Lambda .
$$
Here this notation means scaling the ideal lattice. Its covolume is $\sqrt D/2$, and the squared length is an integral quadratic form of discriminant $-D$. Write $u_i$ for the two integer coordinates of $z_i$ in any fixed lattice basis, and let $G$ be twice the Gram matrix. Thus $G$ is integral, $\det G=D$, and $u_i^t G u_i=2q_i$. Every two different $z_i$ are linearly independent over $\mathbf R$: otherwise their ratio is real in $K$, hence rational, whereas $q_i/q_j$ cannot be a rational square.

For a selected $p$, choose its embedding as in R2118 §4. Let $c_{p,i}$ be the actual enhanced character evaluated on the specified good Frobenius lift. Its trace is $a_i$, its norm $q_i$ modulo $p^{k_p}$. Relative to a fixed index $0$, the values
$$
                 \frac{c_{p,i}/c_{p,0}}{\gamma_i/\gamma_0}
$$
are twelfth roots of unity by that theorem. For one prime we can keep a single value on at least a twelfth of the remaining rows. Under (2) the [common inertia and principal ratio calculation](R2119-one-common-quadratic-row-on-all-actual-cartans-with-the-same-moving-field.md) gives just two values, with the same signs at every selected prime. In this case keep a single common sign. We have a set of $m\ge t/24$ indices, **the same for every selected prime**, on which
$$
        c_{p,i}=\lambda_p\gamma_i,\qquad
        N\lambda_p=B^{-1}\pmod {p^{k_p}},
$$
since $N\gamma_i=Bq_i$. In particular in our lattice coordinates there is a linear form $l_p$ modulo $p^{k_p}$ with
$$
          a_i\equiv l_p^t u_i,\qquad l_p^tG^{-1}l_p\equiv2
                                     \pmod {p^{k_p}}.                   \tag{4}
$$
Indeed this form on $\mathfrak b$ is $\operatorname{Tr}(\lambda_p\gamma)$. The pairing with matrix $G$ is $\operatorname{Tr}(\gamma\overline{\gamma' })/B$, so the representing element is $B\overline{\lambda_p}$ of pairing norm $2$. The matrix is invertible at all these inert $p$ and $\mathfrak b$ is locally the full order. This is a finite-ring argument; even a repeated Frobenius root in the residue field causes no precision loss.

## The three-row determinant

Place the $m$ integral rows $(u_i^t,a_i)$ in a matrix. Every three-row determinant is divisible by $P$ by (4). Replacing $u_i$ by the Euclidean coordinates of $z_i$ multiplies its absolute value by $\sqrt D/2$. Since $|z_i|\le\sqrt{2T}$ and $|a_i|\le2\sqrt{2T}$, Hadamard's inequality bounds each original determinant by $O(T^{3/2}/\sqrt D)$. If $T$ is as large as $DH^6$, this by itself loses an extra factor $H^3$. The following use of all the rows removes that loss.

If the matrix has rank three, let $\mathcal L$ be the lattice generated by the Euclidean rows $(z_i,a_i)$ in $\mathbf R^3$. Its covolume is at least $P\sqrt D/2$, since the index before the coordinate change is the gcd of the three-row minors. It contains $m$ distinct vectors in a ball of radius $R=\sqrt{10T}$, spanning the ambient space. Three independent such vectors generate a sublattice with covering radius at most $3R/2$, by rounding three real coefficients. The full lattice has no larger covering radius. Its Voronoi cells about the $m$ vectors have disjoint interiors and lie in the ball of radius $5R/2$. Therefore
$$
          mP\sqrt D\ll T^{3/2},\qquad
          P\ll \frac{T}{t}\sqrt{\frac{T}{D}}\ll\sqrt D H^6.              \tag{5}
$$

## The trace plane

The only other possibility is rank two. Now there is a real linear form $L$ on the Euclidean plane with $a_i=L(z_i)$ for all retained indices, because their projections already span dimension two. Its coefficient vector $l$ in the lattice coordinates is rational. Write $\Lambda_0$ for the lattice generated by the $z_i$ inside $\Lambda$, and $r=[\Lambda:\Lambda_0]$. Then $v=rl$ has integer entries: $L$ is integral on $\Lambda_0$, which contains $r\Lambda$.

In the graph plane the $m$ vectors $(z_i,a_i)$ generate a rank-two lattice of covolume
$$
                     \frac{r\sqrt D}{2}\sqrt{1+\|L\|^2}.
$$
This follows from the area factor of a linear graph; $\|L\|$ is the Euclidean dual norm. As in the rank-three case two independent vectors in the radius $R$ disk suffice for covering radius at most $R$. The $m$ Voronoi cells lie inside a disk of radius $2R$ in this plane. In particular
$$
              r\sqrt D\sqrt{1+\|L\|^2}\ll T/m\ll\sqrt D H^3 .           \tag{6}
$$

Both $L$ and the linear form modulo $p^{k_p}$ in (4) take the same values modulo $p^{k_p}$ on the generating rows, hence on the entire projected sublattice. Evaluating on $r$ times each coordinate vector gives $v\equiv r l_p\bmod p^{k_p}$ even if $p\mid r$. Thus
$$
           P\mid B_0:=v^t\operatorname{adj}(G)v-2Dr^2\in\mathbf Z .
$$
Since $\|L\|^2=2l^tG^{-1}l$, (6) implies
$$
       |B_0|=\tfrac12 Dr^2\left|\|L\|^2-4\right|\ll DH^6.              \tag{7}
$$

Finally $B_0$ is nonzero. Otherwise $L$ has norm exactly two. In the complex plane it has the form $L(z)=2\operatorname{Re}(\lambda z)$ with $|\lambda|=1$. In that case $\lambda z_i$ is a complex root of $X^2-a_iX+q_i$ for every retained prime. Two such roots have product, conjugating the second, equal to $z_i\overline{z_j}\in K$ with ideal $\mathfrak q_i\overline{\mathfrak q_j}$. This is nonreal by its unequal valuations over $q_i$. Hence $K$ is in the compositum of the two imaginary quadratic Weil fields. Those fields are imaginary quadratic since $a_i^2<4q_i$ for prime $q_i$, and similarly for $j$. If distinct they have only a real third quadratic subfield, and if equal their compositum has degree two. Thus one of the two fields is $K$. Its integral Weil root of prime norm would make the corresponding prime ideal in $K$ principal, a contradiction. This proves (1) by (7).

The argument works also if the geometric exponent of the cited common-sign result divides two, without assuming (2), because that is precisely what is used for the common choice of rows. No boundedness of $D$ follows here; the estimates still allow an unbounded sequence with growing quadratic discriminants.
