# R1387 — 完整立方包的统一四零点界及通常五、七主部有限

**状态：已证明（本文明确陈述的中间结论）；主目标尚未完成。**

完整原稿见 [来源笔记](../notes/2026-12-08-a-four-zero-bound-for-the-full-cubic-packet-and-the-usual-primary-groups-at-five-and-seven.md)。以下保留全部证明正文。

# A uniform four-zero bound for the complete cubic packet and the usual primary groups at five and seven

Put $K=\mathbf Q(\sqrt{-3})$, $R=E_{-45000}$, $D=E_{-648}$ and $D'=E_{-200}$, where $E_d:y^2=x^3+d$. Write $H_C(m)$ for the primitive diagonal central value in the Néron frame. In the common level-$360$ frame put $u_C=(d_C/d_R)^{1/6}>0$, $(r_R,r_D,r_{D'})=(1,6,3)$ and
$$
 J_C(k)=r_C(d_R/d_C)^{2k}H_C(6k),\qquad k\ge0 .
$$
Thus $J_C(k)$ is $u_C$ times the $(6k)$-th derivative of the actual complete marked row. The constant factors $u_C$ can be absorbed in the three coefficients of any linear combination. These identifications and the exact arithmetic at $k=1,2$ are proved in [the two fixed jet determinants](../notes/2026-12-08-two-fixed-jet-determinants-of-the-cubic-packet-and-every-positive-even-diagonal.md).

For every nonzero algebraic triple $(c_R,c_D,c_{D'})$, the equality
$$
 c_RJ_R(k)+c_DJ_D(k)+c_{D'}J_{D'}(k)=0                          \tag{1}
$$
holds at no more than four distinct positive integers $k$. When $c_R=0$ the bound is two. In fact the respective normalized functions have at most four and two zeros, counted with multiplicity, on the whole closed $7$-adic unit disk; in the latter assertion the common double zero of both rank-two functions at the origin is removed. The usual groups $\Sha(D/\mathbf Q)[5^\infty]$, $\Sha(D/\mathbf Q)[7^\infty]$ and $\Sha(D'/\mathbf Q)[7^\infty]$ are finite.

## The three identical local Euler factors at seven

The three integral short equations have the same reduction $y^2=x^3+3$ at $7$. The six nonzero $x$-coordinates give $x^3=\pm1$ with $x^3+3$ a nonzero square in both cases. At $x=0$ the value $3$ is nonsquare. Thus $\#C(\mathbf F_7)=13$ and the trace is $-5$. Fix one prime $\mathfrak q\mid7$ in $K$ and its coefficient embedding. For each curve the CM generator $x_C=\phi_C(\mathfrak q)$ generates this same ideal and satisfies $x_C+\bar x_C=-5$, $x_C\bar x_C=7$. The two roots of the quadratic belong to distinct primes over $7$. Hence all three $x_C$ equal the same root $x$. Equivalently the fixed cubic extension $K(\sqrt[3]{15})$ splits completely there: $15\equiv1\bmod7$ and Hensel lifting applies to $X^3-15$.

Use the anticyclotomic Katz series $A_C(T)$ of [the ordinary interpolation and control calculation, (4)–(5)](../notes/2026-12-08-the-split-ordinary-selmer-bound-on-the-same-diagonal-central-values.md). Its hypotheses here are explicit. The primitive conductors $72,120,360$ are all prime to $7$. The unit group of the common old modulus has primes from the groups at $2,3,5$, with prime-to-residue-character factors $3,2,24$ respectively; hence its order is prime to $7$. The class number of $K$ is one, $7>3$, the reduction is good ordinary and nonanomalous, and the chosen connected tame inertia has order six and survives the pro-$7$ extension. The base-to-tower restriction and the two CM idempotents of that proof therefore bound the whole rational usual Selmer corank by $\operatorname{ord}_T A_C$. The primitive unsmoothed integral measures are in the integers $W$ of the completed unramified coefficient field. Choose compatible ordinary periods $\Omega_{C,7}=u_C^{-1}\Omega_{R,7}$ by transporting the Néron differentials. The underlying isomorphisms are integral: the required sixth roots are cube roots of the rational squares' square roots, and $25/3$, $15$ are cubes modulo $7$ (respectively $-1,1$); their lifts, and all their $\mu_3$-conjugates, are in $\mathbf Z_7^\times$. All three CM curves have the same character ratio on raising it to the sixth power. Put $u=(\widehat\phi_C/\widehat{\bar\phi}_C)^6(\gamma)$; for an anticyclotomic generator $\gamma$, $v_7(u-1)=1$.

With $m=6k$ the exact imprimitive corrections and both period factors in ordinary interpolation are
$$
 A_C(u^k-1)
 =\frac{\Omega_{C,7}^{2m+1} f_C^{2m}}{6}
   \left(1-\frac{x^{2m+1}}{7^{m+1}}\right)^2 H_C(m).              \tag{2}
$$
For $k>0$ each Euler factor is a unit since $v_7(x)=1$. At $k=0$ the expression subtracted from $1$ is $1/\bar x$, and $\bar x\equiv-5\bmod\mathfrak q$ is different from 1. The old data give $L(R,1)/\Omega_R^+=6$ (the rank-zero modular-symbol ratio for Cremona $388800{\rm o}1$), $f_R=360$ and $\Omega_R=\Omega_R^+$ for the negative short model. Thus $H_R(0)=6f_R\cdot6$ is a $7$-unit and $A_R(T)$ is an integral unit. For the two rank-two curves the rank and control imply $T^2\mid A_C(T)$. The actual values
$$
 H_D(6)=37035532800,\qquad H_{D'}(6)=2286144000
$$
both have $7$-valuation exactly two. By (2) each $A_C(T)/T^2$ has unit constant coefficient and so is an integral unit. This proves for every $k\ge1$
$$
 v_7 H_D(6k)=v_7 H_{D'}(6k)=2(1+v_7 k),\qquad v_7 H_R(6k)=0.     \tag{3}
$$
It also gives usual corank exactly two for each of $D,D'$. Their ranks are two, so the cofinitely generated usual primary Sha groups at seven are finite.

## A degree bound for every fiber

For $C,E$ in the packet, (2) yields the exact ratio on every positive integer $k$,
$$
 \frac{J_C(k)}{J_E(k)}
   = \frac{r_C u_C}{r_E u_E}
     \left(\frac{f_E}{f_C}\right)^{12k}
     \frac{A_C(u^k-1)}{A_E(u^k-1)}.                                \tag{4}
$$
The common Euler factor has canceled at the same algebraic weight for the same $\mathfrak q$. The conductor power is evaluated on the full closed disk by exponentiating $k\log((f_E/f_C)^{12})$; its base is $1\bmod7$. Put $L=\log u$, $v_7(L)=1$. For an integral power series $B(T)$, ordinary integer powers show
$$
 [k^j] B(e^{kL}-1)\in \frac{7^j}{j!}W .
$$
Indeed the coefficient of $(e^{kL}-1)^i$ is $i!\left\{\begin{smallmatrix}j\\i\end{smallmatrix}\right\}L^j/j!$ and vanishes for $i>j$. Multiplying by the conductor exponential preserves the bound by the binomial formula. The coefficient bound tends to zero in absolute value, proving convergence in the Tate algebra on the closed disk. Integral units under this substitution are Tate-algebra units, since their nonconstant coefficients have positive valuation and the constant coefficient is a unit.

Apply this to $P(k)=J_D(k)/J_{D'}(k)$ after removing the common factor $T^2$. This is an analytic unit on the closed disk. The certified jet difference gives
$$
 \frac{P(2)}{P(1)}-1=
 \frac{143286143/36450}{7382089/400},\qquad
 143286143=7^2\cdot2924207,\quad 7\nmid2924207\cdot7382089.
$$
This follows by dividing the difference between the two common-frame twelfth-to-sixth ratios by the second ratio; their common factor $d_R^2$ cancels. Hence $v_7(P(2)-P(1))=2$. At least one nonconstant coefficient of $P$ has valuation at most two, whereas $j-v_7(j!)\ge3$ for every $j\ge3$. Subtracting any constant affects only degree zero. Consequently $P-c$ has Weierstrass degree at most two for every $c\in\mathbf C_7$; in particular it is never the zero function. Strassmann's bound (equivalently Weierstrass preparation on the closed disk) proves the asserted two-point bound, including multiplicities.

For the complete packet put $G(k)=J_{D'}(k)/J_R(k)$. By (4) and (3),
$$
 G(k)=7^2 k^2 U(k)
$$
with $U$ a Tate-algebra unit. Indeed $(e^{kL}-1)/(7k)$ has unit constant $L/7$ and every positive coefficient has positive valuation, and the remaining quotients are units. Divide (1) by $J_R(k)$; the normalized function is
$$
 c_R+G(k)\big(c_D P(k)+c_{D'}\big).
$$
If $c_D,c_{D'}$ are both zero the normalized function is a nonzero constant. Otherwise the product in the second term has Weierstrass degree at most four. This uses additivity of that degree for nonzero series, obtained by reducing each series of Gauss norm one and multiplying its reduction over the residue field. Its constant term is zero, so adding $c_R$ can leave the largest index of maximal absolute coefficient unchanged or reduce it to zero. In particular the result is nonzero and has degree at most four. The coefficients of all three fixed sections may be taken in any number field and embedded together into $\mathbf C_7$. This proves (1).

## The supersingular prime five for the original curve

Here use the rank-zero reference $E=E_{81}$, whose primitive conductor generator is $18$. The exact rank-zero data for Cremona $972{\rm b}2$ give $L(E,1)/\Omega_E^+=1$: the torsion order is three, Tamagawa product nine and the exactly computed analytic Sha order is one. The data and the modular-symbol justification for this rational quotient are given in [the packet rank calculation](../notes/2026-12-08-two-rank-two-curves-in-one-fourth-order-toric-quotient-of-a-fixed-rank-zero-newform.md). For the positive short model the marked lattice generator differs from the real period by a sixth root of unity times $1/\sqrt{-3}$ or a unit. Either possibility is a $5$-unit, giving $v_5 H_E(0)=0$. In particular [Burungale–Kobayashi–Ota, Corollary 4.11(i)](https://doi.org/10.1017/S147474802300021X) makes the rank-zero Rubin signed series $\mathscr L_E$ an integral unit.

To check its specific local specialization at $m=6$, use the original horizontal identity of [the signed comparison, (6)](../notes/2026-12-08-the-signed-quotient-at-every-algebraic-weight-on-the-fixed-rank-two-eisenstein-family.md). Write $d=81$, $V=B/t$, $W_0=27d^2/(4t^3+27d^2)$ and $A(0)=V(0)=1$. Lagrange inversion gives exactly
$$
 H_E(6)=6!(6d)^6[t^6]\,F_E(t)W_0(t)A(t)^6 V(t)^{-7}.
$$
The old mark section $F_E$ is integral over the unramified coefficient ring: the prime-to-five sections are étale, and at each original nonzero section the rational logarithmic derivative of the sigma division function for $c=73$ is regular as $cT=T$ and $c(c-1)$ is a unit. One may use the integral division polynomial of the good short model to see this directly. The PF coefficient recurrence is
$$
 a_{n+3}=-\frac{(4n+1)(4n+7)}{108d^2(n+2)(n+3)}a_n .
$$
On the first solution, $a_3=-7/(648d^2)$ and $a_6=-247a_3/(3240d^2)$, so $5a_6$ is a unit. On the second solution the relevant denominators through degree seven use $(3,4)$ and $(6,7)$ only. Thus every coefficient through degree six in $F_EW_0V^{-7}$ is integral. In $A^6$ the only possible denominator at that degree is the term $6a_6$. Multiplying by the factorial yields
$$
 H_E(6)\equiv (6!/5)(6d)^6\cdot 6(5a_6)F_E(0)\not\equiv0\bmod5.  \tag{5}
$$

The supersingular comparison at this prime uses the common old modulus $72$, whose unit group has order $(4-1)4^2\cdot(3-1)3^3=2592$; it is prime to five. Passing from $18$ to $72$ increases only the exponent at the already ramified prime two, and all resulting old degree and marking factors are units at five. Both curves have good supersingular reduction, $5\nmid6$, the class number of $K$ is one and the smoothing $73(73-1)$ is a unit. Their rational short coefficients have ratio $-648/81=-8=(-2)^3$, a sixth power over $K_5$ because $-2$ is a square in its unramified quadratic residue field and lifts by Hensel. The signed Tate lattices and their Néron frames therefore match up to units. At the inert prime the type is the Lubin–Tate character for $-5$ with initial tame group of order $5^2-1=24$. Both curves have positive sign.

These verify the local and old hypotheses in [the signed control and Tsuji comparison](../notes/2026-12-08-the-signed-quotient-at-every-algebraic-weight-on-the-fixed-rank-two-eisenstein-family.md). Concretely the evaluation has indices $(m+1,m)=(7,6)$, with difference one. Corestricting the twisted old theta unit gives the same specialization used in the signed series; the two factors $1/m!$ and the removed Euler factor $1+1/5$ cancel between the transported two local evaluations. At this weight (5) makes the reference dual exponential nonzero. Thus at $\nu_6=(\rho/\bar\rho)^6$,
$$
 v_5\mathscr L_D(\nu_6)=v_5(H_D(6)/H_E(6))=2,
 \qquad v_5(\nu_6(\gamma)-1)=1 .
$$
The signed-control bound on the augmentation order is at least the whole rational usual corank, itself at least two. Integrality and the displayed evaluation force $\mathscr L_D=T^2$ times an integral unit and that corank to equal two. The usual Kummer sequence gives the claimed finiteness at five. The curve $D'$ has bad reduction at five. The fiber bounds concern the characteristic-zero moments of fixed old rows; the argument gives no bound on their divided second moment at infinitely many varying study primes.
