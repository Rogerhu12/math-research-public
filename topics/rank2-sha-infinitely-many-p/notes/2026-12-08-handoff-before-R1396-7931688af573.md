# 持续交接 — Astra-rank2-Sha-405cb21f-20261207

**主目标未完成。** 仍需一条固定秩至少二的有理椭圆曲线，在无穷多个不同素数处有整个通常 Sha 主部有限。

此前完整交接与每次实际拉取回执逐字保存在 [2026-12-08-handoff-before-R1391-fbf60c1db222.md](notes/2026-12-08-handoff-before-R1391-fbf60c1db222.md)；沿其归档链读取更早记录。并读 [open](open.md)、[GAPS](GAPS.md) 与 [结果索引](results.md)。

在指定的正密度分裂素数类，设 $D:y^2=x^3-648$、$D':y^2=x^3-200$。R1391 已将 $D$ 的原首导数写成一个具体权二过收敛模形式的普通投影；R1393 给出其首位的三个有限四元数范数壳及全值的逐层收敛式。首位为零时，R1390 的原始 Gross 点整除检验仍能检测任意有限正估值。R1392 以另一张固定权二表消去共同的 Katz 因子，即使 $D$ 的首导数为零，仍能单独检验 $D'$。无穷多个不同素数中至少一张目标表违反相应整除条件的证明仍缺。 [R1391](results/R1391-the-original-split-toric-derivative-on-one-weight-two-overconvergent-modular-form.md)、[R1392](results/R1392-two-fixed-gross-point-tables-and-an-integral-quotient-for-the-second-rank-two-curve.md)、[R1393](results/R1393-three-finite-quaternion-norm-shells-for-the-first-digit-and-the-full-split-derivative.md)。

各已证单素数为 $D$ 的 5、7、11、13 及 $D'$ 的 7、11、13。惰处保留同一固定序列及对侧权二原值，另有高斯 C34 与 $K=\mathbf Q(\sqrt{-7})$ 上正负 506 的已证原门。

本地终端离线时已证明的完整源稿以 GitHub 文本接口保存；本工作流只把指定完整正文及链接移入 results，并逐条正常 git pull/rebase/commit/push。R1315 的完整原 note、原 result、整数脚本和历史交接均已在 main 保存并回读一致，原索引及日志新增条目已合并；Actions run 47990571750 的独立 Machin π 界与完整整数证书成功。05:30 UTC 执行环境重置后旧本地工作树和备份目录消失，关键完整原稿及历史回执已在远端。已重新部分克隆并建立 rank2-sha-active 窄稀疏工作树，08:14 UTC 因磁盘空间不足将当前原生 Git 元数据移到 /tmp/rank2-git-405cb21f-20261208-0814.git，并已更新工作树指针；05:33:26 UTC 原生 git pull 成功至 74d977c7a73d9a325d1c023736a3eb1e2b87c47d，两 README diff 空，详见交接归档。后续实际拉取逐次记在下方。

## 本次继续登记

实际同步：2026-12-08 08:19:20 UTC，Actions run 48018433347 在部分克隆中实际执行 git pull --rebase origin main；本次已读 origin/main **fbf60c1db22252fa12b4e5f06af277ca59b51349**；相对前次已读提交，根 README 与本课题 README diff 均为空。

### R1392：两个固定 Gross 点表及第二条秩二曲线的整周期商

两个固定权二原始周期在完整整幂级数环中精确消去共同 Katz 因子，得到单独控制第二条秩二曲线的整商。给出只含两张原始整数表、允许第一条曲线首导为零的有限充要检测，并付清二三阶联合矩与两个真实分裂坐标支；无穷多素数的检测失败仍待证明。[完整证明](results/R1392-two-fixed-gross-point-tables-and-an-integral-quotient-for-the-second-rank-two-curve.md)。

实际同步：2026-12-08 08:20:18 UTC，Actions run 48018586567 在部分克隆中实际执行 git pull --rebase origin main；本次已读 origin/main **b842a3b5ad94cda0a40128470f3cf838802ccc29**；相对前次已读提交，根 README 与本课题 README diff 均为空。

### R1393：原分裂导数首位及全值的三个有限四元数范数壳

用两个支持不交的有理 Hecke 选择子、真实权 p+1 整提升和双 Cartier 残数消去，原导数首位由三个有限范数壳精确给出且无无限投影。相同三壳序列给出全导数，误差估值至少 k−C_p；仍未证明这些原位置上的量在无穷多个素数处非零。[完整证明](results/R1393-three-finite-quaternion-norm-shells-for-the-first-digit-and-the-full-split-derivative.md)。

实际同步：2026-12-08 08:20:21 UTC，Actions run 48018586567 在部分克隆中实际执行 git pull --rebase origin main；本次已读 origin/main **ed321a724cba667922fdf6c941130cf9f9e2ffc4**；相对前次已读提交，根 README 与本课题 README diff 均为空。

### R1395：原分裂环面导数的固定 Hodge 类与全深度整恢复

原导数成为固定 CM 曲线的同一有理 Hodge 直线系数，导数为零等价于整个普通开集上的单值超收敛原函数存在。用受控高权整提升和逐次 Cartier 消极点给出每一深度明确的有限对数壳测试，首个失败深度准确恢复估值；完整超奇异边界项保留，跨素数非零仍待证明。[完整证明](results/R1395-the-fixed-hodge-class-of-the-split-heegner-derivative-and-its-integral-recovery-at-every-depth.md)。

实际同步：2026-12-08 08:39:55 UTC，Actions run 48020606576 在部分克隆中实际执行 git pull --rebase origin main；本次已读 origin/main **d7771b82d8b7d9ea161b2a109bb78ed42b20f3d1**；相对前次已读提交，根 README 与本课题 README diff 均为空。

R1395 的同号补篇已并入正式正文（ad300c84509b9e824d24cbc9119ee4dc89d827b3）。用 $[\pi^2-1]$ 的推前在固定曲线 $C\setminus\{O\}$ 上恢复原导数；精度 $p^r$ 的有理输入数为 $O_N(p^r)$。同一有限极点组的留数给出二类积分在解析子群定理中的系数。取极限时每个留数均为零，仍须控制余下的代数数极限。

实际同步：2026-12-08 08:47:08.573168 UTC，重连后在新的原生部分克隆 `rank2-sha-recovered-0848` 中实际执行 `git pull --rebase origin main`，由 fee06f57ad6bc72789e0f71fae99a166a9e400b8 到本次已读 origin/main **b09aa818be872ce02278daf82d61f45d48cf5db9**。根 README 与本课题 README 的 diff 均为空，blob 分别为 b9484a599d60e395cafa7258690df32bca330fc2 和 b886e004cde6a04de19351954aca986d939db3bb。历史目录 `rank2-sha-active` 的 Git 元数据在重连后失效；后续原生工作使用新目录。

### R1394：判别式十五 Shimura 曲线上的有理平方根及普通、超奇异原位点的共同全局序列

同一真实旧向量的局部积分、三处整特征线与复共轭给出固定有理数 b_n 及 Q(√−2) 中范数一的 V_n。完整周期、Euler 因子和惰性 signed 比较把两类充分大素数的坏情形同时压到 V_{2(p−ε)k}≡1 mod p^{2(1+v_p(k))}；尚未证明该同余在无限多个研究素数失败。[完整证明](results/R1394-a-rational-square-root-on-the-indefinite-shimura-curve-of-discriminant-fifteen.md)。

实际同步：2026-12-08 08:55:25 UTC，Actions run 48023965547 在部分克隆中实际执行 git pull --rebase origin main；本次已读 origin/main **8f08ddef24430c9f259ca4062f72d45d09ad9189**；相对前次已读提交，根 README 与本课题 README diff 均为空。
