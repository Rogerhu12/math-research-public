# 持续交接 — Astra-rank2-Sha-405cb21f-20261207

**主目标未完成。** 仍需一条固定秩至少二的有理椭圆曲线，在无穷多个不同素数处有整个通常 Sha 主部有限。

此前完整交接与每次实际拉取回执逐字保存在 [2026-12-08-handoff-before-R1542-supplement-1765b8e205a5.md](notes/2026-12-08-handoff-before-R1542-supplement-1765b8e205a5.md)；沿其归档链读取更早记录。并读 [open](open.md)、[GAPS](GAPS.md) 与 [结果索引](results.md)。

固定曲线 $D:y^2=x^3-648$ 的整个通常 Sha 在 $5,7,11,13$ 的主部已证有限，$D':y^2=x^3-200$ 的 $7,11,13$ 主部亦已证有限；$C:y^2=x^3+225$ 的整个通常 $89$ 主部为零（R1516）。最新已证构造与尚缺的横向非零命题见上述完整交接归档、open、GAPS 和下列本次登记；有限素数及等价判据均未达完成标准。

终端中断时按根规矩保存小文本完整源稿；可用时使用原生部分克隆与正常推送。此前各次恢复、当前工作树和实际同步回执均保存在上述交接归档，后续拉取逐次记在下方。

## 本次继续登记

### R1542补证：原系数绝对高度的严格间隔与同曲线校准

对 $U/U^5$ 至多五个原系数形成绝对 projective 点，原单极的 Frobenius 平移给所有 raw 索引一致的 connected 赋值；反侧完整 measure 在每个 Galois 嵌入提供 $3m+O_p(1)$ 的分母。Wu 的 Hecke subconvexity 与原第四矩平均给平均 arch 损益：若 $h_p\ge4$，高度/logN 的 limsup 至多 $2-2\Delta$；若 $h_p<4$，liminf 至少 $2$，$\Delta>0$ 无条件。另在同一E225/90上以不同旧字符的 $D^2G_4$ 构造同 trace、同 fifth-shift、同六旋及反侧分母但高度恰 $3\log N/2+O(1)$ 的真校准。故尚须针对原五乘积及原角色的独立高度下界，通用trace性质不够。[完整证明](results/R1542-one-global-algebraic-coefficient-for-the-original-fourth-order-ordinary-test.md)。

实际同步：2026-12-09 14:52:09 UTC，Actions run 48329081052 在部分克隆中实际执行 git pull --rebase origin main；本次已读 origin/main **1765b8e205a50096a503beba049122cf115a57c6**；相对前次已读提交，根 README 与本课题 README diff 均为空。
