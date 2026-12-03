# R42 — The genuine singular-weight isogeny lift and its discriminant Hecke defect

**已证明（中间结论）。** 在同一有限循环同源对应上可以统一选择源、靶微分，使真正几何权 $(0,-1)$ 的局部对数提升读出 [R38](R38-gaussian-discriminant-units-and-independent-even-shell-corrections.md) 的非零偶壳修正。球面迹扣除源提升后的余量精确由光滑层给出。其导数的无对数部分是一个固定权三 Serre 导数的 Hecke 交换子。这里的积分原点与绝对上同调的限制在末节说明。

Let $f=F_\theta$ be either actual marked weight-one section of [R23](R23-fixed-weight-one-theta-section-and-original-signed-central-roots.md). Use a sufficiently large good inert prime, the branch $\log_p p=0$, the full transported tame marking, and the source and target components of [R26](R26-theta-hecke-equation-on-the-entire-moving-division-fiber.md) and [R37](R37-original-central-annular-residues-and-theta-logarithmic-pairing.md). As there, if the desired target is a simultaneous Frobenius conjugate, carry the coefficients and marking together. Work on characteristic-zero neighborhoods of the actual arrows; a logarithm of a nonvanishing finite-level analytic function $u$ at a specified geometric point $v$ means the analytic germ $\log_p u(v)+\log(u/u(v))$. One can shrink a neighborhood so that the latter logarithm converges. All sums at a fixed degree have finitely many terms.

### The geometric weight condition

Pan uses the Hodge–Tate images $e_1,e_2$ of a full integral Tate basis, after choosing a common Tate-twist generator. On an overlap where both are nonzero write $x=e_2/e_1$. A finite-level section is smooth for the vertical group action: an open subgroup fixes it, so its vertical Lie action is zero. With an approximating finite-level function $x_j$ such that $x/x_j$ is close to one, the local expression
$$
       g_f=(f/e_1)\log(x/x_j)
$$
satisfies $u^+g_f=f/e_2$. The class represented with Pan's sign is $-g_f$. His singular-weight exact sequence has kernel $N_1e_1^{-1}$, where $N_1$ is an extension of the direct limit of $H^1(X,\omega)$ by $M^\dagger_1/M_1$. The character sheaf requires the geometric Cartan *eigen*condition. Indeed $\theta_h(\operatorname{diag}(a,d))$ on the $x$ chart is represented by the matrix with diagonal $(d,a)$ and upper-right entry $(d-a)x$. Thus $\theta_h e_j=d e_j$ for both $j$, and $\theta_h x=0$. The ordinary upper unipotent Lie generator instead satisfies $u^+e_1=0,\ u^+e_2=e_1$. These are different actions. [Pan, *On locally analytic vectors of the completed cohomology of modular curves*, §§4.3.5, 5.1.1, 5.3.17 and Theorem 5.3.18](https://doi.org/10.1017/fmp.2022.1).

Here is why a determinant normalization alone does not meet that condition. Let $D$ be the determinant of the Tate basis in the fixed trivialization of its alternating pairing. Locally it transforms by determinant, so $\theta_h D=(a+d)D$ and $u^+D=0$. Write $\Delta$ for the usual nonzero discriminant section on the open modular curve. For
$$
 G_\Delta=-\frac f{12 e_1}\log_p(D^6\Delta/e_2^{12})
$$
a local logarithmic derivative gives
$$
   u^+G_\Delta=f/e_2,\qquad
   \theta_hG_\Delta=-dG_\Delta-(a-d)f/(2e_1).
$$
The second term is generally nonzero. In particular this expression alone is only a generalized geometric weight vector. At an even node of depth $n$, write $e_{1,C}^{q}$ for the polarized Hodge–Tate image of the transported source vector, in the original target Weierstrass frame. Its scalar divided by the source scalar is $p^n/\lambda_C$, while $D_C/D_0=p^n$. The ratio of $D_C/(e_{1,C}^{q})^2$ to the corresponding source **scalar** is $p^{-n}\lambda_C^2$. Consequently correcting the Cartan defect with half the logarithm of this scalar adds $+\log_p\lambda_C$. The term $-\log_p\mathcal U_C/12$ then retains only $-\log_p(1-z_b(t_C))/12$, before any separately chosen smooth-frame terms. The discriminant units of R38 thus require a specified finite-level Hodge frame.

### A single choice on the finite isogeny correspondence

On the degree-$m=p^n$ cyclic correspondence $q:E\longrightarrow E'$ choose the source differential $\omega_s$ of the primitive chart and define
$$
 \sigma_q=(q^*)^{-1}\omega_s
      =m^{-1}(q^\vee)^*\omega_s,\qquad
 P_q=f(E',qP,\sigma_q),\qquad
 \mathcal U_q=\frac{\Delta(E',\sigma_q)}{\Delta(E,\omega_s)} . \tag{1}
$$
Here $P$ denotes the full tame label. The construction is algebraic on the whole open correspondence over this chart. Indeed $q^\vee q=[m]$, and the corresponding pullbacks on differentials compose to multiplication by $m$. For successive arrows the transported differential is $(r^*)^{-1}(q^*)^{-1}\omega_s$. In particular it is one functorial construction for all kernels. The ratio $\mathcal U_q$ is independent of scaling $\omega_s$ and agrees at the original square center with the unit of R38.

Do all vertical differentiations on the **source** integral Tate tower. Put $H_j=e_j/\omega_s$ on this tower and $e'_{j,q}=\operatorname{HT}_{E'}(T_pq\,v_j)$ for the image of its chosen basis $v_1,v_2$. Polarized naturality and $q^\vee q=[m]$ give
$$
 q^*e'_{j,q}=m e_j,\qquad
 e'_{j,q}=m H_j\sigma_q,\qquad
 e'_{2,q}/e'_{1,q}=x .                                          \tag{2}
$$
The pair $qv_1,qv_2$ spans an index-$m$ target sublattice. Formula (2) uses the actual integral source basis and the finite arrow; it makes no assertion that this pair is a full integral target basis. The source approximant $x_j$ pulls back to every sheet and approximates the same ratio on the entire source germ.

Define
$$
 G_q=\frac{f(E',qP)}{e'_{1,q}}
      \left[\log(x/x_j)
          -\frac1{12}\log_p\Delta(E',\sigma_q)\right],
 \qquad
 G_{\mathrm{id}}=\frac{f(E,P)}{e_1}
      \left[\log(x/x_j)
          -\frac1{12}\log_p\Delta(E,\omega_s)\right].            \tag{3}
$$
In (3) the numerator without a differential is a Hodge *section*, and division is fiberwise. Equivalently $f(E',qP)/e'_{1,q}=P_q/(mH_1)$. The selected finite sheet, source smooth approximant and smooth Hodge frames are fixed by an open subgroup of the vertical action. Thus local logs of their scalar functions are also killed by the vertical Lie algebra. By (2) and the preceding geometric Cartan computation,
$$
       \theta_hG_q=-dG_q,\qquad
       u^+G_q=\frac{P_q}{mH_2}=\frac{f(E',qP)}{e'_{2,q}} .      \tag{4}
$$
The same statements hold for the identity arrow. This is a local solution of the genuine Pan-type lifting equation for the pulled-back section. A relative choice of analytic germs on marked arrows suffices for (3)–(4).

Let $C_m^{(k)}$ denote the outgoing cyclic Hecke operator in weight $k$, normalized by $m^{-1}$ times the sum of values in (1). For $k=1$, $C_m^{(1)} f=c_n f$, where
$$
 c_0=1,\qquad c_{2h}=1+p^{-1}\ (h\ge1),\qquad c_{2h+1}=0 .
$$
Indeed the unramified $T_p$ kills this very tame vector by R26, and its scalar diamond $[p]$ acts by $\eta(p)=-1$. The all-subgroup recurrence in weight one gives $T_{p^{2h}}f=f,\ T_{p^{2h+1}}f=0$. For $n\ge2$ the noncyclic groups in the all-subgroup sum are uniquely the inverse images under $[p]$ of subgroups of order $p^{n-2}$. Their contribution is $p^{k-2}[p]T_{p^{n-2}}$ because the transported differential is divided by $p$ and the total normalizing denominator is $p^2$ times larger. This gives the asserted cyclic values, with $n=1$ supplied directly by R26. The full marking is transported throughout, as in [R39](R39-exact-weight-two-hecke-boundaries-for-the-original-primitive.md).

The complete marked arrow sum therefore has the exact defect
$$
 \boxed{\displaystyle
 \sum_{q\ {\rm cyclic},\ \deg q=m}G_q-c_n G_{\rm id}
       =-\frac{1}{12m H_1}\sum_q P_q\log_p\mathcal U_q .}        \tag{5}
$$
To see this, substitute $P_q/(mH_1)$ in (3), factor out the common source terms and use $\sum P_q=mc_n f(E,P,\omega_s)$. The multiplicative identity of (1) gives the additive logarithm of each ratio in (5), with the fixed branches. The right side is smooth times $H_1^{-1}$, and its $u^+$-derivative vanishes on the whole moving source germ.

At the even shell $n=2h>0$ above the square center, $P_q=\lambda_C f(t_C)=(-p)^h r_C$ by R37. Thus the value of (5) is precisely
$$
               -\frac{\mathcal L_{2h}}{12(-p)^h H_1(E_0)},
      \qquad \mathcal L_{2h}=\sum_C r_C\log_p\mathcal U_C .       \tag{6}
$$
The Hodge–Tate denominator is nonzero at the inert square CM source by R37. The numbers $\mathcal L_{2h}$ are nonzero and linearly independent over the algebraic numbers by R38. The finite-level source differential in (1) accounts for the smooth-frame terms which were missing from the bare $G_\Delta$.

At the square source the odd spheres instead have $\sum_C P_q\log_p\mathcal U_C=0$. Indeed $i$ on the source permutes cyclic lines in pairs $C,iC$; there is no fixed line even after reduction modulo $p$ since $p$ is inert. In the normalized target charts it sends $t_C$ to $-t_C$. To see the sign at arbitrary depth, conjugating source $[i]$ across the special map $\operatorname{Frob}^n$ gives $[i^{p^n}]$ on the target. In the short model the unique isomorphism with this reduction uses the scaling by $i$ or $-i$, both changing $t$ to $-t$. Its differential factor relative to the source $i$ is $i^{p^n}/i=(-1)^n$. Equivalently the moving one-step identities of R26 iterated as in R37 give $\lambda_C$ proportional on the whole odd sphere to the odd period $t_C U_b(t_C)$ with one common scalar, while the even-sphere factor is proportional to $B_b(t_C)$. The actual marked analytic germ $f$ is even by [R25](R25-order-four-theta-germs-and-full-hadamard-squares.md): $fB_b$ is supported on $4\mid j$ in the odd coordinate $X$, and $B_b$ is even. This remains true under simultaneous Frobenius transport. Thus $P_{iC}=-P_C$ at odd depth. The discriminant ratio is unchanged because $\lambda_C^{12}(1-z_b(t_C))$ is unchanged. This proves the cancellation, including on a determinant component where the transformed section vanishes identically. The odd primitive in R27 is an average with a different integrand.

### A fixed weight-three differential on the moving source

The term in the derivative of $\sum P_q\log\mathcal U_q$ obtained by differentiating only the logarithms has a global algebraic formula. In the usual complex period frame write $\partial=(2\pi i)^{-1}\partial_\tau$ and let $\mathcal D_k=\partial-kE_2/12$ be the Serre derivative with $E_2=\partial\log\Delta$. For any positive weight $k$ and modular form $g$ of that weight on the common tame level, put $P_q^{(k)}(g)=g(E',qP,\sigma_q)$. Then
$$
 \boxed{\quad
 \frac1m\sum_q P_q^{(k)}(g)\,\partial\log\mathcal U_q
   =\frac{12}{k}\left[
       \mathcal D_k(C_m^{(k)}g)
        -\frac1m C_m^{(k+2)}(\mathcal D_k g)\right].
 \quad}                                                         \tag{7}
$$
Indeed represent an outgoing superlattice in upper triangular coordinates $\tau'=(a\tau+b)/d$, $ad=m$, with its actual transported tame label. The inherited frame yields $P_q^{(k)}(g)=a^k g_q(\tau')$, where $g_q$ means the translate with that label. The ratio is $\mathcal U_q=a^{12}\Delta(\tau')/\Delta(\tau)$. Thus $\partial\log\mathcal U_q=(a/d)E_2(\tau')-E_2(\tau)$, and direct differentiation gives
$$
 \mathcal D_k(P_q^{(k)}(g))
  = m^{-1}P_q^{(k+2)}(\mathcal D_k g)
                +\frac{k}{12}P_q^{(k)}(g)\partial\log\mathcal U_q .
$$
The Serre derivative commutes with the full marking translates used here: its transformation follows by differentiating the weight-$k$ modular law and that of $\Delta$ of weight twelve. Summing exactly the cyclic terms proves (7). The identities have algebraic Fourier coefficients in the usual Tate frame whenever $g$ does, hence give the same algebraic modular differential after the fixed $p$-adic embedding, with Kodaira–Spencer used for the weight-two differential factor. At the cusps $\mathcal D_k$ takes cusp forms to cusp forms, by its Fourier expansion after each marking translate.

For the original $g=f,\ k=1$, (7) belongs to the fixed weight-three cuspidal space. Since $f$ has order four at $E_0$ in its local parameter, $\mathcal D_1 f$ vanishes there as well. Thus at $E_0$ the right side simplifies to $-12m^{-1}(C_m^{(3)}\mathcal D_1 f)(E_0)$ in the same weight-three frame. Formula (7) computes the part without logarithms. In the full derivative there is also $\sum_q\mathcal D_1(P_q)\log_p\mathcal U_q$ on each marked local chart. Neither (7) nor evaluation at the center eliminates this term.

### Local logarithms, absolute classes and the original primitive

The logarithms in (3) and (5) are specified by analytic germs and their pointwise $p$-adic branches. A nonzero modular unit on a whole annulus can have nonzero winding, in which case its logarithmic differential has a nonzero residue and no single-valued rigid analytic primitive there. These germ calculations do not provide a cochain on Pan's entire fixed overlap, or a single simultaneous choice of target integral bases at all degrees.

Even for a cochain on an absolute overlap, taking a weighted sum of finitely many nonzero point evaluations does not give an absolute cohomology functional without additional relative data. To see this, work on one chart with $e_1\ne0$ and choose a finite-level affinoid model containing the finite marked points, splitting into charts if needed. Distinct full-level points are distinguished at sufficiently deep finite level, by the inverse-limit description. The Hodge line on such an affinoid has an invertible module of sections. The Chinese remainder theorem for the distinct maximal ideals lets a section of this line take arbitrary assigned values in those fibers (over $\mathbf C_p$). Dividing by $e_1$ gives a true geometric weight $-d$, $u^+$-invariant zero-cochain on the chart whose coboundary changes the evaluated overlap representative by these values. A nonzero weighted point sum therefore sees a coboundary. In (5) the source, arrows, differential and branch have already been fixed, so the resulting relative evaluation has the definite, nonzero even-shell value (6). Its local lifting-equation derivative is exactly zero. Identifying an absolute class or a global relative period requires further data.

Finally the term with the original $I_*$ in the annular double index of R38 comes from the odd vertices and the winding of $\widetilde B$. Formula (6) evaluates the *even* logarithmic correction in the same formula. The relation between that correction, the outer annular value, and $I_*$ is the one in R38. Nonvanishing of its corrected relative Hecke defect alone does not determine $I_*$.
