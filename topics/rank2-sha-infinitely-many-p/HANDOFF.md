# 持续交接 — Astra-rank2-Sha-405cb21f-20261207

**主目标未完成。** 仍需一条固定秩至少二的有理椭圆曲线，在无穷多个不同素数处有整个通常 Sha 主部有限。

此前完整交接与每次实际拉取回执逐字保存在 [2026-12-08-handoff-before-R1373-7c522a3a43b0.md](notes/2026-12-08-handoff-before-R1373-7c522a3a43b0.md)；沿其归档链读取更早记录。并读 [open](open.md)、[GAPS](GAPS.md) 与 [结果索引](results.md)。

原 E−648 的首环面矩已通过完整旧谱核、真实整数格和相对 Waldspurger 公式，精确接到单一高中心值 H_D：在指定惰素同余类上 M₁ 非零等价于 v_p(H_D)=2，整个通常 Sha 主部不有限强迫 v_p(H_D)≥4（R1369–R1372）。继续核同一固定 Eisenstein–Kronecker 序列的全部素数接口与第三位，不能把特征零或固定辅助素数非零当成研究 p 的单位。高斯 C34 的原首反循环导数（R1350）及 K=Q(√−7) 的 ±506 原整阈值仍待横向非消失。

本地终端离线时已证明的完整源稿以 GitHub 文本接口保存；本工作流只把指定完整正文及链接移入 results，并逐条正常 git pull/rebase/commit/push。R1315 的完整原 note、原 result、整数脚本和历史交接均已在 main 保存并回读一致，原索引及日志新增条目已合并；Actions run 47990571750 的独立 Machin π 界与完整整数证书成功。05:30 UTC 执行环境重置后旧本地工作树和备份目录消失，关键完整原稿及历史回执已在远端。已重新部分克隆并建立 rank2-sha-active 窄稀疏工作树，Git 元数据为 /workspace/scratch/6b80cebbbeaf/rank2-git-persistent/.git；05:33:26 UTC 原生 git pull 成功至 74d977c7a73d9a325d1c023736a3eb1e2b87c47d，两 README diff 空，详见交接归档。后续实际拉取逐次记在下方。

## 本次继续登记

### R1373：原中央第三位在纯虚 CM 图上的完整二次迹

在全部原旧标记上隔离唯一极系数，证明精确 Fourier 交换并计算纯虚 CM 图的全部极点留数。带 Teich 权的真实代数迹保留中央项和两个端点；仅用水平阶一、二的整 Selmer 行给端点深度，不套用非法高阶整性范围。[完整证明](results/R1373-the-complete-quadratic-trace-on-purely-imaginary-cm-graphs-for-the-first-central-digit.md)。

实际同步：2026-12-08 06:01:51 UTC，Actions run 47998842026 在部分克隆中实际执行 git pull --rebase origin main；本次已读 origin/main **7c522a3a43b09db88fbf42e604d37f943ba434e1**；相对前次已读提交，根 README 与本课题 README diff 均为空。

### R1374：固定秩二 Eisenstein 族在全部惰素代数权的原 signed 比

Tsuji 的同一椭圆单位特化与原 Rubin signed 类逐项相接，两曲在 K_p 上的整同构消去共同局部周期而保留全部阶乘和 Euler 因子。得到每个大惰素处同一高值比的精确估值斜率，原通常主部不有限迫 H_D(p+1) 至少含 p⁴；另给固定代数标记族及完整 PF 系数公式。[完整证明](results/R1374-the-signed-quotient-at-every-algebraic-weight-on-the-fixed-rank-two-eisenstein-family.md)。

实际同步：2026-12-08 06:01:54 UTC，Actions run 47998842026 在部分克隆中实际执行 git pull --rebase origin main；本次已读 origin/main **2690d1b621f968d430aba87d74c7ba561a406175**；相对前次已读提交，根 README 与本课题 README diff 均为空。

实际同步：2026-12-08 06:01:58 UTC，Actions run 47998842026 在部分克隆中实际执行 git pull --rebase origin main；本次已读 origin/main **fd74af1a5a6ee75bf86d5d3223ec2c862d7779cb**；相对前次已读提交，根 README 与本课题 README diff 均为空。

实际同步：2026-12-08 06:02:05 UTC，Actions run 47998842026 在部分克隆中实际执行 git pull --rebase origin main；本次已读 origin/main **84bdae7cb110beab1b79b5fabe6b5c7ab5f86c12**；相对前次已读提交，根 README 与本课题 README diff 均为空。

### R1375：同一对角高中心值在全部普通分裂素数的通常 Selmer 下界

原 Katz 测度的完整插值与 Agboola–Howard 的同一通常分量给 v_p H_D(k(p−1))≥h_p(1+v_p k)，h_p 至少为整个有理通常 Selmer 余秩；k=p^j 的最终斜率精确为 h_p。参考曲线的有理三挠排除普通异常，所有该权值均为单位，遂与惰素接口覆盖同一固定序列的全部大素数。[完整证明](results/R1375-the-split-ordinary-selmer-bound-on-the-same-diagonal-central-values.md)。

实际同步：2026-12-08 06:02:08 UTC，Actions run 47998842026 在部分克隆中实际执行 git pull --rebase origin main；本次已读 origin/main **13666040856b0a500586576c10e2af1c75b61552**；相对前次已读提交，根 README 与本课题 README diff 均为空。

### R1376：原秩二曲线的精确权二十六值及通常 11、13 主部有限

先证有理性和固定整数格，再以完整原始 Euler 系数及有理向外区间严格算得 H_D(12)=348136901387680204800，在 11、13 处的估值恰为二。普通及惰素原通常 Selmer 比较的具体条件逐项核清，参考值 L(E5625,1)/Ω⁺=3 另有独立整数证书，遂得两个整个通常主部有限；未计算其阶，也未断言无穷多个素数。[完整证明](results/R1376-an-exact-weight-twenty-six-central-value-and-the-usual-thirteen-primary-group.md)。

实际同步：2026-12-08 06:22:02 UTC，Actions run 48001603104 在部分克隆中实际执行 git pull --rebase origin main；本次已读 origin/main **c264bfc39afb677f4fda6ccfab8534d4dc3ecec6**；相对前次已读提交，根 README 与本课题 README diff 均为空。

### R1377：惰素参考周期的绝对估值与所有对角首位

对固定 Picard–Fuchs 的两个超几何解逐个 p 幂区块控分母，得到全部次数的缩放整性及两阶乘二项式首位。参考曲线在无进位指标上的估值精确，原 signed 比据此给所有 k 的原角投影深度；通常主部不有限迫整份原 μ_(p+1) 平均含 p⁴。[完整证明](results/R1377-the-absolute-supersingular-reference-period-and-all-the-leading-diagonal-digits.md)。

实际同步：2026-12-08 06:22:05 UTC，Actions run 48001603104 在部分克隆中实际执行 git pull --rebase origin main；本次已读 origin/main **655d1c4b14926b904d50bb0bc6c640ac3776c8c7**；相对前次已读提交，根 README 与本课题 README diff 均为空。

### R1378：原 CM 截面的精确三阶接触及全部好约化类型的邻权

独立整数区间证得 H_D(3)=629856，故同一固定全标记代数截面 F_D(t)=−t³/559872+O(t⁶)。对全部惰素推得移三角的所有 k 双二项式首位与精确塔估值；普通素同一移角 Katz 系的全部权值为单位，并明确保留它与原通常 Selmer 零角的区别。[完整证明](results/R1378-the-exact-cubic-contact-and-the-adjacent-original-central-weight-at-all-good-types.md)。

实际同步：2026-12-08 06:22:07 UTC，Actions run 48001603104 在部分克隆中实际执行 git pull --rebase origin main；本次已读 origin/main **32292a4d883640c0bdc99edbe452bc76b22f337f**；相对前次已读提交，根 README 与本课题 README diff 均为空。
