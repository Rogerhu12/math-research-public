# 补算批次204复现与接受范围

会话：Mech-q151-4f20805d-20261202。工程目录沿用本目录；几何、Koiter模型、PA12材料和2%相邻门槛不变。前一批203提交为 `d616cbeef30a5b180e65e03300c93417df0c8b54`，原读回运行47524046145。本批所有输入的完整SHA-256与Git对象在[输入清单](../results/source_receipts/public_batch_204_inputs_4f20805d.json)，新Actions运行的源提交由各自run.json记录。

## 四个真实数值任务

任务表按[作业请求](../parameters/extension_jobs_4f20805d.json)执行。以下命令从本工程目录运行；CACHE、GRID和OUT分别指已有几何工件、校验后的格点目录和该任务独立输出目录。原数组只从已绑定的Actions工件恢复，不能用未标记的相近场代替。

### a90-M11-minimum-measured-middle-original-blocks-correct-report-path

```sh
python scripts/fold_a90_M11_role_report_path_from_original_middle_4f20805d.py --cache "$CACHE" --grid-dir "$GRID" --out "$OUT" --request parameters/fold_a90_M11_continue_shared_middle_minimum_4f20805d.json --request-sha 3e9d6ce7b802b36664aa43f30aa01db0d164cd6f4198ddb25d4e9ce0fb5c5782 --minutes 264
```

### a90-M11-saddle-measured-middle-original-blocks-correct-report-path

```sh
python scripts/fold_a90_M11_role_report_path_from_original_middle_4f20805d.py --cache "$CACHE" --grid-dir "$GRID" --out "$OUT" --request parameters/fold_a90_M11_continue_shared_middle_saddle_4f20805d.json --request-sha 80cb87e7eca6d6906f14839cce37bb1e97c362e7a0963ac070d5ff74ec779a75 --minutes 264
```

### a45-measured-fold-099-wall-minimum-and-conditional-flanks

```sh
python scripts/fold_a45_measured_local_fold_positive_neighbor_walls_4f20805d.py --cache "$CACHE" --grid-dir "$GRID" --out "$OUT" --request parameters/fold_a45_positive_neighbor_thinner_from_measured_center_4f20805d.json --request-sha 05b06e3f49452f3eee4c58132986c14cec280249fa9f87b779136de1a174e91a --minutes 264
```

### a45-measured-fold-101-wall-minimum-and-conditional-flanks

```sh
python scripts/fold_a45_measured_local_fold_positive_neighbor_walls_4f20805d.py --cache "$CACHE" --grid-dir "$GRID" --out "$OUT" --request parameters/fold_a45_positive_neighbor_thicker_from_measured_center_4f20805d.json --request-sha 884adade79d276724b48af1982b9d8d76ba0c32bdd83c7b996339b77569e46f0 --minutes 264
```

90°两个M11任务在原201启动后遇到输出文件路径的Python类型错误。原诊断的两份不完整记录均发生在恢复之后、任何新平衡求解之前。新包装入口对原脚本全文校验，只把 `a.out/'M11_connected_'+role+'.json'` 改为 `a.out/('M11_connected_'+role+'.json')`。物理约束、原始材料场、完整或部分积分块、分支角色及继续游标均沿用。两个任务的参数和264分钟预算与原请求相同；没有复算已经受理的截面。

45°原48材料环K65/M9加24方向的局部候选为 (h=0.0030474897231595626) mm、(C=7.369551150431488) mm。G3/G5是在同一候选上测量，不能把二者相同厚度称为相邻位移空间的零误差。新两侧厚度为0.003017014825927967和0.0030779646203911585 mm；先校正实际放松反力的局部最小位置，仅当负反力区间的符号经源差及余力传播判别后才沿同一实际中间场找两侧根。原G5场、全部556源块、自然切线及物理八约束行均校验；重新正交化仅可改变同一允许空间的坐标表示。

## 原读数的可重复汇集

三个JavaScript汇集器只读取已绑定的小JSON与已发生的API时间，不做壳积分、平衡校正或谱计算。根复核对三个输出逐字节重放一致；实际运行与工件身份另核。按各脚本的命令行入口重放，参数路径如下：

- `parameters/a45_measured_coupled_finite_space_fold_center_4f20805d.json` → `scripts/receive_a45_measured_coupled_finite_space_fold_center_4f20805d.mjs`。
- `parameters/receive_H010_first5_chord_and_low30_checkpoint_H020_five_half_fields_4f20805d.json` → `scripts/receive_H010_first5_chord_and_low30_checkpoint_H020_five_half_fields_4f20805d.mjs`。
- `parameters/restore_step_wall_times_runs_200_202_4f20805d.json` → `scripts/receive_restore_step_wall_times_runs_200_202_4f20805d.mjs`。

```sh
node scripts/receive_a45_measured_coupled_finite_space_fold_center_4f20805d.mjs . > "$OUT/a45_fold_receipt.json"
node scripts/receive_H010_first5_chord_and_low30_checkpoint_H020_five_half_fields_4f20805d.mjs . parameters/receive_H010_first5_chord_and_low30_checkpoint_H020_five_half_fields_4f20805d.json "$OUT/first5_and_halves.json"
node scripts/receive_restore_step_wall_times_runs_200_202_4f20805d.mjs --verify-api > "$OUT/actual_restore_times.json"
```

H150/.1去5°的真实弦校正场迭代225，两源余力均约3.09719×10⁻⁶，幅8.85287334 mm，总能7.92130742×10⁻⁶ J。与独立W2九项响应最大差.46816%，但与原F5膜能仍差4.62684%；全部基函数并集和变形谱尚未测。H150/.1在30°放幅的联合场迭代95仍不驻定，保留自己的场、梯度和逆，待下一任务继续。

H150/.2五角半幅均两源驻定，同场60项比较通过；相邻材料空间的中面绝对峰依0/30/45/60/90°差11.54095/2.04580/5.48252/4.26812/6.14680%。0°膜能2.51860%、外面5.17460%、内面4.82310%也越门；30°幅反力3.27325%越门。近零正交反力与转矩改列绝对差。它们是固定半幅平衡，尚未评变形谱。

恢复耗时记录来自#200和#202真正完成的step6，分别为880/900/828秒与449/365/386/323秒。不同runner和Git缓存使其不能当作受控加速比；未增加为此测时的求解作业。

## 已完成详细记录的精确归档

[目录](../results/source_receipts/archived_completed_contact_details_with_retained_summaries_4f20805d.json)登记26件原接触详细JSON及仍保留的同级摘要，原提交203的每件完整正文和摘要均核过SHA-256、Git blob、字节数、complete状态和摘要的detailed_sha256。只从工作树移除已完成详细正文；Git历史中的原对象不变。每个摘要继续可直接读，任何需要原路径的脚本先由 `scripts/restore_archived_run_manifests_4f20805d.py` 恢复，再校验双哈希。总移除1653640字节，计入目录及恢复器增加后净回收1634265字节。16条握持历程的实际前缀、数组、源块、控制和接触工件均不在此清单。

本批同时登记639空间最近受理G5材料切线的搜索预条件器及两个软指工况续算入口。这里只发布已审代码，未排任何新握持任务；下一批将从各自实际原ZIP恢复继续。搜索切线只可来自同一自身场、算子和允许空间，下一真实点仍重算接触、约束、能量和余力，不能作为稳定性证据。

## 仓库规则

R25运行47435091859/attempt25/job145691668474于2026-12-05 13:34:41.300708和13:34:43.878788 UTC实际完成公开/私有仓pull。相对上次间隔1789.80/1789.36秒，两个根README及公开课题README对象未变。完整原规则JSON及工件身份收在本批输入文件内。工程范围、文件大小和总容量继续按根规则检查；发布保留同时进入main的其他结果，使用普通快进及新头复核。
