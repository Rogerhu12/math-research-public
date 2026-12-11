# R2116 — The exact two-column Hecke series and many unit pieces of each ordinary carry

**状态：已证明（本文明确陈述的中间结论）；主目标尚未完成。**

完整原稿见 [来源笔记](../notes/2026-12-11-the-exact-two-column-hecke-series-and-many-unit-pieces-of-each-ordinary-carry.md)。以下保留全部证明正文。

# The exact two-column Hecke series and many unit pieces of each ordinary carry

Use [the common row](../notes/2026-12-11-a-single-residue-class-of-the-ordinary-table-at-every-precision-and-a-common-row-on-bounded-weights.md), including its strong split ray, and [the two multiplicative differences](../notes/2026-12-11-two-multiplicative-differences-of-one-global-sequence-at-every-index-and-the-complete-ordinary-symbol.md). We keep $p=\pi\bar\pi$, the direction embedding at $(\pi)$, $u=\bar\pi$ the unit root for $B=E_{2025}$, and $a_p=u+\pi$. Use $w(a,b)$ for the original integer table and $w_0(a,b)$ for its full diamond trace. For $k\ge1$ put $H_k=(\mathbf Z/p^k)^\times$, with $\mathcal O_K/\pi^k=\mathbf Z/p^k$. Write $W_k(j)$ for the old weight on the primitive image line $(1,j)$ of determinant $p^k$ from [the repeated shell](../notes/2026-12-11-the-repeated-prime-shell-at-its-own-study-prime-and-the-integral-ordinary-point-quotient.md), using exactly the same clearing as $w$. Use $W_0=0$. These are the untraced weights, of fixed finite image.

Before any logarithm define the classical series
$$
 K_{k,j}=\sum_{\substack{\pi\nmid a b\\ b/a\equiv j\bmod\pi^k}}
                        w(a,b) q^{Na+Nb},\qquad j\in H_k .
$$
The two coordinates are in $\mathcal O_K$. Write $U=U_p,\ V=V_p$ for Fourier operations, and $F$ for the original weight-two series supported on $1\bmod720$. We prove an identity in characteristic zero at **all** Fourier coefficients:
$$
 \boxed{\displaystyle
 U^{k-1}(U+1)K_{k,j}
     =12\left(W_k(j) F-W_{k-1}(j\bmod p^{k-1})\,VF\right).}       \tag{1}
$$
There is also an exact unprojected first-digit formula using just norm $p$ representatives, given in Section 4. We apply (1) to the original row, including its raw additive carries, and obtain a positive proportion of unit contributions in every prescribed nonzero class of $b\bmod\pi$, with every choice of its lift.

## 1. Counting both columns

Fix $n=p^{r-1}m,\ r\ge k,\ p\nmid m$. The coefficient at $n$ of $UK_{k,j}$ counts the norm-$pn$ matrices
$$
               D(a,b)=\begin{pmatrix}a&-\bar b\\ b&\bar a\end{pmatrix}
$$
whose first column has both entries units at $\pi$ and the required slope. On a primitive image of unit slope at least one column has this property. If only the second column does, right multiplication by $D(0,1)$ exchanges the two columns up to a sign and preserves the weight. Thus the count still missing is the first-column count with its second column zero modulo $\pi$. These matrices have $\bar\pi\mid a,b$. Removing that factor in both entries preserves the first-column slope, does not change the weight on the ray, and gives exactly the coefficient at $n$ of $K_{k,j}$. If both columns are units, the matrix was already included once, with no further contribution. This proves that the coefficient of $(U+1)K_{k,j}$ counts every primitive image of the specified type once.

The unmarked Hecke identity (5) and the image-ideal argument of Section 3 of the two differences thus give this coefficient as
$$
        12a^*(m)\sum_{\substack{t\in H_r\\t\equiv j\bmod p^k}}W_r(t),
                 \qquad a^*(m)=[q^m]F .
$$
These are sums of integers: the image label is used only as a condition. The projection recurrence (5) of the repeated shell gives the sum as
$$
                 a_{p^{r-k}}(B)W_k(j)
                        -a_{p^{r-k-1}}(B)W_{k-1}(j\bmod p^{k-1}),
$$
with the negative-index coefficient zero. At $r=k+1$ this is exactly the one-step relation, with no extra $p$ in front of the inflation. Further steps use the two-root recurrence because projecting a whole inflated fiber contributes $p$. This proves (1).

Write $K^0_{k,j}$ for replacement by $w_0$ and $F^0$ for the unnormalized diamond trace of $F$ to $X_0(N)$. Then (1) holds with $K^0_{k,j},F^0$ and with the **same** $W_k,W_{k-1}$. Indeed at level $Np^k$ each old diamond can be lifted trivially on the $p$-part. The cosets of the lattice $720\pi^k\mathcal O_K$ in each coordinate have discriminant level dividing $Np^k$, and both entries of a residue pair are scaled simultaneously, so their ratio is unchanged. The diamond formula is the one in Section 1 of [the linear shell test](../notes/2026-12-11-linear-shell-length-at-every-precision-for-the-original-ordinary-derivative-and-one-global-product.md). Old diamonds commute with $U,V$ for this calculation. Equivalently view the equality on a common level divisible by $Np^{k+1}$, and use the same diamond on every degeneracy map. At this ray $p\equiv1\bmod N$; the old trace has exactly the same multiplicity as on the level without $p$.

## 2. The ordinary functional and simultaneous label restrictions

Write $L=L_Y$ for the bounded residue functional of [the complete ordinary coefficient](../notes/2026-12-11-the-complete-ordinary-linear-coefficient-as-a-residue-on-one-fixed-elliptic-curve.md), now on the rational quotient after trace as in (4) of the linear shell test. We use $L(G)$ for $L(G\,dq/q)$. In particular $L(F^0)=c,\ L(VF^0)=c/u,\ L(H_0)=S_p\Lambda_p^*$. We claim
$$
 \boxed{\displaystyle
        L(K^0_{k,j})=
          \frac{12c}{u^{k-1}(u+1)}
               \left(W_k(j)-u^{-1}W_{k-1}(j\bmod p^{k-1})\right).} \tag{2}
$$

For clarity we justify using the weight-two functional on these series. The indicator $1_{b/a\equiv j\bmod\pi^k}$ on $\pi\nmid ab$ factors through the joint specification of the ratio of Teichmüller characters and the residue of $l_p(b)-l_p(a)$ modulo $p^{k-1}$. For fixed $k$ the second indicator is a uniform limit of polynomials of that difference with rational $p$-adic coefficients. Indeed for a periodic function of period $d=p^{k-1}$ on the nonnegative integers the forward difference $\Delta^d$ kills it modulo $p$, by the binomial theorem. Iteration gives divisibility by $p^h$ after $hd$ differences. Newton interpolation therefore truncates modulo $p^h$ at order $hd-1$, and the expansion on $\mathbf Z_p$ follows by continuity of the binomial polynomials. This applies also to $d=1$. Multiplication of the indicator by $l_p(b)-l_p(a)$ is treated by multiplying the polynomial by this variable.

Use the two weight variables of the common row
$$
     X_b=b^{p-1}/A,\qquad X_a=a^{p-1}/A,\qquad A=E_{p-1}.
$$
On units the difference of logarithms divided by $(p-1)L_p$ is $l_p(b)-l_p(a)$, with the Hasse lift canceled. A product of two Teichmüller powers of exponents $i,j'\in[0,p-2]$ is represented using
$$
    a^i b^{j'} A^{-(i+j')/(p-1)}
                         X_a^{-i/(p-1)}X_b^{-j'/(p-1)}.
$$
For a ratio character $i+j'$ is divisible by $p-1$. Taylor interpolation at one after introducing large positive powers of both $X_a,X_b$, as in the common row, realizes the entire series modulo each precision as integral ordinary differentials of weight two. Indeed after clearing Hasse powers the monomials have harmonic polynomials holomorphic in both independent coordinates, now of positive total degree. The nonunit part is removed by the initial powers. The same approximation with the classical $T_p$ in the numerator realizes each fixed power of $U$, by increasing those initial powers so the second Hecke term disappears to the desired precision. Here when clearing the denominator one uses powers of $A\equiv1\bmod p$: for an approximation modulo $p^H$ one may further enlarge its denominator power to a multiple of $p^H$, multiplying its numerator correspondingly. Thus this denominator has expansion one to that precision and the $q$-expansion argument applies also after taking $T_p$. Equality of the resulting limits with Frobenius trace is as in the complete coefficient. Applying $L(U\eta)=u L(\eta)$ to the traced (1) proves (2).

Use the same procedure for the extra condition $b\equiv v\bmod\pi$, $v\in\mathbf F_p^\times$, and for the factor $l_p(b/s_v)$ where $s_v\in\mathcal O_K$ is any lift. The simultaneous angular degree in the Hasse-root cover is now the exponent of the extra character in $b$, modulo $p-1$. Odd degrees vanish by simultaneous negation. The factor $l_p(b/s_v)$ uses the homogeneous contribution $\log X_b/((p-1)L_p)-l_p(s_v)$ and one further contribution $\mathcal L=\log A/((p-1)L_p)$. This is exactly the second copy of the angular spaces separated by the Artin–Schreier calculation in the common row. There is no need to allow higher powers of $\mathcal L$: all ratio logarithms already have it canceled. Thus one and the same extension of the row, using sufficiently large lattices in (7) there, reads every label considered at the chosen precision. On the extra $b$-condition it takes $1/(p-1)$ times the zero simultaneous angle and kills the $\mathcal L$ correction. In the zero angle the uncorrected logarithmic factor therefore has the same reading as its homogeneous contribution.

For $k=2$ and precision one this common row can use $O(p^4)$ coefficients. Here the indicator on the logarithm difference is a polynomial of degree $p-1$ with integral coefficients before substituting that difference, by $1-(x-l_p(j))^{p-1}$. The number of logarithms in each monomial is at most $p$, costing at most $p$ factors of $L_p^{-1}$. In degree $d'$ the denominator allowance from their Taylor series is at most $d'/(p-1)$ further powers of $p$, by $v_p(i)\le(i-1)/(p-1)$. Binomial factors with integral exponents in $\mathbf Z_p$ are integral. Thus initial powers $4p$ of each $X_a,X_b$, with Taylor truncations in each through degree $4p-1$ after division by the initial powers, suffice, including for nonunits. The common denominator exponent $m$ in (5) of the common row may be taken $20p$; that proof gives length $O(p^3m)$. This is a simultaneous extension of the same prescription, including on all inputs of the earlier row. The additional lattice is used to control the ratio restrictions.

## 3. Unit pieces of the original logarithm in every nonzero class

Fix $v$ and its lift. Use $k=2$ and take the above common row modulo $p$. Let $M_v(j)$ be its value on
$$
     \sum_{\substack{\pi\nmid ab,\ b/a\equiv j\bmod\pi^2\\
                        b\equiv v\bmod\pi}}
             w_0(a,b)\,l_p(b/s_v)\,q^{Na+Nb}.
$$
Then, with $j\in H_2$,
$$
 \boxed{\displaystyle
       M_v(j)+M_v(j^{-1})=
          \frac{12c\, l_p(j)}{(p-1)u(u+1)}
               \left(W_2(j)-u^{-1}W_1(j\bmod p)\right)\bmod p .}  \tag{3}
$$
Indeed first remove the extra $b$-condition by the simultaneous angle rule of Section 2, contributing $1/(p-1)$. In the second term exchange $a,b$; the weight changes sign. The homogeneous factors then subtract to $l_p(b/a)$, with both the Hasse correction and the calibration $l_p(s_v)$ canceled. Modulo $p$ the result is $l_p(j)K^0_{2,j}$. Apply (2).

These pieces account for a fixed **unit** multiple of the total derivative:
$$
              \sum_{j\in H_2}M_v(j)
                    = \frac{u-1}{u(p-1)}\,S_p\Lambda_p^*\bmod p .
                                                                    \tag{4}
$$
To see the missing part precisely, let $K_{\log}$ be the sum over $\pi\nmid ab$ with weight $w_0(a,b)l_p(b/a)$, without either extra label. We have
$$
                            U K_{\log}=2(U-1) H_0 .
$$
By the exchange sign the two coordinate logarithms in $K_{\log}$ give equal contributions. At a norm divisible by $p$, the terms in $H_0$ with $\pi\mid a$ have $\bar\pi\mid b$ since $\pi\nmid b$. Removing $\pi$ from the first and $\bar\pi$ from the second gives the complete $H_0$ coefficient at the divided norm. The added logarithm of $\bar\pi$ cancels by the same zero weight as in (5) of the linear shell test. This proves the identity. Summing (3) is equivalent to taking $L(K_{\log})/(p-1)$ for twice the sum, giving (4). Here $u\ne\pm1\bmod p$ on the ray.

For **every** sufficiently large prime on this ray at least $\gg p^2$ of the pairs in (3) have nonzero right side. Thus $\gg p^2$ individual $M_v(j)$ are units for every $v$ and every choice of its lift. We prove the support assertion uniformly. Let $W>0$ be the maximum of the absolute value of $w$ on norm-one residues modulo $720$, nonzero by [the first shell](../notes/2026-12-11-the-first-ordinary-logarithmic-coefficient-and-nonvanishing-after-every-finite-difference.md). Each of these residues occurs on the norm-$p^2$ shell $\gg p^2$ times. Indeed the difference of the rank-four theta series of any two such cosets is cuspidal. At the old primes left multiplication by a local norm-one quaternion takes one residue to the other: a lift of norm one exists by the split determinant correction at two and five and by scalar square root correction at three, as in the two differences. These isometries preserve the local lattice and its $720$ multiple. They act on the discriminant group of this multiple taking the two cosets to one another, commuting with the finite Fourier and diagonal operators of Poisson summation. The constant term after each cusp transformation is therefore the same, since these isometries fix the zero vector. The weight-two Ramanujan bound (Eichler–Shimura and the Weil bound, also [Deligne, Theorem 8.2](https://doi.org/10.1007/BF02684373)) gives $O(p)$ for each difference coefficient at $p^2$, at fixed tame level. The total count is $12(1+p+p^2)$ by the norm-ideal description. Every represented residue has the indicated norm. This gives the assertion by averaging over the fixed number of residues.

The imprimitive representatives and the primitive lines reducing to an axis account for $O(p)$ matrices: the former are $p$ times units and each of the two axis fibers has $p$ projective lifts with twelve generators each. Only $p-1$ further unit labels satisfy $l_p(j)=0\bmod p$. We may therefore keep $\gg p^2$ unit labels with $|W_2(j)|=W$ and $l_p(j)\ne0\bmod p$. For these labels
$$
            0< |a_p W_2(j)-W_1(j\bmod p)|\le (2\sqrt p+1)W<p ,
$$
because $|a_p|\ge2$. This proves the unit assertion, since $u\equiv a_p\bmod p$. Inversion preserves the conclusion in (3). In particular it is the actual first logarithm being subdivided, and the lower bound does not come from subtracting two freely chosen lifts.

## 4. A finite derivative correction on the single prime shell

Here we give a separate formula for the full sum, using the untraced $w$. Sum over all matrices $g=D(a,b)$ of norm $p$ with unit slope. Both entries are nonzero, their norms are strictly less than $p$, and all four matrix entries are units at the direction place. Define
$$
                  r_g=a/\bar b\bmod\pi\in\mathbf F_p^\times.
$$
For each $s\in\mathbf P^1(\mathbf F_p)$ choose a norm-$p$ generator $D_s$ of the image ideal for $(1,s)$, using the second axis at infinity. Use the polynomial $f_g$ of degree at most $p-1$ with values $w(gD_s)\bmod p$ at the finite $s$. The choice of $D_s$ is immaterial by right units. For the fixed norm-one product $Q_p$ of the two differences, the following expression uses no norm-$p^2$ list:
$$
   \boxed{\displaystyle
      12u^2\Lambda_p^*\equiv
          2a_p\,l_p(Q_p)
                    +\sum_g\frac{r_g f_g'(r_g)}{N b}\pmod p .}     \tag{5}
$$
In (5) the matrices $gD_s$ for computing the polynomial need only be multiplied as residues at the fixed old level.

In fact $r_g$ is the kernel line of $g\bmod\pi$. We have $w(gD_{r_g})=0$, since this matrix is $p$ times a unit and the axes have zero weight. Every other $s$ gives one of the $p$ lifts of the first image line to depth two, exactly once for fixed $g$, by the two successive index-$p$ lattice steps. In the direction completion the new slope is $(b+\bar a s)/(a-\bar b s)$, computed using any lift of the first-level label $s$ in this expression. Indeed its first change when the lift is changed by $p$ is divisible by $p^2$ due to the determinant $p$; at infinity use the reciprocal chart. Thus modulo $p$ the normalized logarithm of the new slope is
$$
             l_p(b/a)+\frac{s}{b(a-\bar b s)}
              = l_p(b/a)+\frac{1}{Nb}
                                   \left(\frac{r_g}{r_g-s}-1\right).
$$
At infinity the fraction with numerator $r_g$ is zero. The full sum of the integer weights over $s$ is $a_p w(g)$, by the unmarked Hecke identity (5) of the two differences. For the finite fraction one has
$$
            \sum_{s\ne r_g,\ s\in\mathbf F_p}
                              \frac{f_g(s)}{r_g-s}=f_g'(r_g).
$$
This follows by expanding in powers of $s-r_g$ and summing over the nonzero residues. The constant correction $-a_p w(g)/Nb$ sums to zero, since right multiplication by $D(0,1)$ preserves the weight and exchanges $Na,Nb$, opposite modulo $p$. The remaining first-column sum is $2a_p l_p(Q_p)$ by exchange. All twelve representatives of each first-level line have been used, so the left side is twelve times the first digit on the depth-two shell, exactly $12u^2\Lambda_p^*$ by (1) of the repeated shell. This proves (5).

The unit pieces in (3) do not yet preclude cancellation in (4). Formula (5) identifies the remaining cancellation at the first digit with a comparison of the logarithm of a global norm-one number and the displayed finite interpolation derivatives.
