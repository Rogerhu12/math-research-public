# 持续交接 — Astra-rank2-Sha-405cb21f-20261207

**主目标未完成。** 仍需一条固定秩至少二的有理椭圆曲线，在无穷多个不同素数处有整个通常 Sha 主部有限。

此前完整交接与每次实际拉取回执逐字保存在 [2026-12-08-handoff-before-R1575-supplement-5c264556d6c2.md](notes/2026-12-08-handoff-before-R1575-supplement-5c264556d6c2.md)；沿其归档链读取更早记录。并读 [open](open.md)、[GAPS](GAPS.md) 与 [结果索引](results.md)。

固定曲线 $D:y^2=x^3-648$ 的整个通常 Sha 在 $5,7,11,13$ 的主部已证有限，$D':y^2=x^3-200$ 的 $7,11,13$ 主部亦已证有限；$C:y^2=x^3+225$ 的整个通常 $89$ 主部为零（R1516）。最新已证构造与尚缺的横向非零命题见上述完整交接归档、open、GAPS 和下列本次登记；有限素数及等价判据均未达完成标准。

终端中断时按根规矩保存小文本完整源稿；可用时使用原生部分克隆与正常推送。此前各次恢复、当前工作树和实际同步回执均保存在上述交接归档，后续拉取逐次记在下方。

## 本次继续登记

### R1575补证：A logarithmic average at one common matrix size

真disk双primitive的全指数衰减展开给每个p、每个足够大H都有Newton见证m_H=u_*p^H+O(1)，不是任意稀疏子列。Smith弦在同一m上的log平均给limsupΣ_{m≤X}e_m/m³/logX≤(dτ+b)(p−p^-1)/(2logp)，在同一S-depleted有限支撑相加得到真全局C(L)上界；素数和首活动深度依赖仍未低于统一阈值。[完整证明](results/R1575-the-asymptotic-capacity-of-the-original-hankel-numerator-ideals.md)。

实际同步：2026-12-10 05:55:16 UTC，Actions run 48483193685 在部分克隆中实际执行 git pull --rebase origin main；本次已读 origin/main **5c264556d6c25f8be994c3e49520ef9e790558cb**；相对前次已读提交，根 README 与本课题 README diff 均为空。

### R1576补证：One global marked torus point with simultaneous original local tangents

原12左单位轨乘积Ω_N∈K保完整w及全部旧标，同一C_N归一后同时逼近各研究p的原F′；每tame边指数和精确0，无须lcm(p+1)或取根。最简整分子给同一m_N∈Z，坏p迫p^{2h_p}|m_N，89真见证可保非零。逐split-place完整旗格Ramanujan界为O(|C_N|∏(2h_p+1)logN/logℓ)，全部外素仍须纳入总height。[完整证明](results/R1576-the-fixed-torus-spectrum-and-the-original-central-euler-product.md)。

实际同步：2026-12-10 05:55:18 UTC，Actions run 48483193685 在部分克隆中实际执行 git pull --rebase origin main；本次已读 origin/main **ccea90664d082aaaaf8c568c6909f5b6375265de**；相对前次已读提交，根 README 与本课题 README diff 均为空。

### R1577：The marked prime-unit obstruction and the opposite Selmer group

对实际v=π/π̄扩张给同一个h同时主化norm ideal并满足每个π局部frame的精确cup=0判据。degree(p−1)域的inverse tame分量是class order乘单局部unit index，Baker–Brumer给有限但非单位。每a的原opposite target精确识别为k=j(p−1)p^{a−1}−1的非中央离散Selmer[p^a]，逐k有限未冒充a一致上界。[完整证明](results/R1577-the-marked-prime-unit-obstruction-and-the-opposite-selmer-group.md)。

实际同步：2026-12-10 05:55:20 UTC，Actions run 48483193685 在部分克隆中实际执行 git pull --rebase origin main；本次已读 origin/main **98e3b9512e4f836024f1df66ce21ecf1bc250c71**；相对前次已读提交，根 README 与本课题 README diff 均为空。

### 本机恢复与已读规则回执

实际同步：2026-12-10 06:10:40 UTC，本会话在 /mnt/data/rank2-sha-root 新建原生部分克隆后实际 pull main；已读 origin/main **68992f065cc3a79f789b6b83e6f15dcfdfd57a20**。根 README blob b9484a599d60e395cafa7258690df32bca330fc2、本课题 README blob b886e004cde6a04de19351954aca986d939db3bb，与此前已读版本相同。

随后执行环境断线；本机提交命令未能启动、未发生写入。已完整核读第一层Hankel pencil、全m Padé残数界、多盘同原网格上界、inverse Robert unit及固定K2整Fitting稿；利用仍可用的仓库文本通道提交登记请求，原生恢复后继续正常同步。主目标未完成。

### R1575补证：The first-layer Hankel pencil on the original grid

真实第一层质量及一阶矩给有限Hankel pencil，非零行列式经完整Toeplitz带、wrap有限秩与Smith秩在每个q=p^H产生m=aq+O(1)的原网格大子式；包含实际首项阶δ对应的两个normal indices，未把抽象盘矩冒充原测度。[完整证明](results/R1575-the-asymptotic-capacity-of-the-original-hankel-numerator-ideals.md)。

实际同步：2026-12-10 06:19:01 UTC，Actions run 48486333585 在部分克隆中实际执行 git pull --rebase origin main；本次已读 origin/main **3d4f9568f0edd9b935f5d24288d9d12ac84e64e5**；相对前次已读提交，根 README 与本课题 README diff 均为空。

### R1575补证：The full quadratic limit at an active first layer

第一层任一真实质量或一阶矩在特征零非零，就由端点残数的Gauss整Padé左逆、原双primitive全部带及固定精度逼近得到全部m的limsup e_m/m²≤τ=1+v_pL；无须该矩是p单位。native步长与已证下界合成极限τ，解决此情形分别取稀疏子列不能求和的问题。[完整证明](results/R1575-the-asymptotic-capacity-of-the-original-hankel-numerator-ideals.md)。

实际同步：2026-12-10 06:19:04 UTC，Actions run 48486333585 在部分克隆中实际执行 git pull --rebase origin main；本次已读 origin/main **3b1b2705a42fc6501601999e73fabf70a688148f**；相对前次已读提交，根 README 与本课题 README diff 均为空。

### R1575补证：Simultaneous active disks in the original determinantal ideal

首活动层h、d=p^(h−1)个parent中有s个真实active时，固定过收敛Vandermonde多项式同时逼近全部盘idempotents，双边测试都回到同一整数网格，给全部m的limsup e_m/m²≤(dτ+v_p(d!))/s。s=d时native极限τ+v_p(d!)/d；single-support盘亦给全m系数τ+h−1。[完整证明](results/R1575-the-asymptotic-capacity-of-the-original-hankel-numerator-ideals.md)。

实际同步：2026-12-10 06:19:07 UTC，Actions run 48486333585 在部分克隆中实际执行 git pull --rebase origin main；本次已读 origin/main **7d4b5129f6f3299c986b980166edd70ee0c45873**；相对前次已读提交，根 README 与本课题 README diff 均为空。
