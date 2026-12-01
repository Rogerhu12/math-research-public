# Waldspurger squareclasses exclude cancellation of the two central resonances at half the inert primes

**已证明。** 对每个充分大的 $p\equiv7\bmod12$，令 $M=p+1$。固定原曲线 $E_d:y^2=x^3-d^2x$, $d=137$，及原 Robert 除子、完整平滑和标记。原有限特征行满足
$$ v_p(H)=2\quad\Longleftrightarrow\quad
 v_p(\kappa_M^{(d)})=1\ \text{or}\ v_p(\kappa_{2M}^{(d)})=0.       \tag{1} $$
右边任一条件都给 $\Sha(E_d/\mathbf Q)[p^\infty]=0$。若两项皆未达到最低估价，其估价分别至少为 $3,2$。最低估价的频度仍未证明。

### The same deformation on the base curve

Write $\kappa_n^{(d)}$ for the [two-resonance central coefficient](R1082-the-first-two-resonances-of-the-actual-isogeny-row-are-two-central-cm-jets-of-linear-weight.md), with conductor generator $f_d$ and primitive positive real period $\Omega_d$ of $dx/(2y)$. Define $\kappa_n^{(1)}$ on $E_1$ by the same chart and the character of conductor $f_1$, using its weighted sum of the marked weight-one Eisenstein sections. This section is integral at the marked section away from finitely many primes: one may apply the same smoothing division functions with auxiliary integer congruent to $1$ at both primitive conductors, and divide by its fixed nonzero smoothing multiplicity as in the construction of the twisted section. Use $f_d=d f_1$, with corresponding transported or conjugate marking conventions. The value $a_0=F_1(0)$ is a unit outside a fixed finite set, being a nonzero fixed multiple of $f_1L(E_1,1)/\Omega_1$ by the central coefficient formula and Tunnell's odd-index formula at $1$.

Write $D_1=(2h+1){2h\choose h+1}(-1)^{h-1}\bmod p$ for $p=4h+3$, and let $D_d$ denote the same quantity with $-1$ replaced by $-d^2$. Both are in $\mathbf F_p^\times$. We show for every sufficiently large inert $p$ that
$$ p\kappa_M^{(1)}\equiv -a_0D_1^2,\qquad
       p^2\kappa_{2M}^{(1)}\equiv a_0D_1^4 \pmod p.                \tag{2} $$
In particular both complex untwisted central values at these weights are nonzero.

Use the eigen-coordinate $X$ and frame $q$ of the two-resonance construction at $A=-1$. The series $B=1/q$ and $tU=BX$ are the two normalized periods of $y^2=x^3+Ax+t$: the formulas $Z=(\tau-i)/(\tau+i)$, $X=Z/Z'(0)$, $q=(1-Z)\Omega_1/k(t)$ express both as linear combinations of the two actual periods. The symmetry $(x,y,t)\mapsto(-x,iy,-t)$ makes these respectively the even and odd combinations (at $i$ the period eigenspaces for the two combinations have opposite $[i]$ eigenvalues); $B(0)=U(0)=1$. Put $\Delta_0=4A^3+27t^2$. Differentiating $\omega=dx/(2y),\eta=x\omega$ and reducing exact differentials $d(P(x)/y)$ gives
$$
 \partial_t\omega\equiv \frac{-(9/2)t\,\omega-3A\,\eta}{\Delta_0},\qquad
 \partial_t\eta\equiv \frac{-A^2\,\omega+(9/2)t\,\eta}{\Delta_0}.
$$
Eliminating $\eta$ gives $\Delta_0 y''+54t y'+(15/4)y=0$. Thus
$$ B={}_2F_1(1/12,5/12;1/2;z),\qquad
 U={}_2F_1(7/12,11/12;3/2;z),\quad z=-27t^2/(4A^3).             \tag{3} $$

With $u^M=p$ retain through degree $2M$ after $t=uy$. Modulo the maximal ideal,
$$ B(uy)\equiv 1+b y^M,\qquad U(uy)\equiv1,\qquad
 b=\operatorname{red}\bigl(p[t^M]B\bigr).                         \tag{4} $$
Indeed for $p\equiv7,11\bmod12$ the first $p$-multiples among $12j+1,12j+5$, $j\ge0$, have $j>(p-1)/2$ for sufficiently large $p$ (the multiples are $7p,11p$ in some order). Among $12j+7,12j+11$ the first indices are $<(p-3)/2$ (multiples $p,5p$). The denominator $(1/2)_m$ first has a $p$ at $m=M/2$, $(3/2)_m$ at $m=(p-1)/2$, and $m!$ at $m=p$. Through $m=p+1$ neither rising factorial denominator contains two $p$-multiples. The $U$ coefficients are integral throughout. The $B$ coefficients before $t^M$ are integral, the coefficients at degrees $M$ through $2M$ have valuation at least $-1$, and at $2M$ both numerator progressions contribute a $p$, giving integrality.

To determine $b$ apply the first-isogeny row for $E_1$. The frame constants $\lambda_C/s_C\equiv-1$, $t_C/s_C\equiv D_1^{-1}=t_*$ follow by the same Frobenius, dual Frobenius and Hasse derivative calculation as for $E_d$. Initially $t_C=O(s_C)$ by reduction and the field of the line, whose ramification degree is $M$. The Hasse derivative then gives equality of valuations. The row $\mathcal S$ and Hecke branch $T$ satisfy (1)–(2) of the two-resonance result for every integral power series, including at this model. Let $V$ truncate the normalized eigenframe $q$ through degree $M-1$, integral by (3). Write $(T-\eta_0)V=w t^M+O(t^{M+1})$ with integral tail. Evaluate with the row: dividing by $Msp$ gives $\bar w t_*^M=\operatorname{red}((\rho-\eta_0)/p)$ by the leading-monomial formula. By $Tq=\eta_0q$ we have $[t^M]q=-w/(\eta_M-\eta_0)$. Since $\rho/\eta_0=h^{-1}$, $\eta_M/\eta_0=h^M$, $v_p(h-1)=1$, the ratio $(\rho-\eta_0)/(\eta_M-\eta_0)$ reduces to $-1/M=-1$. Inverting $q$ therefore gives $b t_*^M=-1$, namely $b=-D_1^2$.

By definition,
$$
 \sum_j (u^j\kappa_j^{(1)})\bigl(X(uy)/u\bigr)^j=F_1(uy)B(uy).
$$
Through degree $2M$ the rescaled coordinate $X(uy)/u=yU(uy)/B(uy)$ is integral and admits an integral formal inverse. Its reduction is $W=y/(1+b y^M)$; the right side reduces to $a_0(1+b y^M)$. Reversion gives $y^M=W^M+M b W^{2M}+\cdots$. Comparing degrees $M,2M$ proves (2), using $M\equiv1\bmod p$.

### Rational squareclasses at the two weights

For $n=M,2M$ let $\phi_n$ be the rational CM newform induced from $\psi_1^{2n+1}$, of weight $2n+2$, level $32$ and trivial nebentypus. The primary character is fourth-root valued on the dyadic units and its unitary value on $1+i$ is an eighth root of unity (the ideal is principal and its archimedean phase has order eight). Since $8\mid 2n$, its unitary local automorphic induction at $2$ agrees with that of $\phi_0$, including on the uniformizer. The finite conductor is therefore unchanged, and all odd finite places are unramified. The Hecke eigenvalues are rational by conjugating the ideals. Induction gives the selftwist $\phi_n\otimes\chi_{-4}=\phi_n$.

Apply the rational square-ratio theorem of Vignéras in the precise form stated by [Waldspurger, *Correspondances de Shimura*, ICM Warszawa 1983, §6.3, Theorem 6, printed p.531](https://www.imj-prg.fr/wp-content/uploads/2020/prix/waldspurger1983.pdf). It applies to a cuspidal $\mathrm{PGL}_2/\mathbf Q$ representation of even holomorphic weight $k$: two quadratic characters agreeing at infinity and at every ramified finite place have central values whose discriminant-normalized ratio is a square in the Hecke field, provided the denominator value is nonzero.

Here the weight is $k=2n+2$, the Hecke field is $\mathbf Q$, and the ramified set is $\{2,\infty\}$. Take the two nontrivial quadratic characters $\chi_{-4d}$ and $\chi_{-4}$, of fundamental discriminants $-4d$ and $-4$. Their quotient is $\chi_d$, trivial at $2$ because $d=137\equiv1\bmod8$, and trivial at infinity because $d>0$. Their central values are respectively those of $\phi_n\otimes\chi_d$ and $\phi_n$, by the CM selftwist. The latter is nonzero by (2). The theorem therefore gives
$$ R_n^2=d^{n+1/2}
       \frac{L(\phi_n\otimes\chi_d,n+1)}{L(\phi_n,n+1)},
       \qquad R_n\in\mathbf Q.                                    \tag{5} $$
The common phase from the two negative discriminants cancels; their ratio is the positive number $d$. This includes zero numerator. Thus the squareclass statement needs neither an assumed nonzero first coefficient at level $128$ nor an extension of the odd-level dictionary in Baruch–Mao §9.2. The general square-ratio result is also proved in [Waldspurger, *Sur les valeurs de certaines fonctions L automorphes en leur centre de symétrie*, Compositio 54 (1985), corollary to Theorem 4 and Theorem 6](https://www.numdam.org/item/CM_1985__54_2_173_0.pdf).

The primitive periods satisfy $\Omega_d=\Omega_1/\sqrt d$ by the model isomorphism, so the preceding derivative formula gives $Z'_d(0)/Z'_1(0)=d^{-3}$. The ratio of the two conductor factors $f^{n+1}/\bar f^n$ is $d$. Together with $\psi_d^{\,2n+1}=\psi_1^{\,2n+1}(\chi_d\circ N)$ this gives
$$ \kappa_n^{(d)}=C d\,(d^{-2n}R_n)^2 \kappa_n^{(1)}.            \tag{6} $$
The single nonzero scalar $C$ allows for the fixed relative choices of smoothing and transported phases. In the original marking the normalized primary series uses exactly the fixed smoothing multiplier at both weights. For a transported mark a CM ray-class homothety permutes the primary residues and multiplies their weighted sum by the fixed finite character; conjugation may be taken throughout. Changes of conductor unit or conjugation at the square lattice have the same phase at both weights, since $2n+1\equiv1\bmod8$. Thus only finitely many $C$ arise, all units outside a fixed finite set.

### Reduction of the genuine row

The bounds $\kappa_M^{(d)}\in p\mathcal O$, $\kappa_{2M}^{(d)}\in\mathcal O$ and (2), (6) give $r_j=d^{-2j}R_j/p\in\mathbf Z_p$ for $j=M,2M$. Substitute in the genuine row digit of the two-resonance formula:
$$
 D_d^4\,\operatorname{red}(H/p^2)
  =\operatorname{red}(C d a_0)\,D_1^2\left(
       (D_1\bar r_{2M})^2-3(D_d\bar r_M)^2\right).               \tag{7}
$$
The common coefficient is a unit. Both entries of the quadratic form lie in $\mathbf F_p$ by rationality of $R_j$. For $p\equiv7\bmod12$, quadratic reciprocity gives $(3/p)=-1$, so (7) vanishes precisely when both $\bar r_M$ and $\bar r_{2M}$ vanish. Equations (2), (6) give the alternatives $v_p(\kappa_M^{(d)})=1$ or $\ge3$ and $v_p(\kappa_{2M}^{(d)})=0$ or $\ge2$. This proves (1). The progression has relative natural density $1/2$ among inert primes. A simultaneous estimate proving that these two roots are not both divisible by $p^2$ at infinitely many primes is still required.