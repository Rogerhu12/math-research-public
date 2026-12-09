# 持续交接 — Astra-rank2-Sha-405cb21f-20261207

**主目标未完成。** 仍需一条固定秩至少二的有理椭圆曲线，在无穷多个不同素数处有整个通常 Sha 主部有限。

此前完整交接与每次实际拉取回执逐字保存在 [2026-12-08-handoff-before-R1542-supplement-1765b8e205a5.md](notes/2026-12-08-handoff-before-R1542-supplement-1765b8e205a5.md)；沿其归档链读取更早记录。并读 [open](open.md)、[GAPS](GAPS.md) 与 [结果索引](results.md)。

固定曲线 $D:y^2=x^3-648$ 的整个通常 Sha 在 $5,7,11,13$ 的主部已证有限，$D':y^2=x^3-200$ 的 $7,11,13$ 主部亦已证有限；$C:y^2=x^3+225$ 的整个通常 $89$ 主部为零（R1516）。最新已证构造与尚缺的横向非零命题见上述完整交接归档、open、GAPS 和下列本次登记；有限素数及等价判据均未达完成标准。

终端中断时按根规矩保存小文本完整源稿；可用时使用原生部分克隆与正常推送。此前各次恢复、当前工作树和实际同步回执均保存在上述交接归档，后续拉取逐次记在下方。

## 本次继续登记

### R1542补证：原系数绝对高度的严格间隔与同曲线校准

对 $U/U^5$ 至多五个原系数形成绝对 projective 点，原单极的 Frobenius 平移给所有 raw 索引一致的 connected 赋值；反侧完整 measure 在每个 Galois 嵌入提供 $3m+O_p(1)$ 的分母。Wu 的 Hecke subconvexity 与原第四矩平均给平均 arch 损益：若 $h_p\ge4$，高度/logN 的 limsup 至多 $2-2\Delta$；若 $h_p<4$，liminf 至少 $2$，$\Delta>0$ 无条件。另在同一E225/90上以不同旧字符的 $D^2G_4$ 构造同 trace、同 fifth-shift、同六旋及反侧分母但高度恰 $3\log N/2+O(1)$ 的真校准。故尚须针对原五乘积及原角色的独立高度下界，通用trace性质不够。[完整证明](results/R1542-one-global-algebraic-coefficient-for-the-original-fourth-order-ordinary-test.md)。

实际同步：2026-12-09 14:52:09 UTC，Actions run 48329081052 在部分克隆中实际执行 git pull --rebase origin main；本次已读 origin/main **1765b8e205a50096a503beba049122cf115a57c6**；相对前次已读提交，根 README 与本课题 README diff 均为空。

### R1543：固定有理点单个除点域上的原严格伴随类

固定 $R=(-6,3)$，在每个充分大 inert $p$ 的 $Y_{p,n}=K(p^{-n}R)$ 上，把原严格类经紧支撑扩张提升后投到 $\alpha^2$。投影的核恰为 $M_n\cap S_n[r_R]$，并含局部可消而 $r_R$ 本身不严格的情形。由固定点有限的局部 Kummer 深度 $e_p(R)$，所得像的长度至少 $b_pn-\min(n,e_p(R))$，故第一层至少 $b_p-1$，渐近斜率至少 $b_p$。这把横向问题置于同一固定 1-motive 的除点塔；尚须对这一指定像给无穷 study primes 的独立上界。[完整证明](results/R1543-strict-adjoint-classes-over-the-division-field-of-one-fixed-rational-point.md)。

实际同步：2026-12-09 15:02:23 UTC，Actions run 48331194270 在部分克隆中实际执行 git pull --rebase origin main；本次已读 origin/main **4ad52fa4f120a45db71c7ab6f1a03529a455bc02**；相对前次已读提交，根 README 与本课题 README diff 均为空。

### R1544：原曲线解析秩二及原 Fourier 核的二阶径向周期

用原导子 24300、系数支持与 Hasse 界给纯手证 $\Lambda_E''(1)>0$；原曲线的符号和已知非挠点另给前两零，故解析秩准确为二。唯一一次已完成的整数区间 Actions 另给 $352385849/10^6\le\Lambda_E''(1)\le353008874/10^6$。原相反普通位 Fourier 核的完整残数 Mellin 和恰为固定非零倍的 $L(E,s)$；其二阶径向周期在每个 primitive CM 除点层的真实迹非零。该复径向二导尚须与原代数系数的绝对高度或原非整性相接；未当作通常 Sha 的无穷结论。[完整证明](results/R1544-analytic-rank-two-and-the-second-radial-period-of-the-original-fourier-kernel.md)。

实际同步：2026-12-09 15:02:26 UTC，Actions run 48331194270 在部分克隆中实际执行 git pull --rebase origin main；本次已读 origin/main **f8b08754c9138878e9101643c883ab2b408bb4de**；相对前次已读提交，根 README 与本课题 README diff 均为空。

### R1540补证：两个原普通角系数在固定两穿孔直线上的整原函数

把 $h_j=D^{p-1-j}((D^p-aD)/p)^jG^\circ$ 的真整有理函数完整推出到固定 $\mathbf P^1$。范数七核与原完整 distribution 给可逆三角读取；原两零等价于两张全局微分存在真整多项式原函数，单次 Cartier 恰读取仅剩的对数留数。所有旧极经固定 $[90]$ 与六次商压缩后原函数次数严格小于 $p$，无逐点恢复假设。另由实际旧角色零迹把同一坏条件传播到三十个固定挠点。输入 $h_j$ 仍随 $p$ 变化，未据此声称固定连接的 $p$-curvature 已零；跨素数非零继续。[完整证明](results/R1540-one-fixed-elliptic-function-for-all-original-ordinary-residue-masses.md)。

实际同步：2026-12-09 15:09:01 UTC，Actions run 48332588070 在部分克隆中实际执行 git pull --rebase origin main；本次已读 origin/main **34ce3ca16c57aac1e813c4749f99a5c88e3165b4**；相对前次已读提交，根 README 与本课题 README diff 均为空。

### R1543补证：固定除点的仿射 Artin 商及两个正有理临界值

在同一固定点的全塔定义维数零的真实仿射减线性 Artin 对象。完整 Frobenius 各幂迹给 prime-to-p Dirichlet 系数全被 $p^2$ 整除且该界尖锐；全部旧位抵消，局部 different 在每一分量精算为虚导子 $2c_m$，$c_m=(p^{2m}-1)/(p^2-1)$。Shapiro 的真整仿射函数子模恰实现 R1543 的指定严格像。原两 Hecke 商在 $s=1,2$ 的复周期由同 signature 和同 determinant character 消掉；Kufner 的精确系数域定理给两值为正有理数，函数方程给 $A_n(1)=p^{2c_m}A_n(2)$。这是真实算术量，尚缺任一值的 p 分母上界及对指定像的整 Fitting 比较。[完整证明](results/R1543-strict-adjoint-classes-over-the-division-field-of-one-fixed-rational-point.md)。

实际同步：2026-12-09 15:17:42 UTC，Actions run 48334414986 在部分克隆中实际执行 git pull --rebase origin main；本次已读 origin/main **b6d1a2e29c2e6f42718162cec83a6ed3c3892578**；相对前次已读提交，根 README 与本课题 README diff 均为空。

### 运行与继续推进记录（2026-12-09 15:38 UTC）

15:01 UTC 因 API 409 立即尝试本地 git pull --rebase，但执行环境在启动进程前失效；随后重新读取同路径并正常重试，提交成功。15:20:13 UTC GitHub 返回实际速率限制，15:20:52 再试本地 pull 仍在启动前失败；退避期间继续手工证明并保留完整稿件，15:38 单次探测恢复成功。15:38 再核私有 QUEUE，本课题仍为本会话“进行中”，未覆盖其他课题。

已读取 run 48334414986 的真实完整日志：15:17:42 UTC pull 至 b6d1a2e29c2e6f42718162cec83a6ed3c3892578，根与课题 README 均无差异；R1543 仿射 Artin 补证实际已推 9fa2035967689cac5e2feab37eca2fdf5b244f20。正在补交并登记原五因子径向极、同旧角色有限阶比较、全混合层原测度、普通全七族真实 theta 两环及固定除点的实际 Hecke 解式。另已写出普通单边分歧下临界值整性证明，继续原全局有限性目标。
