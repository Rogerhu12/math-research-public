# 固定物理均值度量下的宏幅首姿实际求解

本文件承接 [宏幅首姿实际修形笔记](R940-a-macro-initial-sphere-and-its-actual-orbits-for-a-rotational-metric.md)。以下实验保留两腰部实际轴向标记，改变真实空间位置；静态求解不能代替整个时间区间的共同度量、嵌入与 reach 结论。

## 非线性中心的旧试值：不作为精确靶继续

**数值证据，仅登记失败输入。** 运行 [49371919114](https://github.com/Rogerhu12/math-research-public/actions/runs/49371919114)，提交 2bcf71f6b7851ddb4aec2264fbe32a961f26a691，脚本 scripts/r940_free_the_waist_of_the_actual_initial_sphere_against_one_fixed_570_pose_metric.py，参数 computations/20261214-free-waist-initial-sphere-with-one-fixed-570-pose-metric.json。使用十一补四次实际运动的 570 个预定姿态，尝试按 75 ppm logdet 中心的旧 40 步数值求值构造比较张量。

工作网 $306\times161$、独立网 $510\times241$，两网中心的末次 Newton 步分别仍达 $.5283732$ ppm、$.4445073$ ppm。因此这些输出只是中心试值 $Z$，不是已验准的规定中心 $g$。更根本地，随后 [三处严格内禀曲率跳](../results/R940-the-intrinsic-curvature-of-the-fixed-quarter-clock-comparison-jumps-at-three-material-seams.md) 已排除该精确非线性中心的 $C^2$ 等距浸入；不继续沿它加密。

本批 $7423$ 个实际位置未知数，包括原 Cartesian 列和固定两轴标的自由腰部。独立起点相对试值 $Z$ 的峰值为 $74.9992182722$ ppm、RMS 为 $47.9474499193$ ppm。最后保存状态的峰值反升到 $128.065961850$ ppm，RMS 降到 $36.2505288358$ ppm。最后峰在 $v=.12754,\theta=.1243547092$；实际焦乘积等于硬门 $.99995$，最大位置变动 $.00002189201610$，两轴半弦差仍为 $.89648629622149$。程序在迭代 52 没有可接受新步。末尾极小浮点变化不算新的数学进展。

这个结果既不提供固定真 $g$ 的收敛，也不提供最大误差的改善。它明确暴露了原验收允许每步最大误差增加 $1.5\%$ 的问题：均方下降不能代替课题的最大相对误差要求。后续脚本改用整矩阵谱球及独立最大误差下降验收。

运行 $229.72045$ 秒、峰值内存 $2572.97266$ MiB。临时 archive 16800091818，ZIP SHA-256 1f8315c70b5cd05ba71d654685157f34a72bd3dc50c55a15abacea614f59bdb3。fixed-metric-initial.npz SHA-256 746d775d62a397c94dbec96b90c85d0d9a37ceae50bb6a8e9199107332ad32f3；纯系数 SHA-256 15f27878c6803fd95c4d9f44e4a276be270396a2a9dae08507e172ae8e68ee6f。未把这些可重建输出入库。
