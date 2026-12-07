# An integral Selmer bound for every untwisted-in-weight coefficient of the two fixed quadratic CM sources

For either of the [two twists by $506$](2026-12-07-two-reciprocal-complete-sources-on-the-quadratic-twists-by-plus-and-minus-506.md), use its entire native Kato function $\Phi$, its invariant coordinate $z=I(t)$ and its original series
$$
 G(z)=(D\log\Phi)(t(z))=\sum_{m\ge0}f_m z^m,\qquad D=d/dz .
$$
The normalized invariant differential is that of the curve in question. The $f_m$ are fixed algebraic numbers, indexed independently of the primes. Let $p$ be any sufficiently large good inert prime, $q=p^2$, $M=q-1$, $s=\dim_{\mathbf F_p}\operatorname{Sel}_p(E/\mathbf Q)$ and $r=\operatorname{corank}_{\mathbf Z_p}\operatorname{Sel}_{p^\infty}(E/\mathbf Q)$. For **every** integer $l\ge1$,
$$
 v_p\!\left(p^{l-1}f_{lM}\right)\ \ge\
 \max\big\{s,\,(r-1)(1+v_p(l))\big\}.                             \tag{1}
$$
Here the curves have positive rank. In particular if the usual primary group is infinite, then
$$
\begin{array}{c|ccccc}
 &f_M& f_{2M}& f_{3M}&f_{4M}&f_{5M}\\ \hline
 E_{506}  &p^4&p^3&p^2&p&1\\
 E_{-506} &p^5&p^4&p^3&p^2&p
\end{array}                                                      \tag{2}
$$
means divisibility in the local coefficient ring at the original fixed CM point. The positive and negative thresholds use $s\ge4$ and $s\ge5$ respectively, as in the [two-variable determinant and original local series](2026-12-07-the-entire-first-wild-selmer-augmentation-bound-on-the-two-minus-seven-twists.md). These conclusions retain the coefficients before the change to the strict Lubin–Tate parameter. For example the terms with $f_M/p^2$ and $f_{2M}/p$ in the [full third coefficient](2026-12-07-the-fixed-complementary-scalar-and-the-third-quartic-coefficient.md) vanish modulo $p$ under either hypothesis of (2). The formula for that third coefficient on arbitrary integral sources still contains both.

## Scaled inverse and the residual row

Write $\ell$ for the strict Lubin–Tate logarithm with $\ell(Y^q-pY)=-p\ell(Y)$ and $Y(z)=\ell^{-1}(z)$. A general local Iwasawa class $u$ in the twisted integral free module of the determinant theorem has an integral Coleman logarithmic derivative $g_u(Y)=\sum_{n\ge0} c_n(u)Y^n$, extended linearly on the coefficient lattice. The derivative is taken in the invariant direction and agrees with the native $G$ after the change of coordinate. Tame averaging leaves exactly the exponents divisible by $M$. For $m=lM$ define the scalar row
$$
 C_l(u)=p^{l-1}[z^{lM}]g_u(Y(z)).
$$
Choose $\pi^M=p$. The scaled logarithm $L(Z)=\ell(\pi Z)/\pi$ has every coefficient in $\mathcal O=\mathcal O_{K_p}$ itself: the coefficient in degree $1+jM$ is $p^j\ell_{1+jM}$, independently of the choice of $\pi$. Its reduction modulo $p$ is $Z-Z^q$. Indeed the only exponents in $\ell$ are $1+jM$ by the Teichmüller automorphisms. At $j=1$ its coefficient is $-1/(p(1-p^M))$. At $j\ge2$, integrality of the invariant differential $\ell'$ bounds the denominator by the $p$-part of $1+jM$. For $j=2$ this is a unit and for $j\ge3$ one has $1+jM<p^j$. These terms acquire a factor $p$ after scaling. Its inverse $U(Z)=Y(\pi Z)/\pi$ is therefore integral, with
$$
 \bar U(Z)=\sum_{n\ge0} Z^{q^n},\qquad \bar U-\bar U^q=Z.
$$
Substituting $z=\pi Z$ scales a term of degree $lM$ by $p^l$. After deleting the constant and dividing by $p$, all terms on both sides are in $\mathcal O[[Z]]$: a term of degree $jM$ supplies $\pi^{jM}/p=p^{j-1}$. The inverse $U$ is already over $\mathcal O$ by formal inversion. Thus in the base field, without any help from the global class,
$$
 C_l(u)=[Z^{lM}]\sum_{j=1}^{l}p^{j-1}c_{jM}(u)\,U(Z)^{jM}.
$$
There is no contribution from $c_0$ to a positive power. Hence the row is integral and
$$
 C_l(u)\equiv b_l c_M(u)=b_l g_u(0)\pmod p,\qquad
 b_l=\binom{ql-1}{l-1}\bmod p.                                 \tag{3}
$$
For the scalar write $\bar U=ZH(Z^M)$; then $H=1+wH^q$. Lifting this last equation with integral coefficients and using Lagrange inversion yields $[w^{l-1}]H^{q-1}=(q-1)\binom{ql-1}{l-1}/(ql-1)$. The last denominator is a $p$-unit and the prefactor is one modulo $p$. In particular $b_l=(-1)^{l-1}$ if $1\le l\le p$ and $b_{p^a}=1$ for every $a\ge0$, by Lucas's theorem. The identity $c_M(u)\equiv g_u(0)$ is the once-differentiated Coleman norm evaluated on $E[p]$, as proved in equation (3) of the determinant note. Reduction commutes with extending the integral coefficient lattice.

For $\gamma\in\Gamma$, the twisted Coleman action on $g_u$ is dilation by $[\rho(\gamma)]$ with the derivative scalar already cancelled by the Tate-module dual generator. Thus $C_l$ is a row for the specialization $\Lambda=\mathcal O[[\Gamma]]\to\mathcal O$ given by $\gamma\mapsto\rho(\gamma)^{lM}$. It is integral and continuous: it is given in a local free basis by the two scalars calculated above, or directly by a finite Taylor coefficient of the continuous Coleman map. This character reduces to augmentation modulo $p$.

Append this specialized row after localization to the same two-term global matrix $B$ of the determinant theorem. By (3) the new residual row kills the entire residual local finite Kummer condition. Indeed a local point class lifts to an integral class whose dual exponential is zero, and the residual functional of $g_u(0)$ is given by the reciprocity statement in that theorem. Thus the residual kernel of the augmented square matrix contains the $s$-dimensional Selmer group. Removing unit pivots leaves at least $s$ rows and columns with every entry divisible by $p$. The determinant belongs to $p^s\mathcal O$. The signed-minors description identifies it up to an integral unit with $C_l$ on the original smoothed elliptic-unit vector. On this row the smoothing multiplier is $\pm(25+5\langle5\rangle^{lM})/2$, together with an invertible change of generator; its reduction is $\pm15$. The prime-to-$p$ average also preserves this coefficient exactly. This proves the first bound in (1) for the unsmoothed $\Phi$.

For the second bound use the integral inclusion of that same local vector in $I_\Gamma^{r-1}H^1_{\rm Iw}(K_p,T)$, where $I_\Gamma$ is the augmentation ideal, proved over characteristic zero and contracted in the determinant note. Every $\rho(\gamma)^{lM}-1$ belongs to $p^{1+v_p(l)}\mathcal O$ by the binomial theorem, since $\rho(\gamma)\in1+p\mathcal O$. Apply the integral row. This argument uses the genuine corank $r$; finite $p$-torsion in the usual Tate–Shafarevich group contributes only to the residual bound in (1).

## Growth of this same algebraic sequence at a fixed prime

For completeness let $e_p$ be the vanishing order at zero of the **original** analytic moment $\mathcal M(g;s')$ specified in the determinant note. It is finite there by the nonzero positive-weight Euler products and satisfies $e_p\ge r$. Then for all sufficiently large $k$ (depending on $p$) one has the exact affine growth law
$$
 v_p\!\left(p^{p^k-1}f_{p^kM}\right)=k e_p+c_p .               \tag{4}
$$
Indeed the original moment evaluates at every positive multiple $m$ of $M$ to
$$
 (1-(-p)^{m+1}/q)\Omega_p^{-m}\,m! f_m .
$$
The first factor is a unit for these $m$. By [Schneider–Teitelbaum, Lemma 3.4(b)](https://ems.press/content/serial-article-files/25890), $v_p(\Omega_p)=1/(p-1)-1/M$, since $K_p/\mathbf Q_p$ is unramified quadratic. For $m=p^k M$ its digit sum in base $p$ is $2(p-1)$, so Legendre's formula gives $v_p(\Omega_p^{-m}m!)=p^k-2$. Therefore the valuation on the left of (4) is $1+v_p(\mathcal M(g;p^kM))$. The first nonzero Taylor coefficient of $\mathcal M$ at zero dominates for large $k$, giving (4). The constants and the point where this equality starts can depend on $p$. Neither (1) nor the nonzero complex critical values by themselves give a uniform upper bound for $e_p$ as $p$ varies.
