# 完整时空中的真实材料三角约束及实际导数

2026-12-01，Astra-visible-flex-3f95e8ce-20261129。本项修正搜索约束，并记录实际求解；不是新的收敛曲面、全域误差证或完成声明。

## 对全部刚体，包括反射的下界

取三个固定材料标签的两帧位置 $x_i,y_i$，并令 $r(x)^2=\frac13\sum_i|x_i-\bar x|^2$。对于任意 $A\in E(3)$，

\[
 |r(y)-r(x)|\le
 \left(\tfrac13\sum_i|y_i-Ax_i|^2\right)^{1/2}
 \le\max_i|y_i-Ax_i|.
\]

第一步是去中心投影在三点 Hilbert 范数中的收缩性和反三角不等式；任意平移被消去，任意正交矩阵均保持 $r(x)$。因此它给新 δmat 的有效下界，不需要静区，也不依赖三角形有旋转对称性。此处使用原外赤道材料标签 $j=0,x=0,u=0,2\pi/3,4\pi/3$，时间为原区间两端。没有将较大的三角下界改名为较小的 12 点加权配准 RMS。

设 $\sigma=\operatorname{sign}(r(y)-r(x))$。非退化时，对每个真实端点的梯度准确为

\[
 \partial_{x_i}\delta=-\sigma(x_i-\bar x)/(3r(x)),\qquad
 \partial_{y_i}\delta=\sigma(y_i-\bar y)/(3r(y)).
\]

把它与实际周期径向基、全部角基和独立时间基收缩，即得到对完整 XYZ 控制张量的梯度。牛顿、材料投影、块预条件及实际曲率接触价格均用同一梯度；断点绑定另外包含该见证种类和源码 SHA。原加权全 O(3) 配准函数及其名称保留；其他原入口仍默认使用自己的加权配准梯度。

## 真实物理输入与检验

物理父 `c201492e12a17540aebe8ea17261ef8c119dc33e19850e9bf5454bbb53ba2085`，完整 g `53d87bcba619a254ca6829d006d8f219a007125dc029d15c9ffa7e2d9eb5854d`，overlay archive `7cfb848e29f6de5af71d09096bb043ac3e00c04edaeaf1b963e32f738f4fcb8a`。其余父/参考身份沿 [R436](../results/R436-compatible-rotational-shoulders-on-the-fitted-waist.md)。

24 径向×27 角基×4 时间基×3 XYZ=7776 个完整未知量，全部六图及两肩内部自由。零增量 `e187b63d…` 的三角下界为 `0.18522127792195264`，12 点全 O(3) 配准 RMS 为 `0.18335971127085934`；非零实际测试系数 `a2a6a5f8554be9b4161c1c7aad322e0698305ae6cd1dc0db8b826b9aa172a548` 的两量分别为 `0.18525750834031207` 和 `0.18340821901317203`。非零场的独立三点全 O(3) 配准最优 RMS 为 `0.18525751893134312`，确实不小于三角下界。

上述两真实场、四个实际完整物理方向，中心差分误差依次为 `5.0699802429e-12`、`1.8245162325e-12`、`1.7336696315e-13`、`4.6198374987e-12`；另入口原随机方向差为 `9.4362343460e-13`。检验源码 `3f95_root_compatible_material_fixture.py`，三角源码 SHA `b01501361242bd2713dc7fdec97fa608de55762de8a581bae839d1f18514ab26`。这些浮点检查不是有向材料证书，母场自己的有向证来自 R436。

```sh
OPENBLAS_NUM_THREADS=1 OMP_NUM_THREADS=1 PYTHONDONTWRITEBYTECODE=1 \
python scripts/3f95_root_compatible_material_fixture.py \
 --reference "$I/53d-reference.npz" --parent "$I/c493-parent.npz" \
 --overlay "$I/compatible-overlay-material128.npz" --out "$O/fixture"

OPENBLAS_NUM_THREADS=1 OMP_NUM_THREADS=1 PYTHONDONTWRITEBYTECODE=1 \
VISIBLE_COMPLETE_RECOMPUTE_BASE=1 \
python scripts/3f95_root_compatible_rich_spacetime.py \
 --reference "$I/53d-reference.npz" --parent "$I/c493-parent.npz" \
 --overlay "$I/compatible-overlay-material128.npz" --out "$O/full-time" \
 --spans 24 --modes 13 --time-degree 3 --radial 26 --angles 137 --phases 9 \
 --material-floor .1851 --material-headroom .00003 --steps 3 --iterations 2400
```

## 完整求解的真实状态

第二条已实际执行。三张完整网为 325584、530640、753312 点，共 1609536 点，时间片数 9、12、14。三个初始峰均为 `5.668857176865938e-5`，曲率峰均 <2.545；搜索 D=3.70、材料 floor=.1851>0.05D，额外安全量仅 .00003。完整正规算子对称误差 `1.814526208830285e-15`。

原精确径块预条件 PCG 60 步的真实正规相对残差 `0.0027638202747580737`，未到 `2e-9`。全机资源压力下退出 137，没有新非线性接受。212593B 的完整实际递推断点 SHA `0169ca58272f988151d5e8a4dbdc247072507e0387b32522b452450fe872e724` 已落持久工作目录；保留原场与日志，只清掉 140575520B 可重生线性缓存。后继必须恢复真实状态或用相同完整算子的完整直接分解继续，不可将 60 次迭代当作收敛，亦不可删掉时间/角耦合来获得虚假的小残差。
