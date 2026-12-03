# H150 h=0.6 mm F90 固定场路径的源跨度读场

这项入口使用已签名的 H150 K17/M5、α=90°、满幅到零幅的 25 个原场。第 0 段从真实规定几何 F90 连接到已保存的满幅场，随后 24 段按原顺序线性连接相邻系数。肩部使用 856 个源结点所界定的 855 个原跨度，并保留原规则识别出的额外非重合接合点。帽部以开型 Gauss 点剖分整个 `[0,R]`，包含极点到第一个采样点之间的积分域。

| 级别 | 每跨度 Gauss 阶 | 帽面板 | 周向点数 |
|---|---:|---:|---:|
| G3-n128 | 3 | 16 | 128 |
| G5-n128 | 5 | 32 | 128 |
| G3-n256 | 3 | 16 | 256 |
| G5-n256 | 5 | 32 | 256 |

先运行前两级检验径向与帽的联合规则，再独立改变角向点数。计算从工程目录运行。将路径变量指向现有原工件、材料缓存、独立原生网格目录和持久读场目录。原物理工件是 run 46931697963 的 artifact 15645460880，ZIP SHA-256 已写入参数文件。已有原 ZIP 时传入 `--archive`。省略该参数时原读场器按此固定 ID 获取物理父件并核 SHA。

```bash
export OPENBLAS_NUM_THREADS=1 OMP_NUM_THREADS=1 MKL_NUM_THREADS=1
reader=scripts/amplitude_feasible_source_spans_4f20805d.py
python "$reader" --self-test
python "$reader" --levels G3-n128,G5-n128 --archive "$archive" --cache "$cache_dir" --grid-dir "$grid_dir" --work "$checkpoint_dir"
python "$reader" --levels G3-n256,G5-n256 --archive "$archive" --cache "$cache_dir" --grid-dir "$grid_dir" --work "$checkpoint_dir"
python "$reader" --compare G3-n128 G3-n256 --work "$checkpoint_dir"
python "$reader" --compare G5-n128 G5-n256 --work "$checkpoint_dir"
```

每块同时处理两端真实张量场、25 段和 17 个时间点。保存膜能、弯曲能及各自的一阶时间导数，累加二阶导绝对上界，归并全段最小面积比和径向投影。每块先原子写入数值 NPZ，随后写入小 JSON 回执作为完成标记。每 8 块及末组将累计矩阵、L 项、极值保存至一份真正的压缩 NPZ。JSON 只记摘要、块范围、末块编号、父回执、源身份、成员与文件哈希。每组封存后清理组内临时文件。现有 workflow 将数值 NPZ 保存在 Actions 工件，Git 保留轻量回执。终止后重跑会核父链并复用尾组中已签收的各块。可用 `--max-groups 1` 或 `--minutes 20` 使读场在组边界退出。锁与原子发布依赖支持 flock、硬链接和目录 fsync 的 POSIX 文件系统。

同一 runner 使用同一 `--work`，逗号分隔的两个级别共享一次原始 25 场回放，依次封存并在两级齐备后自动比较。换 runner 时可按下例恢复上一次读场的工件。入口先验整个进度 ZIP 的 SHA-256，再校验级别唯一、路径、规则、25 个 x/父链、代码和数值依赖身份。每个已签 NPZ 复核文件字节、SHA-256、六个数组的形状及原始 float64 内容哈希。已封块和已写回执的尾块无需再积分。若先前作业尚未开始第二级，后续按相同顺序新建第二级。以下 `resume_id` 和 `resume_sha` 指向上一次源跨度**读场**的工件。

```bash
python "$reader" --levels G3-n128,G5-n128 --cache "$cache_dir" --grid-dir "$grid_dir" --work "$checkpoint_dir" \
  --resume-artifact-id "$resume_id" --resume-archive-sha256 "$resume_sha"
```

若先前工件已经完成 128 个角向点，下一次可将上例的 `--levels` 改为 `G3-n256,G5-n256`，其余恢复参数指向该 128 点工件。脚本会从原 25 场重建两个旧级别的身份，核对既有累计量，仅积分所请求的 256 点规则。四级完成后自动写出两个角向与两个径向比较。

进度 ZIP 已在本地时，可将 `--resume-artifact-id "$resume_id"` 换成 `--resume-archive "$resume_zip"`。

与旧均匀规则在 96×256 的 F90 超额 +0.000058118684733099446 J 单列比较。接受的规定 F90 为 0.16874512124234298 J。首段需要检查 `first_link_end_components`、全部一阶导采样和连续时间包络，以及有限积分上界相对接受 F90 的有符号差。细级非零时逐点差除以细级绝对值，细级为零时列绝对差与细级曲线峰归一值。旧均匀读回的近零膜分量及首段导数失败记录保留在比较回执内。

以 855 个肩部面板计，前两级约 1.80×10⁶、后两级约 3.61×10⁶ 个空间采样点，每点包含 25×17 次路径读取。原均匀双级实测为 264.8 s，峰值 433,976 KiB；新级别的运行时长与内存待实测。四个相邻比较涵盖指定路径上的固定场和有限正权积分的时间包络。Emin(C)、连续体自接触排除和实际逃逸垒仍需相应的物理解与收敛证据。

该入口尚无源跨度生产读场回件。终端不可用期间已核原积分器、参数和 25 个源 SHA，制造算例、断点续接以及整级物理运行的实际验证状态应随首份回执更新。
