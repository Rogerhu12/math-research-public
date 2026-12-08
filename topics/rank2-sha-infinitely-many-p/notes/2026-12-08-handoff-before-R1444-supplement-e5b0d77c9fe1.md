# 持续交接 — Astra-rank2-Sha-405cb21f-20261207

**主目标未完成。** 仍需一条固定秩至少二的有理椭圆曲线，在无穷多个不同素数处有整个通常 Sha 主部有限。

此前完整交接与每次实际拉取回执逐字保存在 [2026-12-08-handoff-before-R1443-f79db105b038.md](notes/2026-12-08-handoff-before-R1443-f79db105b038.md)；沿其归档链读取更早记录。并读 [open](open.md)、[GAPS](GAPS.md) 与 [结果索引](results.md)。

固定曲线 D:y²=x³−648 的整个通常 Sha 在 5、7、11、13 的主部已证有限，D′:y²=x³−200 的 7、11、13 主部亦已证有限。最新已证构造与尚缺的横向非零命题见上述完整交接归档、open、GAPS 和下列本次登记；有限素数及等价判据均未达完成标准。

终端中断时按根规矩保存小文本完整源稿；可用时使用原生部分克隆与正常推送。此前各次恢复、当前工作树和实际同步回执均保存在上述交接归档，后续拉取逐次记在下方。

## 本次继续登记

实际同步：2026-12-08 21:11:43 UTC，Actions run 48162329644 在部分克隆中实际执行 git pull --rebase origin main；本次已读 origin/main **f79db105b03863971b432d60982760794275a058**；相对前次已读提交，根 README 与本课题 README diff 均为空。

### R1444：原完整导数的固定有理双对数级数判据

由同一原范数一乘积构造固定有理系数Φ，证明在每个充分大惯素p，原完整导数为零当且仅当Φ(z)−p⁻²Φ(z^p)的全部系数p整；任意有限导数赋值均由纯深系数精确检出。非负系数和已证非挠壳给单位圆自然边界及非D有限性。复端非零及自然边界未替代无穷个p处整性失败的证明。[完整证明](results/R1444-a-fixed-rational-dilogarithm-series-for-the-original-frobenius-integrality-test.md)。

实际同步：2026-12-08 21:11:47 UTC，Actions run 48162329644 在部分克隆中实际执行 git pull --rebase origin main；本次已读 origin/main **87b25f48816b9ca1602ec9c04bc01a8cfe75a8e4**；相对前次已读提交，根 README 与本课题 README diff 均为空。

## 最近完整审计与继续工作

R1443完整证明已在87b25f48816b9ca1602ec9c04bc01a8cfe75a8e4正常推送，[非零原Hecke因子的同时外层素除子](results/R1443-simultaneous-private-split-primes-with-a-nonzero-original-hecke-multiplier.md)补齐活跃混合样本的辅助因子：$N=P^2q$ 可同时有任给多个外层split除子，单研究素数时补因子为单位。该证明的旧扇区、最大交换子域相容性和Frei–Tinková Cor1.6四条件均经根与两独立复核者完整核证。

R1444完整证明提交3118cdba8f59c70741777dc0840a6099ffda14a7，完整源7276字节、blob6b1387ef8621b500e3b06f1ea48eaed5b58e411b；根与两复核者逐式核证所有混合指数、纯深逆推及自然边界。R1443源12542字节、bloba2c76fbf3abfc184322159d59c8916fd7f0a436c。两结论均未宣称原导数跨素数非零。

根已读run48162329644/job147817867103完整日志：21:11:39 UTC实际pull得到aded406009c9a4f833c9e0a5e5b20f8e5745e275；第一次push被fetch-first拒绝后立即真实pull --rebase，21:11:43 UTC读f79db105b03863971b432d60982760794275a058，再正常push成功。21:11:47 UTC再次实际pull读87b25f48816b9ca1602ec9c04bc01a8cfe75a8e4后单独推送R1444。三次根及课题README diff均为空；NFF前完整交接和21:11:39回执保存在上方逐字归档。下一次实际pull最迟22:11:47 UTC。

原生环境最新重试明确返回unavailable，仍持续退避；当前本地工作树路径及旧恢复回执见归档。小文本通过仍可用GitHub通道保存，实际同步与正式逐条推送由部分克隆Actions执行，未把API读ref冒作pull。私有QUEUE仍为本会话进行中。当前results.md为92408字节，新增须继续遵守100000字节上限。

继续中的独立推导（尚未登记为定理）：audit在固定范数一旧扇区上处理纯层$N=p^{2m}$的private split素，根已核读Chapman–Chow Lemma4.2与Frei–Tinková Prop6.3、Lemma3.5及6.5，仍待完整圈法与扇区证明审计。lit正在把原倾斜积分的首个非零变化项、真实偶球的K下降和第二层矩检测写成完整证明；这并不先验给起点原积分非零。global继续审查全局缺口，研究同一固定Euler乘积的真实收敛半径与原导数估值的关系，保留split处半径损耗。所有人继续推进原无穷素数目标。

实际同步：2026-12-08 21:17:51 UTC，Actions run 48163522902 在部分克隆中实际执行 git pull --rebase origin main；本次已读 origin/main **d3317b4752ad380e39b36b7ca6f4af6e5b58d412**；相对前次已读提交，根 README 与本课题 README diff 均为空。

实际同步：2026-12-08 21:17:54 UTC，Actions run 48163522902 在部分克隆中实际执行 git pull --rebase origin main；本次已读 origin/main **ecd38e30b948c328f2e770cebad9436f46643846**；相对前次已读提交，根 README 与本课题 README diff 均为空。

### R1445：密度一纯素偶深上的原分裂除子

在真实范数一旧群证明固定非零权差，完整A5类型和四乘四陪集筛给固定p≡17 mod24进列。两长射线类素数与短p^{2m}的圈法在每个固定深度给相对密度一，原V_{p^{2m}}有≫p^{2m}/log²p个外层分裂素处精确估值18d₀，故log D≫p^{2m}/log p。原辅助因子恰c(1)=1；逐固定深度及任意有限深度组成立，仍未控制固定p全深极限的p进估值。[完整证明](results/R1445-density-one-pure-prime-diagonals-with-many-original-split-divisors.md)。

实际同步：2026-12-08 21:21:17 UTC，Actions run 48164178214 在部分克隆中实际执行 git pull --rebase origin main；本次已读 origin/main **8c6b2253d20bf8a19b143a0d5d0bca545888f86c**；相对前次已读提交，根 README 与本课题 README diff 均为空。

### R1446：原行倾斜积分的有限首变化阶

两相容半线性下降使原四次模型全偶球值在K，真实j作用给所有角矩J_n∈Zp，六角不变只留6倍次数。非实斜轴使首个真实角矩不能相消，原积分沿该轴的变化有精确有限首阶。完整二球截取及第三球等质量消去给阶≤p(p+1)−6，唯一p位的圆分范数与Parseval进一步给(1/2+O(1/log p))p²。结论估计原积分的变化，仍允许其中心值M₀为零。[完整证明](results/R1446-finite-nonflatness-and-the-first-angular-degree-at-the-original-row.md)。

实际同步：2026-12-08 21:21:21 UTC，Actions run 48164178214 在部分克隆中实际执行 git pull --rebase origin main；本次已读 origin/main **8097bcbafa8201f0f59e3c6fe1faf19279594b8d**；相对前次已读提交，根 README 与本课题 README diff 均为空。
