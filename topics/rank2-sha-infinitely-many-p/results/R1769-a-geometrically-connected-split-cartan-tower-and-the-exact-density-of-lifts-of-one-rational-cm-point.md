# R1769 — A geometrically connected split Cartan tower and the exact density of lifts of one rational CM point

**状态：已证明（本文明确陈述的中间结论）；主目标尚未完成。**

完整原稿见 [来源笔记](../notes/2026-12-10-a-geometrically-connected-split-cartan-tower-and-the-exact-density-of-lifts-of-one-rational-cm-point.md)。以下保留全部证明正文。

# A geometrically connected split Cartan tower and the exact density of lifts of one rational CM point

Use the notation of [the integral orbit denominators](../notes/2026-12-10-independent-prime-divisors-of-the-same-integral-heegner-orbit-denominator.md). Thus $F=\mathbf Q(\sqrt{-11})$, $K=\mathbf Q(\sqrt{-3})$, $E:y^2=x^3+225$, $q$ splits in $F$ and is inert in $K$, and $m=q-1$. We use the fixed [class-number-one map](../notes/2026-12-10-the-single-class-number-one-heegner-orbit-and-two-cyclic-derivatives-on-the-coefficient-225-curve.md) $f:X\to E$ with marked center $x$ and $f(x)=0$. Take $q$ away from the old level and the fixed bad primes. For a nontrivial divisor $M\mid m$ with sufficiently large prime factors, set $p_0=\min_{p\mid M}p$. For $1\le k<p_0$ there is a tower over the split Cartan curve $X_T$ at $q$,
$$
                      Z_k\longrightarrow\cdots\longrightarrow
                      Z_1\longrightarrow Z_0\longrightarrow X_T .
$$
Every arrow is a finite étale $E[M]$-torsor over $\mathbf Q$ and every curve is geometrically connected. The first arrow over $X_T$ takes care of the two horizontal neighbors. The marked split Cartan CM point $x_T\in X_T(F)$ above $x$ comes with a distinguished lift $x_0\in Z_0(F)$, given by zero.

Put $H_q=F[q]$, $\operatorname{Gal}(H_q/F)=\langle\sigma\rangle$, $z=\sigma-1$ and $A_q=\ker(\operatorname{Tr}:E(H_q)_{\rm tf}\to E(F)_{\rm tf})$. Let $P_q$ be the image of a downward neighbor. Then
$$
 \boxed{\quad x_0\text{ lifts to } Z_k(F)
       \quad\Longleftrightarrow\quad
        (m/M)P_q\in z^k(A_q\otimes\mathbf Z_p)
                       \text{ for every }p\mid M .\quad}               \tag{1}
$$
The lift, when it exists, is unique. The statement concerns a single point defined over the fixed quadratic field, without a sum over the Hilbert class group.

Suppose that $M$ contains the entire power in $m$ of each of its prime divisors. Write $d,e$ for the parts supported on $M$ of respectively $d_q,e_q$, the orders of $z^{-1}P_q,z^{-2}P_q$ modulo $A_q$. Among rational primes $\ell$ split completely in $H_q(E[M])$, the relative natural densities for the reduction of $x_0$ to lift to $Z_1$ and $Z_2$ over the residue field are respectively
$$
                           \boxed{\quad d^{-2},\qquad (de)^{-2}.\quad}  \tag{2}
$$
The choice of prime above $\ell$ is immaterial. We omit the finite set of primes of bad reduction for these fixed data.

For example, for $q\equiv3\bmod4$ with the least odd prime divisor of $q-1$ sufficiently large, take $M=(q-1)/2$. If $4P_q\in z^2A_q$, the second density is one. Otherwise it is at most $p_0^{-2}$. The existence of even one good nonsplit fiber in this test for each of a sequence with $p_0\to\infty$ would suffice for infinitely many finite usual primaries, by the integral denominator criterion. We do not establish that sequence here.

## The horizontal correction and all the descent actions

Over $X$ take projective full level $q$ with varying Weil pairing and call this compactified curve $Y$. Let $T=\langle t\rangle$ be a split projective Cartan and $X_T=Y/T$. Its two fixed lines are called horizontal and its other $m$ lines form one free orbit. On $Y$ let $\phi_i$ be the elliptic map given by quotient by the line labeled $i$ in this orbit followed by $f$, with the old markings transported across the isogeny. Use the convention $\phi_i(ty)=\phi_{i+1}(y)$ with indices cyclic modulo $m$. Write $U$ for the sum of the maps from the two fixed lines. Then
$$
                  A_0:=\sum_{i=0}^{m-1}\phi_i=-U.
$$
Indeed the full Hecke sum is zero by $a_q(E)=0$ and the cusp normalization. One may clear cusp torsion by a fixed multiplication as in the map construction, which has no effect at the primes of $M$. These are identities of maps to $E$.

The action of $T$ on $Y$ is free. The odd level divisible by $3$ and $9$ excludes elliptic stabilizers of orders two and three, and cusp inertia for the new projective level has order $q$. The two geometric components of $Y$ correspond to the determinant modulo squares and are interchanged by $T$. Indeed the determinant is onto modulo squares on this Cartan, and the old level is prime to $q$, so the determinant-one group acts transitively within each component by the full-level description. Thus $X_T$ is geometrically connected.

Put
$$
    A_j=\sum_{i=0}^{m-1}\binom ij\phi_i,\quad
    C_j=\binom{m-1}j-(-1)^j,\qquad 0\le j\le k .
$$
Each $C_j$ is divisible by $M$ because $j!$ is a unit at the primes of $M$. Use on $Y$ the simultaneous division equations
$$
                               [M]R_j=A_j\qquad(0\le j\le k).
$$
Write series $R(s)=\sum R_j s^j$, $A(s)=\sum A_j s^j$ with coefficients in the elliptic point group, working modulo $s^{k+1}$. Scalar series act by ordinary integer combinations. The change of summation index gives
$$
          A(s)(ty)=(1+s)^{-1}A(s)(y)+
                    \frac{(1+s)^m-1}{1+s}\,\phi_0(y).
$$
Consequently the lifted action of $t$ is
$$
            (y,R(s))\longmapsto
          \left(ty,(1+s)^{-1}R(s)+
              \frac{(1+s)^m-1}{M(1+s)}\,\phi_0(y)\right).            \tag{3}
$$
This expression is integral in the truncation. To verify its $m$-th power, write $u=(1+s)^{-1}$. Iterating gives
$$
          u^m R(s)+\frac{u((1+s)^m-1)}M
                   \sum_{i=0}^{m-1}u^{m-1-i}\phi_i(y)
       = u^m R(s)+\frac{1-u^m}M A(s)(y)=R(s).
$$
The coefficient $(1-u^m)/M$ is integral as well. Thus the action has the required order. Taking quotients at successive truncations gives the curves $Z_j$. Translation in the last coefficient by $E[M]$ commutes with the action at that truncation, so each arrow is an $E[M]$-torsor by étale descent. In particular $Z_0$ uses the horizontal equation $[M]R_0=-U$.

## Full geometric monodromy before descent

On either geometric component of $Y$, for each $p\mid M$ the differentials of all $q+1$ maps from the lines have just one relation modulo $p$, the constant vector. Here is the verification for the old marking used here. Pull back to the full level-two cover with the odd cyclic marking. It identifies with $X_0(24300)$, and passing across the $q$-isogeny commutes with this old identification by coprimality. Up to a fixed nonzero scalar the differential is the normalized differential of $E$. At an infinity cusp with parameter $Q$ given by a $q$-th root of the old Tate parameter, the $q$ finite lines have expansions
$$
              \sum_{s\ge1}a_s\zeta_q^{is}Q^s\,dQ/Q
                            \qquad (i\in\mathbf F_q)
$$
up to a common unit, in affine labels on the lines. The exceptional line begins in degree $q^2$ and has only multiples of $q^2$. For the two nonzero square classes of frequencies use $s=1$ and a prime $s$ split completely in $\mathbf Q(E[p])$ and a nonsquare modulo $q$. The latter exists by Chebotarev since the quadratic field of conductor $q$ ramifies at $q$ and the division field is unramified there. Its coefficient is $2\bmod p$. Acting by determinant-one diagonal relabelings gives every nonzero frequency on this same component. Fourier inversion of order $q$ now forces the weights on the finite lines to be constant. Subtracting the full relation leaves just the exceptional line, whose differential is nonzero by the first coefficient. This is the argument of [the nonsplit Cartan cover](../notes/2026-12-10-a-connected-cartan-cover-and-the-rational-cm-divisors-detecting-the-simultaneous-heegner-residues.md), which uses no condition on the projective Cartan for this step.

The weights defining $A_0,\ldots,A_k$ vanish on the two horizontal lines. A combination equal to a constant on all lines therefore has constant zero. Its values at orbit labels $0,\ldots,k$ force every coefficient zero by the triangular binomial matrix. Thus the differentials of $A_0,\ldots,A_k$ are independent in characteristic $p$. In particular no nontrivial combination modulo $p$ is a $p$-multiple as a map over the geometric generic fiber, even up to a constant. Such an identity would extend on good integral models after a finite extension, forcing the differential of the combination to vanish on reduction.

The geometric monodromy of the simultaneous division equations on a component is a subgroup of $E[M]^{k+1}$. Modulo $p$ it is stable under the Galois group of the determinant component field, the quadratic field of conductor $q$. The image on $E[p]$ is unchanged over this field by disjointness at $q$, and is absolutely irreducible for the sufficiently large $p$ by the CM image with interchange. Thus a proper image modulo $p$ would be killed by a nonzero scalar row on the copies of $E[p]$. The corresponding combination of the maps would then have a geometric $p$-division map, contrary to the preceding paragraph. Hence the monodromy is full modulo every $p\mid M$. It is full at every prime power by Nakayama and on the product by coprimality. Since $T$ interchanges the two components, this proves the asserted geometric connectedness after descent.

## One rational CM point

Choose the two fixed lines to correspond at $x$ to the two split ideals above $q$. The ordered pair is defined over $F$, giving $x_T$. Both quotient centers return to $x$ by class number one and preservation of the old markings. Thus $A_0$ vanishes there and $R_0=0$ defines $x_0$. By CM reciprocity a full projective basis $y$ over this marked pair is defined over $H_q$. The projective split Cartan orbit has order $m$ and is the ring class orbit of a downward line. In particular we may use $\phi_i(y)=\sigma^iP_q$.

In this fiber the lift criterion through layer $k$ is
$$
                         A_j(y)\in M E(H_q)\quad(1\le j\le k).       \tag{4}
$$
Indeed the equations follow on pulling back an $F$-point to $y$. Conversely $E(H_q)[M]=0$, since $H_q\subset F^{\rm ab}$ and the torsion there is finite by the class-number-one orbit calculation. Thus all division points in (4) are unique over $H_q$. The descent action (3) gives exactly their Galois transforms by uniqueness. This gives the unique $F$-point. Divisibility can be checked in the torsion-free group, and in its trace kernel, since division there preserves trace zero.

For $p\mid M$ and $1\le j\le k$, shifting the summation index gives on the trace kernel
$$
              z A_j(y)=C_jP_q+\sum_{i=1}^{j-1}(-1)^{j-i}A_i(y).
$$
Here each $C_j$ is in $m\mathbf Z_p$ since $p>j$, and $C_1=m$. It follows by induction that $A_j(y)$ is $(-1)^{j-1}m z^{-j}P_q$ plus a $\mathbf Z_p$-combination of the $m z^{-i}P_q$ for $1\le i<j$. The triangular change is invertible. This proves (1) since $z$ acts integrally on the trace kernel.

## Counting the fibers after reduction

Suppose now $M$ contains the full powers as in (2). The subgroup of $E(H_q)/M$ generated by $A_1(y), A_2(y)$ has order $de$. Indeed by the triangular change at each $p\mid M$ it is generated locally by
$$
                      a=m z^{-1}P_q,\qquad b=m z^{-2}P_q
                            \quad\bmod M .
$$
These expressions are integral at the indicated odd primes, and their orders there are exactly the corresponding parts of $d,e$ since $M$ contains the full powers. We verify independence. Under reflection $\iota$ we have $\iota P_q=-\sigma^\beta P_q$ up to torsion for some $\beta$ by the same marking involution as for the class-number-one orbit. Consequently, using $\iota z\iota^{-1}=-\sigma^{-1}z$, $za=0$ and $zb=a$ modulo $M$, we obtain
$$
                \iota a=a,\qquad
                \iota b=-b-(\beta+2)a .
$$
Thus $b+(\beta+2)a/2$ has negative sign and has the same order as $b$, since $1+(\beta+2)z/2$ acts invertibly on this span by $z^2=0$. The two signs are disjoint as $M$ is odd. This proves the claimed order, and $A_1(y)$ alone has order $d$.

For clarity, let $W$ be either of these two generated subgroups. The Kummer translation image on $W$ over $H_q(E[M])$ equals $\operatorname{Hom}(W,E[M])$. Indeed $H_q/F$ is totally ramified at the primes above $q$ by the class number one ring class description, while $F(E[M])/F$ is unramified there. Thus the division image over $H_q$ equals that over $F$. At each individual prime power this image contains the central scalar $-1$ and its linear span gives the full matrix algebra by absolute irreducibility modulo $p$ and lifting. The Kummer classes remain injective on restriction to that prime-power division field by the central scalar argument. Passage to the other division fields does not shrink this translation image, by the abelian CM extension over $H_q K$ and the scalar-weight argument of [the joint denominator law](../notes/2026-12-10-independent-prime-divisors-of-the-same-integral-heegner-orbit-denominator.md). The translation image is stable under matrix units, so on a $p$-part it consists of two copies of a subgroup of the dual of that part of $W$. If that subgroup were proper it would have a nonzero annihilator in $W$, contradicting injectivity. The different prime parts combine by coprimality.

It follows that the two simultaneous division fields over $H_q(E[M])$, for respectively one or two equations, have degrees $d^2$ and $(de)^2$. They are Galois over $\mathbf Q$ because the generated subgroups modulo $M$ are stable under $\sigma$ and reflection by the formulas above. For a prime $\ell$ split in $H_q(E[M])$, the full labeling and $M$-torsion are rational in the residue field. Thus the lift of $x_0$ exists in the indicated layer exactly when the corresponding Frobenius translation vanishes, since the fiber over $y$ is just the division equations and translation on the torsion is free. This event is independent of the chosen prime above $\ell$ by normality. Chebotarev now gives (2).