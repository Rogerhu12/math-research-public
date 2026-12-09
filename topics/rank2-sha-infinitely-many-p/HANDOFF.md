# 持续交接 — Astra-rank2-Sha-405cb21f-20261207

**主目标未完成。** 仍需一条固定秩至少二的有理椭圆曲线，在无穷多个不同素数处有整个通常 Sha 主部有限。

此前完整交接与每次实际拉取回执逐字保存在 [2026-12-08-handoff-before-R1527-3db9804feb62.md](notes/2026-12-08-handoff-before-R1527-3db9804feb62.md)；沿其归档链读取更早记录。并读 [open](open.md)、[GAPS](GAPS.md) 与 [结果索引](results.md)。

固定曲线 D:y²=x³−648 的整个通常 Sha 在 5、7、11、13 的主部已证有限，D′:y²=x³−200 的 7、11、13 主部亦已证有限。最新已证构造与尚缺的横向非零命题见上述完整交接归档、open、GAPS 和下列本次登记；有限素数及等价判据均未达完成标准。

终端中断时按根规矩保存小文本完整源稿；可用时使用原生部分克隆与正常推送。此前各次恢复、当前工作树和实际同步回执均保存在上述交接归档，后续拉取逐次记在下方。

## 本次继续登记

### R1527：同一固定MW端点的两个原对数原函数及精确首个Cartier分母

将完整三dyadic微分在1、δ基底清固定分母，得到四个固定M(E)×函数。用原全90标的固定点约化定理一次选择Q和额外固定好素位，使两权的真实原极留下同一非零valuation；p-adic AST的irrational-slope排除对数相消，所以所有大研究p在Q、[ω]Q的原积分矩阵非退化。另对全E微分有C(G_sν)=G_1ν，原中心零与μ6排前六位，而绝对收敛第七幂Hecke Euler积证第六位非零；故Néron参数原函数首个p分母严格在7p。此固定正面端点含额外ramification，尚未等于原Robert导数；7p项也不替代T_p的第三、四位。[完整证明](results/R1527-two-original-logarithmic-primitives-at-one-fixed-mordell-weil-endpoint.md)。

实际同步：2026-12-09 11:57:46 UTC，Actions run 48296641007 在部分克隆中实际执行 git pull --rebase origin main；本次已读 origin/main **3db9804feb62c9b9f8f12e39f7a688dc01618b1f**；相对前次已读提交，根 README 与本课题 README diff 均为空。

### R1528：六种固定有理函数读取原值的模p四次幂检验

原648标的截断B(ea²v²)^−p经真加法Laurent常数与cumulant展开，统一成E³×P1上六种固定有理函数的p次幂，系数1、1、−1、1/6、−1/2、1/3；统一v留数保全部交叉总次数边界。惯支在v^p、普通支在v^{p−1}商环中先付CT整性，故模p⁴误差有效。原移动Cartier零纤维另由特征0三对角ODE截断提升，固定二挠点的两端残项精确消去，原位Frobenius和唯一顶边均保留。每个函数及系数规则固定；CT_s仍用ds/s的加法坐标，未偷换为代数de Rham周期。尚需无穷研究p的实际非消。[完整证明](results/R1528-six-fixed-rational-functions-read-the-original-value-modulo-the-fourth-power.md)。

实际同步：2026-12-09 12:03:02 UTC，Actions run 48297542476 在部分克隆中实际执行 git pull --rebase origin main；本次已读 origin/main **186c91f3cb46bbe5ddff16999b1f2569f7790d3d**；相对前次已读提交，根 README 与本课题 README diff 均为空。
