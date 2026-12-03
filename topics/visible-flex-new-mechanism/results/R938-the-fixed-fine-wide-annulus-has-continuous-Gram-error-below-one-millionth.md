# R938：固定 fine 单矩宽腰的整圈、连续径向度量界小于 $10^{-6}$

**状态：已证明（采用所列有限有向算术计算）。** 本结论关于一个明确固定的 $C^2$ 位置场在带边环带上的第一基本形式。它不宣称已经完成闭曲面、全局嵌入、正常管或固定度量精化到零。

## 固定对象及结论

使用 [物理时间矩的实际回执](../notes/R938-the-actual-three-physical-time-moment-reconstructions.md) 中 fine 层的唯一单 shape-moment 定义

- 文件：`moment-time-1-physical_shape_moment.npz`，921728 bytes；
- SHA-256：`6fd6b36e98672f8184b14464a9ddf545f121216c1fd7fdaf6c6e5171dd5311c3`；
- 不变的真腰参数：$(.31,.21,.15,.01)$；不变的原子午度量 $g=dt^2+p(t)^2du^2$；
- 完整定义域：$0\le t\le t_*=5882007452315891/18014398509481984$，$u\in\mathbb R/(2\pi\mathbb Z)$。显示值 $t_*=0.326517005228893$。

取该文件定义的分片时间多项式、有限角 Fourier 势 $F$，按照 [整圈 signed-Gauss 后验定理](R938-a-whole-circle-signed-Gram-estimate-for-the-returned-physical-shape-moment.md) 的定义，以真腰的原位置、原标号和原 Darboux 架解径向常微分方程，得到实际位置 $X$。这里未用有限角多项式替换真腰。

对每个真实连续参数 $(t,u)$，均有
$$
\left\|g^{-1/2}(DX^\top DX-g)g^{-1/2}\right\|_{\rm op}
\ \le\
77115945974500400054173516901566993682194\,10^{-47}
\ <10^{-6}.
$$
所列 rational-decimal 上界的向上显示值为 $7.711594597450042\times10^{-7}$。对原第68圈 $t\le0.30131541102249393$ 的全部前缀，同一次计算给向上显示界 $2.667713731486599\times10^{-7}$。

由于误差严格小于1，$DX$ 处处秩为2，所以本结论也证明这个固定位置场是正则浸入。尚未据此推断全局一一性。

## 连续域证法及实际有向输出

前述后验定理先严格定义
$$
Z_t=p^{-2}F_{uu}+(p'/p)F_t,\quad L=\kappa+Z,\quad
m=p^{-2}F_u,\quad n=p^{-1}F_t,
$$
并使用同一组满足 $e_t=mN,\ T_t=nN,\ N_t=-me-nT$ 的架及 $X_t=T$。两条 Codazzi 方程恒成立。其唯一 Gauss 缺陷为
$$
w=L\,F_t/p-F_u^2/p^3+p'',\qquad I=\int_0^t w,\qquad J=\int_0^t I.
$$
把 $w,I,J$ 的有符号全历史组合后再包围，不能在内部圈重置积分或用另一张位置图的导数。令 $\Delta=X_u-pe$。该定理给出
$$
\Delta=-Je+\int_0^t JmN+
\int_0^t\left(\int_0^s I(r)N_r(r)\,dr\right)\times T(s)\,ds
$$
及三种连续非负积分上界的最小值。若其商 $|\Delta|/p\le d$，真实位置的相对 Gram 算子误差不超过 $2d+d^2$。

本次按原存储间隔及真实子午解析接点分成151个连续时间小区间，保留全部74个原间隔的前缀。每一小区间用12阶时间 Taylor 模型及其全区间高阶余项；每个象限用3072个角区间及角、时两次 Bernstein 插值余项。工作精度152 bits。真腰曲率的比较 Fourier 模型取1024个偶谐波、最高组合空间频率2686，原真密度在2048个区间上有向积分；4、6、8阶密度导数所得尾界的向上显示值依次为
$$
2.3284093725195503\,10^{-7},\quad
7.869870709639937\,10^{-8},\quad
2.3365047478122834\,10^{-7}.
$$
选用最小者仅作为真曲率与比较多项式之间的误差，不改动 $F$、$p$、初始腰或 $X$。

最坏小区间编号150，角区间编号491/3072，其径向端点为
$$
t_0=11681169729247051/36028797018963968,\qquad
t_1=5882007452315891/18014398509481984.
$$
该单元的 $d$ 上界为
$$
38557965553666661838362537412737591947355\,10^{-47}.
$$
取全部角区间和径向单元上界的最大值，得到上面的全域界。比较变量只涉及有限次数有向四则运算、正下界下的倒数、正根式、整函数及已经给出的 Taylor/积分余项；输入系数有限，子午半径正性、密度归一化正性、时间及角 norming 因子的正性均在实际入口检查。最后的有向输出及每一个保存的前缀均为有限数。原始回执见 [逐前缀记录](../notes/R938-the-first-continuous-whole-wide-annulus-below-one-millionth.md)。

在时间接点 $F,F_t$ 相合，故 $m,n$ 连续，且其所需角导数连续。径向 ODE 的解及其角导数连续，$X_{tt}=nN$、$X_{tu}=T_u$、$X_{uu}$ 连续。因此 $X$ 在原74个间隔的内部边界上也是 $C^2$；无需额外假设 $F_{tt}$ 相合。

## 可复现入口和预算

实际公开 Actions：run **47055245033**，job **144076837869**，触发提交 `6254d0e534627bedf8a8f911e5a655423584e2e8`。

- 入口 `scripts/r938_enclose_the_combined_signed_Gauss_history_of_the_actual_single_shape_moment.py`，git blob `bc7497382e8a2f6ea6c8d42e514ab2f62fac45be`，文件 SHA-256 `14472b81f9ff978ee57dc58e300e64c0735b4969d4760fffd57209f652c7e04d`；
- 有向模型 `scripts/r938_directed_time_and_angular_models_for_the_combined_physical_Gauss_residual.py`，blob `22072b4e3583ca1a1d466528fe4b13ee0615ac97`；
- 公共算术依赖 blob `d9086f7396b9ee638afc8ac56de43b5e422945e6`；
- 完整配置 `computations/enclose-the-actual-fine-single-moment-wide-waist-with-combined-Gauss-histories-20261203.json`，包含旧输入、summary 和 artifact 的实际哈希及所有数值参数；
- workflow `.github/workflows/visible-enclose-the-frozen-physical-wide-waist-with-combined-cumulative-Gauss-history-20261203.yml`。

本次0 PDE步、0时间矩重拟合、0旧12次位置发展重读。外部实际计时480376777940 ns；其中包含内部科学计时480203423314 ns，不相加。summary 137260 bytes，SHA-256 `7d7a6551fd848061b424e5c8440a3e9e87c7d57e3ef75dd1fd2ce28365108b60`；不将大 summary 或可重算数组提交。artifact **15695288341**，22013 bytes，ZIP SHA-256 `40c634932e7d4b91cbe5b72bae3edab12a598306bf4da0b4c26aaffdfd83702f`。首个除法接口失败及其实际费用另见既存修复笔记，未覆盖或重算该记录。

## 本结论实际消去的缺口

原先 fine 单矩的 $2.9341684\times10^{-7}$ 只是有限位置读数；现在同一固定 $X$ 的所有角、所有径向中间值均已小于 $10^{-6}$。由于 $g$ 与 $u$ 无关，$X_\alpha(t,u)=X(t,u+\alpha)$ 对这个同一 $g$ 的误差界对全部相位也成立。

然而，这仍是带边环带。闭帽、原真平口的精确 $C^2$ 匹配、全闭面正常管、宏幅与异像条件须在同一个完整族中完成。加密本次有向证明参数只收紧对同一非零缺陷的上界，不能冒充题目第5条要求的固定度量实际解精化到求解容差。该项仍需对实际定义序列证明和计算。
