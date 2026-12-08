# R1324 — 双水平点与导子三的原普通矩

**状态：已证明（本文明确陈述的中间结论）；主目标尚未完成。**

完整原稿见 [来源笔记](../notes/2026-12-08-the-double-horizontal-point-and-the-ordinary-native-moment-at-conductor-three.md)。以下保留全部证明正文。

# The double horizontal point and the ordinary native moment at conductor three

Use the fixed curves $B=E_{-8}$, $E=E_{-648}$, $A=E_{-72}$ and the physical Heegner maps on the descending modular branch of [the conductor-three calculation](../notes/2026-12-08-the-conductor-three-heegner-return-and-the-full-nonmaximal-first-shell.md). That calculation keeps the complete local projectors at three. Its numerator comes from the original $B$ map with matrix coefficient $1/3$, and its reference is the specified reverse degree-three pullback of the original $E$ map with coefficient one. Both equalities hold in the old representation and before the separate operations at the study prime. Put $j_c=-12288000$, $Y=j-j_c$, and use the centered group logarithm $L_c(Y)$ of the numerator at the prescribed mark. This is a fixed characteristic-zero series, and its derivative is integral away from a finite set of primes, after a fixed clearing. All coefficient comparisons below are in the good unramified completion of that coefficient field.

Let $p$ be a sufficiently large rational prime split in $K=\mathbf Q(\sqrt{-3})$. Set $d=p-1$ and use the monic symmetric classical modular polynomial. Define
$$
 \Psi(X,Y)=\Phi_p(j_c+X,j_c+Y),\quad H(Y)=\Psi(0,Y)/Y^2,\quad
 D(Y)=\partial_X\Psi(0,Y)/Y,\qquad
 Z(Y)=\frac{H(Y)}{H(0)}\frac{D(0)}{D(Y)}.                         \tag{1}
$$
The truncation of $Z$ to degrees below $d$ is integral with constant term one. Let $\rho$ denote the connected horizontal slope, normalized below, and take the fixed rational constant
$$
                  t=\frac{11321}{262180864000}.                     \tag{2}
$$
If the entire usual $p$-primary Tate–Shafarevich group of $E$ is infinite, then
$$
 [Y^{p-2}]\,L'_c(Y)\,Z(Y)
          \bigl(1-p\log Z(Y)+t\,\rho Y Z(Y)\bigr)
                       \equiv0\pmod{p^2}.                           \tag{3}
$$
All logarithmic denominators needed in (3) are prime to $p$. One may use $-H(0)/D(0)$ for $\rho$ in (3). The polynomial $H(Y)$ is $H_{-27p^2}(j_c+Y)$, the same ring class polynomial used at the inert primes in the preceding calculation. The two splitting types impose different readings of that polynomial.

## Two horizontal edges and the canonical branch

The order $\mathcal O_3=\mathbf Z+3\mathcal O_K$ has class number one and units $\{\pm1\}$. For split $p\nmid6$, two of the $p+1$ cyclic isogenies out of the canonical elliptic curve are horizontal. Their ideals both have generators in the order and their quotients have the same $j_c$. The other $p-1$ edges give the distinct classes with multiplier order $\mathcal O_{3p}$: extension of proper ideals to $\mathcal O_3$ has one target class, and the ratio of units in the two residual split factors gives $(\mathbf F_p^\times)^2/\mathbf F_p^\times$. The units of $\mathcal O_3$ introduce no further quotient. This proves the integral factorization in (1) and the stated identification of $H$. The point $j_c$ is distinct from $0,1728$ modulo all sufficiently large $p$. Thus $Y$ is an integral uniformizer in each returned marked deformation disk; the underlying elliptic curve is ordinary since $p$ splits.

The ordinary Serre–Tate parameter on the canonical disk has its center at $q=1$. Choose a generator $\pi\in\mathcal O_3$ of the connected prime, so $\rho=\pi/\bar\pi$ in compatible integral CM axes has $v_p(\rho)=1$. The two choices of sign for this generator give the same $\rho$. For the canonical connected isogeny, regarded after the fixed identification of its canonical target with the same center, the formal torus has coordinate change $q\mapsto q^\rho$. Indeed the map on the connected axis has scalar $\pi$ and on the étale quotient scalar $\bar\pi$, so functoriality of the Kummer extension gives $q_{\rm target}^{\bar\pi}=q_{\rm source}^{\pi}$. Coefficient Frobenius is not applied to a variable $Y$ in this geometric disk correspondence. Only the coarse $j$-map of this isogeny will be used to compute (1). Any old marking changes under a horizontal ideal remain in the original Heegner maps and measure comparison. On the coarse canonical self-isogeny the same fixed algebraic frame at $j_c$ is used on both sides. The opposite horizontal edge consequently has reciprocal slope. In particular no independent choice of an old Euler factor is involved in $\rho$.

In these frames the nonhorizontal quotients of the preceding canonical neighbor have $q=\epsilon$, $\epsilon\in\mu_p\setminus\{1\}$. This follows from the graphs of the nonzero connected translates in the étale cyclic subgroups at the horizontal predecessor. The canonical center of that neighbor again has $j_c$. The comparison with $Y$ on the ordinary disk has unit linear coefficient, so each $Y$-value has valuation $1/d$. Therefore $H$ is Eisenstein, $v_p H(0)=1$, and its coefficients strictly below the leading term are divisible by $p$. The classical Kronecker congruence gives
$$
          \Psi(X,Y)\equiv(X^p-Y)(X-Y^p)\pmod p
$$
in our centered coordinates, since $j_c\in\mathbf Z$. The ordinary double point and symmetry give $\partial_X\Psi(0,0)=\partial_Y\Psi(0,0)=0$ exactly. Hence $D\in\mathbf Z[Y]$, $D\equiv-1\bmod p$, and $Z$ is integral after truncation as stated.

Write $X=Yz$ and divide $\Psi(Yz,Y)$ by $Y^2$. The result is an honest polynomial:
$$
 H(Y)+D(Y)z+C_2(Y)z^2+
                \sum_{j\ge3} Y^{j-2} C_j(Y)z^j,\qquad
 C_j(Y)=[X^j]\Psi(X,Y).                                               \tag{4}
$$
Its specialization at $Y=0$ is $H(0)+D(0)z+H(0)z^2$ by symmetry. Its slopes are the slopes $\rho,\rho^{-1}$ of the two true horizontal self-isogenies just found. In particular the small slope is the unique root in $p\mathbf Z_p$ and
$$
                   \rho=-\frac{H(0)}{D(0)}(1+\rho^2).               \tag{5}
$$
There is no choice between the roots of a formal square root at a singular point in the following computation. The reduction of (4) is
$(Y^{p-1}z^p-1)(z-Y^{p-1})$. The solution $z\equiv Y^{p-1}\bmod p$ has invertible derivative in $\mathbf F_p[[Y]]$. Indeed its derivative evaluated there is $Y^{p^2-1}-1$. Hensel lifting in the $p$-adically complete power series ring gives a unique integral branch, and $X=\phi(Y)=Yz(Y)$ is the ordinary canonical Frobenius quotient branch. Its reduction is Frobenius on the ordinary deformation disk, and its linear coefficient is the small root (5). On the quotient by $Y^d$, $z\equiv0\bmod p$ and $C_2\equiv0\bmod p$ by Kronecker. Thus (4) gives $z\equiv-H/D\bmod(p^3,Y^d)$. Division by $\rho$ and (5) now give
$$
             \frac{\phi(Y)}{\rho Y}\equiv Z(Y)\pmod{p^2,Y^d}.       \tag{6}
$$
Upper-degree terms of $H/H(0)$ having a $p$-denominator are excluded by the stated truncation, before division where necessary.

## A fixed CM tangent and the original coefficient

Use the fixed horizontal ratio $\tau$ at the center defined by the two CM de Rham eigenlines and normalize only its constant term to zero. Its first derivative $a=\tau'(0)$ is a fixed algebraic unit outside finitely many primes. The ordinary comparison gives $\tau=c_p\log q$ for a $p$-adic unit $c_p$, with matching signs for the Kummer versus Serre–Tate coordinate, as proved in [the original ordinary moments](../notes/2026-12-08-the-original-ordinary-heegner-ratio-and-fixed-serre-tate-moments.md). Thus $\tau(\phi(Y))=\rho\,\tau(Y)$ exactly. For $n<p$ its Taylor coefficients are integral: use $q(Y)\in1+Y\mathcal O[[Y]]$ and truncate the ordinary logarithm, whose denominators in this range are units. Writing $\tau(Y)=aY(1+tY+\cdots)$, equation (6) yields
$$
  \frac{\tau(Y)}{aY}
       \equiv Z(Y)\bigl(1+t\rho Y Z(Y)\bigr)\pmod{p^2,Y^d}.       \tag{7}
$$
Indeed the coefficients beyond the quadratic term in $\tau(\phi(Y))/(\rho aY)$ have a factor $\rho^2$ through this degree range. The possible term of degree $p$ or higher in $\tau$ cannot enter before $Y^{p-1}$ in (7).

For the rational normalization in (2) use the Hauptmodul from [the horizontal and descending branches](../notes/2026-12-08-the-horizontal-degree-three-branch-and-the-nonzero-global-weight-fourteen-output.md),
$$
 J(z)=\frac{432z(5z-4)^3}{(z-1)(z+1)^3},\qquad z_0=4/5.
$$
The maximal endpoint has $j=J(z)$ and the nonmaximal endpoint has $j=J(-z)$ at this mark. On the order-three cover at the maximal endpoint the projective period has form $\mathrm{const}\cdot J(z)^{1/3}(1+O(J(z)))$: the cubic CM unit acts through a primitive cube root on the deformation tangent and on the period with simple zero. The quotient of the two local parameters is invariant under that unit and hence is a series in $J(z)$. The fixed degree-three isogeny carries each CM horizontal line to its corresponding horizontal line (the conjugate line as well), so the two projective period ratios differ by a nonzero scalar on the common fine disk. This scalar cancels in $\tau''(0)/(2\tau'(0))$. Explicitly, for $v=z-z_0$ one has
$$
 Y=-\frac{647680000}{3}v-\frac{63246400000}{27}v^2+O(v^3),
 \qquad J(z)^{1/3}=\mathrm{const}\cdot v(1+55v/36+O(v^2)).
$$
If the first two coefficients of $Y$ above are $a_1,a_2$, inversion gives
$t=(55/36)/a_1-a_2/a_1^2$ and hence (2).

Write $h^c_{B,d}$ for the coefficient of $\tau^d$ in the original descended numerator $L_c$. Formal residue change of variables gives exactly
$$
 d a^d h^c_{B,d}=
     [Y^{d-1}]L'_c(Y)\left(\frac{\tau(Y)}{aY}\right)^{-d}.
$$
The ring modulo $Y^d$ only sees logarithmic denominators $<p$. As $-d=1-p$, the power on the right hand side of this equality is congruent modulo $(p^2,Y^d)$ to $Z(1-p\log Z+t\rho YZ)$ by (7). This proves the congruence with $d a^d h^c_{B,d}$ on the left without assumptions on the Selmer group. For the stated consequence, the bad usual primary group gives the double vanishing of the original $B$ unit-distribution Mellin series at augmentation by the ordinary comparison cited above. For $m=p-1$ this implies $m!h^c_{B,m}\in p^2\mathcal O$: on units one expands $x^m=\langle x\rangle^m$ to order one and the first two integrals vanish, and on nonunits the excluded integrand $x^{m-1}$ is in $p^{m-1}\mathcal O$. The invariant horizontal frame changes by a $p$-unit after transport by the three-isogeny, and the actual complete $B$ map changes by $1/3$, so the divisibility holds unchanged for the absolute coordinate $h^c_{B,m}$. Since $d,d!,a$ are units, (3) follows. Its right hand side uses the same two genuine maps and fixed old characters as the inert computation. A proof that the specified residue is nonzero to the required precision at infinitely many primes remains open.
