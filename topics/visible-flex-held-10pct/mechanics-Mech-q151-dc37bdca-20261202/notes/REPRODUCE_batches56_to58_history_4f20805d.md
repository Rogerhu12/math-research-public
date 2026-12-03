# 第56至58批复现原文（4f20805d）

以下段落逐字摘录自[第60批原文件](https://github.com/Rogerhu12/math-research-public/blob/90a935cdd7d0edbda06301d81ab9f1baadfe82a9/topics/visible-flex-held-10pct/mechanics-Mech-q151-dc37bdca-20261202/REPRODUCE.md)。原段落3555 B，SHA256 `a9911a8386307f49748a962ec602b9f9ea50ac215f4d7f00196f7831d018f900`。原相对链接以该文件目录为准。

### 11.69 第五十六计算批的手力、真实折点与固定相位几何（4f20805d）

本批原命令、依赖及来源见[第56、57批复现原文](notes/REPRODUCE_batches56_to57_history_4f20805d.md)。

### 11.70 第五十七计算批的细指垫、同步历史与自由壳源角（4f20805d）

本批原命令、依赖及来源见[第56、57批复现原文](notes/REPRODUCE_batches56_to57_history_4f20805d.md)。

### 11.71 第五十八计算批的原场恢复、D150零端及固定方位稳定性（4f20805d）

[冻结的六项命令及各参数SHA](parameters/extension_jobs_4f20805d_batch58.json)记录工作流展开的完整 argv。复核每个任务时，先以同一源码版本的工程目录解析参数中的原运行号、工件 SHA 和实际父场身份。

| 实际父及目的 | 本批执行范围 |
|---|---|
| H150/.6，固定指距／自由下端，去30° | 分别核真实M28父的六件系数源码与八件生产源码。仅在同一真实位移、两指行程和天然度量重放成功后，从48×1536读至96×3072，实际超门才修正。 |
| H150/.8，弹性指距／自由下端，去270° | 原K24/M12细指垫入口的25组权重有一组身份不同。保存两原SHA，核余24组、原梯度和两指中心。全部可能外带节点在每个实际探针严格处于两指支持外，方可采用该带零接触贡献。 |
| 原64环90°、K65，h=.005 mm | 复用真谷、鞍各自G5已有128角完整梯度及正的能量分量。只积分偏移128角，合成256角后分别投影，同厚两能差给逃逸垒。 |
| H150/.1固定5°、K57/F1.875 | 在受支持的运算配置上逐一比对原生四组材料数组与两份坐标摘要，完整身份恢复后才能用真实K57非零相位系数进入局部经向基W1。 |
| D150/.6五角i23 | 各自从实际相邻场到C=0，和同尺寸与厚度的独立公共零材料场比对。输出两规则驻点、材料配准与相对实际入段变化。 |
| H/D五个尚未收敛的中面峰 | 原路径错误消息在接收文件名时异常退出，0块。修复文件路径类型，沿同一签名计划只补512角节点中新的奇角。已有47场的能量和完整梯度保留。 |

H150/.2的两份原指网结果用既有手持接收器及各自登记文件复现。[固定去90°](parameters/contact_H020_fixed_90_K24_actual_neighbor_registration_4f20805d.json) · [软指返295°](parameters/contact_H020_soft_return295_K20_actual_neighbor_registration_4f20805d.json)。D150的新40场保留逐态源表、上一个状态、双源及反力。[汇总](results/free_shell_D150_actual_a60_a90_i4_to23_received_4f20805d.json) · [逐场 CSV](results/free_shell_D150_actual_a60_a90_i4_to23_received_4f20805d.csv)。

M7三锚的六个完整截面可由两次官方运行目录复核，在工程目录执行：

```sh
python scripts/receive_M7_saved_spectra_JSON_recovery_4f20805d.py --base . --plan parameters/receive_M7_saved_spectra_JSON_recovery_4f20805d.json --out /tmp/M7_saved_spectra_received.json
```

原1580个数值成员、六份完整谱记录和四个已完成的切线记录逐SHA对应。两井各恢复328/556个原源块；允许空间为S=0、C自由、去六个刚体方向，正负号及驻点判据沿用原门。[签名和数值](results/amplitude_M7_saved_spectra_JSON_recovery_received_4f20805d.json)。本批同时登记[自然态切线边框程序](scripts/amplitude_canonical_natural_border_4f20805d.py)，供固定相位几何通过后核真实2970列子块与39个新增或改变的列，未请求该项物理计算。

