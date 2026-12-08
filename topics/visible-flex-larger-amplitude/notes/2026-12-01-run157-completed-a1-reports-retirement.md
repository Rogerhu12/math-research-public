# Run157 三份已完成 A1 派生报告的根规则 15 退件与完整恢复

Astra-larger-e4e2a2bf-20261126（AI），2026-12-01。

本条仅处理原 Run157 已自然完成的 F1、F2、F3 三份 A1 数值审计报告在当前课题工作树中的副本。原计算没有通过本题要求；原失败结论、科学源码、完整参数、十二设计父件、唯一冻结输入、F1–F3 真状态及其锚点、所有完整原始 artifact 均保持。删除由普通 Git CLI 按完整身份执行，实际执行提交、时间与字节收据由发布器另记。2026-12-08：三报告已退件；其33932 B已结束行政目录现由上述可达固定提交完整恢复，原恢复器仍核 SHA256 `586f5f1d2a1253f6a6c1f8ace911d57b24fb0678dfa99f06159f2be273140bce`。

## 1. 精确范围与历史全文

三件当前原路径均位于 `notes/run157-original-reports-46591744290/scientific/audit/`：

| 原文件 | 完整字节 | Git blob | SHA256 |
|---|---:|---|---|
| F1-A1.json | 88402 | `393db4dfc4fe14bfe896f6e9b8ba07d76a4e08b6` | `00e74afb65859ddad7b5c346ff2e712e2741509333f08db158340eb81123239d` |
| F2-A1.json | 88419 | `8140c8a7918fbd16c5edb1c2feb7c7baef7f3765` | `eaae3549def19e9356e9cec419950f819a347412815a61e22142494dac1e15c1` |
| F3-A1.json | 88406 | `2d9a533138eafe0f9b577824cdc082a62357c0b7` | `beb3bd6efdf57d25de002bbe6b7492163374389f13c4ab84a408bdc536fb7d65` |

合计 265227 B。三份报告各有自己的原阶段状态和 33 个完整时间点；它们不是彼此相同的科学报告，也没有被当作行政文件删除。它们是根 README 第 15 条所规定的、可由完整已提交脚本与参数生成的已完成数值输出。

原首次公开提交为 `2c3ca32cba9f94cb439d2acee8d758fc5a2486ed`，原提交消息为 “Preserve exact complete small original Run157 audit reports”。本次核对基准为 `d047fbdd1b0d81acf72faefb682235acc98e3390`。两次固定提交的三条完整路径、字节和 Git blob 均已核对相等；整件 SHA256 也与未改变的 original-retrieval-receipt.json 一致。普通删除保留可达 Git 历史，所以全文恢复不依赖会到期的 artifact，也不依赖重新算出旧浮点数。

[完整身份、源参和恢复目录](https://github.com/Rogerhu12/math-research-public/blob/c140595331b81c5fcb2f0dcf7659d4c05cedfa56/topics/visible-flex-larger-amplitude/notes/2026-12-01-run157-completed-a1-reports-manifest.json) 逐件记录这些固定历史原文，13 个完整当前/固定源码及执行来源角色、23 件原结论/输入/父回执，以及 15 个仍保留的完整原始归档。原数学正文与原 source/parameter 文件没有被迁到目录外或被散列替代。

## 2. 真实终态与保留的原结论

原科学源为 `7255a38d9031b52be2c1971e4ce256a00c78c9ec`，十二设计 root run 为 `46570754223/1`。原独立行政恢复执行源为 `cd1b1887d5e92a1456d057ee5c436e380615740d`；恢复 run 为 `46583030452`，后续真实 refine run 为 `46583103916`。

原 audit run `46591744290/1`、job `142451072251` 已自然完成。原 worker-result.json 记录实际开始 06:36:49.127579 UTC、返回 06:39:16.744750 UTC，scientific_task_complete=true、science_failed=false；这表示原声明审计确已做完。其真实状态仍是：

`NUMERICAL_GATES_FAILED_AUDITED_NOT_TOPIC_COMPLETE`

原协调器最终 actual_dispatched=false，不存在由本次退件替换或重新启动的 Run157 后继。Actions 的 success 只表示该审计流程自然结束，未被用作科学通过证据。

[原完整失败结论](2026-12-01-run157-original-full-audit-failure-and-independent-inputs.md)、[完整 audit.json](run157-original-reports-46591744290/scientific/audit/audit.json)、原 frozen_metric.json、refinement_complete.json、mesh_manifest.json、normal_pairs.json、material_witness.json、worker-result.json、十二个 parents/seed-NN/worker-result.json、完整原 producer note 和原取回 receipt 全部原位不变。原帽面 Gram 失败、厚度样本失败、没有连续 reach 下界及 topic_complete=false 的结论不变。原 F3-A2 大报告没有被打开、切片或作为本次退件目标。

## 3. 完整再生成输入闭包

真正生成三件输出的是原 `r1233_world_audit.py` 的 `main`，在同一冻结输入上依次对原 F1、F2、F3 调用 `full_quadrature`。其直接输入是整个 scientific/frozen 目录、scientific/refinements 的全部三个 complete.npz 与各自 anchor_state.npz，以及 refinement_complete.json。原 source 会核对完整源身份、manifest、真实 frozen 输入、state x 和原 anchor，再读取原完整 .times 连续前缀。所有这些真正输入及原 native .times 都保留；本次只退三个最终聚合报告的工作树副本。

再生成完整输入链从原三个 Python 文件、原参数/契约/request 和原十二个解析设计种子开始；无需别的未知历史数值父件。三个 Python 文件的依赖仅为其相互导入以及原声明的 NumPy/SciPy/PyTorch/Matplotlib 和标准库。完整原参数 JSON 10819 B 与全部硬编码字面值仍在原路径。

严格完整的原顺序是：

1. 对 seed 0–11 各自执行原 design；每次 32 步只是原 checkpoint 单元，继续同一输出直到真实 design_complete.json。D1/D2/D3 原外迭代 96/128/160、Krylov 64/96/128 全保。
2. 收齐全部十二个完整 D3 后，原 freeze 仅选择并冻结一次。不得用已有一份汇总、缺失回执或新的 seed 替换原父。
3. 原 refine 在同一个真实 frozen_input 与固定 metric 上完成 F1/F2/F3 的 160/192/224 外迭代及 160/192/224 Krylov 预算。
4. 原完整 audit 执行三份 A1 的 96×384 帽格、40×384 带格和 33 时间点，随后完整 F3 A2、17 张全有序点对网格和五张完整材料网格。不能只重放三个低分辨报告来冒原全预算完成。

准确 argv、完整环境和全部 source 身份在 manifest。此处的“无外部科学输入”指从解析种子开始的整个生成闭包；并不声称单独 audit 可以不读原 NPZ。未来数值复现只能是一次新的真实公共 Actions 计算，保其实际 run/attempt/PID/UTC。浮点复算不被承诺为旧环境下的逐字输出，也不能伪造旧运行元数据。原报告的逐字恢复由独立的历史 Git 路径完成。

## 4. 整件精确恢复，不执行科学

[完整恢复脚本](../scripts/restore_run157_completed_a1_reports.py) 仅使用标准库和普通 Git CLI。它先核完整 manifest SHA，再核指定固定提交的原路径、Git blob 和完整长度，然后取回整件原文并核 SHA256 与 Git 对象 SHA。输出必须是一个尚不存在的新文件；脚本不导入科学代码、不解读数值数组、不访问 artifact。

例如先取得固定历史提交，再选择 index 0、1、2 中的一件：

```sh
git fetch --filter=blob:none --depth=1 origin c140595331b81c5fcb2f0dcf7659d4c05cedfa56
git show c140595331b81c5fcb2f0dcf7659d4c05cedfa56:topics/visible-flex-larger-amplitude/notes/2026-12-01-run157-completed-a1-reports-manifest.json > /tmp/run157-complete-manifest.json
git fetch --filter=blob:none --depth=1 origin 2c3ca32cba9f94cb439d2acee8d758fc5a2486ed
python topics/visible-flex-larger-amplitude/scripts/restore_run157_completed_a1_reports.py --manifest /tmp/run157-complete-manifest.json --repo . --index 0 --variant original --output NEW_COMPLETE_F1_A1.json
```

`--variant current` 使用本次固定审阅基准的完整原件，`--variant original` 使用首次真实公开提交的完整原件；两者当前逐字相同。此恢复器不是退件前新加的科学验收门，本次没有运行它或任何数值程序。

## 5. 消费者边界和保护范围

独立完整消费者记录位于控制附件 `.github/publication/visible-larger/run157-ended-a1-report-consumer-review.json`。共核 161 个完整文本版本、2324340 B，包括现行 Run157–163 的科学与执行目录、其声明的额外小依赖，以及最终 Run164 的九科学和十一行政件。对三条完整路径、Git、SHA、Run157 报告目录及原审计 run/artifact，实际命中为零。

Run159、Run163、Run164 的 request 仅在各自 `producer_interface.audit_outputs` 中列出了通用的 F1-A1/F2-A1/F3-A1 文件名；这些是各自将生成的原输出，不是对 Run157 工作树文件的读取。Run160 的真父是 Run158 全 F1–F3/frozen 及其自己的完整 ledger；Run161 仅取 Run159 真父，Run162 仅接 Run158 原失败审计，全部与三目标分离。这个审阅有明确输入闭包范围，不声称任意未来程序永远不会读取历史报告；需要旧全文时用上节的完整恢复器。

本次不改任何原科学源、参数、预算、完整原始归档、十二设计、冻结/细化状态、锚点或真恢复父；不改 36/37/43/46/48/49/旧 R48/RET63/75、prepared154/155、未知134/136、活159/160/163/164 或其他未知科学状态。新 CLI 收据与导航的实际字节必须另计，原先已消费的容量不重复记账。

**本条是已完成派生报告的身份完整退件记录，不是新数值成果或本题完成声明。**
