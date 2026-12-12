# The class quotients of a cyclic subgroup and the half slope at a pole

**Theorem (proved).** Use the actual non-CM curve $E/\mathbf Q$, exceptional prime $p>37$, full residual nonsplit normalizer, imaginary sign field $K$, good supersingular reduction up to quadratic twist at $p$, and attained Cartan depth $h$ of [the infinite point-field calculation](R2119-the-maximal-split-class-fields-of-one-point-in-the-infinite-torsion-tower.md). Write $H_\infty=\mathbf Q(E[p^\infty])$. For a compatible primitive vector $P$ and reductions $P_n$ let
$$
       L_n=\mathbf Q(\langle P_n\rangle),\qquad F_n=K L_n .
$$
The parentheses denote the field of definition of the cyclic subgroup, with no choice of generator required over that field. Put $T=\min_{v_q(j)<0}v_p(-v_q(j))\ge h$, infinite for integral $j$, and
$$
    r_n=\min(n,h,T-h),\qquad
    e_n=\min\left(n,\ \max\left(T,\left\lceil (n+T)/2\right\rceil\right)-h\right),
    \qquad C(s)=\mathbf Z/p^s .
$$
Infinite terms in the second argument of a minimum may be omitted. Then
$$
 [L_n:\mathbf Q]=[F_n:K]=(p+1)p^{n-1}.
$$
Both fields have just one place over $p$. The Galois groups of their largest everywhere-unramified abelian extensions inside $H_\infty$ completely split at that place are respectively
$$
                  C(e_n),\qquad C(e_n)\oplus C(r_n).
$$
On these ordinary ideal class group quotients the norm from $n+1$ to $n$ is reduction, and extension of classes is multiplication by $p$. For both towers the direct limit for extension is $\mathbf Q_p/\mathbf Z_p$ for integral $j$ and zero otherwise. In particular in the integral case each $L_n$ already has a quotient of order $p^n$ despite the drop in degree from the field of a chosen generator. In the nonintegral case $e_n=\lceil (n+T)/2\rceil-h$ for all $n>T$.

## 1. Scalars and the tame places

The local torus is simply transitive on primitive vectors, hence transitive on lines with stabilizer the scalar units modulo $p^n$. This proves both degree and place assertions. Work first over $K$ and use the basis $(P,JP)$, $J^2=D$ a nonsquare unit, and the compatible coordinates of [the point-field transfer calculation](R2119-norms-and-transfer-on-the-maximal-split-quotients-at-all-point-levels.md). Denote the point stabilizer by $U_n$. The line stabilizer is $\mathbf Z_p^\times U_n$ and the local subgroup is the product of the same central scalar group with the local point stabilizer. Indeed one can remove the action on a generator by a scalar unit occurring already in local inertia. The intersection of the scalar group with the point stabilizer lies in the latter's local subgroup. Thus, after killing decomposition at $p$ and taking the abelian quotient but before imposing other inertia, the answer over $F_n$ is unchanged from the point calculation. Its coordinates are
$$
 \alpha=p^{-h}\log(g_{22}/g_{11})\bmod p^n,\qquad
 \beta=p^{-h}(g_{12}-Dg_{21})\bmod p^{\min(n,h)}
$$
on $U_n$ for $n\ge h$, and on $1+p^hM_2$ for $n\le h$, extended by zero on the local group. For a scalar multiple first remove the scalar. For example multiplying by a scalar congruent to one modulo $p^h$ does not affect either reading on $1+p^h M_2$.

Inertia of potentially good primes away from $p$ is finite of order prime to $p$ and its intersection with the stabilizer dies. At a pole $q$ write $t=v_p(-v_q(j))$. After removing the possible quadratic scalar, the conjugate inertia groups are exactly of the form
$$
 I+u\begin{pmatrix}-xy&x^2\\-y^2&xy\end{pmatrix},\qquad
 u\in p^t\mathbf Z_p ,
$$
with $(x,y)$ ranging over primitive vectors. This is the Tate inertia calculation of [the point theorem](R2119-the-all-depth-point-fields-and-their-exact-unramified-torsion-quotients.md), using the local torus at $p$ to move the primitive line globally. The line condition is precisely
$$
                          v_p(u)+2v_p(y)\ge n.                     \tag{1}
$$
In particular the readings above apply to the displayed matrices themselves: for $n\ge h$ remove the scalar $1-uxy$ to obtain a point stabilizer, without changing either reading.

The second coordinate is divisible by $p^{t-h}$ and the choice $(x,y)=(1,0)$ supplies all such second coordinates with first coordinate zero. For the first, the valuation of the logarithm of $(1+uxy)/(1-uxy)$ is exactly $v_p(uxy)$, allowing infinity. The minimum of the latter subject to (1) is
$$
                   m=\max(t,\lceil(n+t)/2\rceil).
$$
Indeed $v_p(uxy)\ge t$ and twice that valuation is at least $t+n$. Take $x=1$, $y=p^{m-t}$ and $u=p^t$ for equality. Once the second coordinate is removed this generates the whole subgroup of the first coordinate divisible by $p^{m-h}$. Taking the minimum over poles gives the two asserted lengths. In contrast the point condition would require $v_p(u)+v_p(y)\ge n$ for a primitive vector $(x,y)$.

Over $\mathbf Q$ one adds the local reflection $c=\operatorname{diag}(1,-1)$ of [the rational point-field descent](R2119-the-rational-point-and-single-coordinate-fields-at-every-torsion-depth.md). It fixes $\alpha$ and negates $\beta$, and is killed by splitting. This projects to the first coordinate. Inertia at poles has residual scalar image, so contributes nothing extra, and finite inertia of order prime to $p$ still dies. At infinity the odd order suffices.

## 2. Transfer

The compatible coordinates give the norm assertion by inclusion of stabilizers, including $n=h$. Consider the stabilizers over $K$. Modulo central scalars the two successive stabilizers are nested normally with index $p$. Indeed on $U_n$ the map $g\mapsto p^{-n}g_{21}\bmod p$ is additive since $g\equiv I\bmod p$, and its kernel is the intersection with the next line stabilizer. It vanishes on scalar intersections, and the index is the degree ratio. Therefore for a representative $g\in U_n$ outside the next line stabilizer, transfer is represented by $g^p$, from a single cycle of length $p$. These elements together with the scalars generate, and scalars transfer to scalars.

We verify that on $g^p$ the readings at $n+1$ are $p$ times the readings at $n$, with the multiplication interpreted from the shorter cyclic group to the longer one. The lengths increase by at most one. For $n<h$ write $g=a(1+X)$, $a\in 1+p^n\mathbf Z_p[J]$, $X\in p^h M_2$. Then $a^p$ is local at $n+1$, and
$$
                         a^{-p}g^p\equiv 1+pX\bmod p^{h+n+1}.
$$
In the product the linear terms are the conjugates by $a^{-i}$, $0\le i<p$. Modulo $p^{h+n+1}$ their first-order commutator errors sum to zero since $\sum i$ is divisible by $p$ and $2n\ge n+1$. The products of two errors of width $p^h$ vanish because $2h\ge h+n+1$. This proves the assertion in the linear coordinates.

For $n\ge h$, $g-I$ has first and second columns divisible by $p^n,p^h$. Comparing the diagonal of $g^p$ with the $p$th powers of the two diagonal entries gives equality modulo $p^{n+h+1}$. In the binomial expansion every discrepancy contains both off-diagonal entries and either a coefficient divisible by $p$ or at least one more factor of width $p^h$. Also $g^p\in U_{n+1}$ and $g^p-I\equiv p(g-I)\bmod p^{2h}$. The logarithmic ratio thus multiplies by $p$ at full target precision, and the other coordinate does also. This proves the transfer formula before and after the inertia relations. In particular it descends through the specified quotients. Its interpretation on ideal classes follows from the Frobenius cycle formula at unramified primes. For the rational fields extend first to $F_n$, use vertical extension there, and norm back from $F_{n+1}$. The horizontal degrees are both two, the horizontal norms project to the first coordinate, and cancellation of two proves the rational formula.

Finally $r_n$ stabilizes. If $T$ is finite, $n-e_n$ tends to infinity, so each fixed class in the quotients dies after sufficiently many extensions. If $T$ is infinite, the first coordinate system identifies with $p^{-n}\mathbf Z_p/\mathbf Z_p$ by division by $p^n$, with the ordinary inclusions. This proves the stated direct limits. The direct limit of the class groups surjects onto these limits, with no claim of an injection in the opposite direction.
