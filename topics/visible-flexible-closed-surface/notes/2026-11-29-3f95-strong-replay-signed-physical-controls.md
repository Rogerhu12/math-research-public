# 实际强支签名控制的重放与连续 Gram 接线

`3f95_strong_99958_adaptive_production.py` 在同一宿主上冻结六输入，选择真实父位置与固定材料图。每个实际接受的 `signed-physical-certified-step` 同时写出真实位置、冻结度量、图及整实体几何回执身份、三个完整观察峰、步长，以及每个求解控制的确切字面值。控制串的 `+`、`-`、`.` 表示恰等于 $1,-1,0$；其余位置都以索引和 `float.hex()` 输出。步长使用可无损往返 binary64 的 JSON 数。它们是每一步的有限优化参数，不是网格或空间数组。

生产工作目录为 `$WORK` 时，两分支共用 `$WORK/joint-continuation/actual-entry.json` 和 `continued-joint-result.json`。前者的 `parent,chart,parentSHA,chartSHA,frozen,historical,offset` 指定实物与材料图，后者的 `physical,physical_sha,chart_sha` 指定末场。原六字面身份和四前驱均命中的分支保留 d1 的观察原点，先由历史四个控制包逐个恢复至 97d；另一次真实宿主以它自己的 W96/恒等图和同次冻结的 h12 为起点。不同宿主若连新的六输入或混合方向也发生差异，任一不匹配实物 SHA 都会停止重放。

当原数组仍在，下面的调用只校验真实文件、全步几何回执与原日志，输出 `actual-correlated-gram-inputs.json` 的七个实物路径和 SHA。省略 `--live` 时，依据真实六输入、旧日志与明确请求的位置 SHA，重新生成每层一次实际观察基、边界能和距离方向，套用原有限参数而不运行这些层的 LP、线搜索、全域几何遍历。只要某一层系数包确系原运行接受，SHA 与各种观察门都要通过。完整旧 stdout 可直接使用；若最终汇总前中断，已打印且具有原整域几何回执的每一层也可作为明确的重放终点。

```sh
python scripts/3f95_strong_99958_signed_history.py inputs \
  "$COLLAR" "$PORT" "$FROZEN" "$SEED" "$CORE" "$W96" "$WORK/read" \
  --receipt "$ORIGINAL_LOG" --expect "$ACTUAL_POSITION_SHA" \
  --live "$WORK/joint-continuation"
```

若仅有公开源码和旧日志，用 `production NEW_WORK --legacy-source LEGACY --frame-source FRAME --receipt ORIGINAL_LOG --expect SHA` 先重生六个真实前置。六者与原日志必须逐一完全相同。用新生成的 manifest 内 `collar,port,frozen,seed,core,physical,chart` 七个路径调用 `3f95_strong_99958_correlated_gram.py`。其自有证仍须得到完整运行回执；这些紧凑控制凭证只负责字面重建和依赖绑定。
