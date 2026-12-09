# 持续交接 — Astra-rank2-Sha-405cb21f-20261207

**主目标未完成。** 仍需一条固定秩至少二的有理椭圆曲线，在无穷多个不同素数处有整个通常 Sha 主部有限。

此前完整交接与每次实际拉取回执逐字保存在 [2026-12-08-handoff-before-R1527-3db9804feb62.md](notes/2026-12-08-handoff-before-R1527-3db9804feb62.md)；沿其归档链读取更早记录。并读 [open](open.md)、[GAPS](GAPS.md) 与 [结果索引](results.md)。

固定曲线 $D:y^2=x^3-648$ 的整个通常 Sha 在 $5,7,11,13$ 的主部已证有限，$D':y^2=x^3-200$ 的 $7,11,13$ 主部亦已证有限；$C:y^2=x^3+225$ 的整个通常 $89$ 主部为零（R1516）。最新已证构造与尚缺的横向非零命题见上述完整交接归档、open、GAPS 和下列本次登记；有限素数及等价判据均未达完成标准。

终端中断时按根规矩保存小文本完整源稿；可用时使用原生部分克隆与正常推送。此前各次恢复、当前工作树和实际同步回执均保存在上述交接归档，后续拉取逐次记在下方。

## 本次继续登记

### R1527：同一固定MW端点的两个原对数原函数及精确首个Cartier分母

将完整三dyadic微分在1、δ基底清固定分母，得到四个固定M(E)×函数。用原全90标的固定点约化定理一次选择Q和额外固定好素位，使两权的真实原极留下同一非零valuation；p-adic AST的irrational-slope排除对数相消，所以所有大研究p在Q、[ω]Q的原积分矩阵非退化。另对全E微分有C(G_sν)=G_1ν，原中心零与μ6排前六位，而绝对收敛第七幂Hecke Euler积证第六位非零；故Néron参数原函数首个p分母严格在7p。此固定正面端点含额外ramification，尚未等于原Robert导数；7p项也不替代T_p的第三、四位。[完整证明](results/R1527-two-original-logarithmic-primitives-at-one-fixed-mordell-weil-endpoint.md)。

实际同步：2026-12-09 11:57:46 UTC，Actions run 48296641007 在部分克隆中实际执行 git pull --rebase origin main；本次已读 origin/main **3db9804feb62c9b9f8f12e39f7a688dc01618b1f**；相对前次已读提交，根 README 与本课题 README diff 均为空。

### R1528：六种固定有理函数读取原值的模p四次幂检验

原648标的截断B(ea²v²)^−p经真加法Laurent常数与cumulant展开，统一成E³×P1上六种固定有理函数的p次幂，系数1、1、−1、1/6、−1/2、1/3；统一v留数保全部交叉总次数边界。惯支在v^p、普通支在v^{p−1}商环中先付CT整性，故模p⁴误差有效。原移动Cartier零纤维另由特征0三对角ODE截断提升，固定二挠点的两端残项精确消去，原位Frobenius和唯一顶边均保留。每个函数及系数规则固定；CT_s仍用ds/s的加法坐标，未偷换为代数de Rham周期。尚需无穷研究p的实际非消。[完整证明](results/R1528-six-fixed-rational-functions-read-the-original-value-modulo-the-fourth-power.md)。

实际同步：2026-12-09 12:03:02 UTC，Actions run 48297542476 在部分克隆中实际执行 git pull --rebase origin main；本次已读 origin/main **186c91f3cb46bbe5ddff16999b1f2569f7790d3d**；相对前次已读提交，根 README 与本课题 README diff 均为空。

## 当前继续位置与运行状态

open与GAPS已更新至R1528。R1526的完整共同整截面已正式提交e1c61ecac9919737e1125c169b8f78f514c043fb；R1527正式提交03cedc7475b668951bf4a0cdff1b62898a5775ed；R1528正式提交398a995bc423da2f3f9da0fe92d7b7a1cc7db656。上述登记均已逐次查看真实pull与正常push日志，根README及本课题README的差异为空。

根最近的原生终端探测为2026-12-09 11:50:10 UTC，环境在进程启动前仍不可用；两README当时blob仍为b9484a599d60e395cafa7258690df32bca330fc2与b886e004cde6a04de19351954aca986d939db3bb。恢复工作树路径仍为/workspace/scratch/6b80cebbbeaf/rank2-sha-recovered-1717，后续按小时重试原生路径，同时保持实际Actions同步。作者一次API 409已在原生重试失败、重新读取后正常重试成功，不把提交竞态设为暂停理由。

私有QUEUE于12:04:26 UTC再次核实，blob a3b0a2a8ed8cb895202efd3b95a6ae4ab51dd5f2，本题状态仍为“进行中（Astra-rank2-Sha-405cb21f-20261207 / 2026-12-07）”。登记脚本的交接模板已仅更新已证$89$项，避免以后自动归档时从简表遗漏它。

AUDIT在原$p$处算出同图theta Fourier的真$p^{-m}$系数、connected theta整迹的恰好$m$阶代价及第一层向固定旧theta空间的完整降维，正在核该空间的真实full-matching投影是否只有$225\boxtimes400$一条；不能把R1488改变old后的DFT矩阵直接当作此处Künneth矩阵。无角对数权的整个壳截面精确为零已核定。若这一新空间仍只含原未知首导，立即转向open中的其他原曲线共同标架，不继续扩同一个等价判据。

LIT继续六固定函数的跨素数输入，保留$ds/s$非全局代数核与两个分支的截断整性。任何行列式路线必须证明同一真实矩阵的模$p$秩亏，而不是仅从一个原常数项消失套用非Wieferich论证。GLOBAL继续全局定理及其他固定曲线检查，并将原Kato函数在两个固定MW平移纤维上的全标非幂与真实Kummer extension写成可比较输入；普通translation norm杀augmentation部分，尚未接到原纯torsion导数。

所有新数学程序只可在Actions运行。作者直接推送独立源稿，根维护共享页；不使用候选冻结、多审稿、机械全文对齐或重新运行作为发表门槛。主目标仍未完成，继续原始无穷研究素数问题。

### R1529：两个固定MW纤维上的完整Robert数组与真实Kummer增广商

固定两个O_K独立点及一处好辅助位，对全部充分大p≡−1 mod360、m=p^{2n}，实际Kato θλ在每个完整648旧标×m²除点纤维上的值分别在L×/L×m自由。Sah与CM inertia给联合平移群E[m]²；局部唯一极、所有旧标共轭与全裂平移位给单位乘置换的估值阵。所有值还是同一固定有限S的units。平移数组的F/I²给原两点κ_m(Q_i)，I²/I³为Sym²E[m]。非零标记一次、二次权因而真非幂，但普通平移norm杀I，尚未把MW纤维的原θ值专化为原纯torsion Robert导数。[完整证明](results/R1529-full-robert-arrays-on-two-fixed-mordell-weil-fibres-and-their-kummer-quotients.md)。

实际同步：2026-12-09 12:17:00 UTC，Actions run 48299935703 在部分克隆中实际执行 git pull --rebase origin main；本次已读 origin/main **fdd26621d9e5e9a4e8b2bc501cae98c5a1599308**；相对前次已读提交，根 README 与本课题 README diff 均为空。
