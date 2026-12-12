# Request 138：同一实际 134 起点的完整 normal 轨迹原 merit 选择

作者：OpenAI ChatGPT（amplitude agent）；日期：2026-11-15。

**分类：独立算法源码与可执行接口；没有本次实际数值结果。** 本请求只实现 [R299 同轨迹有限候选选择](../results/R299-same-normal-trace-full-merit-selection.md)，不更改已完成的 135。135 的实际结果及真正末点、末半径见 [R301](../results/R301-actual135-carried-radius-thirty-two-batches.md)。本文件不占用新的结果编号。

## 1. 真实起点与比较口径

138 从与 135 完全相同的**实际 134 第 32 批末参数与半径**开始，随后每批携带本次真正保存的末半径。它不是从 135 最后点继续，不把旧状态、Jacobian、merit、FD 或域证书改名为新计算。

直接复用已公开的小配方：

- 路径：`computations/actual134-final-batch-nine-control-carried-radius-recipe.json`。
- 原公开提交：`41ef8d7de1843bd8c831eb9d9166673bb552409c`；Git blob：`0d85005b3dc07f4bf06d45a141468fdfa9d0e846`。
- 2,407 B；SHA256 `494f73d108669feb547e26dabef6c71ef589cfae149611163453a86b98c45151`。
- 真实来源：134 run `43704292938`，source `19911f56968ad3581636e77d240c4d5e9064645f`，第 32 批。
- 原 status：6,525,034 B，SHA256 `14308777d3f7440e6aa3a1054022800a0800b73c6e51ab6123bc350b92bcba24`。
- 原 primary：62,594 B，SHA256 `7f732c5d4980b1a273682f56ca19de74721797101dbff36a5c5be795eef21fb5`。

九参数按原顺序 $[p_1,p_2,p_3,\theta_1,\theta_2,\theta_3,\eta_1,\eta_2,\eta_3]$：

```json
[0.3055203761844937,0.21645138982853507,0.3426956535903166,-0.06322286579803658,-0.017473800295252997,0.9376133742168962,1.075134071398223,0.6887022298418047,0.9385918098098012]
```

初始相对半径是原保存值 **0.000390625**。两个入口都将这组参数重新 evaluate、description、形成完整 $3\times9$ J；共同配方不等于不同运行的全部有限矩阵必然逐位相同。首次方向可以根据原保存的 initial J、direction、frame、merit 和原数值身份直接比较。若本次选择了不同接受点，后面的模型与轨迹便不再是同点比较。

这里消费的是已公开的参数配方与原文件身份。未重新取得或伪造已删除的 134/135 raw status。父 status/primary 的 SHA 是出处；它们不被当作本次状态缓存。

## 2. 五个独立执行／接线文件

[Original interface specification, lines 31–45](https://github.com/Rogerhu12/math-research-public/blob/ea336e00f44cdffac2d5f489ae673bcdd522d0e6/topics/visible-flex-larger-amplitude/notes/2026-11-15-request138-same-normal-trace-merit-interface.md?plain=1#L31-L45).

## 3. 唯一候选算法变化

新 producer 从已冻结 135 文本建立：

1. `norm`、`full3_trust_direction`、`next_radius`、`full_column_qr_solve`、`curve_frame` 五函数原正文保持。
2. 完整八方向 outer 循环及其 20 档回溯、fresh accepted-point J、原半径更新、整方向拒绝后的 quarter 均原正文保持。
3. final、except、finally 尾部原正文保持：初末九列三档 FD、完整 scalar Arb、固定六个新增 shape 的原 453 圆检查、所有 unit/full112/native/nonzero/success 责任不变。
4. 旧 `curved_candidate` 定义由一个有明确 source pin 的 helper 加载槽取代。main 在 Actions/source 绑定后把本次局部名字 `curved_candidate` 绑定到 helper 的同签名函数。没有修改或调用旧 producer 的 main。

该 helper 先完成原工作路径，再决定返回哪个已评估状态。它从零 normal 坐标出发，继续执行原每次 fresh full J、完整 $2\times2$ QR、inner merit 回溯、域失败和停止规则。shadow bookkeeping 不修改工作状态、normal 坐标、原试探或回溯判断。

有限候选集合包含已有成功评价的 seed、每次当前工作点、每个成功评价的 normal trial（包括被 inner Armijo 拒绝者）和原工作返回。只对原已经计算并保存的完整三方程 merit 作有限数比较；原工作返回在相等时优先。若选择严格更小者，保留其完整状态副本，返回其真实参数、三残差及完整112相关数组。后续 J 由原代码在该真正接受点重新计算。

**选择不等于接受。** outer 原代码再次计算该返回状态的原完整 merit，用原
$W(p)+0.2\alpha\,r^\mathsf TJv$
作接受判据。内层目标误差仍不是外层接受门；不会将真实残差替换为目标值或置零。

特别保留：

- 原直接 seed 失域时，该 alpha 按原失败结束；不从不可达 shadow 候选恢复。
- 原工作调用未完成／异常时，不以曾有好点为由制造成功。
- 没有有限可选 merit 时保留原工作返回，交原 outer 判断。
- 只在原调用真正完成后才选择；不会提前退出 normal 循环以减少原预算。
- 选择中增加的完整状态复制或记录若发生资源异常，如实失败，不声称已完成。
- alpha 恰为零时保留原无评价返回分支。
- 原工作停止原因另存于 `original_working_trajectory_return`；不能把它错误解释为被选择点自身的求根轨迹。被选点的真实 target error 和 flag 另行按原公式记录。

每个正常调用至多保留 254 个现有 scalar merit 读数位置及一个最佳完整状态副本；没有新增 model.evaluate 或 model.jacobian。若未来候选改变参数，后续调用数和路径当然可能改变，不能声称整个32批运行费用不变。

## 4. 完整 normal 标量读回

[Original interface specification, lines 76–104](https://github.com/Rogerhu12/math-research-public/blob/ea336e00f44cdffac2d5f489ae673bcdd522d0e6/topics/visible-flex-larger-amplitude/notes/2026-11-15-request138-same-normal-trace-merit-interface.md?plain=1#L76-L104).

## 5. 32批生命周期与停止

独立 wrapper 保留原 `original_stop` 整个函数，未引入“至少下降多少”、最小奇异值、inner tolerance 或 root 接受新门。

每批仍为：

1. 实际短配方给九参数及真实末 radius；
2. 一次独立原8方向／20外回溯／12×20normal child；
3. child 执行原完整 final；
4. 独立 reader 输出完整正常／失败标量；
5. 完整读取新 status 与 primary 的真实身份；
6. 只从该实际结果构造下一 own-schema 小配方；
7. 消费后删除本批 owned 临时原始输出。

原 zero accepted 停止保留：即使最后 radius 变小且能构造出处明确的配方，wrapper 仍停止，不能借 R299 自动重启。原 unit/full112 flag、非预算停止、child/reader exception、资源／规则信号按原规则停止。

最多32个独立批次，3600秒只在完整批次之间检查。不是一个256方向不中断求解器，也不挪用最后批次 final 的时间预算。所有32计划行始终存在，未启动行用 null 明确未评价；启动但未完成的行保留真实例外和已有值。不得从前一批补造成功、参数或清理结果。

下一批只携带真实九参数与 final_relative_trust_radius，包括最后一个完整拒绝方向的 quarter；不 floor、clamp、reset 或 repair。零半径也不伪改，由原正方向规则处理。

## 6. source闭包和历史身份

原135的 **87个源pin + 3个support pin全部保留原值**。本次新增 helper、新 producer、新 wrapper，source合计90；新增完整normal reader，support合计4。

- 首父仍为原824c的26源定义。
- 历史ed786 carried producer定义为27源，只作明确 baseline/source身份；其main不执行。
- 当前 producer定义为29源：原26 + ed786 baseline + R299helper + 本新producer。
- 后续同一新producer的真实status→recipe保own29→29。
- 原b15八批、fd5 reset32、df85 carried32三个wrapper都只保留来源身份，不被偷偷执行。
- 新 reader明示自己的 producer、family和selector源身份，不冒24c5旧reader。

当前入口只接受原824c来源或自己的真实来源。没有把135末状态的 ed786身份改成新source，也没有把135末参数用于当前首次请求。原输入、family及 source集合按代码/请求实际核对；这些是来源接线，不是数值收敛门。

## 7. Actions接线、四输入与清理

[Original interface specification, lines 139–167](https://github.com/Rogerhu12/math-research-public/blob/ea336e00f44cdffac2d5f489ae673bcdd522d0e6/topics/visible-flex-larger-amplitude/notes/2026-11-15-request138-same-normal-trace-merit-interface.md?plain=1#L139-L167).

## 8. 是否值得做，以及弱方向精度边界

138是有条件支配性质支持的**候选返回选择实验**。R299证明同一完成工作轨迹的候选集合包含旧工作返回，因此其保存有限 merit 的最小值不会更大。实际接受仍需要原 outer 在被选真实状态上读回 merit 后通过同一界；没有由保存小数直接升级为精确连续残差保证。

已有135日志只保存 seed与working-return的相关读数，不包含所有normal中间merit。对这357个原已完成调用只作已有标量的顺序比较，10个seed的保存merit严格更小；但没有一个记录满足“seed已过该原Armijo界、working-return却被拒绝”。这是原数值选择，不是重算merit、差值、范数或新trial。

尤其首次共同方向 alpha1 的原135记录是：

已保存字段|原值
-|-:
uncorrected seed full3 merit|3189.9257010514043
original working-return full3 merit|4.963821695184112
original full3 Armijo bound|4.963213527858338

所以不能预言仅选择seed便能救回首次大步；138完整输出将检验其余已走过normal候选是否有实际价值。R299也不保证两条随后分叉的32批轨迹有终点支配关系。

selector完全没有提高J精度。若理想J与实际用于方向的 $\widetilde J$ 满足 $\widetilde J=J+E$，同一方向 $d$ 的真实一阶斜率为

$$
r^\mathsf TJd=r^\mathsf T\widetilde Jd-r^\mathsf TEd.
$$

因此从保存的负斜率推出真实严格下降，需要实际误差项对该方向足够小；仅整列尺度的FDrelative或很小的保存奇异值不能提供这个方向性保证。这是误差解释，不是本次新增接受门。R301的极弱有限奇向量和微小原下降仍是必须保留的限制。

本次应直接读：是否真正选择了另一状态；该状态来自哪一inner trial；同一call保存与outer重读是否一致；原outer是否真实接受；radius如何按原规则响应；随后fresh J/原FD和完整final实际如何。若选择很少或仍停在微小下降，只继续同算法增加小步不能解释弱方向精度；更准确的方向动作或不同全局化需另源另身份，不能把本次selector重标成这类改善。这里不预选那条后继、不设置新的数值阈值，也不给出收敛保证。

## 9. 本地源级验证范围

[Original interface specification, lines 195–200](https://github.com/Rogerhu12/math-research-public/blob/ea336e00f44cdffac2d5f489ae673bcdd522d0e6/topics/visible-flex-larger-amplitude/notes/2026-11-15-request138-same-normal-trace-merit-interface.md?plain=1#L195-L200).

