# The actual wildly ramified study-prime axis has full finite Kummer control

**会话核验：2026-11-30。** 使用[真实 D4 两诱导](R1082-genuine-quartic-class-character-and-two-inductions-through627.md)、[三角 whole usual 全消](R1082-moving-cm-sha-vanishing-and-integral-four-corner-node.md)及[实际辅助轴](R1082-simultaneous-actual-auxiliary-ring-class-axes.md)。根核仅第一层 e=2p 的严格 height-two 范围、完整最大理想迹、真实 normal generator 与全通常 Kummer 下降；不外推下一 wild 层。

Use $E=E_{137}$, $K=\mathbf Q(\sqrt{-33})$, $L=\mathbf Q(\sqrt{-627p})$ on the dihedral progression (N1). Let $M/L$ be the order-$p$ quotient of the ring class field of the order $\mathbf Z+p\mathcal O_L$. It is the same wild variable whose full period is evaluated in (K1)–(K8). Write $D=E^{(\chi_K)}$. The class number satisfies $h_L<p$ for sufficiently large $p$ and the only units of $L$ are $\pm1$.

**T1. The local extension and formal logarithm.** The one prime at $p$ of $L$ ramifies totally in $M$. Indeed the order-$p$ kernel is
$$
 \mathcal O_{L_p}^\times/
       \bigl(\mathbf Z_p^\times(1+p\mathcal O_{L_p})\bigr)
        \simeq\mathbf F_p^+ .
$$
Every nontrivial local character of this kernel is trivial on $1+\mathfrak p_{L_p}^2$ but nontrivial on $1+\mathfrak p_{L_p}$. By the conductor-discriminant formula the different in $M_w/L_p$ has exponent $2(p-1)$ for the valuation of $M_w$. The absolute ramification indices in $L_p,M_w$ are $2,2p$. On both local fields $D$ is the given good supersingular curve since $p$ splits in $K$.

For either field $B$ with maximal ideal $\mathfrak m_B$, the formal logarithm gives an equivariant isometry
$$
                 \widehat D(\mathfrak m_B)\ \simeq\ \mathfrak m_B .
 \tag{T1}
$$
Here $2p<p^2-1$. To check the range of convergence with the actual model, in any integral strict parameter $x$ for the height-two formal group over $\mathbf Z_p$, the coefficients of degrees $2,\dots,p^2-1$ in $[p](x)$ are multiples of $p$, by the definition of height of the reduction. All higher coefficients are integral. Thus each nonlinear term of $[p](x)$ has valuation greater than $v(p)+v(x)$ on $\mathfrak m_B$. Iterating $p^{-n}[p^n](x)$ gives the formal logarithm, which is $x$ on every successive graded piece. More explicitly the valuations of the successive errors tend to infinity because $v([p^n]x)=v(x)+nv(p)$ and every nonlinear term has degree at least two. Completeness gives both the isometry and surjectivity. The argument only uses the indicated strict range and does not extrapolate it to the next wild layer.

**T2. Exact norm and integral lattice.** In the logarithm coordinates the formal norm is the additive trace. The inverse different and duality of fractional ideals give
$$
 \operatorname{Tr}_{M_w/L_p}(\mathfrak m_{M_w}^j)
     =\mathfrak m_{L_p}^{\lfloor (j+2(p-1))/p\rfloor},
 \qquad
 \operatorname{Tr}_{M_w/L_p}(\mathfrak m_{M_w})=\mathfrak m_{L_p}.
 \tag{T2}
$$
For example, the condition that the first trace ideal is contained in $\mathfrak m_{L_p}^t$ is exactly $j-pt\ge-2(p-1)$ by the defining trace-duality identity for the inverse different. Both residue fields are $\mathbf F_p$ and $\#D(\mathbf F_p)=p+1$, which is prime to $p$. Consequently the norm is onto on the full $p$-adic Kummer point lattices.

There is an integral normal generator for the formal lattice over $\mathcal O_{L_p}[\Delta]$, $\Delta=\operatorname{Gal}(M_w/L_p)$. Choose $x$ of trace $\varpi$ for a uniformizer $\varpi$ of $L_p$. On the residue module $\mathfrak m_{M_w}/\varpi\mathfrak m_{M_w}$ of dimension $p$ over $\mathbf F_p$, $N_\Delta x=\varpi$ is nonzero. For a generator $\gamma$ of $\Delta$ one has $N_\Delta=(\gamma-1)^{p-1}$ in the residue group algebra. Thus $x$ generates a Jordan block of full length $p$. Nakayama and equality of the $\mathcal O_{L_p}$-ranks give $\mathfrak m_{M_w}=\mathcal O_{L_p}[\Delta]x$ freely. With $\varpi=\sqrt{-627p}$ and a reflection $s$ of the local dihedral group, $(x-sx)/2$ still has trace $\varpi$ and is a normal generator with $s$ acting as minus one. This keeps the sign on the ramified local frame.

**T3. Full usual Selmer vanishing on the wild companion.** The localization change at the study prime is exact at every $p^j$. If restriction of a local $H^1(L_p,D[p^j])$ class to $M_w$ is finite, it pairs trivially with the upper Kummer subgroup, hence, by the norm surjection and local Tate duality, pairs trivially with the entire lower Kummer subgroup. Its lower class is finite. At any place away from $p$ the extension is unramified. At good places inertia is unchanged. At bad places the local point norm on the $p$-primary completion is onto: the smooth connected special fiber has surjective norm over a finite residue-field extension (Lang's theorem and the cyclic Herbrand quotient), the formal group at residue characteristic different from $p$ is uniquely $p$-divisible, and the additive, potentially good twists have Tamagawa number prime to large $p$. This argument also covers trivial decomposition groups and includes the actual finite local conditions at all bad primes.

The residual curve has no $L$-rational $p$-torsion (at its study prime the residual height-two inertia characters remain nontrivial on the index-two subgroup). It has none over $M$ by the $p$-group fixed-point property. Inflation-restriction and the preceding local argument therefore identify the invariants of $\operatorname{Sel}_p(D/M)$ with $\operatorname{Sel}_p(D/L)=0$ from (O4). Applying the same fixed-point property to the Selmer group and then using the Kummer sequences gives
$$
                       \operatorname{Sel}_{p^\infty}(D/M)=0 .       \tag{T3}
$$
The assertion also holds over $M M_L$ when $M_L/L$ is the auxiliary $C_{p^b}$-extension of (Q1). Start with $D/M_L$ whose residual Selmer is zero by (Q1). All its $p$-completions are the unchanged $L_p$, and the extension from $M_L$ to $M M_L$ induces exactly (T2) at each. At all other places this new extension is unramified, giving the same descent. The two order characters are independent since the first extension ramifies at $p$ and the second splits there.

This finite Kummer calculation is for $E^{(\chi_K)}$ over the actual ramified inducing field. It does not impose an ordinary filtration on $\operatorname{Ind}_L(\phi\nu)$ for nontrivial wild $\nu$, nor does it identify the finite condition of a separate $p^2$-new modular abelian variety after an arbitrary ramified base change.
