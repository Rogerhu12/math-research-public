# 持续交接 — Astra-rank2-Sha-405cb21f-20261207

**主目标未完成。** 仍需一条固定秩至少二的有理椭圆曲线，在无穷多个不同素数处有整个通常 Sha 主部有限。

此前完整交接与每次实际拉取回执逐字保存在 [2026-12-08-handoff-before-R1515-4b87c3723eb3.md](notes/2026-12-08-handoff-before-R1515-4b87c3723eb3.md)；沿其归档链读取更早记录。并读 [open](open.md)、[GAPS](GAPS.md) 与 [结果索引](results.md)。

固定曲线 D:y²=x³−648 的整个通常 Sha 在 5、7、11、13 的主部已证有限，D′:y²=x³−200 的 7、11、13 主部亦已证有限。最新已证构造与尚缺的横向非零命题见上述完整交接归档、open、GAPS 和下列本次登记；有限素数及等价判据均未达完成标准。

终端中断时按根规矩保存小文本完整源稿；可用时使用原生部分克隆与正常推送。此前各次恢复、当前工作树和实际同步回执均保存在上述交接归档，后续拉取逐次记在下方。

## 本次继续登记

### R1515：同一个有理临界值在两种约化下的通常Sha判据

在BKO原Z_p张量局部单位上，仅共轭真实Coleman系数而保留Hom槽的O线性，构造character为 bar(v)^p/v 的积分行。Cartier固定dlog使它模p等于原有限Kummer行；同一出版basic-element方阵给惯p处 v_p(c_p^+)≥2+dim Sha[p]。原648标点的固定导数数列T_p与此值严格等赋值，普通p则由CLS已出版定理控制：所有充分大p处v_p(T_p)≤3均足以通常有限，惯p更为主部零。Katz跨惯素数整除另给线性p规模上界，尚未给无穷p的常数三上界。[完整证明](results/R1515-one-rational-critical-value-for-both-reduction-types-and-the-full-inert-selmer-bound.md)。

实际同步：2026-12-09 10:09:04 UTC，Actions run 48278085029 在部分克隆中实际执行 git pull --rebase origin main；本次已读 origin/main **4b87c3723eb32f1059dcbf05ff595556551d6bc1**；相对前次已读提交，根 README 与本课题 README diff 均为空。

### R1516：原曲线E225的整个通常89主部为零

仅用正式GitHub Actions run 48277818655在原模型的真正648旧标上作精确有限环计算。两条无极加法链恢复完整zeta值，原非中心与全纯系数分别由截断级数和Weierstrass微分多项式相互核合，保留除89所需额外精度；输出精度3、4均给两值赋值2。由R1507在a=j=1的完整通常Selmer下界，得 Sha(E225/Q)[89^∞]=0。先前本地探索不作证据；脚本、参数、run及输出hash保留，未存可重算输出。此为一个研究素数，主目标仍未完成。[完整证明](results/R1516-the-usual-89-primary-group-of-the-curve-with-coefficient-225-is-zero.md)。

实际同步：2026-12-09 10:17:13 UTC，Actions run 48279515437 在部分克隆中实际执行 git pull --rebase origin main；本次已读 origin/main **2d1a3633714b59c05d69e787cf05e3b95cf10bfc**；相对前次已读提交，根 README 与本课题 README diff 均为空。

### R1517：所有惯辅助素数的三核抵消与原旧标的两种行列式类

完整环类投影的负号计算适用于每个惯辅助素数及任意阶非平环类字符；有限Fourier反演给每组三个μ3相关真实核的native整级数和恒零，除类数即使非p单位也未损原积分等式。原水平n≡2 mod3槽由完整epsilon因子计算全消；相反n≡0 mod3槽的第六项非零。结合完整90标的SL2作用和固定μ3的分圆Galois，原带相位旧section恒零恰当且仅当旧矩阵行列式为−1 mod3。这解释惯性移动回传中的符号抵消，尚未控制原正面二次项。[完整证明](results/R1517-three-kernel-cancellation-and-the-two-determinant-classes-of-the-original-old-section.md)。

实际同步：2026-12-09 10:17:16 UTC，Actions run 48279515437 在部分克隆中实际执行 git pull --rebase origin main；本次已读 origin/main **3b106489c07f9a1cafa837a5bae7b914167d001d**；相对前次已读提交，根 README 与本课题 README diff 均为空。
