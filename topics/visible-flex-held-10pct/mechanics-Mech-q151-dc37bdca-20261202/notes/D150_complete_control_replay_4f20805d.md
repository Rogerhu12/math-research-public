# D150 原材料控制的完整回放

会话：Mech-q151-4f20805d-20261202。本页为工程补算的输入恢复说明；不更改已接受的几何、材料、能量或门槛。

## 原因与范围

原 D150 45° 事件在准备阶段遇到 `D150_homothety.json` 的两个材料控制行摘要不同，尚未产生新的平衡点。旧同名拟稿及本机只读数值记录在执行器重置时丢失，未推送；本版从公开主线的原程序重新建立完整回放，使用新的脚本和参数 SHA，不冒充丢失版本或把回忆值作为新验收结果。

本版保留原历史映射文件 SHA `647be0c7e4e9173bad93f9d37d3439e5740d0630d6b0df2e040dcc20b1183e38`。除了完整/保留视图的 `observables_sha256`，映射的其余身份必须完全相同；旧摘要仍作为历史身份保留。所有原 53 个几何/规范/附加列数组、D150 自有自然参考、相应材料矩阵与原40°和45°父场继续逐项核验。

## 核对内容

1. 原两个材料环上的全部3009列和保留2985列，分别在H150与D150视图中作独立长双精度收缩。列与自然偏置的绝对差沿用原同位缩放门1e-9。
2. 直接读取原5°、45°两个G5截面归档中完整的一条S控制行，核对其NPZ、物理探针、六条整体规范、原场及全部列。与现行行比较使用原saved_probes的绝对2e-13、相对2e-12门。
3. 两个独立S行反解二次谐波的两条原材料控制向量，逐列比较；这不是对缺失的原双行二进制文件声称逐字重现。37个原材料示例及首个已加载场另按原绝对1e-8门核对。
4. 读取D150自己的40°/45°真实系数和各自G3/G5全梯度，重放C、S、姿态、完整与保留空间余力以及反力。40°的自由C反力为空，按不适用处理；不得对空值作数值减法。这里只读控制和已保存梯度，不重复壳能量积分。

上述检查完成后，才调用原固定C=S=0校正、单边KKT和所需截面算法。函数绑定仅替换那一条映射比较谓词，并记录原/新AST及逐字可逆核对。原 `D150_homothety.json` 不覆盖，原模型与历史记录不改。

## 复现

先按 REPRODUCE.md 恢复四个原始输入，保留签名原工件。参数文件为 `parameters/amplitude_D150_actual45_control_replayed_event_4f20805d.json`，SHA-256 `de658a12be0f41bfe264c797c91b68d3f766c24eec7c087b92dda9e4aedead2b`。可仅回放原控制：

```bash
python scripts/amplitude_D150_actual45_control_replayed_event_4f20805d.py \
  --cache /tmp/q151-cache --grid-dir /tmp/q151-grid --out /tmp/q151-D150-control \
  --plan parameters/amplitude_D150_actual45_control_replayed_event_4f20805d.json \
  --plan-sha de658a12be0f41bfe264c797c91b68d3f766c24eec7c087b92dda9e4aedead2b --verify-controls-only
```

去掉 `--verify-controls-only` 即按原事件程序从实际45°停止场继续。CI入口与完整参数见同名 `_job.json`。小结果包括 `D150_complete_control_replay.json`、`D150_original_40_45_control_replay.json` 和映射绑定记录；控制向量NPZ仅保存于工件并记录哈希。只有真实运行结果才能标为通过，准备文件本身不表示已完成新的平衡、稳定性或收敛核对。
