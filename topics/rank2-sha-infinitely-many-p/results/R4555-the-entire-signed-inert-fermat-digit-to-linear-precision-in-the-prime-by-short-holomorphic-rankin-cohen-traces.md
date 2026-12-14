# R4555 — The entire signed inert Fermat digit to linear precision in the prime by short holomorphic Rankin–Cohen traces

**状态：已证明（本文明确陈述的中间结论）；主目标尚未完成。**

完整原稿见 [来源笔记](../notes/2026-12-14-the-entire-signed-inert-fermat-digit-to-linear-precision-in-the-prime-by-short-holomorphic-rankin-cohen-traces.md)。以下保留全部证明正文。

# The entire signed inert Fermat digit to linear precision in the prime by short holomorphic Rankin–Cohen traces

The two-variable formula (3) below gives precision $p^h$ whenever $4h+2<p$, with maximum weight $2+2(p-1)(2h+1)$ and Hasse pole order $4h+2$. We first give the one-variable formula to specify the old markings, signs, and operator normalization.

Fix one of the two Fermat cubics with old mark $q=19,37$. Let $p$ be a sufficiently large inert prime in $K=\mathbf Q(\sqrt{-3})$, and $h\ge1$ with $8h+4<p$. Write $\delta=\sqrt{-3}$, $j=h+1$ and $H=2h+1$. For each $1\le l\le H$ put
$$
 k_l=1+(p+1)l,\qquad r_l=(p-3)l,\qquad
 w_l=2+4(p-1)l,\qquad D_l=\binom{4(p-1)l}{(p-3)l}.
$$
We construct below a fixed-tame-level classical cusp form $V_l$ of weight $w_l$, integral at $p$, out of four marked harmonic CM inputs and their old correspondences. Let $A=E_{p-1}$ be the normalized Hasse lift. Define rational numbers $c_l$ by
$$
 \sum_{l=1}^H c_l T^l
    =T\sum_{i=0}^{H-1}[z^i]\big((1+z)^{-1}\log(1+z)\big)(T-1)^i .
$$
The following is a congruence of complete Fourier expansions:
$$
 \boxed{\quad
 \frac{1}{(-p)^j(p+1)}
     \sum_{l=1}^H\frac{(-1)^l c_l}{D_l}\,
               A^{-4l}T_{p^{2j}}V_l
     \ \equiv\
      -\frac{288\log_p\gamma}{p\delta}\,B'_q(0)f_0^{[3q]}
                         \pmod {p^h}. \quad}                            \tag{1}
$$
The right side is the native signed derivative with its actual norm-one generator and period, exactly as in the [noncritical two-branch formula](../notes/2026-12-14-two-ordinary-weight-one-branches-at-the-inert-study-prime-project-to-the-single-original-fermat-line-throughout-the-noncritical-spectrum.md). The left is an integral meromorphic weight-two differential on the ordinary open. Its pole order at each characteristic-zero Hasse zero is at most $4H=8h+4$. All its input weights are at most $2+4(p-1)(2h+1)$. At the first Fourier coefficient one can omit every Hasse factor and use simply $a_{p^{2j}}(V_l)$. In particular the bare classical trace combination gives all $h$ indicated digits of the original derivative up to the displayed, known unit. Its rational coefficient scalars away from the explicit study-prime power, including all the $D_l^{-1}$, have a common denominator of logarithmic size $O(ph)$. The fixed old marking may equivalently be made rational by dividing both sides by $\delta$.

## The marked holomorphic brackets

The original two-branch formula uses the upper-unit cubic character $C$ at $q$, the subtraction of its inverse, and the two theta variables $a,b\in\mathcal O_K\setminus\{0\}$. Its bare angular insertion is the doubly $p$-depleted $\log_p(w/\bar w)$, $w=b\bar a$. For $V_l$ first take the $1/6$-normalized holomorphic harmonic rows carrying the old factors $\bar C(a_1)$ and $C(b_1)$, with powers $\bar a^{(p+1)l}$ and $b^{(p+1)l}$. Their old character conjugations and the conjugate powers $a^{(p+1)l}$ and $\bar b^{(p+1)l}$ are treated in the following order. For either proper marking take the first power orientation minus the second with the *same* old factors; then subtract the resulting expression for the inverse cubic marking. A conjugated harmonic generator is realized by renaming the conjugate lattice variable. Each row is a classical CM form of weight $k_l$ on bounded old level, and $6\mid p+1$ handles the six global units.

Use, in place of the two-variable product, the unnormalized Rankin–Cohen bracket of order $r_l$ with coefficient polynomial
$$
 \mathcal P_l(X,Y)=\sum_{i=0}^{r_l}(-1)^i
       \binom{k_l+r_l-1}{r_l-i}\binom{k_l+r_l-1}{i}
                                    X^iY^{r_l-i}.
$$
Thus the variables are the first and second Fourier indices, $X=Na,Y=Nb$, with differentiation $Q\,d/dQ$. In the old three-patch rule $-FG+3(F^{9\mid}G+FG^{9\mid})$ replace each product by this bracket, *after* restricting the indicated row in the actual norm variable. The exponent of its norm is therefore the true Fourier exponent, also on the divisible patch. Carry over $36/\delta$, the final $\Pi_1(U_q+1)$, and the original deletion at $3q$. These instructions define $V_l$. All the coefficient operations at the old places are on their genuine fixed levels and may be realized at a single larger tame level. The weight is $2k_l+2r_l=w_l$ with trivial nebentype. The integral binomial formula gives integral Fourier coefficients at $p$. No $p$-depletion has been inserted in $V_l$.

## Short powers on the actual deep shells

At every marked pair contributing to an output coefficient of $U_p^{2j}V_l$, one has $X+Y\equiv0\bmod p^{2j}$. This remains true under all the old extractions since $p\nmid3q$. Polynomial evaluation first on $X=-Y$ gives the exact Vandermonde calibration
$$
                 \mathcal P_l(X,Y)\equiv D_l Y^{r_l}\pmod {p^{2j}} .
$$
As $4l<p$, the top binomial index has base-$p$ digits $(4l-1,p-4l)$ and the two summands $(p-3)l$, $(3p-1)l$ have digits $(l-1,p-3l)$ and $(3l-1,p-l)$. Adding them gives just one carry. Thus $v_p(D_l)=1$ at every $l$ in (1). After division the calibration still has precision $2j-1$ for *all* the actual indices and both orientations.

Let $\varepsilon=(\frac{-1}{p})$. On a unit pair in one of these shells the following two quantities are both one modulo $p$:
$$
           T_+=\varepsilon w^{p+1}(XY)^{(p-3)/2},\qquad
           T_-=\varepsilon\bar w^{p+1}(XY)^{(p-3)/2}.
$$
Indeed $w^{p+1}\equiv Nw=XY$, and $XY\equiv-Y^2\bmod p$. Their ratio is exactly $(w/\bar w)^{p+1}$. On a nonunit pair, both norms are divisible by $p$, and both quantities have valuation at least $H$ for the stated range, since $w$ is divisible by $p$ in the unramified quadratic ring. Finally
$$
        (XY)^{(p-3)l/2}\equiv(-1)^{(p-3)l/2}Y^{r_l}
                                                 \pmod {p^{2j}} .
$$
Combining this sign with $\varepsilon^l$ gives $(-1)^l$. This explains both the signed numerator of (1) and the reduction to less than four times $pl$ in the positive weight increment.

## Taking the trace before the common Hasse correction

For $T\in1+pR$ in the integral bounded Fourier algebra, the polynomial $\sum c_l T^l$ agrees with $\log T$ modulo $p^H$ by the [two-ended interpolation](../notes/2026-12-14-linear-pole-growth-at-all-precisions-for-the-actual-inert-fermat-differential-by-two-ended-logarithmic-interpolation.md). Here $H<p$, so all the $c_l$ are $p$-integral. For $T\in p^HR$ the polynomial itself belongs to $p^HR$. First extract the full $U_p^{2j}$ coefficients of the marked brackets. After the preceding shell calculation, multiply the $l$th output by $A(Q)^{-4l}$. At each marked output monomial the two arguments of the polynomial have now become $T_+A(Q)^{-4}$ and $T_-A(Q)^{-4}$. They still satisfy the respective unit and nonunit bounds, and the difference of their logarithms on the units is precisely $(p+1)\log_p(w/\bar w)$. This order of operations avoids contributions from pairs outside the deep shells. Each coefficient comparison is finite. Multiplication by the integral power series $A(Q)^{-4l}$ preserves the shell error $p^{2j-1}$. We have proved
$$
 \frac{1}{p+1}\sum_{l=1}^{H}\frac{(-1)^l c_l}{D_l}
             A^{-4l} U_p^{2j}V_l
      \equiv U_p^{2j}\mathcal H_{q,p}\pmod {p^{2j-1}},                 \tag{2}
$$
using $H=2j-1$. No old Euler factor or unit-angle character is removed in this interpolation.

For a tame-level form $V_l$ of weight $w_l$, the exact coefficient formula is
$$
                U_p^{2j} V_l=T_{p^{2j}}V_l
                    -p^{w_l-1}(T_{p^{2j-1}}V_l)(Q^p).
$$
The correction still has valuation at least $w_l-2$ after division by $D_l$, which exceeds $2j-1$ in the stated range. Thus (2) may use only the indicated classical Hecke trace at level prime to $p$. Dividing by $(-p)^j$ costs exactly the stated normalization of $j$ digits. The complete estimate (2) of the noncritical two-branch formula identifies the resulting right side with the marked expression in (1), to precision at least $j>h$. The error of (2) after division is $p^{j-1}=p^h$. Multiplication by $A^{4H}$ clears the poles of (1) and gives an integral section on the fixed proper tame model by the $q$-expansion principle; its restriction to the ordinary completion is the asserted integral congruence.

All bracket inputs are cuspidal, so the constant term of every traced form vanishes. This proves the claimed removal of $A$ at the first Fourier index. Up to the fixed geometric factors in the inputs and the displayed $(-p)^j$, a common denominator for the remaining rational scalars divides
$$
              (p+1)\operatorname{lcm}(1,\ldots,H-1)
                     \operatorname{lcm}(1,\ldots,4(p-1)H).
$$
In fact each binomial $D_l$ divides the last least common multiple, since the number of base-$t$ carries in any binomial with top index at most $M$ is at most $\lfloor\log_t M\rfloor$ for every prime $t$. The elementary Chebyshev bound for the logarithm of the least common multiple proves the $O(ph)$ estimate. The first coefficient on the right of (1) involves the known local period $\log_p\gamma/(p\delta)$; it has not been silently identified with an absolute rational number. These common denominator and positive-weight bounds do not bound the archimedean sizes of the Hecke coefficients enough to force an infinite set of nonzero marked derivatives.

## Half the maximum weight using separate angular and radial variables

Now assume only $4h+2<p$ and retain $j=h+1$, $H=2h+1$. Write
$$
 D_{l,t}=\binom{2(p-1)(l+t)}{(p-1)t-2l},\qquad
 \mathscr P_H(X,Z)=Z\!\!\sum_{i+b<H}
   [u^iv^b]\frac{\log(1+u)}{1+v}\,(X-1)^i(Z-1)^b
                 =\sum_{l,t}c_{l,t} X^l Z^t .
$$
Terms with $l=0$ cancel in an angular difference. Every remaining term has $l,t\ge1$, $l+t\le H$. Use the *same* four CM harmonic rows of weight $1+(p+1)l$ and old operations as above, now with bracket order $r_{l,t}=(p-1)t-2l$; denote the resulting cusp form by $V_{l,t}$. This is a nonnegative even order since $2H<p$. Its weight is $2+2(p-1)(l+t)$. One has
$$
 \frac1{(-p)^j(p+1)}
 \sum_{\substack{l,t\ge1\\l+t\le H}}\frac{(-1)^l c_{l,t}}{D_{l,t}}
       A^{-2(l+t)}T_{p^{2j}}V_{l,t}
   \ \equiv\ -\frac{288\log_p\gamma}{p\delta} B'_q(0)f_0^{[3q]}
                                             \pmod {p^h}.             \tag{3}
$$

Indeed put $S=Na\,Nb$ and $Z=\varepsilon S^{(p-1)/2}$, $X_+=w^{p+1}/S$, $X_-=\bar w^{p+1}/S$. At every unit pair on the genuine deep shell all three quantities are one modulo $p$. Each of $Z^tX_\pm^l$ is represented by a positive harmonic power times the nonnegative integral radial power $S^{(p-1)t/2-l}$ and the sign $\varepsilon^t$. At a nonunit pair these monomials are in $p^H$: $w$ has positive valuation, $v_p(X_\pm)=(p-1)v_p(w)$ and $v_p(Z)=(p-1)v_p(w)$. All marked pairs here have nonzero coordinates. Evaluating the bracket on $Na=-Nb$ and computing its sign gives the normalization $(-1)^l/D_{l,t}$. In the base-$p$ addition for this binomial the low digits are $p-(t+2l)$ and $p-t$, whose sum causes one carry. The top is less than $p^2$ by $2H<p$, and there is no second carry. Thus every $D_{l,t}$ loses precisely one $p$-digit.

After extracting $U_p^{2j}$, dividing by the displayed Hasse power is exactly multiplication of $X_\pm$ and $Z$ separately by the common unit $A(Q)^{-2}$. Around $(1,1)$ the total-degree truncation defining $\mathscr P_H$ gives $\mathscr P_H(X,Z)\equiv\log X\bmod p^H$: for indices $i+b\ge H$ the omitted term has valuation at least $i+b-\lfloor\log_p(i+b)\rfloor\ge H$ since $H<p$. This continues to hold for the scaled variables. Subtraction of the two angular orientations cancels the Hasse logarithm and gives $(p+1)\log_p(w/\bar w)$ to the required precision. The proof of (2), division and tame Hecke replacement now apply verbatim. All $\mathscr P_H$ coefficients have denominators dividing $\operatorname{lcm}(1,\ldots,H-1)$, and all binomials divide $\operatorname{lcm}(1,\ldots,2(p-1)H)$. The improved weight and pole bounds in the opening paragraph follow. At the first Fourier coefficient the Hasse correction again disappears completely.
