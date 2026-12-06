# The cyclotomic action on the original three supersingular moment rows

**Proved intermediate result.** The infinitude target remains open.

Work at a sufficiently large inert $p$ on each original $E_d,\ d=137,219$. Set $\mathcal O=\mathbf Z_{p^2},\ k=\mathbf F_{p^2},\ Q=p^2,\ m=Q-1$. Use the strict Honda coordinate with logarithm $L(y)=\sum_{i\ge0}(-p)^{-i}y^{Q^i}$, invariant differential $dy$ after reduction, and $[\lambda]y=\lambda y$ for $\lambda\in\mu_m$. Put $t=y^m$. The residual tame $\omega$-branch of a local logarithmic differential is $f(t)\,dy$. Write $f_j=[t^j]f$. The action is pullback; the coefficient notation below is for the actual $dy$ frame.

## Exact transfer of the full signed packet

Let $J=-\sum_{b\bmod F}\bar\epsilon_d(b)L_{Q_b}$, $F=4d,\ Q_b=\Omega b/F$, in the full weight-two normalization of the signed Cartier calculation. This is the opposite marking to $J_{d,0}$ in the regularized half-period formula. Let $f_d$ be the original Gaussian conductor generator, $\Omega_d^+=\Omega/\sqrt d$, and $v>1$ the original integral Robert smoother, $v\equiv1\bmod f_d$. Use the complete odd quotient of the smoothed Robert unit with divisor convention $12(v^2[0]-\sum_{S\in E[v]}[S])$, and call its logarithmic differential $\eta$. Identify the two curves' formal discs by the fixed CM scaling and their strict invariant logarithms.

For each $n>1$ with $n\equiv1\bmod m$, the flat coefficient of $z^{n-1}dz$ of $J$ is $-4(F/\Omega)^n L(\bar\psi_d^n,n)$. The corresponding coefficient of $\eta$ is $24(v^2-v^n)(f_d/\Omega_d^+)^n L(\bar\psi_d^n,n)$. Indeed the translate of the positive part of the Robert divisor has poles at the *negative* ray points, the odd quotient doubles the coefficient for this odd $n$, and replacing the sum over all $v$-division translates scales the reciprocal lattice kernel by $v^n$. In the Robert expression each ideal has one generator $\psi_d(\mathfrak b)$ in the ray sum. The full primitive $F$-sum has four Gaussian generators. Both sums run over ideals prime to the same set of old primes and include the Euler factor at the good prime $p$. The two constant coefficients are zero by the original central vanishing. This gives the identity of complete germs
$$
 e_\omega\eta=-6[\beta]^*(v^2-[v]^*)e_\omega J,\qquad
 \beta=f_d\sqrt d/F .                                                       \tag{1}
$$
Here, on the common formal group, $[u]$ acts by multiplying its strict logarithm by $u$. Every $p$-unit rational $d$ has a square root in the unramified quadratic field at an odd $p$, and $\beta\in\mathcal O^\times$. The comparison is thus integral on these two good formal discs. The smoother is an invertible operator on the completed $\omega$-branch: its reduction at the residual closed point is $v^2-v\ne0$ for sufficiently large $p$. Likewise $[\beta]^*$ acts as a unit of the branch Iwasawa algebra (including its tame scalar). Thus the original unsmoothed $e_\omega J$ is the image of the signed maximal-minor input multiplied by an explicitly specified Iwasawa unit. This preserves the full finite-jet constraints, including linear combinations of different $f_j$, in the same Honda coordinate.

## The three moments as one finite module

Put
$$
 F(f)=f_1,\qquad M(f)=f_2+f_{p+1},\qquad
 X(f)=f_{2p+1}+2f_{p+2}+f_3+2f_2,\qquad Z(f)=X(f)-2M(f).
$$
For $J$, the signed Cartier comparison identifies $F=0$, $M=0$, and $X$ with the native plus quadratic digit up to its specified nonzero period, old Frobenius and chirp scalar. For every local input and $\gamma=1+pu\in1+p\mathcal O$, set $A=-\bar u\in k$, where the bar here means reduction modulo $p$, and $k_\gamma=A+A^p=-\operatorname{Tr}_{k/\mathbf F_p}(u\bmod p)$. Then
$$
 F(\gamma f)=F(f),\qquad M(\gamma f)=M(f)-k_\gamma F(f),\qquad
 Z(\gamma f)= Z(f)-2k_\gamma M(f)+k_\gamma^2F(f).                          \tag{2}
$$
In particular the anticyclotomic tangent acts trivially on all three rows. This statement is for the indicated three finite moments.

For the proof, write $[\gamma]y=y(1+A t+B t^{p+1}+\cdots)$. The first coefficient is $A$ since $[pu]y=-\bar u y^Q+O(y^{Q^2})$. The mixed terms in the reduced Honda law have both variable exponents divisible by $p$, since its differential is $dy$ and both partial derivatives of the addition law equal one. Scalar $\mu_m$-equivariance restricts the total degree to $1+jm$, consequently $j\equiv1\bmod p$ for each mixed term. In degree $Q$ the mixed polynomial is the reduction of $((x+y)^Q-x^Q-y^Q)/p$, from the characteristic-zero logarithm. With $y$ in its second argument replaced by $[pu]y$, its term with second exponent $p$ gives
$B=\overline{\binom Qp/p}\,A^p=A^p$ by Lucas. The higher-degree mixed polynomials, after this substitution, cannot contribute to that index. There are no other terms of $[\gamma]y/y$ below $t^{2p+1}$; a possible term in that degree first affects $f$ at $t^{2p+2}$. The invariant differential is fixed modulo $p$.

Put $\Delta_\gamma=\gamma-1$. To the needed precision $t$ changes to $t/(1+A t+B t^{p+1}+\cdots)$, since $m=Q-1$ and $2p+1<Q$. The relevant identities are
$$
\begin{array}{ll}
 (\Delta_\gamma f)_1=0,&(\Delta_\gamma f)_2=-A f_1,\\
 (\Delta_\gamma f)_{p+1}=-A^p f_1,&(\Delta_\gamma f)_3=A^2f_1-2Af_2,\\
 (\Delta_\gamma f)_{p+2}=(A^{p+1}-B)f_1-A^p f_2-A f_{p+1},&
 (\Delta_\gamma f)_{2p+1}=A^{2p}f_1-2A^p f_{p+1}.
\end{array}                                                               \tag{3}
$$
For the last row the coefficient with a single $B$ carries the factor $j\binom pj=0$ in $k$, for every $1\le j\le p$. Terms without $B$ follow from $\binom{K-1}{j-1}$ at index $K$. Substitution of $B=A^p$ into (3) proves (2). The coefficients of the true quadratic response obey, in particular,
$$
 X(\Delta_\gamma\Delta_\nu f)=2k_\gamma k_\nu F(f),\qquad
 F(f)=0\ \Longrightarrow\ X(\Delta_\gamma f)=-2k_\gamma M(f).             \tag{4}
$$

## Original maximal minors and the two mixed critical values

Write $D=\dim_{\mathbf F_p}\mathrm{Sel}_p(E_d/\mathbf Q)$ and $G$ for the number of minimal global columns. The previously established comparison with the usual finite local condition at the supersingular place gives $G=D,D+1$; the coefficients of the elliptic-unit vector are signed maximal minors in the $(G-1)$-st power of the branch maximal ideal, up to one unit. The statement on the $\omega$-branch follows by scalar conjugation. If $G=D$, every local column has zero constant coefficient. Its $f_1$ also vanishes because $C_{\rm abs}^2$ fixes the logarithmic differential of a unit, and fixes the scalar-extended coefficients modulo $p$ on this branch. These are exactly the finite-row properties of mother R1082, blob `39ec050d935f31f8a10d61f3182cdf4aea177ca1`, and the corresponding second-curve R2/R3. Formula (1) transfers them to the two actual signed packets.

For both curves $D\ge2$. In every case $f_2=f_{p+1}=0$ separately: two differences suffice for a general column and one suffices for a column with $f_1=0$, by (3). For $D\ge3$, each of $f_2,f_3,f_{p+1},f_{p+2},f_{2p+1}$ of $J$ separately vanishes in $k$. Indeed three differences annihilate each of these rows by (3); two differences suffice when the input has $f_1=0$. Terms containing $p$ in the maximal ideal already vanish after reduction. For $D=2,\ G=3$, the original $X$ reads only $2k_\gamma k_\nu f_1$ on each degree-two term of the original minor. For $D=2,\ G=2$, it reads only $-2 k_\gamma M(f)$ on each degree-one term of that minor. The factors of the Iwasawa unit in (1) can be absorbed into the actual local columns. Higher terms drop out in each case. This identifies the cyclotomic initial row of the true elliptic-unit class. The implication from a nonzero native digit to vanishing of the original $\Sha[p]$ was already available from signed control.

There is also a consequence for the degree-two mixed kernel in the critical-value formula. Keep $V_{a,n}$, $c_*=(p\Gamma_p)^{-1}$, and $R_0=V_{0,p-1}$ from (7)–(8) of the regularization calculation. The original highest-critical bound gives $v_p(R_0)\ge D$; its two shifts give $v_p(V_{0,p+sm-1})\ge D-s$ for $s=1,2$. The vanishing of the first native moment and the first of these bounds imply $p\mid V_{1,2p-1}$ for $D\ge3$. In the one-Cartier expression for $f_3^{1/p}$, replace the nonresonant part of $h$ by $-c\Gamma^\perp$. The remaining $h_p$ term is multiplied by $f_2$, and the quadratic ambiguity by $\overline{R_0}$, both zero. Expanding the restored $\Gamma=\Gamma^\perp+\Gamma_p y^p$ through $3p-1<Q$ gives
$$
 0=f_3^{1/p}=\overline{c_*^2
  \big(V_{2,3p-1}+2\Gamma_p V_{1,2p-1}+\Gamma_p^2R_0\big)} .
$$
The last term has positive valuation for $D\ge3$. Therefore the degree-two marked value and the upper degree-one marked value satisfy
$$
  V_{2,3p-1}\equiv-\frac{2}{c_*}\frac{V_{1,2p-1}}p,\qquad
  V_{1,m+2p-1}\equiv-\frac{V_{1,2p-1}}p\pmod p.                         \tag{5}
$$
For the second congruence use $f_{p+2}=0$ in the high one-Cartier degree $m+2p-1$. The $h_p$ ambiguity now multiplies $f_{p+1}=0$ and the $h_{p+m}$ ambiguity multiplies $R_0\bmod p=0$. In the chosen canonical lift the reduced expression divided by $c_*$ is $V_{1,m+2p-1}-(m+2p)V_{1,2p-1}/p+\Gamma_p(F_{m+p-1}^{\rm Honda})$. Here $F_{m+p-1}^{\rm Honda}=V_{0,m+p-1}-(m+p)R_0/p$ has valuation at least two under these hypotheses. Since $m\equiv-1\bmod p$, this proves (5). All quantities reduced in (5) are integral. The right-hand side is an actual critical-value carry. Its distribution across the inert primes, even on the original fixed markings, remains undetermined.


## Registered dependencies

The [mother true finite-local-row theorem](../../../rank2-sha-infinitely-many-p/results/R1082-the-true-finite-local-row-forces-both-low-coefficients-of-the-original-mixed-critical-series-to-vanish.md) supplies the actual individual columns, and the [second-curve usual comparison](../../Astra-ShaPair-4ec5e805-20261203/results/R3-e219-weight-p-highest-critical-value-bounds-usual-selmer.md) preserves the old local conditions at 2, 3 and 73. The original signed coefficients and their old coordinates are in [the common-pairing calculation](R102-supplement-the-common-pairing-and-two-independent-signed-coordinate-rows.md); its simplified gauge is distinct from the Honda gauge used here. The carry normalizations are from [the common half-period calculation](R102-supplement-the-common-half-period-germ-and-five-critical-values.md), and the three higher pure bounds used above are proved in [the higher-critical-value supplement](R102-supplement-higher-pure-critical-values-and-the-remaining-mixed-carry.md). These consequences restrict the actual two old inputs, beyond the formal-space minor of the common-pairing calculation. The infinitude target remains open.
