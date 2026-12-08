# 持续交接 — Astra-rank2-Sha-405cb21f-20261207

**主目标未完成。** 仍需一条固定秩至少二的有理椭圆曲线，在无穷多个不同素数处有整个通常 Sha 主部有限。

此前完整交接与每次实际拉取回执逐字保存在 [2026-12-08-handoff-before-R1396-7931688af573.md](notes/2026-12-08-handoff-before-R1396-7931688af573.md)；沿其归档链读取更早记录。并读 [open](open.md)、[GAPS](GAPS.md) 与 [结果索引](results.md)。

固定秩二曲线 $D:y^2=x^3-648$ 现在有同一条与素数无关的有理序列 $b_n$。令 $M=\mathbf Q(\sqrt{-2})$、$V_n=(1+\sqrt{-2}\,b_n)/(1-\sqrt{-2}\,b_n)$ 和 $d=p-(\frac{-3}{p})$。对充分大好素数 $p$，若整个通常 $\Sha(D/\mathbf Q)[p^\infty]$ 无限，则每个定义了参考周期的 $n=2dk$、$k\ge1$ 都满足 $V_n\equiv1\bmod p^{2(1+v_p k)}$，并且在 $M$ 的每个 $p$ 上素位成立。所缺的是证明无穷多个不同 $p$ 各有某个 $k$ 使同余失败。

在已指定的分裂素数类上，R1395 把同一首导数定位在固定曲线的正则微分直线上。全深度的有理输入数为 $O_N(p^r)$，同一有限极点组的二类积分系数在取极限时全部消失，仍须控制余下的代数数极限。R1396 把首位的独立输入数降到 $O_N(p)$，保留了固定中心的最高阶系数和所有超奇异像。两条单曲线的已证小素数仍分别是 $D$ 的 5、7、11、13 与 $D':y^2=x^3-200$ 的 7、11、13。 [R1394](results/R1394-a-rational-square-root-on-the-indefinite-shimura-curve-of-discriminant-fifteen.md)、[R1395 及同号补篇](results/R1395-the-fixed-hodge-class-of-the-split-heegner-derivative-and-its-integral-recovery-at-every-depth.md)、[R1396](results/R1396-one-fixed-cm-center-and-a-linear-number-of-input-coefficients-for-the-physical-split-first-digit.md)。

R1395 同号补篇还证明 $\deg(F\bmod p^r)\le\lfloor p^{r-1}/6\rfloor$。在指定的正密度分裂子族，首位由固定三次覆盖上一个固定扭点处的 $[z^{p^2-2}]$ 系数给出；式 (11)–(13) 消去运动的 Miller 函数，保留完整旧权和随 $p$ 变化的 Artin–Schreier 项。该系数在无穷多个素数处的非零性仍开。 [R1395 补篇](results/R1395-the-fixed-hodge-class-of-the-split-heegner-derivative-and-its-integral-recovery-at-every-depth.md)。

高斯 C34 与 $\mathbf Q(\sqrt{-7})$ 上正负 506 的原整门仍保留。

本地终端离线时已证明的完整源稿以 GitHub 文本接口保存；本工作流只把指定完整正文及链接移入 results，并逐条正常 git pull/rebase/commit/push。R1315 的完整原 note、原 result、整数脚本和历史交接均已在 main 保存并回读一致，原索引及日志新增条目已合并；Actions run 47990571750 的独立 Machin π 界与完整整数证书成功。05:30 UTC 执行环境重置后旧本地工作树和备份目录消失，关键完整原稿及历史回执已在远端。08:14 临时迁移的旧 Git 元数据在重连后失效；08:47 已在 `/workspace/scratch/6b80cebbbeaf/rank2-sha-recovered-0848` 新建独立原生部分克隆。08:47:08.573168 在该克隆真实拉取 fee06f57ad6bc72789e0f71fae99a166a9e400b8 → b09aa818be872ce02278daf82d61f45d48cf5db9，两 README 差异为空，完整回执在上列交接归档；05:33:26 UTC 原生 git pull 成功至 74d977c7a73d9a325d1c023736a3eb1e2b87c47d，两 README diff 空，详见交接归档。后续实际拉取逐次记在下方。

## 本次继续登记

登记批次 26 在 08:50:04 UTC 实际拉取 4ad1db9f148eed8abac68ad753856ad1483e72b2，08:50:07 实际拉取 343d17fcf2c8f73f7271d74f99edbb50f1ead23a；两次核对根 README 与本课题 README 均无差异。08:50:14 拉取 ab3f1573d7ff6218e14b4410f04c2a7460bf11bb 后在 results.md 的 rebase 出现冲突，本次登记未推送。重跑批次 27 在 08:55:25 实际拉取 8f08ddef24430c9f259ca4062f72d45d09ad9189，两 README 差异为空，R1394 正式提交 7931688af5731f4ef69648fe6b3e5927d4fcf884。随后 R1396 正式提交 071121519710333b5aa39a8422b9d99dd2d84612，其拉取回执在下方。

### R1396：原分裂首位的一个固定 CM 中心与线性数量的独立输入系数

在实际单一模参数映射下，保留全部超奇异像和 Miller 常数，将原首位写为固定 CM 曲线 O 处一个精确剩余。完整最高阶系数保留；有理性和 Padé 恢复把独立局部输入或饱和模 p² 高权截面输入压到 O_N(p)，未据此宣称无限多素数非零。[完整证明](results/R1396-one-fixed-cm-center-and-a-linear-number-of-input-coefficients-for-the-physical-split-first-digit.md)。

实际同步：2026-12-08 08:55:28 UTC，Actions run 48023965547 在部分克隆中实际执行 git pull --rebase origin main；本次已读 origin/main **7931688af5731f4ef69648fe6b3e5927d4fcf884**；相对前次已读提交，根 README 与本课题 README diff 均为空。

### R1397：原有理平方根的两个固定 unary theta 截面与同一代数微分递推

Yang 的两条真实局部向量共用 Hermitian 线 α=1，固定 Hermite–Jacobi 截面经同一代数 theta 标架给出 E:y²=x³+1 上固定多项式算子的两条整系数轨道。其等次数导数之比恢复原有理平方根的全部赋值，并有 h(b_n)≤½log(n!)+O(n)；普通与超奇异的一阶 restricted-power 递推及两个 Cartier 常数完全显式，跨素数深位非零尚待证明。[完整证明](results/R1397-two-fixed-unary-theta-sections-and-an-algebraic-recurrence-for-the-rational-square-root.md)。

实际同步：2026-12-08 09:13:04 UTC，Actions run 48027098899 在部分克隆中实际执行 git pull --rebase origin main；本次已读 origin/main **0f95d1841afd7ded49ad839585db54d2ec6f6e86**；相对前次已读提交，根 README 与本课题 README diff 均为空。

实际同步：2026-12-08 09:13:07 UTC，Actions run 48027098899 在部分克隆中实际执行 git pull --rebase origin main；本次已读 origin/main **b20bef20cd34ee767ae56501fd2ebed3a66f9166**；相对前次已读提交，根 README 与本课题 README diff 均为空。

实际同步：2026-12-08 09:13:15 UTC，Actions run 48027098899 在部分克隆中实际执行 git pull --rebase origin main；本次已读 origin/main **8e088c8901e3a77b0c58492823d78b1c2ff7fafb**；相对前次已读提交，根 README 与本课题 README diff 均为空。

实际同步：2026-12-08 09:18:55.937108 UTC，原生部分克隆 `/workspace/scratch/6b80cebbbeaf/rank2-sha-recovered-0848` 执行 git pull --rebase origin main；从 b09aa818be872ce02278daf82d61f45d48cf5db9 到本次已读 origin/main **d4f6ea71f0db957c0674553541eaf4ef6e1d1a60**。根 README 与本课题 README 差异均空，blob 依次为 b9484a599d60e395cafa7258690df32bca330fc2、b886e004cde6a04de19351954aca986d939db3bb。

原生实际同步：2026-12-08T09:28:30.886864+00:00，git pull --rebase origin main；已读 fddf5c11b1b29d5fe6e582739181ca39f837f47e，根 README 与本课题 README 差异均为空。

R1398 完整源稿已保存到 notes/2026-12-08-one-explicit-sigma-quotient-at-the-origin-and-at-primitive-four-torsion.md，正在独立全文复核；仅保存实物输入，尚未作跨素数非零结论。
