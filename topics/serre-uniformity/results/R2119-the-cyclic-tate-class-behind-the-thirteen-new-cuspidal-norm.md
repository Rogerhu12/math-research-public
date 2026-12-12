# The discriminant norm character and the rational cusp point on the dual side

Use the notation and results of [the rational cuspidal torsion theorem](R2119-rational-cuspidal-torsion-on-the-thirteen-new-quotient.md). Write $\pi:J\to A$ for the thirteen-new quotient and identify $J$ with its dual by the Jacobian autoduality in the divisor-evaluation convention of §1 (the canonical principal polarization up to the common sign). In particular $\pi^\vee:A^\vee\hookrightarrow J$. Put $U=u_{13}$, choose a generator $\tau$ of $\Gamma=\operatorname{Gal}(C/\mathbf Q)$ and fix one cusp index $i$. Let
$$
   \chi:G_{\mathbf Q}\longrightarrow\mathbf Q/\mathbf Z,\qquad
                         \chi(\tau)=1/e
$$
factor through $\Gamma$. Use the convention in which a cyclic algebra with parameter $t$ has two-cocycle $t$ on a carry and $1$ otherwise. Thus the local norm character on a degree-zero divisor $z$ away from the cusps is
$$
         \Theta_F(z)=\operatorname{inv}_F(\chi|_{G_F}, U(z))
                   \in\mathbf Q/\mathbf Z                           \tag{1}
$$
over any nonarchimedean local field $F$ containing $\mathbf Q_v$. Here $U(z)$ uses residue-field norms of its closed points. The scalar invariant version of the norm character is injective on its cyclic norm quotient. Reversing the conventions for local reciprocity or the order of the Weil pairing reverses all corresponding signs together.

**Theorem (proved).** There is an explicit class $b\in H^1(\mathbf Q,J)$ whose local Tate pairing is (1). For every $\ell\ge5$ dividing $e$, put $m=\ell^{v_\ell(e)}$, $h=e/m$, and let $Z$ be the rational point of order $m$ in §3 of the rational cuspidal torsion theorem. Then
$$
 Q=12p\,h^{-1} Z\in A(\mathbf Q)[m],\qquad
            (\pi_* b)_\ell=[\chi_m Q],\qquad
            \chi_m(\tau)=1\bmod m .                               \tag{2}
$$
Here $h^{-1}$ is taken modulo $m$, the subscript denotes the primary part, and $\chi_m:G_{\mathbf Q}\to\mathbf Z/m$ is the indicated character of $\Gamma$. Thus for $P\in A^\vee(F)$ whose image is represented by a divisor $z$ as above, the $\ell$-primary part of (1) is the local invariant of the cup product of $\chi_m$ with the ordinary Kummer evaluation of $P$ at $Q$. There is also an explicit lift of $b$ to $H^1(\mathbf Q,A^\vee)$ when $X$ has a rational point and the old embedding is an isomorphism onto its image, as in [the actual thirteen-new theorem](R2119-growing-norm-order-on-the-actual-thirteen-new-negative-free-part.md). This latter lift pairs with the images of the original line differences in $A$ itself.

## 1. The cyclic class

Set $d_i=[x_i-y_i]$. Define a cyclic cocycle with values in $J(C)$ by
$$
          b(\tau^k)=12p\sum_{a=0}^{k-1}\tau^a d_i,
                            \qquad 0\le k<e.                        \tag{3}
$$
Indeed its full sum is zero by the divisor of $U$ on $Y$. Use the same notation for its inflated class over $\mathbf Q$.

Here is the divisor verification of its local pairing. Lift (3) to the degree-zero divisors indicated by the same expression. Their coboundary at $(\tau^k,\tau^l)$ is zero if $k+l<e$ and $\operatorname{div}U$ otherwise. The standard divisor formula for the Tate pairing on a Jacobian evaluates functions with those principal divisors at $z$. Thus its resulting two-cocycle is the carry cocycle of (1). To recall the formula directly, over an algebraic closure use the sequence of rational functions modulo constants, degree-zero divisors and the Jacobian, restricting supports away from the support of $z$. Pushing this extension out by $f\mapsto f(z)$ gives the multiplicative extension representing the dual point $[z]$. Indeed this is the divisor presentation of the Poincaré bundle, or follows by tensoring the fibres of a divisor line bundle at the points of $z$ with their indicated exponents. The constants cancel by degree zero and the identification for principal divisors is Weil reciprocity. The connecting homomorphism for this extension is precisely the Tate pairing, giving the formula. For background on local duality for abelian varieties see J. S. Milne, *Arithmetic Duality Theorems* (1986, second edition 2006), I, §3. This computation restricts to any decomposition group, even when it is a proper subgroup of $\Gamma$.

## 2. Primary projection and the Kummer evaluation

In $A(C)$ the $D_i=\pi d_i$ are torsion. Take the $\ell$-primary projection of (3) and average over $\Gamma'$ of order $h$ as in the rationality proof. This does not change its cohomology class. For any cocycle $c$ on an abelian group one has
$$
                 g c(t)-c(t)=(t-1)c(g).
$$
The averaging denominator is a unit on the primary group. The averaged cocycle sends $\tau$ to $12p h^{-1}Z$ by definition of $Z$. This proves (2), including that $Q$ has exact order $m$. The statement about the order concerns the point and need not hold for the inflated cohomology class.

In detail, put
$$
   t_Q(P)\in H^1(F,\mu_m)=F^\times/F^{\times m}
$$
equal to the pairing of $Q$ with the Kummer class of $P$ via the $m$-Weil pairing $A[m]\times A^\vee[m]\to\mu_m$. Functoriality of the Tate pairing for $\pi$ and its compatibility with the finite Kummer pairing give
$$
              (\Theta_F(z))_\ell
                 =\operatorname{inv}_F(\chi_m\smile t_Q(P)).        \tag{4}
$$
One may take the convention for the Weil pairing in which cupping the torsion lift in $H^1(F,A[m])$ first gives the connecting homomorphism in §1. This fixes the common sign. For this compatibility, pull the extension representing $P$ back to $A[m]$. Over the algebraic closure a choice of $P'$ with $mP'=P$ splits the pullback, by the isomorphism between the extension for $P$ and the pullback under $[m]$ of that for $P'$. Write the splitting as $s_{P'}$. Explicitly take $e_m(T,R)=s_{P'}(T)/s_{P'+R}(T)$ for $T\in A[m]$, $R\in A^\vee[m]$, which fixes the indicated convention. For a cocycle $c$ in $A[m]$ the coboundary of the lift $s_{P'}c$ at $(g,k)$ is then $e_m(g c(k),g P'-P')^{-1}$. By graded commutativity this represents the cup with $c$ first, as claimed.

Equivalently if $U(z)$ and $t_Q(P)$ are compared in the order-$m$ cyclotomic norm quotient using $\chi_m$, the image of $t_Q(P)$ is $h^{-1}$ times that of $U(z)$ in additive notation. Indeed the $\ell$-primary projection of $1/e$ is $h^{-1}/m$ in $\mathbf Q/\mathbf Z$. This explains the factor $h^{-1}$ in (2).

## 3. A lift on the actual quotient

Assume $P_0\in X(\mathbf Q)$ and that $(\alpha^*,\beta^*):J_X^2\to J$ is an embedding, so
$$
              \ker(\alpha_*,\beta_*)=\pi^\vee A^\vee
$$
by duality. Both hypotheses are available in the actual thirteen-new application. The following construction avoids identifying $A$ with $A^\vee$ integrally.

Write $\alpha y_i=\tau^t c_i$ with $0\le t<e$, and put
$$
             q=-12p\sum_{a=0}^{t-1}\tau^a[c_i-P_0]\in J_X(C).
$$
Then $\alpha_* b(\tau)=(\tau-1)q$ and $\beta_* b(\tau)=-(\tau-1)q$. The same coboundary identities hold on every Galois element by (3). Choose $L\in B(\overline{\mathbf Q})$ with $(\alpha_*,\beta_*)L=(q,-q)$. Such a choice is possible because the composite of the old embedding and its dual is a polarization, hence an isogeny on $J_X^2$. Then
$$
                     b^\vee(g)=b(g)-(g-1)L
$$
takes values in $\pi^\vee A^\vee$. Viewed there it defines a global class and maps to $b$ under the inclusion on cohomology. If $\lambda=\pi\pi^\vee:A^\vee\to A$ is the induced isogeny (a polarization up to sign), then $\lambda_* b^\vee=\pi_* b$ since $\pi L=0$.

Consequently for every divisor $z$ occurring in (1), in particular the actual differences of original $13$-line points, the exact formula is
$$
           \Theta_F(z)=\langle b^\vee,\pi[z]\rangle_F .             \tag{5}
$$
For an actual point in the image of $\lambda$ on $F$-points, (4) computes its primary part via a preimage. More generally $m(b^\vee)_\ell$ is killed by $\lambda_*$ by (2). The kernel of this isogeny can have primary contributions, so (4) alone does not replace (5) for arbitrary rational points of $A$. Also $b^\vee$ need not be represented over $C$ after the correction involving $L$.

## 4. The tame local reading at thirteen

Over an unramified extension $F/\mathbf Q_{13}$ of finite degree $d$, identify $\chi(\operatorname{Frob}_{13})$ using arithmetic Frobenius and the corresponding reciprocity convention. With $\operatorname{sp}_{13}$ the degree on the component containing $x_i$, one has
$$
        \Theta_F(z)=12d\,\chi(\operatorname{Frob}_{13})
                              \operatorname{sp}_{13}([z]).          \tag{6}
$$
To see this, on the regular model the divisor of $U$ has horizontal part $12p\sum_i(\bar x_i-\bar y_i)$ and vertical part $12\mathscr C_\infty$, where $\mathscr C_\infty$ contains $x_i$. The Tate expansion at infinity gives the vertical order twelve from the constant $13^{12}$. At the opposite component it is zero since $U(wP)=13^{12}/U(P)$. This uses the reduced special fibre and the primitive leading terms at each cusp. Intersect with the closure of $z$. The vertical contribution to $v_F(U(z))$ is twelve times its degree on $\mathscr C_\infty$. The horizontal intersections with each of the two cusp orbits have sum divisible by the local residue degree $[FC:F]$, because the cusps retain their distinct labels in the good prime-to-$13$ marking and their unramified Frobenius orbits all have that size. This also follows by taking the arithmetic intersections after base change to the strict henselization and summing the invariant multiplicities on each orbit. The extension $FC/F$ is unramified, and $\chi|_{G_F}$ has order $[FC:F]$. Thus the latter contributions vanish in (1), proving (6). The right side depends only on the component class modulo $pe$. In particular, on the component generator the local order over $\mathbf Q_{13}$ is the order of the image of $13$ in $(\mathbf Z/p)^\times/\{\pm1\}$ divided by its gcd with twelve, which is $\gg\log p$.

This order is attained by a rational degree-zero divisor over $\mathbf Q_{13}$. Indeed on each of the two geometrically connected smooth components there are points off the finite excluded set over $\mathbf F_{13^a}$ for every sufficiently large $a$, by the curve point bound. The components themselves are rational over $\mathbf F_{13}$ since they are distinguished by the two degeneracies. Lift such smooth points by Hensel over the unramified extensions and take traces of the lifted points with multiplicity. Taking the difference of the resulting divisors for two consecutive degrees gives degree one supported above the chosen component. Subtract the results on the two components. Its specialization is a generator and its support avoids the cusps. Consequently the global class $b$ has order at least $\operatorname{ord}_\Gamma(13)/\gcd(12,\operatorname{ord}_\Gamma(13))$, even without a global exceptional point. Every lift $b^\vee$ of §3 has at least this order as well.
