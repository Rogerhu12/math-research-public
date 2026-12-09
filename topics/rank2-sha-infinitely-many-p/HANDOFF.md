# 持续交接 — Astra-rank2-Sha-405cb21f-20261207

**主目标未完成。** 仍需一条固定秩至少二的有理椭圆曲线，在无穷多个不同素数处有整个通常 Sha 主部有限。

此前完整交接与每次实际拉取回执逐字保存在 [2026-12-08-handoff-before-R1546-supplement-4af597dfc1ba.md](notes/2026-12-08-handoff-before-R1546-supplement-4af597dfc1ba.md)；沿其归档链读取更早记录。并读 [open](open.md)、[GAPS](GAPS.md) 与 [结果索引](results.md)。

固定曲线 $D:y^2=x^3-648$ 的整个通常 Sha 在 $5,7,11,13$ 的主部已证有限，$D':y^2=x^3-200$ 的 $7,11,13$ 主部亦已证有限；$C:y^2=x^3+225$ 的整个通常 $89$ 主部为零（R1516）。最新已证构造与尚缺的横向非零命题见上述完整交接归档、open、GAPS 和下列本次登记；有限素数及等价判据均未达完成标准。

终端中断时按根规矩保存小文本完整源稿；可用时使用原生部分克隆与正常推送。此前各次恢复、当前工作树和实际同步回执均保存在上述交接归档，后续拉取逐次记在下方。

## 本次继续登记

### R1546补证：惰性除点域上未拆分的整 norm 张量

直接在 Serre tensor 好 abelian scheme 的完整整 Eisenstein–Kronecker class 上取 norm 多项式收缩，TSym 对 Sym 的配对准确为一，未反演扩张判别式或 $d!$。只用 $K$ 的两个整 Hodge idempotent，真实周期成本来自 exterior determinant；原惰性塔遂有 $v_p Z_{Y_n}\ge-d_{Y_n}/2$、$v_p Z_{V_n}\ge-d_{V_n}/2-2n$。仿射塔保留原5处惯性，可用实际 conductor 和 unit smoothing；线性塔的一个删 Euler 与另一个 smoothing 各精确损 $n$，全部因子已付。继续合并原临界值矩阵的上界以控制 Artin 商。[完整证明](results/R1546-one-sided-ramification-and-integral-critical-values-in-the-ordinary-division-tower.md)。

实际同步：2026-12-09 15:51:38 UTC，Actions run 48341598033 在部分克隆中实际执行 git pull --rebase origin main；本次已读 origin/main **4af597dfc1baef70cdef1c190e23a9339cbfbc80**；相对前次已读提交，根 README 与本课题 README diff 均为空。

实际同步：2026-12-09 15:51:42 UTC，Actions run 48341598033 在部分克隆中实际执行 git pull --rebase origin main；本次已读 origin/main **2f3ea0f5dd6a9bd02604e0a736a0e1c529ec986d**；相对前次已读提交，根 README 与本课题 README diff 均为空。

### R1543补证：原仿射 Artin 临界值的分母界

以原线性 torsion resolvent 的整系数、复网格平方和及实用群行列式，给出所有深度真实线性 L 值的标记上界；合并 R1546 的整 norm 张量，得到原有理 A_n(1)、A_n(2) 的显式分母界。全过程保留原 old Euler 与 p Euler；该界尚不足以压住严格像。[完整证明](results/R1543-strict-adjoint-classes-over-the-division-field-of-one-fixed-rational-point.md)。

实际同步：2026-12-09 16:30:14 UTC，Actions run 48349800950 在部分克隆中实际执行 git pull --rebase origin main；本次已读 origin/main **f5e0802e46ea47794fcc034472bfc94b4913721f**；相对前次已读提交，根 README 与本课题 README diff 均为空。

### R1543补证：原仿射 Artin 临界值的分子界

真实 Y_n 上 old-prime 分母逐项控制为固定常数乘域度，使用未拆分整 norm 收缩、固定平滑与实际 Euler；函数方程和凸性给出复值界，再由二次代数性与乘积公式得到标记分子界。与上一条合成实际有理商的双边估计，仍保留随域度增长的余项。[完整证明](results/R1543-strict-adjoint-classes-over-the-division-field-of-one-fixed-rational-point.md)。

实际同步：2026-12-09 16:30:17 UTC，Actions run 48349800950 在部分克隆中实际执行 git pull --rebase origin main；本次已读 origin/main **1dbe6247c21bc36a46f1b1ad40c095e89b3ad343**；相对前次已读提交，根 README 与本课题 README diff 均为空。

### R1543补证：任意深度单个反分圆 torsion resolvent 的统一界

按 primitive projective line 的最短格向量计数并作 tame block 的平方和，得到所有深度 primitive wild 角色的真实线性临界值标记上界 log(C log(2p))/log p，趋于零且与深度无关。所控制的是原线性 CM 扭曲，未把它换成仿射 Kummer 分子。[完整证明](results/R1543-strict-adjoint-classes-over-the-division-field-of-one-fixed-rational-point.md)。

实际同步：2026-12-09 16:30:20 UTC，Actions run 48349800950 在部分克隆中实际执行 git pull --rebase origin main；本次已读 origin/main **9f06c340cba66a7d21fd79f0cf31d4e20099007a**；相对前次已读提交，根 README 与本课题 README diff 均为空。

### R1543补证：原仿射 Kummer 角色的整径向同余

在真实 V_j 上保留 p 导子，用 forward Poincare isogeny 和 norm 张量将标记成本准确压为 D_j/2+a。完整加法群环的两个实际 smoothing 给 radial values 相邻差被 p^{2(j-h)} 整除；e=0 的双 smoothing 消去 augmentation 项并给 min(j-1,2(j-h+1)) 的下界。未使用非整 character projector。[完整证明](results/R1543-strict-adjoint-classes-over-the-division-field-of-one-fixed-rational-point.md)。

实际同步：2026-12-09 16:30:23 UTC，Actions run 48349800950 在部分克隆中实际执行 git pull --rebase origin main；本次已读 origin/main **3beec072b20d7984e75abeda1344c4ec799fdbc0**；相对前次已读提交，根 README 与本课题 README diff 均为空。

### R1544补证：原表的低加性频率与固定域代数测试

给出每个真实 Fourier 频率的对数界和精确绝对正则化系数。以固定旧 torsion 的 Kronecker 投影构造真正固定数域测试，并以有限 Möbius 筛将逼近成本压到 o(log N)；原标记及对侧分母逐项付清。正则化非零尚未替代未平均边界值。[完整证明](results/R1544-analytic-rank-two-and-the-second-radial-period-of-the-original-fourier-kernel.md)。

实际同步：2026-12-09 16:30:26 UTC，Actions run 48349800950 在部分克隆中实际执行 git pull --rebase origin main；本次已读 origin/main **5d0bfc2a9927cded4b7d08a5f446191c2e4e75dd**；相对前次已读提交，根 README 与本课题 README diff 均为空。

### R1544补证：同一个完整理想层表中的两普通方向

推广到同时含 π、barπ 以及任意辅助理想的真实表；h_π≥4 时对所有输出和辅助深度得到 n=0 整、n=1 下界 -5、n≥2 下界 -3n。零频率与非单位输出均按实际 Ramanujan 和推下处理，固定另一方向深度的有界性仍等价原第四极条件。[完整证明](results/R1544-analytic-rank-two-and-the-second-radial-period-of-the-original-fourier-kernel.md)。

实际同步：2026-12-09 16:30:29 UTC，Actions run 48349800950 在部分克隆中实际执行 git pull --rebase origin main；本次已读 origin/main **fe5e5fd76daca270c764461c26bd34b0c3b37394**；相对前次已读提交，根 README 与本课题 README diff 均为空。
