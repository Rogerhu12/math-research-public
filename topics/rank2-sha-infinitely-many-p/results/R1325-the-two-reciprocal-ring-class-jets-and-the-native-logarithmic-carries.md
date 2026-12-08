# R1325 — 两个互易环类芽与原对数进位

**状态：已证明（本文明确陈述的中间结论）；主目标尚未完成。**

完整原稿见 [来源笔记](../notes/2026-12-08-the-two-reciprocal-ring-class-jets-and-the-native-logarithmic-carries.md)。以下保留全部证明正文。

# Two reciprocal ring class jets and cancellation of the logarithmic carries on the native row

Use the fixed conductor-three point $j_c=-12288000$, the parameter $Y=j-j_c$, and the complete Heegner maps from [the nonmaximal return](../notes/2026-12-08-the-conductor-three-heegner-return-and-the-full-nonmaximal-first-shell.md). At each sufficiently large prime let $\varepsilon=(\frac{-3}{p})$ and $d=p-\varepsilon$. Put $H(Y)=H_{-27p^2}(j_c+Y)$. The expansions below take place over a fixed good unramified coefficient field. Write $T(Y)=\tau(Y)/(aY)$ with $a=\tau'(0)$ in the fixed algebraic horizontal CM frame. Its normalized Taylor series is the same for both splitting types. In particular $T(0)=1$ and $t=T'(0)=11321/262180864000$ by [the ordinary double-point calculation](../notes/2026-12-08-the-double-horizontal-point-and-the-ordinary-native-moment-at-conductor-three.md).

For both splitting types one has
$$
 \frac{H(Y)}{H(0)}\equiv T(Y)^\varepsilon\pmod{p,Y^{d-1}},
 \qquad
 \frac{H'(0)}{H(0)}\equiv\varepsilon t\pmod p .                        \tag{1}
$$
The quotient is truncated before reducing the coefficients, since the top monomial need not be integral after this normalization. At inert primes the next term satisfies the sharper formula
$$
 \frac{H(Y)}{H(0)}\equiv T(Y)^{-1}(1-tY^p)\pmod{p,Y^{p+1}}.          \tag{2}
$$
In particular the first coefficient in (1) is nonzero for every sufficiently large prime. The Sha criterion requires a specific coefficient of a product with a marked differential, for which (1) alone does not determine nonvanishing.

For split $p$, (1) follows from (6) and (7) of the ordinary calculation. There $D(Y)=\Psi_X(0,Y)/Y$ reduces to $-1$, the slope $\rho$ is a multiple of $p$, and $Z=(H/H(0))D(0)/D$. One even has the first congruence through degree $d-1$.

For inert $p$, $d=p+1$, $H=Y^d-pU$ and $U_0=U(0)$ is a unit. Write $D_0=\tau H/Y$ and $R_*=P/P(0)$ for the normalized Hermite representative of degree $<3d$ in (2) of the nonmaximal return. The representatives there are integral over the coefficient ring, and
$$
        \frac{D_0}{D_0(0)}=T(Y)\frac{H(Y)}{H(0)} .
$$
Through degrees $<d$ the left hand side agrees with $R_*$ modulo $p$. Indeed $D_0/D_0(0)=R+H^3 Q$, where $R=R(0)R_*$, $R(0)\equiv1\bmod p^3$, and $Q$ has integral Taylor coefficients in this finite range by the radius bound in the preceding proof. The same radius bound gives integrality of the coefficients of $T$ in degrees $<d$ by division by the integral unit $U/U_0$ in this truncated ring.

Let $A_1(Y)=\Psi_X(0,Y)$. Symmetry gives $A_1(0)=H'(0)=-pU_1$ with $U_1=[Y]U$. The root value in the Hermite construction says that $R_*(y)$ is a common nonzero scalar times $A_1(y)/y$. Its integral representative modulo $H$ is obtained from
$$
 \frac{A_1-A_1(0)}Y-\frac{U_1Y^{d-1}}{U(Y)} .
$$
The first quotient is integral, congruent to $-1$ by Kronecker. The second denominator is a unit even in the integral algebra $\mathcal O[Y]/H$, since its reduction modulo the maximal ideal of the special fiber is $U_0$. The remainder of $R_*$ modulo this monic $H$ has constant term one modulo $p$. Comparing the two remainders proves that their common proportionality factor is integral with reduction $-1$. Since $H\equiv Y^d\bmod p$, the result before the quotient is
$$
           R_*\equiv1+(U_1/U_0)Y^{d-1}\pmod{p,Y^d}.                  \tag{3}
$$
Combining with $T U/U_0$ and comparing its linear term gives $U_1/U_0=-t\bmod p$. Equations (1) and (2) follow.

## The two logarithms at the multiples of $p$

Write $L=L_c=\sum_m l_mY^m$, $\mathcal D=Y\partial_Y$, and $V=U/U_0$. This is the full descended numerator. The identity $P_{\eta}^{c} f_B=\pi(g^{-1})f_B/3$ identifies its centered germ with the reverse three-isogeny pullback of $1/3$ of the original fully projected germ. At the maximal source the global unit of order three acts on the horizontal parameter through a primitive cube root. Its product of all finite torus character values is one by global reciprocity. Acting on the fully marked modular germ gives the same map after the full torus projection, including the fine-level markings transported by that unit. The resulting centered logarithm is invariant. A degree-three isogeny prime to $p$ carries both corresponding horizontal CM eigenlines to their counterparts, multiplying the horizontal projective coordinate by a constant; it is an isomorphism of the deformation disks at $p$. Thus in the fixed $\tau$ at the descended mark $L$ again has only powers with index divisible by three. In particular $L\in Y^3\mathcal O[[Y]]$ in the range of integral coefficients used below, and $h^c_{B,p+2}=0$ in characteristic zero when $p$ is inert. This conclusion uses the complete projector on the three-adic data; individual translates in its expansion need not have this vanishing.

The formula (4) in the nonmaximal return reduces to
$$
\begin{split}
 C_{p,c}\equiv{}&
 -p^2[Y^d]UL-p^2[Y^{2d}]L U(dU-\mathcal D U)\\
 &-\sum_{k=1}^{2}\frac{p^k}{k}[Y^{kd}]U^k(\mathcal D L)\log R_*
    +\frac{p^2}{d}[Y^d]U\mathcal D(L\log V)
                         \pmod{p^3}.                                   \tag{4}
\end{split}
$$
Here the needed coefficients of both displayed logarithmic contributions, after multiplication by their respective marked row, can be taken integral. In particular the integral coefficient $[Y^p]\log R_*$ may still occur in the $k=2$ term.

To see the first reduction, for any integral unit $W(0)=1$ put $b_n=[Y^n]\mathcal D\log W$. For positive $r<p$ the formal logarithm gives $p[Y^{pr}]\log W=b_{pr}/r$, and $b_{pr}\equiv b_r^p\bmod p$. One direct proof of the last identity factors $W=\prod_{n\ge1}(1-a_nY^n)$ recursively in formal integral power series. Its logarithmic derivative at $Y^m$ equals $-\sum_{n\mid m}n a_n^{m/n}$. Terms with $p\mid n$ vanish modulo $p$, leaving the asserted Frobenius. By (3), $b_1,b_2,b_3$ all vanish modulo $p$ for $W=R_*$. Consequently the coefficients of $\log R_*$ through $3d$ are integral for all sufficiently large $p$. Coefficients with index prime to $p$ were already integral by the logarithmic derivative formula. The entire $k=3$ term in the earlier expression is therefore divisible by $p^3$.

For $W=V$, the possible nonintegral coefficients through degree $2d$ occur only at $p,2p$. In the former $p[Y^p]\log V\equiv (U_1/U_0)^p=-t^p\bmod p$. In the $k=2$ term with $\mathcal D(L\log V)$ the contribution from $L\,\mathcal D\log V$ is integral. In $(\mathcal D L)\log V$ the index $2p$ cannot contribute in degree $2d=2p+2$ since $\operatorname{ord}_Y L\ge3$. The coefficient multiplying the possible denominator at $p$ is
$$
 [Y^{p+2}]U^2\mathcal D L
    \equiv U_0^2 [Y^{p+1}]T^{-2}L'
    \equiv U_0^2 [Y^{p+1}]T^{-(p+2)}L'\pmod p .
$$
In the first equality only $U/U_0$ through $p-1$ is needed, since $\operatorname{ord}_Y L'\ge2$, so the degree-$p$ correction in (2) is out of range. In the second, $T^p$ reduces to one through degree $p-1$. The coefficient on the far right is exactly $U_0^2(p+2)a^{p+2}h^c_{B,p+2}$ by formal change of variable. This is zero by the complete cubic symmetry proved above. Thus the $k=2$ term in the previous $\log V$ expression is a multiple of $p^3$, even though $[Y^p]\log V$ itself has valuation $-1$ for all sufficiently large primes. The remaining $k=1$ term does not use that logarithmic coefficient because of the same lower bound on the order of $L$. This proves (4). It preserves the nonmaximal class polynomial, its complete Hermite data, and the original usual-primary test. Nonvanishing of the remaining reading for infinitely many $p$ still needs an arithmetic argument.
