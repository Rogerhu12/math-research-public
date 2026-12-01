# The two elementary divisors of the actual affine isogeny transfer at the first supersingular division level

**已证明。** 对原 $E=E_{137}$ 的惰研究素数，取全部 $p+1$ 条真度 $p$ 商同源，逐条保留完整 $2,137$ 挠点和第一分点。沿每个非零仿射纤维取 Robert 单位范数，在有向商点上取 $\omega^{-1}$ 分量。这个过程的整矩阵在全部 $p+1$ 个方向上恰有两个非单位初等因子，均为 $p$，分别属于 $\omega_2,\omega_2^p$。原 $\omega_2^p$ 系数除去这一个 $p$ 后为 $1\bmod p$。原通常剩余 Selmer 维数为 $r$ 时，对应整线的实际商单位和属于底层全局单位的 $p^r$ 倍。

Let $K=\mathbf Q(i)$, $O=\mathbf Z_{p^2}$, $k=\mathbf F_{p^2}$, $\Delta=k^\times$, and write brackets for Teichmüller lifts. Take the same inert $p$, curve, generator $P$ of the rank-one $k=\mathbf Z[i]/p$ module $E[p](\overline K)$ in characteristic zero, and uncut elliptic unit as in [the supersingular determinant proof](R1082-one-highest-critical-value-bounds-the-whole-residual-selmer-group-at-a-supersingular-gaussian-prime.md). Put $F=K(E[p])$, and give $\Delta$ its actual action $\sigma_bP=bP$. For the fixed suitable smoothing ideal $\mathfrak a$ let $G=\Lambda_{E,\mathfrak a}$ be the rational function over $K$ obtained by the product of $\Theta_{E,\mathfrak a}(\psi(\mathfrak b)P_{\mathfrak f}+U)$ as $\mathfrak b$ runs through the complete original conductor ray classes. Use the same dyadic generator $P_{\mathfrak f}$ and the full conductor at $137$. The bottom norm-compatible unit is $z_1=G(P)$. These definitions are on pp. 12–13 of [Dee, (17)](https://arxiv.org/pdf/math/9901155). We only use the definition at this point. Use additive notation in $\mathcal U_F=\mathcal O_F^\times\otimes_{\mathbf Z} O$.

For $a\in k^\times$ set $\ell_a(b)=\operatorname{Tr}_{k/\mathbf F_p}(ab)$, let $L_a=\{bP:\ell_a(b)=0\}$, and form the isogeny $\phi_a:E\longrightarrow E/L_a$. Let $Q_a=\phi_a(bP)$ for any $b$ with $\ell_a(b)=1$. Thus $Q_a$ generates the kernel of the dual isogeny, with specified orientation. Take the rational function $G_a=\operatorname{Nm}_{\phi_a}(G)$ on this quotient. By the definition of a finite isogeny norm,
$$
 G_a(tQ_a)=\prod_{\ell_a(b)=t}G(bP)\qquad(t\in\mathbf F_p^\times).
$$
This retains the entire original tame translate and every multiplicative constant. A constant independent of $t$ drops out of the following row even if a different equivalent model is chosen. Define
$$
 U_a=\sum_{t\in\mathbf F_p^\times}[t]^{-1}G_a(tQ_a)\in\mathcal U_F .
$$
One has $Q_{ua}=u^{-1}Q_a$ and $U_{ua}=[u]^{-1}U_a$ for $u\in\mathbf F_p^\times$. Thus the expressions below are independent of representatives of the projective lines.

Here is the whole matrix of this calculation. On the scalar weight-one lattice of functions $h:k^\times\to O$, $h(tb)=[t]h(b)$, let
$$
 (\mathcal T h)(a)=\sum_{\ell_a(b)=1}h(b).
$$
The target has scalar weight minus one. The unit array just used is $\mathcal T h$ with $h(b)=\sum_t[t]^{-1}G(tbP)$. The source characters $h_j(b)=[b]^j$, for $1\le j<p^2-1$ with $j\equiv1\bmod(p-1)$, and the target characters $h_{-j}$ are integral bases, since $p+1$ is a unit. Change of variable gives
$$
 \mathcal T h_j=C_jh_{-j},\qquad C_j=\sum_{\operatorname{Tr}(z)=1}[z]^j .
$$
Take $v\in O^\times$ Teichmüller with $v^p=-v$, and sum over $t\in\mu_{p-1}\cup\{0\}$. The reductions of $(1+vt)/2$ are exactly the elements of trace one. For any unit lift $A$ of $z$, $A^p\equiv[z]^p\bmod p^2$. Hence
$$
 C_1=C_p\equiv 2^{-p}\sum_t(1+vt)^p
 =2^{-p}\big(p+p(p-1)v^{p-1}\big)
 =2^{-p}(2p-p^2)\equiv p\pmod{p^2}.
$$
The first equality is the permutation $z\mapsto z^p$. Every remaining exponent is $j=up+(p-u)$ with $1\le u\le p-1$. In $k$,
$$
 C_j=2^{-p}\sum_t(1-vt)^u(1+vt)^{p-u}=(-1)^{u+1}u.
$$
Indeed only the positive degree $p-1$ survives summing over $t$, and its coefficient in $(1-X)^u(1+X)^{p-u}$ is $(-1)^u(p-2u)$. This proves the full Smith assertion, including the canonical residual kernel of linear functions $b\mapsto A b+B b^p$.

More explicitly, for each $j$ as above and $b\ne0$,
$$
 \sum_{a\in k^\times/\mathbf F_p^\times}[a]^j
          [\ell_a(b)]^{-1}=C_j[b]^{-j},
$$
where a term with $\ell_a(b)=0$ is taken to be zero. To see the constant, set $b=1$ and normalize each nonzero-trace projective representative to trace one. Therefore for the actual elliptic unit
$$
 \sum_{[a]}[a]^p U_a=(p^2-1)C_p e_{\omega_2^p} z_1 .
 \tag{1}
$$
There is no division by $p+1$ hidden on the right.

For completeness record the integral global divisibility used with (1). In the determinant proof use the perfect complex $[\Lambda^{m+1}\xrightarrow{A}\Lambda^m]$ on the $\omega_2^p$ branch, where $\Lambda=O[[\Gamma]]$ and $\mathfrak m=(p,\Gamma-1)$. Let $z$ be the cocycle of the same uncut unit. It equals a $\Lambda$-unit times the vector of signed maximal minors of $A$. Indeed over the fraction field both span the kernel. At every height-one DVR the valuation of the content of the minor vector is the length of the cokernel, by ordinary Smith form. The valuation of $z$ in the primitive kernel lattice is the same length by Rubin's two-variable characteristic-ideal equality for this smoothing unit, as in the determinant proof. The ratio is thus a unit at every height-one prime and is a unit in the normal local ring $\Lambda$. The original usual residual group of dimension $r$ is in the kernel of $A\bmod\mathfrak m$ by the same residual identification. Unit pivots leave at least $r-1$ nonunit rows, so every maximal minor lies in $\mathfrak m^{r-1}$. Augment $\Gamma$ to $1$. The resulting $H^1$ is the kernel of a map between free $O$-modules, hence $p$-saturated. Derived Shapiro and global Kummer identify the augmented class with $e_{\omega_2^p} z_1$ in the $S$-units at $F$. Ordinary global units are $p$-saturated in $S$-units since the quotient embeds in the group of valuations at $S$. Thus $e_{\omega_2^p}z_1\in p^{r-1}\mathcal U_F$, and (1) gives a multiple of $p^r$ in the actual global unit lattice. For $r\ge4$ this is a fourth-power-of-$p$ divisibility of the full indicated sum. The two nonunit elementary divisors show explicitly why a nonzero quotient at one individual isogeny does not suffice to disprove this divisibility.
