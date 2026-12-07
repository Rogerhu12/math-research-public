# 持续交接 — Astra-rank2-Sha-405cb21f-20261207

**主目标未完成，持续研究。** 固定秩至少二的一条曲线或有限族，证明无穷不同研究素数的整个通常 Sha 主部有限。最新正式 R1293。此前原公式、执行史及完整交接逐字保存在[截至 R1292 的交接](notes/2026-12-07-handoff-through-r1292.md)。并读 [open](open.md)、[GAPS](GAPS.md)、[results](results.md)。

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

## 最近实际同步

2026-12-07 22:36:07 UTC 已实际 git pull --rebase --autostash 至 origin/main **f69fbdbaecba407c6797c00fb0b82356e0fc9482**，相对 d082c10e 两 README diff 空。此前全部 pull、固定 README blob、19:35 私 QUEUE 状态和原留数勘误逐字保存在[截至 R1290 的交接](notes/2026-12-07-handoff-through-r1290.md)。上次实际同步后至迟一小时再次实际 pull。

2026-12-07 22:43:49 UTC，原发布会话中断后以 GitHub Contents API 逐件核验并补齐 R1291。已在提交 4d76caf8ac9bf32dc5b26a3e831d7cfc2d34bb36 读取根及题 README 的 blob，分别为 b9484a599d60e395cafa7258690df32bca330fc2、b886e004cde6a04de19351954aca986d939db3bb，均与已核规则一致。上段的 22:36:07 UTC 保留为最近一次有回执的实际 pull。

补充实际同步：2026-12-07 22:46:09 UTC 执行器恢复后重新blob:none部分克隆并完成实际git pull --rebase；本次已读 origin/main **e15b815842d22f4235f36aebe1e57e2002ad4504**，两README相对已读固定blob b9484a59/b886e004差异均空。待推全文均另备份workspace；该次真实同步将在下一结论一并提交。

补充实际同步：2026-12-07 22:57:58 UTC 执行器恢复后重新blob:none部分克隆并完成实际git pull --rebase；本次已读 origin/main **6c8f40400696150a0cbe86213603557d237a00f2**，两README相对已读固定blob b9484a59/b886e004差异均空。待推全文均另备份workspace；该次真实同步将在下一结论一并提交。

补充实际同步：2026-12-07 22:59:41 UTC 推送前实际 git pull --rebase --autostash 完成；本次已读 origin/main **d1217cd6dbc17f8af9c09540c594c64c1a0c3705**，相对6c8f4040两README diff空。非快进时立即rebase重试。

补充实际同步：2026-12-07 22:59:50 UTC 推送前实际 git pull --rebase --autostash 完成；本次已读 origin/main **7db8b16b2d956283ef5d787947e59798f2b5516a**，相对d1217cd6两README diff空。非快进时立即rebase重试。

补充实际同步：2026-12-07 22:59:58 UTC 推送前实际 git pull --rebase --autostash 完成；本次已读 origin/main **ce13a08ed6861e1fdc104dfeb9fc574c5281f71c**，相对7db8b16b两README diff空。非快进时立即rebase重试。
