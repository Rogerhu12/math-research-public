# 47553769590：从已存新增约束直接续算，四个原完整谱模型再通过

**数值实返。** 同475485的实际点、初度量和完整仿射问题；零新几何、零新完整模型。

本次从475512每个未完成模型的最后选定SOC及其已保存待加入SOC开始。共恢复9148个原已选锥并加入812个待加锥，首个子问题就不同于之前已求的任何子问题。过程中再按原完整矩阵的实际遗漏违约加入1794个锥。所有原线性行、变量、rhs、目标和外部2e−8门均不改变。

run **47553769590**，job **145779125195**，trigger **ab28ba84b6520eb884c269f599d37b9bfd8fd308**。[源](../scripts/r939_continue_the_six_retained_active_cone_sets_from_their_saved_pending_constraints_without_repeating_an_old_subproblem.py) blob **49b3dc2ce65c20a8d1539485d1453499eb0e3dc3**，[参数](../computations/20261205-resume-six-saved-active-cone-sets-from-their-pending-original-violations.json) blob **c0516e5e3ab93351e2b2393369f7a8929f2c5714**。

| 索引/层 | 新子问题 | 最后SOC数（原33298） | solver状态 | 原完整最大raw缺陷 | 全部原门 |
|---|---:|---:|---|---:|---|
| 4/0 | 2 | 1494 | Solved | 6.86819e-9 | 通过 |
| 2/0 | 4 | 2388 | AlmostSolved | 1.47863e-8 | 未通过 |
| 6/0 | 1 | 1257 | Solved | 6.27165e-9 | 通过 |
| 1/0 | 10 | 3103 | Solved | 4.73075e-9 | 通过 |
| 3/0 | 3 | 2059 | Solved | 1.22708e-8 | 通过 |
| 5/0 | 1 | 1453 | AlmostSolved | 9.36450e-9 | 未通过 |

所有六个最终都已无超过固定cut阈值的遗漏违约锥。4、6、1、3的完整谱、全原KKT和材料载荷传递均过同门，可交真实四布局试幅。2和5的原raw缺陷虽也低于2e−8，状态仍为AlmostSolved，因而没有将它们判为通过，也没有套用真实幅。没有再因状态反复运行相同子问题。

科学段 **19.435963153 s**，外层 **19.866297879 s**，21个新子锥／21次原完整KKT检查，0新几何点、0新非线性试幅、0放松原门。每轮实际索引、原始reduced向量及最后完整Q/Q0与双压力都保存。

工件 **15946474291**，**38657883 B**，SHA-256 **68e0bfd662127bc8c8cb148d4123b0795f2223fee3b43968f78d93aeb93c187b**；summary30800 B，SHA-256 **79986cbe241c9dc78cd8eff41b967dbc1024de866db85be7a3a932404e708586**。[完整回执及成员](../computations/20261205-six-continued-active-cones-return-four-more-original-certificates-and-two-status-failures.json)，提交 **81cf60a7e2af8827bc6250465cfaf61f52f2bc13**／blob **40c313efdd9ba033653cb1e23214e69985c3b64d**。

四个新可用方向作用于相同475469物像上的完整九时family，并保留已接受的7/0与8/0、8/1槽；[真实试幅参数](../computations/20261205-four-more-certified-active-cone-directions-on-the-complete-updated-nine-time-family.json)。它们仍只是有限模型下降方向，不是全域等距或厚度。
