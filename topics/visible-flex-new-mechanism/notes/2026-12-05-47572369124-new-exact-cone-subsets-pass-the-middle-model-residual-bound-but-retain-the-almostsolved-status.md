# 中后段新模型的完整残差已达原数值界，求解器仍标 AlmostSolved

**可信度：有限数值证据。** 未宣称严格最优性或实际非线性改善。

[47572369124](https://github.com/Rogerhu12/math-research-public/actions/runs/47572369124)，job145837883831，trigger `5c99cfa6526e68ae1a009e96220927c4fbabf43c`，源 `0273c63d7661c502d22dafa685537f1172568363`，config `19477cd6e062bbd006defd038eca820a767bc80d`，workflow `0a9bad3d4ab93316981a91ab9d2070871cd4c32f`。

唯一输入是47571408270新初g/48步物体的 i7 原完整模型：所有59900行、769变量、19454个完整Lorentz锥及所有线性界均不变。不重建完整模型，不重复原完整求解，不涉及另外两个已过模型。

## 六个新子问题

每轮保留全部线性行，缺失SOC的dual扩成0、slack取原 $b-Az$，在原全模型上读所有实际余量。锥数依次384、640、896、1071、1103、1121；加入737个实际遗漏锥。最后没有遗漏违约。

最后一轮原始记录为：

- 状态 **AlmostSolved**，49次迭代；
- 完整最大残差 **1.5419842847030907e−8**，小于原2e−8；
- 完整stationarity **3.9465810305311834e−10**；
- gap **8.992806499463768e−14**；
- 全实际SOC最小余 **−1.326852033800563e−8**；
- 原峰1.0622877913，线性全谱峰.7432243010254991；
- 全局正标签控制盒原证仍通过，uniform scale=1。

本次预先规定状态也须Solved，因而产物保持 `accepted_for_actual_trial=false`，提议family的i7仍0。这个状态位描述求解器，没有把同一个有限向量判成几何不可能，也不说明真实拉回不能改善。继续工作应针对实际数学性质；不能为改变一个状态字符串无止境重复同一模型。可以直接对已留存原始矩阵与实际控制给有向的有限可行上包，再检验新的真实拉回；这项尚未执行。

## 费用与可复现数据

六个新精确SOC子问题，六次全KKT读取。求解墙时共1.987702586秒；科学段2.490995682秒，外围2.865067694秒，峰RSS141928 KiB。0旧完整求解重复、0新完整装配、0新几何/逆/PDE。

工件 **15954891007 / 5294503 B / SHA256 8ac731afd0a96249a921f5f66619e06f3b16b42b941a77b5b5c56f64385f02ec**。
summary **22863 B / SHA256 b5d92444b77ce998b1daac6a0ce4f48d68e35b48a12932f41b64e41508acf871**。
每个新子集的完整原行映射、原raw primal/reduced dual/slack、下一批ID和原全实际slack全部存档。

报告继承对象中顶层 `iterations=41`、`scientific_solve_ns=4194670551` 是先前完整模型的旧字段，不是本次费用；本次以 `active_rounds` 的49次末迭代和 `solver_wall_ns=1987702586`、总科学墙时为准。此处明确修正解读，不重新执行已付模型。旧理论依据是[完整乘积锥与零延拓命题](../results/R939-an-exact-active-product-cone-solve-with-zero-extended-duals-certifies-the-unchanged-full-material-problem.md)。
