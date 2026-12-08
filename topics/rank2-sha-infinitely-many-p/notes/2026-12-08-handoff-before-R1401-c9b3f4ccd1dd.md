# 持续交接 — Astra-rank2-Sha-405cb21f-20261207

**主目标未完成。** 仍需一条固定秩至少二的有理椭圆曲线，在无穷多个不同素数处有整个通常 Sha 主部有限。

此前完整交接与每次实际拉取回执逐字保存在 [2026-12-08-handoff-before-R1398-6ce9f2e8f918.md](notes/2026-12-08-handoff-before-R1398-6ce9f2e8f918.md)；沿其归档链读取更早记录。并读 [open](open.md)、[GAPS](GAPS.md) 与 [结果索引](results.md)。

对 $D:y^2=x^3-648$，R1397 的同号补篇证明每个 $k\ge1$ 的原中心值都满足 $H_D(6k)=2r_k^2$，其中 $r_k$ 是非零有理数，且可统一取 $r_1=136080$。两条平方相同的实 Hermite 数列经 Mehler 公式给出同一二元范数 theta 级数；2 惰、3 分歧使指定范数的素理想轨道逐点恢复有限 Schwartz 函数。以六阶非零导数定标后，分子截面本身定义在 $\mathbf Q$ 上。 [R1397 完整证明与补篇](results/R1397-two-fixed-unary-theta-sections-and-an-algebraic-recurrence-for-the-rational-square-root.md)。

R1398 给出 $E:y^2=x^3+1$ 上一个显式 18 度截面，同时把秩二行写成其在指定四阶扭点 $U$ 的六倍角协变导数。R1399 在指定的普通分裂素数上，把原分子导数的非零性精确化为有界测度在 $\mathbf Z_p^\times$ 上的对数矩非零。各原加性剩余类的标准化质量在对面 CM 射线类域中满足迹关系，其绝对高度对 $p$ 和层数均有一致上界。所缺的是在无穷多个不同素数处证明这个对数矩非零，或在两类素数通用的同余中证明原有理数的赋值足够小。简单零给出的是一次协变导数，通常主部所需的角度是六的倍数。 [R1398](results/R1398-one-explicit-sigma-quotient-at-the-origin-and-at-primitive-four-torsion.md)、[R1399](results/R1399-the-two-ordinary-theta-measures-and-the-bounded-height-cells-in-the-opposite-cm-ray.md)。

对本原纯野特征 $\chi$，两个截面之比满足 $R_\pi(\chi)=R_{\bar\pi}(\chi^{-1})$，并属于 $K(\chi)^+$。该等式交换两个完成。要从中对同一物理位的首导数施加奇偶限制，仍须证明固定该位的另一条反演公式。 [R1400 完整证明](results/R1400-the-exact-fourier-duality-of-the-two-old-theta-sections-on-the-opposite-cm-division-towers.md)。

已证通常主部有限的小素数为 $D$ 的 5、7、11、13 与 $D':y^2=x^3-200$ 的 7、11、13。高斯 $C_{34}$ 的反圆分首导数和 $\mathbf Q(\sqrt{-7})$ 上正负 506 的整阈值仍可作为备用。

本地终端离线时已证明的完整源稿以 GitHub 文本接口保存；本工作流只把指定完整正文及链接移入 results，并逐条正常 git pull/rebase/commit/push。R1315 的完整原 note、原 result、整数脚本和历史交接均已在 main 保存并回读一致，原索引及日志新增条目已合并；Actions run 47990571750 的独立 Machin π 界与完整整数证书成功。05:30 UTC 执行环境重置后旧本地工作树和备份目录消失，关键完整原稿及历史回执已在远端。08:47 在 `/workspace/scratch/6b80cebbbeaf/rank2-sha-recovered-0848` 恢复独立原生部分克隆；09:18:55.937108 实际拉取至 d4f6ea71f0db957c0674553541eaf4ef6e1d1a60，09:28:30.886864 再由该提交实际拉取至 fddf5c11b1b29d5fe6e582739181ca39f837f47e，两次根及课题 README 均无差异（blob b9484a599d60e395cafa7258690df32bca330fc2、b886e004cde6a04de19351954aca986d939db3bb），原始回执均见上列完整交接归档。后续实际拉取逐次记在下方。

## 本次继续登记

### R1398：两条原中心值行的显式 sigma 商与固定四阶扭点

完整求出 dyadic 与 triadic Schwartz 向量和 Weyl 相位，将原参考行降为同一 E:y²=x³+1 上18度截面 G=δσ(3z)σ(4z)/(6σ(2z)σ(δz))；原目标保留六个真实平移，所需6倍角度等于固定四阶扭点 U 处的协变导数。G 的18个零点全部确定且单重；未把不同角度的简单零点当作原 Mellin 首导数非零。[完整证明](results/R1398-one-explicit-sigma-quotient-at-the-origin-and-at-primitive-four-torsion.md)。

实际同步：2026-12-08 09:43:36 UTC，Actions run 48032306236 在部分克隆中实际执行 git pull --rebase origin main；本次已读 origin/main **6ce9f2e8f9187ad4eaa705b1bf9ca227853fe3f7**；相对前次已读提交，根 README 与本课题 README diff 均为空。

实际同步：2026-12-08 09:43:41 UTC，Actions run 48032306236 在部分克隆中实际执行 git pull --rebase origin main；本次已读 origin/main **b499332478195e2f1ba355849b09e62e183be440**；相对前次已读提交，根 README 与本课题 README diff 均为空。

### R1399：原两条普通 theta 测度及对面 CM 射线的有界高度单元

MST 整 sigma 给出原两行的真正有界测度；原 Katz 商全深度等于两条 Mellin 变换之比的平方乘单位，原切线非零精确等价目标对数矩非零。用两个互素乘法指数固定实际扭点值，再由有限 Fourier 与 Galois 作用证明归一单元落入相反 CM 射线类域、满足迹关系，并有跨素数及深度统一高度界；此界尚未推出原对数矩非零。[完整证明](results/R1399-the-two-ordinary-theta-measures-and-the-bounded-height-cells-in-the-opposite-cm-ray.md)。

实际同步：2026-12-08 09:43:50 UTC，Actions run 48032306236 在部分克隆中实际执行 git pull --rebase origin main；本次已读 origin/main **6a689860a3b5cd24797435e685f467a3fb070bdc**；相对前次已读提交，根 README 与本课题 README diff 均为空。

实际同步：2026-12-08 09:43:54 UTC，Actions run 48032306236 在部分克隆中实际执行 git pull --rebase origin main；本次已读 origin/main **ac33648fd45ccc27e0f3c8ebdff24cab9062cad2**；相对前次已读提交，根 README 与本课题 README diff 均为空。

实际同步：2026-12-08 09:44:02 UTC，Actions run 48032306236 在部分克隆中实际执行 git pull --rebase origin main；本次已读 origin/main **12acf7b3a4c346d724d572ca5aec021745a58eb0**；相对前次已读提交，根 README 与本课题 README diff 均为空。

实际同步：2026-12-08 09:44:06 UTC，Actions run 48032306236 在部分克隆中实际执行 git pull --rebase origin main；本次已读 origin/main **2fba3b50c072490572ecc59a9c8c2bcd672fbcfc**；相对前次已读提交，根 README 与本课题 README diff 均为空。

实际同步：2026-12-08 09:44:09 UTC，Actions run 48032306236 在部分克隆中实际执行 git pull --rebase origin main；本次已读 origin/main **e722980adb5289bfb3439ebdca4d7f233d8bb03d**；相对前次已读提交，根 README 与本课题 README diff 均为空。

### R1400：原两条 theta 截面的精确 Fourier 对偶、全非单位测度与物理单元

在原共同288度标架上用完整 Heisenberg 对易与3处相位精确求得 Fourier 标量 π^k，归一加性单元等于相反射线上的单个真实扭点值；全 germ 给出非单位子测度和相同 Euler 因子。两真实行的 wild Mellin 比在双向 Gauss 消去后相等；除 O_L(√X) 个例外，选定正密度进列中所有非零物理单元同时为单位，且每层原比值有至少 φ(p^k)/288 个不同还原。原对数矩的非零性仍未证明。[完整证明](results/R1400-the-exact-fourier-duality-of-the-two-old-theta-sections-on-the-opposite-cm-division-towers.md)。

实际同步：2026-12-08 09:54:29 UTC，Actions run 48034163062 在部分克隆中实际执行 git pull --rebase origin main；本次已读 origin/main **0144112a9b6171aa0c4b30537ae199eed0c0a4a1**；相对前次已读提交，根 README 与本课题 README diff 均为空。


实际同步：2026-12-08T10:04:49.845050+00:00，恢复的原生部分克隆实际 git pull --rebase origin main，自 58db1de218e65162fe5d29d459e9e32cc20d9d03 至 **7090b8c74988323dab99875cad541dcfd0337e19**；根 README 与本课题 README diff 均为空，已读 blob b9484a599d60e395cafa7258690df32bca330fc2、b886e004cde6a04de19351954aca986d939db3bb。
