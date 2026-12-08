# R1328 — 由两个固定级数计算导子三的完整第三位

**状态：已证明（本文明确陈述的中间结论）；主目标尚未完成。**

完整原稿见 [来源笔记](../notes/2026-12-08-the-complete-third-digit-at-conductor-three-from-two-fixed-series.md)。以下保留全部证明正文。

# The complete third digit at conductor three from two fixed series

Use the fully projected numerator at $j_c=-12288000$, with the actual return coefficient $1/3$ and the reverse three-isogeny on the reference from [the conductor-three return](../notes/2026-12-08-the-conductor-three-heegner-return-and-the-full-nonmaximal-first-shell.md). Let $Y=j-j_c$, $L=L_c(Y)$ be its centered logarithm, $a=\tau'(0)$ and $T=\tau/(aY)$ in the fixed algebraic horizontal CM frame. Both $T$ and $L$ are fixed characteristic-zero Taylor series. The complete cubic projection gives $\operatorname{ord}_Y L\ge3$. For sufficiently large inert $p$, put $d=p+1$, $\mathcal D=Y\partial_Y$, and define
$$
 \begin{split}
 A&=[Y^d]T^{-1}\mathcal D L,\qquad M=[Y^{2d}]T^{-2}\mathcal D L,\\
 J&=[Y^d]T^{-1}\{L+d^{-1}\mathcal D(L\log T)\},\qquad
 u=(p[Y^d]T)^{-1}.
 \end{split}                                                         \tag{1}
$$
All coefficients in this formula use the specified characteristic-zero series prior to reduction. We prove $u\in\mathcal O^\times$, $A\in p\mathcal O$, $M,J\in\mathcal O$, and
$$
        \frac{C_{p,c}}{p^2u}\equiv
            2\frac A p+\frac{u}{4}M-J\pmod p .                       \tag{2}
$$
Here $C_{p,c}$ is the complete native first-shell integral in the descended normalization. Consequently a nonzero right hand side suffices for the finiteness of the entire usual $p$-primary Tate–Shafarevich group of $E_{-648}$. Formula (2) requires neither a modular polynomial nor a ring class polynomial as independent input. It involves higher coefficients than the single native ratio of Heegner moments. The extra coefficients and the exact zero mass of the numerator are used to remove the varying class polynomial.

## Precision of the horizontal denominators

In the notation of [the logarithmic carries](../notes/2026-12-08-the-two-reciprocal-ring-class-jets-and-the-native-logarithmic-carries.md), $H=Y^d-pU$, $U_0=U(0)$, $V=U/U_0$, and $R_*=P/P(0)$. The normalized regular unit throughout the first shell is exactly
$$             F=T\left(V-\frac{Y^d}{pU_0}\right).                   \tag{3}
$$
Write $F=R+H^3Q$ by analytic division and $R=R(0)R_*$, with $R(0)\equiv1\bmod p^3$. The established bound $v([Y^i]Q)\ge-(i+3d)/(dp)$ gives integral coefficients for $i\le2d$ at every sufficiently large $p$, because the base field is unramified. In $H^3$ the coefficients of degrees $<d$ are all divisible by $p^3$, and those of degrees $<2d$ are divisible by $p^2$. Consequently $F$ and $R_*$ agree modulo $p^3$ below $d$, and modulo $p^2$ below $2d$. In particular $F$ is integral throughout these two ranges.

Below $d$ we have $F=TV$, so $T$ is integral there. Below $2d$, (3) gives the following more precise statement about its potentially nonintegral coefficients:
$$
     pT\in\mathcal O[[Y]]\pmod{Y^{2d}},\qquad
     pT\equiv \frac{Y^d}{U_0}\,T^2 \pmod{p,Y^{2d-1}}.               \tag{4}
$$
For the first assertion solve first in the degrees $<d$ and then the next $d$ coefficients of $pTV=pF+Y^dT/U_0$, using the integral inverse of $V$. For the second, the term $Y^d T/V$ only uses indices $<d-1$ there. In those degrees $V\equiv T^{-1}\bmod p$ by the reciprocal-jet calculation. The coefficients of $T^2$ actually used in (4) are therefore integral. Taking degree $d$ gives $p[Y^d]T\equiv1/U_0\bmod p$, which proves that $u$ in (1) is a unit congruent to $U_0$.

Through degree $2d-3=2p-1$ the unit $X=R_*-1$ has all coefficients below degree $p$ divisible by $p$, and no constant term. Hence
$$
 \log R_*\equiv R_*-1\pmod{p,Y^{2d-2}},\qquad
 \log R_*\equiv R_*-1\pmod{p^2,Y^{d-2}} .                           \tag{5}
$$
For the first congruence, the terms $X^j/j$ for $j\ge2$ only contribute using at most one coefficient of index at least $p$ through $2p-1$. Each such term has valuation at least $j-1-v_p(j)\ge1$ for $j\ge2$. For the second congruence all coefficients involved are divisible by $p$, giving $j-v_p(j)\ge2$. These estimates justify the replacements after multiplying by $\mathcal D L$, whose first possible degree is three.

## Removal of both varying polynomials

Substitute (3) and (5) in (4) of the logarithmic-carry calculation. In the term of depth $k=1$ replace $R_*-1$ by $TV-1$ and in depth $k=2$ replace it by $TV-1-TY^d/(pU_0)$, retaining the latter carry in characteristic zero. The only remaining $\log V$ uses coefficients through $d-3<p$, where it reduces to $-\log T$; the same holds for the differentiated product since $\mathcal D$ preserves degree. The first term uses $U\equiv U_0 T^{-1}$ through $d-3$. Finally, differentiation of the product $U^2L$ gives exactly
$$
 [Y^{2d}]L U(dU-\mathcal D U)=\tfrac12[Y^{2d}]U^2\mathcal D L.
$$
This cancels the $R_*-1$ contribution coming from its displayed $-1$ at $k=2$. Collecting all terms gives
$$
 C_{p,c}\equiv
 p[Y^d]U(1-TV/2)\mathcal D L
       -\frac{p^2U_0^2}{2}[Y^{2d}]TV^3\mathcal D L-p^2 U_0 J
                                                            \pmod{p^3}. \tag{6}
$$
For the first term, $U(1-TV/2)=\frac{U_0}{2T}\{1-(TV-1)^2\}$. In the degrees needed here, $TV-1\equiv0\bmod p$. This term reduces to $pU_0 A/2\bmod p^3$.

To remove the entire $V$ in the second term, take the fixed truncation
$$
       V_*=[T^{-1}]_{\le d-1}-tY^{d-1},\qquad t=[Y]T .
$$
The reciprocal-jet calculation proves $V=V_*+pW$ with an integral polynomial $W$ of degree $<d$. Its coefficients are not individually set to zero. Below $d-1$ the equality $V_*=T^{-1}$ holds in characteristic zero. By (4) all terms at least quadratic in $pW$ can be discarded in $p^2[Y^{2d}]TV^3\mathcal D L$ modulo $p^3$. The single linear term, after removal of its powers of $p$, satisfies
$$
 [Y^{2d}](../notes/pT)V_*^2 W\,\mathcal D L
                 \equiv U_0^{-1}[Y^d]W\mathcal D L\pmod p.              \tag{7}
$$
Indeed only degrees through $2d-3$ of $pT$ and $d-3$ of $T^2V_*^2$ can enter.

The unweighted sum of the actual $L(y)$ at all $d$ roots of $H$ vanishes in characteristic zero, by the good Hecke relation and the zero old center. The Newton trace formula for this same shell thus gives
$$
 0\equiv pU_0 [Y^d]V\,\mathcal D L+
     \frac{p^2 U_0^2}{2}[Y^{2d}]V^2\,\mathcal D L\pmod{p^3}.          \tag{8}
$$
The cutoff follows directly from the trace estimate in the original three-digit formula. More explicitly truncate first at $8d$, where all $l_m$ are integral by the height-two formal group estimate. Each $k\ge3$ in the Newton sum has $v(p^k/k)\ge3$ and multiplies integral coefficients of $\mathcal D L$. The omitted larger $m$ have $v(l_m T_m)\ge\lceil m/d\rceil-v_p(m)\ge3$. Since $[Y^d]V_*\mathcal D L=A$, equation (8) proves $A\in p\mathcal O$ and
$$
 [Y^d]W\mathcal D L
    \equiv-\frac A p-\frac{U_0}{2}[Y^{2d}]V_*^2\mathcal D L\pmod p.  \tag{9}
$$
This uses the genuine unweighted trace of the original projected map, in addition to the logarithmically weighted integral being calculated.

Substitution of (7)–(9) into (6) gives
$$
 C_{p,c}\equiv 2pU_0 A+
 p^2U_0^2[Y^{2d}]
       \left(-\tfrac12T V_*^3+\tfrac34 V_*^2\right)\mathcal D L
       -p^2U_0 J\pmod{p^3}.
$$
In characteristic zero the Taylor polynomial in $V_*$ in parentheses equals $T^{-2}/4$ modulo $Y^{2d-2}$. Its derivative with respect to $V_*$ vanishes at $V_*=T^{-1}$, and $V_*-T^{-1}$ begins in degree $d-1$. This use of degree is exact, irrespective of possible denominators in coefficients past degree $d-1$. The resulting coefficient $M$ is integral. To see this independently, $pT^{-2}$ is integral through degree $2d-3$ because the first possible denominators in $T^{-1}$ occur at degree $d$ and two such factors exceed the range. Over that range inversion gives $p T^{-2}\equiv -2Y^d T^{-1}/U_0\bmod p$: take an integral lift of the low truncation of $T$, expand its inverse square, keep only one possible denominator, and apply (4) to that linear term. The coefficient after multiplication by $\mathcal D L$ is $-2A/U_0\equiv0\bmod p$. The terms in $J$ use $T$ and $\log T$ only below $d-2<p$, hence are integral. Dividing by $p^2U_0$ and replacing $U_0$ by its congruent unit $u$ now proves (2).

## The common first Cartier index for both types of prime

Let $W_0=YT=\tau/a$ and $\varepsilon=(\frac{-3}{p})$. At split $p$ the ordinary Heegner moment gate gives $h^c_{B,p-1}\in p^2\mathcal O$ if the usual primary group is infinite. At inert $p$, the original integral quotient $F$ then belongs to the square of the augmentation ideal. The positive-weight comparison gives $h_{B,p+1}=F(b^{p+1}-1)h_{E,p+1}$ in the common frame, where $b^{p+1}-1\in p\mathcal O$ and $h_{E,p+1}$ is integral; see [the two weight readings](../notes/2026-12-07-the-canonical-and-opposite-weight-readings-of-the-original-integral-heegner-quotient.md) and [the uniform Picard–Fuchs jet lattice](../notes/2026-12-07-the-uniform-picard-fuchs-jet-lattice-of-the-two-original-heegner-maps.md). The full nonmaximal return changes the coefficient by $1/3$ and a fixed CM tangent unit to its appropriate power. Hence $h^c_{B,p+1}\in p^2\mathcal O$ here as well. The formal coefficient identity $(p-\varepsilon)a^{p-\varepsilon}h^c_{B,p-\varepsilon}=[Y^{p-\varepsilon}]T^{-(p-\varepsilon)}\mathcal D L$ therefore gives the joint necessary condition
$$
 [Y^{p-1}]\,W_0^{\varepsilon} L'(Y)
                \bigl(1-p\log(W_0/Y)\bigr)\equiv0\pmod{p^2}.           \tag{10}
$$
Indeed $\mathcal D L$ begins in degree three, so the factor $T^{-p}$ only uses degrees below $p$ and equals $1-p\log T\bmod p^2$ at every degree involved. The potential simple pole of $W_0^{-1}$ is canceled by $L'$. The Frobenius choice of $W_0$ or $W_0^{-1}$ is necessary. Equations (2) and (10) reduce the number of varying inputs. Neither proves that the remaining prescribed fixed-series coefficients avoid their divisibility threshold infinitely often.

One can also encode the logarithmic correction in a fixed series. With $\theta=Y\partial_Y$ put $F_\varepsilon=W_0^\varepsilon L'$ and
$$
 G_\varepsilon=F_\varepsilon-(\theta+1)(F_\varepsilon\log T).
$$
At index $p-1$ the operator $\theta+1$ multiplies the coefficient by $p$. Consequently bad usual reduction in (10), meaning that the usual primary group is infinite, implies $[Y^{p-1}]G_\varepsilon\in p^2\mathcal O$. Even for $\varepsilon=-1$, the series $F_\varepsilon$ begins at degree at least one, so this coefficient of $\log T$ uses indices at most $p-2$. This is the fixed-series encoding of [the earlier precision criterion](R1264-one-original-coefficient-at-all-large-primes-and-two-fixed-precision-series.md), applied here to the Heegner differential and its true toric projection.
