# 持续交接 — Astra-rank2-Sha-405cb21f-20261207

**主目标未完成。** 仍需一条固定秩至少二的有理椭圆曲线，在无穷多个不同素数处有整个通常 Sha 主部有限。

此前完整交接与每次实际拉取回执逐字保存在 [2026-12-08-handoff-before-R1540-supplement-9228019278cb.md](notes/2026-12-08-handoff-before-R1540-supplement-9228019278cb.md)；沿其归档链读取更早记录。并读 [open](open.md)、[GAPS](GAPS.md) 与 [结果索引](results.md)。

固定曲线 $D:y^2=x^3-648$ 的整个通常 Sha 在 $5,7,11,13$ 的主部已证有限，$D':y^2=x^3-200$ 的 $7,11,13$ 主部亦已证有限；$C:y^2=x^3+225$ 的整个通常 $89$ 主部为零（R1516）。最新已证构造与尚缺的横向非零命题见上述完整交接归档、open、GAPS 和下列本次登记；有限素数及等价判据均未达完成标准。

终端中断时按根规矩保存小文本完整源稿；可用时使用原生部分克隆与正常推送。此前各次恢复、当前工作树和实际同步回执均保存在上述交接归档，后续拉取逐次记在下方。

## 本次继续登记

### R1540补证：原二阶与三阶系数的两个完整概形迹

在原 $E[\bar\pi]\setminus\{O\}$ 的秩 $p-1$ 整 étale 代数上，$K_p=J_{p+1}$ 为单位且 $W_p=(K_p^{p-1}/a_p-1)/p$ 真整。用同一旧除子的四个固定有理函数 $F_s$，原二、三系数模 $p$ 恰由完整迹 $T_j=\operatorname{Tr}\sum_{s\le j}\binom js(-W_p)^{j-s}F_s/K_p^s$ 读取。证明从真正 $p^2$ 层和完整 Teich 轨出发，原 Fermat 商被准确吸收到同一个 $W_p$，全部旧标与低矩都保留。$T_2=T_3=0$ 仅等价 $C_p\in(p,X^4)$，不等价特征零四阶消失；尚待无穷研究素数处至少一迹非零。[完整证明](results/R1540-one-fixed-elliptic-function-for-all-original-ordinary-residue-masses.md)。

实际同步：2026-12-09 14:18:40 UTC，Actions run 48322229594 在部分克隆中实际执行 git pull --rebase origin main；本次已读 origin/main **9228019278cb2979c9e09815f2545d68ade911f5**；相对前次已读提交，根 README 与本课题 README diff 均为空。
