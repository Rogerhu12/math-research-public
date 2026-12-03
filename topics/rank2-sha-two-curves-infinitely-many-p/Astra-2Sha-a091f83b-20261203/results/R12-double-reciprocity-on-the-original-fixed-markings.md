# R12：两次普通互反将原二、三矩化到原标记上的有限推前

**已证明（中间结论）。** 2026-12-03。完整处理原点与移动群的贡献；推前的分点纤维仍依赖素数和精度，不据此声称固定有界秩或无穷素非消失。

Let $R_*, f,\mu=\mu_f,H,\mathscr S,M,\Omega$ have the complete original marking and normalizations of R7, R8, R10 and the preceding [ordinary-residue calculation](R11-ordinary-residue-reciprocity-for-the-original-two-arithmetic-moments.md). Here $\mathscr S\subset E[M]\setminus\{O\}$ is the actual pole support of $H$, $M$ is even, $N=p^2-1$, $p\equiv3\bmod4$ is sufficiently large and good, and $u_T=E_1^*(T)$ is the canonical torsion coordinate on the universal additive extension. Put
$
 A_b(Z)=\zeta(bZ)-b\zeta(Z),\qquad
 c(T,W)=\zeta(T+W)-\zeta(T)-\zeta(W).
$
Both multiplication difference and addition slope are rational. Use $d w=\omega$ for the invariant logarithm coordinate at $O$, and $t=-x/y$ for its integral algebraic parameter. Write $\eta=\Omega^N/p^p$, $C=N^{-1}\log_p\eta$. The preceding result proves $v(\eta-1)\ge\delta=1-c_0-\epsilon_1>1/2$, where $c_0=p/N,\ \epsilon_1=\operatorname{ord}_OH/N$.

For $s=2,3$ and a positive integer $A$, choose
$
 J=4(A+3),\qquad d=sJ,\qquad r=A+pd+s\lfloor\log_p J\rfloor+2 .
$
Define the explicit polynomial with zero constant term
$
 P_s(Y)=(L_J(Y-1)/N)^s-(L_J(-1)/N)^s=\sum_{j=1}^d b_jY^j,
 \qquad L_J(X)=\sum_{k=1}^J(-1)^{k+1}X^k/k .
$
Write $L_0=Mp^{r+1}$ and define rational functions of the base variable $Z$ by taking a residue in a second copy $W$ of $E=E_1$:
$
 \mathcal R_l(T,U)=\operatorname{Res}_{W=O}
           H(T+W)(U+c(T,W))^l \omega(W),
$
$
 F(Z)=\big(-A_{p^{r+1}}(Z)+p^{-1}A_{p^r}(Z)\big)
          \sum_{j=1}^d b_jp^{-pj}
      \mathcal R_{Nj}([L_0]Z,A_{p^{r+1}}([M]Z)).
$
For $S\in\mathscr S$, let $D_S=[p^{-r-1}]S$, using the inverse of $p^{r+1}\bmod M$. Then the actual unit moment is given to precision $A$ by
$
 \boxed{\quad
 I_s=\mu(1_{\mathcal O^\times}(C+\log\langle x\rangle)^s)
 \equiv
 \sum_{S\in\mathscr S}\;\sum_{[L_0]B=S}
  \operatorname{Res}_{Z=B}\big(F(Z)(u_{D_S}+c(D_S,Z))\omega(Z)\big)
 \pmod {p^A} .\quad}                                                       \tag{1}
$
Equivalently take the residue at $S$ of the finite pushforward under $[L_0]$ in the inner sum. The equality of sums of local residues and the pushforward residue follows from the separable characteristic-zero trace formula. The quadratic reading is $M_f''(0)/N^2$; the cubic reading is $M_f'''(0)/N^3+3C M_f''(0)/N^2$. Both statements use the exact zeroth and first vanishing on the original unit projection. Only the support in the *base* of this pushforward is fixed; the indicated preimage still depends on $p,r$.

## Uniform truncation before selecting a division level

For each unit residue class $a\bmod p$ consider the larger disk $v(x-a)\ge 1/2$ in $\mathbf C_p$. Throughout this disk $X=\eta x^N-1$ has valuation at least $1/2$, in the sense of the disk Gauss norm. The logarithm
$N^{-1}\log(1+X)$ equals $C+\log\langle x\rangle$ on the unit class. Replacing it by $N^{-1}L_J(X)$ in its $s$th power costs Gauss valuation at least
$
                        B_J=(J+1)/2-\log_p(J+1).
$
Indeed $j/2-\log_p j$ increases for $j\ge2$ and both series are integral on this disk. The level-one first-moment center $x_a^*$ is in the same disk, so the $j$th Taylor coefficient of the error at that center has valuation at least $B_J-j/2$. The original measure restricted to the addressed unit class has mass of valuation $-1+\epsilon_1$, first centered moment zero and, for $j\ge2$, centered moment of valuation at least $j(1-c_0-\epsilon_1)-1+\epsilon_1$, by R8. Termwise integration gives error of valuation at least $B_J-1\ge A$. Convergence follows from $1-c_0-\epsilon_1>1/2$. This integrated estimate is independent of any later primitive division level.

Write $m=p^n,\ h=1+Mm$, and $Y_m=(iA_h)^N/p^p$. The original distribution then gives
$
 I_s\equiv \lim_{n\to\infty}(-p)^{-n}
             \sum_{P\ {\rm of\ exact\ order}\ m} H(P)P_s(Y_m(P))\pmod {p^A}.
                                                                            \tag{2}
$
For details, at $P_a$ the argument is exactly $\eta z_a^N$, where $z_a$ is the second-kind center of R11. For the *fixed* polynomial $g(x)=P_s(\eta x^N)$, sum its Taylor expansion at $x_a^*$ using R8. Terms of degree at least two tend to zero after summation, by the centered moment estimate, since there are only finitely many degrees for fixed $p,J$. Replacing $g(x_a^*)$ by $g(z_a)$ costs terms of degree at least two of valuation $n-O_{p,J}(1)$ after multiplication by the mass. The linear term, up to a sign and an error of the same order, is $\Omega^{-1}\sum_a J_1(P_a)g'(a)$, by the exact center formula; $J_1$ denotes R8's bounded marked rational function, not the polynomial truncation bound $J$. The integral-fiber trace estimate R10 (3) shows this tends to zero, since $g'$ is bounded and Lipschitz on the unit classes. The constant subtracted in defining $P_s$ has integral zero because $\mu(1_{\mathcal O^\times})=0$; at *each* $n$ its primitive sum is also zero by the exact individual masses. No nonunit labels enter (2).

## First reciprocity and uniform freezing at nonzero tame points

Take $n\to\infty$ through even multiples of $\operatorname{ord}_{M^2}(p)$ with $n>r+1$. Let $\Delta_m=\psi_m/\psi_{m/p}$. Its finite zeros are exactly the primitive points with multiplicity one, and its pole is $O$. The normalized logarithmic derivative is exactly
$
                  m^{-1}d\log\Delta_m=(A_m-p^{-1}A_{m/p})\omega.          \tag{3}
$
Ordinary reciprocity replaces the positive sum in (2) by the negative of the residues of $H P_s(Y_m)m^{-1} d\log\Delta_m$ at $\mathscr S\cup E[h]$. There are no lower-layer residues since the quotient cancels their divisors and the remaining functions are regular at nonzero lower $p$-power torsion.

At a fixed $S\in\mathscr S$, $Y_m(S)=(k_0m u_S)^N/p^p\to0$, where $k_0=-iM$, and (3) is bounded since $mS,(m/p)S$ lie in a fixed finite set avoiding $O$. These residues tend to zero because $H$ has simple poles and $P_s(0)=0$. At $O$ use the invariant parameter $w$. Every fixed Laurent coefficient of $A_h(w)$ tends to zero as $h\to1$. In $A_m(w)-p^{-1}A_{m/p}(w)$ the two terms $1/(mw)$ cancel exactly, the remaining $w^{-1}$-coefficient is $-m+m/p^2$, and all positive coefficients tend to zero by expanding $\zeta(w)=1/w+\sum_{j\ge1}c_jw^j$. Since $p,J$ are fixed, only a bounded jet is required to form this residue even after multiplication by $P_s(Y_m)$. The origin's complete residue tends to zero.

For $0\ne T\in E[h]$, $T,mT,(m/p)T$ reduce away from $O$, and $T$ reduces away from $\mathscr S$ because $pM$ and $h$ are coprime. Every $u_T$ appearing here is integral uniformly in the tame points. In the smooth integral additive extension, lift the prime-to-$p$ torsion point integrally, then subtract the unique additive correction given by its multiple divided by its prime-to-$p$ order. The zeta affine fiber coordinate over $E-\{O\}$ is integral at good primes. This can equally be seen in the addition-slope chart, glued at $O$ by $u-1/t$.

At such a $T$, using the invariant displacement $w$, the principal and regular terms are exactly
$
 A_h(T+w)=\zeta(hw)-h u_T-h\big(\zeta(T+w)-\zeta(T)\big).
$
Every fixed finite jet tends, uniformly in $T$, to that of $-u_T-c(T,w)$, meaning that their *difference* tends to zero. For $b=m,m/p$, the constant term of $A_b(T+w)$ is $u_{bT}-bu_T$, and the $j$th coefficient for $j\ge1$ is
$(b^j\zeta^{(j)}(bT)-b\zeta^{(j)}(T))/j!$. Thus these jets differ uniformly from the constant $u_{bT}$ by quantities tending to zero. Uniformity in all these assertions follows since $\zeta^{(j)},j\ge1$, are rational polynomials in $x,y$ with good integral coefficients on this affine chart, obtained by invariant differentiation of $-x$. The finitely many denominators $j!$, coefficients of $\zeta(w)$, and coefficients of $P_s$ are fixed for $p,J$. The finitely many coefficients of $H(T+w)$ likewise have uniformly bounded denominators, by the good integral model off its fixed poles and the invariant derivation. These bounds apply to products of the finite jets, including their finitely many negative powers. Consequently the replacement in the sum of residues has precision tending to infinity with $n$, regardless of the number of points, by the ultrametric inequality.

Define $T=[L_0]P$, a permutation of $E[h]$. The exact identities
$mT=-[p^{r+1}]P,\ (m/p)T=-[p^r]P$ hold because $[h]P=0$. Also
$
 u_T\equiv A_{p^{r+1}}([M]P)\pmod {p^{r+1}},\quad
 u_{mT}\equiv-A_{p^{r+1}}(P)\pmod {p^{r+1}},\quad
 u_{(m/p)T}\equiv-A_{p^r}(P)\pmod {p^r}.
$
These follow from $u_{[b]P}=bu_P+A_b(P)$ and the same integrality for nonzero tame points. To count precision loss when powering, compute $\mathcal R_l$ in the **integral** parameter $t(W)$: $H(T+W)$ and $\omega(W)/dt(W)$ are integral series and $c(T,W)$ is an integral Laurent series with only a simple pole, uniformly at these $T$. The latter follows directly from the Weierstrass addition-slope formula, whose denominator after clearing $t(W)^{-2}$ has unit constant coefficient. Thus $\mathcal R_l(T,U)$ is an integral polynomial in the integral argument $U$ at every such point. No factorial or coefficient-height loss occurs in this substitution. The only losses are at most $1$ from (3), $pj\le pd$ from $Y_m^j$, and $s\lfloor\log_p J\rfloor$ from $b_j$. The displayed $r$ exceeds these losses plus $A$. Since $N$ is a multiple of four, both $i^{Nj}$ and $(-1)^{Nj}$ equal one. We have proved
$
                  I_s\equiv-\lim_{n}\sum_{0\ne P\in E[h]} F(P)\pmod {p^A},
                                                                            \tag{4}
$
provided the limit on the right exists, as is proved next. In particular the precision bound is uniform before summing the entire increasing tame group.

## Second reciprocity and the fixed base support

As a rational function $\mathcal R_l(T,U)$ can have base poles only where $T=O$ or $T\in\mathscr S$, by its defining finite Laurent coefficient. The only poles of $A_b$ are in $E[b]$ (including $O$). Consequently every pole of $F$ belongs to $E[L_0]$ or to $[L_0]^{-1}\mathscr S$. The order of each such point divides $M^2p^{r+1}$, coprime to $h$. Apply the ordinary residue theorem with $d\log\psi_h$. This yields
$
 \sum_{0\ne P\in E[h]} F(P)
       =-\sum_{B\in\{O\}\cup\mathrm{poles}(F)}
                       \operatorname{Res}_B(F\,d\log\psi_h).
$
The new sum is finite and independent of $n$ in its support and required jet orders for the chosen $p,J,r$. At $O$, $d\log\psi_h=(h\zeta(hw)-h^2\zeta(w))dw$ tends coefficientwise to zero as $h\to1$. For $B\ne O$ in $E[L_0]$, $hB=B$ exactly; the constant term is $(h-h^2)u_B$, and its positive Taylor coefficients tend to zero by the same formula translated to $B$.

At $[L_0]B=S\in\mathscr S$ one has $(h-1)B=[p^{n-r-1}]S=D_S\ne O$, independent of $n$ on our subsequence. Both $B$ and $B+D_S=hB$ are nonzero. The constant term of $d\log\psi_h/\omega$ tends to $u_{B+D_S}-u_B=u_{D_S}+c(D_S,B)$. Its positive coefficients tend to those of $\zeta(B+D_S+w)-\zeta(B+w)$, which equal the positive coefficients of $c(D_S,B+w)$. Thus the complete local jet tends to that of $u_{D_S}+c(D_S,Z)$. This proves existence of the limit in (4) and its value claimed in (1), with two minus signs from the two residue theorems. If a displayed preimage point is regular for $F$ it contributes zero, since $B+D_S$ is nonzero. No lower-level or origin term is discarded.

The second reciprocity evaluates the moving group and removes the entire origin term without assuming nonvanishing. The finite pushforwards can still cancel, including across the $\mathscr S$-weights. Neither nonzero individual slopes nor nonzero residues at particular preimage points establish the required arithmetic nonvanishing for infinitely many primes.


## 逐标记简单极的权与同一个通用核

Retain the notation and choices $p,s,A,J,r,L_0,P_s(Y)=\sum b_jY^j$ of the preceding double reciprocity. In particular its complete second residue sum for $I_s$ is taken over $[L_0]B=S$ with $S\in\mathscr S$, and $D_S=[p^{-r-1}]S\ne O$. Write $r_S=\operatorname{Res}_S(H\omega)$. For a nonzero marked $S$ define the universal kernel
$
 \mathcal K_{p,s,A}(S)=
 -\sum_{[L_0]B=S}\operatorname{Res}_{Z=B}
 \left[
 (u_{D_S}+c(D_S,Z))\left(-A_{p^{r+1}}(Z)+\frac{A_{p^r}(Z)}p\right)
 P_s\!\left(\frac{B_S(Z)^N}{p^p}\right)\omega(Z)
 \right],
$
where
$
 B_S(Z)=A_{p^{r+1}}([M]Z)+c([L_0]Z,S-[L_0]Z).
$
The $I_s$ of that result satisfies
$
                I_s\equiv\sum_{S\in\mathscr S} r_S\,
                             \mathcal K_{p,s,A}(S)\pmod {p^A}.            \tag{1}
$
The kernel uses the fixed annihilator $M$, the universal curve and positive integers $p,s,A$, with no further input from $H$. Use a common $M$ for the two original projections. Equation (1) keeps their complete residue vectors with their actual signs and scalars. The result concerns this marked sum, including any cancellation across its terms.

Here is the local collision computation establishing (1). Fix $B$ above $S$. In a neighborhood of $B$ in characteristic zero let $\tau=w([L_0]Z-S)$; this is a parameter since the multiplication is étale. The function $U=A_{p^{r+1}}([M]Z)$ is regular there because $[L_0]B=S\ne O$. Put $T=[L_0]Z$. In the displacement variable $w=w(W)$ one has
$
 H(T+W)=\frac{r_S}{\tau+w}+h(\tau+w)
$
with $h$ regular. The Laurent expansion of $K=(U+c(T,W))^l$ at $W=O$ has no terms below $w^{-l}$, and all its coefficients are regular in $\tau$ near zero: $T$ stays near nonzero $S$, so the only nearby $W$-pole is $W=O$, and the second pole $W=-T$ stays disjoint. In particular the regular part $h(\tau+w)K$ has $w$-residue regular in $\tau$. Write $K=\sum_{j\ge-l}k_j(\tau)w^j$. Expanding $1/(\tau+w)$ first in $w$, the polar contribution to its product with $K$ is
$
  \operatorname{Res}_{w=0}\frac{K\,dw}{\tau+w}
       =\sum_{a=0}^{l-1}\frac{(-1)^a k_{-a-1}(\tau)}{\tau^{a+1}}.
$
This equals the negative of the value at $w=-\tau$ of the negative-power part of $K$. The rest of $K$ at $w=-\tau$ is regular in $\tau$; this is substitution in the completed local ring and converges formally, term by term in $\tau$. Since $W$ at $w=-\tau$ is exactly $S-T$, we have shown
$
 \mathcal R_l(T,U)+r_S(U+c(T,S-T))^l
                   \ \text{is regular at } Z=B .
$
This is an identity of principal parts. In particular $B_S$ is itself allowed its simple pole at $B$; it is precisely this pole that was retained. At the same point the factors $A_{p^r}(Z),A_{p^{r+1}}(Z)$ are regular since $[L_0]B\ne O$, and $u_{D_S}+c(D_S,Z)$ is regular since $B\ne O$ and $B+D_S=hB\ne O$. Thus multiplying by the other factors and taking the ordinary residue loses nothing. Summing proves (1). One may also write, using any compatible local complex uniformizers,
$
 B_S(Z)=\zeta(S)-p^{r+1}\zeta([M]Z)-\zeta(S-[L_0]Z).
$
The definition using rational multiplication and addition differences avoids any choices of periods in this formula.

For each $j$, the polynomial-moment comparison for the complete original distribution independently recovers the total through
$
 \sum_{j=1}^{sJ} b_j p^{-pj}(1+p^{Nj-1})\,\partial^{Nj} f(O).
$
Indeed the primitive-unit mass identity is $\mu|_{p\mathcal O}=-p^{-1}[-p]_*\mu$, and the additive $Nj$th moment is $\Omega^{-Nj}\partial^{Nj}f(O)$; combine these with $\eta^j=\Omega^{Nj}/p^{pj}$. This comparison concerns the aggregate in (1), and does not identify a particular summand with a nonzero specified character projection. The required infinite-prime nonvanishing remains open.

