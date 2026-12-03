### 11.64 第五十一计算批：真实握持接续、完成谱恢复和共同薄侧势垒（4f20805d）

本批请求为 `parameters/extension_jobs_4f20805d_batch51.json`，SHA-256 `bf7c9f4f15fb7d28fc6e2de184ec933f114807fb54f2739ed0b78bfaf07cefe0`；活动请求内容相同。八个作业的父代、脚本、完整参数SHA见请求及progress57，不从未返回状态造新父。只有前三项是握持任务，第四项只恢复已经完成的谱；其余四项处理尚开的薄侧空间或厚度。

| 作业 | 真实起点与新增工作 |
|---|---|
| H040软指270°K12→16 | #55真实i54源平衡，621+2→825+2；四个细指垫网格仅同场读力/梯度 |
| H040软指力59/面89 | 各自去295°i59、返275°i89真实x/d及旧G5读数；不挪用i54 |
| H020固定返零及返270° | 真返零i144校正后分别松腰、松极；再校正真返270°i90 |
| H060 M7六份已存全谱 | 原三场×G3/G5的H、g、全部谱不重装，仅修物理向量的截面坐标恢复 |
| 60°原48环K65 M5→7 | 自身实际中心；保K65和原环，新增周向自由度，膜/弯天然组件按自身h加权 |
| 90°K65 .010→.005 | 自身实际谷/鞍；附48/64环同场观察，后者失败单列而不抹去主物理结果 |
| 90°K49 .010→.005 | 自身实际谷/鞍及天然矩阵；不借K65根或其hc |
| 90°同h=.010 K65→81 | 只为共同h势垒、膜能及井膜峰剩余空间门；不重求90°hc |

可按已保存请求重放：运行现有工作流 `mechanics-q151-extension-4f20805d.yml`，workflow_dispatch输入 `request=extension_jobs_4f20805d_batch51.json`。每个作业自身参数已给全部命令行；只重放需要的作业时复制对应小请求，不改物理参数或原验收门。

M7恢复独立签名：原物理入口/核心/计划不改，新入口 `scripts/amplitude_M7_complete_spectra_coordinate_recovery_4f20805d.py` SHA `faf648180edebfc0624580575ed3ffa0be3735241d86933ea71e394841828a81`，计划 `parameters/amplitude_M7_complete_spectra_coordinate_recovery_4f20805d.json` SHA `020555fbfbd71659f3fae4e9954648e7d436efef05723f211a69569a6316904e`。原run47156224346/job144430974063的596234B清单在Actions本地按Git blob `36746e4225a7b367d6b9bfa61861fe97c50f18a5`和长度锁定，再记SHA256；没有经API读取/拆传该大清单。全谱小件与NPZ先校身份、哈希，缓存缺件即报错。完整H的tiles在任何新块前拒绝重装；原最低模可疑方向的必要HVP/差分仍可继续。直接完整列缩放pivoted QR不截列，保原无缩放重构误差 `1e-9 max(1, norm(v))`，保原谱残差、负模及Schur检查，未新增谱端值2%门。原失败不是物理不稳定结论。

以下小表重建只读已保存文本，没有新壳积分：

```bash
node "$TASK/scripts/amplitude_M7_completed_spectra_receipt_4f20805d.mjs" \
  "$TASK" \
  parameters/amplitude_M7_complete_spectra_coordinate_recovery_4f20805d.json \
  "$Q151_OUT/M7_completed_before_recovery.json"

node "$TASK/scripts/receive_actual_source_wall_points_4f20805d.mjs" \
  "$TASK/parameters/fold_a90_K65_common_h010_pair_receipt_4f20805d.json" \
  "$TASK" "$Q151_OUT"

node "$TASK/scripts/receive_actual_source_wall_points_4f20805d.mjs" \
  "$TASK/parameters/fold_a90_K49_common_h010_pair_receipt_4f20805d.json" \
  "$TASK" "$Q151_OUT"

node "$TASK/scripts/receive_common_wall_pair_space_comparison_4f20805d.mjs" \
  "$TASK" "$TASK/parameters/compare_fold_a90_h010_true_K49_K65_4f20805d.json" \
  "$Q151_OUT/true_h010_K49_K65.json"
```

60°上下侧同用 `receive_actual_source_wall_points_4f20805d.mjs`，分别传 `parameters/fold_a60_K65_actual_lower_side_receipt_4f20805d.json`及upper参数；保原源小件SHA。90°表的比较厚度只用actual_h=.010，K49旧结果沿袭的center_h记录不是K49自己的hc。

M7小回执已在可用JS执行环境由20份签名小件和计划逐字重建，16820B、SHA `36ad33ef73a97a0817f48287fb569dd1f64ccdc51e8ae2ae033648f24db2ff9b`。这是接收器验证，不是新Python求解结果。新增天然矩形边框或等价肩部矩加速均保原物理HVP校验；未以未运行实现宣称速度或物理收敛。

自由壳本次还明确区分G3/G5经向积分、M位移空间、角峰扫描与源角积分。多数新自由场G3/G5都用128角点；后续只在同一x补半格128节点组成256，核能量和完整允许梯度，不能拿峰扫描或别场证据替代。旧已接受第1–10节和并行11.7不动；本节旧46–48批命令逐字存于前述历史文件。

本批新增的四个握持接收文件可在工程目录一条命令重建：

```bash
node scripts/contact_rebuild_measured_hand_receipts_4f20805d.mjs /tmp/q151-received-hand
```

`parameters/contact_measured_hand_receipt_inputs_4f20805d.json`包含H4软i54、H8软K24和H8固定同步全圈的正式清单、脚本/计划、工件元数据及原文件映射。入口逐项核H4和K24全谱、88→145的57加载及10释放父边，并要求四份结果逐字SHA一致。既有通用接收器保持各自原身份；这是公开小件的只读重建，不要求重新解壳。

### 11.65 第五十二计算批：真实薄手、完整谱输出与独立源角（4f20805d）

冻结[batch52](parameters/extension_jobs_4f20805d_batch52.json)，SHA256 `9d89adcc98352fa8f2a27b337273d703c31d6d3246a871f116599229a2b26001`，13项。前批最终source7576cce463bcf8f38c29a3a5d991ffde3732ffd1、producer e7be9a0dc05b03573d9a55f74bda87aca0af3384、PR58、#57/run47180386168。所有新文件、所用准备提交和逐字SHA列入progress58；下列新作业不是已完成结果。

**六项握持。** H2固定去90°从实际K16接K20（825→1029），原力/矩/膜及面峰未过而幅/弯能轴已过。H2软指去/返295°分别从自己的实际源场接K16，保各自x、两指行程和接触集。H8软指270°保实际K24后加M8→12；H8固定同步以去/返310°两个真实父分别校正，再读原返80°面峰候选，不用同角标签替代历史。H4软指270°保实际K16的壳空间，因细指网余力.07560951未过而在96×3072细指网真校正；复用已签原壳g、H0与W，只先改接触，不转移旧完整827谱正性。两簧方向不能调用固定指825维的开关辅助分类器；完整827谱和原分类门保留。

H2去/返295°、H2固定K16、H4软K16的接收器按各自参数从原公开小件重建，参数/原run或工件SHA完整保留。H2的直线中点能量仅为同一给定路径样本，未把它写为鞍。

**M7四已过、两输出恢复。** 原#57四个zero90/full90切片记录有完整矩阵、全谱及最低模校验。well30的 `source_stationarity.active_C_nonnegative` 为NumPy bool，原JSON写出失败；新入口仅将嵌套 `np.generic` 转为对应Python标量，原物理入口/核心保持6fd81ed1…/a20d159c…。从#57工件15764205383、ZIP4b5ab65b…恢复全部六谱；真实598213B run清单由执行器核Git blob cda13a20…并记录完整SHA。四个已接受tangent以SHA验证后直接返回，不改字节；剩两份只复原矩阵/谱及原数值判据。full_section若需要任何新壳块或全谱缺失就拒绝，未放宽重构或谱门。新计划SHA `5605deda698ba094edf5c9cc42358d4aa1b2470ad2d6c0295574d74f835c8c91`。

从B目录只读重现本批M7正式小表（须先检出其原小件）：

```bash
node scripts/amplitude_M7_completed_recovery_receipt_4f20805d.mjs . parameters/amplitude_M7_finish_saved_spectra_JSON_scalars_4f20805d.json 5605deda698ba094edf5c9cc42358d4aa1b2470ad2d6c0295574d74f835c8c91 /tmp/q151-M7-recovery-received.json
```

已在恢复终端真实执行Node，47130B结果SHA `f23ef50af71390f21fac309e64684b49286fca269241a775f508eab7c274de10`逐字相同；此验证没有新平衡、壳积分或特征分解。

**两项独立源角。** 当前M7三场和90°/K65/h=.010的真实井/鞍各保原G5/128能量及全梯度，仅补256网的奇128点。公共半格核心8273B/da2d59fb…直接积分正的膜/弯能，先平均完整g再投影，峰取并集、面积取最小。M7分别核当前全部与保留M5子空间；旧天然主子阵允许数值白化坐标改变，128重投影残差与旧报告并列，不强令坐标∞范数逐字相等。薄井/鞍另核两项能差和真正小势垒，旧128完整谱不转作256稳定性。这两项均不重组H、不重解原场。

**四项H150路径。** 原首两点存36场、仅32/40验收。一个恢复项只续四条预算未过i1及其尚无的i2，其余已过直接读；三条双父预测批从16条真实i1/i2历史分别续20、40、60个点。H010仅0/30°，H020仅0/30/45/90°，H040/H080五角；未过的四条历史不混进预测父。另正式接收45°K65上下1%及30°K81真中心；30°hc经向门首次过，真实两侧留下一批，不重开已过K轴。

本批新Python经真实AST检查、JSON解析，M7接收器Node语法与逐字重现通过；场计算结果仍以Actions实际输出为准。REPORT旧11.2逐字归档，1–10与11.7保持原SHA。

