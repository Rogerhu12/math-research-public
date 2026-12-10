# A global Cartier test on one fixed hyperelliptic curve for the two reductions of the Heegner map

Let $C:y^2=x^3+225$, with differential $dx/(2y)$. On the fixed old cover $X$ of the discriminant-ten Shimura curve use the CM point $x_0$, the actual projected morphism $\Phi_C$, and the horizontal projective parameter $Z$ of [the original tame Heegner comparison](2026-12-10-the-full-inert-and-split-conductor-one-field-in-one-elliptic-coordinate-and-its-integral-index.md). Write $F=\Phi_C-\Phi_C(x_0)$ and $G=\log_C(F)=\sum_{m\ge1}H_m Z^m$. The full old character, including the ramified uniformizer at $3$, makes the powers of $G$ congruent to one modulo six. The first nonzero power is seven. We use the established [comparison at both kinds of primes](2026-12-10-one-primitive-hermite-ratio-at-the-first-weight-above-either-study-prime-and-the-complete-ordinary-horizontal-row.md): for all sufficiently large good primes $p$, a unit $H_{p+j}$ implies $\mathrm{Sha}(C/\mathbf Q)[p^\infty]=0$, where $j=0$ at a split prime of $\mathbf Q(\sqrt{-3})$ and $j=2$ at an inert prime. In particular an infinite usual primary group forces $H_{p+j}=0\bmod p$. The marked embedding at $p$ is understood throughout.

The following converts that one residue into the full Cartier differential of a polynomial times a fixed holomorphic differential on a single curve of genus twenty. Its vanishing is equivalent to *global exactness* of the specified differential in the function field. There is an explicit reduction over characteristic zero using only $p$-integral coefficients. The two inputs retain respectively the elliptic primitive and the elliptic differential of the same morphism.

## The elliptic coordinate and the two fixed kernels

At the elliptic origin take the sign of $w=x^{-1/2}$ for which $w=z+O(z^2)$ in the elliptic logarithm $z$. Then
$$
             y=-w^{-3}(1+225w^6)^{1/2},
       \qquad \frac{dx}{2y}=\frac{dw}{(1+225w^6)^{1/2}}.
$$
Put $a=H_7\ne0$ and introduce the fixed parameter $T$ by
$$
        w(F)=aT^7,\qquad T/Z=1+O(Z),\qquad
        c=225a^6,\quad Y^2=1+cT^{42},\quad Y(0)=1.                 \tag{1}
$$
All constants and algebraic models are over a fixed number field. The square root defining $w$ is a unit square root after its pole at the origin has been removed. The seventh-root extension in (1) is unramified at the chosen branch: in an algebraic uniformizer at $x_0$ the order is exactly seven and the leading unit is removed. Thus $T$ is an algebraic uniformizer on a fixed cover, with integral changes of local coordinates at every sufficiently large prime. The sign of $Y$ specifies the point $(0,1)$ of the smooth projective model $D$ of (1). The genus is twenty since the degree is $42$ and the roots are distinct. On the common cover,
$$
             dG=7a\,T^6\,dT/Y,\qquad
             G=7a\int_0^T u^6(1+cu^{42})^{-1/2}\,du.               \tag{2}
$$
In particular the Taylor coefficients of $YG$ through degree $p$ are $p$-integral: the denominator at degree $7+42h$ in $G$ is $7(1+6h)$ and $1+6h\le p/7$ in the relevant range. Neither $a$ nor the choice of cover depends on $p$.

Use $[B]_{\le d}$ for Taylor truncation in $T$. Form the characteristic-zero polynomial $P_p$ by
$$
 P_p=
 \begin{cases}
    T^{-1}[YG]_{\le p}\,[\,T Z'/Z\,]_{\le p-7},
                                    &p\equiv1\bmod3,\\[2mm]
    \dfrac{7a}{2}\,T^4[\, (T/Z)^2\,]_{\le p-5},
                                    &p\equiv2\bmod3 .
 \end{cases}                                                        \tag{3}
$$
Both horizontal kernels in this formula belong to the original Gauss–Manin problem. In the indicated ranges their coefficients are integral: a regular fixed algebraic frame and its horizontal equation divide successively by $1,\ldots,d$ to reach degree $d$. Inverting $Z/T$ through degree $p-5$ requires $Z$ only through degree $p-4$. The degree of $P_p$ is at most $2p-8$ in the split case and at most $p-1$ in the inert case.

In the first case, residue change from $Z$ to $T$ gives
$$
 H_p=[T^{p-1}]\,G\,\frac{Z'}{Z}\,(T/Z)^p
             \equiv[T^{p-1}]P_p/Y\pmod p .                         \tag{4}
$$
The factor before $(T/Z)^p$ starts in degree six. Through the remaining degrees that last factor is one modulo $p$. In the second case integrate the exact residue for $H_{p+2}$ by parts before reducing. This gives
$$
 (p+2)H_{p+2}=\operatorname{Res}_0\frac{dG}{Z^{p+2}}
   =7a[T^{p-5}]\,Y^{-1}(T/Z)^2 (T/Z)^p.
$$
The same power-map argument proves (4) with $H_{p+2}$ on the left. This accounts for the factor $1/2$ in (3). The split row uses the primitive because the index of the residue there is divisible by $p$.

## Full Cartier and a rational primitive

Take $p>43$ outside the fixed exceptions, put $s\in\{1,\ldots,41\}$ for its residue modulo $42$, and let $P_p^{(s)}$ retain the monomials of $P_p$ of degree $s-1\bmod42$. This projection can also be made by the rotations of the curve (1) after adjoining $\mu_{42}$. All coefficients of $Y^{-1}$ have degrees divisible by $42$, so it preserves (4). The rational differential and the fixed holomorphic differential on $D$ are
$$
           \omega_p=P_p^{(s)}(T)\,dT/Y,\qquad
           \eta=dT/Y.                                               \tag{5}
$$
These are algebraic differentials on $D$ itself; all uses of $X$ in $\omega_p$ are through the actual Taylor terms specified in (3). There is no choice of moving auxiliary point. Each $\omega_p$ is of the second kind in characteristic zero: it is regular at finite points, and a residue at infinity would require $s=21\bmod42$ in the two expansions $Y\sim\pm\sqrt c\,T^{21}$.

Over the perfect residue field the exact identity for the Cartier operator is
$$
             \mathcal C(\bar\omega_p)
                    =\overline{H}_{p+j}^{\,1/p}\,\bar\eta .         \tag{6}
$$
Indeed write $\bar\omega_p=Y^{-p}M(T)\,dT$ with
$$
           M(T)=\bar P_p^{(s)}(T)(1+\bar cT^{42})^{(p-1)/2}.
$$
Every monomial of $M$ has degree $p-1\bmod42$, and its degree is below $23p-1$. A monomial contributing to Cartier has degree $p\nu-1$. Consequently $\nu\equiv1\bmod42$ and $1\le\nu<23$. Only $\nu=1$ occurs. Its coefficient equals $[T^{p-1}]\bar P_p/Y$, since $Y^p=1+O(T^{42p})$ at $(0,1)$. This proves (6) on the entire curve.

In particular the following are equivalent: the reduction of the original $H_{p+j}$ vanishes, $\mathcal C(\bar\omega_p)=0$, and $\bar\omega_p$ is an exact rational differential on $D$. The last equivalence needs no extension of the constant field. If the resonant coefficient vanishes, a primitive in its function field is
$$
         Y^{-p}\sum_{\substack{n\ge0\\p\nmid n+1}}
                     [T^n]M(T)\,\frac{T^{n+1}}{n+1}.
$$
It differentiates to $\bar\omega_p$. Conversely Cartier annihilates exact differentials. Thus a failure of global exactness here gives the full usual primary conclusion above.

## Characteristic-zero reduction in twelve fixed lines

For $\gcd(s,42)=1$ let $\eta_s=T^{s-1}dT/Y$. Write
$P_p^{(s)}=\sum_i b_i T^{42i+s-1}$. A single rational scalar in the number field is
$$
       B_p=\sum_i b_i(-1/c)^i
                       \frac{(s/42)_i}{((s+21)/42)_i},             \tag{7}
$$
where the subscript denotes the rising factorial. In the function field of the original characteristic-zero curve,
$$
               \omega_p=B_p\eta_s+dV_p
$$
for a rational function $V_p$ regular on the affine curve. To see this, use
$$
 d(T^{42i+s}Y)=(42i+s)T^{42i+s-1}\frac{dT}{Y}
             +c(42i+s+21)T^{42(i+1)+s-1}\frac{dT}{Y}.
$$
The elimination from the highest powers to the lowest gives (7). Each denominator $42i+s+21$ actually used is positive and below $3p$. It is congruent to $s+21\bmod42$, which can equal neither $p$ nor $2p$ modulo $42$: the latter equality would require $s=21$. Thus all denominators used to construct $V_p$ are $p$-units. In fact a term whose index $i$ exceeds $(p-s)/42$ has a numerator factor $p$ in (7). Its contribution vanishes on reduction independently of the other terms.

Finally,
$$
       \mathcal C(\bar\eta_s)
            =\left\{\binom{(p-1)/2}{(p-s)/42}
                              \bar c^{(p-s)/42}\right\}^{1/p}\bar\eta .
$$
This unit is obtained by the same monomial rule. We therefore also have the scalar congruence
$$
       \overline{H}_{p+j}
          =\binom{(p-1)/2}{(p-s)/42}\bar c^{(p-s)/42}\,\bar B_p .
$$
The sole geometric line on the right of (6) and the twelve possible source lines in (7) are fixed. The low horizontal coefficients in (3) still vary with the truncation index. Global exactness at different primes concerns these specified polynomials; the argument does not identify them all with the reduction of one fixed algebraic differential, or yet establish that $\bar B_p$ is nonzero at infinitely many primes.
