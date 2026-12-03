# H150 h=0.6 mm F90 固定场路径的源跨度读场

这项入口使用已签名的 H150 K17/M5、α=90°、满幅到零幅的 25 个原场。第 0 段从真实规定几何 F90 连接到已保存的满幅场，随后 24 段按原顺序线性连接相邻系数。肩部使用 856 个源结点所界定的 855 个原跨度，并保留原规则识别出的额外非重合接合点。帽部以开型 Gauss 点剖分整个 `[0,R]`，包含极点到第一个采样点之间的积分域。

| 级别 | 每跨度 Gauss 阶 | 帽面板 | 周向点数 |
|---|---:|---:|---:|
| G3-n128 | 3 | 16 | 128 |
| G5-n128 | 5 | 32 | 128 |
| G3-n256 | 3 | 16 | 256 |
| G5-n256 | 5 | 32 | 256 |

先运行前两级检验径向与帽的联合规则，再独立改变角向点数。计算从工程目录运行。将路径变量指向现有原工件、材料缓存、私有模型网格和持久读场目录。原工件是 run 46931697963 的 artifact 15645460880，ZIP SHA-256 已写入参数文件。

```bash
export OPENBLAS_NUM_THREADS=1 OMP_NUM_THREADS=1 MKL_NUM_THREADS=1
reader=scripts/amplitude_feasible_source_spans_4f20805d.py
python "$reader" --self-test
python "$reader" --level G3-n128 --archive "$archive" --cache "$cache_dir" --grid-dir "$grid_dir" --work "$checkpoint_dir"
python "$reader" --level G5-n128 --archive "$archive" --cache "$cache_dir" --grid-dir "$grid_dir" --work "$checkpoint_dir"
python "$reader" --compare G3-n128 G5-n128 --work "$checkpoint_dir"
python "$reader" --level G3-n256 --archive "$archive" --cache "$cache_dir" --grid-dir "$grid_dir" --work "$checkpoint_dir"
python "$reader" --level G5-n256 --archive "$archive" --cache "$cache_dir" --grid-dir "$grid_dir" --work "$checkpoint_dir"
python "$reader" --compare G3-n128 G3-n256 --work "$checkpoint_dir"
python "$reader" --compare G5-n128 G5-n256 --work "$checkpoint_dir"
python "$reader" --compare G3-n256 G5-n256 --work "$checkpoint_dir"
```

每块同时处理两端真实张量场、25 段和 17 个时间点。保存膜能、弯曲能及各自的一阶时间导数，累加二阶导绝对上界，归并全段最小面积比和径向投影。每块先原子写入带 SHA-256 的独立增量。每 8 块及最后一组将累计数组、区间、末块编号、父回执和本组块哈希封存。封存成功后清理该组的临时增量。发生中断时，使用同一参数和目录重跑会校验完整父链，继续从最后封存组后的有效增量恢复。可指定 `--max-groups 1` 或 `--minutes 20` 以便在组边界退出。锁与发布依赖支持 flock、硬链接及目录 fsync 的 POSIX 本地文件系统。云作业若迁移到另一台机器，需要先恢复上一作业的完整级别目录。

与旧均匀规则在 96×256 的 F90 超额 +0.000058118684733099446 J 单列比较。接受的规定 F90 为 0.16874512124234298 J。首段需要检查 `first_link_end_components`、全部一阶导采样和连续时间包络，以及有限积分上界相对接受 F90 的有符号差。细级非零时逐点差除以细级绝对值，细级为零时列绝对差与细级曲线峰归一值。旧均匀读回的近零膜分量及首段导数失败记录保留在比较回执内。

以 855 个肩部面板计，前两级约 1.80×10⁶、后两级约 3.61×10⁶ 个空间采样点，每点包含 25×17 次路径读取。原均匀双级实测为 264.8 s，峰值 433,976 KiB；新级别的运行时长与内存待实测。四个相邻比较涵盖指定路径上的固定场和有限正权积分的时间包络。Emin(C)、连续体自接触排除和实际逃逸垒仍需相应的物理解与收敛证据。

该入口尚无源跨度生产读场回件。终端不可用期间已核原积分器、参数和 25 个源 SHA，制造算例、断点续接以及整级物理运行的实际验证状态应随首份回执更新。
