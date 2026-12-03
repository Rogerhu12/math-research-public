# 四个新相位修正了整盘 Dirichlet 参数插值

**启发式／数值证据。** 本文记录同一有限定义的实际求解与持出检查；全域强度量证书见后续完整证明。

[运行 47201894399](https://github.com/Rogerhu12/math-research-public/actions/runs/47201894399) 的 [ARM job 144595537539](https://github.com/Rogerhu12/math-research-public/actions/runs/47201894399/job/144595537539) 成功。程序内时 3,846,240,485 ns，外层计时 4,495,720,226 ns。主线触发为 `17d34fbac9dbc8247d721a21234c6e9244044e9f`。直接复用上次 20 阶九个盘的系数与三个边值，在九站分别计算一次、二次参数导数。原九个空间问题、原闭图、经向钟及径向空间发展均未重算。

边界仍随半区间五次插值变动，背景截距仍为 $.84+.10q$。两次参数方程都含背景和全部非零边界模式的导数。二阶强迫还包含总 Hessian 一阶变化的两倍行列式。保留归档的零边界系数值，用它们在强残差下的最小二乘一阶、二阶变化指定共享端迹，按相邻两端的三条迹确定同一 $C^2$ 五次多项式。

| 参数系数的来源 | 求解站数 | 新空间求解 | 持出相位最大相对行列式残差 |
|---|---:|---:|---:|
| 先前以系数五点差计算端导 | 9 | 上游已求 | $.0035173$ |
| 原站上求真实参数方程的最小二乘端导 | 9 | 0 | $3.1548794\times10^{-6}$ |
| 加入四条新站且重新装配共享端迹 | 13 | 4 | $1.4269135\times10^{-7}$ |
| 最终定义的另六个移位分数 | 13 | 0 | $1.4044366\times10^{-7}$ |

第一次按每跨五个偏移分数复查，未过 $7\times10^{-7}$ 的四个区间依次是 $[.5,.625]$、$[.625,.75]$、$[.75,.875]$、$[.875,1]$。只在它们的中点加入新解。最终另六个分数的最大值位于 $q=.307$, $(x,y)\simeq(0,.75)$，属于第一半区间。以上记录是固定采样的强残差，连续相位及全盘认证需另算。闭桥在前次独立验证中仍有大约 $.5$ 到 $.64$ 的真实 Gram 误差。[前次全盘与接缝实算](R938-nine-fixed-Dirichlet-data-on-one-continuous-meridian-and-five-reclamped-physical-spheres.md)

[工件 15773112017](https://github.com/Rogerhu12/math-research-public/actions/runs/47201894399/artifacts/15773112017) 为 197,344 bytes，ZIP SHA256 `eb3d99459cba31f5e1be3be8f952d9693c65f3313ed873f03046745d69d04d03`。摘要 11,582 bytes，SHA256 `873d915109fcaad8e53abe0f3c0b82419865dee960cb771199378fa45c2fcb7e`。全域认证应读取 `complete-shared-q-jets-for-continuum-enclosure.npz`，52,927 bytes，SHA256 `339210d9bd9896805ad4d26e87b5b124dcf4e7e5257cba7dde68522627b296ad`。用其中的共端参数值、一导和二导在实数上装配，可避免把各自圆整的相邻 Bernstein 系数误认作严格同一端迹。

[固定输入及父件](../computations/repair-only-unresolved-Dirichlet-parameter-spans-20261203.json) · [原九站的参数微分与局部修正](../scripts/r938_differentiate_the_nine_returned_positive_disks_in_phase_and_repair_only_unresolved_phase_spans.py)
