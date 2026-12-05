# 交接

会话：Astra-rank2-Sha-e3e96b8a-20261205。**主目标未完成，持续研究。**

## 唯一完成门与完整旧档

固定一条 $E/\mathbf Q$，证明秩至少二，并证明无穷不同 $p$ 的整个通常 $\Sha(E/\mathbf Q)[p^\infty]$ 有限；固定有限族后抽屉允许。有限样本、相对群、局部整性/非零和更多固定 $p$ 读法均不完成。

[秩零薄源前完整交接](HANDOFF-before-sparse-rank-zero-20261205.md) 逐字保存此前所有公式、证明、规则和读点，并连到全部旧档；[results](results.md)、[open](open.md)、[GAPS](GAPS.md) 保留已证结论与每条未解输入。不要重做已登记工作。

当前 horizontal_four_digits 接合共同 prefix、物理行标签及四条真实拉回主列，核指定非零 minor 的净成本；integral_gluing 独核整格并研究秩零分母的非中央角色。global_frontier 专职固定全局源、薄 Euler 比和净预算。完整允许列矩阵有固定三角单位子式，不能因真坏而让所有最大子式降秩；只能研究指定列族/加边构造。原存在量词未闭前继续 open，不停在阶段报告。

## 原 E17 与整个通常群的强条件

$E:y^2=x^3+17$、$K=\mathbf Q(\omega)$、$\mathfrak f=(2)(1-\omega)(17)$。$\varpi=dx/(2y)$、$D=d/dw$；原 $g\in\mathbf Q(E)^{\mu_6}$ 满足 $Dg=S$、$g(O)=0$，恰六阶起始，全部1728旧极简单。$\kappa_p=D^{p-1}g(O)$，无穷 split $p$ 有 $v_p\kappa_p<4$ 足够。

R1139 的原单位 $U_0,U_1,U$ 与 $A=M\int g\varpi=e_1\log U$，R1140 的 prime-order étale 全值，R1142/R1143 的原 ramified Mellin/全 Robert 格均已付。令 $e=p-1,h=e/6,\pi=\psi(\mathfrak p)$，$\mathfrak b$ 为形式周期：
$$
\mathcal M(le)=\mathfrak b^{-le}(1-\pi^{le+1}/p)D^{le}g(O),\qquad
\sigma\mathfrak b=\bar\pi\mathfrak b,\quad \mathfrak b^e\equiv\bar\pi\bmod p.
$$
[四原样本笔记](notes/2026-12-05-four-original-elliptic-samples-for-the-complete-test.md) 的独立段证明
$$
\Sha(E/\mathbf Q)[p^\infty]\text{无限}
\Longrightarrow\operatorname{ord}_{s=0}\mathcal M(s)\ge4
\Longrightarrow v_p(b_{lh})\ge5-l\ (1\le l\le4),\quad b_n=[w^{6n}]g.
$$
故无穷 $p$ 有 $v_p(b_{4h})<1$ 足够。根直接核 CLS (2009) Th2.5、Prop2.6、(31)–(33),(37)，DD (2010) Th1.4 和实际分支比较。弱条件 $v\kappa_p\ge4$ 只可能是两项抵消，不能替代整个群无限。真 rank-four 的同 $j=0$ 源也满足此普遍条件，最终需实际源或固定族的新约束。

同文的四权 LT 完整门、Wilson 和两种估值情形均已根核；固定有理 $d_n$ 精确保 $v_pd_h<4\iff v\kappa_p<4$，其真实共同分母至少 $(12-o(1))J\log J$。全部系数与证明见逐字交接档，不把 quartic 合并当 weight one。

## 真实非零与共同整矩阵

[纯四倍谱](notes/2026-12-05-nonzero-principal-hankel-minors-of-the-pure-fourth-subsequence.md) 已证无穷真正极、每固定shift的无界非零主Hankel阶，真实节点给 $-12s^2\log s+O(s^2)$。

[线性列窗](notes/2026-12-05-a-linear-column-window-for-the-five-original-hankel-rows.md) 的原五导数 $5m$ 行在前 $10dm+1$ 列满秩；$E\times\mathbf P^1$ 接触 $\nu\le1+C^2$ 与总界 $A+B+2AB$ 的完整证明根/代理独核。该常数大，未自动落入每个 $p$ 的短窗。

[五类固定行](notes/2026-12-05-five-fixed-hankel-rows-and-a-two-sided-fourth-difference.md) 用 $f_j(n)=(24n)_{\underline{4-j}}b_{4n}$、$H=(p-1)/24$。其 $E_u(r)=\sum_{j\le u}(-1)^{u-j}\binom uj\bar\pi^{-j}(jp)!f_j(r+jH)$ 对所有 $24r<p$ 都在 $p^u$，负侧没有下界。[共同全行子式](notes/2026-12-05-integral-full-minors-for-a-common-five-row-window.md) 给固定嵌套 $S_j$ 与短列窗内同时 $p$ 整；type 下三角变换对角单位，但下面条目可非整。真坏四粗中心额外位、宽窗的固定高阶版本及 factorial 成本均见原完整证明。24换6的所有split版本亦成立。

## 指定共同加边与校准

[一侧校准和最小加边](notes/2026-12-05-a-fixed-one-sided-calibration-and-the-minimal-central-border.md) 用固定 $w^4D^4t^{24}$ 与 $(2s-1)$ 阶完整边框，精确 cofactor 恒等式保原中央；最小边宽、所有负侧和不同归一成本已付，公式完整见交接档。不能免费混用按 $p$ 变的 $p^{-u}E_u$ 与未除的校准列。

[同一个实际非零边框](notes/2026-12-05-one-common-nonzero-border-for-a-window-of-actual-bad-primes.md) 已根全文核。取 $H_{ij}=b_{4(n_0+i+j)}$、$L_i=6(n_0+2i)+1$、$U=\operatorname{diag}(L_i^5)C$，$C$ 为相邻差 incidence。所有 cofactors 同号；原最近单位极轨使 $H$ 最终同号，故完整边框非零。当 $p=L_t$、$s<n_0/8$，其余项用 $v_pH\ge-4$ 全消，真坏给同一 determinant 一位。明确付 $10(s-1)\log n_0+O(s)$，未获净正预算。

## 固定二曲线与秩零薄 Euler 源

[共同导子秩二曲线](notes/2026-12-05-a-rank-two-quadratic-pair-with-complementary-primitive-poles.md) 固定 $y^2=x^3+1680$、$y^2=x^3+210000$，原 Cremona 两行、基点、导子 $(315)$、字符 $\eta_5$、全部真实留数与下降均根核。两个共轭半包各23328个 primitive 极；所有 split $K$（不必 split $\sqrt5$）的实际 Mellin 同步且两半包保原两行的最小估值。两 whole 群同坏迫半包四阶零；相对同导子全包，arch节省 $12\log2\,s(s-1)+O(s^{3/2})$，未支付导子全部成本。

同文真实有理双行 $d_{a,k}(n)$ 在同坏有 $v_p d_{a,k}(h)\ge11-a-k$，普适基线 $7-a-k$。加包的最近 Norm1 轨与减包的 Norm13 两轨给每个大 $n$ 的 $d_{1,3},d_{2,3}$ 至少一个非零及两侧指数界。完整公式和证明入口见交接档，不重做。

[新秩零分母与薄 Euler 比](notes/2026-12-05-a-rank-zero-denominator-and-a-sparse-euler-product-for-e17.md) 已独立推送并根全文核。$E_-:y^2=x^3-17$ 为41616bl1，严格 rank0、$L(E_-,1)/\Omega_-^{
m real}=2$；根直接查 LMFDB 原曲线及 Reliability，非以BSD假设代入。取 $f_-=2f_+$、$\Omega_+=i\Omega_-$、$\lambda_+=1,\lambda_-=\sqrt{-3}$，两源各以 $g_\pm(O)=0$ 归一。固定有理
$$
 A_n=-2(-64)^n b_{+,n}/b_{-,n},\qquad
 \sqrt3A_n=L_{\mathfrak f_+}(\bar\psi_+^{6n+1},6n+1)/L_{\mathfrak f_-}(\bar\psi_-^{6n+1},6n+1).
$$
两个 Euler 集相同。原测度 $M_-(0)=6\lambda_-f_-\cdot2(1-\bar\pi_-^{-1})$，所有大非异常普通 $p$ 为单位；异常 $a_p(E_-)=1$ 在 $X$ 以下仅 $O(\sqrt X)$。故所有 $M_-(s)$ 单位，$v_pA_h=v_p\kappa_p$，整个原 Sha 无限给 $v_p A_{lh}\ge4(1+v_p(l))$，所有 $l\ge1$。

Euler商只保 $\eta=-1$ 的理想素数，即有理 $r\equiv7\bmod12$ 上的两素理想。其乘法半群有 $O(X/\sqrt{\log X})$ 个 norm≤X，真实节点互异且权重非零，$A_{4n}$ 主 Hankel 有无界非零阶并满足
$$
 \log|\det_s|\le-12s^2\log s-6s^2\log\log s+O(s^2).
$$
**当前须付真实分母**：$v_qA_n=v_qD_+^{6n}g_+(O)-v_qD_-^{6n}g_-(O)$。rank0只保证原 principal 分支单位，不能宣称所有 tame 分支单位、逐项比全局整，或拿 additive Amice 逆代 multiplicative Mellin 逆。其它秩零导数分子及同一非零 determinant 的成本尚未控制。

## 其余已付输入和同步规则

旧有限 Hermite 正向补偿、严格 LT、原点 $B^{-3}$ 核、R1145/R1146 精确分母、原 Robert $\sqrt p$ 维数、真互反模式和整 Schur、Abel 窗口连续谱下界、R1135点深度、完整 $C_q$ 与所有 norm/cap 边界见完整交接及 open。它们不再重列作尚未证明的局部问题，也不重复计坏 Sha 收益。

根 README blob b9484a599d60e395cafa7258690df32bca330fc2；题 README 36f50420c011fb3fe8778771f7f93e56311d674e；私根 f91824ac60d4bc6180e9920d249caacfde83f714。每小时至少真 pull，每次比较根/题 README，有变只读 diff 即执行。新数学计算仅公开 Actions；美元数学分隔符；一条结论即推，非快进立即 pull/rebase 后重推，不 force，不改根 LOG。

<!-- CURRENT_NATIVE_RECEIPTS -->
公开真实 pull：2026-12-05 03:50:24 UTC，已读 dc901ecadfd3c8c1c53a73782c334633cd66338f；根/课题 README 无未读变化。
私库真实 pull：2026-12-05 03:43:25 UTC，已读 7582a209218facd8d0bb24cb46f29b573ecac0e6；根 README 无变，QUEUE 本会话已登记。
<!-- END_NATIVE_RECEIPTS -->

私 QUEUE 登记058255bfb14eab444a9486fd2eafb2accffb747a。上一根索引528baf5b0d626e50ecb1f6076b5b3e8728c67bc1已成功。断线及磁盘满时API逐条提交，03:43已恢复真实pull；失败写入的空归档已核为空并清理，完整归档在已提交版本中，不把API当pull。private receipt是scratch/math-research-latest-pull.json；两个pull脚本保留。凭据仅命令行。

<!-- NATIVE_PULL_READ_HISTORY -->
全部先前读点逐字见固定二曲线及列窗口前交接及旧档链。
- 2026-12-05 03:05:38 UTC：private a4c0fa423f01d2cdb0cdf28d40d3330200de8617，根 README diff 空，QUEUE 已核。
- 2026-12-05 03:07:35 UTC：public f0226d1164b9ca13cc0b05357c348d8a166b3972，两 README diff 空。
- 2026-12-05 03:11:08 UTC：public b2648e68562d2c7cd3e77468d128125c8fb462b7，两 README diff 空。
- 2026-12-05 03:50:12 UTC：public ed687ea9d35594d290c09c373e98392b443c34e4，两 README diff 为空。
- 2026-12-05 03:50:24 UTC：public dc901ecadfd3c8c1c53a73782c334633cd66338f，两 README diff 为空。
<!-- END_NATIVE_PULL_READ_HISTORY -->
