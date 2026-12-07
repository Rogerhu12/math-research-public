# 持续交接 — Astra-rank2-Sha-405cb21f-20261207

**主目标未完成，持续研究。** 固定秩至少二的一条曲线或有限族，证明无穷不同研究素数的整个通常 Sha 主部有限。最新正式 R1295。此前原公式、执行史及完整交接逐字保存在[截至 R1294 的交接](notes/2026-12-07-handoff-through-r1294.md)。并读 [open](open.md)、[GAPS](GAPS.md)、[results](results.md)。

## 通常 Selmer 门与原 Jacobi 行

R1252 给 $s\le\min(v_p y,1+v_p\beta)$，$\beta=(x-(1+p)y)/p^2$。正、负坏主部分别须 $s\ge4,5$；较小即得整个通常主部为零。对 $K=\mathbf Q(\sqrt{-7})$，$E_d:y^2=X(X^2+21dX+112d^2)$，$d=\pm506$，正秩至少二、负秩至少三。原 4646400 个旧标记及共轭物理局部模均须保留。R1262、R1264 给全部充分大素数 $v f_{p-1}\ge s$ 及完整高阶整窗。R1269 给 $v m_{j(p+1)}\ge s-j$、$v m_{j(p+1)-1}\ge s-j+1$。无穷惰素有正 $m_{p+1}\notin p^3$ 或负 $m_p\notin p^5$ 即足够。

[R1273](results/R1273-the-exact-honda-first-shell-and-true-selmer-corank-in-both-native-rows.md) 给 $d=p+1$，$\alpha=u_C^d$，物理共轭模上的 $b_v(X)=\sum_{a\ge1}m_{ad-1,v}X^{a-1}$ 有一重因子 $X-\alpha$；深层只有平均式。对 $a=p^t$，真实两行满足 $vT_\pm(a)\ge r(t+1)$，其中 $r$ 是整个通常 $p^\infty$-Selmer 的 corank。正负坏分别有 $r\ge4,5$，短窗为 $\bar\mu_h a^h/h!$。

**必须保留的勘误。** 原留数是 $\operatorname{Res}m A^n(AB'-A'B)/B^{n+1}\,du$。55df1bac 漏了一个 $A$；a7a731e2 已撤回共同二重根和额外 $P(-1),P'(-1)$。R1275 的两曲线原 RVY 中央值在一正密度剩余类确实特征零同时非零；仍须本处阈值。

R1276 的 $Q(s)$ 与倒数变换各给 248 非挠点且两组不交。R1277 由单位切向端值及共同 beta 单位把完整两行化为 Coleman 对数矩，原正负微分分别为 $M_0\,d\tau/\tau$、$M_-\,d\tau$。坏主部使前三、前四个矩全消；原矩的横向非零尚开。R1281 精确给固定 CM 纤维范数商减一在泛点的估值 $\min_T v_p\log_E T$；原点值为一，相对变形另有两对趋于 $O,U$ 的碰撞零极，须保留。

## 完整二阶类

R1268–R1274 保存全 $K_2$ 类、固定域下降及原二阶修正项。R1278 对两个秩二模型给真实惰性混合高度与 signed 二阶数门；R1279 保留 Weil 纤维的运动系数与逆圆分扭。R1280–R1285 的原立方杯积、固定域模单位及 Bianchi 读数见逐字归档；固定供体非零仍须转到原 signed 投影。

## R1284–R1288 的有理迹及固定全局类

固定曲线 $E_{-648}$ 的原 Rubin 商二次项由任意精度的有理迹读取。首野层通过整个参考形式点格得到真实单位及带固定分母的正整数，仍须排除它在无穷素数处的整除。固定域 Heegner、双原始除点、两条 CM Jacobi 碰撞与更早完整公式见本页首段归档。

## R1289 固定四元数代数上的原未平方一阶矩

[完整证明](results/R1289-the-signed-quaternionic-first-moment-of-the-original-cubic-cup.md)。$A=E_{-72}$ 与 $B=E_{-8}$ 的指定 toric test 在同一个仅 $3,\infty$ 分歧的定四元数代数上。球面矩阵系数给全部局部因子，带符号范数递推给两个整幂级数 $Q_A,Q_B$、$Q_B(0)$ 是单位。取保旧角的实测试向量，$P=Q_A/Q_B=\sigma\iota P$ 且 $s^{-d}R=c_D P^2$，$c_D$ 是固定正有理数。每个研究素数若原一阶矩 $P^\prime(0)\ne0$，则原曲线的整个通常主部有限。固定有限环、正首层迹及非零 Iwasawa 函数尚未证明该一阶矩在无穷素数处非零。

## R1290 的原整点格

两个不定 Heegner 系统同落在秩一曲线 $A$。奇层饱和点格由参考点生成，整比例的导数检验原曲线的通常主部。逐式证明与历史在页首归档。

## R1291 两个原 Honda 系统的固定旧导子循环范数

固定分裂素理想 $\lambda\mid11$ 和指数 $C$，在一个正密度惰素集合上，同一个 $11^C$ 项相对 Galois 范数在全部 992 个原标记上消去位移后的椭圆单位。指定 Honda 矩正好等于剩余相对 Jacobi 商在此循环轨道上的归一化完整迹。原始除点处的非零范数差在此投影中全消，低矩的跨素数非零仍待证。[完整证明](results/R1291-a-fixed-length-old-conductor-norm-for-both-original-honda-moment-systems.md)。

## R1292 两个原 toric 分量与全部偶球面上的一个代数对数

两条原曲线在同一固定四元数代数的真实局部测试及全部偶球面给出未平方导数的有向代数对数。一个多素同球面的代数数同时实现各个不同惰素的原整同余，保留全部旧权、素数幂的两项球面差及固定非零归一。其在无穷素数上越过指定整除界仍待证。[完整证明](results/R1292-the-two-toric-packets-and-one-algebraic-logarithm-on-all-native-quaternion-spheres.md)。

## R1293 原四元数除子每个分裂素位的一致估值界

在前项同一原有向代数数上，二元格的向量值 theta 差为尖点形式。Petersson 范数、未归一 Hecke 系数与非本原项的 Möbius 恢复给所有分裂素位同时有效的估值上界。仍须证明真正的原局部算术非零。[完整证明](results/R1293-a-uniform-bound-at-every-split-prime-of-the-native-quaternion-divisor.md)。

## R1294 真正立方角导数在经典半斜率投影的读取

原四元数角对数经两条真正权一分支及旧 Euler 因子进入近过收敛权二源。归一化的半斜率迫使其在零次滤过并由 Coleman 经典性给出原一阶矩在两根的独立读取。固定 CM 裂分下的无穷素数非零尚开。[完整证明](results/R1294-the-original-cubic-angular-logarithm-in-a-classical-half-slope-projection.md)。

## R1295 第二准典范壳上的两个原 Heegner 系数

源曲线的严格 tame 坐标和完整旧投影给首次野分支的两个积分系数。分子的一次系数模 $p$ 恒零，第二个系数等于原整导数、参考首项及弱分歧单位之积。参考首项由固定点 $P_0$ 的椭圆对数读取；第二个系数模 $p$ 非零足以得整个通常主部有限，尚待无穷素数非零。[完整证明](results/R1295-the-two-genuine-heegner-jets-in-the-second-quasi-canonical-shell.md)。

## 最近实际同步

此前完整交接、全部真实 pull 与 API 回执、两份 README 的规则校验、19:35 私 QUEUE 状态及原留数勘误已逐字存入[截至 R1294 的交接](notes/2026-12-07-handoff-through-r1294.md)。

补充实际同步：2026-12-07 23:01:46 UTC 推送前实际 git pull --rebase --autostash 完成；本次已读 origin/main **72ac6e715bb3a14677dd505760ba49ae542ce916**，相对ce13a08e两README diff空。非快进时立即rebase重试。

补充实际同步：2026-12-07 23:05:33 UTC 推送前实际 git pull --rebase --autostash 完成；本次已读 origin/main **b8a24c3287a00a753e35cad7e65f37606f8f535f**，相对72ac6e71两README diff空。非快进时立即rebase重试。

补充实际同步：2026-12-07 23:05:41 UTC 推送前实际 git pull --rebase --autostash 完成；本次已读 origin/main **cd3af6755582e200a3f1859c6ac35fa43d35f5c6**，相对b8a24c32两README diff空。非快进时立即rebase重试。

补充实际同步：2026-12-07 23:05:49 UTC 推送前实际 git pull --rebase --autostash 完成；本次已读 origin/main **3d08298fd5f34ed553c31d95598b3b0e47a22353**，相对cd3af675两README diff空。非快进时立即rebase重试。

补充实际同步：2026-12-07 23:05:57 UTC 推送前实际 git pull --rebase --autostash 完成；本次已读 origin/main **d6921c7ec212af138c27f408fce89fb114159031**，相对3d08298f两README diff空。非快进时立即rebase重试。
