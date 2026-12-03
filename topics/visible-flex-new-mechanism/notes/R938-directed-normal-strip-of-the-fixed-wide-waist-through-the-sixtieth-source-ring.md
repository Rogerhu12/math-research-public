# 宽腰固定位置到第60个原纬圈的完整双侧法管

**状态：已证明（计算辅助）；仅为原有限位置到第60圈的双侧法向条带。**

2026-12-03 的公开 [Actions 作业 144139271594](https://github.com/Rogerhu12/math-research-public/actions/runs/47073687234/job/144139271594) 验证了同一个六分量物理位置。对原材料坐标的全部角、从腰至第60圈的每个径向点以及每个有号法向距离 $ |d|\le 3/10 $，四个多项式严格正。由[四个法管判据](../results/R938-a-pointwise-Cartesian-two-jet-test-for-the-global-normal-tube-of-the-wide-carrier.md)及腰环绕数，这给出上、下完整肩和中间真腰柱的法坐标联合单射，包含不同基点、不同偏距的比较。

每一行的下界是**从腰到该纬圈的累计界**。设 $Y=X+dN$，则 $A=[Y_h,Y_{u,h}], B=Y_h\cdot N_h,C=[N_h,Y_{u,h}],D=(Y_u\times Y_t)\cdot N$。

| 终圈 | 径向材料坐标 | 四个累计下界（向下取整） | 四列分别未定的四分圈角格 |
|---|---:|---|---|
| 60 | 原圈60 | $A,B,C,D>0$ | 0 / 0 / 0 / 0 |
| 68 | .30131541102249393 | −.042441 / .145011 / .031849 / .003735 | 26 / 0 / 0 / 0 |
| 74 | .326517005228893 | −.098900 / .145011 / .031849 / −.020638 | 40 / 0 / 0 / 2 |

首个未定格在第61圈内，第123时间子格、四分圈第306个角格（从0计）。这一格的 $A$ 包围下端约 −.00141420。第68圈以后的同一固定定义一直计算到第74圈，全部包围均有限。未及严格正的下端表示这次计算不能判定符号。

[两项内域测试与实际边界圈](../results/R938-two-interior-normal-tests-suffice-with-rim-data-and-one-support-inequality-closes-the-sphere.md)将第68圈所需的新增计算缩成上肩**最外一圈**的 $A(u,d)>0$。其余内域、端圈的 $C$、绕数和另一镜侧已有覆盖。本回执尚未验证该最外圈的 $A$。第74圈的 $D$ 另有两个角格需处理。远帽闭合及整个闭球的 reach 仍待验证。

输入为原物理矩 `moment-time-1-physical_shape_moment.npz`（921728 B，SHA-256 `6fd6b36e98672f8184b14464a9ddf545f121216c1fd7fdaf6c6e5171dd5311c3`），来自 [run 47049343096](https://github.com/Rogerhu12/math-research-public/actions/runs/47049343096/artifacts/15692780558)，原 ZIP 47668266 B、SHA-256 `acb2dd44dfd757965dd5aa0315f1ff10ca2c7b41138318714f349fb322a7127a`。这是一份以确定函数定义的近等距位置，其度量误差另有区间证明。法管计算用了从相同位置导出的真实几何法向。

新入口 [六体坐标验证器](../scripts/r938_enclose_the_actual_wide_waist_normal_strip_in_six_material_body_fields.py) 的 Git blob 为 `55a82d531c4f61b9b65d9fa4b9c7991134c115d9`、SHA-256 `e82ce470abd6737c1274e31b78501e563fc49e7239105ff5a2556fa5dad11884`；[固定配置](../computations/enclose-the-four-signed-normal-tests-of-the-actual-wide-waist-in-its-body-frame-20261203.json) 的 SHA-256 为 `6a88ae385f82f6c8f6eee764f517852ff2d9a97014b5f1479076feb7c3852f0d`；[工作流](../../../.github/workflows/visible-enclose-the-four-normal-tests-of-the-actual-wide-waist-in-six-body-fields-20261203.yml) 的触发提交为 `a276f274ee476b8fdce250e3280f167983c9e559`。每个四分圈1024角格，Arb 128位，时间多项式6阶，每原区间2个时间段（在真实材料拼接处再分割），有号偏距4分。新计算没有重解旧PDE或重复旧度量认证。

作业外部实测 140741095453 ns，内含 140424375200 ns。完整摘要 33344 B，SHA-256 `160ddb2d8df87f934cfc9c0f663b57cab01152ce86cf3f9918ca8989da18a041`；[artifact 15702841591](https://github.com/Rogerhu12/math-research-public/actions/runs/47073687234/artifacts/15702841591) 的 ZIP 共8199 B，SHA-256 `f668658b0a94a0731239f4750794846941f51501d563cef590756175b6ae0609`。
