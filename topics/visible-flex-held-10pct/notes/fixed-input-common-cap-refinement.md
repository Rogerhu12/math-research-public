# 原共同输入上的真正径向和角频精化入口

本说明对应 `refine_common_cap_quintic.cjs`，源码 SHA256
`b433e4c7e59a7b4b896004189b238ed3c67413d8ad25a31fc2eff8bccd2353e4`，
及 `read_refined_common_cap_cartesian.cjs`，SHA256
`449c5050f950e42f15d11e7abc502f31ac29fa66d5c48eee4df002328918ee4e`。
这是可运行的同输入入口；本说明不把尚未运行的层登记为数值结论。

## 1. 固定的数学对象

入口从一个已经真回的626格、97个余弦系数的共同帽场读取原始输入。
它重新安装原 `raw-100.json`、完整shared词和六个polar词，
核对canonical、control、shared、raw、geometry及全部四份Cauchy边字。
原 `common.nested(factor)` 保留每一个真实材料窗口端点；
factor为1、2、4时分别有313、626、1252格。

物理标记度量、整个材料环、完整原曲线、相位约定、内均值及两端高度函数均固定。
原外Cauchy包仍完整保留；这个有限Dirichlet问题的高度迹截断仍严格为
$\cos(2k\theta)$、$0\le k\le96$。
增加内部未知数到 $M>96$ 时，两端新增系数必须为准确的零，
不能从完整Cauchy包中悄悄取出原先未在Dirichlet问题中使用的更高高度系数。

因此新层改变的是有限逼近空间与原方程的求值分辨率。
这不改变定义输入，也不另调scalar内均值来消去period。

## 2. 起始场不是新的解

对原每一格的五次Hermite多项式，在新准确有理节点上读取值、
径向一导和二导。重合节点直接复制原三个jet，保留原二进制字；
新增内部角频的起始系数为零。
该操作只产生warm seed，保存文件明确没有 `collocation` 回执。

随后调用同一个 `joint_quintic_equation.cjs::collocationTrial`：
在全部新节点与每格两个原Gauss点重新求值和回代原非线性方程。
每次保存实际history、最小凸方向、最终原残差、所有jet以及内外真实DN差。
旧626/96/256层已经付过，入口拒绝以相同三个参数再次求它。

没有用插值误差或旧场残差冒新层结果。
即使某次回代仍高于原迭代内部 $10^{-11}$ 判断值，
也如实保存这个状态；`below_original_iteration_tolerance` 只是实际比较，
不替代后面的连续证明。

## 3. 每个新场自己的连续和完整空间读回

`verify` 遍历该新场的全部材料格，重新生成：

- 原有号分子全格界与凸方向；
- 该场内外完整角均值spin；
- 该场的全环空间发展误差和相对原标记度量的谱误差。

角向norming节点数是
$2^{\lceil\log_2(1024M/96)\rceil}$；
端部spin入口也按实际 $M$ 选择自己的足够角节点。
字段、连续行、输入来源和精化参数均写入独立包。

新reader只把原单场reader的626格结构守卫换成上述明确精化结构守卫。
其 `fullChart`、原完整位置程序及全部参照迹计算路径保持不变。
它保存两端 $X,X_r,X_\theta,X_{rr},X_{r\theta},X_{\theta\theta}$，
核原位置字，并列出径向子步翻倍与角节点翻倍的实际差。
这些有限读回仍不冒作连续接缝上界。

更高模场不能直接交给仍只接受97系数的旧R287/R290完整帽守卫；
要付它自己的完整空间域与接缝包围后才能登记整个帽的精化结果。

## 4. 可复现调用

令 `PAID` 是已付原626场所在目录，`OUT` 是一个新的独立目录。
完整raw、geometry、control路径沿用该场原词。

```sh
deno run --allow-all refine_common_cap_quintic.cjs seed RAW GEO CONTROL PAID OUT 4 128 512
deno run --allow-all refine_common_cap_quintic.cjs return RAW GEO CONTROL PAID OUT 4 128 512 24
deno run --allow-all refine_common_cap_quintic.cjs verify RAW GEO CONTROL PAID OUT 4 128 512
deno run --allow-all read_refined_common_cap_cartesian.cjs RAW GEO CONTROL OUT OUT/cartesian.json 1024 2
```

纯径向粗层用1/96/256，纯径向细层用4/96/256；
4/128/512同时细化径向网格、内部角空间与原角求值网格。
所有这些调用都是待实际执行的层选择，不是已达到误差门槛的声明。

## 5. 已执行的独立插值核对和范围

在三个不同的有理分格上，用独立幂函数及其准确导数核对0至5次多项式。
V8实际比较1782个值/一导/二导，最大绝对差
$8.881784197001252\,10^{-16}$；
162个重合节点字逐字保持。
该核对验证新warm resampling的端点和导数约定，不是一次帽方程求解。

[R271](../results/R271-constructive-c2-refinement-of-the-same-zero-period-annulus.md)
证明的是其特定零period目标的有效精化存在性，且scalar均值是同一原问题中的未知数。
这里保留一个已给定的实际scalar字，所以不据R271断言本场period会随网格消失。
本入口也没有预设误差必然单调下降；真实三层返回、连续误差、完整两jet以及
同词肩部和全时闭族条件仍须分别实际完成。


## 6. 本身角带宽增加时，已有常数20的明确适用范围

这一步只推广传播公式中的一个已证估计，不借用旧场数值。
设新场自身仍满足 $|\nabla_gZ|<.083$、$1\le E<1.005$、
$|v|<10^{-9}$，且有限高度带宽为 $\cos(2k\theta)$、$0\le k\le M$。
沿用
$s=Z_r$、$t=Z_\theta/r$、$\ell=\sqrt{1-t^2}$、
$R=\sqrt{E-s^2-Et^2}$ 及 $W=B_hT-AN$。
原连接的准确消项给出

$$
Lc=\frac{s(s_\theta-t)}{\ell R},\qquad
L_r=\ell-\frac{t(s_\theta-t)}{\ell},\qquad
W_\theta=-(Lc+Av)T-(L_r+B_hv)N.
$$

自身梯度域蕴含
$|s|<.084$、$|t|<.083$、$\ell,R>.99$、
$|A|<.008$、$B_h<1.003$。
Bernstein角导不等式作用于有限的 $s$，给出
$|s_\theta-t|<.168M+.083$，因而

$$
|W_\theta|
<
1+(.168M+.083)
 \left(\frac{.084}{.99^2}+\frac{.083}{.99}\right)
 +1.011\,10^{-9}.
$$

右边随 $M$ 增加。
在 $M=640$ 时它小于19.243435，因此对 $96\le M\le640$，
原有常数20仍成立。
这个证明不对非线性角相位作有限带宽假设，只对原有限高度的 $s$ 使用Bernstein不等式。

用现有240位有向有理核实际核对 $M=96,128,192,256,512,640$；
相应上界分别小于3.748477、4.659945、6.482881、8.305818、
15.597563、19.243435。
因此常见的128、256、512内部角模精化无需放大这个常数。
新场自身的梯度、$E$和$v$条件仍须逐场支付；
本节不解除旧97系数守卫，也不把尚未生成的高模场登记为有效证书。

完整帽接口还有独立的有限表示条件：冻结中心核 `2b1a01f…` 的 `signedEndpointSeries` 要求 `p.order <= H.K`。第一阶 `NV` 有号中心的角阶数会随内部高度阶数增加；原M96场已达到384。后续M128、256等场必须显式提高接口的 `options.order` 并重付加权尾与完整接口，不能仅解除97系数守卫后沿用默认384阶输出。
