# Three Selmer classes on the rational rotation-field companion

Let $E/\mathbf Q$ be non-CM with invariant $J$, $D=\operatorname{den}J$. Suppose $K=\mathbf Q(\sqrt{-2})$ occurs as the rotation field of at least one attained nonsplit Cartan-normalizer prime power $P_p=p^{a_p}$, $p>37$. Put $N=\prod_{K_p=K}P_p$. Infinitely many distinct rational quadratic twists $C$ of $E$ have $B=C^{(-2)}$ with

$$
             (\mathbf Z/N)^3\ \hookrightarrow\ \operatorname{Sel}_N(B/\mathbf Q).

$$
The three classes come respectively from two specified rational points on $C$, transported by the actual self-twist, and one rational point $Q$ of $B$ itself. The first two vanish locally at every prime of $D$. The construction applies to $D=1$. In the presence of a specified inert pole $q_0$, the parameters can additionally ensure that $Q$ has order $N$ in $B(\mathbf Q_{q_0})/N$.

The curve $B$ has positive rational rank. At rank one the two transported classes embed in $\Sha(B/\mathbf Q)[N]$. At rank two this group contains an element of order $N$; if its primary parts at the primes of $N$ are finite, it contains $(\mathbf Z/N)^2$. These assertions yield a rank-or-Tate–Shafarevich alternative for the actual elliptic companion, including when the companion has rank two. They do not presume a rank upper bound or a trivial primary component of its Tate–Shafarevich group.

## 1. The conic and the third point

Use the notation of the [two-point construction and its local formulas](R2119-tamagawa-unit-companions-with-two-explicit-points-and-large-sha-or-analytic-rank.md). On $E_0:y^2=f(x)=x^3+Ax+B_0$ take $A=b,\ B_0=b^2,\ b=4(1728-J)/(27J)$, and $c=-B_0/A$. For a rational parameter $t$, set

$$
   S=t^2,\quad X_1=\frac{c(S^2+S+1)}{S(S+1)},\quad X_2=S X_1,\quad
   g=f(X_1).

$$
Exclude the finitely many degenerate values. Then $C:g y^2=f(x)$ has the two points $P_1=(X_1,1)$ and $P_2=(X_2,t^3)$. The three scalars $1,S,-1-S$ satisfy $f(kX_1)=k^3g$. This follows either by factoring the cubic in $k$ after substitution or from the equality for $S$ and the vanishing of its quadratic coefficient. On the smooth projective conic

$$
                             t^2+1=2s^2,                                     \tag{2}

$$
which is rational by its point $(1,1)$, the scalar $-1-S$ is $-2s^2$. Hence

$$
             Q=\big(-(1+S)X_1,\,2s^3\big)\in B(\mathbf Q),
             \qquad B:\ (-2)g\,y^2=f(x).                                    \tag{3}

$$
All three sections use the same specialized curve and the same quadratic character as the actual normalizer self-twist.


## 2. The selected inert pole

At a true pole $q$, the formula on the minimal multiplicative model of $E_0$ reads

$$
      f(x)\bmod q=(x-r)^2(x+2r),\qquad A=-3r^2,\quad
      B_0=2r^3,\quad c=2r/3,\quad r\ne0 .

$$
All these primes are outside $2,3,N$ and are at least $2p-1$ for every $p\mid N$. If $q$ is inert in $K$, then $q\equiv-1\bmod N$; if split, $q\equiv1\bmod N$. These are the attained-level Tate congruences.

At an inert pole exclude $t=0,\infty$ and $t^2=1,-1,-2,-1/2$. Each of the at most ten values on the $t$-line has at most two preimages on (2). By the nodal formulas $P_1,P_2$ reduce to the smooth identity subgroup and $g$ is a unit. The split character of $C$ there is $(2(1+t^2)/q)=1$ on (2). The smooth subgroup has order $q-1$ on the special fibre, prime to $N$, and the kernel of reduction is pro-$q$. Both $P_i$ are thus locally $N$-divisible. On $B$ the torus is nonsplit. Its smooth residual group is the norm-one torus $\mathcal T(\mathbf F_q)$ of order $q+1$, and its rational component group has order at most two. Consequently reduction of a smooth point induces the expected isomorphism on its $p$-primary quotient for every $p\mid N$.

We compute the toric coordinate of (3). Over the residue algebraic closure identify the twist with $E_0$ and write $y'$ for its ordinate there. At a smooth finite point the parameter $u=y'/(x-r)$ satisfies $u^2=x+2r$. The identity is the point at infinity and a multiplicative coordinate for the nodal cubic is $(u-\sqrt{3r})/(u+\sqrt{3r})$, with its inverse giving the other orientation. At $x=-(S+1)X_1$ one has $x+2r=-(2r/3)(S-1)^2/S$. Hence if $\theta^2=-2$, the reduction of $Q$ is represented, up to inversion, by

$$
       w(t)=\frac{\theta(t^2-1)-3t}{\theta(t^2-1)+3t}
                       \ \in\ \mathcal T(\mathbf F_q).                         \tag{4}

$$
Changing either square root or the ordinate sign only inverts the answer. The two roots of the numerator and the two roots of the denominator have squares $-2,-1/2$; they are distinct and interchanged in pairs by Frobenius. In particular (4) has no $\mathbf F_q$-rational zero or pole.

At $q=q_0$ we can make $w(t)$ a non-$p$-th-power in $\mathcal T(\mathbf F_q)$ for *all* $p\mid N$ at once. Here is an elementary point count with constants. The conic $\mathcal C$ has $q+1$ rational points, and the map (4) on it has degree four. For just one prime $p$ at most $4(q+1)/p$ conic points map into $p$-th powers, leaving admissible points after the at most 20 exclusions since $q\ge2p-1,\ p\ge41$.

For $k=\omega(N)\ge2$ pull back the multiplication-by-$h$ cover of the torus by (4), for each $h\mid\operatorname{rad}N$. Compactify and normalize over $\mathbf F_q$. Geometrically it is the Kummer cover $v^h=w(t)$ of the conic, branched at precisely eight simple zeros and poles: the degree-two map (2) to the $t$-line is unramified at all four zeros and poles of (4). The places above $t=\pm\sqrt{-1}$ are its two branch places, and $q>3$. For $h>1$, a simple zero guarantees geometric connectedness. All eight local indices equal $h$, prime to $q$; Riemann–Hurwitz gives genus $3(h-1)$. None of the branch places is rational. The set of roots in the rational norm-one torus over each rational conic point has size exactly $h$ or zero because $h\mid q+1$. Thus the number of rational conic points mapping into $h$-th powers is $(q+1)/h+O(6\sqrt q)$, with absolute error at most $6(h-1)\sqrt q/h$, by the Hasse–Weil bound. Inclusion–exclusion gives at least

$$
             (q+1)\prod_{p\mid N}(1-1/p)-6(2^k-1)\sqrt q-20                 \tag{5}

$$
admissible points. This is positive. Since $q+1\ge 41^k$, the first term divided by $2^k\sqrt q$ is at least $(20/\sqrt{41})^k>9$. The two subtracted terms divided by the same quantity sum to less than 7. In the cyclic torus, a non-$p$-th-power generates its quotient modulo $p^{a_p}$. This proves that the point (3) has local order $N$ modulo $N$.

## 3. The local conditions at the other poles

At any true pole take a sufficiently small neighborhood of $(1,1)$ on the conic so that $t\equiv1\bmod q^{d_q+1}$, $d_q=-v_qJ$. The two-point construction proves that over the quadratic twist-identification field $4P_i$ lies in the formal group: the doubling slopes have valuation $d_q/2$, and the doubled points reduce to the smooth 2-torsion point $(-2r,0)$. Divisibility by $N$ descends by the point norm, since the extension degree is at most two and $2q$ is prime to $N$. This argument is independent of the splitting behavior of $q$ in $K$. At a selected inert pole the other open set in §2 lifts by smoothness. Away from the poles use the actual [full-level self-twist comparison on finite local conditions](R2119-rational-ranks-and-heegner-indices-for-the-rotation-field-quadratic-twist.md).

## 4. Joint specialization by the Jacobian of the parameter cover

Let $H$ be the smooth projective normalization of $\mathcal C$ in the extension generated by $\sqrt g$. This is geometrically connected. Otherwise $X_1,\sqrt g$ would give a nonconstant map on the geometric rational conic to $E_0$. Over $H$ the three sections give morphisms $F_i:H_{\overline{\mathbf Q}}\to E_{0,\overline{\mathbf Q}}$. Their abscissas are $X_1,X_2,-(1+t^2)X_1$. Their ordinates are respectively $\sqrt g,t^3\sqrt g,2s^3\sqrt{-2}\sqrt g$; the last choice fixes the comparison of the two constant geometric curves. All three maps have degree eight. Indeed every displayed abscissa has degree four on the $t$-line (the third simplifies to $-c(t^4+t^2+1)/t^2$); the map from the conic to that line has degree two. The map $H\to\mathcal C$ and the abscissa on $E_0$ both have degree two and these factors cancel. The abscissas also show directly that all three maps are nonconstant.

Use the principal polarizations to set $u_i=(F_i)_*:J_H\to E_0$, $u_i^\dagger=F_i^*$. The diagonal compositions are $[8]$. Write $z=\sqrt g$ as a function on $H$. The automorphisms $(t,s,z)\mapsto(-t,s,z)$ and $(t,s,z)\mapsto(t,-s,z)$ exist because $g$ depends only on $t^2$. Their sign pairs on the maps $F_1,F_2,F_3$, in the displayed ordinate convention, are $(+,+),(-,+),(+,-)$, respectively. For $i\ne j$ one of these polarized involutions thus fixes one map and negates the other, forcing $u_i u_j^\dagger=-u_i u_j^\dagger$ and hence zero. Therefore $u=(u_1,u_2,u_3)$ satisfies $uu^\dagger=[8]$ on $E_0^3$. In particular $u:J_H[N]\to E_0[N]^3$ is onto, with right inverse $8^{-1}u^\dagger$ on this torsion.

Over the geometric curve $H$ the translation group of the joint $N$-division covering of the three sections is all of $E_0[N]^3$. Explicitly choose a geometric base point of $H$, subtract the three constant images there, and choose division points for these constants. The resulting map to $E_0^3$ factors through the Abel–Jacobi map followed by $u$. The geometric fundamental group of the Jacobian modulo $N$ is $J_H[N]$, and the Abel–Jacobi map induces the abelianization of the geometric fundamental group on these finite quotients. The resulting monodromy is exactly the just computed image of $u$. These assertions can equivalently be checked on complex tori using singular homology and the comparison theorem for finite étale covers.

Over the open rational conic take the torsion cover and all the three division cocycles together. Transport the first two by the actual self-twist identifications at $P=p^a$, combined by CRT; these identifications are unchanged by simultaneously twisting the source and target by $g$, and are invertible on the constant geometric fibers. The resulting finite affine action on triples of $B[N]$ has translation part $B[N]^3$ on the kernel of the linear torsion action, since it already contains this whole subgroup over geometric $H$. Hilbert irreducibility with weak approximation on the rational conic preserves its finite arithmetic Galois group, up to a conjugacy which preserves the full translation subgroup. In particular the kernel of the specialized linear torsion action still maps onto every ordered triple of translations. A vanishing $\mathbf Z/N$-linear combination of the three specialized cohomology classes restricts to the zero homomorphism on that kernel (all coboundaries there vanish). Testing triples supported successively on each coordinate forces all three coefficients zero modulo $N$. This proves full orders over $\mathbf Z/N$ directly, including repeated prime factors.

At every original pole now impose the open neighborhood of $(1,1)$ used above. Both source points are locally $N$-divisible; away from the poles the actual local comparison transports their Kummer classes into the Selmer conditions of $B$. The third class is a rational point class on $B$. When $D=1$ there are no approximation conditions. The third class has nonzero reduction modulo each $p\mid N$ (alternatively apply the same translation argument at level $p$); the absence of rational $p$-torsion implies that $Q$ is non-torsion. At rank one its class generates $B(\mathbf Q)/P$, and the two original transported classes inject into $\Sha(B)[P]$. The elementary-divisor and alternating-pairing consequences at rank two are as follows. If the $p$-part of the image in $\Sha$ had exponent below $P=p^a$, then the rational-point subgroup modulo $P$ would contain $(\mathbf Z/p)^3$, which is impossible at rank two. A finite odd-primary Tate–Shafarevich group of an elliptic curve has a perfect alternating pairing; thus an element of order $P$ gives a subgroup $(\mathbf Z/P)^2$. Combine primary parts by CRT. For each finite list of twist squareclasses exclude the extra thin sets $g(t)/d\in\mathbf Q^{\times2}$ by geometric connectedness of $H$; this gives infinitely many distinct twists with all these properties.

For the optional assertion at $q_0$, impose the open set constructed in §2 at that prime and the neighborhood of $(1,1)$ at the other poles before applying the same Hilbert specialization. The tame and formal local calculations for these choices show that both $P_i$ are strictly trivial there. Hilbert irreducibility with the stated simultaneous local conditions is [Serre, *Topics in Galois Theory*, §3.5, Theorem 3.5.3](https://indico.math.cnrs.fr/event/11410/attachments/4760/7351/SerreTopicsGaloisTheory.pdf#page=45). This proves infinitude without the quantitative parameter count of the unconstrained Mestre line.