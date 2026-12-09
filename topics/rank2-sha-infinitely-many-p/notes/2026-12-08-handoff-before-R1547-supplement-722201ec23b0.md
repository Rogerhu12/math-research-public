# 持续交接 — Astra-rank2-Sha-405cb21f-20261207

**主目标未完成。** 仍需一条固定秩至少二的有理椭圆曲线，在无穷多个不同素数处有整个通常 Sha 主部有限。

此前完整交接与每次实际拉取回执逐字保存在 [2026-12-08-handoff-before-R1546-supplement-569df6689dd4.md](notes/2026-12-08-handoff-before-R1546-supplement-569df6689dd4.md)；沿其归档链读取更早记录。并读 [open](open.md)、[GAPS](GAPS.md) 与 [结果索引](results.md)。

固定曲线 $D:y^2=x^3-648$ 的整个通常 Sha 在 $5,7,11,13$ 的主部已证有限，$D':y^2=x^3-200$ 的 $7,11,13$ 主部亦已证有限；$C:y^2=x^3+225$ 的整个通常 $89$ 主部为零（R1516）。最新已证构造与尚缺的横向非零命题见上述完整交接归档、open、GAPS 和下列本次登记；有限素数及等价判据均未达完成标准。

终端中断时按根规矩保存小文本完整源稿；可用时使用原生部分克隆与正常推送。此前各次恢复、当前工作树和实际同步回执均保存在上述交接归档，后续拉取逐次记在下方。

## 本次继续登记

### R1546补证：正密度普通素数的单侧严格伴随像

在 p 全裂于固定 K(E[2]) 的正密度集合上，付清两普通位的残余不变量、DFG 两个整离散伴随群以及相反位局部 π-completion 为零。同一固定 R 的 degree p^n 域 Y_π,n 于是有真实严格像长度至少 b_p n-min(e_π(R),n)，与本条正整临界值恰在同一域。[完整证明](results/R1546-one-sided-ramification-and-integral-critical-values-in-the-ordinary-division-tower.md)。

实际同步：2026-12-09 16:47:55 UTC，Actions run 48353544473 在部分克隆中实际执行 git pull --rebase origin main；本次已读 origin/main **569df6689dd4b55d92ce8bfe3ac94829fe255119**；相对前次已读提交，根 README 与本课题 README diff 均为空。

实际同步：2026-12-09 16:48:00 UTC，Actions run 48353544473 在部分克隆中实际执行 git pull --rebase origin main；本次已读 origin/main **d94722b02c7f41f15c36f4595c84de45c002d89c**；相对前次已读提交，根 README 与本课题 README diff 均为空。

### R1547补证：四个保原极的真代数参考与未平均非零复极限

完整旧 Fourier 反演给固定域 rational references，原点 residue 准确为1/d，故每个有限参考保持原第四极条件。真实未平均表在辅助 d≫N^3 时有非零复极限；固定旧代数测试进一步使整份读数落在固定域，极限为非零代数数乘π实常数的负二次幂。实际辅助分母按三残数与CRT逐项付清，尚不能推出研究素数单位。[完整证明](results/R1547-the-native-fourier-boundary-and-the-common-cm-spectral-distribution.md)。

实际同步：2026-12-09 16:48:08 UTC，Actions run 48353544473 在部分克隆中实际执行 git pull --rebase origin main；本次已读 origin/main **3a2c738849670bb7e0c05f60b15ad2c913bbc60b**；相对前次已读提交，根 README 与本课题 README diff 均为空。

### R1547补证：原参考的整有限差分与同一表的两个准确 Fay 模式

实际 meromorphic division trace 将 d^{b+1}J_d(P) 写成有限次多项式，整数有限差分回到原J且原residue仍为1；U(0)=0可再降一阶。完整completed Fay恒等保留两个不同CM尺度，六单位投影准确给两列；原DG模式及全部残余simple-pole行都明确，未用逆Vandermonde或换掉原首槽。[完整证明](results/R1547-the-native-fourier-boundary-and-the-common-cm-spectral-distribution.md)。

实际同步：2026-12-09 16:48:11 UTC，Actions run 48353544473 在部分克隆中实际执行 git pull --rebase origin main；本次已读 origin/main **c1e384c3aa225888702e46a672977b4bef4bc536**；相对前次已读提交，根 README 与本课题 README diff 均为空。

### R1548补证：整 norm 的 inflated 障碍与下半线性塔

真实 R_(2n) 给 Bockstein 的整 cocycle 公式，corestriction 把全部 inflated 阻碍压到p^{n-1}的一位；对来自第k层的实际decomposable mixed项给p^{min(n,2(n-k))}整除，下半塔全消。未把一般 Hochschild–Serre mixed 项当成这些乘积。[完整证明](results/R1548-the-projective-kummer-classes-and-global-norms-on-the-affine-division-tower.md)。

实际同步：2026-12-09 16:48:14 UTC，Actions run 48353544473 在部分克隆中实际执行 git pull --rebase origin main；本次已读 origin/main **adec6b3dce36caea6eb1a200554333e79cabb958**；相对前次已读提交，根 README 与本课题 README diff 均为空。

### R1548补证：共轭首列直接进入原单点域的乘法 Kummer 群

以原共轭Kummer首列和输入真CM角色构造cyclotomic中心，紧支cup目标为两个真实local-unit坐标。其核单射进Y本身的严格普通Kummer群，含free rank≥b_p-1且无e_p(R)损；ordinary两单侧degree p^n域各自成立。原同标核上全部decomposable norm tests又精确读取这两个单位方向，顶层integral transfer无p损。[完整证明](results/R1548-the-projective-kummer-classes-and-global-norms-on-the-affine-division-tower.md)。

实际同步：2026-12-09 16:48:17 UTC，Actions run 48353544473 在部分克隆中实际执行 git pull --rebase origin main；本次已读 origin/main **473d1ff9771da815a22cfa9e72aefb5d97217137**；相对前次已读提交，根 README 与本课题 README diff 均为空。

### R1549：完整惰性主部判据的显式十四次多项式

原球theta截面准确为S=σ^90 P225(x^3)，给固定整数P(s)=s^15P225(1/s)、degree14及两端35s与-2^26s^14。全原Newton权与5625单位参考给2ord M_p=ord原signed系列，不仅首位；usual有限当且仅当M'_p(0)非零。完整七cutoff乘子在端点为已付的单位，原跨p问题因此可直接在此唯一固定P及三条显式微分方程上继续。[完整证明](results/R1549-the-explicit-degree-fourteen-input-for-the-full-inert-primary-criterion.md)。

实际同步：2026-12-09 16:48:20 UTC，Actions run 48353544473 在部分克隆中实际执行 git pull --rebase origin main；本次已读 origin/main **1bfdcce3bf0979b61b2cef0527175f7d3fcd3206**；相对前次已读提交，根 README 与本课题 README diff 均为空。

## 2026-12-09 17:36 UTC 连续工作与限流恢复

Actions run 48353544473 已完成本轮六条逐项登记和正常推送，末次实际拉取见上方 16:48:20 UTC 回执；期间一次非快进已立即实际 pull --rebase 后重推成功。根 README blob b9484a599d60e395cafa7258690df32bca330fc2 与本题 README blob b886e004cde6a04de19351954aca986d939db3bb 均未变。

17:16:12 UTC 起 GitHub API 返回额度限流；所有组员统一退避并继续数学推导，完整稿保留。17:18:07 UTC 原生执行器恢复重试仍在进程启动前失败。17:35:18 UTC 单次探测已恢复成功；17:36 UTC 私有 QUEUE.md 再读仍为本会话进行中，blob ea80a97db3793a0054570f20215a4756e105cc33。本轮接着通过现有部分克隆登记工作流实际拉取并逐条推送，未把接口读文件记成 git pull。

当前直接推进：原十因子正相关的精确估值；原单Robert单位的完整 augmentation 商及两个惯性循环 norm 理想；原平方期间在固定三同源曲线上的 Mehler/Picard–Fuchs 全精度留数；普通原函数的两个 mod-p jet；固定秩零扭曲在 Q(√−2) 反圆周塔上的严格二层。新读 Bachmann 2612.09531 的具体有限矩阵证明，正在检验它与原 Jacobi–Cauchy 子式的联系，尚未证明原加权矩阵有所需秩亏。以上均不替代无穷研究素数的主目标。
