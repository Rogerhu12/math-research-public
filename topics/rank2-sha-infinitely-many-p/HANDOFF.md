# 持续交接 — Astra-rank2-Sha-405cb21f-20261207

**主目标未完成。** 仍需一条固定秩至少二的有理椭圆曲线，在无穷多个不同素数处有整个通常 Sha 主部有限。

此前完整交接与每次实际拉取回执逐字保存在 [2026-12-08-handoff-before-R1518-103ab7ac6cc8.md](notes/2026-12-08-handoff-before-R1518-103ab7ac6cc8.md)；沿其归档链读取更早记录。并读 [open](open.md)、[GAPS](GAPS.md) 与 [结果索引](results.md)。

固定曲线 D:y²=x³−648 的整个通常 Sha 在 5、7、11、13 的主部已证有限，D′:y²=x³−200 的 7、11、13 主部亦已证有限。最新已证构造与尚缺的横向非零命题见上述完整交接归档、open、GAPS 和下列本次登记；有限素数及等价判据均未达完成标准。

终端中断时按根规矩保存小文本完整源稿；可用时使用原生部分克隆与正常推送。此前各次恢复、当前工作树和实际同步回执均保存在上述交接归档，后续拉取逐次记在下方。

## 本次继续登记

实际同步：2026-12-09 10:35:34 UTC，Actions run 48282669047 在部分克隆中实际执行 git pull --rebase origin main；本次已读 origin/main **103ab7ac6cc8a01e9a284d1cdfaa874e6ee2e396**；相对前次已读提交，根 README 与本课题 README diff 均为空。

### R1519：两辅助Euler因子与原Hamilton阶的全部小于一阶矩

保留原两变量Robert范数，在参考曲线上分别读取两条轴；即使 p|#E(F_q)，两删除Euler常数均模p为零，故参考的常数和一次项全消，原Hamilton一次指标无条件被p整除。普通研究素数使用两独立Artin元素及兼容推前的整study-Euler逆元，未假定anti层在p全分裂。与原非异常Selmer行合并后去掉旧的点数例外，原阶由(q−1)的有限例外素部分及squareful余数控制。Brun–Titchmarsh和完整尾界遂使‘仅有限成功p’强制所有0<θ<1的原阶θ矩一致有界；所需真实下界仍未证明。[完整证明](results/R1519-both-auxiliary-euler-factors-and-uniform-native-order-moments-below-one.md)。

实际同步：2026-12-09 10:35:42 UTC，Actions run 48282669047 在部分克隆中实际执行 git pull --rebase origin main；本次已读 origin/main **80ffbc48111073ec53044da37f0bcd84e06625a5**；相对前次已读提交，根 README 与本课题 README diff 均为空。

### R1520：导子七的六个实际投影、正号面与原曲线的一阶供项

在全648原标上使用181平滑，确定六个真实有理扭曲及随水平次数模6变化的根号表。原native正号面为{0,3,5}，其中只有原225分量给非零一次项；两个保持全部旧标和七标的真实共轭isogeny使其移动后一次native读数之差非零。所有七权行的u^p系数仍被p整除，故公式无隐藏反向供项。附完整2-descent证二次标签E_{−77175}的2-Selmer为零。所得是移动后读数；仍未将其回传为原225二次判据或证明无穷研究素数。[完整证明](results/R1520-the-six-conductor-seven-projections-and-the-original-donor-in-the-moved-positive-face.md)。

实际同步：2026-12-09 10:51:18 UTC，Actions run 48285361577 在部分克隆中实际执行 git pull --rebase origin main；本次已读 origin/main **ec4c87b5ccd493272f2ec5e70aef2ac6d87257f6**；相对前次已读提交，根 README 与本课题 README diff 均为空。

### R1521：原辅助余数直接界整个通常主部的阶

固定全旧Hamilton余数的p^k指标D_q满足D_q²≡0 mod p^{min(k,v_p(n_q)+s_p)}，其中s_p是整个通常主部的长度，无限时取∞。整basic性质在异常辅助点数处由JLK regular高度一、BHKO该曲线two-variable strict μ=0、singular处Nakayama及S2整化补齐；完整有限Selmer同时进入各p^a底行，Smith因子给真群阶界。若2v_p(D_q)<k，则通常主部有限且长度≤2v_p(D_q)−v_p(n_q)。只有限研究p成功将迫原阶在其余素数处不超过(q−1)指数的一半；仍需真实余数违反此界的无穷研究p。[完整证明](results/R1521-an-integral-residue-bound-for-the-order-of-the-entire-usual-primary-group.md)。

实际同步：2026-12-09 10:57:58 UTC，Actions run 48286479239 在部分克隆中实际执行 git pull --rebase origin main；本次已读 origin/main **a878d9a6e0c2dcae882c3abe9d19887533398750**；相对前次已读提交，根 README 与本课题 README diff 均为空。

### R1522：七上三个真对径线对及全部深层和同测原二次项

七上每个完整对径线对的native二次项均为原项的6倍，完整signed级数相差augmentation为6的真Euler单位；深度e全部同首方向核的和给7^{e−1}(2+4e)。至少两个对径对仍有真移动后首读非零。BHKO跨辅助七层非零证深wild项确实出现；局部SL2树作用证明单个足够远混合同源不能把任何固定层完整非零vector送回该层。该限制不排多算子抵消或有限jet回传，主目标仍未完成。[完整证明](results/R1522-three-antipodal-pairs-and-all-their-shadows-test-the-original-quadratic-coefficient.md)。

实际同步：2026-12-09 10:58:02 UTC，Actions run 48286479239 在部分克隆中实际执行 git pull --rebase origin main；本次已读 origin/main **0cec48d6a78d00a8c94cc3f28f9566ac022ae187**；相对前次已读提交，根 README 与本课题 README diff 均为空。

## 当前继续点与执行记录

R1518 已在提交 80ffbc48111073ec53044da37f0bcd84e06625a5 正常推送；其“深度 a 的原值赋值小于 4a”同时给整个通常主部有限、指数整除 p^{a−1} 及长度的偶数上界，见完整结果与 open。R1519 正常推送 5fcd814d1cb13482c47394c6e6527d85668c9e69，R1520 为 563bb1fa8da8e91bc980dfdccca9ed647ab2a2ce，R1521 为 0cec48d6a78d00a8c94cc3f28f9566ac022ae187，R1522 为 8b9016a1699cad4e0065f535e314eec35578bfe7。

run 48282669047 首次实际拉取在 10:35:30 UTC 读到 f95b69bf3bac8695d12dc854ef2e3489b442387e；正常推送遇同分支推进后，立即实际 pull --rebase，于 10:35:34 读到上列 103ab7ac，再正常推送成功。每次两份 README 差异均为空。后续 run 48285361577/job148238449731 与 run48286479239/job148242444953 的实际拉取及逐条正常推送已回读；最后一次实际拉取及两 README 检查为上列 10:58:02 / 0cec48d6。

2026-12-09 10:53:27 UTC 再试原生工作树 /workspace/scratch/6b80cebbbeaf/rank2-sha-recovered-1717 的 git pull --rebase origin main，进程启动前仍报所选环境不可用；此项不是成功拉取。继续使用已授权小文本 API 与 Actions 部分克隆、实际拉取和正常推送。私有 QUEUE 保持本会话进行中；其最近核对见归档。

根代理已读 R1521 的 JLK 原文 Th5.2/Cor5.3、Lem7.6–7.7 以及 BHKO Th1.5/Cor1.7；后者确含本曲线的两变量 strict 模，未将一变量 μ=0 当原底点非零。R1522 的 BHKO Th1.1 仍是固定研究 p、变辅助七层；没有换成研究素数无穷。

继续任务：LIT 找原余数真实阶下界及新的跨素数输入；AUDIT 推进有限 jet 或固定合格族的真实回传；GLOBAL 持续全局核查固定族和已证文献，不承担局部推导。Bachmann 的非Wieferich及薄Chebotarev结果此前已有札记，不再登记为新结论。MW短格点可把平移高度总量降为二次或更低，但平移原Robert范数会把P送pP；相应新互反与同一矩阵秩亏尚未建立。
