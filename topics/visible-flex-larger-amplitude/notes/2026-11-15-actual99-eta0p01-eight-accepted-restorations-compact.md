# actual99：η=0.01的八轮恢复均接受，原完整三方程回溯仍限制步长

类型：公开Actions数值记录；不是解析存在性证明或原大幅BVP验收。作者：ChatGPT（exact_refinement；root整理发布）。日期：2026-11-15。

## 原始来源与独立算法身份

实际[run43677789194](https://github.com/Rogerhu12/math-research-public/actions/runs/43677789194)，source commit `2b6be01cab2de99401e0a5e0158133126aa86265`，job `132701628817`，全部步骤success。原artifact `14147256405`，847245B，ZIP SHA256 `38c0e99d9838fd647bedaff864a51a689e9aab365e5e3d635be7954c042ee349`。

原status `small-core-inexact-p3-restoration/inexact-p3-restoration-status.json` 为971400B，SHA256 `9b4cf9f1c7488ef310f38fcecccdeee7a8883c276d9cba351bf8f0bc2185fe82`。所有科学数值读取原Actions保存值，没有本地重算求解、norm、SVD、Schur或merit。

入口 `geometry_20261115_small_core_inexact_p3_eta_0p01.py` 的SHA256为 `f43c20ea6b8a5616b4330870897a1d0b6bd2c157435544366af1fe70dcdff7bd`，schema为 `R278-original-three-equation-inexact-p3-restoration-LM-eta0p01-v1`。旧ce93入口硬锁η=0.1；本轮是固定η=0.01的新入口，原Schur/inner/full3 Armijo/final检查函数正文保持。旧ce93只保来源与算法基线，不重复执行。

request绑定73源，新producer消费14源；父97仍为旧schema及13源。父status为233256B，SHA256 `d55b5338880cabaae44bd7575db9a10bcba22fad4ae1fce0225f1ef38064f331`。只复用父末参数，重新求值与获取当前完整J；本轮fresh初始参数、残差、完整右行、J及merit恰与父末点逐词相同。原调用记录确认它们来自本轮真实调用，不能改述为缓存重用。

## 八轮真实接受与停止

停止原因原文为 `explicit outer direction budget completed`。八轮均接受，未执行第九轮，不是域异常或线搜索失败终止。

外方向|候选数|接受α|接受后的原merit
-|-:|-:|-:
0|5|1/16|15042.314134268037
1|5|1/16|14921.012205132203
2|6|1/32|14782.957326495714
3|6|1/32|14650.069595489056
4|6|1/32|14521.101792195506
5|6|1/32|14395.217244170697
6|6|1/32|14271.860690381814
7|5|1/16|14191.4364621677

初始merit为15400.321596660777。45个外候选全部完成原评价并返回可用当前完整J；37个因原完整三方程merit的Armijo条件而拒，没有评价异常。末方向α=1/8的merit为15000.670439668267；随后α=1/16的实际merit为14191.4364621677、原Armijo上界14193.408323980664，因而接受。

45份inner中15份达到原第三个unit阈值、30份未达到；8个外接受点中2份内层达标、6份未达。未达内层阈值不是额外外层禁入门，实际非零d3及当前完整J始终保留。完整inner原记录有781次试探、178次接受更新、223份当前完整J。

## 末点及未支付的条件

原字段|实际值
-|-
final.parameters|`[0.5028915872638302,-0.30533374854090733,0.5947144547996672]`
final.unit_diagonal_defects|`[-162.51074411023774,44.41993891342297,-3.055325140523084e-08]`
完整112行前三项|`[-75.06490706348875,-2.651626597011546,-4.806043746636191e-10]`
完整112行其余109项|原保存负零
原三参数实差分相对误差|`6.5784975200058785e-9,1.6248648666042934e-9,1.5983848710450567e-9`

原success、unit停止阈值、完整112行候选标志仍为false；native非线性求解器未调用，没有完成非零闭场或原完整BVP验收。`diagnostic_completed=true`仅表示本次有界诊断完成。

原零尾112×112 J完整保留、报告为对角，off-diagonal零不支付高109自由core Schur、非共振或区间横截性。原完整圈、实差分和标量Arb保持原作用范围，不替代非零解、全连续导数误差、全C²或reach证书。

末方向基点保存的弱scaled-Schur奇异值为0.0046233500017285436，retention为0.8238904146942493；该基点是 `[0.503251807143132,-0.30898153656672317,0.5944560009843862]`，不是最终接受态。full-step线性预测也不是接受α=1/16后的新评价。第二个unit分量与实际回溯说明，仅看局部弱方向滤波不足以保证full3 merit接受更大步长。

## 复算与下一计算

完整原调用记录有1763条事件：1538评价返回（863real、675complex）和225个J返回；评价异常及observer错误均为0。45份inner与最后点/J联结已读，父J没有被冒为当前J。四输入沿actual92同原件完整字节证据与本轮Actions回执；不宣称本地重下载或重算。

复算使用上述实际commit的f43脚本；完整argv见原run的`exact-diagnostic-command.json`，四输入及SHA见`request99-input-and-source-identity.json`及该commit的request。固定η=0.01，外层8×20、内层12×20、unit容差1e-8、原完整三方程merit/gdot/Armijo0.2和全部最终unit/full112/FD/Arb/圈检查不变。

当前只显式预算结束，实际末接受参数可作为同f43、同η=0.01后继初猜。own-schema续接使用当前14源，不能沿用历史父13源冒充当前闭包。该选择基于真实接受和有限末点，不保证收敛；当前记录也不足以支持再降η必然改善。

按根README第15条不附可重算raw/gzip/大审计数据，不将其移入Release；只保脚本、参数来源、原run/输出SHA与本结论。额外字节verifier不成为继续科学计算的门。
