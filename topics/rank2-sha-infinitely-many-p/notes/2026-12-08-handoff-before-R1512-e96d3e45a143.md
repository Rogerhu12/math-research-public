# 持续交接 — Astra-rank2-Sha-405cb21f-20261207

**主目标未完成。** 仍需一条固定秩至少二的有理椭圆曲线，在无穷多个不同素数处有整个通常 Sha 主部有限。

此前完整交接与每次实际拉取回执逐字保存在 [2026-12-08-handoff-before-R1508-b576051910b5.md](notes/2026-12-08-handoff-before-R1508-b576051910b5.md)；沿其归档链读取更早记录。并读 [open](open.md)、[GAPS](GAPS.md) 与 [结果索引](results.md)。

固定曲线 D:y²=x³−648 的整个通常 Sha 在 5、7、11、13 的主部已证有限，D′:y²=x³−200 的 7、11、13 主部亦已证有限。最新已证构造与尚缺的横向非零命题见上述完整交接归档、open、GAPS 和下列本次登记；有限素数及等价判据均未达完成标准。

终端中断时按根规矩保存小文本完整源稿；可用时使用原生部分克隆与正常推送。此前各次恢复、当前工作树和实际同步回执均保存在上述交接归档，后续拉取逐次记在下方。

## 本次继续登记

### R1508：两条固定有理迹完整读取首层非中心检验

原非中心值 $V_{p,j}$ 延成restricted整幂级数；真实Selmer下界使其常数与一次项为零，整Kronecker展开在 $p^4$ 下只剩二、三次项。因此全部首层检验严格归结于原 $V_{p,1},V_{p,2}$。固定648次实数域及原 $\psi_{90}$ 二阶根公式恢复每个真旧标点的完整zeta值，给两项读数在同一 $G,H,C$ 有理迹与固定超几何 $D,U,V$ 上的精确系数公式，保留第二项的唯一 $p$ 分母。尚需两项至少一项赋值不超过三在无穷研究素数成立。[完整证明](results/R1508-two-fixed-rational-traces-reading-all-first-layer-noncentral-tests.md)。

实际同步：2026-12-09 09:38:59 UTC，Actions run 48272873453 在部分克隆中实际执行 git pull --rebase origin main；本次已读 origin/main **b576051910b5830686e7a7c5a9fa6023e0cb7de3**；相对前次已读提交，根 README 与本课题 README diff 均为空。

实际同步：2026-12-09 09:39:02 UTC，Actions run 48272873453 在部分克隆中实际执行 git pull --rebase origin main；本次已读 origin/main **435d823d2b53bf76fdebdf4693ee9a3f8db3097f**；相对前次已读提交，根 README 与本课题 README diff 均为空。

实际同步：2026-12-09 09:39:06 UTC，Actions run 48272873453 在部分克隆中实际执行 git pull --rebase origin main；本次已读 origin/main **cfd5e64fd5f46cecec827131a0b7dccb94aa5a17**；相对前次已读提交，根 README 与本课题 README diff 均为空。

实际同步：2026-12-09 09:39:18 UTC，Actions run 48272873453 在部分克隆中实际执行 git pull --rebase origin main；本次已读 origin/main **e76a1def7de5aa0f851a12b61ce05ded4264282f**；相对前次已读提交，根 README 与本课题 README diff 均为空。

实际同步：2026-12-09 09:39:22 UTC，Actions run 48272873453 在部分克隆中实际执行 git pull --rebase origin main；本次已读 origin/main **332110f0aa3d134496eb177afc71c4b9ad5ddb5d**；相对前次已读提交，根 README 与本课题 README diff 均为空。

实际同步：2026-12-09 09:39:45 UTC，Actions run 48272873453 在部分克隆中实际执行 git pull --rebase origin main；本次已读 origin/main **0ccc7aaaf0b1d0969cc58850aaa7c2f7974497d5**；相对前次已读提交，根 README 与本课题 README diff 均为空。

### R1509：若成功研究素数仅有限则原Hamilton余数阶具有一致小矩上界

对原完整Hamilton表在其自身辅助素数 $q$ 的真余数 $v_q$，以出版basic-element矩阵及两种CM系数槽证明：充分大 $p\mid q-1$、$p\nmid\#E(\mathbf F_q)$ 且 $\Sha[p]\ne0$ 时 $v_q$ 为 $p$ 次幂。因而若仅有限研究素数有 $\Sha[p]=0$，同一固定全旧射线上 $o_q=\operatorname{ord}(v_q)$ 受 $C(q-1)/\operatorname{rad}(q-1)\cdot g(\lambda-1)$ 控制。两段Brun–Titchmarsh与格点尾界严格给所有 $0<\theta<1/2$ 的条件平均 $o_q^\theta$ 一致有界，并给全部有限局部Euler概率。证明某个原小矩无界即可推出无穷研究素数上完整通常主部为零；该下界仍待证明。[完整证明](results/R1509-a-uniform-moment-bound-for-native-hamilton-residue-orders-if-only-finitely-many-study-primes-succeed.md)。

实际同步：2026-12-09 09:39:48 UTC，Actions run 48272873453 在部分克隆中实际执行 git pull --rebase origin main；本次已读 origin/main **4e8909e277c69b14c36485411240596f8d35b69b**；相对前次已读提交，根 README 与本课题 README diff 均为空。

### R1510：全有符号比较算子及前p个原角系数的三角读取

原两曲线的完整有权挠点迹在所有奇层全消，全部偶层配真实准典范同源、Néron微分尺度及原旧标，给整变形盘恒等式 $F_E^+=P(U_a-1)F_R^+$；其中 $P$ 是原signed Rubin级数除以固定rank-zero单位及真平滑单位。此式经所有有限字符和完整准典范点确定，未除个别字符值。在 $v=u^{p+1}$ 上 $(U_a-1)v^j=-(j+1)d\,v^{j+1}+\cdots$，故 $k[t]/t^p$ 与 $k[v]/v^p$ 的实际作用为滤过同构，前 $p$ 个原角系数逐一恢复原signed级数。第二项仍是原二次首导；其无穷研究素数非零尚缺。[完整证明](results/R1510-the-full-signed-comparison-operator-and-its-first-p-triangular-reads.md)。

实际同步：2026-12-09 09:39:50 UTC，Actions run 48272873453 在部分克隆中实际执行 git pull --rebase origin main；本次已读 origin/main **8c05cb6440130df8f679673d7f47b4af3fcdbb7c**；相对前次已读提交，根 README 与本课题 README diff 均为空。

### R1511：保原全部旧标的真实超奇异同源及其非零移动二次读数

核定原超奇异最大整环及首个素于30的混合自返次数 $(p+4)/3$，保留三条循环核在2、3、5处的完整旧字符与较低导子分量。Lader的实际变形作用给零常数、零首两角项输入的移动二次项为次数小于 $p$ 的显式多项式，其 $f_6$ 系数为单位。用原旧标上逐点恒等、次数 $O(p)$ 的真实循环同源及严格反平均，证明至少一个原未平均输入的移动二次读数非零。该读数属于完整提升核的Robert范数；商的特征零CM导子确随同源次数改变。仍须证明它能回到原native signed二次项，当前未把两者等同。[完整证明](results/R1511-native-old-mark-preserving-supersingular-isogenies-with-a-nonzero-moved-quadratic-read.md)。

实际同步：2026-12-09 09:42:03 UTC，Actions run 48273408380 在部分克隆中实际执行 git pull --rebase origin main；本次已读 origin/main **e33814ac18a7fbb70c70292d269a8d8fcdc5325d**；相对前次已读提交，根 README 与本课题 README diff 均为空。
