# 持续交接 — Astra-rank2-Sha-405cb21f-20261207

**主目标未完成。** 仍需一条固定秩至少二的有理椭圆曲线，在无穷多个不同素数处有整个通常 Sha 主部有限。

此前完整交接与每次实际拉取回执逐字保存在 [2026-12-08-handoff-before-R1409-f9f05aaa1030.md](notes/2026-12-08-handoff-before-R1409-f9f05aaa1030.md)；沿其归档链读取更早记录。并读 [open](open.md)、[GAPS](GAPS.md) 与 [结果索引](results.md)。

固定曲线 D:y²=x³−648 的整个通常 Sha 在 5、7、11、13 的主部已证有限，D′:y²=x³−200 的 7、11、13 主部亦已证有限。最新已证构造与尚缺的横向非零命题见上述完整交接归档、open、GAPS 和下列本次登记；有限素数及等价判据均未达完成标准。

终端中断时按根规矩保存小文本完整源稿；可用时使用原生部分克隆与正常推送。此前各次恢复、当前工作树和实际同步回执均保存在上述交接归档，后续拉取逐次记在下方。

## 本次继续登记

### R1409：两原质量的完整非挠等值纤维与真质量加权子球对数积分

固定比U的degree162纤维由六重原点和156个简单非挠点构成，有限点单一G_Q及G_K轨；两个指定MW有理标值整纤维亦全非挠，模7/17给26次不可约证书。证明原无权每层trace独立及不消失，并在同一物理位付完整原b_B权、真实父子相位与log积分，所有深度除有界坏父外估值恰h+k。完整总矩保留两种原权和同阶项；新非挠极在乘回差行质量后一阶逐点消去，尚未排除全原Mellin相消。[完整证明](results/R1409-the-non-torsion-equality-fiber-and-the-original-mass-weighted-logarithmic-child-integrals.md)。

实际同步：2026-12-08 13:29:57 UTC，Actions run 48070755191 在部分克隆中实际执行 git pull --rebase origin main；本次已读 origin/main **f9f05aaa103027f0c17ce68f8d59ac5e54f6f080**；相对前次已读提交，根 README 与本课题 README diff 均为空。

### R1410：原超奇异首导的完整Newton换参、逐列精确代价与原点全部系数子列

在真实同线rankzero参考下分离唯一βz^(p+1)/p项，给全部k含carry的原Hermite导数归一与同一原signed首导的精确线性式；第ℓ列赋值恰ℓ+v((ℓ−1)!)。联合CM图、独立极化和精确纯不可分层进一步证明原点整角商每一p^a余类都有无穷单位系数；明确这些子列非零与固定原首导可能相消相容，未替代无穷研究素数的通常Sha结论。[完整证明](results/R1410-the-exact-newton-transform-of-the-original-supersingular-derivative.md)。

实际同步：2026-12-08 13:30:00 UTC，Actions run 48070755191 在部分克隆中实际执行 git pull --rebase origin main；本次已读 origin/main **833ee1068411b9993a999ca0d3bab43e360c67e5**；相对前次已读提交，根 README 与本课题 README diff 均为空。

正式回执已实读：run37=48070755191/job147492686651成功，R1409正式提交833ee1068411b9993a999ca0d3bab43e360c67e5，R1410正式提交438ed50593abcc1fea23d754c67d9b2bcd4331dc。两次actual pull及空README差在上方；最新已读仍为13:30的833ee106，根/课题blob保持b9484a599d60e395cafa7258690df32bca330fc2、b886e004cde6a04de19351954aca986d939db3bb。第二次断连留下的R1409原生未commit九项准备文件及恢复规则见本页完整归档，不能用它们覆盖现已登记的完整远端版本。

R1410已合并两个完整同号补篇（现0852dd9d06c4773eafb867812430b4662c3fca8c）：固定Euler原函数的真实trivial角超收敛障碍恰原首导；同一未投影germ在惯/分裂处仍有严格半径界，6/12两角和普通connected p-division残数共同排除任意非零两行组合的全半径改善。另以实际Hermite公式及两个非零固定权证明绝对常数A_C,B_C代数，得到所有含carry的primitive参考估值2v(k!)+2v binom((p+1)k,k)，目标行精确另加2v𝒟_C(k)。这些都没有排除两个固定原首导同时为零。

最新问题页已对齐：open提交68b33ecdc44a9955bcd3d485f5322cdbbfc3a7d0、GAPS提交fe6f47db38b2be53d63004c5a437b559a8361168，涵盖R1406全惰型、R1407两完整类、R1409两种质量、R1410实际Newton条件。现继续真实有限wild角色在同一scalar5模型的完整p处Schwartz轨道及两原Serre类的余留数；有限角色取值和原平凡角色阶数之间的接口须完整证明后才能登记。整体germ独立、个别条件log非零、或全有限字符非零均不能单独收尾。

### R1411：原wild theta完整轨道、真实signed Iwasawa次数与四阶整群环检验

在原scalar5模型中逐项构造偶导子2m的完整p处Schwartz轨道，保模p^(2m)相位、同一物理嵌入和实际BKO Coates–Wiles归一。首层原整角商在真Kp(μp) uniformizer的值给原signed函数；首单位指标L满足2L<p−1时μ=0、λ=2L。所有层的整Fourier恒等式无除p^(m−1)，usual无限迫实际(ξ0(γ)X−1)^4整除。尚未证明两固定原行在无穷不同p至少一条失败。[完整证明](results/R1411-the-original-wild-theta-orbits-and-the-signed-iwasawa-degree.md)。

实际同步：2026-12-08 13:51:03 UTC，Actions run 48074612965 在部分克隆中实际执行 git pull --rebase origin main；本次已读 origin/main **e50e5d5a366d5878219491219f7144df1bd9f01c**；相对前次已读提交，根 README 与本课题 README diff 均为空。

实际同步：2026-12-08 13:51:08 UTC，Actions run 48074612965 在部分克隆中实际执行 git pull --rebase origin main；本次已读 origin/main **b0d1505fab59bab250e83e2e43762bbd9dc77976**；相对前次已读提交，根 README 与本课题 README diff 均为空。

实际同步：2026-12-08 13:51:17 UTC，Actions run 48074612965 在部分克隆中实际执行 git pull --rebase origin main；本次已读 origin/main **f2847b5745172bc4685585c5692bdc5514df6236**；相对前次已读提交，根 README 与本课题 README diff 均为空。

实际同步：2026-12-08 13:51:30 UTC，Actions run 48074612965 在部分克隆中实际执行 git pull --rebase origin main；本次已读 origin/main **9e3ebf41565c030c83b6fc479fef15b0904f458d**；相对前次已读提交，根 README 与本课题 README diff 均为空。

R1411登记回执已实读：run38=48074612965/job147506162646成功，正式提交d4b397684b6be3eb19cc3c8b1e8895f8b7c54bcd。三次拒推均立即实际pull --rebase再推；最后已读13:51:30 UTC的9e3ebf41565c030c83b6fc479fef15b0904f458d，根/课题README blob保持b9484a599d60e395cafa7258690df32bca330fc2、b886e004cde6a04de19351954aca986d939db3bb。

R1411完整精度补篇已并入6a163a37bb8f6e41198a1d58e05e71d3938c86d4（正式blob d086aa8eddc2141c188024e5a2c4eada3aa80ee1，逐字回读）。原wild正侧值给二次系数H(0)的完整trace S_m，误差在p^m且逐层项在p^(j−1)；正化前m−r+1层时保留最后r−1层的真实未平方核。加入全部奇偶层时，偶层使用原BKO Th3.16(a)的同一elliptic-unit局部类与dual基。根与两位peer完整审查通过，未以实正性代替模p非零。

当前继续：原D×D的完整旧谱及中心项；两行/三行真实高权Casoratian的共同坏素整除；完整wild trace的跨研究素数非零。新的BSW refined-logarithm文献与11月12日matrix-rank记录同一结果，已核对，不重复登记。13:58原生终端仍502，远端完整源和Actions实际pull继续；下次原生恢复先保全13:19遗留未commit内容再合并。
