# 持续交接 — Astra-rank2-Sha-405cb21f-20261207

**主目标未完成。** 仍需一条固定秩至少二的有理椭圆曲线，在无穷多个不同素数处有整个通常 Sha 主部有限。

此前完整交接与每次实际拉取回执逐字保存在 [2026-12-08-handoff-before-R1532-9aa261c3ce36.md](notes/2026-12-08-handoff-before-R1532-9aa261c3ce36.md)；沿其归档链读取更早记录。并读 [open](open.md)、[GAPS](GAPS.md) 与 [结果索引](results.md)。

固定曲线 $D:y^2=x^3-648$ 的整个通常 Sha 在 $5,7,11,13$ 的主部已证有限，$D':y^2=x^3-200$ 的 $7,11,13$ 主部亦已证有限；$C:y^2=x^3+225$ 的整个通常 $89$ 主部为零（R1516）。最新已证构造与尚缺的横向非零命题见上述完整交接归档、open、GAPS 和下列本次登记；有限素数及等价判据均未达完成标准。

终端中断时按根规矩保存小文本完整源稿；可用时使用原生部分克隆与正常推送。此前各次恢复、当前工作树和实际同步回执均保存在上述交接归档，后续拉取逐次记在下方。

## 本次继续登记

### R1532：三组原scalar-five行的共同四次CM表示与全部超奇异混合项

用导子16的明确四次反圈角色，把(-648,324)、(-20000,225)、(-200,22500)放进同一固定π♯及B=(-3,-1)。旧3位用实际右Ω⁻¹相位，范数5操作的δ偶部为唯一未加j的原输出线；旧2、5及固定7轴操作均保留。两个实际非零质量平移满足完整第二变量上的超奇异中心化条件。p+1阶换标的全部r+1个混合项和低Taylor卷积由(8)–(11)精确给出，p≡11mod12内角质量系数为单位，但原未平移总质量零，平移态的其它未知混合项仍在；未据此声称原系数跨p非零。[完整证明](results/R1532-one-fixed-quartic-cm-representation-and-the-complete-supersingular-mixed-coefficient.md)。

实际同步：2026-12-09 13:02:40 UTC，Actions run 48307076006 在部分克隆中实际执行 git pull --rebase origin main；本次已读 origin/main **9aa261c3ce363634356c170a6ff3d1505bfa9630**；相对前次已读提交，根 README 与本课题 README diff 均为空。

### R1533：普通原平均的固定CM矩阵与同一特征零整解

完整原G的ordinary Euler为G−(π/p)G∘[π]；真Mellin量是90/Ωp乘[〈90〉]H_p((1+p)(1+X)−1)。usual Sha∞使原Teich平均mod p阶≥5(p−1)，并有λ<p时精确阶公式。固定Néron格的Sylvester块秩式(5)和最大minor式(6)扣清全det恒零与强制CM因子；安全筛仅给普通X/log²X、惯性X/log³X。另在joint generation、系数残差独立且至少一个principal log为p单位的明确条件下，四阶固定CM差分方程的唯一零常数解整，当且仅当原Mellin量被X⁴整除；坏ordinary因此强制同一固定germ在该p全整。尚未证明额外non-Wieferich素数数量或固定解在无穷这些p非整，未将高度与稀疏筛算成矛盾。[完整证明](results/R1533-the-original-ordinary-average-in-fixed-cm-jet-matrices-and-one-fixed-integral-equation.md)。

实际同步：2026-12-09 13:02:44 UTC，Actions run 48307076006 在部分克隆中实际执行 git pull --rebase origin main；本次已读 origin/main **27171dddbe4fec5b583887499124ecb8f3020b6a**；相对前次已读提交，根 README 与本课题 README diff 均为空。

## 当前继续位置与运行状态

R1532正式提交为27171dddbe4fec5b583887499124ecb8f3020b6a，R1533为a5486d840992f3ec2aa0b30cd0dc76c8afa35cdb，open与GAPS均已推进至R1533。两次最新实际pull、两README空diff和正常push均见上文及已读取的Actions run48307076006/job148317139898。

此前同run的失败job148314162848亦于2026-12-09 12:57:49 UTC实际pull至8b759055f1b6b57e2d8569c099b137ed1de7cb5d；两README差异均空。失败原因是log新增将超过100KB，未推不完整登记。完整旧log已保存于log/log-through-r1531-20261209-1301.md，完整旧results索引于results-through-r1531-20261209.md；之后重新登记已成功，全部既有记录保留。13:01:37 UTC私有QUEUE再次核实仍为本会话“进行中”，blob a3b0a2a8ed8cb895202efd3b95a6ae4ab51dd5f2。

GLOBAL的新原torsion单位饱和和有理本原类数源95e084ccf76d65cccb34475ffad2ca8ed37c8d7f，以及真正单η上的一阶Fitting源2d5fd593b585e5657dc172b36956a75359073122，均已读入；BSS IV Cor3.6、Hyp2.9、Ex2.3与Rem3.10的原文已核。拟合并登记R1534：有限层类群Fitting指定一次项读取原d_p任意有限估值；尚未提供跨p上界。

LIT继续去除R1533的Artin/共同non-Wieferich前提，新Gauss系数族及Bernoulli标量germ的整性接口正在写完整稿；其水平分母、特征零参数与arch增长均须付清。根同时查Bost–Chambert-Loir的算术解析准则，不能把Gauss整性免费专化为数域整性。AUDIT继续同一固定表示下真实2/3/5操作和全部研究角核，局部非零投影不代替原导数非零。

本地进程仍未恢复，恢复工作树保持/workspace/scratch/6b80cebbbeaf/rank2-sha-recovered-1717；最近根原生pull尝试为12:46:27 UTC，失败在启动前。原始任务继续，数学程序只在Actions运行。

### R1534：原Robert导数的全局单位饱和与本原类数

把原完整torsion Robert单位真正norm到F_n=K(E[p^n])D_n；其物理η共轭格自由，两个真实权X=χ、Y=jχ的Kummer像分别为0及原d_p的准确尺度。令h=min(n,vp(d_p))，则e(U/C)[p^n]含O/p^n⊕O/p^h；所有old惯性和根单位均付清。保持同一wild群，仅对p′ tame子域作Möbius组合的class-number formula，给有理本原单位指数等于本原普通类群阶，故k_n≥2(n+h)。任一n的k_n<4n足证整个usual主部有限；它也读取d_p有限但非单位的估值。无wild度数清分母，未将总阶等式变成类群的elementary-divisor等式；仍需无穷研究p的实际上界。[完整证明](results/R1534-the-original-robert-derivative-in-the-global-unit-lattice-and-the-primitive-class-group.md)。

实际同步：2026-12-09 13:07:34 UTC，Actions run 48308812696 在部分克隆中实际执行 git pull --rebase origin main；本次已读 origin/main **613db24878b055f7275a48c6218089a624e199a1**；相对前次已读提交，根 README 与本课题 README diff 均为空。

### R1534补证：原Robert角色的实际类群Fitting线性系数

在原分歧条件与全部old区分下使用椭圆单位的真实Rubin–Stark评价理想，得到对偶数环上的Fitt₀恰为p^{min(n,vp(d_p))}ε，而不是仅有单位总指数。在n=1处，实际较大分裂域的物理类群维数恰为1当且仅当原d_p为单位；保留了原导数有限但非单位的完整尺度。[完整证明](results/R1534-the-original-robert-derivative-in-the-global-unit-lattice-and-the-primitive-class-group.md)。

实际同步：2026-12-09 13:29:18 UTC，Actions run 48312781336 在部分克隆中实际执行 git pull --rebase origin main；本次已读 origin/main **5b05a1cd24437a200eed6d8ccaf673ce9a901204**；相对前次已读提交，根 README 与本课题 README diff 均为空。
