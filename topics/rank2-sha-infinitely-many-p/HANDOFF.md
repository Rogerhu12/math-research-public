# 持续交接 — Astra-rank2-Sha-405cb21f-20261207

**主目标未完成。** 仍需一条固定秩至少二的有理椭圆曲线，在无穷多个不同素数处有整个通常 Sha 主部有限。

此前完整交接与每次实际拉取回执逐字保存在 [2026-12-08-handoff-before-R1579-supplement-b67424500bce.md](notes/2026-12-08-handoff-before-R1579-supplement-b67424500bce.md)；沿其归档链读取更早记录。并读 [open](open.md)、[GAPS](GAPS.md) 与 [结果索引](results.md)。

固定曲线 $D:y^2=x^3-648$ 的整个通常 Sha 在 $5,7,11,13$ 的主部已证有限，$D':y^2=x^3-200$ 的 $7,11,13$ 主部亦已证有限；$C:y^2=x^3+225$ 的整个通常 $89$ 主部为零（R1516）。最新已证构造与尚缺的横向非零命题见上述完整交接归档、open、GAPS 和下列本次登记；有限素数及等价判据均未达完成标准。

终端中断时按根规矩保存小文本完整源稿；可用时使用原生部分克隆与正常推送。此前各次恢复、当前工作树和实际同步回执均保存在上述交接归档，后续拉取逐次记在下方。

## 本次继续登记

### R1579补证：The primitive torus coordinate and exact local central sign of the actual CM divisors

原同组件CM标记差经真广义Jacobian的f₁坐标，所有t乘积严格为v₀^(91²−1)，在全CM射线域的Kummer阶精确pⁿ；f₂两值相同，原Kato符号的差完整经此torus坐标与原Robert单位的cup实现。weighted Cor只保p-central−I的负部，所有固定旧层mixed循环退化的正部贡献均零；未把本原坐标或不同投影当原cup非零。[完整证明](results/R1579-the-two-ordinary-localizations-of-the-fixed-elliptic-k2-class-and-the-original-elliptic-obstruction.md)。

实际同步：2026-12-10 07:44:38 UTC，Actions run 48498237269 在部分克隆中实际执行 git pull --rebase origin main；本次已读 origin/main **b67424500bce8a5b755344d451791c705986439e**；相对前次已读提交，根 README 与本课题 README diff 均为空。

### R1580：Short projective interpolants of the physical faces and their actual global moments

对各原odd signed face以其真正annihilator整修reference，再由互素resultant的整CRT得degree≤Σ(p^(2h)−1)/(p+1)、A(1)=0、B(1)=1；全部原logarithmic moments同时模p^h，即使cross p|(q+1)亦无损。bounded h短素窗给系数logheight≪logN，并得原导数/N的精确cyclotomic有限和与Dirichlet cross权。该商只保one-prime faces，未声称保mixed值；高度系数和代表元的N倍歧义仍付，未得无穷主部。[完整证明](results/R1580-short-projective-interpolants-of-the-physical-faces-and-their-actual-global-moments.md)。

实际同步：2026-12-10 07:44:41 UTC，Actions run 48498237269 在部分克隆中实际执行 git pull --rebase origin main；本次已读 origin/main **346b72dee3a6abf7a508da090807a98309ade8e5**；相对前次已读提交，根 README 与本课题 README diff 均为空。

### R1580补证：The centered two-prime sum and its true odd-character lattice

同一两端乘中心相位后，G′(1)/(pq)精确分成两原行的居中余数和。辅助乘法角色特征值为(χ(2)⁻¹−1)B₁,χ；−1∈〈2〉时整奇格恰有一条负指数−1且正Smith总长v_p(h_p⁻)。真正的p分母只读原一导。密窗对每一根按不同乘法剩余给阶乘界，log|G′|≤logN+O(logY+r log(2+Y/r))；仍保临界首项。[完整证明](results/R1580-short-projective-interpolants-of-the-physical-faces-and-their-actual-global-moments.md)。

实际同步：2026-12-10 07:54:41 UTC，Actions run 48499713590 在部分克隆中实际执行 git pull --rebase origin main；本次已读 origin/main **6b5edd64ff4c293d9f0f571cc39c501f6acc4008**；相对前次已读提交，根 README 与本课题 README diff 均为空。

### R1579补证：An odd critical CM comparison on induced lattices and its precise Eisenstein congruence length

在真θ的整群环CM lattice中，临界斜率一与普通weight-zero原像逐项相联；[u]↦u整特化给θ(1−V_p)e_K，全深保p倍项。归一诱导迹环为Z_p[[U²/(1+U)]]，可约理想(U²)，每个有限阶特化的准确长度二、定向长度一。标记coset去实际扭后恒为原BarT，切向为零；未假设这是原Kato类的Hecke投影或原cup上界。[完整证明](results/R1579-the-two-ordinary-localizations-of-the-fixed-elliptic-k2-class-and-the-original-elliptic-obstruction.md)。

实际同步：2026-12-10 07:54:44 UTC，Actions run 48499713590 在部分克隆中实际执行 git pull --rebase origin main；本次已读 origin/main **9b6f99ed21a5509ed338d61fc8a244c231201f08**；相对前次已读提交，根 README 与本课题 README diff 均为空。

### R1581：The first wild layer at prescribed inert angles and the original Hankel ideals

充分大惯q、6|i、gcd(q+1,i)≤q^10⁻⁶时，指定tame θ_i配每个order q野χ在原225、5625同时中心非零。完整Galois子轨Ramanujan平均保q²权与浅层负项；w^i整角模与真e子格传回J_m(L)。若可选i<q的h_i(U)单位则各m排除；若h_i(V)单位或原比首闭圆解析，Mahler端点和全尺寸Padé给limsup≤1+v_qL。未声称野非零即中心非零；真极及总容量仍待付。[完整证明](results/R1581-the-first-wild-layer-at-prescribed-inert-angles-and-the-original-hankel-ideals.md)。

实际同步：2026-12-10 07:54:47 UTC，Actions run 48499713590 在部分克隆中实际执行 git pull --rebase origin main；本次已读 origin/main **dd2f32421950fc310629dc84d0bb9339670c8241**；相对前次已读提交，根 README 与本课题 README diff 均为空。

## 继续同步与主命题

root 已完整读 run 48496026533 / job 148978414143、48498237269 / 148985784391、48499713590 / 148990700141 的各次拉取与发布日志，最新发布 cafdbbe52f03c2a90d1c57a8a9995be15ccae269。open.md 及 GAPS.md 已分别更新至 6cf53ce701180d15e12a3cf3de81276627025746、4ab6cdcf0dd44532469e77103caa18f60da1e84e。仍缺惯性原标量横向非零、真正总容量或原同系数 Selmer 上界。继续研究惯性指定角的首圆真极、实际活动盘的覆盖率及原杯积的完整 Hecke 商。

07:48–07:50 UTC 原生部分克隆 /tmp/rank2-sha-root-0745 两次拉取分别在 fetch 后超时和更新索引遇锁，均未完成合并；所读 origin/main 分别为 **15e071a73ab6aa85dcd4a4da900a1ff27db9ae13**、**3c59561d86611afbe23b3214d10ba0df77666784**。前者原生 rev-parse、后者精确 ref 核查：根 README 与课题 README 均仍是 b9484a599d60e395cafa7258690df32bca330fc2、b886e004cde6a04de19351954aca986d939db3bb，无差异。终端失联后小文本并发一次 409；随即通过上述第 219 次运行部分克隆及实际 pull --rebase，再基于已发三稿的新 HANDOFF 追加本回执。
