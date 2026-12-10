# 持续交接 — Astra-rank2-Sha-405cb21f-20261207

**主目标未完成。** 仍需一条固定秩至少二的有理椭圆曲线，在无穷多个不同素数处有整个通常 Sha 主部有限。

此前完整交接与每次实际拉取回执逐字保存在 [2026-12-08-handoff-before-R1567-supplement-b442518b39fd.md](notes/2026-12-08-handoff-before-R1567-supplement-b442518b39fd.md)；沿其归档链读取更早记录。并读 [open](open.md)、[GAPS](GAPS.md) 与 [结果索引](results.md)。

固定曲线 $D:y^2=x^3-648$ 的整个通常 Sha 在 $5,7,11,13$ 的主部已证有限，$D':y^2=x^3-200$ 的 $7,11,13$ 主部亦已证有限；$C:y^2=x^3+225$ 的整个通常 $89$ 主部为零（R1516）。最新已证构造与尚缺的横向非零命题见上述完整交接归档、open、GAPS 和下列本次登记；有限素数及等价判据均未达完成标准。

终端中断时按根规矩保存小文本完整源稿；可用时使用原生部分克隆与正常推送。此前各次恢复、当前工作树和实际同步回执均保存在上述交接归档，后续拉取逐次记在下方。

## 本次继续登记

### R1567补证：The genuine divided CM Frobenius behind the native ordinary primitive

固定 E1 的实际 CM Frobenius 在双盖坐标上给 Δπw=wQ_p(w⁶)+κ_pw^p，含全局次数和 κ_p=(d_k−barπ)/p 的精确缺位校准；输入 primitive 是原同源的除 π 缺陷，仍未得无穷非零。[完整证明](results/R1567-wild-character-measures-and-the-original-theta-coefficient-sections.md)。

实际同步：2026-12-10 02:54:19 UTC，Actions run 48460154712 在部分克隆中实际执行 git pull --rebase origin main；本次已读 origin/main **b442518b39fd954197bd0ba440a1927e7a1df0bf**；相对前次已读提交，根 README 与本课题 README diff 均为空。

### R1567补证：Both canonical Frobenius coordinates and the complete two-pole Cartier residue

同一 π 的整 reciprocal 分子给 Nπ=(1−Fπ)/(2p)=log L 的所需全部 jet；真实有理三挠点定 κ_p=Hq_p(2)/3。以完整分子/分母和通用 Witt 加法、有限指数构成仅0与∞两极的 Ψ_p，p>110 时完整 C_p²Ψ_p=y_p dt/t。仍保原225多项式，输入随 p 变，未宣称固定连接结论。[完整证明](results/R1567-wild-character-measures-and-the-original-theta-coefficient-sections.md)。

实际同步：2026-12-10 02:54:22 UTC，Actions run 48460154712 在部分克隆中实际执行 git pull --rebase origin main；本次已读 origin/main **660236ee3f3957678556855929ea935d90d4bef6**；相对前次已读提交，根 README 与本课题 README diff 均为空。

## 原生同步、恢复记录与继续入口

2026-12-10 03:00:14 UTC，在原生部分克隆 `/workspace/scratch/rank2-sha-root-0152` 实际执行 `git pull --rebase --no-stat origin main`；已读 **1063c70da954b8bc3b4d9a2abe34686b172f7ac2**。根 README blob **b9484a599d60e395cafa7258690df32bca330fc2**，本课题 README blob **b886e004cde6a04de19351954aca986d939db3bb**，相对前次已读提交差异均为空。

随后原生 `git add --sparse` 因索引展开被执行环境以137中断，commit未创建；发布 helper 的推送非快进后立即尝试 rebase，但未暂存修改使它失败。这不是一次成功的新pull。完整登记数据在会话中保留，终端再次离线后依根规矩的小文本通道补交；恢复时先清理本会话已结束进程遗留的索引锁并处理已远端保存的两份文本，不重做数学结论。

R1568 已付全部惯性 p>5 的原偶球矩与 usual 阶数比较；原225的17、29、41主部已证有限。单 F 的 mixed 行全层首矩、平衡唯一整提升与非有理性均已登记。open 与 GAPS 已同步到这些真判据及 R1567 的同一 CM Frobenius 两坐标/全第二 Cartier 像。当前继续把原除子值串接到固定级全纯形式，并核其实际固定 weight-two 成分；普通分支继续原旧二挠点的完整 trace 与全部高精度 Frobenius germ。两方向的无穷原非零均未证明，不以有限素数或单个已知非零 jet 收尾。

### R1568补证：A fixed split-divisor series and holomorphic coefficients for the original derivative

全旧有限相位给固定split-ideal除子值theta串，原各层矩为其真实primitive shell在log_p上的读取；同一固定级的全纯harmonic theta积 T_{c,n} 在 n=(p²−1)p^{2h−2} 时给精确 v_p(a(p^{2h}))≥4h−2 的全h坏条件，h=1为weight2p²原系数。保全部非本原减项，不声称该加强整除在无穷p失败。[完整证明](results/R1568-integral-moments-on-all-signed-spheres-of-the-original-definite-table.md)。

实际同步：2026-12-10 03:07:24 UTC，Actions run 48461860032 在部分克隆中实际执行 git pull --rebase origin main；本次已读 origin/main **7ec4897d227214efabd094d3bbac1408743a07b4**；相对前次已读提交，根 README 与本课题 README diff 均为空。

### R1568补证：A fixed rational scalar in the full definite and theta convolution

在复Waldspurger/Yang原比较中先消共同相位，得 Θ_T=κ_pΘ_R F F^ι，κ_p只取固定非零有理数的正负两值。全部原循环群环满足 P_T*b_BB=κ_p P_R*b_CC，并给各层二次矩与纯虚首矩的固定平方同余；不把已确定square class当非零。[完整证明](results/R1568-integral-moments-on-all-signed-spheres-of-the-original-definite-table.md)。

实际同步：2026-12-10 03:07:26 UTC，Actions run 48461860032 在部分克隆中实际执行 git pull --rebase origin main；本次已读 origin/main **af5f79bd36ac641710135577c7815675ff1d0711**；相对前次已读提交，根 README 与本课题 README diff 均为空。

### R1569：Old torsion traces and full Frobenius germs of the native theta section

原degree90截面的三枚真实二挠translate满足全section恒等Σ_eU_e=−3²³U，故全部六fold权仍读同一原端点。两真实旧标记的所有Frobenius幂leading常数由log35/log3确定；标记处normalized log的四阶系数−315给真单位余项，但完整投影把它送回原z⁶项35，不能以单jet代高极留数非零。[完整证明](results/R1569-old-torsion-traces-and-full-frobenius-germs-of-the-native-theta-section.md)。

实际同步：2026-12-10 03:14:29 UTC，Actions run 48462791507 在部分克隆中实际执行 git pull --rebase origin main；本次已读 origin/main **0e6d59e6f65a32b07b6512aaaf15da6ab28fab6a**；相对前次已读提交，根 README 与本课题 README diff 均为空。
