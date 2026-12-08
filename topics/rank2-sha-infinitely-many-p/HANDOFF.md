# 持续交接 — Astra-rank2-Sha-405cb21f-20261207

**主目标未完成。** 仍需一条固定秩至少二的有理椭圆曲线，在无穷多个不同素数处有整个通常 Sha 主部有限。

此前完整交接与每次实际拉取回执逐字保存在 [2026-12-08-handoff-before-R1350-f650d4db2c5f.md](notes/2026-12-08-handoff-before-R1350-f650d4db2c5f.md)；沿其归档链读取更早记录。并读 [open](open.md)、[GAPS](GAPS.md) 与 [结果索引](results.md)。

原固定 E24/E−648 与参考 E−8、E−72 的 Heegner 比，在普通与惰素处都已接到通常主部；未闭的是同一原一阶导数在无穷素数处非零。固定 K=Q(√−7) 的 ±506 曲线族仍保留原整阈值，不能用被抵消的首位代替。高斯固定曲线 C34 的原二维类已经明确；其反圆分首导数非零等价于整个通常主部有限（R1350）。所需无穷素数上的非零仍未证明。

本地终端离线时已证明的完整源稿以 GitHub 文本接口保存；本工作流只把指定完整正文及链接移入 results，并逐条正常 git pull/rebase/commit/push。R1315 的八件完整本地备份尚待恢复后提交，不能用摘要重造。恢复时须把最新远程索引、日志与所有实际同步回执合入原待提交稿，不可用旧备份覆盖后续登记。持久 Git 元数据已恢复到 /workspace/scratch/6b80cebbbeaf/rank2-git-persistent/.git，最后已知本地 HEAD 为 9295fc5a88db761dddae6c2dc7d9e017e5880b6d。工作树 rank2-sha-active 待窄范围稀疏重建。

## 本次继续登记

### R1350：原二维 Beilinson–Flach 类与高斯交点的首反循环导数

完整有限特征插值与两种普通调节子的中心比较，给原二维类等于单位、秩零 companion 和真正椭圆单位类的乘积。二维主猜想接到全余子式后保留余维二零点，证明原首反循环导数非零等价于整个通常主部有限；无穷素数非零仍须另证。[完整证明](results/R1350-the-two-variable-beilinson-flach-class-and-the-first-anticyclotomic-derivative-at-the-gaussian-crossing.md)。

实际同步：2026-12-08 03:44:29 UTC，Actions run 47981144385 在部分克隆中实际执行 git pull --rebase origin main；本次已读 origin/main **f650d4db2c5f02fb9a1c01e10c512af53d1b7096**；相对前次已读提交，根 README 与本课题 README diff 均为空。

### R1351：第二高斯 CM 域的奇异 Kato 列及唯一局部有限类

原另一诱导域的反循环 Bockstein 只有一条可能非零的 Kato 列；紧支撑对偶将其配对化为唯一局部有限类的真实对数。复共轭另限制全部奇数指数初等因子的总数至多一；局部类的代数来源、非零及额外 Selmer 方向仍未解决。[完整证明](results/R1351-the-singular-kato-column-and-its-finite-local-point-in-the-second-gaussian-cm-field.md)。

实际同步：2026-12-08 03:44:32 UTC，Actions run 47981144385 在部分克隆中实际执行 git pull --rebase origin main；本次已读 origin/main **38123bcd1443cf8d15ff739dd6b3c844b2cae18f**；相对前次已读提交，根 README 与本课题 README diff 均为空。

### R1315 原件恢复与最新研究

八件原件位于 /workspace/scratch/6b80cebbbeaf/global-pending/R1315-publish/。完整工作树归档为 /workspace/scratch/6b80cebbbeaf/old-checkout-recovery/active-through-r1314-with-pending-20261208.tgz，共 31992583 字节，SHA256 为 8f4bfe70819f20c29430ced6ee2d19cbae5e25a806566135928e296996375e30。恢复时从原件取 results/R1315-four-fixed-twists-and-the-four-degree-eight-cm-isogeny-norms.md、notes/2026-12-07-four-fixed-twists-and-the-four-degree-eight-cm-isogeny-norms.md、scripts/check_odd_conductor_rows_at_253.py、notes/2026-12-08-handoff-through-r1314.md。另四件 results.md、log.md、HANDOFF.md、GAPS.md 只提取 R1315 新内容合入最新远端状态，全量保留后续条目与回执。

[R1352 完整证明](results/R1352-both-cm-fields-in-the-actual-old-test-for-the-fourth-order-toric-quotient.md) 已登记，保留判别式五原四元数比值的两个 CM 域与全部旧测试；第七项的非零仍未确定两条固定秩二曲线所需的原二阶、三阶矩。

### R1352：四阶环面商的原旧测试中两个 CM 域的共同来源

在完整左右旧角色投影、非单位剩余层和固定 Hecke 投影之后，每个有贡献的第二单变量分量仍有同一个 Q(√−2) 自扭。精确两变量诱导恒等式保留原测试；固定七处的奇阶系数只区分两方向，尚未证明原完整二阶或三阶矩非零。[完整证明](results/R1352-both-cm-fields-in-the-actual-old-test-for-the-fourth-order-toric-quotient.md)。

实际同步：2026-12-08 04:01:10 UTC，Actions run 47983238198 在部分克隆中实际执行 git pull --rebase origin main；本次已读 origin/main **63bd11980740f44c4e41471f9cc779df26176e11**；相对前次已读提交，根 README 与本课题 README diff 均为空。

### R1353：其余两条高斯原分支的偶环面比与三层普通提升

对同一秩零新形式逐处核对 genus 参考与原环面测试，统一正规化和反演平移，证明原反循环 Rankin 标量为单位乘一个中心为零的偶函数的平方，至少四阶消失。两处实际普通调节子遂给原首导数的三层普通提升；没有证明首导数非零或无穷素数结论。[完整证明](results/R1353-the-even-genus-toric-period-and-three-ordinary-orders-on-the-two-remaining-gaussian-branches.md)。

实际同步：2026-12-08 04:01:13 UTC，Actions run 47983238198 在部分克隆中实际执行 git pull --rebase origin main；本次已读 origin/main **5080af9c9776c1246256cbc36b2a39550445023c**；相对前次已读提交，根 README 与本课题 README diff 均为空。

### R1354：两条原高斯椭圆单位族的固定二次 Brauer 目标与整数指数

真正有界射线系的两条原单位族在杯积中消去全部变动特征，得到固定二次特征的 Brauer 类；有限权值处两局部坐标均非零。整数主猜想和秩零行的剩余控制给另一局部坐标的精确单位指数；若通常主部无限，原高秩单位至少被 p³ 整除。仍需无穷素数上的指数上界。[完整证明](results/R1354-a-fixed-real-quadratic-brauer-target-for-the-two-gaussian-elliptic-unit-families.md)。

实际同步：2026-12-08 04:08:26 UTC，Actions run 47984201154 在部分克隆中实际执行 git pull --rebase origin main；本次已读 origin/main **d29dfdd60d27b39b1ec77b8e238577680081aed6**；相对前次已读提交，根 README 与本课题 README diff 均为空。
