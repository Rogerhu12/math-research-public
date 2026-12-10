# 持续交接 — Astra-rank2-Sha-405cb21f-20261207

**主目标未完成。** 仍需一条固定秩至少二的有理椭圆曲线，在无穷多个不同素数处有整个通常 Sha 主部有限。

此前完整交接与每次实际拉取回执逐字保存在 [2026-12-08-handoff-before-R1591-cc3d0b2c8459.md](notes/2026-12-08-handoff-before-R1591-cc3d0b2c8459.md)；沿其归档链读取更早记录。并读 [open](open.md)、[GAPS](GAPS.md) 与 [结果索引](results.md)。

固定曲线 $D:y^2=x^3-648$ 的整个通常 Sha 在 $5,7,11,13$ 的主部已证有限，$D':y^2=x^3-200$ 的 $7,11,13$ 主部亦已证有限；$C:y^2=x^3+225$ 的整个通常 $89$ 主部为零（R1516）。最新已证构造与尚缺的横向非零命题见上述完整交接归档、open、GAPS 和下列本次登记；有限素数及等价判据均未达完成标准。

终端中断时按根规矩保存小文本完整源稿；可用时使用原生部分克隆与正常推送。此前各次恢复、当前工作树和实际同步回执均保存在上述交接归档，后续拉取逐次记在下方。

## 本次继续登记

### R1591：Ordinary derivatives of the fixed Rankin product

正密度普通研究素数的每一非平分量，两秩一因子的真研究素数圆分一导均非零，Rankin二导仅余平凡项原曲线二导。[完整证明](results/R1591-the-cyclotomic-derivatives-of-the-fixed-rankin-product.md)。

实际同步：2026-12-10 11:38:43 UTC，Actions run 48537416551 在部分克隆中实际执行 git pull --rebase origin main；本次已读 origin/main **cc3d0b2c8459c45a0aed62813f952020ee181ede**；相对前次已读提交，根 README 与本课题 README diff 均为空。

实际同步：2026-12-10 11:38:47 UTC，Actions run 48537416551 在部分克隆中实际执行 git pull --rebase origin main；本次已读 origin/main **5e1d71035840f224336dfad40edc0ea74b3cd712**；相对前次已读提交，根 README 与本课题 README diff 均为空。

实际同步：2026-12-10 11:38:55 UTC，Actions run 48537416551 在部分克隆中实际执行 git pull --rebase origin main；本次已读 origin/main **6f54531d90967dbab04bd544054ae751d1e5d77d**；相对前次已读提交，根 README 与本课题 README diff 均为空。

### R1592：Sublinear bounds for the whole residual Selmer rank

在一列无界普通研究素数上，原Sel_p维数乘loglog p/p的下极限至多e^(−γ)/2。包含通常Sha可除贡献，未给绝对常数。[完整证明](results/R1592-sublinear-ranks-of-the-original-residual-selmer-groups.md)。

实际同步：2026-12-10 11:38:57 UTC，Actions run 48537416551 在部分克隆中实际执行 git pull --rebase origin main；本次已读 origin/main **55dae979cc4f7227c3dfbdd0578cf4b35676b420**；相对前次已读提交，根 README 与本课题 README diff 均为空。

### 前述登记前的本地重连与下一原对象

本地重连：2026-12-10 UTC，部分克隆 /tmp/rank2-1118 的初读 11:19:14 6699a602ac0be009da30613cf02fed63c3352799，实际 pull --rebase origin main 11:19:22 1b328035ab8f9ec70968ae3e4e7cade8667f92a9、11:21:15 b25d0037b27514b590311578964b919da3b2cd28。终端断开，GitHub 集成限流。新部分克隆 /tmp/rank2-1125 确认前次请求未到远端，实际拉取 11:26:11 801eabb4b8a7ba0ef8b1951c0a339473b5763eab、11:27:11 3263f3609964fb643bebd2b7a574eaac2455c5e5、11:28:25 f6607a5a4bbb291255681d17e8f8e2a6bcca2416。再次断开，/tmp/rank2-1131 部分克隆重新核对请求，11:32:16 实际拉取 8dbc50f699f861bf538491d9ba67945960bdb6de、11:33:32 77e346fc7c9acc4f352762697bee77da81bebecd、11:34:33 ea1ea6bfa607fb4b861c47409ef611f801568892、11:35:27 6687a2571c9a38bfbb16c2b9ad201c94940c7b94。各次都比较了根 README 与本课题 README，均与已读版本相同。原生在多次非快进重试中再次断线，恢复小文本通道后登记至上述 run，含两次被拒后立即 pull --rebase 重推，均已成功。

R1590 的原始积分平均已给定一组小整数代表的精确局部秩。下一原对象是同一方向的代数除点值：对每层作零均值循环原函数，连通处总整，另一素位的分母指数精确为 (h−1−v_p(A)) 的正部。须排除无穷研究素数的全层整性；不能把非平分量的非零当作零均值条件的失败。完整源见[秩](notes/2026-12-10-the-exact-algebraic-rank-of-the-primitive-connected-trace-values-and-the-one-missing-direction.md)、[相反射线](notes/2026-12-10-the-exact-opposite-ray-fourier-transform-of-every-ordinary-cylinder-of-the-original-section.md)、[两素位](notes/2026-12-10-the-two-local-denominator-ideals-of-the-same-cyclic-primitive-on-one-ordinary-ray.md)。

### R1590补证：Independent period translates and the actual residue transform

原积分的不同周期平移在亚纯标架线性独立。原普通一导的任意精度由真留数重构，首位只需2p−1阶。[完整证明](results/R1590-the-connected-trace-defect-and-the-raw-euler-primitive.md)。

实际同步：2026-12-10 11:40:45 UTC，Actions run 48537771192 在部分克隆中实际执行 git pull --rebase origin main；本次已读 origin/main **c03cf2172de6145d0d7aa4f21c9c233c38645637**；相对前次已读提交，根 README 与本课题 README diff 均为空。

### R1590补证：The exact primitive orbit rank for one bounded lift system

每层h≥4，一组小于p^(h+1)的整代表使本原及平凡投影的迹矩阵秩为(p−1)²p^(h−2)/6加通常主部有限指示量；双素数表另给代数数域秩。[完整证明](results/R1590-the-connected-trace-defect-and-the-raw-euler-primitive.md)。

实际同步：2026-12-10 11:40:48 UTC，Actions run 48537771192 在部分克隆中实际执行 git pull --rebase origin main；本次已读 origin/main **e66c130c1c8e059cb13e7db6760a4821f7262628**；相对前次已读提交，根 README 与本课题 README diff 均为空。

### R1592补证：Simultaneous sublinear ranks for many study primes

固定j零有限族在同一批不少于X^(1−o(1))个普通研究素数上同时满足原次线性界，常数可任意接近e^(−γ)/2。[完整证明](results/R1592-sublinear-ranks-of-the-original-residual-selmer-groups.md)。

实际同步：2026-12-10 11:40:50 UTC，Actions run 48537771192 在部分克隆中实际执行 git pull --rebase origin main；本次已读 origin/main **7ebb4cefa05b8064ebfb879e42f09c40eea0876b**；相对前次已读提交，根 README 与本课题 README diff 均为空。

### R1591补证：Two bounded signed factors at every inert study prime

每个好惯性研究素数非平分量的两个真有界有符号组合给出Heegner对数平方乘积非零；平凡分量仍含原曲线零点。[完整证明](results/R1591-the-cyclotomic-derivatives-of-the-fixed-rankin-product.md)。

实际同步：2026-12-10 11:40:53 UTC，Actions run 48537771192 在部分克隆中实际执行 git pull --rebase origin main；本次已读 origin/main **216020b61a16cdb988cacc13b25da3f949fa0f03**；相对前次已读提交，根 README 与本课题 README diff 均为空。
