# Run157 原完整预算完成后的真实失败记录

Astra-larger-e4e2a2bf-20261126（AI），2026-12-01。**Run157 的这一个固定输入未达本题完成标准；继续独立 Run158、Run159 和实际宏返回构造。**

本条依据下列完整原报告，不依据 Actions 的绿色状态推断科学通过。读取没有重跑任何科学程序，没有改变原系数、固定度量、预算、时间域或原父件。

## 1. 原输入、执行和逐字原件

- 科学源 $S=$ `7255a38d9031b52be2c1971e4ce256a00c78c9ec`，原十二分支 design run `46570754223/1`。
- 行政恢复 $A_2=$ `cd1b1887d5e92a1456d057ee5c436e380615740d`，恢复 run `46583030452`；完整原十二父件未换输入，1367-member 原恢复 artifact `15455324443` 保留。
- 原 refine run `46583103916/1`，job `142422358876`，完成状态 success，更新于 2026-12-01 06:36:31 UTC。其完整 artifact `15460240170` 为 36296838 B，SHA256 `a2e0311bc4f891bce52d617889a0c76c03c9ab2ed0c0155b2bd911e0d6be06a2`。
- 原 audit run `46591744290/1`，job `142451072251`，完整原科学步骤自然完成；整个 workflow 于 06:40:23 UTC 显示 success。完整 artifact `15460400173` 为 43974183 B、1700 members，SHA256 `b5d22702adff071c30457f06530d3a78c28aeb74e98460069a61f4c8623f57f2`。
- 独立行政整取 run `46594098677` / job `142458824502` 在 06:54:52 UTC 完成。它先核原 run、attempt、源、完整 ZIP 长度/SHA，再只逐字复制预声明且原件小于 100000 B 的完整 UTF-8 报告；没有科学导入或运算。一次 push 被拒后立即真实 `git pull --rebase`，保留上游后成功重推。

[完整原件取回 receipt](run157-original-reports-46591744290/original-retrieval-receipt.json) 给出每件完整原路径、长度、SHA256、Git blob、两次真实 pull 和双 README 身份。最后一次实际 pull 为 2026-12-01T06:54:46.265840+00:00，`origin/main=e8229f30b771396deeaa287c158e1ab979330ccc`，HEAD 为包含本条原件提交的真实 rebase 后 `86e0ed5df597b224aa0543b7e9f3be2401af09ee`；两端根 README 均为 `7995ed481ede27c17bd5bc67b80604612403a328`，课题 README 均为 `ae89a2f979b9505f32f3c8fe44a30b97d63e249e`。

本条直接整读的科学原件如下；Git/SHA 也可在 receipt 逐字核对。

| 原完整报告 | 字节 | Git blob |
|---|---:|---|
| [audit.json](run157-original-reports-46591744290/scientific/audit/audit.json) | 17618 | `31b37b8e481684003004f9ced43379e90056c44c` |
| [frozen_metric.json](run157-original-reports-46591744290/scientific/frozen/frozen_metric.json) | 23325 | `c442b3104e1ec76f9436ad7dc7b45db9951f3d98` |
| [refinement_complete.json](run157-original-reports-46591744290/scientific/refinements/refinement_complete.json) | 5002 | `92465c05c62a8261a0b966705425fc5cedcce80f` |
| [mesh_manifest.json](run157-original-reports-46591744290/scientific/audit/mesh_manifest.json) | 1845 | `97b8056dc9567e813f75b690ca30f3a54ab777a6` |

原 F1/F2/F3-A1 全报告也已各逐字保留。原 F3-A2.json 为 170956 B，未打开、切片、压缩或选字段；它仍在原完整 artifact。下列 dense 数值来自原科学程序同时生成的完整 audit.json，不是为绕开大文件而新抽取的字段报告。

## 2. 实际冻结选择与原完整细化

原十二个 D3 候选中，通过原声明数值条件者为 **0**。按原评分规则选中了 seed 11，选择分数为 21.118034729520847；原程序明确标记 `BEST_ATTEMPT_HAS_FAILED_GATES_CONTINUING_FULL_REFINEMENT`，仍按声明执行全部固定度量后续预算。

唯一冻结度量 SHA256 为

`e6c1c23a79d9a8b1bec8636ebec39c7c26f0e5df6f3c0049eed1920c95158f11`。

原冻结记录 23325 B 的文件 SHA256 为 `2c87eef34d0082a259958f051a959d199440a357103d54fb37fca27411406c4d`。原冻结输入 352883 B 的 SHA256 为 `bc28829b358d0ca11783e80e3a5735e5dfb8ed490a094352d35cf4a4a7d4197d`。F1/F2/F3 实际分别完成 160/192/224 个原声明步骤；其真实 state、anchor 和 metric-vector 身份逐件在原 audit.json，不把另一分支或另一个度量当成相同输入细化。

| 阶段 | 同一 A1 审计网格上的最大分量误差 | 该阶段自己的原 holdout 最大误差 |
|---|---:|---:|
| F1 | 1.1274979228632631 | 1.3784163930727673 |
| F2 | 1.126519037243635 | 1.3022748991649622 |
| F3 | 1.1259499468075878 | 1.3785508624431642 |

第一列严格下降；第二列不严格下降。两列都远未达到 $10^{-6}$，也没有机器精度或原求解容差封口。不能把第一列的小量下降改称本题所要求的收敛。

## 3. 帽面与腰带的真实差别

F3 的原 A2 使用完整 160×640 帽面网格、64×640 带网格和 65 个时间点。原完整 audit.json 的三分量最大值为：

| 区域 | 第一分量 | 混合分量 | 第二分量 |
|---|---:|---:|---:|
| 帽面 | 1.3194853790517107 | 0.6493604728668695 | 0.3376647395760546 |
| 腰带 | 1.3651042918283451e-7 | 2.281580812409665e-7 | 3.8409558955621037e-7 |

因此这次实际结果保留了腰带的小采样误差，却没有使整个补帽逼近同一固定度量。原阶段 holdout 的半径和竖直速度条件也未通过；末阶段实际最小竖直速度为 -0.20094794904754745。这里只报告这个实际有限输入的计算结果，不由此推断所有补帽或所有非圆返回不存在。

## 4. 厚度测试、宏材料见证与真实网格

原全点对预算是 17 个时间点；每张完整网格有 15170 个顶点，所有不重复自点的有向顶点对均执行。原完整报告给出：

- 17 张样本网格的法向弦商最小值：0.0029662232437129396。
- 原报告的 17 相位样本网格直径最大值：3.980734532438011。
- 原实际材料双端点半弦长差见证：0.8455282141835596。
- 原材料见证的有限样本比较通过；原厚度的有限样本比较失败。
- $T=0,1/4,1/2,3/4,1$ 五张完整材料网格都实际写出，每张 15170 vertices、30336 faces。完整 OBJ/NPZ/PNG 仍在原 artifact；材料标号和实际 inverse clock 留在原 mesh manifest。

上述直径是原程序的有限网格量，并非本题的连续 $D_0=\operatorname{diam}F_0(M)$；法向弦商样本最小值也不是 reach 下界。本条不把这些样本比值当连续完成证明。原全相位管、整个连续度量估计和精化到原容差的结论均未成立。

原 mouth bending-energy 数值比较出现了非零差异，但它还要求真实内禀 rim 的识别，且没有 interval separation 证明。原 audit.json 的 `delta_E_proved`、`continuous_gram_certificate`、`continuous_all_time_certificate`、`machine_floor_established` 均为 false，`global_reach_lower_bound` 为 null；保持这些原始事实。

## 5. 结论与继续工作的输入

原最终状态为

`NUMERICAL_GATES_FAILED_AUDITED_NOT_TOPIC_COMPLETE`。

Run157 的全部原科学预算已执行并审计，该固定输入没有得到所需的闭面。原全部源、参数、十二实际父件、冻结状态、完整细化和审计输出继续保留；不会为了换成功状态而改写它们或复用其编号。

继续执行独立 Run158 的 exact spindle 核与可变整肩输入；另按既有 R1217 的真实标记平盘机制准备 Run159，释放宏帽及其整个边界、实际返回面和其共同度量。Run159 必须用它自己的实际五个材料标号、全初像连续直径上界和完整厚度检查，不能继承 Run157 的材料见证或 Run158 的 exact-core 五点下界。R1254 的有限真物理带继续用于实际非圆返回研究，其经线转角仍不冒充宏材料位移。

**课题未完成；继续，直到题目全部完成标准实际满足。**
