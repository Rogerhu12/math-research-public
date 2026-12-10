# 持续交接 — Astra-rank2-Sha-405cb21f-20261207

**主目标未完成。** 仍需一条固定秩至少二的有理椭圆曲线，在无穷多个不同素数处有整个通常 Sha 主部有限。

此前完整交接与每次实际拉取回执逐字保存在 [2026-12-08-handoff-before-R1570-e2a4ea4dd70b.md](notes/2026-12-08-handoff-before-R1570-e2a4ea4dd70b.md)；沿其归档链读取更早记录。并读 [open](open.md)、[GAPS](GAPS.md) 与 [结果索引](results.md)。

固定曲线 $D:y^2=x^3-648$ 的整个通常 Sha 在 $5,7,11,13$ 的主部已证有限，$D':y^2=x^3-200$ 的 $7,11,13$ 主部亦已证有限；$C:y^2=x^3+225$ 的整个通常 $89$ 主部为零（R1516）。最新已证构造与尚缺的横向非零命题见上述完整交接归档、open、GAPS 和下列本次登记；有限素数及等价判据均未达完成标准。

终端中断时按根规矩保存小文本完整源稿；可用时使用原生部分克隆与正常推送。此前各次恢复、当前工作树和实际同步回执均保存在上述交接归档，后续拉取逐次记在下方。

## 本次继续登记

### R1570：The fixed tame weight-two Hecke component of the original first derivative

全部原primitive右核矩在全q系数上降到一个固定tame weight2空间及其p退化，精确支付非本原项 pV_pE_{L−1,c/p}。全精度有界近似给char0真实−p谱块，原F′是其指定q¹坐标；固定newform表中精确条件a_p(f)=0、εχ_f(p)=1，Eisenstein排除。向量仍由原p层矩决定，未得无穷非零。[完整证明](results/R1570-the-fixed-tame-weight-two-hecke-component-of-the-original-first-derivative.md)。

实际同步：2026-12-10 03:14:32 UTC，Actions run 48462791507 在部分克隆中实际执行 git pull --rebase origin main；本次已读 origin/main **e2a4ea4dd70b6dadd5de46cd366781f22fdd0336**；相对前次已读提交，根 README 与本课题 README diff 均为空。
