# R4083 — The last primitive pole is a common Hasse constant and the ordinary digit uses only the last third of one fixed logarithmic sequence

**状态：已证明（本文明确陈述的中间结论）；主目标尚未完成。**

完整原稿见 [来源笔记](../notes/2026-12-14-the-last-primitive-pole-is-a-common-hasse-constant-and-the-ordinary-digit-uses-only-the-last-third-of-one-fixed-logarithmic-sequence.md)。以下保留全部证明正文。

# The last primitive pole is a common Hasse constant and the ordinary digit uses only the last third of one fixed logarithmic sequence

Use the untranslated rational function $G$ and the [fixed inverse branches and logarithmic polynomials](../notes/2026-12-14-one-fixed-logarithmic-germ-on-the-primitive-fiber-removes-the-upper-two-thirds-of-every-old-pole-without-changing-the-original-residue.md). On the $w=y^2/225$ line the primitive poles are $w_i$, $1\le i\le d$. The parameter is $X=1/G$, the old branches are $w_i(X)$, and $\deg P_j(w)<d$ with simultaneous power series
$$
       \sum_{j\ge1}P_j(w_i(X))X^j=\log(z_i(X)/(r_iX)).
$$
All these polynomials are fixed before choosing the study prime. Put $k=\operatorname{ord}_{1/w=0} G>0$, $J=(p-1)/3$, $s=\lfloor(J+d-1)/k\rfloor$, and take $p$ sufficiently large. As before $d_p=90^{p-1}$, $h=p/\pi$ and $e=p-1$. At every ordinary study mark
$$
 \begin{aligned}
 d_pP_{p-1}(w)-h/p&\in\mathcal O_p[w],\\
 P_{p-1}^{\,0}(w)&=P_{p-1}(w)-P_{p-1}(0)\in\mathcal O_p[w].
 \end{aligned}                                                          \tag{1}
$$
With the explicit polynomial $A_p$ of the [single divided-curvature residue](../notes/2026-12-14-one-residue-of-the-divided-p-curvature-on-the-original-rational-function-and-an-explicit-polynomial-primitive-gives-the-native-ordinary-digit.md), the native digit is
$$
 \boxed{\displaystyle
 h^2e^2 M_2/p^2\equiv 6\operatorname{Res}_{w=\infty} A_p(w)\,
 d\!\left(\overline P_{p-1}^{\,0}(w)\overline G+
              \sum_{n=2}^{s}\overline P_{p-n}(w)\overline G^n\right)
                      \pmod p.}                                         \tag{2}
$$
The factor six is the ramification index at the original elliptic origin. In particular the source side of this pairing uses only the fixed sequence at indices $p-s,\dots,p-1$, with subtraction of a fixed basepoint value at the last index. The test $A_p$ still uses the marked division isogeny.

Here is the last coefficient. At each primitive branch put $L_i(X)=\log(z_i(X)/(r_iX))$. Multiplying the integral function $S_p=(cD^{p-1}G-hG+d_pG^p)/p$ by $X^p$ gives, through degree $p-1$ in characteristic zero, the Taylor coefficients of
$$
               d_p(1-\exp(-pL_i(X)))/p-(h/p)X^{p-1}.
$$
The omitted terms have degree at least $p$, by the pure logarithmic principal part of $cD^{p-1}G$. The coefficients of $L_i$ through degree $p-2$ are integral. At degree $p-1$ only the integration coefficient of degree $p$ in $z_i$ can have one factor of $p$ in its denominator. The constant term of $L_i$ is zero. Consequently every term contributing to $[X^{p-1}]L_i^\nu$ for $2\le\nu\le p-1$ uses only integral lower coefficients. Its scalar $p^{\nu-1}/\nu!$ is divisible by $p$. Thus the degree-$p-1$ coefficient of the last display agrees with
$$
                   d_p[X^{p-1}]L_i-h/p
$$
modulo $p$, and this difference from an integral coefficient has valuation at least one. After subtracting the integral lower polynomials $d_pP_j(w_i(X))X^j$, $1\le j\le p-2$, we obtain integrality of $d_pP_{p-1}(w_i)-h/p$ at all the old marks. Their fixed unit Vandermonde matrix gives the first line of (1) coefficientwise. Subtracting its value at $w=0$ gives the second line.

More generally we now know all the primitive principal parts. The rational function
$$
 \overline S_p-
      \overline{(d_pP_{p-1}-h/p)}\,\overline G-
       \sum_{n=2}^{p-1}\overline P_{p-n}\,\overline G^n
$$
is regular at every primitive mark by the branch calculation. Away from these marks no finite point can be a pole, hence the difference is an ordinary polynomial in $w$. Its product after differentiation with the polynomial $A_p$ has zero residue at infinity. The terms with $n>s$ have vanishing order $kn-(d-1)>J$ at infinity, so they give zero individually as well.

Finally, $dA_p=v\omega$ for the reduction $v$ of the genuine first spectral derivative $V$. Since $V$ is regular at every nonzero old point, the global residue theorem gives
$$
 \operatorname{Res}_O A_p\,d\overline G
  =-\operatorname{Res}_O v\overline G\,\omega
  =\sum_U r_U v(U)=0 .
$$
Indeed in characteristic zero $\sum_U r_UV(U)=0$ by the actual zeroth and first native moments, as in the [full ordinary derivative vector](../notes/2026-12-14-the-entire-original-ordinary-second-derivative-is-one-fixed-old-functional-of-a-global-integral-vector-with-a-finite-algebraic-approximation-at-every-precision.md). The integral polynomial $d_pP_{p-1}-h/p$ may therefore be replaced in the pairing by its difference from its value at zero. Since $d_p\equiv1$, this is exactly the fixed difference in (1) on reduction. This proves (2) and removes the common Hasse correction from the actual marked functional. No nonvanishing of the resulting scalar is assumed.
