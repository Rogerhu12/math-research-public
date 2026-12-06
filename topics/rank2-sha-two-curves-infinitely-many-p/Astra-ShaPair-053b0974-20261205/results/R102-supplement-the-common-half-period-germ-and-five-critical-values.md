# A common half-period germ for the two supersingular angular rows

**Proved intermediate result.** The infinitude target remains open.

Keep the notation of the six-position Cartier calculation. Write $Q=p^2,\ m=Q-1,\ c=c_p\in\mathbf F_p^\times,\ T_0=(0,0)$, and take the strict Honda parameter $y$ with logarithm $L(y)=\sum(-p)^{-i}y^{Q^i}$. All algebraic lifts below use the fixed data of the two original rows at $p$. Let
$$
 g(z)=\zeta_\Lambda(z-T_0)-\zeta_\Lambda(-T_0),\qquad
 \Gamma(y)=g(L(y)),\qquad
 \Gamma^\perp=\sum_{n\not\equiv p\bmod m}\Gamma_n y^n .
$$
Moving a representative of the fixed half-period by a period changes neither $g$ nor its Taylor series. In characteristic zero $g'(z)=-x(z-T_0)=1/x(z)$. The pole-free germ at the origin is quasi-periodic. We prove that the rows depend on the same integral $\Gamma^\perp$, with no undetermined choice of a local $p$-th root.

## 1. The whole nonresonant part

Recall $h^p=y-A_p$ from the one-pole primitive. At the source of characteristic zero take $\widetilde A=B(x)/(2Y_E^p)$ with $B'=(x^3-x)^{(p-1)/2}, B(1)=0$; no integration denominator is divisible by $p$. There is the exact identity
$(\omega-d\widetilde A)/p=\widetilde A\,d\log Y_E$.
Since $L'=1-py^{Q-1}\bmod p^2$, reduction of $(dy-d\widetilde A)/p$ gives $y^{Q-1}dy+A_p d\log Y_E$. On the other hand, for any lift $\widetilde h$, $y-\widetilde A=\widetilde h^p+pZ$ with $Z$ integral. Absolute Cartier of that differential divided by $p$ gives $dh$. The image $C(A_p\,d\log Y_E)$ has only a possible double pole at $T_0$, has character $-i$, and its leading coefficient is $c$. Subtract $c\,x(P-T_0)\omega$; the residual simple pole and holomorphic terms are disallowed by this character. Thus
$$
 dh=(y^{p-1}+c\,x(P-T_0))dy.                                              \tag{1}
$$

More precisely, $\Gamma^\perp$ is integral at $p$, and for all nonresonant $n$
$$
                       [y^n]h=-c\,\mathrm{red}_p(\Gamma_n).                 \tag{2}
$$
Here $\Gamma_p$ has a simple $p$-denominator: compare the $y^{p-1}$ coefficient of (1), which is zero on the left. To prove (2), pick Gaussian $\alpha\equiv1\bmod4$ prime to $p$ and the elliptic function $k_\alpha(z)=g(\alpha z)-\bar\alpha g(z)$. Its differential multiple $\alpha k_\alpha\omega$ is the logarithmic derivative of a rational function with divisor $[\alpha]^*[T_0]-N\alpha[T_0]$. Indeed this divisor is principal since $N\alpha$ is odd and $[\bar\alpha]T_0=[N\alpha]T_0$. The two differentials have identical residues and are $i$-invariant, which rules out a holomorphic discrepancy. Over the good smooth model all horizontal components of the divisor are prime-to-$p$ torsion away from $O$. After scaling by a constant to clear its vertical valuation the rational function is an integral unit at $O$. Hence $k_\alpha(L(y))$ is an integral formal series. No bound depending on the archimedean size of $\alpha$ is needed.

At all prime-to-$p$ torsion points where the expressions are regular, (9) of the six-position calculation gives
$A_p([\alpha]P)-\alpha A_p(P)=c\,k_\alpha(P)^p$: the anti-holomorphic part of the completed zeta cancels since its coefficient changes by $\bar\alpha$, and $U(T_0)=0$. The equality therefore holds in the function field. In the special formal group,
$$
 h([\alpha]y)-\bar\alpha h(y)=([\alpha]y-\alpha y)^{1/p}-c\,\overline{k_\alpha(L(y))}.
$$
Choose a sequence of such Gaussian integers tending $p$-adically to any $\lambda\in\mu_m$, by the Chinese remainder theorem. In each fixed finite jet their endomorphisms tend coefficientwise in characteristic zero to $[\lambda]y=\lambda y$ by the Honda logarithm; the displayed $p$-th root is eventually zero to any prescribed order, using a sufficiently long input jet. Moreover $k_\alpha(L)=\Gamma([\alpha]y)-\bar\alpha\Gamma(y)$ tends coefficientwise to $\Gamma(\lambda y)-\lambda^p\Gamma(y)$. This limit of integral series has integral coefficients, regardless of other coefficients of $\Gamma$. Choose $\lambda$ with $\lambda^n\ne\lambda^p$ to obtain (2). It concerns every nonresonant exponent. It does not assert the integrality of the full original zeta pullback.

## 2. The native linear moment, the common constants, and the second moment

For the same tame-linearized coordinates, let $\kappa,\kappa'$ be the leading coefficients of the level-two and level-one Weil diagonals. They agree with the leading coefficients in the original multiplicative variable. Arithmetic residue Frobenius conjugates $i$ to $-i$, so $\kappa^p=-\kappa$. As $q_2^p=q_1([p]T)$ and $[p]y=-y^Q$ over $\mathbf F_p$, $\kappa'=\kappa^p$. The tangent of $q_2$ paired with $2iS$ for an infinitesimal $S\in E[p]$ is the tangent of $e_p([p]T,2iS)$. Thus the $y^{p^3}$ coefficient $\kappa_1$ of $d\log q_2/dy$ is $-\kappa'=\kappa$. In the differential equation for $M(v)$, this gives $A=\kappa_1/\kappa=1$. If $du/d\log(1+W)=1+g_1 u^{p-1}+\cdots$, Cartier invariance of $d\log(1+W)$ gives $-g_1=1$. The $v^{2p-1}$ equation gives $C=A g_1\kappa^{p-1}=1$.

The original first angular moment is zero modulo $p$, by the same signed-symbol convention and original order at least two. Its weight $S_1=\sum(c_0-J_1(B))(1+W)^B$, $c_0=J_1(-1/2)$, starts in degree $(p-1)^2$ with nonzero coefficient: the first two base-$p$ binomial indices are $a_1=p-2,a_0=1$, by the elementary moment summation used for $S_2$. Its tame support then gives $F_{d,p+1}+F_{d,2}=0$, since $F_{d,1}=0$. The quadratic row divided by the common nonzero leading scalar of (5) is
$$
              X_d=F_{d,2p+1}+2F_{d,p+2}+F_{d,3}+2F_{d,2}.                \tag{3}
$$
The two coefficients omitted from the six-position equation have canceled by the native zeroth and first moments.

Use one absolute Cartier inverse as in (11) and write $L_b=L_{Q_b},\ U_b=U(-Q_b-T_0)$. In characteristic $p$, replacing $h$ by $h+t y^p$ in that exact one-Cartier formula adds $2t^pF_{d,2}$ to $F_{d,3}$, adds $t^pF_{d,p+1}$ to $F_{d,p+2}$, and preserves the other entries of (3). The potential quadratic contribution uses $[y^{p-1}]J_{d,0}=J_d(0)^p=0$. The first-moment identity kills the combined change. Through the highest order at which $h$ occurs, $Q+2p-2$, the only further exponent congruent to $p\bmod m$ is $Q+p-1$; it occurs solely with $[y^{p-1}]J_{d,0}=0$. This proves one may replace $h$ by $-c\,\mathrm{red}_p\Gamma^\perp$ in the full row, without changing the Honda normalization.

Put $R=Q-p-1,\ n=2Q+p-3$. With the old Frobenius phase from the six-position calculation understood outside $X_d$, the resulting common formula is
$$
 X_d^{1/p}=[y^n]\sum_b-\varepsilon_d(b)
 \left\{(1+c y^R(U_b-\mathrm{red}_p\Gamma^\perp))^2
             +2c y^{2R+p}(U_b-\mathrm{red}_p\Gamma^\perp)\right\}
 \frac{L_b(L(y))L'(y)}{dy}.                                                \tag{4}
$$
Here the last notation means the coefficient function of the pullback differential. The four contributing coefficient indices are $n,\ n-R=Q+2p-2,\ n-2R=3p-1,\ n-2R-p=2p-1$. Each characteristic-zero $J_{d,a}$ in this expression is a fixed old meromorphic differential. The unmarked function $g$ is the same for both rows; the projection deleting its resonant character is taken on the actual supersingular Honda disc.

## 3. What is required to retain the unreduced coefficient with a pole

Fix any integral lift $\widetilde c$ of $c$ and the fixed old characteristic-zero differentials $F=J_{d,0},\,E=J_{d,1},\,D=J_{d,2}$, pulled back by $L$, with coefficient functions in the $dy$ frame. Through the needed order, $\Gamma_{Q+p-1}$ is integral since $\Gamma'$ is integral and $Q+p-1$ is prime to $p$. It may be restored to $\Gamma^\perp$ without changing (4). Write the resulting integral truncated series as $G$ and let $t=\Gamma_p$. The full quadratic functional on a series $Z$ in characteristic zero is
$$
 {\cal A}(Z)=F_n+2\widetilde c[E-ZF]_{Q+2p-2}
 +\widetilde c^2[D-2ZE+Z^2F]_{3p-1}
 +2\widetilde c[E-ZF]_{2p-1}.
$$
With $R_0=F_{p-1}$ and
$R_1=F_{Q+p-2}+\widetilde c[E-GF]_{2p-1}$, direct expansion gives
$$
 {\cal A}(G+t y^p)-{\cal A}(G)
   =-2\widetilde c\,t\,(R_1+R_0)
                         +\widetilde c^2 t^2 R_0.                          \tag{5}
$$
The reductions of $R_0,R_1$ vanish by the native constant and linear moments. Since $v_p(t)=-1$, termwise disappearance on the right at the precision of (4) would follow from $v_p(R_1)\ge2,\ v_p(R_0)\ge3$. Equation (5) retains their actual corrections if only weaker divisibilities are known. In particular a first-order congruence by itself does not justify replacing $G$ by the unreduced $\Gamma$.

The fixed characteristic-zero terms $\sum-\varepsilon_d(b)(U_b-g(z))^aL_b$ are quasi-elliptic for $a=1,2$. Translating a lattice period adds the nonzero zeta quasi-period to $g$ and gives the triangular binomial transformation of these three expressions. The $a=0$ differential has nonzero simple-pole residues, so this transformation is nontrivial. The table (4) preserves the common underlying germ and its integral projection. It establishes no nonvanishing of $X_d$.


### The corrected characteristic-zero formula

The term $R_0$ has an independently identifiable normalization:
$$
 R_0=[z^{p-1}]J_{d,0}/dz
       =-4(F_d/\Omega)^p L(p,\bar\psi_d^p).
$$
Indeed $p-1<Q$, $\bar\varepsilon_d^p=\varepsilon_d$, and the relevant Gaussian lattice series converges absolutely. Writing $c_p(E_d)=L(p,\bar\psi_d^p)/(\Omega_d^+)^p$ in the normalization of the supersingular highest-critical-value bound gives the ratio $-4(F_d\Omega_d^+/\Omega)^p$, a $p$-unit at all sufficiently large good primes. For 137 the full residual bound is in `topics/rank2-sha-infinitely-many-p/results/R1082-one-highest-critical-value-bounds-the-whole-residual-selmer-group-at-a-supersingular-gaussian-prime.md` (blob `556fe01d101c026122302fd7ddd0dbd65b170154`). For 219 see `topics/rank2-sha-two-curves-infinitely-many-p/Astra-ShaPair-4ec5e805-20261203/results/R3-e219-weight-p-highest-critical-value-bounds-usual-selmer.md` (blob `2e681fb11db8ff678cf0ba636cc84c34c3839ba8`). The two rational rank-two curves have residual Selmer dimension at least three whenever their usual $p$-primary Tate–Shafarevich group is infinite. Thus $v_p(R_0)\ge3$ suffices throughout that case. Independently of whether the bound is invoked, assume $v_p(R_0)\ge2$ for the following integral assertion.

Set $R_1^{\mathrm{raw}}=F_{Q+p-2}+\widetilde c[E-\Gamma F]_{2p-1}$. Then $R_1^{\mathrm{raw}}=R_1-\widetilde c t R_0\in p\mathcal O$. Formula (5) gives an exact characteristic-zero correction, using the displayed finite truncations:
$$
 {\cal A}(G)={\cal A}(\Gamma)
      +2\widetilde c t(R_1^{\mathrm{raw}}+R_0)+\widetilde c^2t^2R_0.
$$
In particular ${\cal A}(\Gamma)$ is integral as a complete scalar. The $y^{p-1}$ term of (1) gives $p\widetilde c\,t\equiv1\bmod p$. This proves
$$
 X_d^{1/p} \equiv {\cal A}(\Gamma)+2\,R_1^{\mathrm{raw}}/p+R_0/p^2
                         \pmod p .                                         \tag{6}
$$
No coefficientwise integral assertion on $\Gamma$ is used. Under $v_p(R_0)\ge3$ the last term vanishes and the remaining correction itself has a two-term fixed characteristic-zero representation. With ${\cal M}_{d,1}=J_{d,1}-gJ_{d,0}$ in the flat parameter, it is
$$
 \frac{R_1^{\mathrm{raw}}}{p}
 \equiv \frac{[z^{Q+p-2}]J_{d,0}/dz
                    +\widetilde c[z^{2p-1}]{\cal M}_{d,1}/dz}{p}\pmod p .
$$
This follows from $L=y-y^Q/p+O(y^{Q^2})$; the additional term in $F_{Q+p-2}$ is $-((p-1)/p+p)R_0$. The degree-$Q+p-2$ term uses the Gaussian Hecke character of exponent $Q+p-1$, at its highest critical index $Q+p-1$. Its modular eigenform has weight $Q+p$.


## 4. The five critical values in the actual row

Let $\mathscr A=\operatorname{area}(\mathbf C/\Lambda)/\pi$, so $U(z)=\zeta(z)-\bar z/\mathscr A$, and for $0\le a\le2$ set
$$
 {\cal M}_{d,a}(z)=-\sum_{b}\varepsilon_d(b)\,(U_b-g(z))^a L_{Q_b}(z),
 \qquad V_{a,n}=[z^n]\,{\cal M}_{d,a}/dz .
$$
All sums use the full old primitive residues modulo $F_d\mathbf Z[i]$. For $n>a$, $n+a\equiv2\bmod4$, one has the exact characteristic-zero evaluation
$$
 V_{a,n}=4(-1)^{a+1}\mathscr A^{-a}(F_d/\Omega)^{\,n+1-a}
          L(n+1,\bar\psi_d^{\,n+a+1}).                                      \tag{7}
$$
Here the character exponent is $n+a+1$; the corresponding theta series has modular weight $n+a+2$.

To verify all polar terms, note that $\sum_b\varepsilon_d(b)U_b^j=0$ for $j=0,1,2$ by the action of $i$. Thus the individual old logarithmic poles at the origin and its period translates cancel in the sum, also for the two marked powers. At $T_0$, the coefficient function of $J_{d,0}$ has order at least two and that of $J_{d,1}$ at least one: their $i$-characters as differentials are $-i,-1$, respectively, and $[i]T_0=T_0$. This cancels both orders of the possible poles of $g^a$. Those bounds persist at every lattice translate, using the lower marked powers as well. At $w=-Q_b+\lambda,\ \lambda\in\Lambda$, only the indicated $L_{Q_b}$ contributes and has residue one. Quasi-periodicity gives precisely $g(w)=U_b+\bar w/\mathscr A$; the residue of ${\cal M}_{d,a}$ is $(-1)^{a+1}\varepsilon_d(b)(\bar w/\mathscr A)^a$. Use expanding translated square contours whose four sides keep a fixed positive distance from this finite family of lattice cosets. The elliptic coefficient functions are uniformly bounded on those sides, and $g=O(1+|z|)$. The contour integral of ${\cal M}_{d,a}/z^{n+1}$ tends to zero for $n>a$. The residue series converges absolutely since the indicated character forces $n+1-a>2$. Substitute $w=-\Omega v/F_d$; Gaussian unit invariance gives four representatives per ideal, and $\bar\varepsilon_d^{\,n+a+1}=\varepsilon_d$ in the indicated congruence. This proves (7), with the original conductor and complex period at every step.

The canonical choice $c_*=(p\Gamma_p)^{-1}=([z^{p-1}]\,1/x(z))^{-1}\in\mathbf Q$ lifts $c$ by (1). Equation (5) becomes the exact identity
$$
 {\cal A}(G)={\cal A}(\Gamma)+2(R_1^{\rm raw}+R_0)/p+R_0/p^2 .
$$
For any flat coefficient function $V$, the contribution from its coefficient of degree $N-jm$ to $[y^N]V(L)L'$, for the degrees used here, is
$$
 (-p)^{-j}\frac{N+1}{N+1-jm}\binom{N+1-jm}{j},
 \qquad 0\le j\le\lfloor N/m\rfloor\le2.
$$
This follows by differentiating $L^{N+1-jm}/(N+1-jm)$, since $N<Q^2$.
Substitution into the preceding exact identity gives
$$
\begin{split}
 {\cal A}(G)={}&V_{0,2m+p-1}+2c_* V_{1,m+2p-1}+c_*^2V_{2,3p-1}\\
 &-\frac{2m+p-2}{p}V_{0,m+p-1}
 -\frac{2c_*(m+p-1)}p V_{1,2p-1}
 +\frac{(2m+p)(p-1)/2-2m+1}{p^2}V_{0,p-1}.                             \tag{8}
\end{split}
$$
Take $X_d^{1/p}$ by reducing this *whole integral scalar*. If $v_p(R_0)\ge3$ the last summand vanishes modulo $p$, leaving exactly five values in (7); the two displayed divisions by $p$ retain their complete characteristic-zero input. Even when a row of (7) is nonzero over the reals, its valuation or its cancellation with other rows at the prime $p$ needs separate proof.

The Gaussian mixed-critical antecedent, `topics/rank2-sha-infinitely-many-p/results/R1082-three-mixed-gaussian-critical-values-of-linear-weight-read-the-first-digit-at-weight-p-squared.md` (blob `97f4b943ce29f9d81e288af5cc3003c336de25bf`), contains the same mixed type at $(2p+1,2p)$ for a 137 Robert translate. The calculation above identifies both complete rows with their $4d$ labels and $T_0$-shift, their common Honda correction and the third-order marked product. It gives no horizontal estimate for the remaining valuations.


## Current normalization dependencies

The fixed old forms and one-pole primitive are those of [the six-position calculation](R102-supplement-six-old-hasse-coefficients-and-three-fixed-old-differentials.md); the two signed tests and the distinction between the common normalized coordinate and the Honda coordinate are recorded in [the common-pairing calculation](R102-supplement-the-common-pairing-and-two-independent-signed-coordinate-rows.md). All coefficient identities in this file use the Honda coordinate explicitly stated at the start. The relative-period unit and the native first moment are those of [the complete original CM calibration](R102-supplement-the-original-supersingular-coefficient-as-a-four-digit-cm-torsion-sum.md).
