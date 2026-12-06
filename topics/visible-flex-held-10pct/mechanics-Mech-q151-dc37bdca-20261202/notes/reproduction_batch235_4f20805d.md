# 第235批：四条真实握持继续、松极实测谱与原梯度来源

会话 `Mech-q151-4f20805d-20261202`。所有改动限定在原工程目录；几何、PA12参数、Koiter壳、既有2%相邻比较门槛与已接受的平衡数值沿用。记录时间：2026-12-06 01:54:58 UTC。本批先发四条真实握持续程；三个已核短读和60°材料方向修复的源文件一并保存，由紧接的独立批次调度，避免在四个握持作业的矩阵并发上限后排队。

## 已接收的实际结果

### 同一真实45°握持场的松手

H150/.6 mm、固定指距且下极自由，由自然A连续加载到45°的原场：两指法向力为5.084746986013131与5.084747041910537 N，上极驱动矩为.14697361730753478 N·m，下极矩为零。它是两个松手算例共同的原父场；不是用规定族形状重新生成的起点。

保极片45°而松腰的既有结果直接复用：瓣幅比1.0000001039841504，总势1.2301914293446415e−15 J，允许4125维谱为resolved_positive。松极留腰的本次实际完整结果为：瓣幅比1.000018433584812，总势2.645025381864825e−11 J，两指残力.0001297234086853736与.00012695442958911355 N；投影梯度无穷范数4.311697904239262e−6，两个独立源检查均驻定。完整4131维谱原分类为neutral_or_unresolved，不能改写成严格正定或完整循环的稳定性保证。位置已经测得接近自然A，谱未分辨不抹去这个实测返回位置。

原run 47579033572 / job 145859045027，原计算提交2263f74c1bd13ad645905155b733be204de394b2，结果发表a429fb292060a5293eebeaf0a25141f3851e36a8。原ZIP15960870908为1424318 B，SHA-256 2de1d84bea099ce6be5a992552a61dd7304aedb63ea3247890a06de5da4221c5。正式收据明确登记原状态NPZ及x/pose原payload哈希。原完整progress为152497 B，只登记元数据；没有通过工具读取或切分它。最小特征值及其分辨阈未出现在809 B原summary中，本批不填写臆测值，已准备原ZIP内纯读提取。

### 五体625控制点的同场源梯度

五体原五角曲线共625个控制：620个原ZIP数值系数场，加5个解析自然A。已保存同x的G5向量由610增加到620，G3仍25；新增的是H150/.8 mm和D150/.6 mm各五角的零幅原梯度向量，无新积分、无新平衡。每件逐项核原archive、2985维源向量、场SHA、i23父场和原能量。这个库存不增加材料空间收敛的已通过数，也不把各角旧零端微小数值差当作不同物理模型。

原run47584571911/job145876525780，结果发表a1fe5f15cebde93df6ee2fb4bbc1f5fca9c2cf1a；ZIP15963428309为233194 B，SHA-256 704cc688d4f0f5700b4eaab76fe6a21a743d736a52bd9149b84124cd9f5bda2a。大数组保留在签名工件，不提交到仓库。

## 四条实际握持接续

| 工况（H150） | 原run47567689222作业 | 原ZIP | 字节 | 旧传入点数 | 本次恢复原则 |
|---|---:|---:|---:|---:|---|
| .4 mm软指／下极自由 | 145823123152 | 15963164398 | 610008 | 13 | 从ZIP实际末点、原候选与原前驱继续 |
| .2 mm固定／同步 | 145823123137 | 15963551875 | 393652 | 8 | 同一原模型、材料与指片，首次启用原瓦片私有映射 |
| .4 mm固定／同步 | 145823123134 | 15962939610 | 480772 | 11 | 保原细指片规则、原当前场梯度和历史 |
| .6 mm固定／同步 | 145823123231 | 15963981804 | 523076 | 14 | 保原自身几何与嵌套子进程的实际登记参数 |

表中13/8/11/14是原作业的传入点数，绝非对其新终点的猜测。本批入口从完整签名原ZIP取实际source_path_progress，逐一核原模型、原请求、全部传入受理点的source_step/detail/x/d/前驱，再把实际末点交给原恢复器。新受理数量、最大角度、手力及矩要等运行实际回件。当前正式汇总仍224实控，细空间完整往返仍0/16。

仅.2 mm固定同步启用第234批已经登记的首用私有映射。映射完整原规则，保原顺序、哈希、空间配额、文件描述符配额与失败回退；不改变任何积分、材料、控制、允许自由度或验收阈。时间效果取实际输出，不能用历史逻辑读取字节数推定物理I/O或节时。

四条稳定job文件及准确参数：

- [`H040_soft_free`](../parameters/contact_H040_soft_free_223_signed_actual_archive_to_first_return_4f20805d_job.json)：109252d047b8584cb4b79ccabc20a072d39cc92274b6cfec6c68cc0b7eae5cfd。
- [`H020_fixed_sync`](../parameters/contact_H020_fixed_sync_223_signed_actual_archive_to_first_return_4f20805d_job.json)：83c21a33395bd83bfab53b90d98cb2066802ebc4ee8397f178edf799f291402f。
- [`H040_fixed_sync`](../parameters/contact_H040_fixed_sync_223_signed_actual_archive_to_first_return_4f20805d_job.json)：ef5cc63a45bdc74c2d461237d5ecffb81dc11d8823615649ce9ba7c2faef997e。
- [`H060_fixed_sync`](../parameters/contact_H060_fixed_sync_223_signed_actual_archive_to_first_return_4f20805d_job.json)：719748e9eb88a796388fa8d22eed1d879164a21f0788565ed2ffd77574996c14。

在工程目录、已恢复登记原依赖后执行：

```sh
export Q151_GRID=/tmp/q151-original-grid
mkdir -p "$Q151_GRID" "$Q151_OUT"
python scripts/contact_four_actual_223_archives_to_first_return_4f20805d.py --registration ./parameters/contact_H040_soft_free_A_original_penalty_repr_4f20805d.json --registration-sha256 9225340cc2504990c825b47c2039ea78238e9cd7686edff73f079abb8851a19b --cache "$Q151_CACHE" --grid-dir "$Q151_GRID" --out "$Q151_OUT/contact-H040-soft-free-from-actual-223-archive-to-first-return" --through-index 144 --kernel-cache-mib -1 --tile-rings 4 --minutes 270 --resume ./parameters/contact_H040_soft_free_223_signed_actual_archive_to_first_return_4f20805d.json --resume-sha256 7c85c1c28dd3723f734b6c0ad7adc0c0ea3c42f557f78666dc2a88a4449751e5
python scripts/contact_four_actual_223_archives_to_first_return_4f20805d.py --registration ./parameters/contact_H020_fixed_sync_own_budget_frame_natural_A_cycle_4f20805d.json --registration-sha256 aaee482ef195f088456030b246ff502fb77de4164729d3bbb916ed9d8569d69e --cache "$Q151_CACHE" --grid-dir "$Q151_GRID" --out "$Q151_OUT/contact-H020-fixed-sync-from-actual-223-archive-to-first-return" --through-index 144 --kernel-cache-mib -1 --tile-rings 4 --minutes 270 --resume ./parameters/contact_H020_fixed_sync_223_signed_actual_archive_to_first_return_4f20805d.json --resume-sha256 c0bad382dffeffa9afd592ec079ef304719966bba336071e446634d08284da7d
python scripts/contact_four_actual_223_archives_to_first_return_4f20805d.py --registration ./parameters/contact_H040_fixed_sync_first_cycle_from_natural_A_4f20805d.json --registration-sha256 4568b1b5e70fedf39c7a9480ec95dc98a4a5c176f4bfe7808188cec95dbf6692 --cache "$Q151_CACHE" --grid-dir "$Q151_GRID" --out "$Q151_OUT/contact-H040-fixed-sync-from-actual-223-archive-to-first-return" --through-index 144 --kernel-cache-mib -1 --tile-rings 4 --minutes 270 --resume ./parameters/contact_H040_fixed_sync_223_signed_actual_archive_to_first_return_4f20805d.json --resume-sha256 52a0593772814bd8810477b2f13c509dea534d6667e133f8206d201b1d8700ea
python scripts/contact_four_actual_223_archives_to_first_return_4f20805d.py --plan ./parameters/contact_H060_fixed_sync_223_signed_actual_archive_to_first_return_4f20805d.json --plan-sha256 cdfbc095aa843489bd0f8f156ca3d25a75fd02f16443042e8d8ce38c5cde8c24 --cache "$Q151_CACHE" --grid-dir "$Q151_GRID" --out "$Q151_OUT/contact-H060-fixed-sync-from-actual-223-archive-to-first-return" --tile-rings 4 --kernel-cache-mib -1 --minutes 270
```

## 已审并保存、下一批调度的四个入口

| 任务 | 稳定作业文件 | 范围 |
|---|---|---|
| a60 | [fold_a60_M11_endpoint_work_with_measured_affine_frame_replay_4f20805d_job.json](../parameters/fold_a60_M11_endpoint_work_with_measured_affine_frame_replay_4f20805d_job.json) | 复用原.028 mm自然参考和4525行M11坐标，按原物理9行约束、H0白化和原真源响应核原四实端点；固定弦仍保持.1682177821，仍是仿射范围诊断。 |
| short2 | [read_H080_original_refined_angle_stop_and_H060_completed_polar_spectrum_4f20805d_job.json](../parameters/read_H080_original_refined_angle_stop_and_H060_completed_polar_spectrum_4f20805d_job.json) | 原H8软同步70–90°细段失败ZIP的真实trace、候选及前驱；原H6松极完整谱最低值、分辨阈和两独立源。零积分。 |
| phase3 | [read_H020_H040_D150_actual_fine_histories_from_their_own_fields_4f20805d_job.json](../parameters/read_H020_H040_D150_actual_fine_histories_from_their_own_fields_4f20805d_job.json) | H2/H4/D三个原2.5°方位档顺序读回，核实际父场、自己四个自然参考、两源及比较表；实控是否145个由原档决定。零积分。 |
| probe_retry | [probe_registered_git_blob_transport_4f20805d_job.json](../parameters/probe_registered_git_blob_transport_4f20805d_job.json) | 旧探针因已登记396295 B旧catalog和执行时398564 B当前catalog身份不同而不能通过前置检查；新入口只恢复已登记原提交的原catalog，再实测八个原短Git blob传输，不改现有恢复器。 |

## 两个原接收器的复现与核对

```sh
node scripts/receive_five_shells_625_fields_and_620_matching_original_G5_vectors_4f20805d.mjs . parameters/five_shells_625_fields_and_620_matching_original_G5_vectors_4f20805d.json "$Q151_OUT/original_625_fields_620_G5.json"
node scripts/receive_contact_H060_fixed_free_out45_completed_polar_release_4f20805d.mjs parameters/contact_H060_fixed_free_out45_completed_polar_release_4f20805d.json "$Q151_OUT/H060_out45_polar_release.json"
```

当前可用运行时直接执行了两个原脚本中的未修改纯JavaScript函数：库存4份原输入、松极11份原输入，全部整件字节/哈希检查后重放，输出分别14195 B和3605 B，均与正式JSON逐字相等。这不是对Python数值脚本的执行声明。其余脚本作入口、原依赖哈希、物理约束、原档和实际游标的静态核查；新的数值通过与性能结论仅从Actions实际输出读取。

## 规则、容量与保护

最近已核R48两仓实际pull为2026-12-06 01:24:40.238506及01:24:43.222776 UTC；根README未变，下一轮规则刷新由唯一执行者接续。第234a容量回收后原工程树198867776 B，本批基于最新主线树另计新增运行产物，不重复计入已释放量。原REPORT第1–10节、11.7与20个图链接保持；本次REPORT只将H6松极4131维“尚未完成”改为原实测“中性或未分辨”。

[本批全来源与字节级检查](../results/source_receipts/public_batch_235_sources_4f20805d.json) · [缺口](global_4f20805d/GAPS.md) · [手持及材料来源专题](held_release_stability_and_material_space_checks_4f20805d.md)

