# 持续交接 — Astra-rank2-Sha-405cb21f-20261207

**主目标未完成。** 仍需一条固定秩至少二的有理椭圆曲线，在无穷多个不同素数处有整个通常 Sha 主部有限。

此前完整交接与每次实际拉取回执逐字保存在 [2026-12-08-handoff-before-R1542-b10d446cdfdc.md](notes/2026-12-08-handoff-before-R1542-b10d446cdfdc.md)；沿其归档链读取更早记录。并读 [open](open.md)、[GAPS](GAPS.md) 与 [结果索引](results.md)。

固定曲线 $D:y^2=x^3-648$ 的整个通常 Sha 在 $5,7,11,13$ 的主部已证有限，$D':y^2=x^3-200$ 的 $7,11,13$ 主部亦已证有限；$C:y^2=x^3+225$ 的整个通常 $89$ 主部为零（R1516）。最新已证构造与尚缺的横向非零命题见上述完整交接归档、open、GAPS 和下列本次登记；有限素数及等价判据均未达完成标准。

终端中断时按根规矩保存小文本完整源稿；可用时使用原生部分克隆与正常推送。此前各次恢复、当前工作树和实际同步回执均保存在上述交接归档，后续拉取逐次记在下方。

## 本次继续登记

### R1542：一条全局代数系数读取原普通四阶门

对原 $DG,J,J,J,J$ 在真实 connected $p^m$ 核做有限 Fourier 后取完整乘法卷积，得到反侧射线域中的代数数组 $R_m$。$h_p\ge4$ 时全部 raw residue 均在 connected 位整；在原 tame 权的单个固定剩余类 $r_m(0)$，若 $h_p<4$，则 $p^{m-1}r_m(0)\to A\ne0$ 且最终赋值恰 $1-m+v_p(A)$。非零来自真实本地 Frobenius 的非扭平移，它排除了二阶极在此单类读数中的偶然抵消。五个因子、四次平滑逆、全部 tame 和非unit residue 都保留；对侧位另有分母，复高度上界及乘积公式本身尚不能证明无穷研究素数非整。[完整证明](results/R1542-one-global-algebraic-coefficient-for-the-original-fourth-order-ordinary-test.md)。

实际同步：2026-12-09 14:34:41 UTC，Actions run 48325483459 在部分克隆中实际执行 git pull --rebase origin main；本次已读 origin/main **b10d446cdfdc946368a9c79bc637491392f6f79c**；相对前次已读提交，根 README 与本课题 README diff 均为空。

## 当前继续位置与同步补记

已将 open 与 GAPS 更新到 R1538–R1541 的原分母、完整迹和相对类群；全部早期缺口逐字归档在 [gaps-through-r1537-20261209.md](gaps-through-r1537-20261209.md)。R1540 的最新有限 sigma 公式与 R1542 的单个代数系数已经正式登记，新的完整留数、固定多变量对角、对侧分母及绝对高度比较源稿已写完并继续登记。

2026-12-09 14:36:59 UTC 再尝试原生工作树 `/workspace/scratch/6b80cebbbeaf/rank2-sha-recovered-1717` 的 git pull --rebase origin main；执行环境在进程启动前仍报 unavailable。此失败不计作实际拉取。14:37 的可用 API 读取确认根 README blob 仍为 b9484a599d60e395cafa7258690df32bca330fc2，课题 README blob 仍为 b886e004cde6a04de19351954aca986d939db3bb；两份均无变。每次实际部分克隆拉取及其空规则差异均由上述 Actions 回执逐次记载，最近一次为 14:34:41 / b10d446cdfdc946368a9c79bc637491392f6f79c。

同次读取私有 QUEUE.md 的 blob 为 a3b0a2a8ed8cb895202efd3b95a6ae4ab51dd5f2，本课题仍为“进行中（Astra-rank2-Sha-405cb21f-20261207 / 2026-12-07）”。未改动其他课题状态。

当前主要横向工作：固定对角的两个具体模 p 系数非消；原五乘积代数点的独立高度下界；原相对类群中真实零位移方向的独立上界。Bost 的 solvable 连接定理需要完整固定连接的 p-curvature，现有两个原点标量尚未提供此桥；原 Mordell–Weil 高度非退化也未控制额外 Sha 方向。须继续使用能区分当前恰二秩数据与更高偶秩的原输入，不从通用 CM 极点或高权 Euler product 非零宣称终局。

### R1540补证：全部原幂迹的固定极点留数与精度窗

用在 $w$ 上真正 elliptic 的 sigma 生成核，一次性把全部 $N_{s,k}=\sum F_s(y)(-pZ(y))^k$ 化为原固定旧点及原点的精确留数。原点在目标窗有至少 $6-s$ 位，全部 higher-old 项经完整二项式合并和 $D^p\equiv aD$ 的真差分消失。剩余项准确为同一原普通矩的 divided Cartier 算子，没有新设另一个无穷素数门；新增的是全权恒等式、原点精度及全部补偿项的实际支付。[完整证明](results/R1540-one-fixed-elliptic-function-for-all-original-ordinary-residue-masses.md)。

实际同步：2026-12-09 14:47:50 UTC，Actions run 48328208145 在部分克隆中实际执行 git pull --rebase origin main；本次已读 origin/main **bc74975f5f8997197a4030a951dd0331f425269f**；相对前次已读提交，根 README 与本课题 README diff 均为空。

### R1540补证：两个固定多变量对角准确读取原普通门

完整旧 Weil Fourier 再转一次消掉随 p 变化的旧函数，固定 $f=G^\circ\circ[90]^{-1}$。Lagrange 公式把 $(D^p-aD)/p$ 写成一个固定 Abel 因子的系数算子加共同 $D$ 项；删去真 addition germ 的整个线性行后，其目标系数整，分部积分消掉 log，只剩 $d/V$。原低两矩零支付共同标量位移，故 $C_p\in(p,X^4)$ 恰等价两个固定三、四变量 germ 在 $(p-1-j,p,\ldots,p)$ 的对角系数同时模 p 零。未将 reciprocal Abel integral 冒称有理或 D-finite，也未将两个原点值当完整 p-curvature。[完整证明](results/R1540-one-fixed-elliptic-function-for-all-original-ordinary-residue-masses.md)。

实际同步：2026-12-09 14:47:53 UTC，Actions run 48328208145 在部分克隆中实际执行 git pull --rebase origin main；本次已读 origin/main **6bafe9c644c2b25cb50b2c203c8ee38c668b5ea0**；相对前次已读提交，根 README 与本课题 README diff 均为空。

### R1542补证：同一原系数的反侧准确分母与全复大小

旧交替 Fourier 的精确相位在 $\mu_6$，转置保留 completed zeta 项；原五乘积在反侧为两个整 Igusa germ 的完整五变量 Kloosterman 和。支付所有非unit 频率和原 tame 权后，同一个 $r_m(0)$ 在反侧的最终赋值为 $-3m+\mu_p+\ell_p/\varphi(p^m)$，适用于每个大 split p。真正原 $J$ 的 Hecke 中央值四阶平均及 $DG$ 极点界给每个 raw 复共轭 $O_\varepsilon(N^{1/2+\varepsilon})$。其他素数仍可供应分子；反侧负赋值给正的非arch高度，不能由此制造乘积公式矛盾。[完整证明](results/R1542-one-global-algebraic-coefficient-for-the-original-fourth-order-ordinary-test.md)。

实际同步：2026-12-09 14:47:56 UTC，Actions run 48328208145 在部分克隆中实际执行 git pull --rebase origin main；本次已读 origin/main **6afdfae5ab5abf7f0fcbe23db9239bee1650f743**；相对前次已读提交，根 README 与本课题 README diff 均为空。
