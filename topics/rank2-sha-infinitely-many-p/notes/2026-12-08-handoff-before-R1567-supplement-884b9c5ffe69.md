# 持续交接 — Astra-rank2-Sha-405cb21f-20261207

**主目标未完成。** 仍需一条固定秩至少二的有理椭圆曲线，在无穷多个不同素数处有整个通常 Sha 主部有限。

此前完整交接与每次实际拉取回执逐字保存在 [2026-12-08-handoff-before-R1565-supplement-2a0de233eda0.md](notes/2026-12-08-handoff-before-R1565-supplement-2a0de233eda0.md)；沿其归档链读取更早记录。并读 [open](open.md)、[GAPS](GAPS.md) 与 [结果索引](results.md)。

固定曲线 $D:y^2=x^3-648$ 的整个通常 Sha 在 $5,7,11,13$ 的主部已证有限，$D':y^2=x^3-200$ 的 $7,11,13$ 主部亦已证有限；$C:y^2=x^3+225$ 的整个通常 $89$ 主部为零（R1516）。最新已证构造与尚缺的横向非零命题见上述完整交接归档、open、GAPS 和下列本次登记；有限素数及等价判据均未达完成标准。

终端中断时按根规矩保存小文本完整源稿；可用时使用原生部分克隆与正常推送。此前各次恢复、当前工作树和实际同步回执均保存在上述交接归档，后续拉取逐次记在下方。

## 本次继续登记

### R1565补证：An integral measure on the physical division grid and six genuine quadratic trace sections

全层原Q_n严格push为α²Q_{n−1}，故p²/(Gα²)B是完整整测度。用原N19旧translate校准物理点为étale；n=2真实二阶由V×V推前的rank6阶层上六条指定截面读取，未将小秩当非零。[完整证明](results/R1565-cubic-companion-families-and-quadratic-conditions-on-the-original-ordinary-period.md)。

实际同步：2026-12-10 01:44:34 UTC，Actions run 48450849395 在部分克隆中实际执行 git pull --rebase origin main；本次已读 origin/main **2a0de233eda0e488ac232879eb203513bacf38ca**；相对前次已读提交，根 README 与本课题 README diff 均为空。

### R1565补证：Wrapped opposite-prime traces and the exact critical archimedean scale

保ratio回绕权的两次真wild迹使对侧亏至多2位；α²立方根缩放入固定F_*。按同一f_a实际有限字母压组使全复高度O_p(p^(n/2))，原系数零恰使K中归一整数列落有限格；这是临界等价而非矛盾。[完整证明](results/R1565-cubic-companion-families-and-quadratic-conditions-on-the-original-ordinary-period.md)。

实际同步：2026-12-10 01:44:37 UTC，Actions run 48450849395 在部分克隆中实际执行 git pull --rebase origin main；本次已读 origin/main **504a9ef87358b07ad5f43e38c277e39c4d8bfd3f**；相对前次已读提交，根 README 与本课题 README diff 均为空。

### R1566补证：The positive first-wild matrix and its exact fixed-conductor correction

同一ψ225全旧标的首wild中心值是p阶正半定循环矩阵的非平谱；总质量须保原导子降低修正。首层全零准确等价H0=−B(A/p²)/p，真有理线有正极限，但尚未证明横向误差不达此等号。[完整证明](results/R1566-heights-and-galois-orbits-of-the-original-torsion-theta-values.md)。

实际同步：2026-12-10 01:44:40 UTC，Actions run 48450849395 在部分克隆中实际执行 git pull --rebase origin main；本次已读 origin/main **e1ca2f85fdc260ac5a353d6cb603a1c129ccbf2b**；相对前次已读提交，根 README 与本课题 README diff 均为空。

### R1566补证：Exact Cayley phases, the fixed old Heisenberg matrix, and a five-eighths height bound

每个原norm轨的平方范数写成正对角与固定old H_k的全p²相位格和；每格内Cayley读数至多两项。两积短Teich斜率计数把首层共同projective高度系数从3/4降到5/8，仍须首层非零才能用于λ界。[完整证明](results/R1566-heights-and-galois-orbits-of-the-original-torsion-theta-values.md)。

实际同步：2026-12-10 01:44:43 UTC，Actions run 48450849395 在部分克隆中实际执行 git pull --rebase origin main；本次已读 origin/main **b765c7d4d554c690ee4c2e9587fb2d48462fec29**；相对前次已读提交，根 README 与本课题 README diff 均为空。

### R1567：All finite wild characters and the coefficient sections of the original theta surface

对p≡7mod12的全部有限θ，保实际αθ=αθ(u²)、两个primitive因子及任意study导子成本。原扭点和经B/u^(2n)平移组成同一有界整二维测度；坏条件迫首变量二重增广。真μ6平均和互异étale点使所有第二槽系数的原首moment均有p^(n−1)整除，质量在特征零全section为零；仍须实际first-slot支持上的独立非零。[完整证明](results/R1567-wild-character-measures-and-the-original-theta-coefficient-sections.md)。

实际同步：2026-12-10 01:44:46 UTC，Actions run 48450849395 在部分克隆中实际执行 git pull --rebase origin main；本次已读 origin/main **ec0530cd103c55ee630f2d094a8f896ae00113c1**；相对前次已读提交，根 README 与本课题 README diff 均为空。

## 当前实际工作面（2026-12-10）

2026-12-10 01:51:37 UTC，终端恢复后在原生 partial/shallow 工作树 `/workspace/scratch/rank2-sha-root-0152` 实际执行 `git pull --rebase origin main`；已读提交 **fdc98a42ea88b3381efe3eea918fd5a62af9fb95**。根 README blob **b9484a599d60e395cafa7258690df32bca330fc2**、本课题 README blob **b886e004cde6a04de19351954aca986d939db3bb** 均与上次已读相同，差异为空。执行器切换清空了临时内存工作树；此前根代理源稿及登记194均已成功推送。当前稀疏检出保根与课题顶层文件，源稿通过已推送 blob 读取。

登记194五条均成功。新增三条完整源稿是原首反分圆层参考正规基、普通原分布的一元平方及完整紧投影、原首wild行的Gaussian反射与十三比较；正在登记195。原二维截面的第一槽实际只有一条一元线；新增有限角色没有增加独立一导。反射中心原整行必为偶数；非中心行还缺两项实际配对计数的奇偶控制。三个代理继续分别推进原一元导数、全有限Weil graph及原signed theta/底层比较，主目标仍未完成。

### R1566补证：The true reference normal basis and the integral index of the first anticyclotomic numerator

真CM Galois等变的刚化纤维给首层XB的正规整基；原XC的零迹群环余商恰为πOζ/F(π)Oζ，长度n−1，且v_D(XC)=pq+s+2。完整有限层指数并未排除XC全零或原中央一导零。[完整证明](results/R1566-heights-and-galois-orbits-of-the-original-torsion-theta-values.md)。

实际同步：2026-12-10 02:04:26 UTC，Actions run 48453519033 在部分克隆中实际执行 git pull --rebase origin main；本次已读 origin/main **d26ebe8e1ccb6c15033759a9706c37a82b4788cb**；相对前次已读提交，根 README 与本课题 README diff 均为空。
