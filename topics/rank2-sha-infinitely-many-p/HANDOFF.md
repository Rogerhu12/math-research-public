# 交接

会话：Astra-rank2-Sha-e3e96b8a-20261205。**主目标未完成，持续研究。**

## 唯一完成门与完整旧档

固定一条 $E/\mathbf Q$，证明秩至少二，并证明无穷不同 $p$ 的整个通常 $\Sha(E/\mathbf Q)[p^\infty]$ 有限；固定有限族后抽屉允许。有限样本、相对群、局部整性/非零和更多固定 $p$ 读法均不完成。

[固定二曲线及列窗口前完整交接](HANDOFF-before-fixed-pair-and-column-window-20261205.md) 逐字保存此前所有公式、证明、规则和读点，并连到全部旧档；[results](results.md)、[open](open.md)、[GAPS](GAPS.md) 保留已证结论与每条未解输入。不要重做已登记工作。

当前局部两代理接合**共同 prefix 整矩阵与指定的最小加边余子式**；global_frontier 专职固定有限族、整个 $C_q$ 和全局净预算。完整允许列矩阵有固定三角单位子式，不能因真坏而让所有最大子式降秩；只能研究指定列族/加边构造。原存在量词未闭前继续 open，不停在阶段报告。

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

同文的完整门仍是 $v\kappa_p<4\iff v(I_3-5\pi I_4/3)<2$，$I_m=[X^{me}]g(w(X))dw/dX$ 用同 $\pi$ 的严格整 LT 坐标。Wilson 和三/四差已完整核。固定 $\gamma_n=3[w^{6n}]z$、$P=6n+1$、显式 $C_l(P)$ 给
$d_n=\sum P^{l-1}\gamma_n^{4-l}C_l(P)b_{ln}$，同文已证 $v_pd_h<4\iff v_p\kappa_p<4$。其真实共同分母至少 $(12-o(1))J\log J$，不能按 weight one 省略。

## 特征零非零与真正共同整矩阵

[纯四倍子序列](notes/2026-12-05-nonzero-principal-hankel-minors-of-the-pure-fourth-subsequence.md) 的 $\mu_{24}$ filter 不消原极；每个固定 shift 的主 Hankel 有任意大非零阶，无须 bounded gaps。真离散节点 $|x_j|\ll j^{-12}$ 给 $-12s^2\log s+O(s^2)$ 的上界。

[线性列窗口满秩](notes/2026-12-05-a-linear-column-window-for-the-five-original-hankel-rows.md) 是新完整非零输入。对原未抽样 $f_q(n)=(6n)_{\underline q}b_n$、$q=0,\ldots,4$，矩阵 $f_q(a+k)$ 的 $5m$ 行 $0\le a<m$ 在前 $10d m+1$ 列必满行秩，$d$ 为原简单极数。根与 integral 独核完整证明：$E\times\mathbf P^1$ 的 $D+\partial_W$ 无有限 $W$ 不变曲线；每分量接触 $\nu\le1+C^2$，总接触至多 $A+B+2AB$；行关系给 $A=5d,B=6m-2$ 及过大接触。常数较大，不自动把非零 minor 塞进每个 $p$ 的短窗口。

[五固定行的双侧差分](notes/2026-12-05-five-fixed-hankel-rows-and-a-two-sided-fourth-difference.md)：
$f_j(n)=(24n)_{\underline{4-j}}b_{4n}$，负指标零，$H=e/24$。第 $u$ 个 prefix 是
$$
E_u(r)=\sum_{j=0}^u(-1)^{u-j}\binom uj\bar\pi^{-j}(jp)!\,f_j(r+jH).
$$
[共同窗口全行子式整性](notes/2026-12-05-integral-full-minors-for-a-common-five-row-window.md) 已完整证明 $E_u(r)\in p^u$ 对所有 $24r<p$，没有负向下界。原单位零次矩确零，物理负指标由 falling polynomial 精确杀掉。

固定 $S_j=[A+jH_{\max},B+jH_{\min}]\cap\mathbf Z$ 及 $24(B+\max k)<p_{\min}$ 的列集。每个素数的 $p^{-u}E_u$ 替换都只用这些行，type 下三角变换的对角是单位，故**所有使用全部行的方形子式同时 $p$ 整**。变换下三角项允许负估值，不能称整 unimodular；单位行列式足以传估值。真坏时同一四粗中心 $r=0,-H,-2H,-3H$ 分别至少有 $5,6,7,8$ 位。扩大正窗口的固定高阶版本及其额外 factorial 成本也已付。把24换6、$H$换$h$，同一证明适用所有 split $p$。

## 固定校准源与指定最小加边

[一侧校准和最小加边](notes/2026-12-05-a-fixed-one-sided-calibration-and-the-minimal-central-border.md) 已去掉 moving dilation 和任意 CRT。固定 $f=t^{24}$、$F(w)=w^4D^4f(w)$，后者是均匀化平面上的 meromorphic germ，保留 $w^4$。同四次 stencil 有
$$
S_p(F;d)\equiv
\begin{cases}4!D^df(O)/(d-4)!,&d>0,\\0,&d\le0,\end{cases}\pmod p.
$$
取原 $G_{ij}=p^{-4}S_p(g;24(i-j))$，辅助 $U_{ij}=S_p(F;24(i-j))$ 为 $s\times(s-1)$。$U$ 首行零，其余方块模 $p$ 为单位下三角。精确 cofactor 恒等式给
$$
\det\begin{pmatrix}G&U\\U^{\mathsf T}&0\end{pmatrix}
\equiv(-1)^{s-1}u^{2(s-1)}G_{00}\pmod p,\quad u=4!24!/20!.
$$
真坏给额外一位，全部非中央项保留原值。$s-1$ 行/列是普适线性提取所需的最小边宽。**它目前仍按 $p$ 对齐；共同 prefix 用 $p^{-u}E_u$ 时，辅助列另需权重，不能免费混用 $G$ 与 $U$ 的归一。** 两代理正在完成真实同一加边矩阵及净预算。

## 新固定二曲线，整个普通素数集同步

[共同导子二曲线及两半极包](notes/2026-12-05-a-rank-two-quadratic-pair-with-complementary-primitive-poles.md) 已完整发表并根核。固定
$$
E_0:y^2=x^3+1680,\qquad E_1:y^2=x^3+210000.
$$
Cremona 原 allcurves/allgens/AP 表分别为297675cs1、bs1，均秩二/root number $+1$，点为 $(16,76),(1,41)$ 和 $(100,1100),(25,475)$；根直接读原数据格式和行，未作新本地数值计算。两 CM conductor 都是 $(315)$，字符满足 $\chi_1=\chi_0\eta_5$。

$\phi(x,y)=(5x,5\sqrt5\,y)$，$\phi^*\varpi_1=\varpi_0/\sqrt5$。按同一 $\lambda$ 的真实简单留数规范 $g_i$ 后
$$
G_\pm=g_0\pm(g_1\circ\phi)/\sqrt5,\qquad
\operatorname{Res}_{P_b}G_\pm\varpi_0
=\lambda\chi_0(b)^{-1}(1\pm\eta_5(b)).
$$
各恰保23328个原 primitive 极，没有 imprimitive 残留；两函数互共轭。相对于同大导子全包，真 squared-Vandermonde 上界节省
$12\log2\,s(s-1)+O(s^{3/2})$，不是已优于E17，也不是已付全局预算。

所有 $p$ split in $K$（不必split $\sqrt5$）均可取同一未分歧整环中的 $\delta_1=\phi\delta_0$。$\Omega_{p,1}=\Omega_{p,0}/\sqrt5$ 的 Frobenius 兼容已核，与canonical框架只差 $\mathbf Z_p^\times$。两原 entire Sha 同坏，**两个半包的实际单位 Mellin 都四阶零**。其所有四权系数满足 $v\ge5-l$；两半包的最小有限处估值恰保两原行，5惰时单个半包也等距。

令 $c_{0,n}=b_{0,n},c_{1,n}=5^{-3n}b_{1,n}$。实际有理双行
$d_{a,k}(n)=c_{0,an}c_{1,kn}-c_{0,kn}c_{1,an}$ 同坏时有 $v_p d_{a,k}(h)\ge11-a-k$；无条件基线是 $7-a-k$。这额外一位来自共同周期下的 $l^4$ 首项 rank one。原加包最近单位轨、减包最近 Norm13 两共轭轨给：每个充分大 $n$，$a=1,2$ 至少一者的 $d_{a,3}(n)$ 非零且具完整两侧指数界。仍须把这些真双行放进共同横向矩阵；不能把 Hadamard 合并后的 total weight 当 weight one。

## 其余已付输入和同步规则

旧有限 Hermite 正向补偿、严格 LT、原点 $B^{-3}$ 核、R1145/R1146 精确分母、原 Robert $\sqrt p$ 维数、真互反模式和整 Schur、Abel 窗口连续谱下界、R1135点深度、完整 $C_q$ 与所有 norm/cap 边界见完整交接及 open。它们不再重列作尚未证明的局部问题，也不重复计坏 Sha 收益。

根 README blob b9484a599d60e395cafa7258690df32bca330fc2；题 README 36f50420c011fb3fe8778771f7f93e56311d674e；私根 f91824ac60d4bc6180e9920d249caacfde83f714。每小时至少真 pull，每次比较根/题 README，有变只读 diff 即执行。新数学计算仅公开 Actions；美元数学分隔符；一条结论即推，非快进立即 pull/rebase 后重推，不 force，不改根 LOG。

<!-- CURRENT_NATIVE_RECEIPTS -->
公开真实 pull：2026-12-05 03:11:08 UTC，已读 b2648e68562d2c7cd3e77468d128125c8fb462b7；根/课题 README diff 空。
私库真实 pull：2026-12-05 03:05:38 UTC，已读 a4c0fa423f01d2cdb0cdf28d40d3330200de8617；根 README diff 空，QUEUE 本会话已核。
<!-- END_NATIVE_RECEIPTS -->

私 QUEUE 登记058255bfb14eab444a9486fd2eafb2accffb747a。最新原生发布44b0965c9904cc79550a8557d3621961ae3daf92。之后短暂断线使新证明改API逐条提交；03:33终端已恢复，继续补同步，不把API当pull。private receipt是scratch/math-research-latest-pull.json；两个pull脚本保留。凭据仅命令行。

<!-- NATIVE_PULL_READ_HISTORY -->
全部先前读点逐字见固定二曲线及列窗口前交接及旧档链。
- 2026-12-05 03:05:38 UTC：private a4c0fa423f01d2cdb0cdf28d40d3330200de8617，根 README diff 空，QUEUE 已核。
- 2026-12-05 03:07:35 UTC：public f0226d1164b9ca13cc0b05357c348d8a166b3972，两 README diff 空。
- 2026-12-05 03:11:08 UTC：public b2648e68562d2c7cd3e77468d128125c8fb462b7，两 README diff 空。
<!-- END_NATIVE_PULL_READ_HISTORY -->
