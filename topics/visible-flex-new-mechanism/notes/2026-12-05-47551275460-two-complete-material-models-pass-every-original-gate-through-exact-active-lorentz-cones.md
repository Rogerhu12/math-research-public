# 47551275460：两个原完整材料谱模型由精确活动锥通过全部原门

**数值证据。** 本次不含真实材料试幅、曲面新点或新的物理变形。两个方向的真实试幅另行运行。

同一个475485有限模型经475505更严求解仍未满足完整门后，按其已存原始slack和dual选取完整Lorentz三行约束。保留全部3075原线性行、770原变量、目标、参考及实际基点。每轮在原完整102969行矩阵中检查遗漏锥，再把实际违反的整锥加入；没有拆成几个方向的射线近似。

[严格有限命题](../results/R939-an-exact-active-product-cone-solve-with-zero-extended-duals-certifies-the-unchanged-full-material-problem.md)解释了为何子问题dual零扩展可以认证同一个完整问题，以及普通浮点门和严格有向证书的区别。缺失slack取原b−Az、缺失dual精确为零；本次保存每轮原始子向量及原行映射，不截断或掩盖原完整锥的负余量。

run **47551275460**，job **145771297286**，trigger **b9438be06d3787bee69f97e27f2347a3de8de676**。[源](../scripts/r939_solve_exact_active_lorentz_subsets_of_the_retained_material_models_and_check_every_original_primal_and_dual_row.py) blob **e5384c92f5c94c9dc6f4baa0eeb15abffce516f8**，[参数](../computations/20261205-exact-active-spectral-cones-with-complete-original-model-certificates.json) blob **9a10a9ddc148fa30317bc35e9bd1de96cd213b74**。

| 时间索引/层 | 新子问题数 | 最后包含的SOC（原33298） | 最后仍遗漏违约数 | 完整最大raw缺陷 | 原完整门 |
|---|---:|---:|---:|---:|---|
| 8/1 | 5 | 755 | 0 | 1.25962e-8 | 通过 |
| 4/0 | 6 | 1463 | 27 | 8.06838e-2 | 未通过 |
| 2/0 | 6 | 1664 | 1145 | 1.77063e-1 | 未通过 |
| 6/0 | 6 | 1242 | 15 | 1.17212e-1 | 未通过 |
| 1/0 | 6 | 1664 | 1332 | 1.18277e-1 | 未通过 |
| 3/0 | 6 | 1664 | 293 | 1.31104e-1 | 未通过 |
| 5/0 | 6 | 1451 | 2 | 9.13433e-3 | 未通过 |
| 7/0 | 4 | 965 | 0 | 4.49270e-9 | 通过 |

8/1和7/0最后状态均为Solved，原全矩阵的平稳性、方程、gap、所有原锥余量、完整二阶谱以及物理Q到材料系数的梯度传递均通过同一 **2e−8** 门。预测完整谱峰分别 **.7909331191452936** 和 **.9097531980473547**，其当前真实基点峰分别1.1017593471154266和1.3895688006104985。原基点和同一初度量未变。

六个未通过者仍有实际遗漏约束，不能用小锥的Solved状态宣布全模型成功。本次每模型至多六个新子问题，是一次有限计算预算。最后已求集合、下一批真实遗漏违约ID及全部向量均已存。后续[续算](../computations/20261205-resume-six-saved-active-cone-sets-from-their-pending-original-violations.json)直接从最后集合加上这些新ID开始，绝不重新跑早期子问题。

科学段 **18.464302691 s**，外层 **18.902268471 s**。45个新精确锥子问题、45次原全KKT检查、7796个已实际加入的原锥；0新完整模型重装、0几何点、0非线性幅、0门槛放松。每个有限模型的完整Q/Q0、双压力及另外的PSD参数参考载荷都保留。已交实际物形分支同一可复用exchange函数，避免另行实现。

[完整回执、所有八模型与53个成员](../computations/20261205-active-full-spectral-return-with-two-original-gates-passed-and-six-saved-next-constraint-sets.json)：提交 **b5e1e0e92575ed07173e517d3417927b75160809**，blob **dde354cbf14f31dbb64882b0e98c8ca77ee078e5**。工件 **15944904452**，**58401806 B**，SHA-256 **887d38ad1ad3b307be646eceadf98b385a13ad26d5b41c87faa8315f576821cb**；summary52460 B，SHA-256 **a17b6e1dce7c7fa77347a0ba96c988cb6d12451f54169945b1dfb381cd1d860c**。

[两个方向的真实幅参数](../computations/20261205-two-certified-active-cone-directions-on-the-actual-nine-time-material-family.json)继续固定475469物像及实际475273初g，读取原九时完整family、base和缓存，要求工作集及三份独立布局真实全谱都下降才接受。完整模型的可用下降方向不能代替该真实验证，更不能代替全M×τ或reach。
