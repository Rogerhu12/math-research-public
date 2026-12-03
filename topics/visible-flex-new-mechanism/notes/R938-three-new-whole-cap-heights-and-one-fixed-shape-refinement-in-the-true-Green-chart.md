# 三个增高的完整 J12 帽与选定同一物体的细层读数

**状态：启发式／数值证据。** 三个新高度的完整球面均已生成并解其整面离散 Green 方程。只增高凸芯没有把内禀圆作用缺陷压小；选出的高度再加密也没有给出趋零证据。本次没有重新求解先前的矮帽。

## 固定物体与几何余量

沿用[有限 J12 真腰和完整双帽](../results/a-finite-turning-angle-waist-for-a-thick-whole-sphere-with-a-rotational-polar-marker.md)的所有参数，只把凸芯半高 $t_0$ 从 $.02$ 改为 $.3,.6,.9$。腰的曲率半径是 $\rho=.36+.64J_{12}(2\theta-\pi)$，其精确四轴半弦差下界为 $93332480/100138500>.93$。两肩平行环仍长 $.24$，中央柱半高 $.01$，外平行半径 $R=.34$。真旋转极的凸芯使用 $a_0=.05,c_0=.1,\epsilon=.001,\delta=.0001$；此处的全极图定义与[首次全 Green 回执](R938-the-first-actual-whole-Green-readings-of-the-finite-spectrum-round-pole-carrier.md)相同。

这里可以用整个芯的圆锥包围改进只分别取水平、竖直极值的长方体估计。设 $\ell=.32\pi,\ T=1+\delta/2,\ t_f=t_0/(1-a_0)$，芯的水平基体为支撑 $h-R$ 的凸域 $P$。因 $G\ge f(p_P)$ 及 $f(s)\ge s-\delta/2$，芯内满足
$$
p_P(x)+|v|/t_f\le T.
$$
因此它包含于 $T\operatorname{conv}(P\times\{0\},(0,\pm t_f))$，这里“包含于”指芯是右侧凸包的子集。凸函数 $|(x,v+.25)|$ 在该凸包上的上界可取其基底与两个顶点上的最大值，随后外平行层增加至多 $R$。整闭体的直径有上界
$$
D_*=2\max\left\{
\sqrt{(.36+\ell+.0025)^2+.25^2},\
R+\max\!\left(\sqrt{T^2(.36+\ell-R)^2+.25^2},\ .25+Tt_f\right)
\right\}.
$$
同一双侧正常管构造给 reach $\ge.34$。该估计是几何推导，下面浮点显示值仅用于阅读；用 $\pi<22/7$ 仍可得到 $D_*<3.075$（最高帽）及足够严格的宏幅余量。它不证明这些静态体已经有内在等距圆作用。

| 凸芯半高 | 实际极高 | $D_*$ 显示值 | $.34/D_*$ 显示值 | 有理半弦下界除以 $D_*$ |
|---|---:|---:|---:|---:|
| .3 | .89 | 2.790796064 | .121829038 | .333967052 |
| .6 | 1.19 | 2.790796064 | .121829038 | .333967052 |
| .9 | 1.49 | 3.074831579 | .110575162 | .303117068 |

四次真实腰读数均为 $A=1.362631951762061,\ B=.4156804514601188$，差 $.9469515003019422$；这些浮点值与前述有理下界分别记账。

## 整面实际读数

三个设计采用相同的 81,281 顶点／162,052 三角形布局，各 160 径向圈、508 个角。按整个已解析 Green 纬域的恢复梯度振幅选出 $.3$ 后，先保存该完整参数，再只对这一物体生成 240,721 顶点／480,420 三角形、236 圈／1,020 角的细层。布局是更细的固定物体读数，不声称径向结点集合严格嵌套。

| 凸芯半高／布局 | 恢复梯度 $\Omega$ | 对应最优共同度量误差读数 | 恢复梯度峰 $H$ | 分片平梯度 $\Omega$ |
|---|---:|---:|---:|---:|
| .3／设计 | 3.489281800016196 | .9407625213397338 | −4.4318600228436145 | 4.820238142314894 |
| .6／设计 | 5.091743253628467 | .987780528192503 | −4.035934270070563 | 6.943814560004212 |
| .9／设计 | 6.215681627482186 | .9960122587373424 | −3.8637705913444775 | 8.054672290659262 |
| 同一 .3／细层 | 3.7572122378458865 | .9543679695060724 | −4.539802734035987 | 4.668481286892574 |

共同误差列仅是离散振幅的 $\tanh(\Omega/2)$，不是全连续误差下界或证书。这些峰已移向极区；恢复梯度与分片平梯度的差异仍大，尚未包围连续极点邻域。不能从本轮有限读数推断不存在别的精确帽，也不能把成功解离散 Green 线性系统当成等距方程已解。先前 $.02$ 帽的细层恢复振幅是 $3.215984906540926$，故本次只增高并未改善这一实际指标。下一次形状设计须同时放开固定平行环及帽部形状；新的[转角平台腰](../results/a-broad-turning-mass-plateau-supports-the-entire-marked-quarter-phase-with-both-poles-free.md)还允许把标记移至腰柱、释放整个极帽。

## 可复现来源与实际开销

入口 [r938_change_the_whole_finite_spectrum_cap_height_and_compare_its_intrinsic_density.py](../scripts/r938_change_the_whole_finite_spectrum_cap_height_and_compare_its_intrinsic_density.py) Git blob 46b5b7ff05476fa77cc7d4c7e0235c50da7b4f78，SHA-256 8a896628362160a4cd68c0a9f27a0829f43dba21dedb01cebd3afd8fc36f8ca4；[参数](../computations/compare-three-new-complete-fejer-cap-heights-with-one-fixed-held-refinement-20261203.json) SHA-256 db552f417132f01cd62fa47b971a9d821626bf5db98a6d1291a86819b9b57f83。整位置构造及 Green 离散核的依赖 SHA 固定在该参数中。

[运行 47076829314](https://github.com/Rogerhu12/math-research-public/actions/runs/47076829314)，[job 144150127575](https://github.com/Rogerhu12/math-research-public/actions/runs/47076829314/job/144150127575)，触发提交 ec828a07a55d5de4f5e0825834abae4c6ba93152。本轮新解恰为三种新物体加一个选定物体的细层；old_Green_solves、old_PDE_steps、old_fits 均为零。外层 35475563503 ns 包含内层 35025829439 ns，不能相加计费。

摘要 32665 B，SHA-256 83c5d8df79ecbebfaafff5baff14b9c9a10120db6d07844e3901917b07fb2821。选定文件 selected-whole-height.json 共 577 B，SHA-256 329b28cd46e377d5284e876e374ae51937b959db99a822df0f35426f3425b420。临时[官方工件 15702854965](https://github.com/Rogerhu12/math-research-public/actions/runs/47076829314/artifacts/15702854965) ZIP 24863532 B，SHA-256 187545d545d9805948454b42d515d1cb8e0a7525632147d013e00d7ebde8081e；大数据不入 git 或 Release。

| 输出 | 字节数 | SHA-256 |
|---|---:|---|
| new-high-whole-cap-position-0.npz | 1972956 | 58bba3a5c55e6c6718b2cb3b34bc95a3dea372338b1e03db60a90d250dbfd3cd |
| new-fejer-round-cap-Green-0.npz | 2477825 | 6d090009d8a4fc5b780baef78c47d57524c4485290345e9a8bcb10c77a39210e |
| new-high-whole-cap-position-1.npz | 1968820 | bd44c1a5e268911e71a52b783acabd6088dd7fb1f18fb4a05f51d0ce5041b7df |
| new-fejer-round-cap-Green-1.npz | 2433399 | 84fc27716636e74b13c2970d5ea658bf3d17bd31e7607757d553b1f73f0977ab |
| new-high-whole-cap-position-2.npz | 1961869 | f8f3fc347a61ba2e3df57658111b27cccbcd7c2752e2b55e1fb15756589a54c7 |
| new-fejer-round-cap-Green-2.npz | 2434180 | 14ea4ff738563134d3ed0d735a31f25db85e7ba8709821475647fb2c5737dcb1 |
| new-high-whole-cap-position-3.npz | 5919148 | a5277a3268d619a96885d6ca2f7c6e4ea480609d11519313927a175524a51074 |
| new-fejer-round-cap-Green-3.npz | 7477783 | 239201b74bd01117e2da463f100d71c3fbb14ccbb4020066fe763e52012cdef8 |
