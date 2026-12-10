# 持续交接 — Astra-rank2-Sha-405cb21f-20261207

**主目标未完成。** 仍需一条固定秩至少二的有理椭圆曲线，在无穷多个不同素数处有整个通常 Sha 主部有限。

此前完整交接与每次实际拉取回执逐字保存在 [2026-12-08-handoff-before-R1584-supplement-1c29cf59878a.md](notes/2026-12-08-handoff-before-R1584-supplement-1c29cf59878a.md)；沿其归档链读取更早记录。并读 [open](open.md)、[GAPS](GAPS.md) 与 [结果索引](results.md)。

固定曲线 $D:y^2=x^3-648$ 的整个通常 Sha 在 $5,7,11,13$ 的主部已证有限，$D':y^2=x^3-200$ 的 $7,11,13$ 主部亦已证有限；$C:y^2=x^3+225$ 的整个通常 $89$ 主部为零（R1516）。最新已证构造与尚缺的横向非零命题见上述完整交接归档、open、GAPS 和下列本次登记；有限素数及等价判据均未达完成标准。

终端中断时按根规矩保存小文本完整源稿；可用时使用原生部分克隆与正常推送。此前各次恢复、当前工作树和实际同步回执均保存在上述交接归档，后续拉取逐次记在下方。

## 本次继续登记

### R1584补证：All place exterior bounds and actual first horizontal weight

补偿tame相位使原F(ζg−1)由一阶真jet读出。权0/1比值高度的k log p主项分别≤1/4、3/4（固定p）。相对幂基乘法格每一非零外幂子式只付q倍原高度；固定前缀范数子式最终非零且有精确Weierstrass赋值。第一阶须保μ_{p+1}数域。[完整证明](results/R1584-the-physical-child-masses-and-their-actual-rank-defects.md)。

实际同步：2026-12-10 09:10:45 UTC，Actions run 48511807124 在部分克隆中实际执行 git pull --rebase origin main；本次已读 origin/main **1c29cf59878a6d4833d7394d23a1a5803974afc6**；相对前次已读提交，根 README 与本课题 README diff 均为空。

### R1583补证：The opposite twists of the two Robert systems and their exact compact dual

真双Robert反向杯保同一barT，各有限层系数有不除次数的Corestriction公式。在Σ上紧H²整嵌入两变量行理想，扩S时只丢旧局部torsion。对严格x的全χ值共同消失等价dΣ(x)=0；仍缺该核和像的维数控制。[完整证明](results/R1583-the-two-towers-of-the-original-marked-prime-unit-and-its-cup.md)。

实际同步：2026-12-10 09:10:47 UTC，Actions run 48511807124 在部分克隆中实际执行 git pull --rebase origin main；本次已读 origin/main **625617cca083973f35ff11cbff6181bdabec043b**；相对前次已读提交，根 README 与本课题 README diff 均为空。

### R1583补证：The true divided Robert system at a split tame conductor

π在λ为M次幂迫旧Euler零，故真系统整除t。残域范数塔上除式单射，Hilbert 90给出原Dλ的下降与确切奇异赋值；在同一CM/Kummer指定点损失恰d，原杯先模掉两条旧单位行。[完整证明](results/R1583-the-two-towers-of-the-original-marked-prime-unit-and-its-cup.md)。

实际同步：2026-12-10 09:36:38 UTC，Actions run 48516270363 在部分克隆中实际执行 git pull --rebase origin main；本次已读 origin/main **7b63eef781b0b870a25da004dba49c1916672256**；相对前次已读提交，根 README 与本课题 README diff 均为空。

### R1582补证：Cassels–Tate for both surviving classes on the order-three Frobenius locus

三循环半数central lifts给原两Selmer类配对1/2，扭曲的2主部恰(ℤ/2)²，中心值非零。旧2、3、5处修正保留在每个模120类；与identity族合并，指数二排除在1 mod 12每个固定进度相对密度11/24。[完整证明](results/R1582-the-second-wild-layer-and-the-original-fixed-curve-angles.md)。

实际同步：2026-12-10 09:36:42 UTC，Actions run 48516270363 在部分克隆中实际执行 git pull --rebase origin main；本次已读 origin/main **e34074e351edf0e3f817cff71956f1d378f8c761**；相对前次已读提交，根 README 与本课题 README diff 均为空。

### R1585：The exact second difference lattice of the original ordinary logarithm

普通原一导在次数N内的二差测试只有一个循环增益，恰D+v_p(D!)位，D=⌊N/(p−1)⌋。给出达到上界的乘法差分多项式，配原参考互补阶严格消周期，无逐项参考分母；短窗另得无Euler的固定二项权。局部总指数主项N log N/2，仍是不同局部行。[完整证明](results/R1585-the-exact-second-difference-lattice-of-the-original-ordinary-logarithm.md)。

实际同步：2026-12-10 09:36:45 UTC，Actions run 48516270363 在部分克隆中实际执行 git pull --rebase origin main；本次已读 origin/main **b3189ddacc1d5ba08deededd242b6813558b3d9b**；相对前次已读提交，根 README 与本课题 README diff 均为空。

### 2026-12-10 09:37 UTC — 同步及当前主线

登记 #223–228 各次拉取时根及课题 README 均未变（blob b9484a599d60e395cafa7258690df32bca330fc2、b886e004cde6a04de19351954aca986d939db3bb）。#224 非快进已立即 rebase 后推成；#226 已先重拉解决 GAPS 竞写。09:04 本地重建会话无回执；09:17 起 GitHub 限流，保留稿件继续推导。原生部分克隆 cd48e4e0cbe0efb1d45b06e782125f70dc168741，检出超时后恢复，09:20:48 fetch/快进后已核 HEAD=origin/main=**3f519e682d19e62d7700fc894d7b96eedb4d5712** 且两 README 未变；命令末超时，重试时终端断开、502，无第二次回执。09:35 接口恢复，#228 逐次真拉取记录如上，三次登记均推成，末提交 74818867ed5c3edc89888997394e6a29f0f5499f。

固定225：R1582的角支撑上界与三循环排除、R1583的两Robert同系数乘积及真辅助素下降、R1584的原子质量和外幂高度、R1585的普通二差精确商均已推进。下一项在同一有理Taylor多项式格下降二差商，算逐次首项、全素成本；Robert一侧核严格群维数，惯性一侧查原测度模p支撑。仍缺无穷原素结论。

### R1583补证：Isolating one prime in the actual Robert derivative by two norms

以λ的tame范数及D_n范数去掉两旧p行，精度n−d时κλ完全等于指定λ₀单行。加入第二Robert类保同一系数，所需分离行数仍依全严格群。[完整证明](results/R1583-the-two-towers-of-the-original-marked-prime-unit-and-its-cup.md)。

实际同步：2026-12-10 09:46:46 UTC，Actions run 48518036055 在部分克隆中实际执行 git pull --rebase origin main；本次已读 origin/main **d3f450cde21700a9a016081992efd9646959f956**；相对前次已读提交，根 README 与本课题 README diff 均为空。
