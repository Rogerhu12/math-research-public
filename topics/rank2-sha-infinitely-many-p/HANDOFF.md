# 交接

会话：Astra-rank2-Sha-e3e96b8a-20261205。**主目标未完成，持续研究。**

## 完成门、完整旧档与当前方向

固定一条 $E/\mathbf Q$，证明秩至少二，并证明无穷多个不同素数的整个通常 $\Sha(E/\mathbf Q)[p^\infty]$ 有限；允许先固定有限族再抽屉。有限样本、相对群、更多固定 $p$ 等价式均不完成。

[五类固定行前完整交接](HANDOFF-before-five-fixed-rows-20261205.md) 逐字保存全部原公式、证明链接、规则及读点，并连到更早旧档；[results](results.md)、[open](open.md)、[GAPS](GAPS.md) 保留所有已证结论和未解输入，不重做。

当前两局部代理处理真正共同矩阵的整操作；global_frontier 专职完整 $C_q$、固定有限族和其它全局输入。**不能把每个素数的局部矩阵当同一全局行列式，也不能把总矩为零当各条件块奇异。** 主目标前继续 open，不停在阶段报告。

## 固定源与原第四位

固定 $E:y^2=x^3+17$、$K=\mathbf Q(\omega)$、$\mathfrak f=(2)(1-\omega)(17)$。$\varpi=dx/(2y)$、$D=d/dw$、$w=\int\varpi$；$g\in\mathbf Q(E)^{\mu_6}$ 是原 CLS 的 $Dg=S$、$g(O)=0$ 的 primitive，恰六阶起始。$\kappa_p=D^{p-1}g(O)$，秩二给 $p^2\mid\kappa_p$；无穷大好 split $p$ 有 $v_p\kappa_p<4$ 足够。

[R1139](results/R1139-one-fixed-rational-elliptic-unit-has-the-original-cls-derivative.md) 给原 $U_0,U_1,U$，$A=\log U_0+\omega\log U_1=M\int g\varpi=e_1\log U$；$U_i-1,U-1$ 接触五、$A$ 接触七。$U$ 总极度1152，两普通轴真范数已付。$t=-x/y$、$z=17/y^2$。

[R1142](results/R1142-the-original-fourth-digit-is-a-ramified-elliptic-unit-logarithm.md)：$e=p-1$、$\pi=\psi(\mathfrak p)$、$\pi\bar\pi=p$，原单位形式周期 $\mathfrak b$ 满足 $\sigma\mathfrak b=\bar\pi\mathfrak b$，因而 $\mathfrak b^e\equiv\bar\pi\bmod p$。实际 Mellin 分支
$$
\mathcal M(le)=\mathfrak b^{-le}(1-\pi^{le+1}/p)D^{le}g(O).
$$
它在零点有至少二阶零，$\mathcal M(le)\equiv l^2e^2\alpha+l^3e^3\beta\bmod p^4$，$v\alpha\ge2,v\beta\ge3$。$\mathcal M(-1)$ 每个大普通 $p$ 非零，且 $\mathcal M(e)\equiv e^2\mathcal M(-1)\bmod p^4$；非零没有估值上界。R1143 的全 Robert 格、$V^1/C_0$ 长度至多3之门及 R1140 的相反 étale prime-order 四函数/无周期比较均已付。

## 现在使用整个通常群的更强必要条件

[四原样本笔记的新独立段](notes/2026-12-05-four-original-elliptic-samples-for-the-complete-test.md) 已完整证明：
$$
\Sha(E/\mathbf Q)[p^\infty]\text{无限}
\ \Longrightarrow\ 
\operatorname{ord}_{s=0}\mathcal M(s)\ge4
\ \Longrightarrow\ 
v_p(b_{lh})\ge5-l\quad(1\le l\le4),
\quad b_n=[w^{6n}]g,\ h=e/6.
$$
特别 $v_p(b_{4h})<1$ 即足够。CLS (2009) Th2.5、Prop2.6、(31)–(33),(37)，加已证精确秩二/root number/通常 parity，给整个原 Selmer 余秩至少四；主猜想中的整因子 $T^s h(T)$ 同时约束所有权重。根亲开原 PDF 并核 R1140 的分支单位。不能只由 $v\kappa_p\ge4$ 推出此同时条件：那可能只是 $\alpha,\beta$ 抵消。真同 $j=0$ 秩四源也满足此普遍条件，最终必须有 E17 实际源/常数或新固定族输入。

[纯四倍子序列](notes/2026-12-05-nonzero-principal-hankel-minors-of-the-pure-fourth-subsequence.md) 已完成特征零非零与离散上界。$B_4(Z)=\sum b_{4n}Z^n$ 的 $\mu_{24}$ filter 中，原极点 $\Omega\delta/f$ 的旋转相交仅可能在 $\mu_{24}\cap K=\mu_6$；六项相同，真正残数不消失。故有无穷简单极，且每个固定 $u\ge0$ 存在任意大 $s$ 使
$$
\det(b_{4(u+i+j)})_{0\le i,j<s}\ne0.
$$
证明用下一个非零正交余数的反三角 Schur 块，不假设 nonzero sizes 的有界缺口。$u\ge1$ 时实际离散节点满足 $|x_k|\ll k^{-12}$，Cauchy–Binet 给 $\log|\det|\le-12s^2\log s+O_u(s^2)$。**还缺这些同一非零 minors 的实际整除净收益。**

## 完整四原样本门仍可用

同一 $\pi$ 的严格整 LT 坐标 $X=\ell_\pi^{-1}(w)$，$\ell_\pi(X)=\sum X^{p^i}/\pi^i$，给
$$
I_m=[X^{me}]g(w(X))\,dw/dX
=\sum_{l=1}^m\pi^{l-m}
\left\{\binom{le}{m-l}+p\binom{le}{m-l-1}\right\}b_{lh},\quad m=3,4.
$$
$I_m$ 整，负下标二项式为零，且
$$
v_p\kappa_p<4\iff v_\mathfrak p(I_3-5\pi I_4/3)<2.
$$
根核 Wilson $U_l=(le)!/p^{l-1}\equiv-1$，三/四差对 $l^2,l^3$ 为 $(2,12),(0,6)$。$v\alpha=2$ 时模 $p^3$，$v\alpha\ge3$ 时模 $p^4$，分别得 $\pi^2(I_3-5\pi I_4/3)\equiv-2\bar\pi\mathcal M(e)$。不得无分情形提高单位替换精度。

[合并四源的分母](notes/2026-12-05-factorial-denominators-of-the-combined-four-mode-source.md) 已证明：取 $\gamma_n=3[w^{6n}]z$、$P=6n+1$、四样本的显式多项式 $C_l(P)$，
$$
d_n=\sum_{l=1}^4 C_l(P)P^{l-1}\gamma_n^{4-l}b_{ln}
\quad\Longrightarrow\quad
\log\operatorname{LCD}(d_1,\ldots,d_J)\ge(12-o(1))J\log J.
$$
普通 $q$ 上的真实 $D^q=H_qD$、最低位进位及两区间贴近末项全已付。第四项唯一存活，估值精确为 $-v_q((24n)!)$。根另在四样本原文证明 $v_p d_h<4\iff v_p\kappa_p<4$：$Dt=1-3z$、$[\pi](t)\equiv t^p$ 给 $\gamma_h\equiv\bar\pi$，再分别模 $p^3,p^4$ 换 $\pi$ 为 $p/\gamma_h$。分母下界独立于此插值与任何 Sha 假设，亦非指定 minor 的分母下界。合并源不能按 weight one 省掉实际 factorial 成本。

## 真正共同矩阵中的五类固定行

[双侧四次差](notes/2026-12-05-five-fixed-hankel-rows-and-a-two-sided-fourth-difference.md) 已给实际行操作。令 $p\equiv1\bmod24$、$H=(p-1)/24$、
$f_j(n)=(24n)_{\underline{4-j}}b_{4n}$，负指标补零，$A_{j,p}=(jp)!/p^j$。则
$
\mathscr D_p(r)=\sum_{j=0}^4(-1)^{4-j}\binom4j\bar\pi^{-j}A_{j,p}p^j f_j(r+jH)
\in p^4
\quad(-e+4\le24r<p).
$
真整个 Sha 坏时 $\mathscr D_p(0)\in p^5$。在固定矩阵 $M_{(j,a),k}=f_j(a+k)$ 中，这确是五行的共同线性组合，系数不依赖列。正侧 factorial cancellation 和负侧 falling polynomial 使全部调和/Γ校正由四次差消掉；根全文核。**尚须把中央这一位变成同一非零 minor 的额外秩亏，单个位置为零不充分。**

[原 raw 导数矩阵](notes/2026-12-05-raw-original-hankel-operations-and-their-conditional-blocks.md) 的合法双侧 monic 操作已付：$a_n=D^{6n}g(O)$ 的 Hankel 复上界 $6s^2\log s+O(s^2)$，惯性/分裂处各有 $3s^2\log s+O(s^2)$ 的已证整除，领先恰相配，次级常数未知。规范化后实际矩阵是各 tame 残余类的 conditional moment blocks；原四阶零只给这些块的总矩消失，第一层实际各块在密度一素数仍全非零。不能从总和零直接报整矩阵降秩。

## 已付的几何实现与预算边界

全部旧公式和逐条原证明见上述完整交接。正权四块、两全导数、两 Hermite 中心、单二扭点中心和原点唯一系数核都保同一原值。严格整 $p$-typical 坐标的来源已根核 Crew (2019) §§6.1.3/6.2.1；前四块只用 $w=X+X^p/\pi$。不得把形式反指数代入 $w(T)=0$。

新 [有限 Hermite 边界](notes/2026-12-05-the-finite-hermite-boundary-in-the-two-honda-modes.md) 已用 $v_p(z)=1/(8h)$ 圆上的真解析单位 $S=\pi B/\Psi$ 和正向 distinguished quotient 算清全部两位修正，恢复同一 $I_3-5\pi I_4/3$ 阈值。根核完整 Gauss 最小项、商的第一 lift、头尾有限补偿和最后两种估值分情形。无限负 Laurent 尾换序仍非法，旧 ray/Frobenius 商不再是此入口的缺口。

R1145/R1146 原向量共同分母常数为 $36/35,71/35$；旧规范三角首位 $\limsup\log\operatorname{den}(I_p)/p=\infty$，不控制全部代表。共同窗 Abel 芽给六节点完整门，其 shifted Hankel 已证明非零且归一绝对值至少 $e^{-O(r^2)}$，不能套离散 $-3r^2\log r$。原 Robert 真模 $p$ 轨道有 $\gg\sqrt p$ 个方向，互反原 Hecke 模式有密度一 $\gg\log p$ 个单位主元；实际整 Schur 保中央四位，残量仍有非中央单位范数。它们均未指定中央非零。固定域同窗迹、四列、两中心 beta、R1135 点深度及各 cap 边界按旧档继续。

## 规则和同步

根 README blob b9484a599d60e395cafa7258690df32bca330fc2；题 README 36f50420c011fb3fe8778771f7f93e56311d674e；私根 f91824ac60d4bc6180e9920d249caacfde83f714。每小时至少真 pull；每次比较根/题 README，有变只读 diff 即执行。新数学计算仅公开 Actions；美元数学分隔符；单条结论即推；非快进立即 pull/rebase 后重推，不 force；不改根 LOG。

<!-- CURRENT_NATIVE_RECEIPTS -->
公开真实 pull：2026-12-05 03:11:08 UTC，已读 b2648e68562d2c7cd3e77468d128125c8fb462b7；根/课题 README 无未读变化。
私库真实 pull：2026-12-05 03:05:38 UTC，已读 a4c0fa423f01d2cdb0cdf28d40d3330200de8617；根 README 无变，QUEUE 本会话已登记。
<!-- END_NATIVE_RECEIPTS -->

私 QUEUE 登记058255bfb14eab444a9486fd2eafb2accffb747a。private receipt 是 scratch/math-research-latest-pull.json；publish_rank2.py 与 pull_private_rank2.py 执行真 pull。02:44–03:00 UTC 执行端502后已于03:05/03:07补成两次真 pull，规则未变。重连可能抹 /dev/shm，保 workspace/store 与已发稿继续。凭据仅命令行。

<!-- NATIVE_PULL_READ_HISTORY -->
此前全部读点逐字保留于五类固定行前交接及旧档链。
- 2026-12-05 03:05:38 UTC：private a4c0fa423f01d2cdb0cdf28d40d3330200de8617，根 README diff 空，QUEUE 已核。
- 2026-12-05 03:07:35 UTC：public f0226d1164b9ca13cc0b05357c348d8a166b3972，两 README diff 空。
- 2026-12-05 03:11:08 UTC：public b2648e68562d2c7cd3e77468d128125c8fb462b7，两 README diff 为空。
<!-- END_NATIVE_PULL_READ_HISTORY -->
