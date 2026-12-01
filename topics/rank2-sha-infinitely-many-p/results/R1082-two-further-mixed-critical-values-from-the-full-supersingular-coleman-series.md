# Two further mixed critical values from the full supersingular Coleman series

**已证明。** 对原 $E:y^2=x^3-137^2x$ 的充分大惰素数，若通常剩余 Selmer 维数至少四，则同一固定 $K$ 的第 $p$ 与第 $2p-1$ 项都在 $p$ 处整除。全部原标记还给第二个固定亚纯函数 $K_2$，其第 $2p$ 项与 $K$ 的第 $p$ 项满足下列带明确一次分母的合同。两个新结论来自原两变量整行列式在专门化以前对整个 Coleman 微分的约束。

Use the original $E=E_{137}$, the good differential $dz=dx/(2y)$, $t=-x/y$, the complete smoothed Robert function $g$ and its divisor $\sum n_T[T]$. Fix the original conductor generator $f$, real Gaussian period $\Omega$, and smoothing integer $n_0$ of [the first mixed critical comparison](R1082-one-mixed-critical-hecke-value-and-its-exact-supersingular-polar-term.md). Write $e_T=E_1^*(T)$ and
$$
 s_T(z)=\zeta(z-T)-\zeta(z)+\zeta(T),\qquad
 b_j(z)=\sum_T n_Te_T^j s_T(z)\quad (j=0,1,2).
$$
These are elliptic functions defined in the fixed algebraic period frame. In particular $b_0(z)\,dz=\eta=d\log g$, and $b_1$ is the first rational term in the published $K$. The functions $b_j$ are regular at the origin since $\sum n_T=\sum n_Te_T=\sum n_Te_T^2=0$. Here the middle sum uses the entire original central vanishing. The constants vanish since $s_T=-1/z+O(z)$, and $b_0=O(z^2)$ is even. Put
$$
 K=b_1-\zeta b_0,\qquad K_2=b_2-2\zeta b_1+\zeta^2 b_0,\qquad
 B_p=[z^p]\zeta(z).
$$
For sufficiently large $p\equiv3\bmod4$ we will prove
$$
 \begin{split}
 d_p\ge4\quad\Longrightarrow\quad&
 [z^{2p-1}]K\equiv0\pmod p,\\
 & [z^{2p}]K_2+2B_p[z^p]K\equiv0\pmod p ,
 \end{split}                                                     \tag{1}
$$
where $d_p=\dim_{\mathbf F_p}\operatorname{Sel}_p(E/\mathbf Q)$. The second sum is integral even before this hypothesis. The fixed function $K_2$ at every even $k>3$ gives the explicit mixed critical value
$$
 [z^k]K_2=
 24(n_0^2-n_0^{k-1})\frac{f^{k+1}}{\bar f^2}
   \frac{\pi^2}{\Omega^{k+3}}L_{\mathfrak f}(\bar\psi^{\,k+3},k+1).
                                                                    \tag{2}
$$

### Two constraints on the complete local unit

Put $q=p^2$, $N=q-1$. Use the strict Lubin–Tate coordinate $w$ with $[-p]w=-pw+w^q$, $[\delta]w=\delta w$ for $\delta\in\mu_N$. Set $a_j=[w^{j-1}](\eta/dw)$ for the actual integral Coleman function. These are coefficients in the $w$-coordinate. The invariant differential reduces to $dw$: its coefficient $c(w)$ satisfies $c(-pw+w^q)(1-pw^{q-1})=c(w)$ and $c(0)=1$.

Let $\mathfrak m$ be the maximal ideal of the branch $\Lambda=\mathbf Z_{p^2}[[\Gamma]]$, $\Gamma=1+p\mathbf Z_{p^2}$. The unspecialized localization of the full elliptic-unit class on its $\omega^p$ branch belongs to $\mathfrak m^{d_p-1}U_\infty$. Here are the details from the [integral determinant](R1082-one-highest-critical-value-bounds-the-whole-residual-selmer-group-at-a-supersingular-gaussian-prime.md), which matter for this application. In the minimal global two-term presentation the differential has size $(g-1)\times g$ and entries in $\mathfrak m$. The residual global kernel has dimension $g\ge d_p$. Its vector of signed maximal minors spans the fraction-field kernel. At every height-one prime its valuation against a primitive generator of the localized kernel is the length of the degree-two cokernel, by Smith form. This is also the valuation of the actual elliptic-unit vector, by the integral characteristic-ideal equality. Their ratio thus lies in $\Lambda^\times$. All components of this vector belong to $\mathfrak m^{g-1}$. Localization to the free local two-term model preserves the containment. The odd quotient $g$ changes the elliptic unit on this branch only by the unit factor from inversion. Applying unramified conjugation on the scalar tensor factor, fixing the underlying unit, gives the identical containment for the $\omega$ branch.

Reduce the logarithmic derivative in the $w$-coordinate, extending linearly on the scalar tensor factor. It kills $p$ times a unit. For $\gamma\in\Gamma$ one has $[\gamma]w=w+O(w^q)$ modulo $p$, by the formal addition law and $[p]w=-w^q$ after reduction. Also $d[\gamma]w=dw$, by the invariant differential and $\bar\gamma=1$. Consequently $\gamma-1$ raises the order of each regular coefficient function by at least $N$. In the $\omega^i$ component the possible exponents of the differential coefficient are $i-1\bmod N$: this follows by applying each actual $[\delta]$ to the differential. Thus on either of the branches $i=1,p$, if $d_p\ge4$, the derivative has order at least $i-1+3N$. This also follows for the completed ideal by continuity, or by writing its generators using $p$ and two topological generators of $\Gamma$ minus one. In particular
$$
                 a_{2q-1}=a_{p+2N}=0\bmod p .                   \tag{3}
$$
The same argument at $a_{p+N}$ recovers the previous constraint.

### A Cartier comparison to twice the study weight

Write $C$ for absolute Cartier, and use the single-pole rational function $Z$ in the same original frame, with $Z=at^{-p}+O(t)$, $dZ=dz$ and $Z(T)=ae_T^p$ on the full tame support. The construction and addition law $\Delta Z=a\,s^p$ for the chord $s$ are given in [the two logarithmic coordinates](R1082-two-logarithmic-coordinates-of-the-original-supersingular-unit-and-the-fixed-cartier-coefficient.md). Write $A=a^{1/p}$ in the residue field. Then
$$
 C(Z\eta)=A b_1\,dz,\qquad
 C(Z^2\eta)=A^2 b_2\,dz+\lambda\,dz                             \tag{4}
$$
for a scalar $\lambda$. The first formula is the published identity. For the second, the marked residues are $A^2n_Te_T^2$. At the origin write $Z=at^{-p}+Z_+$ with $Z_+$ odd and regular. The contribution $A^2t^{-2}C\eta$ is regular since $C\eta=\eta=O(t^2)dt$. The middle contribution is $2At^{-1}C(Z_+\eta)$: the coefficient of $t^{p-1}dt$ in $Z_+\eta$ vanishes by parity, so this is regular too. There are no other candidate poles. Subtraction leaves a holomorphic differential, proving (4).

In the local Laurent series field set $H=(w-Z)^{1/p}$, which exists because $dw=dZ$. Set $\zeta_\circ(z)=\zeta(z)-B_p z^p$. This Laurent series is integral in every degree below $2p-1$: integrate $\zeta'=-x$ and use integrality of $t(z)$ through the required degrees, since $w=z+O(z^q)$ in characteristic zero. With the good integral change of coordinates in that range there is a scalar $b$ such that
$$
                 H=-A\zeta_\circ(z)+b z^p+O(z^{2p-1}).           \tag{5}
$$
For precision, $z$ on the residue side means the truncated additive coordinate. The previously proved comparison through degrees $<p$ cancels the principal parts of $H+A\zeta_\circ$. The reduction of the nonlinear part of the Lubin–Tate formal group law is a $p$th power in its two inputs because the invariant differential is $dw$. Its nonzero homogeneous degrees are $1\bmod N$ by the scalar $\mu_N$ action, and start at $q$. After the $p$th root, the only possible nonlinear homogeneous degree below $2p-1$ is therefore $p$. Changing from either input $w$ to $z$ preserves this assertion; the change is the identity through degrees $<q$. Applying the addition difference to $H$ gives this nonlinear term minus $A s$. The complex addition difference of $\zeta_\circ$ is $s-B_p((z_1+z_2)^p-z_1^p-z_2^p)$. The subtracted cross polynomial is integral since $pB_p$ is integral. All assertions about the chord are taken before reduction with the indicated truncation; substituting the additive coordinate in a simple pole costs at most two degrees and $q-2>2p$. It follows that the regular series $H+A\zeta_\circ$ has zero addition difference in all homogeneous degrees $<2p-1$ other than possibly $p$. In degree $p$ the addition difference of a regular one-variable monomial is automatically zero. A first nonadditive monomial of degree $2\le j<2p-1$, $j\ne p$, has a nonzero intermediate binomial coefficient. The linear and constant terms have already vanished by the comparison through degrees $<p$. This proves (5).

Since $w=Z+H^p$, taking Cartier in the actual $w$-coordinate gives
$$
 \begin{split}
 a_{2q-1}^{1/p}&=[w^{2p-1}]\,(C(Z\eta)+H\eta)/dw,\\
 a_{p+2N}^{1/p}&=[w^{2p}]\,
             (C(Z^2\eta)+2H C(Z\eta)+H^2\eta)/dw .
 \end{split}                                                     \tag{6}
$$
These are identities of the chosen residue field. Replacing $w$ by $z$ to take these coefficients is legitimate since $w=z+O(z^q)$ and the combined differentials are regular. The error in (5) is multiplied by $b_0=O(z^2)$ in the first line. In the second it is multiplied by $b_1=O(z)$ or by $H b_0=O(z)$. The would-be error term in degree $2p-1$ of (5) itself is zero: $H$ and $\zeta_\circ$ both have only exponents $3\bmod4$ under $i$, while $2p-1\equiv1\bmod4$. Thus the discarded terms do not reach degree $2p$.

The first line of (6) is the reduction of
$A([z^{2p-1}]K+B_p h_p)+b h_p$ with the factors involving residue scalars interpreted after integral reduction of the parenthesis, and $h_p=[z^{p-1}]b_0$. We have $h_p\in p^2\mathcal O$ by the determinant bound, and $v_p(B_p)=-1$ by the [first polar calculation](R1082-one-mixed-critical-hecke-value-and-its-exact-supersingular-polar-term.md). In particular $[z^{2p-1}]K$ is integral and (3) implies the first assertion of (1).

The constant $\lambda$ in (4) contributes zero in the second line of (6). The resulting value is
$$
 A^2\ \overline{[z^{2p}]K_2+2B_p[z^p]K}
                   +2Ab\,\overline{[z^p]K}.
$$
Indeed $[z^0]b_0=0$ eliminates all remaining squared or mixed scalar terms. The parenthesis is integral because it is exactly the coefficient of $b_2-2\zeta_\circ b_1+\zeta_\circ^2b_0$. The already established implication $d_p\ge4\Rightarrow [z^p]K\in p\mathcal O$ removes the unknown $b$ and (3) proves (1).

### The fixed degree-two polar weight

At every lift $w=T+\gamma$ of an original marked point, the residue of $K_2(z)\,dz$ is $n_T(e_T-\zeta(w))^2=n_T(\pi/\Omega^2)^2\bar w^2$. Here the completed zeta function $E_1^*$ is periodic and the Gaussian linear completion is $(\pi/\Omega^2)\bar w$. At lattice points there is no pole: $b_1$ has a zero, $b_0$ has a double zero and $b_2$ is regular. On expanding large period-square boundaries a fixed positive distance from all poles, the three elliptic $b_j$ are bounded and $\zeta(z)=O(1+|z|)$. Cauchy's residue formula therefore gives for $k>3$
$$
 [z^k]K_2=-(\pi/\Omega^2)^2
       \sum_{T,\gamma}n_T\,\frac{\overline{T+\gamma}^{\,2}}{(T+\gamma)^{k+1}},
$$
an absolutely convergent lattice sum. For even $k$ its summand is odd, and the odd quotient doubles the contribution of $G$. The support of $G$ is at the negatives of the original ray points and their translated smoothing divisors, contributing a second minus sign. The exact Robert divisor $12(n_0^2[O]-\sum_{S\in E[n_0]}[S])$ yields $n_0^2-n_0^{k-1}$, since scaling the lattice in the translated sum multiplies the kernel by $n_0^{k-1}$. Finally the lattice factor is $\Omega^{1-k}f^{k+1}/\bar f^2$, and in the original ray sum the ideal term is $\bar\psi^2/\psi^{k+1}=\bar\psi^{k+3}/N^{k+1}$. This proves (2) with every original $2,137$ factor. In (1) the first value is given by the same fixed mixed period formula as in the earlier comparison. Nonvanishing of the individual complex Euler products does not control the divisibility in (1).
