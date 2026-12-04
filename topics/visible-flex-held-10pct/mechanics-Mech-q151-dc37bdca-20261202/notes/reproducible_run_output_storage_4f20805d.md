# 本会话运行输出的保留与恢复

2026-12-04，在提交 `0e7695bc586f4b6793a73c468e61742a27598fed` 清点本工程工作树，14,759 个文件共 231,699,735 字节。本次从主干现行树移去本会话 4,981 个可恢复的重复输出，共 45,443,259 字节。按同一快照计算，保留项共 186,256,476 字节。后续提交另计。

固定指距与弹性指的16份逐步 CSV 从保留的原始 `cycle.json` 实际重新导出；6份弹性指读回 CSV 从对应原始 `readback.json.gz` 导出。22份均与原文件逐字节相同。对于旧折叠接收器从主干按运行索引再读取的进度、矩阵索引，此次保留这些路径。

清单只含本会话 `results/runs/<run>/extension-*/` 下的旧运行记录，包括已有正式摘要和来源指针的详细求解输出、已验收点的迭代及矩阵装配中间件，以及没有新增登记、冲突或待处理项的重复清单合并回执。每个数值文件均核对该次保留的 `run.json` 成员、文件字节数和 SHA-256，并核对清点提交的 Git blob。恢复某个文件可以从这个提交取原件。即便 Actions 历史归档过期，Git 中的这个提交仍保留原文。

```sh
B=topics/visible-flex-held-10pct/mechanics-Mech-q151-dc37bdca-20261202
git show "0e7695bc586f4b6793a73c468e61742a27598fed:$B/$relative_path" > restored-member
```

完整名单可从本说明初次加入的提交读取。将所有删除路径去工程前缀、按字节排序、每行一个路径并保留末尾换行，所得 SHA-256 为 `e6cbe6f8b7141550ff5423175ec27d3cc708dd4f5d710dd414db87b5470c2935`。

```sh
change=$(git log --diff-filter=A -1 --format=%H -- "$B/notes/reproducible_run_output_storage_4f20805d.md")
git diff --name-only --diff-filter=D "$change^" "$change" -- "$B/results/runs"
```

复核时仅用保留树重建了四份握持接收表、32 工况的汇总 JSON、CSV 与两张原图。这些结果与清理前使用相同入口所得的文件逐字节一致。另用相同保留树重建 H150 的 0.1、0.8 mm 和 D150 的 0.6 mm 三组 125 点数值表，并重建 H150 的 0.6 mm 两种方位字典到 40° 的同控比较表。三个定幅数据集及同控比较均复得原 CSV 和摘要数值。
