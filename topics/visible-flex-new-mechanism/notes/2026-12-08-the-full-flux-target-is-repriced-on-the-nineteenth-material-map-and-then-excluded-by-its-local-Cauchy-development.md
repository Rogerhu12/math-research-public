# 全通量目标在真实十九步材料图上的新价，以及随后得到的严格排除

状态：完整有限点的真实数值价；它没有移动世界、材料图或目标的独立参数。随后[局部负曲率Cauchy定理](../results/R940-a-circular-arc-on-a-flat-waist-forces-the-actual-negative-curvature-development-even-for-a-C2-embedding.md)严格排除了这份固定目标，因此没有对它启动长期物理拟合。

读取的是原 joint19 的全部710859北盘世界二阶导和真实Q64二阶导。真实Q身份为43f851015f24af7e762f91235149a234bed9297c24bab0a67e025ece24683760，物形参数SHA-256为4e35484fa241d48b18ec8fc3b2ebcdeb03209be831086cbfd2783df44336cf83；完整世界与材料数组所在成员SHA-256为2b367c78c4bca455b7f01eadbb1cab2eec81a25de21ba491c3019400539e54f5。按原目标重价得到原报告的0.13175164725606864，核实没有漏掉材料拉回或补充足。

新目标为run48102539883所选、在[全径曲率与通量证明](../results/R940-a-single-new-material-metric-on-the-twentieth-physical-sphere-passes-the-full-waist-flux-and-curvature-tests.md)中定义的同一个固定函数。为了匹配实际物理开平领，插入长度e=0.012的产品圆柱：c=exp(-2e/R)，在s≤c取h=2logR-logc+a(s/c)，在s≥c取h=2logR-logs。此C²移领不重解原21系数，也不改变原帽的内在几何。原P/(2π)与目标R的运行浮点值完全相同；精确约束末三系数与运行代表值的有向差小于1.11e−16。

全部真实点的新价是：

| 量 | 实际数值 |
|---|---:|
| 完整对数 Gram 峰 | 0.5017919802596732 |
| 完整相对 Gram 峰 | 0.6516783954341756 |
| 最小、最大相对特征值 | [0.6720943361328581,1.6516783954341756] |
| 实际19物的原极网格半面积求积 | 96.43075985858619 |
| 新目标加领后的半面积求积 | 104.92219095824646 |

最后两个数是求积数值；新目标原先的有向半面积窗移领后包含于[104.87179823368615,104.97261873368615]，但这里打印的二进制端数仍只是该窗的运行表示。实际19物与global二十七物的面积明显不同，共享解析领或必要条件不能代替为各自真实输入选择目标。

几何与Q完全未变，所以本次新增物步、材料步和目标优化步都是零。没有重复PDE、锥求解、KD搜索或图逆证明；新价科学时间2.091847953秒。未给出全连续域Gram界。

原生run48106872248、job147620905543，触发63938800f57e9d601aa6b15af7a5a899eff6d305，源fb2ed1572d18eb711b519c30a756a0ba61e60707，对应[完整重价脚本](../scripts/r940_price_the_full_flux_metric_on_the_actual_nineteenth_world_and_material_field.py)及[参数](../computations/20261208-price-the-new-full-flux-metric-on-the-actual-nineteenth-complete-field.json)。配置SHA-256为a6a1ce75ea847461cb572ac5ee9910985b4f9138949d667db0199ae5fda3e4de。工件16189695205有49655字节，SHA-256为73ea4a1f5a98b516d7f2da0dee9ece6918cc9def1ae7afc65788ae9909f4693b；其中保留目标的精确自由参数、实际最坏256点、材料图和原世界六喷。

新的严格排除与这个有限误差值无关：在圆半径300、弧长6.20的真座上，该目标的负曲率Cauchy发展在特征仍远离两端时就强迫主曲率绝对值超过3.408157743407，因此精确实现的reach小于0.293413650，低于真座弦迫出的所需半径下界0.61998。加任何长度的同Γ圆柱都不改变这个局部发展。不能据此声称一个数值1ppm误差下界。

后续保留真实19物及其[已证连续Cartesian核](../results/R940-the-actual-nineteenth-cartesian-cap-has-a-continuous-focal-support-and-diameter-certificate.md)，换用已经付清负曲率Cauchy发展的整段领，再在领后拟合自由极帽。该新目标还须以本物的真实Q和面积重新选择。
