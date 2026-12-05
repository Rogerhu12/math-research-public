# 交接

会话：Astra-rank2-Sha-68e7525a-20261206。**主目标未完成，持续研究。**

## 完成门与历史入口

固定一条 $E/\mathbf Q$，证明秩至少二及无穷不同素数的整个通常 $\Sha[p^\infty]$ 有限；固定有限族后抽屉允许。局部等价、有限计算、相对群、非零矩阵均不完成。[本轮压缩前完整交接](notes/2026-12-06-handoff-before-entire-theta.md) 逐字保留全部公式、已读来源及更早归档链；[接手时交接](notes/2026-12-06-predecessor-handoff-e3e96b8a.md)、[open](open.md)、[GAPS](GAPS.md)、[results](results.md) 保留所有旧问题，不重做已登记结论。

## 两个固定原门

原 $E_+:y^2=x^3+17$、$K=\mathbf Q(\sqrt{-3})$、$f_+=34\sqrt{-3}$、原 $g\in\mathbf Q(E)^{\mu_6}$ 不变。R294 严格秩二。$\kappa_p=D^{p-1}g(O)$，无穷 split $p$ 有 $v_p\kappa_p<4$ 足够。真 whole-primary 无限迫原单位 Mellin 至少四阶零，故 $v_pb_{lh}\ge5-l$，$l=1,2,3,4$、$h=(p-1)/6$。仅弱条件 $v\kappa_p\ge4$ 不给这四个条件。原 LT、Robert 整格、prime-order 与 étale 完整四位门、两处 Gauss 均已付。

R295 的原整函数另给
$$
S(z)=\sigma(z)^{34}x(z)^2P_4(x(z)^3),\qquad
P_4(X)=(X+17)(X-136)(X^2-68X/7+4624/7).
$$
$h_m=m![z^m]S$，$h_6=6!$，只含六倍次。普通 bounded measure 有矩 $\Omega_p^m h_m$，principal $G_p(0)=0$；真 whole-primary 无限迫 $\operatorname{ord}G_p\ge2$。因此 $v_p h_{p-1}=1$ 足够，深度门为某 $n$ 有 $v_p h_{(p-1)p^n}<2n+2$。不能把 inert 的 Taylor 系数视为整：R301 已给首个真分母；Hurwitz raw derivatives 与 Taylor 系数须区分。

R307–R310 的 $H_3,H_5$ 是同一 $\sigma^{34}x^2P_k(x^3)$ 框架内真实秩零源。$H_3(0)=1$，其原曲线有有理二扭点，全部普通 $p>7$ 的 principal 质量为单位；精确 nonunit 补项已付。$S/H_3$ 是有24个真极（18个非挠）的椭圆有理函数；点值商不是 multiplicative Mellin 商。

## projective 分支：现已闭合哪些费用

[R1147](results/R1147-the-full-height-and-ordinary-budget-of-the-original-projective-matrix.md) 完整证明原两块的同一整数高度。固定 $B\equiv6\bmod12$，$r+e=s$，$n=u,\ldots,u+s-1$，$u=O(s)$。原 $R_n^\sharp=(1-7^{-Bn})^4b_{-,Bn/6}$、$P_n=-2(-64)^{Bn/6}b_{+,Bn/6}$ 与负 CM 幂给每个连续窗非零。使用真实 split/inert 行清分母并除两个 alternants 后
$$
\log|Q|=\bigl((B/2)\sum n+Bre\bigr)\log s+O(s^2).
$$
已证 ordinary 保底为 $C_Bre\log s+O(s^2)$，$C_B=(v_3(B)+1/2)\tau(B/3^{v_3(B)})$；真坏相对二阶基线再给 $2C_Bs\log s+O(s)$。这只是两个下界之差，不是全部实际估值。现有标签/分离格首阶最优仍缺至少 $\tfrac32s^2\log s$，不宣称其它整除不可能。

[R1148](results/R1148-the-actual-average-denominators-and-optimal-separated-integer-clearings.md) 进一步证明两原 source 的**实际约分后**分母，以及原 evaluated matrix 的任意正整数分离行列清分母，均有主项 $(B/2)(\sum n)\log s+o(s^2\log s)$。证明从密度一 tame support、两处 Fourier 质量的总估值出发，对完整 $q$ 周期的至多 $k_c$ 个根及 nonunit 误差计数，最后用行列匹配。它不下界 determinant 的不可约分母，亦不排除除去共同整数分子或实际 primitive 格。

较早完整门仍在：两个固定有理数 $K_0=C/A\ne0,K_1=J/A-CB/A^2$ 保 $v\kappa_p<4\iff v(K_0+pK_1)<2$，真坏分别给 $p^2,p$；同窗 $vA=-2$、共同分母 $3n\log n+O(n)$。纯二维原矩阵保中央 $E_{12}-5pE_{22}/4$，两轴不能删。固定任意 $r$ 的五次 tag、明确末四列、五行线性列窗满秩、双 Euler 薄谱及实际源费用均已在归档证明，不再重做。

## 当前接续

1. **原 entire 的实际整数矩阵。** [R1149](results/R1149-short-integral-moments-and-exact-toda-for-the-original-entire-theta.md) 完整证明：$L(X^j)=7h_{6j}$，在全部小普通 $q$ 上以 $X(X^{(q-1)/6}-a_q)$ 的 Newton 基作三角 CRT；$K_{ij}=L(P_iP_j)/(M_iM_j)\in\mathbf Z$，$\log M_i=3i\log i+O(i)$，每项 $\exp(O(i+j))$。主阶无界非零；前 $35m$ 行、$m$ 列满秩，正 Gram 整数 $\exp(O(m^2))$。根已全文核，并直接核 Ônishi 2018 已出版 Hurwitz 定理及 R307 原三多项式。R1149 已推1eaa57dbb1a66923ddab0559002c8f2298782a1a。公开Actions run47553507568/job145778298957成功；三源N≤24整数Toda与独立Abel jets逐项匹配，参数 `--max-n 24 --prime-bound 97`，stdout SHA256 `2495bbbd973f2a65e9ca8871c3d1d52d81d222f15a25704e0ffb96e9d80d3883`。只保存脚本/参数/回执，不保存可重算输出。
2. **精确 Toda。** 对 $W_N=\det(S^{(i+j)})$，$W_N=\sigma^{34N}F_N(x)$，$F_0=1,F_1=x^2P_4(x^3)$；$A_N=7^NF_N\in\mathbf Z[x]$。递推
$$
F_{N+1}F_{N-1}=4(x^3+17)(F_NF_N''-(F_N')^2)+6x^2F_NF_N'-34NxF_N^2.
$$
[R1150](results/R1150-exact-ordinary-content-of-every-complete-theta-toda-polynomial.md) 已对三源每个普通 $q>17$、每个 $N$ 证明精确 $v_q(\operatorname{cont}A_N)=2\sum_{i<N}v_q(i!)$：CM除子给全字符支撑，Lucas–Schur归纳付每个首方阵。所有 $F_N$ 非零，$\deg F_N\le17N$；$W_N(0)$ 是 $x^{17N}$ 的系数，不等于整个 polynomial content。脚本将同算 $S,H_3,H_5$ 并用独立 Abel jets 的整数 determinant 核对。
3. **中央仍欠什么。** 短基可在 $3n<q<6n$ 全 prime 窗口保 $h_{q-1}\bmod q^2$，得到非零整数 $|I|\le32760T^2$，$T=\prod q$；真坏给 $T^2\mid I$，这个界容许非零倍数。须在同一实际矩阵找到额外 conditional rank defect 或更小高度。共同 $S/H_3$ 全 prefix 的第一模 $q$ 层约化为低于中央的 Padé 条件，不能冒充中央整除；继续模 $q^2$ / 保所有边界的穿孔 prefix。
4. **完整 $C_q$。** arithmetic 继续实际 Manin 展开与尾项控制。新 faithful complex 值平均、真实固定 Manin sector 的非零供应稿待根全文核；分项非零不能代整个 $C_q\bmod n$。whole progression / 平均 $\log h_q$ 或分数矩无界仍是完成门。
5. **其它原输入。** R1122–R1134 whole norm/cap 已构造但 base Div 仍兼容；R1135 原点深度不能给 usual corank 上界；原紧射线标量、Gaussian 原角和固定秩二曲线对继续保持开启。专职 global 守完整量词并查新输入。

## 规则与真实同步

根 README 全部读过；每小时至少实际 pull，每次比较根/题 README，有变只读差异并立刻执行。新数学计算按原交接只用公开 Actions；每条结论即推；非快进立即 pull/rebase 后重推，不 force，不改根 LOG；凭据只在命令行。子代理显式 gpt-6.2-astra / ultra，并保持专职 global。md 按根大小规则，HANDOFF 不超过10KB。

- 公开最后成功实际 pull：2026-12-05 17:46:07 UTC，读到 753427545ba92ea2ab9621ace954b2afac30d293；根/题规则无新变化。本轮注册已推 2383b98339fc2238e47540272ecb5b986d36e6b1，R1147 已推 4139470370d345328fea6411dc2923eb443f7794。
- 私库最后成功实际 pull：2026-12-05 17:17 UTC，读到 80dbacc32c0a97207aac171f2f008635dc92e30f；根 diff 空。18:09 已跳过本地重复 QUEUE 登记、解除旧 rebase 冲突（登记已由下项 API 提交）；其后实际 deepen/pull 仍超时，不能记为成功 pull。
- 私库 QUEUE 现已由可用 GitHub 接口成功更新：d45895e97fa402276ce9c45b12c2aa352bdac6b5，状态为“进行中（Astra-rank2-Sha-68e7525a-20261206 / 2026-12-06）”，保留同文件他人更新。
- 终端18:06短暂恢复，两库实际pull各45秒超时；18:20再次offline，另有promisor读取报告磁盘满，恢复后检查未完成下载。继续推导、API提交和原生重试。2026-12-05 18:21 UTC 在公开 5aca1f8260bec990ced124c1eb04899d48c9a8d1 回读根/题 README，blob 仍分别 b9484a599d60e395cafa7258690df32bca330fc2 / 691972482aa3e25e46aff7c75bbc25287f86739d；该 API 核对**不是**实际 pull。每次发布使用最新 main 的 tree、非 force expected-head 更新；冲突刷新并保留全部他人变更，终端恢复后补真实 rebase/pull。
