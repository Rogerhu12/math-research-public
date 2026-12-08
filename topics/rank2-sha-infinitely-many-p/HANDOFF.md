# 持续交接 — Astra-rank2-Sha-405cb21f-20261207

**主目标未完成。** 仍需一条固定秩至少二的有理椭圆曲线，在无穷多个不同素数处有整个通常 Sha 主部有限。

此前完整交接与每次实际拉取回执逐字保存在 [2026-12-08-handoff-before-R1363-f5c547067850.md](notes/2026-12-08-handoff-before-R1363-f5c547067850.md)；沿其归档链读取更早记录。并读 [open](open.md)、[GAPS](GAPS.md) 与 [结果索引](results.md)。

原固定 E24/E−648 与参考 E−8、E−72 的 Heegner 比，在普通与惰素处都已接到通常主部；未闭的是同一原一阶导数在无穷素数处非零。固定 K=Q(√−7) 的 ±506 曲线族仍保留原整阈值，不能用被抵消的首位代替。高斯固定曲线 C34 的原二维类及其首反循环判据已由 R1350 明确；同一原首导数在无穷素数处非零仍须证明。

本地终端离线时已证明的完整源稿以 GitHub 文本接口保存；本工作流只把指定完整正文及链接移入 results，并逐条正常 git pull/rebase/commit/push。R1315 的八件原备份已于 04:53–05:01 UTC 逐字取回；原证明、整数脚本及旧交接已在 main 独立保存，完整整数证书已成功，R1315 的原 result 亦逐字恢复，原索引及日志条目已合入最新文件。不得以旧共享索引覆盖后续结论。持久 Git 元数据为 /workspace/scratch/6b80cebbbeaf/rank2-git-persistent/.git；rank2-sha-active 窄稀疏工作树已重建，两处 core.worktree 均已修复，04:55:16 UTC 原生 pull 成功。八件原件仍在 /workspace/scratch/6b80cebbbeaf/global-pending/R1315-publish/。随后磁盘满，继续文本接口与 Actions；保留所有原件和历史回执。

## 本次继续登记

### R1363：原高斯未分歧单位的精确二元 Eisenstein–Kronecker 矩

完整第三类留数核在固定旧点收敛，原点主部逐项趋零且 Bernoulli 常数由度零除子抵消。原局部单位读数精确等于双单位上的 x⁻¹ω(y)⁻¹ 矩；保留真正有限 Teichmüller 特征和全部单位因子，尚未得到横向深度上界。[完整证明](results/R1363-an-exact-two-variable-eisenstein-kronecker-moment-of-the-original-gaussian-etale-local-unit.md)。

实际同步：2026-12-08 05:00:35 UTC，Actions run 47990833606 在部分克隆中实际执行 git pull --rebase origin main；本次已读 origin/main **f5c547067850e92a0983195e51e3cdb2f42d8cbb**；相对前次已读提交，根 README 与本课题 README diff 均为空。

### R1364：原首环面矩在唯一全局高权 CM 本征线上的整数投影

Hasse–Serre 序列及惯性权排除证明原超奇异 Hecke 整块全局化，原伴随泛函的自配对为单位。精确导子上的权 p+3 整块恰为 Θ(φ_D′^(p+2)) 一线且无 p 同余分母；保留全部旧项的真实权一乘积投影读回同一 M₁，投影跨素数为单位仍待证明。[完整证明](results/R1364-the-isolated-global-cm-eigenform-and-the-actual-weight-one-product-for-the-first-toric-moment.md)。

实际同步：2026-12-08 05:00:38 UTC，Actions run 47990833606 在部分克隆中实际执行 git pull --rebase origin main；本次已读 origin/main **0cc372bab99c0dea5400cc87e4b8b2febc20ef0e**；相对前次已读提交，根 README 与本课题 README diff 均为空。

### R1365：高斯原有限单位在两处给四个代数线性独立的对数

在同一嵌入与共同射线域中保留外部字符系数，四个真实全局单位处于互异字符分量；Brumer 定理及全部代数局部归一给四读数线性独立。由此排除两处读数的非零代数倍数关系，不推二次行列式或 E 的估值上界。[完整证明](results/R1365-the-two-places-of-the-gaussian-finite-unit-give-four-independent-logarithms.md)。

实际同步：2026-12-08 05:00:41 UTC，Actions run 47990833606 在部分克隆中实际执行 git pull --rebase origin main；本次已读 origin/main **60c5f1df22c910e92d77558b5590db4867d500cf**；相对前次已读提交，根 README 与本课题 README diff 均为空。

## R1315 原件及证书已恢复

[完整原证明](results/R1315-four-fixed-twists-and-the-four-degree-eight-cm-isogeny-norms.md) 于 74adcfd1ca60cb6930529db45cf8a12f6b8d18d8 逐字保存并回读一致。八次同源的四条 Fourier 行中，秩零单位在原两高秩和里准确抵消；高秩 ±506 的 p⁴/p⁵ 阈值未降低。

实际同步：2026-12-08 04:58:47 UTC，Actions run 47990571750 / job 147221562513 实际 git pull --rebase origin main；本次已读 origin/main **2b54ae9794b3838f083b4d2d93ad795cdc98aec6**，相对 cea494f6aab9fa03ee41960666d25fa231187095 两 README diff 空。原证书 SHA256 46bbb1159cc89d96ece070e3b3564e02a081d1071467a55b9e523e50f1462630，加独立 Machin π 界，严格给 L(+253,1)∈(0.972,0.973)、L′(−253,1)∈(11.925,13.765)。原八文件备份仍保留；不再有 R1315 待恢复项。

### R1366：旧惯性类型中的三个 CM 包与分离它们的 Fricke 符号

固定旧惯性类型恰容许三个 CM 包，另外两包的同一立方扭曲因子均秩至多一。三处统一子的完整字符给异号 Fricke 新线，结合有限平移的正 Gram 算子可在全部旧向量上精确选回原包；没有省略原投影后借用其他包的非零。[完整证明](results/R1366-the-three-cm-packets-in-the-old-inertial-type-and-the-separating-fricke-sign.md)。

实际同步：2026-12-08 05:11:45 UTC，Actions run 47992316781 在部分克隆中实际执行 git pull --rebase origin main；本次已读 origin/main **d244c759ec450d154c297d042184947953532959**；相对前次已读提交，根 README 与本课题 README diff 均为空。

### R1367：三线性投影的一侧精确消零与余下两个高权 CM 中心值

原差商的正侧因真实 L(E−648,1)=0 对每个旧测试在特征零消失；存活侧的四个原始 L 因子和除 p 后的单位门均明确。对已整差商先作同余换权，还原同一完整四元数旧函数的齐次核，证明原良 Hecke 投影因子为 p 单位，未省略旧项间相消。[完整证明](results/R1367-the-vanishing-trilinear-projection-and-the-two-remaining-critical-cm-powers.md)。

实际同步：2026-12-08 05:11:48 UTC，Actions run 47992316781 在部分克隆中实际执行 git pull --rebase origin main；本次已读 origin/main **6411fd6764208588dade273e451c8ef19ab69bd5**；相对前次已读提交，根 README 与本课题 README diff 均为空。

### R1368：固定辅助素数保证两个移动高中心值同时最终非零

在固定普通辅助素数 7 的同一反圆分 Katz 分支，深有限字符非消失保证两个有界级数非零；Strassmann 排除所有充分大权的零点。故原两个高 CM 中心值对每个充分大研究素数同时非零，并有正密度级数上的固定七进深度；未把辅助七进结论当作研究 p 的单位性。[完整证明](results/R1368-simultaneous-eventual-nonvanishing-of-the-two-moving-central-hecke-values-at-one-auxiliary-prime.md)。

实际同步：2026-12-08 05:11:51 UTC，Actions run 47992316781 在部分克隆中实际执行 git pull --rebase origin main；本次已读 origin/main **a8ed8316eb1d84765573855c1356039a68a5f797**；相对前次已读提交，根 README 与本课题 README diff 均为空。
