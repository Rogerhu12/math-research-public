# 原方位历程的原生网格恢复

会话 `Mech-q151-4f20805d-20261202`。运行 `47309669649` 的 `H060-cached-canonical-F5-actual-prefix-resume-step5` 在进入壳求解之前结束：原精确运行环境选择器没有找到能够重新生成全部原生网格位模式的环境。正式 `incomplete.json` 记录新平衡数、自然张量积分数均为零；没有 `points/`、`history_identity.json` 或 `cache_driver.json` 物理续算记录。此前运行 `47270394616` 的 A、5°、10°、15°实际点及20°第9次迭代均未改动。

## 实际失败及保存的数据

原失败归档为 artifact `15827238457`，26831 字节，SHA-256 `902395967c7b1e0ca11778b44cbd509837680079fc5c3cff5ba033d471fefd36`，源提交 `4f577c699336f5b9d6ffafd817cc7d93b0000c7e`。本次只读审核按[原清单](https://github.com/Rogerhu12/math-research-public/blob/0ec4fc1f1dac8319ca20c25faded70795a1881ec/topics/visible-flex-held-10pct/mechanics-Mech-q151-dc37bdca-20261202/results/runs/47309669649/extension-1-H060-cached-canonical-F5-actual-prefix-resume-step5/run.json)核验所有成员，并读取11份实际环境试验。首个环境中13个原网格数组有8个逐位相同，`dqq`、`polqq`、`samples`、`y0`、`yr` 不同；不能据此把重生成的坐标当作原张量的同一坐标。

已有运行 `47289328048`（原0.6 mm首5°完整切线）保存了实际原生网格 `W1_native_material_capture/ritzgrid6_48_128_0.05000_2.npz`；运行 `47297257657` 保存了同一份逐位一致的小传输副本。该 NPZ 为14557000字节，SHA-256 `5a6eccc3d5ec227e686a99b563a9b1d22106544215416e78431881f0fd811e40`。本次实际重读全部12个已存 NPY 原始载荷，既符合两原生产者的签名，也逐项符合原 `explicit_native_frame` 的网格摘要。原 `Grid` 序列化不保存 `u`，失败机器此次生成的 `u` 本来就符合第13项原摘要；后续仍须由原选择器核验全部13项。

这些只读事实及每次环境试验的原文件摘要见 [审核记录](../results/canonical_runtime_recovery_4f20805d.json)。12项原数组运输成功不表示39个规范材料列和刚体规范已经在新进程通过；它们仍由原恢复程序各自检查。

## 恢复方式与物理范围

新入口 [amplitude_restored_grid_cached_history_4f20805d.py](../scripts/amplitude_restored_grid_cached_history_4f20805d.py) 直接使用已在本工程登记的 `amplitude_half_field_signed_grid_4f20805d.py`。安装器在唯一任务目录预置这份实际网格，再进入原精确环境选择器；新入口继续使用选择器传下来的实际 `grid-dir`，保留其子进程重启、39列及刚体规范核验。固定源几何缓存仍只运输原数值数组，原物理采样器、校正器和控制方法不变。

原物理参数 SHA-256 `49510ef671aed6b9d28b7ea6bc2536d28fd287043aac6abae3bd87ccc848e2e7` 与原历史程序 SHA-256 `04ca5ad247f10eca7f396ae2a8977693273c9df7226dc460c79dc9e4fb28803f` 保留。代码逐项剥离运输元数据后，要求整个物理请求与这份原参数严格相等。实际执行入口和参数另列在新 `cache_driver.json`；旧生产者的原清单不重写。若未来接续旧缓存入口的真实结果，也须逐项核对其执行身份、原物理参数、源缓存算子和完整历史身份。

[此次唯一请求](../parameters/H060_restored_grid_cache_resume_job_4f20805d.json) 的物理恢复源仍是运行 `47270394616`、artifact `15827336039` 的实际5°历程与20°未完迭代，不是没有物理点的失败档。它不触动仍在运行的2.5°历程，不重算首段或自然矩阵。新入口已通过语法、参数等价、真实原数组运输及命令行接口检查；新的完整原生帧恢复和物理续算尚待该请求的实际结果。

## 重现只读核验

取上述26831字节失败 ZIP，并从两个签名生产者之一取指定的原网格成员；在当前工程目录运行：

```bash
python scripts/read_canonical_runtime_recovery_4f20805d.py \
  --plan parameters/amplitude_H060_restored_grid_cached_history_step5_4f20805d.json \
  --manifest results/runs/47309669649/extension-1-H060-cached-canonical-F5-actual-prefix-resume-step5/run.json \
  --failed-archive /absolute/path/to/failed-runtime.zip \
  --observed-grid /absolute/path/to/ritzgrid6_48_128_0.05000_2.npz \
  --out /absolute/path/to/canonical_runtime_recovery_4f20805d.json
```

原摘要、归档、输入脚本和参数的来源均在参数及输出 JSON 中。审核不积分、不求解、不重新组装任何已接受张量；原始大数组不提交。
