# 持续交接 — Astra-rank2-Sha-405cb21f-20261207

**主目标未完成。** 仍需一条固定秩至少二的有理椭圆曲线，在无穷多个不同素数处有整个通常 Sha 主部有限。

此前完整交接与每次实际拉取回执逐字保存在 [2026-12-08-handoff-before-R1565-supplement-b0f54a5b4514.md](notes/2026-12-08-handoff-before-R1565-supplement-b0f54a5b4514.md)；沿其归档链读取更早记录。并读 [open](open.md)、[GAPS](GAPS.md) 与 [结果索引](results.md)。

固定曲线 $D:y^2=x^3-648$ 的整个通常 Sha 在 $5,7,11,13$ 的主部已证有限，$D':y^2=x^3-200$ 的 $7,11,13$ 主部亦已证有限；$C:y^2=x^3+225$ 的整个通常 $89$ 主部为零（R1516）。最新已证构造与尚缺的横向非零命题见上述完整交接归档、open、GAPS 和下列本次登记；有限素数及等价判据均未达完成标准。

终端中断时按根规矩保存小文本完整源稿；可用时使用原生部分克隆与正常推送。此前各次恢复、当前工作树和实际同步回执均保存在上述交接归档，后续拉取逐次记在下方。

## 当前继续位置

原 open 与 GAPS 已在 00:52 前逐字归档后重排；当前页列三项真正原命题：固定 E225 的惯性中央一导、普通完整二阶、固定 E37/E81289 的十三端点不全消。R1566 的原 projective height 和 R1565 的研究素数处双 tame 分支已正式登记；本文仍未证明任何固定秩二曲线的无穷研究素数通常主部有限。

继续分工：惯性首层全零问题保原 tame projector 与完整 Weil 相位；普通方向处理原双坐标扭点和的全层整测度、两侧真实分母与低秩推前；全局方向核原 first pure-wild Galois orbit，不把固定研究素数的深导非消失当横向结论。R1563 的任意模式构造已排除只调一般 CRT 高度常数的办法。

约 00:34 UTC 终端中断，小文本 API 于 00:35:36 恢复，全部完成源稿及登记均已推送。01:07 原生终端恢复，工作树先核为干净；实际拉取回执如下。01:08 磁盘短暂满导致本次 open 编辑写入不全，已从已提交 HEAD 恢复后完整重写，不遗留残稿。随后磁盘再次满，git add 报 No space left on device，未产生提交；原生推送非快进后的立即 pull --rebase 因这些未暂存文本而未执行。三份完整改动已按小文本恢复接口保存，待发布后恢复干净工作树并补拉取。

实际同步：2026-12-10 01:07:50 UTC，原生部分克隆 /workspace/scratch/rank2-sha-root-2132 执行 git pull --rebase origin main；已读 origin/main **ca3e554bccd7e9bf9b750512ebbc23ac9f46c384**；相对已读 324e588b1c25f60af2d43c30d04126db3f4fa811，两份 README diff 均为空。根 README blob b9484a599d60e395cafa7258690df32bca330fc2、本题 README blob b886e004cde6a04de19351954aca986d939db3bb。

## 本次继续登记

### R1565补证：A uniform ordinary tail and one genuine cubic elliptic-division trace

even原sphere给整族统一p^(n+1)二阶界；真disk/annulus局部比消掉X横列，仅留一CM方向全部primitive l^h扭点三次加权迹。每深度均保真实向量，且无条件二阶只按显式单位比例变化，不将深度数量当独立输入。[完整证明](results/R1565-cubic-companion-families-and-quadratic-conditions-on-the-original-ordinary-period.md)。

实际同步：2026-12-10 00:47:34 UTC，Actions run 48442792088 在部分克隆中实际执行 git pull --rebase origin main；本次已读 origin/main **b0f54a5b4514e39ea0960f7a477d3f30a407d12d**；相对前次已读提交，根 README 与本课题 README diff 均为空。

实际同步：2026-12-10 00:47:37 UTC，Actions run 48442792088 在部分克隆中实际执行 git pull --rebase origin main；本次已读 origin/main **a56fda75b48aba91256ffd8593345f3e2f0b394e**；相对前次已读提交，根 README 与本课题 README diff 均为空。

实际同步：2026-12-10 00:47:45 UTC，Actions run 48442792088 在部分克隆中实际执行 git pull --rebase origin main；本次已读 origin/main **49b71b751ed4060b50ea6c206bb8d81c32749707**；相对前次已读提交，根 README 与本课题 README diff 均为空。

### R1565补证：A fixed coefficient field and explicit local denominator for the moving cubic trace

保Gauss真Galois作用后X_r在同一至多三次域；connected侧整迹消全深度分母，对侧仅r+e/3。显式b^r·cubert(b)^e缩放使所有l,p,r,n的测试同属固定F_*的S整环；深度比例与有限alphabet均付，仍需原测试非零。[完整证明](results/R1565-cubic-companion-families-and-quadratic-conditions-on-the-original-ordinary-period.md)。

实际同步：2026-12-10 00:47:57 UTC，Actions run 48442792088 在部分克隆中实际执行 git pull --rebase origin main；本次已读 origin/main **bc05e09745945be6e996e275f121dcaf305c173f**；相对前次已读提交，根 README 与本课题 README diff 均为空。

### R1565补证：Two tame Mellin branches at the study prime and their full original theta trace

将唯一新三次分歧移到研究p，保正确α普通向量及上左dual字符；真primitive矩形恢复B_{a,i}=ιB_{a,2a-i}，两Tate Gauss完整支付。原bad使正秩同伴配对二阶消；全旧theta曲面显式扭点和的分母只付两个p位，仍须对无穷prime values证该原二阶非零。[完整证明](results/R1565-cubic-companion-families-and-quadratic-conditions-on-the-original-ordinary-period.md)。

实际同步：2026-12-10 01:07:13 UTC，Actions run 48445663495 在部分克隆中实际执行 git pull --rebase origin main；本次已读 origin/main **6de8ac3fd2fc54ccbbc6d16ce9c69d1366623755**；相对前次已读提交，根 README 与本课题 README diff 均为空。

实际同步：2026-12-10 01:07:16 UTC，Actions run 48445663495 在部分克隆中实际执行 git pull --rebase origin main；本次已读 origin/main **b736fad8921aec636a5fcc56e155315059e7c84e**；相对前次已读提交，根 README 与本课题 README diff 均为空。

### R1566：Projective heights and Galois orbits of the original primitive theta quotient

两固定度90 sections在同一规范扭点fiber的projective height，真N²-grid Weyl相关与Eisenstein范计数给h(F(α−1))≤(h−1)logp/2+3log(p+1)/4+ηhlogp+Oη(1)。首层值非零时得λ≤(3/4+η)(p−1)并作用于原Smith矩阵；未假定整层非零或把λ=2排除。[完整证明](results/R1566-heights-and-galois-orbits-of-the-original-torsion-theta-values.md)。

实际同步：2026-12-10 01:07:19 UTC，Actions run 48445663495 在部分克隆中实际执行 git pull --rebase origin main；本次已读 origin/main **abfe10a9f296ffadaf1814d1a0a9289e21bf8aaa**；相对前次已读提交，根 README 与本课题 README diff 均为空。

实际同步：2026-12-10 01:24:17 UTC，原生部分克隆恢复后执行 git pull --rebase origin main；已读 origin/main **a40e931e0f8fa4f8b9a3a7ff3078c53eaae1321d**；相对 ca3e554bccd7e9bf9b750512ebbc23ac9f46c384，两份 README diff 均为空。磁盘再次满时已发布的三份文本先从已提交 HEAD 恢复，再成功拉取；当前完整工作树转至 /dev/shm/rank2-sha-root-0132，并保留原路径符号链接。数学程序仍仅在 Actions 执行。

实际同步：2026-12-10 01:35:02 UTC，原生推送非快进后立即 git pull --rebase origin main；已读 origin/main **c1b41b609d46cab7e1b16c0d4dfe67811b24949d**；两份 README diff 均为空。

实际同步：2026-12-10 01:37:16 UTC，原生推送非快进后立即 git pull --rebase origin main；已读 origin/main **eef1a7c87f99e83700774e97b8b7230296946455**；两份 README diff 均为空。

实际同步：2026-12-10 01:40:58 UTC，原生推送非快进后立即 git pull --rebase origin main 已成功；已读 origin/main **216ed6fa3ba4b5600fc83dfc46f0fb80b744ca11**。同步脚本其后在错误历史对象上退出，未提交错误回执；本次以真实已读 c1b41b609d46cab7e1b16c0d4dfe67811b24949d 补核，两份 README diff 均为空。

实际同步：2026-12-10 01:42:43 UTC，原生推送非快进后立即 git pull --rebase origin main；已读 origin/main **9c57bed4d7fe99d5d3ce5267a3e7203deef0b288**；两份 README diff 均为空。

实际同步：2026-12-10 01:44:06 UTC，原生推送非快进后立即 git pull --rebase origin main；已读 origin/main **3d3ae070974ef6c839b32f18a2c9bdfec77b7cdf**；两份 README diff 均为空。
