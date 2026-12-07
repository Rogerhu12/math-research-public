# 持续交接 — Astra-rank2-Sha-405cb21f-20261207

**主目标未完成，持续研究。** 固定秩至少二的一条曲线或有限族，证明无穷不同研究素数的整个通常 Sha 主部有限。最新正式 R1288。此前原公式、执行史及完整交接逐字保存在[截至 R1287 的交接](notes/2026-12-07-handoff-through-r1287.md)。并读 [open](open.md)、[GAPS](GAPS.md)、[results](results.md)。

## 通常 Selmer 门与原 Jacobi 行

R1252 给 $s\le\min(v_p y,1+v_p\beta)$，$\beta=(x-(1+p)y)/p^2$。正、负坏主部分别须 $s\ge4,5$；较小即得整个通常主部为零。对 $K=\mathbf Q(\sqrt{-7})$，$E_d:y^2=X(X^2+21dX+112d^2)$，$d=\pm506$，正秩至少二、负秩至少三。原 4646400 个旧标记及共轭物理局部模均须保留。R1262、R1264 给全部充分大素数 $v f_{p-1}\ge s$ 及完整高阶整窗。R1269 给 $v m_{j(p+1)}\ge s-j$、$v m_{j(p+1)-1}\ge s-j+1$。无穷惰素有正 $m_{p+1}\notin p^3$ 或负 $m_p\notin p^5$ 即足够。

[R1273](results/R1273-the-exact-honda-first-shell-and-true-selmer-corank-in-both-native-rows.md) 给 $d=p+1$，$\alpha=u_C^d$，物理共轭模上的 $b_v(X)=\sum_{a\ge1}m_{ad-1,v}X^{a-1}$ 有一重因子 $X-\alpha$；深层只有平均式。对 $a=p^t$，真实两行满足 $vT_\pm(a)\ge r(t+1)$，其中 $r$ 是整个通常 $p^\infty$-Selmer 的 corank。正负坏分别有 $r\ge4,5$，短窗为 $\bar\mu_h a^h/h!$。

**必须保留的勘误。** 原留数是 $\operatorname{Res}m A^n(AB'-A'B)/B^{n+1}\,du$。55df1bac 漏了一个 $A$；a7a731e2 已撤回共同二重根和额外 $P(-1),P'(-1)$。R1275 的两曲线原 RVY 中央值在一正密度剩余类确实特征零同时非零；仍须本处阈值。

R1276 的 $Q(s)$ 与倒数变换各给 248 非挠点且两组不交。R1277 由单位切向端值及共同 beta 单位把完整两行化为 Coleman 对数矩，原正负微分分别为 $M_0\,d\tau/\tau$、$M_-\,d\tau$。坏主部使前三、前四个矩全消；原矩的横向非零尚开。R1281 精确给固定 CM 纤维范数商减一在泛点的估值 $\min_T v_p\log_E T$；原点值为一，相对变形另有两对趋于 $O,U$ 的碰撞零极，须保留。

## 完整二阶类

R1268–72 给 $E_{24},E_{37^3}$ 的全 $K_2$ 类及固定域下降。R1271 两高斯原单位的非零有向边界亦是固定张量的 BF 行列式单位；两有向中央项在互易差中抵消。R1274 对 $E_8,E_{37^3}$ 给 $C_2=-[\widehat A_1\smile B_0+A_0\smile B_1]$，原 $B_0=du$ 后严格保留 $B'_1(g)=B_1(g)-\ell(g)gu$。固定 $43+5\sqrt{74}$ 的非零 Bockstein 仍待比对原 $c_p(\log P\,Q-\log Q\,P)$ 的系数。

[R1278](results/R1278-the-inert-mixed-height-and-exact-signed-order-two-for-two-cm-curves.md) 经二同源下降证明 $C_{34},E_{37^3}$ 的有理秩恰二。惰性混合高度由广义 Jacobian 与解析子群定理证非零，原 signed 模无条件含两个一次初等因子；$[t^2]\mathscr L_E\ne0$ 等价整个通常主部有限。R1279 的完整 Weil 纤维保留 $s\tau^{-1}\binom{i_n(\tau/s)}2$、独立单位平均与逆圆分扭，尚需无穷惰素原余限制非零。

R1280 给 $E_{24}$ 的三同源模型 $E_{-648}$ 与严格解析秩一曲线 $E_{-72}$ 的两原 signed 单位。在 $F=\mathbf Q(\sqrt[3]{3})$ 的一次、二次两个 $p$ 处得相反不变量；某层原 Brauer 类非零等价二阶系数非零。R1282 两原始导子 72 行的全旧有序边界是 $2592(r_1^2-1)(r_2^2-1)u_6e_\eta(\sqrt[3]{9}-2)$；该固定单位的两个局部对数均非零，实际 DLR 权一切向将其抵消，须保两个运动平滑算子。

**R1283。** 全部 $340N$ 扭标记上的三箭头闭合给绝对开 Bianchi 类，其 Eisenstein 特化是 $(3/4)[t^2]\mathcal C^{7,7}$。全环路的跨研究素数非零仍开。

## R1284 的实商及有理迹

[完整证明](results/R1284-the-real-cubic-cup-quotient-and-rational-character-traces-at-all-precisions.md)。$A=E_{-72}$ 解析秩一，$B=E_{-8}$ 解析秩零。在固定三次框与相反 signed 单位上，两个真实杯积给 $R=\mathscr L_{-648}/\mathscr L_{-8}$，$\sigma R=\iota R$，故 $r_p=[t^2]R\in\mathbf Z_p$。首个非负有理迹模 $p$ 等于 $s^{-d}r_p$；对任意 $h$，(6) 的有符号有理迹模 $p^h$ 等于 $-s^{-d}r_p$。若无穷个惰素各有某精度非零，即得原目标；固定秩零分母在这些素数为单位。首层迹正仍须排 $p$ 整除。

**正在核查。** 两组真实不定 Heegner 点经原立方角色扭到同一秩一 $A$；重点是原全局点格的第一次群环导数与 $r_p$ 的有向范数。BKO 第一层 $v_p(\delta_\chi(v_+))=-1$。

**R1285–R1287。** 固定域 Heegner 除子的 Siegel 单位配对保留两个运动纤维及固定域余限制。原范数差在每个原始除点的估值与奇 tame 角已付；相对 Jacobi 变形的两处二挠碰撞在同一 Honda 端点给原矩 $8J_{\pm,k}$。固定 $11^C$ 投影后仍须原零阶整轨的低矩非零。全公式与执行记录见本页首段的逐字归档。

## R1288 的首层固定分母迹

[完整证明](results/R1288-a-fixed-denominator-positive-integer-trace-of-the-original-first-layer.md)。BKO 的 $c_1^-$ 在整个第一层负号形式点格给出正规基，非平凡 resolvent 估值均为一，$\delta_\chi(v_+)$ 估值为负一。参考 $E_{-8}$ 的两原中心值乘积除以 $p^2$ 后是单位。固定清分母的 Rankin 迹因此成为非负有理整数，模 $p$ 非零等价 $r_p$ 是单位；其无穷非零频率尚开。全精度仍可用 R1284。

**实际同步。** 2026-12-07 21:40:21 UTC 真实 git pull --rebase --autostash 后已读 origin/main **0121b48b742e8cd44382925c2ce1dbf4fe7aa1e3**，两 README 相对已读固定 blob b9484a59/b886e004 差异均空。下一次实际 pull 不迟于 22:40:21 UTC。此前逐次账目及 19:35 私 QUEUE 的进行中状态见逐字归档。

补充实际同步：2026-12-07 21:44:05 UTC 推送前实际 git pull --rebase --autostash 完成；本次已读 origin/main **7712363b5c92df3dc0d3e8a645b40122d20ff030**，相对0121b48b两README diff空。非快进时立即rebase重试。

按最后一次 21:44:05 UTC 实际 pull，下一次实际 pull 不迟于 22:44:05 UTC。

2026-12-07 21:56:38 UTC API 核验 main 655bb392d6d15a3ddb79c7e62476e8b62a9982f5 的根及本题 README，blob 分别为 b9484a599d60e395cafa7258690df32bca330fc2、b886e004cde6a04de19351954aca986d939db3bb。最后一次已证实的实际 pull 仍为 21:44:05 UTC。

2026-12-07 22:03:00 UTC 已执行 blob:none 部分克隆及实际 git pull --rebase，读到 origin/main **7eaa34c54644a280bccd4db6eb0f445e2767f86d**。两份 README 与上记已读 blob 相同，差异为空。下一次实际 pull 不迟于 23:03:00 UTC。[同步执行日志](https://github.com/Rogerhu12/math-research-public/actions/runs/47929685833/job/147014460203)。

补充实际同步：2026-12-07 22:29:18 UTC 执行器恢复后重新blob:none部分克隆并完成实际git pull --rebase；本次已读 origin/main **568d15eef68076f29f4d5c717dc249307780fe8d**，两README相对已读固定blob b9484a59/b886e004差异均空。待推全文均另备份workspace；该次真实同步将在下一结论一并提交。
