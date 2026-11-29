# R1298：五个类数一二挠域的全部奇异常素数

日期：2026-11-29。会话：Astra-serre-24b8836b-20261126；o2_gaussian_resume。**已证明。**

沿用 R1285 的原异常素数 $p>37,\ p\equiv1\bmod3$、非 CM 曲线的同一有理扭 $F$、$K=\mathbf Q(\sqrt{-d})$、$d\in\{11,19,43,67,163\}$ 与固定 CM 曲线 $A_d$。写 $g=\gcd_{\ell\mid B}v_\ell(B)$，其中 $B>1$、$(B,6dp)=1$，且 $\Delta_F^{\min}=-d^3B^{2p}$。令
$$
 {\cal E}_{\rm odd}(F)=\{r\text{ 为奇素数}:
                   \rho_{F,r}(G_{\mathbf Q})\ne\mathrm{GL}_2(\mathbf F_r)\}.
$$
则在整个原范围均有
$$
 {\cal E}_{\rm odd}(F)\ \subseteq\ \{r\text{ 为奇素数}:r\mid pg\}.
                                                               \tag{EX.1}
$$
若 $p>5\,000\,001$，(EX.1) 为等式。在这个大 $p$ 范围，每个集合内的奇素数在 $K$ 惰性，其异常表示即 $A_d[r]$，对应同一 $K$ 的非分裂 Cartan 正规化子商。特别在 $d=11$，全部原 $p>37$ 均有 $\rho_{F,3}(G_{\mathbf Q})=\mathrm{GL}_2(\mathbf F_3)$。二挠像始终为 $\mathrm{GL}_2(\mathbf F_2)=S_3$。

## 1. 一个含幺幂元的不可约子群

设 $r$ 为任一奇素数。原 $p$ 异常且 $F$ 非 CM，故 Lemos 的有理循环同源定理说明 $F$ 没有任何有理素数次数同源，因而 $\rho_{F,r}$ 不可约；该论证包括 $r=3$ 和 $r=p$。若像群 $G$ 的阶被 $r$ 整除，则由 Cauchy 定理有阶 $r$ 的非平凡元 $U$。它是二维特征 $r$ 的 transvection，有唯一固定直线 $L$。由 $G$ 不可约，取 $\gamma\in G$ 使 $\gamma L\ne L$。以这两条直线的非零向量为基，$U$ 和 $\gamma U\gamma^{-1}$ 分别是有非零上、下非对角元的单位三角矩阵。因 $\mathbf F_r$ 为素域，它们各自的幂遍历全体上、下初等矩阵，两族生成 $\mathrm{SL}_2(\mathbf F_r)$。行列式是满的模 $r$ 圆分特征，所以 $G=\mathrm{GL}_2(\mathbf F_r)$。由此
$$
             r\in{\cal E}_{\rm odd}(F)\quad\Longrightarrow\quad
                   r\nmid |\rho_{F,r}(G_{\mathbf Q})|.          \tag{EX.2}
$$
这个群论论证不以 $r>37$ 为前提。[Lemos, *Serre's uniformity conjecture for elliptic curves with rational cyclic isogenies*, Theorem 1.1](https://arxiv.org/pdf/1702.01985#page=2)

## 2. 每个乘性素数的必要条件，以及小素数

固定 $r\in{\cal E}_{\rm odd}(F)$。若 $r\mid B$，由原 $p$ 的 R2 有 $r\ge2p-1>37$。此时才在**新的**素数 $r$ 使用 R1 的非满像分类，由 $F$ 非 CM 得像包含在非分裂 Cartan 正规化子。可是 $r$ 正是 $F$ 的分母素数，R2 在残余特征自身处排除这种正规化子；矛盾。故 $r\nmid B$。特别 $r=3$ 本由 $(B,6)=1$ 保证这一点，不在三处使用大素数分类。

对每个 $\ell\mid B$，$F$ 在 $\ell$ 有乘性约化且 $\ell\ne r$。其 Tate 模型的至多二次扭未分歧。模 $r$ 惯性中的非对角项是 $v_\ell(\Delta_F^{\min})$ 乘满的模 $r$ 温和惯性特征。若 $r\nmid v_\ell(\Delta_F^{\min})$，实际惯性含阶 $r$ 的非平凡 transvection，与 (EX.2) 冲突。于是
$$
              r\mid \gcd_{\ell\mid B}v_\ell(\Delta_F^{\min})
                  =2pg.
$$
$r$ 奇，即得 (EX.1)。在 $d=11$，R1297 第 4 节对每个原 $p$ 已给 $3\nmid g$。又 $p>37$，故 $3$ 不在 (EX.1) 的右边，得到所述模三满射。

## 3. 大 p 的反向包含

若 $p>5\,000\,001$，任一奇 $r\mid g$ 由 R1297 有 $F[r]\simeq A_d[r]$ 且 $r$ 在 $K$ 惰性。$r=p$ 时 R1285 已单独给同一结论，无需 $p\mid g$。对每个这样的 $r$，CM 作用把像置于 $\mathcal O_K/r\simeq\mathbf F_{r^2}$ 的乘法群及其 Frobenius 的正规化子；$G_{\mathbf Q}$ 对环的作用准确通过 $\operatorname{Gal}(K/\mathbf Q)$，故商域为 $K$。正规化子的指数为 $r(r-1)/2>1$，即使 $r=3$ 也是真子群。这证明反向包含。模二的满 $S_3$ 为 R1271、R1285 已证。

结论给出每条实际曲线在全部奇素数上的剩余异常集合。$g=1$ 时该集合只有原 $p$，本文没有排除此种曲线。来源为 [R2](R2-exact-tate-local-criterion.md)、[R1285](R1285-original-fixed-Heegner-full-symplectic-two-p-model-and-Tate-norm.md) 和 [R1297](R1297-original-all-auxiliary-exponents-and-Heegner-eleven-cube-exclusion.md)。本文未运行数学程序。
