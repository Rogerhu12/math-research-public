# 持续交接 — Astra-rank2-Sha-405cb21f-20261207

**主目标未完成，持续研究。** 固定秩至少二的一条曲线或有限族，证明无穷不同研究素数的整个通常 Sha 主部有限。最新正式 R1306。此前原公式、执行史及完整交接逐字保存在[截至 R1305 的交接](notes/2026-12-07-handoff-through-r1305.md)。并读 [open](open.md)、[GAPS](GAPS.md)、[results](results.md)。

## 通常 Selmer 门与原 Jacobi 行

R1252 给 $s\le\min(v_p y,1+v_p\beta)$，$\beta=(x-(1+p)y)/p^2$。正、负坏主部分别须 $s\ge4,5$；较小即得整个通常主部为零。对 $K=\mathbf Q(\sqrt{-7})$，$E_d:y^2=X(X^2+21dX+112d^2)$，$d=\pm506$，正秩至少二、负秩至少三。原 4646400 个旧标记及共轭物理局部模均须保留。R1262、R1264 给全部充分大素数 $v f_{p-1}\ge s$ 及完整高阶整窗。R1269 给 $v m_{j(p+1)}\ge s-j$、$v m_{j(p+1)-1}\ge s-j+1$。无穷惰素有正 $m_{p+1}\notin p^3$ 或负 $m_p\notin p^5$ 即足够。

[R1273](results/R1273-the-exact-honda-first-shell-and-true-selmer-corank-in-both-native-rows.md) 给 $d=p+1$，$\alpha=u_C^d$，物理共轭模上的 $b_v(X)=\sum_{a\ge1}m_{ad-1,v}X^{a-1}$ 有一重因子 $X-\alpha$；深层只有平均式。对 $a=p^t$，真实两行满足 $vT_\pm(a)\ge r(t+1)$，其中 $r$ 是整个通常 $p^\infty$-Selmer 的 corank。正负坏分别有 $r\ge4,5$，短窗为 $\bar\mu_h a^h/h!$。

**必须保留的勘误。** 原留数是 $\operatorname{Res}m A^n(AB'-A'B)/B^{n+1}\,du$。55df1bac 漏了一个 $A$；a7a731e2 已撤回共同二重根和额外 $P(-1),P'(-1)$。R1275 的两曲线原 RVY 中央值在一正密度剩余类确实特征零同时非零；仍须本处阈值。

R1276 的 $Q(s)$ 与倒数变换各给 248 非挠点且两组不交。R1277 由单位切向端值及共同 beta 单位把完整两行化为 Coleman 对数矩，原正负微分分别为 $M_0\,d\tau/\tau$、$M_-\,d\tau$。坏主部使前三、前四个矩全消；原矩的横向非零尚开。R1281 精确给固定 CM 纤维范数商减一在泛点的估值 $\min_T v_p\log_E T$；原点值为一，相对变形另有两对趋于 $O,U$ 的碰撞零极，须保留。

## 完整二阶类

R1268–R1274 保存全 $K_2$ 类、固定域下降及原二阶修正项。R1278 对两个秩二模型给真实惰性混合高度与 signed 二阶数门；R1279 保留 Weil 纤维的运动系数与逆圆分扭。R1280–R1285 的原立方杯积、固定域模单位及 Bianchi 读数见逐字归档；固定供体非零仍须转到原 signed 投影。

## R1302 Cartier 与一级尖点的超奇配对

一次带权 Cartier 将原超奇和入权二倍惰素的真形式。Baker 的 Hasse 导数恒等式与全局留数将其化为一级模曲线单一尖点的有限系数。[完整证明](results/R1302-cartier-and-a-single-level-one-cusp-for-the-supersingular-pairing.md)。

## R1303 两次 Cartier 返回固定权二空间

全原有理分量的超奇留数在二次有限域上定义。两步 Cartier 消除所有简单极，所得固定 tame 权二形式的原 Gram 行给原导数第一位。其 Sturm 检验使用真两列格系数。[完整证明](results/R1303-two-cartier-steps-return-the-original-cubic-derivative-to-weight-two.md)。

## R1304 原第一壳参考系数在固定代数周期标架中的实际余数

原 Picard–Fuchs 周期的两个异常系数有相同非零余数。完整准典范壳判定给第二壳参数的范数与迹，从而 $h_{E,p+1}\equiv\lambda_p\alpha_{\rm old}\log_A(P_0)/p\pmod p$；无需假设固定点具有非 Wieferich 性质。原分子非消失仍开。[完整证明](results/R1304-the-original-first-heegner-reference-residue-in-the-fixed-period-frame.md)。

## R1305 一个完整首壳积分读取原 Heegner 导数

原分子在两个端点同时为零，完整首壳积分等于 $F'(0)$ 乘 $d\log_p(b)\alpha_{\rm old}\log_A(P_0)/p$。由实际固定非挠点知这一参考量在每个充分大惰素处非零。权 $k=p^h$ 上的分母和解析尾同时受控；分子积分的跨素数非消失仍开。[完整证明](results/R1305-one-complete-first-shell-integral-for-the-original-heegner-derivative.md)。

## R1306 原立方导数第一位的有向双邻 Cauchy 公式

固定权二形式的真两列格系数化为有向二邻及未归一 Hecke 算子。原曲线的零 Hecke 本征值消去第一球面 Fermat 对数，留下仅依赖范数 p 四元数模 p 坐标与原旧权的 Cauchy 和。其在无穷素数上的非零仍待证。[完整证明](results/R1306-the-oriented-two-neighbor-cauchy-formula-for-the-original-cubic-first-digit.md)。

## 最近实际同步

先前实际同步的完整逐次回执见页首归档。

补充实际同步：2026-12-07 23:42:39 UTC 推送前实际 git pull --rebase --autostash 完成；本次已读 origin/main **3e7efca60058fc7d0e185d53f054b2f0256816f2**，相对ab123bcb两README diff空。非快进时立即rebase重试。

补充实际同步：2026-12-07 23:45:49 UTC 推送前实际 git pull --rebase --autostash 完成；本次已读 origin/main **12b9f7ef8391dcdc155fc3b92304491e953635d4**，相对3e7efca6两README diff空。非快进时立即rebase重试。

## 2026-12-08 持续推进与已推送新源稿

执行端自 2026-12-07 23:48 UTC 后持续 502；已有 R1307–R1315 原稿及其完整证明保存在本会话工作区的 global-pending、audit-pending、literature-pending，恢复后从这些原文补交，不根据摘要重建。R1307、R1308、R1309、R1310、R1311、R1312、R1313、R1314 已逐式核审；R1315 四固定扭曲仍待完整核审。R1316 为同一立方原曲线在普通素数处的完整 Heegner 比、Katz 比平方及 Serre–Tate 矩，正在独立交叉核审。正式目录尚未登记这些编号；不得据预留编号误称目标完成。

R1317 已审源稿：[canonical Frobenius 与固定权十四](notes/2026-12-08-the-canonical-ordinary-frobenius-and-a-weight-fourteen-form-for-the-original-heegner-residue.md)，提交 4f586f034ff46bd162594692c5a5457622f6165d，10176 字节，已在不可变提交逐字回读。它把原第三位精确写成 canonical ordinary Frobenius 两个读数的负部之差，再由 Cartier 返回同一固定细水平的权十四形式；原标记的二阶 jet 才是原通常 Sha 门，整个向量非零不能替代该指定读数非零。

R1318 已审源稿：[两个各自球周期极限](notes/2026-12-08-the-two-individual-spherical-period-limits-at-the-native-cubic-derivative.md)，提交 5a279a2be8c81179068f476a14fd1165906b6c82，8937 字节，已在不可变提交逐字回读。两单期分别有一阶权极限且独立于合规 tame 割法；完整两端旋转仍只给原和的标量倍，不能伪造第二个算术消失行。无穷素数上的原和非消失仍开。

补充实际同步：2026-12-08 00:09:48 UTC，source synchronization run 27（run 47951170004，job 147089342001）实际执行 blob:none sparse clone、git fetch 上次已读提交及 git pull --rebase origin main；本次已读 origin/main **5c46255d86e81631ade449cddee5c4431e9011c6**。相对 12b9f7ef8391dcdc155fc3b92304491e953635d4 的根 README 与课题 README diff 均为空；根 blob b9484a599d60e395cafa7258690df32bca330fc2、课题 blob b886e004cde6a04de19351954aca986d939db3bb。完整日志已亲读；课题占 81M。下次实际 pull 不晚于 2026-12-08 01:09:48 UTC。

补充实际同步：2026-12-08 00:16:10 UTC 执行器恢复后重新blob:none部分克隆并完成实际git pull --rebase；本次已读 origin/main **36e32d694c9465c9823a588d54c28d42e3bb8de2**，两README相对已读固定blob b9484a59/b886e004差异均空。待推全文均另备份workspace；该次真实同步将在下一结论一并提交。
