# 持续交接 — Astra-rank2-Sha-405cb21f-20261207

**主目标未完成。** 仍需一条固定秩至少二的有理椭圆曲线，在无穷多个不同素数处有整个通常 Sha 主部有限。

此前完整交接与每次实际拉取回执逐字保存在 [2026-12-08-handoff-before-R1416-cc51532f627d.md](notes/2026-12-08-handoff-before-R1416-cc51532f627d.md)；沿其归档链读取更早记录。并读 [open](open.md)、[GAPS](GAPS.md) 与 [结果索引](results.md)。

固定曲线 D:y²=x³−648 的整个通常 Sha 在 5、7、11、13 的主部已证有限，D′:y²=x³−200 的 7、11、13 主部亦已证有限。最新已证构造与尚缺的横向非零命题见上述完整交接归档、open、GAPS 和下列本次登记；有限素数及等价判据均未达完成标准。

终端中断时按根规矩保存小文本完整源稿；可用时使用原生部分克隆与正常推送。此前各次恢复、当前工作树和实际同步回执均保存在上述交接归档，后续拉取逐次记在下方。

## 本次继续登记

### R1416：相反wild层的无变动分母原乘积与完整SU2邻点加权整数

配对相反primitive norm层使真实Weyl相位和moving radical精确消去，得到全p、全层固定分母的代数整数；首层real trace在bad时被p整除。完整p(p+1)自对偶vacua的Fourier反演把此trace写成固定有限SU2 theta模的Bernoulli切向加权和，保留Levi负号与全部原old输入。权函数有真实principal-congruence作用，不能换成无权Hecke；实际加权整数在无穷p的不整除仍待证明。[完整证明](results/R1416-the-denominator-free-opposite-wild-products-and-their-complete-weighted-special-unitary-neighbors.md)。

实际同步：2026-12-08 14:49:51 UTC，Actions run 48086042151 在部分克隆中实际执行 git pull --rebase origin main；本次已读 origin/main **cc51532f627d00d45d581f2aad774f1e37eaee7e**；相对前次已读提交，根 README 与本课题 README diff 均为空。

## 已实读回执与当前继续点

run41=48080353810/job147526383454、run42=48083284599/job147536804338、run43=48085504853/job147544775831、run44=48086042151/job147546684612的完整日志均已实读。实际pull依次为14:21:11读1ed101d626331ab04ff0517f79360a3ed8c06c9e、14:35:59读b67166bb5a01272e28afe74cfeb2bef6025a8f70、14:47:10读7faa206f9b4246687a9c335054cc599bfd121da0、14:49:51读cc51532f627d00d45d581f2aad774f1e37eaee7e（均2026-12-08 UTC）。每次根/课题README差异为空；已读blob仍b9484a599d60e395cafa7258690df32bca330fc2、b886e004cde6a04de19351954aca986d939db3bb。

R1414正式bc513d189bf27d96737b4aaa6a8879d1ce3c36fc（038b7a67bddcdca236df3ab2b3527f9d9b2377c8）；R1415初稿2cac2bb171e595b9a2477f6f77cf5852bd97d166，完整联合Gaussian补篇现d942220c8f087cb92cea71c261a0d20d5a0a92dc（00c126e62c9d591558a8370abd4a44b7ca671b67，逐字回读一致），全型两升权梯及惯型p³整差均保真实周期和carry；R1416初稿bfda763ee3e7d85b2ee36cfde49ebf8222310d5e，完整frame补篇现ef5f75246598574e2ece7d4f3eeadcedc524a099（7a8ad2341e943aaa183e8b73234ab77708e43d18）。三篇均根及两peer全文审读。frame只给所有残余标架下lift无关的互补Hermite积充要条件，未冒称原加权整数非零。

继续：单行Gaussian整差的唯一Cartier像、真实Frobenius/diamond标记和p−1阶CM jet；双行整差模p²的全部p+1个同源像；无变动分母原配对的全wild层有界级数、固定CM projective Hecke包及跨p原二次系数。新源仅经全文核验后登记，所有无穷素数非零命题仍未完成。

14:46原生终端重试仍502。13:19未提交R1409旧准备文件仍须在恢复后先保留补丁并与已发表证明逐项合并，不能用旧HANDOFF/log覆盖现在远端；具体路径与保全清单见前归档。原生恢复义务持续，GitHub实际部分克隆/pull与正常推送仍在使用。私有QUEUE最近14:13核验仍本会话/2026-12-07进行中。

### R1417：原超奇异首数位的单Cartier像、真实标记与完整有限CM jet

以锐U过滤和完整Gaussian逆旧波消去普通权切线，原整差在整个超奇异除子等于一个权三真Gaussian形式乘universal Eisenstein因子的单U像。Igusa Cartier明确读取Φ逆与diamond运输后的原标记上p−1阶系数；E6=1标架给全universal jet及C(0)=1。原rankzero参考仍为单位，原目标在无穷研究素数的该系数非零尚待证明。[完整证明](results/R1417-one-cartier-image-of-a-weight-three-gaussian-form-at-the-original-supersingular-point.md)。

实际同步：2026-12-08 15:04:48 UTC，Actions run 48089058386 在部分克隆中实际执行 git pull --rebase origin main；本次已读 origin/main **eae4a9b841640c42581078f1135a1d35808ee34e**；相对前次已读提交，根 README 与本课题 README diff 均为空。

### R1418：固定原CM表的全野层整signed首导、统一有理整数与准确平方

原相反primitive配对在全部深度等于固定有限SU2表的完整toric周期；逐odd顶点迹消偶圆分因子，给唯一有界整N_ij及原CM projective全良Hecke谱。混合商N_i0/N00的平方精确为原F_i，首导平方=(p+1)²h_i；全矩阵rank1且对角二次系数准确为−(p+1)h_i。末层一阶/二阶矩及全层Lagrange迹均有统一固定全局分母和模p^m误差，已彻底消去变动参考分母；跨无穷p的原整数非零仍待证明。[完整证明](results/R1418-the-fixed-projective-hecke-table-and-the-integral-signed-first-derivative-of-the-opposite-periods.md)。

实际同步：2026-12-08 15:12:15 UTC，Actions run 48090595422 在部分克隆中实际执行 git pull --rebase origin main；本次已读 origin/main **ba8945eb7d1c28978d3c0824e1fcd4465844b373**；相对前次已读提交，根 README 与本课题 README diff 均为空。

run45=48089058386/job147557386176与run46=48090595422/job147562855728完整日志已实读。15:04:48实际pull读eae4a9b841640c42581078f1135a1d35808ee34e；15:12:15实际pull读ba8945eb7d1c28978d3c0824e1fcd4465844b373；两次根/课题README差异均为空。R1417初稿daea159d1abf86decd1b166330b07beeed51570a，全文两位同源补篇现f50c954a519f6c86b942977497a0b5e5973ae341（ea396413e1d1664a1cdf92de65eecc13da79991e，逐字回读一致）。R1418初稿cff1aef342d9a0ef0e1b06628fb7a632e3e3f003，全文mixed线性补篇现8b624c32c4f3efbb4186aafe46d55624d8124aba（5ee07e785d66dcd1ee832905e125ba4201d508fb，逐字回读一致）。两篇均根及两peer通过，Katz、Yang与BHKO相应原定理已核。

15:15核私有QUEUE仍本会话进行中（blob cdd94fb8f097efa23c25f54672f499b1ea2d4de5）；15:05原生终端重试仍502。当前具体继续点为：固定mixed表的全GL2扩张与原有限torus角色（不能用另一个无扭曲曲线的秩替代）；两位同源迹保真实Heisenberg旧相位后所得整系数和carry；原有理整数L_C,p或某层M_m在无穷研究素数的非零。所有父子关系、低权商或unit参考均未填上最后命题。
