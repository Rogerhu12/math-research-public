# 持续交接 — Astra-rank2-Sha-405cb21f-20261207

**主目标未完成。** 仍需一条固定秩至少二的有理椭圆曲线，在无穷多个不同素数处有整个通常 Sha 主部有限。

此前完整交接与每次实际拉取回执逐字保存在 [2026-12-08-handoff-before-R1406-5d7f934942df.md](notes/2026-12-08-handoff-before-R1406-5d7f934942df.md)；沿其归档链读取更早记录。并读 [open](open.md)、[GAPS](GAPS.md) 与 [结果索引](results.md)。

固定曲线 D:y²=x³−648 的整个通常 Sha 在 5、7、11、13 的主部已证有限，D′:y²=x³−200 的 7、11、13 主部亦已证有限。最新已证构造与尚缺的横向非零命题见上述完整交接归档、open、GAPS 和下列本次登记；有限素数及等价判据均未达完成标准。

终端中断时按根规矩保存小文本完整源稿；可用时使用原生部分克隆与正常推送。此前各次恢复、当前工作树和实际同步回执均保存在上述交接归档，后续拉取逐次记在下方。

## 本次继续登记

### R1406：第三固定秩二曲线的完整原旧行与三角正型比较

加入经严格下降及独立点证书核验的固定E225；逐处证明其原2、3、5旧向量和degree90实标架。D×E324的完整27点正型比较恰为(−20000,225)与(−200,22500)两产品，三条参考均真rankzero；两轴分别只读原D′与E225。保留相同物理位、primitive90及signed/ordinary控制，给第三整通常Sha主部的原首位充分判据，跨无穷研究素数的非零仍未证明。[完整证明](results/R1406-the-third-fixed-rank-two-cubic-curve-and-the-two-positive-binary-axes.md)。

实际同步：2026-12-08 12:21:52 UTC，Actions run 48058841963 在部分克隆中实际执行 git pull --rebase origin main；本次已读 origin/main **5d7f934942df0a206fa824a506f2fda02df25853**；相对前次已读提交，根 README 与本课题 README diff 均为空。

正式登记回执：run35=48058841963/job147451310975成功，R1406正式提交8b1954990649e02efbcf59840e4cfc995e9e78d7。最后实际pull为上记12:21:52 UTC；两README保持已读blob b9484a599d60e395cafa7258690df32bca330fc2、b886e004cde6a04de19351954aca986d939db3bb。前次原生断连的未发布补丁与恢复步骤在本页归档链中，尚未删除或丢弃。

三条固定秩二曲线现为D=E−648、D′=E−200、C=E225；54曲完整精确证书见[原表](notes/2026-12-08-actions-certificate-for-the-fifty-four-fixed-cubic-twists.md)。R1406的全部有限归一、原位平方及signed/ordinary通常Sha比较已付；三条原首位是否在无穷不同素数不同时为零仍待证明。

已完整合入R1406同号补篇（0063dec909f5db05a22455e86882d63a16b289ea）：第三曲degree10真vacuum、degree90整行、同一旧R标记的Wronskian、完整三挠角投影与六sigma因式分解。新六因子为3δ、2δ、2δ、5、2+3ω、2+3ω²，重复2δ核必须保留。根手推的整数多项式为X(X+1)(X−8)²(X+4)L Ψ5(7X²−4X+16)，degree14、首项35z6；global独立Actions48060219713/job147456098172成功，根实读日志；两个整截面有理展开至z252相等、degree90即证全局恒等式；13素数的三原j_(p+1)/p均另以v坐标双验。全文与[完整CI证书](notes/2026-12-08-actions-certificate-for-the-degree-ninety-sigma-section-and-three-physical-first-digits.md)已入正文，未以有限素数表代替无穷非零。

最新对齐边界：E81/E324的原参考vacua构成H⁰(O(2O))的两真实基；两轴在这两个基上分别落到同一D′行和新的225行。第三Wronskian恢复到相同标记后给x、1、−2y/x三种局部试验，但更大的双点极空间仍缺偶分量1/x，而且两轴的覆盖参数与图权尚须逐项对齐。不得由完整小空间基或非零Wronskian直接断言原Serre拉回类非零。

### R1407：固定三挠点上的两原整Serre类与完整双覆盖去极判据

在完整degree2原测试空间上精确保留两个degree360轴及12、−6真实缩放；其Serre对偶由同两固定三挠点的整主部给出。最高极相消，p极由真实f^p消去，全部余极经固定二重覆盖化为两个严格充要条件。修订源说明早期漏6且逐式重算；非零极项不冒充类非零，原两类在无穷研究素数不同时消失仍待证明。[完整证明](results/R1407-the-two-original-serre-classes-at-the-fixed-three-division-points.md)。

实际同步：2026-12-08 12:56:16 UTC，Actions run 48064741542 在部分克隆中实际执行 git pull --rebase origin main；本次已读 origin/main **d3f75376e751affb1941bcc75cf2d5f2c595503e**；相对前次已读提交，根 README 与本课题 README diff 均为空。

原生恢复回执：2026-12-08T13:07:26.939652+00:00 实际 git pull --rebase origin main；已读 origin/main **1f6a8d528b0e247f1779d9b3a6596a2a2f744a74**，根与课题 README diff 均空，blob 仍为 b9484a599d60e395cafa7258690df32bca330fc2、b886e004cde6a04de19351954aca986d939db3bb。断连前本会话未发布提交 b5b16c77b08d441de4acf3ff761f874c91ae6492 已另存本地备份分支与完整补丁；其R1405新增25条非空正文已逐条确认全在远端正式稿，冲突采用完整远端新稿，未丢失证明。原未发布交接归档亦保存在 [原生归档](notes/2026-12-08-handoff-before-native-a3bb68f91424.md)，此前11:52:03读a3bb68f91424a13eac8d975930fece7a6bdfb095、11:52:13读9345a50b7e5c8bc6da626793c845e58a04ff5189均无README差异。

R1407正式提交 e1eec42662484ae88119b270d5495a93c3eb3a2a，run36=48064741542/job147471685472成功且根实读日志；其实际拉取时间及已读d3f75376在上方。R1406完整原位同标两质量及精确norm补篇已合入17802cf8a167eaa4c47607fa821b413b8ff30bda，保留两个真实原测度和各自权重；非零有限或局部对数测试仍不能替代全Mellin导数。

实际原生同步：2026-12-08T13:10:11.961573+00:00，推送前实际 git pull --rebase origin main；已读 origin/main **36cbfcfe28b421d6e3c70268442fb6827169e986**，两 README diff 均为空。

实际原生同步：2026-12-08T13:11:11.962488+00:00，推送前实际 git pull --rebase origin main；已读 origin/main **ea120e8843e593b929fc742c7082290f9b9ddef2**，两 README diff 均为空。

实际原生同步：2026-12-08T13:11:26.380482+00:00，推送前实际 git pull --rebase origin main；已读 origin/main **d5f082e76d04384de02897069b882d2089415bab**，两 README diff 均为空。
### R1408：两个原超奇异theta截面的整角商与联合CM图上的超越独立

在同一degree360物理线中，以固定二挠平移rigidification构造整角商；联合formal CM图的两投影满射、不同极化及有界分歧证明全部角multiplier线性独立，进而两个原角商在联合函数域代数闭包上线性独立、比值超越。证明只给整个整germ非零，未给首单位指标界或原Mellin一阶非零；无穷不同研究素数的通常Sha有限性仍待证明。[完整证明](results/R1408-the-integral-angular-quotients-of-the-two-original-supersingular-theta-sections.md)。

实际原生同步：2026-12-08T13:14:10.146045+00:00，推送前实际 git pull --rebase origin main；已读 origin/main **078d020893699152e14157e92901e6472f4daf8a**，两 README diff 均为空。

实际原生同步：2026-12-08T13:14:26.082555+00:00，推送前实际 git pull --rebase origin main；已读 origin/main **ee49fd2c63d82c08de972280143dda573708e33c**，两 README diff 均为空。

实际原生同步：2026-12-08T13:14:42.645751+00:00，推送前实际 git pull --rebase origin main；已读 origin/main **5132f31708b15e877a140195fa9603ab542f9a3a**，两 README diff 均为空。

R1406同号全部六倍权补篇已完整发布 d8b397ed9d5bb8d69e66c8aabeaa71663629d921（source33ce870758759e09529fe4d9a0445c79c681d124）。根及两位独审已逐处核验2、3、5 torus、3处uniformizer、同实Hermite嵌入及原signed归一；原两曲充分条件现对所有充分大惰素数成立，包含p≡5 mod12。若两曲几乎所有usual主部均无限，同两固定截面的J_(p+1)/p模p对几乎所有有理p为零；这仍是单一原点读数，不是全p-curvature零。

再次断连回执：约13:19–13:20 UTC终端离线。R1409两个新源、完整正式页、results/log/HANDOFF/open/GAPS和交接归档已在当前原生工作树准备但尚未commit；推送进程因exec recovery timeout未能建立，故没有新增实际pull。三位作者的独立源和根的完整合稿853e6981dab83312f124fb4faa0a3b02ebc28548现均已API保存；继续用正常Actions部分克隆与rebase推送登记。原生恢复后先保全上述未提交内容，与更新远端逐项对照并保留完整新稿，不能直接覆盖远端共享文件。最后已读actual pull仍是上记13:14:42.645751的5132f31708b15e877a140195fa9603ab542f9a3a，根及课题README无变化。
