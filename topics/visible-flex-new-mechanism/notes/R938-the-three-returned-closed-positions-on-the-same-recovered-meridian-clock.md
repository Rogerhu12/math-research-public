# 冻结同一子午时钟后的三个实际闭位置及其度量

[运行 47193974953](https://github.com/Rogerhu12/math-research-public/actions/runs/47193974953) 与[任务 144566810060](https://github.com/Rogerhu12/math-research-public/actions/runs/47193974953/job/144566810060) 完整恢复了三个闭位置。它们由各自的一张径向五次、周向 Fourier 的位置及固定宽度的两端修正定义，共用上一次四步返回的子午时钟。三相的原始积分图在靠近腰的同一物理站已严重偏离目标。闭合所需的端点修正保住了六项空间导数，三个闭图的度量和曲率仍显著超标。

| 原相位 | 末圈位置峰差 | 主动闭合前的桥上最大 Gram 误差 | 闭图最大 Gram 误差 | 最大实主曲率 | 有向面积模最小样本 | 实际弦给出的直径下界 |
|---:|---:|---:|---:|---:|---:|---:|
| 0 | 0.32830387 | 8,999.27 | 8,999.43 | 17,792.17 | 0.061797 | 2.722768 |
| 0.5 | 0.15057553 | 263.86 | 265.39 | 4,794.18 | 0.131355 | 2.482721 |
| 1 | 0.57300518 | 14,159.02 | 12,410.99 | 165,499.43 | 0.083190 | 10.767983 |

表中度量是对目标归一后 $2\times2$ Gram 缺陷的谱范数。面积模按子午和纬向单位尺度归一。三张闭图的最坏度量站点均为 $x=0.07857142857142857$、$s=0.05755246043365672$；其物料角分别为 $5.74797573, 2.29222381, 5.08038729$。两端六导的最大分量误差均小于 $2.42\,10^{-14}$。三张固定正盘单独测得的最大度量误差仍为 $2.64352\,10^{-6}, 1.14593\,10^{-5}, 5.24417\,10^{-5}$。若保留同一 Dirichlet 边值，正盘可用更高阶零迹多项式及同标签空间发展精化。各位置表是独立采样，尚无整球管半径或全时度量上界。[同边值的全盘度量控制](../results/a-fixed-positive-Dirichlet-disk-can-be-refined-on-the-same-spherical-metric-with-a-scalar-whole-disk-error-bound.md)

恢复核直接使用原始投影控制、归档隐根、时间分段及各结点的 $p,d$。相对于原归档，$p,d,s$ 的最大复读差分别为 $1.11\,10^{-16},4.44\,10^{-15},1.11\,10^{-16}$。首次位置读取中 $s(0)=5.89517\,10^{-19}$，归一为 $4.30244\,10^{-19}$，最小归一间距为 $0.00204640$。此次按 $(s-s(0))/(s(1)-s(0))$ 定位，准确辨明了此前合并报错的两个条件。上一次恢复重新求得的转折和积分截点与归档分别相差 $5.55\,10^{-16},8.55\,10^{-15}$，全部独立控制及隐根参数逐位一致。原相位 0 的已存整角场得以直接使用，共同投影和另外两相的独立场全部返回。

子午终点 $s=1.370194065982883$、$p=0.21000000000000021$；子午长度独立积分差为 $2.22\,10^{-16}$。各径向积分多项式实导数的独立站点读数满足 $\max|(\log p)_x+vd|\le1.43\,10^{-14}$、$\max|s_x-pd|\le2.89\,10^{-15}$、$\max|p_s+v|\le8.89\,10^{-16}$，最小 $s_x=0.19211437$。这些值限定于该有限定义与实读站点。第一个方程的余值远小于同图的空间度量误差。以三相同一钟作点态最小二乘，其不可由标量钟消去的加权 RMS 峰为 $13.05429$，在 $x=0.06197279$；400 个可辨识站点中 178 个最优无约束解为非正。全图上仍可直接改变真实的两个切向量。[挠率原函数和闭图度量](../results/the-vector-primitive-of-torsion-gives-the-actual-metric-of-a-registered-position-including-both-closed-rim-corrections.md)

本次没有重解旧正盘、隐根、六条轴或四次 Gauss–Newton 更新。源 blob `aa9a4cdac692e9cc8c9fc6ab627240f3f92b6ee1`，配置 `3df12f66f77f9eaf47b37ad1ac4303d80ce90016`；外层 38,697,543,297 ns，包含内层 37,953,459,487 ns。[运行 47193965011](https://github.com/Rogerhu12/math-research-public/actions/runs/47193965011) 的旧工作流配置检查在科学脚本之前停止，没有科学工件。此后成功的[工件 15769226197](https://github.com/Rogerhu12/math-research-public/actions/runs/47193974953/artifacts/15769226197) 为 17,275,217 字节，ZIP SHA-256 为 `42511873495b4d49be4c3a0166c6b6244c914cf7265ff464c06b26c819a00c16`。相位 0 已付的原整角场和四步归档见[首次分支运输记录](R938-actual-branchwise-normal-transport-on-three-free-caps-and-the-shared-physical-clock.md)。

| 返回件 | 字节 | SHA-256 |
|---|---:|---|
| `phase-0-closed-Cartesian-position.npz` | 1978600 | `390a8948cae2eb8b20c3972d6c04bd8b3bab0f8a68365d9a6657177f983b13a0` |
| `phase-0-raw-integrated-world-rings.npz` | 529744 | `468ffe9acaadade9b3faf3f407a7a3654fe36952e7b6aea1588a16157e1066aa` |
| `phase-1-closed-Cartesian-position.npz` | 1976749 | `b3bc87d92ddc4d7888a20e390e2cbba83000d510b8f3a79ceef482f8b6155ce2` |
| `phase-1-new-whole-normal-field.npz` | 4966378 | `04a558773b9a80633e2ac9816254ad1b336b74dd980e48636055d68507c3533a` |
| `phase-1-raw-integrated-world-rings.npz` | 526627 | `6dbdad1e5899070d70c69b707972d3b2e2c940bb6e8637f0f99e75f438bf0815` |
| `phase-2-closed-Cartesian-position.npz` | 1974764 | `31cbcb8723b0b1220084b02a403ff939df79d09fd0bb2f16107445212fb1935b` |
| `phase-2-new-whole-normal-field.npz` | 4793705 | `0ff6ccb70587cf36284a81046e53d1d6522c2f605fd0f4ae300f9e3b87d682b6` |
| `phase-2-raw-integrated-world-rings.npz` | 515267 | `b9a0e737265370a926ab2b7cb44be14a897485494ce3eaf87c4e0f78ee74e087` |
| `summary.json` | 18841 | `ae1c97c3e064956b6ae6623489c6cc496931c20fc0d5f5688a7d8079d1fb4e8a` |
| `three-phases-signed-clock-projection.npz` | 13506 | `a91ceff3f8056d6ad1e035867f8a9b5d1428889b3d7f59b934d1c8ea692ccf6c` |
