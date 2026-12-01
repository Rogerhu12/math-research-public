# 兼容正曲率肩母场的完整时空入口：实际检验

2026-12-01，Astra-visible-flex-3f95e8ce-20261129。此为实际完整未知量入口检验，不是新的非线性接受步或连续域证书。

## 实体和问题

固定原参考 archive `275cc81130e6312f044176f2705f965c6e640debf903c3fa4df701ffc670ebc5`、完整 g `53d87bcba619a254ca6829d006d8f219a007125dc029d15c9ffa7e2d9eb5854d`；原父 archive `257f7a85dd4703ed578de58befd22131323b66064c9579db59c2094ff100f77f`、系数 `c493afb3920915cf8ac12add0f7f004e9ab83b4c46a8fe5242f454341a8cba78`。

兼容肩 overlay archive `469a06ff635edb358dab1200715c6c47948b818a81c0b0409a402552cfb7a0ad`、系数 `b2c8ea02f10f2bf78a3a93f1fcd223a43fe323c65e8771d91a8e20093e009e52`，组合物理场 `13ed4aa123b36d8855ad0add24f8745e5e3f66009a5addf518df0e653288f2ea`。入口直接调用该物理场的六 jet，参考仍用原完整 g。24 径向、27 角基、4 独立时间基、3 XYZ，共 7776 未知；包括两完整肩的全部内部自由度，不将兼容旋转解作为固定边界。

命令，`I` 为以上三个逐 SHA 实体所在目录，`O` 为可写输出目录：

```sh
OPENBLAS_NUM_THREADS=1 OMP_NUM_THREADS=1 PYTHONDONTWRITEBYTECODE=1 \
VISIBLE_COMPLETE_RECOMPUTE_BASE=1 \
python scripts/3f95_root_compatible_rich_spacetime.py \
 --reference "$I/53d-reference.npz" --parent "$I/c493-parent.npz" \
 --overlay "$I/compatible-overlay.npz" --out "$O" \
 --spans 24 --modes 13 --time-degree 3 --inspect
```

## 真正运行所得

退出码 0；零增量系数 `e187b63d2d0abcad533f5b54f3f44368429297ca2b8bab8d3ed7cc40f28170d6`。全部 O(3) 配准的加权 RMS 为 `0.1835733837023572`，三角中心 RMS 半径差下界为 `0.18543712064368267`。两者是不同的真实下界；取最大可给 δmat 下界，但不能把较大三角值重命名成较小 RMS。相对搜索直径 3.70，三角比 `0.050118140714508826`。这仅是有限点浮点检验，自己的严格直径、材料区间和全管证仍待完成。

真实随机物理方向的配准梯度中心差分相对差 `5.160732952091962e-13`。在原参考 r=1.05、u=2π/27，两镜肩各九真实相位的有向第二基本形式径向分子均保持同负号，行列式均正；这些只是实际点监测，不能代替整个正曲率分区的有向证明。

## 源码修复和后续

修复入口记录中重复的 `source` 关键字，将驱动自身摘要独立记作 `driver_source`；去掉未使用参数。修复后实际执行上述入口，而非只作语法检查。该驱动 SHA `e7871282d5565b50a223b6345a8658bc8dd2ac5ef7054fd1e3b177ef2275b49a`。

同时把旋转位置源码恢复为实际原运行字节 `442d541be4d1181c8e8101e064db72a84a79c3065efd450f2abdaf6eb0c5c09d`；差别仅为元组内数值 0 的拼写，不改变运算，但源码身份不能凭数值等价混用。

当前旧通用求解入口还强制加权 RMS >0.1855，确实排除了此已过真实 5% 搜索三角门的母场。接下来应加入真实三角下界及其对所有物理未知量的导数，同时保留两种量的原名称；不能删掉材料条件或假报 RMS 达标。完整时空非线性步骤尚未在此兼容母场上运行。
