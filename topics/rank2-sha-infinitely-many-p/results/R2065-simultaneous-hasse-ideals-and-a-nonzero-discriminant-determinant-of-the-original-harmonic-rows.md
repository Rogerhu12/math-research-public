# R2065 — Simultaneous Hasse ideals and a nonzero discriminant determinant of the original harmonic rows

**状态：已证明（本文明确陈述的中间结论）；主目标尚未完成。**

完整原稿见 [来源笔记](../notes/2026-12-11-simultaneous-hasse-ideals-and-a-nonzero-discriminant-determinant-of-the-original-harmonic-rows.md)。以下保留全部证明正文。

# Simultaneous Hasse ideals and a nonzero discriminant determinant of the original harmonic rows

We use the fixed modular selector and the full polynomial $P_r(Y)$ of [the fixed harmonic Jacobi series](../notes/2026-12-11-a-fixed-harmonic-jacobi-series-two-fully-divisible-rows-and-simultaneous-prime-power-returns-of-the-original-tangent.md), for $r\equiv5\bmod6$. In particular $s=\eta^4$, $Y=E_6/s^3$, $X=E_4/s^2$, $Y_0^2=-1728$, and the original marked harmonic trace is exactly
$$
        Z_r/s^{(r+1)/2}=(Y+Y_0)P_r(Y)/X.
$$
Its marked value $P_r(Y_0)$ is $c_0c_1^r u_{r+1}(C)$ with the same fixed algebraic units outside a finite set. The polynomial $P_5$ is nonzero since $u_6(C)=35\cdot6!$. All polynomials are taken over a single number field $K'$. Remove finitely many primes, including those ramified in $K'$ and the bad primes of the fixed objects.

For both reductions we prove a whole-polynomial ideal constraint with a digit-free range, compute its elementary divisors, and apply it to one explicitly specified nonzero determinant coefficient. On the infinite sequence of weights $r=\ell+4$ with $\ell$ a sufficiently large split prime, the proven finite-place contribution to its log norm is at least $r^2\log r/12-O(r^2)$. Its archimedean log norm is at most $r^2\log r/6+O(r^2)$. Both estimates refer to the same determinant coefficient and include the exterior denominator. This comparison still has a gap in the leading constants.

## The full mixed ideal at every good study prime

For a good rational prime $p$ let $L_p=p-1$ if $p$ splits in $\mathbf Q(\sqrt{-3})$, and let $L_p=p^2-1$ if it is inert. Put $e=L_p/(p-1)$, $A=E_{p-1}(\sigma)$ and
$$
             T_p(Y)=A^e/s^{L_p/2},\qquad t_p=L_p/6 .
$$
This is a monic polynomial of degree $t_p$ on the fixed $Y$-line. Indeed its weight is zero, it is invariant under the order-three action on $X_\eta$ because $3\mid L_p/2$, and it has only the cusp pole. The leading Tate term is $q_6^{-L_p/2}$ whereas $Y$ starts with $q_6^{-3}$. The Fourier coefficients and the resulting polynomial are integral at $p$. Keeping the full $Y$-line is useful for split $p\equiv7\bmod12$: the polynomial is then odd in $Y$ and its degree still costs just $(p-1)/6$.

On this polynomial family use the operation
$$
         (\Delta_pP)_r=P_{r+L_p}-T_p P_r .
$$
For every $m\ge0$ one has
$$
          (\Delta_p^mP)_r\in p^{\min(m,r)}\mathcal O_{K',v}[Y],
            \qquad v\mid p.                                          \tag{1}
$$
To prove this first put all $f_{r+iL_p}$ at the same weight $r+mL_p+1$, multiplying the $i$th summand by $A^{e(m-i)}$. The actual Fourier expression for their alternating binomial sum at the original cusp is
$$
    \sum_a H(a)e^{\pi i Na/270}\,q^{Na/270}\,
                         a^r(a^{L_p}-A^e)^m .
$$
At a $v$-unit of the CM lattice, $a^{L_p}\equiv1\bmod p$ by the residue field of the CM field itself, including at both split places. The coefficients of $H$ require no Frobenius operation. The entire series $A^e$ reduces to one. If $a$ is not a unit, $a^r$ supplies at least $r$ copies of $p$; the fixed old dual lattice has no denominator at $p$. This proves divisibility on the tame form, by the expansion principle; equivalently at each cusp the common Weil transform retains the same calculation. The old selector, trace, and division by the corresponding power of $s$ on the affine curve preserve the asserted integrality. Taking out $(Y+Y_0)/X$ in the polynomial representation is integral by the distinct monic Laurent terms at the cusp. The resulting expression is exactly $\Delta_p^mP$, proving (1).

For every weight $R\equiv5\bmod6$ put $k=\lfloor R/(L_p+1)\rfloor$. Then $r=R-kL_p$ satisfies $r\equiv5\bmod6$ and $r\ge k$. Newton's finite binomial expansion of the shift gives
$$
     P_R=\sum_{i=0}^k {k\choose i}T_p^{\,k-i}(\Delta_p^iP)_r
           \ \in\ (p,T_p)^{\,k}\mathcal O_{K',v}[Y].                \tag{2}
$$
This holds for all sufficiently large $p$, including those with $p+1\nmid R+1$ and all split primes. For instance, on the degree-$D$ coefficient lattice use the integral unit triangular basis $T_p^iY^j$, $0\le j<t_p$, $it_p+j\le D$. The exact intersection of the ambient ideal $(p,T_p)^k$ with that lattice requires its corresponding coefficients to be in $p^{(k-i)_+}$. This follows also by repeated Euclidean division by the monic $T_p$. Thus its elementary divisors are exactly those powers, with their indicated basis multiplicities. The single polynomial is proved to lie in this lattice; equality of its own valuations with each of those exponents is not required.

At inert primes $T_p$ has a zero of order at least $(p+1)/3$ at each of $Y=\pm Y_0$ in the $Y$ coordinate. This follows from $A(\omega)=0$ in characteristic zero, invariance of the level-one form at both lifts, and the ramification index three on the $Y$-line. At an ordinary split prime both such points are ordinary and $T_p(Y_0)$ is a unit. In that case the local strength of (2) is spread over the other, genuinely supersingular points. The special fiber polynomial $\bar T_p$ at a split prime is squarefree. Indeed the Hasse invariant has simple zeros on the smooth tame modular curve, and the map $X_\eta\to\mathbf P^1_Y$ is unramified away from the two points with $X=0$ and the cusp. None of those points is a Hasse zero when $p$ splits.

## A fixed sequence with uniformly bounded multiplicities in characteristic zero

Let $\ell$ run over good split primes, and take $R=\ell+4$. The first step of (1) gives
$$
              P_R\equiv T_\ell P_5\pmod\ell .                        \tag{3}
$$
At large $\ell$ both the leading coefficient and a nonzero coefficient of the fixed $P_5$ are units. Put $d=\deg P_R$. The upper bound $1+3d\le(R+1)/2+J$ from the original cusp and (3) give
$$
                        d=R/6+O(1).
$$
The degree drop upon reduction is bounded by a fixed constant. In the affine line every root multiplicity of $\bar P_R$ is at most $1+\deg P_5$, by squarefreeness of $\bar T_\ell$; the homogeneous degree drop at infinity is bounded as well. The homogeneous form of $P_R$ is primitive at $\ell$ by (3). Specialize any one geometric characteristic-zero root in $\mathbf P^1$ over a finite local extension, using primitive homogeneous coordinates. The root multiplicity in the special fiber is at least its characteristic-zero multiplicity, even when several roots coalesce. This follows by factoring the primitive homogeneous polynomial over the valuation ring; all primitive linear factors remain nonzero after reduction. Consequently **every** root of $P_R$ in characteristic zero has multiplicity at most a fixed $C$, independently of $\ell$. In particular $P_R$ has $\gg R$ distinct roots.

Define the polynomial in a new variable $z$ by the actual Sylvester determinant
$$
                  \mathcal R_R(z)=
                       \operatorname{Res}_Y(P_R(Y),P_R(Y+z)).
$$
For nonconstant $P_R$, this polynomial is nonzero, since a nonzero transcendental translation cannot be the difference of two algebraic roots. If the distinct roots have multiplicities $m_\alpha$, its first nonzero coefficient occurs at
$$
       j_R=\sum_\alpha m_\alpha^2\le Cd,\qquad
       \mathcal I_R=[z^{j_R}]\mathcal R_R(z)\ne0.                   \tag{4}
$$
This follows by factoring the resultant over the roots. It removes all exact characteristic-zero diagonal collisions, including repetitions. By (3) the precision lost in using this one specific coefficient will be at most $O(R)$ per prime.

## The resultant bound over the Gauss valuation

We give the local bound with the degree and content paid. Work in an unramified local coefficient ring, let $T$ be a monic polynomial of degree $t$, and let $P$ be a nonzero polynomial of degree $d$. Suppose $P\in(p,T)^b$ with $tb\le d$. Then
$$
          v_{\rm Gauss}\!\left(\operatorname{Res}_Y
                             (P(Y),P(Y+pz))\right)\ge t b^2 .          \tag{5}
$$
Use the Gauss valuation on the field generated by the indeterminate $z$; its residue is transcendental. Substitution $Y\mapsto Y+pz$ preserves the ideal, since $T(Y+pz)\equiv T(Y)\bmod p$. Both polynomials have the same $p$-content $c$. Dividing out each content leaves primitive polynomials in $(p,T)^{(b-c)_+}$ by the monic basis calculation after (2). Their homogeneous forms of degree $d$ have no common point on the generic projective line and no common vertical component.

For clarity, the valuation of the primitive resultant is the sum of their local intersection lengths, with residue degrees. This can be seen by twisting the Koszul sequence of the two forms on $\mathbf P^1$ by $2d-1$. The term on the left is $\mathcal O(-1)$, with zero cohomology. The cokernel on sections of the two degree-$(d-1)$ polynomial rows is therefore the section module of the finite intersection scheme, with the same total length. Its determinant is the Sylvester resultant. At each finite root of $\bar T$, with residue multiplicity $u$, the ideal $(p,T)$ is a parameter ideal of colength $u$ in a regular local ring of dimension two. When $c<b$ the ideal defined by the two primitive forms there is another parameter ideal, contained in $(p,T)^{b-c}$. By monotonicity of Hilbert–Samuel multiplicities its length is at least $u(b-c)^2$: for a parameter ideal in this Cohen–Macaulay ring its multiplicity is its colength, and taking the $(b-c)$th power multiplies multiplicity by $(b-c)^2$. These statements also follow by counting the graded pieces of the powers of the two-generator regular sequence. The sum of $u$ with residue degrees is $t$. Restoring the contents contributes $2dc$. If $c<b$, $2dc+t(b-c)^2\ge tb^2$ since $d\ge tb$; if $c\ge b$ the contents alone suffice. This proves (5), including nonsquarefree reduction of $T$.

For the row in (4) use
$$
       b_p=\min\left(\left\lfloor\frac R{L_p+1}\right\rfloor,
                     \left\lfloor\frac d{t_p}\right\rfloor\right).
$$
Every coefficient of $\mathcal R_R(pz)$ has valuation at least $t_pb_p^2$. In particular
$$
           v_p(\mathcal I_R)\ge t_pb_p^2-j_R .                        \tag{6}
$$
This uses the same $\mathcal I_R$ at every place, with no ad hoc choice among different minors. At all the good primes $\mathcal I_R$ is integral irrespective of the sign of (6).

## Global finite and complex estimates on that coefficient

For split $p\le R$, $t_p=(p-1)/6$ and $b_p=R/p+O(1)$ uniformly because $d=R/6+O(1)$. Hence
$$
        t_pb_p^2
           =\frac{R^2}{6p}+O(R^2/p^2+R+p).
$$
The constants are absolute once the original rows are fixed. Sum (6) weighted by $\log p$ over all good split primes up to $R$. The ordinary progression estimate $\sum_{p\le R,\ p\equiv1\bmod3}\log p/p=\tfrac12\log R+O(1)$ is the partial-summation form of the prime number theorem for the fixed progression; $\sum_{p\le R}\log p=O(R)$. Also $j_R=O(R)$ and $\sum_p\log p/p^2<\infty$. Therefore the normalized contribution from these places is at least
$$
                         \frac{R^2}{12}\log R-O(R^2).                \tag{7}
$$
Here valuations are normalized by $v(p)=1$ and weighted by local degrees divided by $[K':\mathbf Q]$. The bound holds at every $v\mid p$. The same (6) applies at inert primes with $t_p=(p^2-1)/6$. Summing their available terms $t_p b_p^2\log p$ gives $O(R^2)$, since $b_p\le R/p^2$. This last statement bounds that guaranteed term, not all actual valuations.

There is a fixed positive integer $D$ with $D^{R+1}P_R(Y)\in\mathcal O_{K'}[Y]$. The same cusp prefix proof as for the marked Jacobi row applies: all needed prefixes have length $O(R+1)$, the old coordinate denominators in the harmonic polynomial occur to power at most $R$, the fixed modular selectors have exponentially bounded prefix denominators, and the triangular recovery of $P_R$ uses integral Laurent monomials. Set $I_R=D^{2d(R+1)}\mathcal I_R$. This is a nonzero algebraic integer, because the resultant is bihomogeneous of degrees $d,d$. Its denominator correction contributes $O(R^2)$ to each archimedean log bound and leaves (7) valid away from the fixed exclusions.

For every complex embedding one has
$$
                 \log\max(1,\|P_R\|_1)
                      \le (R/2)\log R+O(R).
$$
Indeed evaluate on a fixed circle $|Y|=C_0>1$ avoiding $\pm Y_0$. The finitely many inverse modular chart pieces above that compact circle are away from the cusps and the selector pole, and the Hodge trivializer $s$ is bounded away from zero there in fixed frames. In the theta expansion at any such chart the absolute value is bounded by a constant to the $R+1$ times a sum of $|a|^R\exp(-c|a|^2)$ on a fixed finite union of planar lattices with $c>0$. Extracting half the Gaussian for summability and maximizing $x^R\exp(-cx^2/2)$ gives $O(1)^{R+1}R^{R/2}$. This bounds $Z_R/s^{(R+1)/2}$ on the circle, thus bounds $P_R$ there using the fixed rational prefactor. Cauchy's coefficient estimate on $|Y|=C_0$ bounds its full coefficient sum by a fixed multiple of that supremum. For conjugated data the finitely many old coefficients and functions are conjugated, the lattice may be conjugated, and the Tate expansions give the same bound. All constants can therefore be taken uniformly over the fixed field.

On $|z|=1$, coefficient sums after replacing $Y$ by $Y+z$ grow by at most $2^d$. Hadamard's bound on the $2d$ Sylvester rows gives $\log|\mathcal R_R(z)|\le 2d((R/2)\log R+O(R))+O(d^2)$. Cauchy's estimate applies to the particular coefficient (4). Consequently
$$
 \frac{R^2}{12}\log R-O(R^2)\ \le\
       \frac{\log|N_{K'/\mathbf Q}(I_R)|}{[K':\mathbf Q]}
              \ \le\ \frac{R^2}{6}\log R+O(R^2).                    \tag{8}
$$
The lower and upper estimates are unconditional. The mixed ideal at an ordinary study place controls all the other supersingular roots in $Y$, while the original $Y_0$ is ordinary there. The additional native zero available under the bad hypothesis at an inert study place lies at the prescribed $Y_0$ and does not, by itself, force all the roots contributing to (6) to coalesce one order further.
