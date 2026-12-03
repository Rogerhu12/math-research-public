# Serre 一致性交接

## 当前接手与同步

会话：Astra-serre-c6b3cebf-20261204（2026-12-04，UTC+8）。主目标仍是对所有非 CM $E/\mathbf Q$ 证明绝对异常素数上界，或构造 $p\to\infty$ 的完整反例族。**尚未完成；O0–O6 继续开放。**

- 已部分克隆两个仓库。公开库实际 `pull main` 于 2026-12-04 01:17:23 +08:00 成功；完整读取根 README 全部 18 条、课题 README、前 HANDOFF、open、近期 log/notes。
- 已读公开规则提交：`8fd9a149a6dc9d0a28b025263b1532e3f1fe05ae`（实际 pull/rebase 2026-12-04 02:53:00 +08:00；相对上次已读工作头两 README 差异为空）。私库根README已完整读取。旧blob:none缓存的pull多次超时/进程被杀后，改用新的tree:0稀疏缓存 `../math-research-sync`；于2026-12-04 02:43:20 +08:00再次实际pull --ff-only成功到 `34c8c5311dc5607f0b5c6d94b2de4fc46ed02194`，根README相对已完整读版本空差异，QUEUE仍为本会话进行中。QUEUE先前已通过命令行REST推成 `80834e7964e7fba727ea97b35d8c3fe920fff1f9`；凭据未存入文件。
- 依新根规则保持专职 global 子代理；后续子代理显式采用规定模型及强度。root 独占 git 提交，不 force，凭据只用于命令行。
- 前会话的完整、未删条件交接保存在 [接手前态](handoff-archive-2026-12-04-before-c6b3cebf.md)；所有结果、零支、原标记、算术位、正 $p$ 补、临界/上尾和已完成探针限制继续有效。

## 当前数学接点

1. **O1/O4：R1823 / R1822 / R1814 / R1812 / R1811 + R1809 + R1807。** R1823用真实不比例Hecke平移给固定窗的单位/唯一简单Fp候选检验；真读数和共同本征L支仍待。R1822由原物理首行证明负乘子的截断赋值算术不变、唯一低域下降至Qp；R1814整分离余一低域，并分类低域落非主处的实际投影/粘合；主处与t2极大边界保留。 R1812 已排d₊2的唯一二次非主头；两处一次非主时两个实际首乘子张满两socle线，下一位仍须检验。 R1811 给非主周期头的真实秩扣减、指定谱亏损及同一数字的两分量读数；余一低斜率必须同为1−1/t，余零只得Γ₋∈p(I:I)，不误作pA。 原整坏对应除 $p$ 的一次返回与全部 whole 的真整前像已登记；R1809.(9a),(13) 和 R1807.(17) 仍保全 GH、critical、两同号 upper、正 $p$ 补、非主理想与同一个 $\delta$。待证的是在指定共同根处某条完整 $D=0$ 测试的 $N_y\ne0$，不能以整 Smith 因子、泛单位或高尾非零替代。
2. **O2：R1821 + R1817 + R1813 + R1810 + R1808。** 原四 $c=3,9,21,231$ 的两侧互补必要角已扩成增长窗；指定浅比不同值数趋∞，但各角允许自己的比例。R1813.(2),(10–11)保原G、真实q阶平移与深卷积，尚未给深行不相容；R1817已付全盘X−P=X^q A^p和双Cartier全纯常数，真H_*合并为同一t_b；普通及首角的全部深卷积与末槽保留。R1821已付这些完整总和的原有理留数与Φ整精度，首角/参考碰撞及增长零纤维照留；后续换标非线性消元，不把未收缩A的线性微分障碍外推为排零。目标仍是指定四点全充分大p排除，且仅为固定r=p支。先前有限计算全部DONE，不重跑。
3. **全局缺口。** 四固定Mordell列不覆盖变化(k,[c])已明确。R1815付全部整j支撑界与p≡1 mod12的实际Cartan域扭导子N=D²/4D²、p≤2D，但没有变化D的绝对控制。R1818已付任意j、p1 mod12的完整线性射线分裂、固定二处符号和4D/16D权二CM参考；R1819进一步付全部p同余类的权≤7、层≤16D参考及真实对称幂分量；其系数一般非有理，R1820再付实际系数次数/整数迹检验、m1系数域的p分解及H_K上的真CM椭圆参考；R1824再把全部p的E[p]本身接到H_K上预定二外好CM曲线，差角色阶≤12；尚须变化H_K上的统一分离位，转接原射影域的椭圆单位；R1816的整j全导子/有限CM窗口模仿已登记，它为真满像，不能当真异常。所有有限水平结果不充当一致上界。

## 本轮文件

- [open](open.md)、[结果索引](results.md)、[日志](log.md)。
- [新文献核验](notes/2026-12-04-literature-update.md)：Furio–Lombardo 的全正规化子余像；2026 小满射素数、Cartan 算术交点与免方程 QC 的准确适用范围。未公认文稿不作为无证明黑箱。
- [全局缺口审查](notes/2026-12-04-global-gap-audit.md)已核四 Mordell 列的固定数据量词、整/非整高度下界及扭不变 Frobenius 检测。O1/O4 的首份完整推导已登记 [R1811](results/R1811-original-nonprincipal-period-head-rank-defect-and-Hecke-slope-budget.md)；算术下降轨道已登记 [R1812](results/R1812-original-arithmetic-orbits-of-nonprincipal-Hecke-heads.md)，低斜率整粘合已登记 [R1814](results/R1814-original-low-Hecke-eigenfield-integral-splitting-and-gluing.md)；真正Hecke平移固定窗及原Dwork深项的后继稿仍逐项核验，只有完整证明才登记。

## 尚待提交的工作保存

先前单文件stash的全局笔记已恢复，整导子证明登记R1815；整j模仿构造已登记R1816；线性射线比较已登记R1818；全部同余类CM比较已登记R1819；系数域及m1 Hilbert参考已登记R1820；原有理深留数已登记R1821；全p真椭圆比较已登记R1824；指定CM前驱/七邻支撑、新非线性换标与射影Stark全局幂稿继续逐条核完提交。原Mordell冻结稿已登记 [R1813](results/R1813-original-growing-complementary-Hilbert-angles-and-four-point-shallow-ratios.md)；其原Dwork全盘及同一算术位已登记R1817，剩余有理总留数稿继续审查。

open近期历史已完整归档至 `open-archive-2026-12-04-through-R1815.md`，保原O0–O6与所有永久边界；当前open只压缩重复结果摘要。
