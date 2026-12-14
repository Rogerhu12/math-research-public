# R3526 — The complete old tame intersection as one Bernoulli row and three coefficients of products of weight-one divisor series

**状态：已证明（本文明确陈述的中间结论）；主目标尚未完成。**

完整原稿见 [来源笔记](../notes/2026-12-14-the-complete-old-tame-intersection-as-one-bernoulli-row-and-three-coefficients-of-products-of-weight-one-divisor-series.md)。以下保留全部证明正文。

# The complete old tame intersection as one Bernoulli row and three coefficients of products of weight-one divisor series

Let $X=X_0(32)$, $k$ its form, $\chi=(\,\cdot\,/41)$, and $\eta=\chi_{-8}$. Take $q>41$ odd and good away from 41, and $G$ an odd $p$-power quotient of $\mathbf F_q^\times$, where $p>3$ and $p\nmid41q$. Write $R=\mathbf Z_p[G]$ and $\psi:\mathbf F_q^\times\to R^\times$ for the tautological group element of the chosen quotient. Let $L=41q$. The following two absolute cycles on the **old elliptic curve itself** are our input:
$$
 \mathcal A=\sum_{a\bmod L}^{*}\chi(a)\psi(a)\gamma(a/L),\qquad
 e=(1-\iota)(\gamma(1/8)-\gamma(5/8)).
$$
Here $\iota$ is complex conjugation and $\gamma(r)=\{\infty,r\}$. The native $\mathcal A$ has both endpoints canceled by the old character. Its real period is the complete original symbol of $k\otimes\chi$ up to the old Gauss normalization, $\chi(q)$, and the known rescaling of the new variable by 41, as in the [genus-one Gauss formula](../notes/2026-12-14-one-integral-closed-cycle-on-the-genus-one-modular-curve-for-the-rank-two-twist-at-41-and-the-two-distinct-hecke-intersection-degrees.md). It is real since both characters are even. The two ends of the difference defining $e$ have the same cusp parameter at denominator eight, as $1=5\bmod4$. Its integral class is imaginary and nonzero. Indeed the half-translation acts on $X$ by $[-1]$, and the quarter-translation by a primitive fourth root. For the normalized modular integral $F$ this gives $F(5/8)=-F(1/8)$ and $F(1/8)=i\overline{F(1/8)}$ with the Fourier convention $F(z+1/4)=iF(z)$. The value $F(1/8)$ is nonzero since the cusps $1/8$ and $\infty$ are different points of the elliptic curve $X$ and its Abel map with origin $\infty$ is an isomorphism. Thus pairing with $e$ detects the full old real line up to a fixed nonzero integer.

Write $\xi_{41}=\chi$, $\xi_q=\psi$, with each character and its inverse extended by zero at nonunits of the corresponding modulus. For $S\subset\{41,q\}$ let $d_S=\prod_{\ell\in S}\ell$. Define characters with their displayed zero conventions by
$$
 A_S(c)=\prod_{\ell\notin S}\xi_\ell^{-1}(c),\quad
 H_S(h)=\eta(h)\prod_{\ell\in S}\xi_\ell(h),\quad
 M_S(m)=\eta(m)\prod_{\ell\notin S}\xi_\ell(m),\quad
 N_S(n)=\prod_{\ell\in S}\xi_\ell^{-1}(n).
$$
The products over $\ell\notin S$ are within $\{41,q\}$. For any pair $B,C$ use the positive divisor series
$$
 E^+_{B,C}(Q)=\sum_{u,v\ge1} B(u)C(v)Q^{uv}.
$$
At complex group characters these are the positive Fourier coefficients of the weight-one Eisenstein series of the indicated parity, allowing their standard imprimitive Euler factors. This definition uses only the positive coefficients and makes no use of a constant-term convention. Put
$$
 K_S=\eta(d_S)\prod_{\ell\notin S}\xi_\ell^{-1}(32)
                         \prod_{\ell\in S}\xi_\ell^{-1}(8).
$$
With the complex orientation of $X$, the exact identity in $R$ is
$$
 \begin{split}
 \mathcal A\cdot e={}&
   \eta(-41q)\,\chi(8)^{-1}\psi(8)^{-1}
       \sum_{b\bmod 328q}^{*}\eta(b)\chi(b)\psi(b)\,B_1(b/(328q))\\
 &+2\sum_{S\subset\{41,q\}} K_S\,
     [Q^{41q/d_S}]\,
     E^+_{A_S,H_S}(Q^4)\,E^+_{M_S,N_S}(Q),                         \tag{1}
 \end{split}
$$
where $B_1(z)=\{z\}-1/2$. The coefficient at $1$ in the final term is zero by positivity, leaving just the indices **$41q,q,41$**. In particular (1) keeps the entire $q$-sheet contribution which is lost if one retains only a finite list of small crossings at the higher level. Its left side is an old elliptic intersection, with no new-level projector or unknown contribution from a Prym.

Write $d_0,d_1:X_0(32q)\to X$ for the two degeneracies and $A_Z$ for the native quadratic cycle at that level. Its middle-end pushforward is zero. On $q=5\bmod8$, multiplication by $q$ exchanges $1/8,5/8$ modulo one; hence the two old images of the same reference $e_Z$ are $e,-e$. The identity of the [two Steinberg signs](../notes/2026-12-14-two-exact-steinberg-sign-intersections-of-the-entire-native-cycle-and-opposite-poles-in-the-conductor-q-and-q-squared-parts.md) yields
$$
 \big((U_q-1)(1-W_q)A_Z\big)\cdot e_Z
               =d_{0,*}A_Z\cdot d_{1,*}e_Z=-d_{0,*}A_Z\cdot e .
$$
Thus the degree-two angular specialization of (1) computes precisely this signed old extraction, with the indicated minus sign. Acting on the reference instead requires the adjoint in the reversed order.

## Boundary and crossing multiplicities

The initial-cusp contribution to (1) is the native outgoing weights summed against the Bernoulli step of the reference, as in the [oriented intersection calculation](../notes/2026-12-14-an-independent-unit-intersection-of-the-entire-native-tame-cycle-and-its-exact-elliptic-and-prym-components-on-the-two-line-curve.md). The four signed test numerators are exactly weighted by $\eta(v)$ for $v=1,3,5,7\bmod8$. There is no common outgoing ray and the terminal cusps on the two curves of paths have different old denominator types, one and eight. Substituting $b=8a-vL\bmod8L$ into the Bernoulli sum gives the first term of (1): $b=-vL\bmod8$ and $b=8a\bmod L$. All denominators there are $p$-units.

For the interior let $v$ be one of these four odd representatives, and act on $\gamma(v/8)$ by $\left(\begin{smallmatrix}a&b\\32c&d\end{smallmatrix}\right)\in\Gamma_0(32)$ with $c>0$, using simultaneous sign. Write $a'$ for the native numerator. Put
$$
 M=32c a'-41q a,\qquad l=4cv+d,\qquad h= Mv+8(a'd-41qb).
$$
An actual interior crossing requires $-41q<Ml<0$ by the strict interval test at the two endpoints of the translated path. Its sign is $-\operatorname{sgn}(l)$. Direct use of $ad-32cb=1$ gives $4ch-Ml=41q$, so $h$ is positive. Write $l=\epsilon n$, $M=-\epsilon m$ with $m,n>0$. We obtain
$$
           4ch+mn=41q,\qquad h=-\epsilon m v\bmod8 .                \tag{2}
$$
In particular $m,n$ are odd. The $c=0$ translates have no interior crossing. Vertical coincidences cannot occur with the distinct old cusp types. When $l=0$ the translated final cusp is infinity, also impossible for its type.

Here are all primitivity conditions in the converse. For a solution of (2) put $d=\epsilon n-4cv$ and $b'=(h-Mv)/8$. Then $32c b'-Md=41q$. We need $\gcd(32c,d)=1$ to choose $a$ inverse to $d$ modulo $32c$ and hence a determinant-one matrix. With that choice $a'=(M+41qa)/(32c)$ is integral. The primitivity of $a'$ modulo $41q$ is equivalent to $\gcd(M,b')=1$: the integral matrix taking $(a',41q)$ to $(M,b')$ has determinant one. Each of these two gcds divides $41q$, so it suffices to check 41 and $q$ separately. The unique choice of $a\bmod32c$ gives one native numerator modulo $41q$. Translating the lifted geodesic adjusts to the chosen representative. The projective group has no elliptic stabilizers here and the rational geodesic has trivial oriented stabilizer, so this counts its multiplicity exactly.

For either $\ell=41,q$ there are just two possibilities:

* If $\ell\nmid c$, then $\ell\nmid M$ is necessary and sufficient locally. The two gcd tests follow, and the native residue is $M/(32c)\bmod\ell$. Indeed $M=32ca'\bmod\ell$.
* If $\ell\mid c$, the determinant and native-unit conditions require $\ell\mid M$ and both $n,h$ units modulo $\ell$. Conversely these conditions give $d=\epsilon n\bmod\ell$ and $b'=h/8\bmod\ell$, both units, so both gcd tests hold. From $b'=a'd-41qb$ the native residue is $h/(8\epsilon n)\bmod\ell$.

Both native characters are even. For a set $S$ of primes in the second case divide the two positive variables $c,m$ by $d_S$. Equation (2) becomes $4ch+mn=41q/d_S$ in the new variables. At $\ell\notin S$ the native argument is $m/(32c)$ up to sign, and at $\ell\in S$ it is $h/(8n)$ up to sign. Their unit conditions are exactly the zero conventions in the four characters of (1). This includes higher individual powers of either prime in the four variables.

Finally sum the crossing signs over the four test numerators weighted by $\eta(v)$. For fixed original $m,h$ odd and each $\epsilon$ the congruence in (2) picks exactly $v=-\epsilon h/m\bmod8$. Its weight times $-\epsilon$ is $\eta(hm)$ since $\eta$ is odd. The two signs therefore give $2\eta(hm)$. If $h$ is even there is no $v$ and the character is zero. Dividing $m$ by $d_S$ produces the displayed factor $\eta(d_S)$. This proves both the coefficients and constants in (1).

## A small genuine contribution and the two large coefficients

For an example at positive depth, take $q=5\bmod8$, $\chi(q)=-1$, with the original $E_{41}[p^a]$-identity and two-point marking. Impose $j(37)=x$ a unit and all other rational primes at most 41 of angular value zero. These conditions are compatible at each sufficiently large split $p$ by the independent tame radicals argument of the Steinberg-sign calculation. The term $S=\{q\}$ has index 41. For its angular label to involve 37 one must have $n=37$ rather than $h=37$, since $4ch<41$. Then $c=h=m=1$ is forced. The factor on this label is $2\eta(q)$ with the stated markings and $\chi(32)=1$. Its quadratic coefficient in (1) is $2\eta(q)\binom{-x}{2}$, which for the symmetrized weighting becomes $\eta(q)x^2$, a unit. This is an actual term of the native old identity. The terms at $41q,q$ and the boundary remain present. In this example the boundary's trivial angular augmentation vanishes because $\chi(q)\eta(q)=1$.

The earlier [level-eleven rank-two twist and full Farey coefficient](../notes/2026-12-07-a-rank-two-level-eleven-twist-and-the-full-farey-coefficient.md) already gave a complete additive determinant sum $us+vt=47q$ and its endpoint term for the non-CM twist of discriminant $-47$. The [full-level cusp cycle](../notes/2026-12-14-one-absolute-cycle-at-full-level-and-all-its-cyclic-quotient-maps-recover-the-entire-original-cusp-row-on-the-old-elliptic-curve.md) cited that comparison and realized additive shifts of the physical row on $X_0(32)$. The contribution in (1) is the single $\chi_{-8}$ kernel for the specified pair of eighth-denominator cusps, the local primitivity alternatives, and the three separated divisor-product coefficients for $E_{41}$. Products of weight-one Eisenstein series and modular-symbol intersections are classical; see [Borisov and Gunnells, Toric modular forms and nonvanishing of L-functions](https://arxiv.org/abs/math/9910141). Formula (1) is the direct arithmetic of these eight-denominator paths, including the two local primitivity alternatives at each of 41 and $q$, the boundary sign, and the full old group-ring variable before taking a derivative. A bound or a second independent relation for the two growing Fourier coefficients is still needed to prevent cancellation in the desired native quadratic coefficient.
