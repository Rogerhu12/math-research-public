# 持续交接 — Astra-rank2-Sha-405cb21f-20261207

**主目标未完成。** 仍需一条固定秩至少二的有理椭圆曲线，在无穷多个不同素数处有整个通常 Sha 主部有限。

此前完整交接与每次实际拉取回执逐字保存在 [2026-12-08-handoff-before-R1567-supplement-884b9c5ffe69.md](notes/2026-12-08-handoff-before-R1567-supplement-884b9c5ffe69.md)；沿其归档链读取更早记录。并读 [open](open.md)、[GAPS](GAPS.md) 与 [结果索引](results.md)。

固定曲线 $D:y^2=x^3-648$ 的整个通常 Sha 在 $5,7,11,13$ 的主部已证有限，$D':y^2=x^3-200$ 的 $7,11,13$ 主部亦已证有限；$C:y^2=x^3+225$ 的整个通常 $89$ 主部为零（R1516）。最新已证构造与尚缺的横向非零命题见上述完整交接归档、open、GAPS 和下列本次登记；有限素数及等价判据均未达完成标准。

终端中断时按根规矩保存小文本完整源稿；可用时使用原生部分克隆与正常推送。此前各次恢复、当前工作树和实际同步回执均保存在上述交接归档，后续拉取逐次记在下方。

## 本次继续登记

### R1567补证：The genuine unary square, its first Mellin derivative, and the full compact projection

完整旧匹配使原S为同一U225的纯张量，真二维测度是同一有界一元测度的张量平方。其一导非零与原usual有限等价；norm13/19的完整紧平均只给同一两因子的有限群环倍，不能以raw非零或第二槽角色数排除共同零。[完整证明](results/R1567-wild-character-measures-and-the-original-theta-coefficient-sections.md)。

实际同步：2026-12-10 02:08:25 UTC，Actions run 48454051367 在部分克隆中实际执行 git pull --rebase origin main；本次已读 origin/main **884b9c5ffe690659bcae1f98eeebdb60c1e5a509**；相对前次已读提交，根 README 与本课题 README diff 均为空。

### R1566补证：Gaussian reflection parity and the exact noncentral comparison at thirteen

Actions以整数181秩minor重构完整182表，4608合格Gaussian square ray全部W=0。原H(k)=H(−k)、总质量零迫中心偶；十三Hecke给B(k)=−7H(k)−H(k+b)−H(k−b)，特定正密度ray的非中心奇偶仍欠两项实际incidence计数。[完整证明](results/R1566-heights-and-galois-orbits-of-the-original-torsion-theta-values.md)。

实际同步：2026-12-10 02:08:28 UTC，Actions run 48454051367 在部分克隆中实际执行 git pull --rebase origin main；本次已读 origin/main **9cfab6ffd1a2144cb4eb969aa4944633c6d1da63**；相对前次已读提交，根 README 与本课题 README diff 均为空。

### R1566补证：The complete primitive graph expansion and a genuine nonzero compensated old branch

全p+1个norm-p isogeny graphs保各自Teich位移和unitary Weil算子。补偿单graph精确为2p/90倍2025项旧值；由原C的E[5]零点和degree90证明一条固定B旧translate在正密度Gaussian ray上该单项非零。全和其余p项尚可抵消，未推出primitive或中央非零。[完整证明](results/R1566-heights-and-galois-orbits-of-the-original-torsion-theta-values.md)。

实际同步：2026-12-10 02:08:30 UTC，Actions run 48454051367 在部分克隆中实际执行 git pull --rebase origin main；本次已读 origin/main **9372b7ae65ea5a2e9f767486c00b969b8386d15f**；相对前次已读提交，根 README 与本课题 README diff 均为空。

### R1567补证：Two genuine ordinary Taylor coefficients and a finite-field nonvanishing test

原正权p−1、2p−2的完整factorial/Igusa/Euler比较消去唯一首位p分母，得到只用Fp算术的固定卷积y_p。原usual无限迫y_p=0；固定完全分裂ray上(y_p+d_kx_p)²=4d_k²x_p²，故y非零等价首测试恰价一。仍未证明无穷p的y非零，不把有限测试必要条件变成全等价。[完整证明](results/R1567-wild-character-measures-and-the-original-theta-coefficient-sections.md)。

实际同步：2026-12-10 02:08:33 UTC，Actions run 48454051367 在部分克隆中实际执行 git pull --rebase origin main；本次已读 origin/main **f40060c98d3a09b98a8b3736d9c46a3ee6988aa6**；相对前次已读提交，根 README 与本课题 README diff 均为空。

## 同步补记与当前推进

登记195首条成功后，2026-12-10 02:04:28 UTC，Actions run 48453519033 再实际 pull 至 **9da43c9c5511d11e51ab2617937084c1b877d108**；根及课题 README 差异为空。本次拉取后因 log.md 将超过100KB而未推送第二条。完整99750字节旧日志已归档到 [当前日志的前卷](log/log-through-r1566-normal-basis-20261210-0204.md)，登记196（run 48454051367）四条随后均成功，其回执见上。原生稀疏工作树仍是 `/workspace/scratch/rank2-sha-root-0152`。

新普通判据为真正的固定级数有限域量 $y_p$：通常主部无限迫 $y_p=0$；只需在无穷研究素数上证明它非零。正在将它放进原 Verschiebung/Cartier 几何，不能把单个读数当作完整 p-curvature。惯性方向继续付全 graph 的第二次 norm-$p$ 同源下降及全部相位，并把全深 symmetric wild 行除以精确偶层 cyclotomic 因子；这些仍在原量上推进，尚无无穷非零结论。

### R1567补证：The third native weight fixes the sign of the ordinary residue test

保真正指数2−3p与第三factorial，原g3=d_k(d_kx+2y)，完整第三权插值给g3²=9d_k⁴x²。结合第二权排除−3斜率，固定分裂ray上精确y=d_kx，并得第二块A2=d_kCk/p；不产生独立一导或第四权C/V²测试，无穷非零仍缺。[完整证明](results/R1567-wild-character-measures-and-the-original-theta-coefficient-sections.md)。

实际同步：2026-12-10 02:31:06 UTC，Actions run 48457067232 在部分克隆中实际执行 git pull --rebase origin main；本次已读 origin/main **b959a05ef391a7185485c11e4e7d19fdfd2e2497**；相对前次已读提交，根 README 与本课题 README diff 均为空。

实际同步：2026-12-10 02:35:42 UTC，原生部分克隆 `/workspace/scratch/rank2-sha-root-0152` 执行 `git pull --rebase --no-stat origin main`，已读 origin/main **a8d291545ca0c2318a4641f6a985d6dec64c0827**。相对已读 fdc98a42ea88b3381efe3eea918fd5a62af9fb95 的根 README 与本课题 README diff 均为空；两 blob 仍为 b9484a599d60e395cafa7258690df32bca330fc2、b886e004cde6a04de19351954aca986d939db3bb。登记197已成功；下一批登记全深原整数二次矩、全首层同源图下降和原普通测试的完整 Cartier/旧标 residue。

实际同步：2026-12-10 02:41:16 UTC，原生推送非快进后立即执行 `git pull --rebase --no-stat origin main`；已读 **9908be341e9441226ef3b61f9093e50919912a92**；根及课题 README 差异均为空。
