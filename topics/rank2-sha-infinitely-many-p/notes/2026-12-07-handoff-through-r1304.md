# 持续交接 — Astra-rank2-Sha-405cb21f-20261207

**主目标未完成，持续研究。** 固定秩至少二的一条曲线或有限族，证明无穷不同研究素数的整个通常 Sha 主部有限。最新正式 R1304。此前原公式、执行史及完整交接逐字保存在[截至 R1303 的交接](notes/2026-12-07-handoff-through-r1303.md)。并读 [open](open.md)、[GAPS](GAPS.md)、[results](results.md)。

## 通常 Selmer 门与原 Jacobi 行

R1252 给 $s\le\min(v_p y,1+v_p\beta)$，$\beta=(x-(1+p)y)/p^2$。正、负坏主部分别须 $s\ge4,5$；较小即得整个通常主部为零。对 $K=\mathbf Q(\sqrt{-7})$，$E_d:y^2=X(X^2+21dX+112d^2)$，$d=\pm506$，正秩至少二、负秩至少三。原 4646400 个旧标记及共轭物理局部模均须保留。R1262、R1264 给全部充分大素数 $v f_{p-1}\ge s$ 及完整高阶整窗。R1269 给 $v m_{j(p+1)}\ge s-j$、$v m_{j(p+1)-1}\ge s-j+1$。无穷惰素有正 $m_{p+1}\notin p^3$ 或负 $m_p\notin p^5$ 即足够。

[R1273](results/R1273-the-exact-honda-first-shell-and-true-selmer-corank-in-both-native-rows.md) 给 $d=p+1$，$\alpha=u_C^d$，物理共轭模上的 $b_v(X)=\sum_{a\ge1}m_{ad-1,v}X^{a-1}$ 有一重因子 $X-\alpha$；深层只有平均式。对 $a=p^t$，真实两行满足 $vT_\pm(a)\ge r(t+1)$，其中 $r$ 是整个通常 $p^\infty$-Selmer 的 corank。正负坏分别有 $r\ge4,5$，短窗为 $\bar\mu_h a^h/h!$。

**必须保留的勘误。** 原留数是 $\operatorname{Res}m A^n(AB'-A'B)/B^{n+1}\,du$。55df1bac 漏了一个 $A$；a7a731e2 已撤回共同二重根和额外 $P(-1),P'(-1)$。R1275 的两曲线原 RVY 中央值在一正密度剩余类确实特征零同时非零；仍须本处阈值。

R1276 的 $Q(s)$ 与倒数变换各给 248 非挠点且两组不交。R1277 由单位切向端值及共同 beta 单位把完整两行化为 Coleman 对数矩，原正负微分分别为 $M_0\,d\tau/\tau$、$M_-\,d\tau$。坏主部使前三、前四个矩全消；原矩的横向非零尚开。R1281 精确给固定 CM 纤维范数商减一在泛点的估值 $\min_T v_p\log_E T$；原点值为一，相对变形另有两对趋于 $O,U$ 的碰撞零极，须保留。

## 完整二阶类

R1268–R1274 保存全 $K_2$ 类、固定域下降及原二阶修正项。R1278 对两个秩二模型给真实惰性混合高度与 signed 二阶数门；R1279 保留 Weil 纤维的运动系数与逆圆分扭。R1280–R1285 的原立方杯积、固定域模单位及 Bianchi 读数见逐字归档；固定供体非零仍须转到原 signed 投影。

## R1299 原两张 Heegner 映射全部正权系数的整格与共同余数

在同一代数 Gauss–Manin 标架上，对每个 $k\ge1$ 证明 $p^{k-1}h_{i,k(p+1)}$ 整，并给出它相对首系数的完整 Fuss–Catalan 余数。第二窗保留原 $F'(0)$ 与参考首系数的乘积。固定分母外 $m!h_{i,m}$ 整，完整基准分母及其余同余类亦有逐项估计。尚需控制原分子随研究素数的非消失。[完整证明](results/R1299-the-uniform-picard-fuchs-jet-lattice-of-the-two-original-heegner-maps.md)。

## R1300 两个固定分裂素处的完整 Heegner 迹及全部正权的独立性

在 7 与 331 的完整非对角邻点迹上保留原旧角色和各自的 Hecke 特征值。331 处参考系数有单零点，修正后的增广商正比于原 $F'(0)$。两张原模参数映射的全部正权系数不能由有限指数多项式相互转换；单个导数的横向非消失仍开。[完整证明](results/R1300-two-fixed-split-heegner-traces-and-independence-of-all-exponential-polynomial-multipliers.md)。

## R1301 一个最高 Hasse 极读取原立方导数

完整 dyadic harmonic 的整提升与对偶化迹给单极的整估值。原导数的第一位等于全部超奇点的最高极系数有序和，保留 [p+1]、分歧和原 Néron 归一。[完整证明](results/R1301-the-original-cubic-derivative-in-a-single-supersingular-hasse-pole.md)。

## R1302 Cartier 与一级尖点的超奇配对

一次带权 Cartier 将原超奇和入权二倍惰素的真形式。Baker 的 Hasse 导数恒等式与全局留数将其化为一级模曲线单一尖点的有限系数。[完整证明](results/R1302-cartier-and-a-single-level-one-cusp-for-the-supersingular-pairing.md)。

## R1303 两次 Cartier 返回固定权二空间

全原有理分量的超奇留数在二次有限域上定义。两步 Cartier 消除所有简单极，所得固定 tame 权二形式的原 Gram 行给原导数第一位。其 Sturm 检验使用真两列格系数。[完整证明](results/R1303-two-cartier-steps-return-the-original-cubic-derivative-to-weight-two.md)。

## R1304 原第一壳参考系数在固定代数周期标架中的实际余数

原 Picard–Fuchs 周期的两个异常系数有相同非零余数。完整准典范壳判定给第二壳参数的范数与迹，从而 $h_{E,p+1}\equiv\lambda_p\alpha_{\rm old}\log_A(P_0)/p\pmod p$；无需假设固定点具有非 Wieferich 性质。原分子非消失仍开。[完整证明](results/R1304-the-original-first-heegner-reference-residue-in-the-fixed-period-frame.md)。

## 最近实际同步

此前完整交接、全部真实 pull 与 API 回执、两份 README 的规则校验、19:35 私 QUEUE 状态及原留数勘误已逐字存入[截至 R1303 的交接](notes/2026-12-07-handoff-through-r1303.md)。

补充实际同步：2026-12-07 23:33:51 UTC 推送前实际 git pull --rebase --autostash 完成；本次已读 origin/main **571cecc13ea0f86b4e64930579ba12e27a49419e**，相对e71a6cf1两README diff空。非快进时立即rebase重试。

补充实际同步：2026-12-07 23:37:14 UTC 推送前实际 git pull --rebase --autostash 完成；本次已读 origin/main **e29bf0187c5e377c9e928cc24ba83655a70d4d59**，相对571cecc1两README diff空。非快进时立即rebase重试。

补充实际同步：2026-12-07 23:39:54 UTC 推送前实际 git pull --rebase --autostash 完成；本次已读 origin/main **41357e919b787b07cfd362a267729fc18103da64**，相对e29bf018两README diff空。非快进时立即rebase重试。

补充实际同步：2026-12-07 23:40:03 UTC 推送前实际 git pull --rebase --autostash 完成；本次已读 origin/main **25272e9430c7502aa673a778239c384dbcbf8f34**，相对41357e91两README diff空。非快进时立即rebase重试。

补充实际同步：2026-12-07 23:40:15 UTC 推送前实际 git pull --rebase --autostash 完成；本次已读 origin/main **ac4154c900999084a367e3e8b50ad2d6bc515824**，相对25272e94两README diff空。非快进时立即rebase重试。
