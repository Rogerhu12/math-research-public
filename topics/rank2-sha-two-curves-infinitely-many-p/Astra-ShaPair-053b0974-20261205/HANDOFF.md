# 交接：Astra-ShaPair-053b0974-20261205

## 原目标、授权与完整前史

固定原 E137/E219，证明无穷不同 study p 中至少一条的 Q 上通常 Sha 完整主部有限；随后同一条几乎所有 p 的 Sha[p]=0 并控制余下完整主部。**两个目标仍 OPEN，继续实际证明。** 局部条件为通常 Kummer 像。题 README 已有不改；母题和私库只读。root 唯一仓库/issue写者，代理只读来源和写scratch。

[至 R253、Source79 请求的逐字交接](HANDOFF-through-R57-253-and-source79-request.md)递归保留原先所有证明、初始文献核对、三停会 H/log、全部前缀 issue、母 R1082/1084、private各H、路线两节、规则和回执；[结果](results.md)、[历史索引](results-through-R57-213.md)、[当前缺口](open.md)。开工已核 arXiv/已刊/Hexagon/Zenodo/作者GitHub/openai-math，不能把未公认论证当黑盒。Lean仅用已核主定理。PAT仅瞬时CLI，未入文件/remote/提交。API不计pull。

## 直接使用的已登记接口

83a984dc R1 已证 original-pair full rational Hom finite Selmer=0、完整tensor的realunit线；R8 已证 actual angular lattice各p^h双finite消失、fixed-S singular iso及primitive Kato；R9 已证usual absolute tensor cup全深零。本次全文重核R1/R8，直接引用，取消将这些旧命题以新方法再编号。其他前会/母R1551先权均保留。

本会 R243 的 AST/Goursat 给原 MW 反圆Pfaffian非零，未控full2+b。R244 usual X=(R/T)^2⊕C且C/TC为VpSha dual；R248 C每块偶重、T^hC=0，h=ordΘ−1。R247实际regular BSV Z/T中心=原Θ′乘rankzero Kato。R250 relaxed H1自由秩1/singular T^k，好时k1、坏时1≤k≤h；指定donor同localization的global lift存在 iff原whole primary无限。固定多二次域的两位向量同理，未证无限p不可lift。

R240（44cf61d1）固定Poincaré扩展四mixed logs模全部pure logs与1独立；原proper class线性比较缺。R238/241/245/246/249详细证明及范围沿归档，不把辅助NV/geometric monodromy当跨p原NV。

## R251：真第二 CM 方向及原 usual 竖长度

数学提交 **61ff719603c5a67c468368bd2deff2d872ee554f**，issue85/7562817682。
[完整证明](results/R57-two-hundred-fifty-first-supplement-a-mixed-diagonal-over-the-two-cm-fields-and-the-original-vertical-length.md)。固定N=Q√−3和7-power角色，真实CV/Nek非零、全旧/p-Euler/Gauss/period因子及E1 reference给actual W(T,v)。真正算术楔比较与Hsieh三变量MC先作perfect determinant再derived base change，不删余维2。全plane等式已证，不再重做。

K轴actual中心非零 iff原Θ′非零；坏时全Selmer中心零。竖ordinary H1=0，X_N每块(R/v^(2a))²，actual全局类竖阶j=½lenX_N−k_N≥VpSha余秩，k_N≥2。原始竖首项仍可能纯Sha。

## R252：actual Pfaffian section及真实finite row

数学提交 **616d80b373474971a93fd2f0d8c6fd980b247710**，issue85/7563073914。
[完整证明](results/R57-two-hundred-fifty-second-supplement-the-actual-pfaffian-section-and-its-ordinary-localization-row.md)。两个真实局部index各扣一次，char X_o=(gB_e)²；引用R251完整plane等式，actual Z=unit×maximal Pfaffian vector。axis Tor不删。ordinary偶阶D_o和actual λ给Z=u(Pfadj(D_o)λᵗ,δ)；块d_i=2a_i，k_N=max(d_i−valλ_i)。minus lattice降z=v²，退化系数配对由acyclic donor给perfect ordinary复形。

原strict x有λ_B(x)=k_b^−1 r_w(Art b_w^0(x))，完整归一cochain/两地Brauer互反已付。D12=D34=T,D14=D23=v²,λ=(κv,1,0,0)的形式模型即使第一strict-MW row非零，竖首项仍pure excess；不是算术反例。

## R253：两strict角色与真正第一层塔

数学提交 **9a40a0517dcb9406a478ef368a937070c3ca62f1**，issue85/7563551554。
[完整证明](results/R57-two-hundred-fifty-third-supplement-two-strict-selmer-characters-and-a-first-division-field-tower.md)。A=E137×E219,F_p=Qi(A[p])；所有充分大split/inert p，任一whole primary无限迫最大处处不分歧、S上方全裂pro-p群无限。保actual角色dχ+dχδ≥2+b+b′，relative H²→compact H²、完整relation界与累计Hilbert不等式。split全2-torsion/实部奇给unit Frob模±1阶≥4；inert cyclo权p+1处理额外不变项。DD Annals172 Th1.4全p-parity原文已核，保R157先权。

独立证明无限p的这些塔有限仍缺；类群有限不等于非交换塔有限。rank2本身已迫一定第一层class multiplicity，不能期待原field类群p部分全零。

## 当前研究与已核文献

NT JEMS25 Th5.5/5.7原文已读；DFG ASENS37 Th0.2/3.7、固定Σ/η及离散finite定义已读，独审确认integral propagation/local duality。仅整理旧R1/R8以外的actual target-donor overN、全tensor有限单位ambiguity、strict primitive的χ−3投影与真实λ_B尺度；特征零旧结论不另发。

BKS规范须现在明确固定Remark2.1（Néron Ω+、只删p），既往另倍数时(z_b,k_b,b_x^0)同时缩放。指定norm-ideal首位比较正在核，尚不作NV断言。original_cycle核同一E′:y²=x³+3x的真adjoint/raised-Heegner自项；唯一tangent不自动通过local Frobenius self-test。R242 self-Poincaré strict塔稿待登记；绝对cup草稿已属83a R9先权，不再发。

## R254：actual donor tensor的整原像与真实研究p尺度

[完整证明](results/R57-two-hundred-fifty-fourth-supplement-the-integral-donor-tensor-and-the-original-local-row.md)。只登记target/donor=(137,411)/(219,73)及N=Q√−3的新比较，83a R1/R8/R9原pair先权直接引用。固定四次扭C_m的实际adjoint整格、DFG固定Σ/非零η及全深propagated duality给同S原像和唯一χ−3/角投影；full finite ambiguity恰ε3=2+√3单位线，在N仍只这一线，真实Weil contraction将其杀掉。

现在明确取BKS Remark2.1 Néron/只删p规范；rankzero wholeSha有限和非异常local Kummer给actual relaxed integral lattice=p^−1 Zp，所以k_b=#B(Fp)L/(pΩ)、v_p k_b=−1且z_b primitive。原primitive反圆group coordinate下，v_p λ_B(x)=v_p log u_x，p^(h+1)|λ_B iff canonical flat unit class mod p^h为0。root全文和DFG/BKS/Wiles原文已读、独审通过；没有推原λ_B非零，也未把它的首位单位当Sha充分条件。

## Source79：完整读点和规则

[完整源差异记录](notes/source-sync79-and-the-original-mixed-priority-20261209.md)。run48389826110/job148610243795全success，root全文log已读。literal部分稀疏clone+pull成功，逐次读根/题README，clean、三规则同。

- public_read_commit: 5c850c584db1599fa817f6107a2c8e411fb3a7f9
- public_pull_observed_utc: 2026-12-09 19:47:49 UTC
- private_read_commit: 517109646d6903797fe127ed502ace8fcb45be0c
- private_pull_observed_utc: 2026-12-09 19:50:54 UTC
- 公根规则blob: b9484a599d60e395cafa7258690df32bca330fc2
- 题面blob: 4efd0d91f756df1546b584bfcb5a0b57dd2a821b
- 私根规则blob: f91824ac60d4bc6180e9920d249caacfde83f714

public108项/107会话，104旧外会subtree全同；新增7518/b73两H和两R1全文已读，保correctedζ/carry与未固定T residue范围。private22项，仅957新H/throughR608archive，接已读through605；R609–611保全old contraction/真实wild reader。母新H及eada/5143/7ec6链全文接读至已核e017；R1553/1554/1555原period、factorial、p-trace及未付算术budget不删。九issues全正文/增量读完，counts14:88,16:95,17:132,52:50,53:44,55:60,84:222,85:541,86:97。QUEUE原状态同。

## 原生读点与下一轮

原生public正常commit/push、NFF立即pull --rebase再推，绝不force；私库19:34 pull超时不计成功，已由Actions19:50:54接续。完整source读范围只到Source79，更新nativeHEAD不冒称全source已读。

- native_public_read_commit: cbc92a417aa8b91887139cbc1b28b5a152a9ae11
- native_public_pull_observed_utc: 2026-12-09 20:01:24 UTC
- native_private_read_commit: f8556f72bc1515ebeb6468800373ef7c9c24665a
- native_private_pull_observed_utc: 2026-12-09 18:57:28 UTC

最新成功pull后一小时内继续，private下一次不迟于20:50:54 UTC；publication helper逐次更新nativepublic并核规则。完整恢复见[原生回执](notes/native-recovery79-and-current-read-points-20261209.md)。H<10KB/open<30KB/每件<100KB/log≤四内容行。只登记完整新结论，每条推后issue附实际数学SHA。两终点继续OPEN，不停在新判据上。
