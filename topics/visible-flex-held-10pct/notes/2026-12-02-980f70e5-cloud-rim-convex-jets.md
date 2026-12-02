# 真实强场切口上连接两侧二阶数据的几何预算

采用[整圈 Cartesian 登记](2026-12-02-980f70e5-cloud-cartesian-circle.md)的同一刚体放置。取真帽与真肩在各角的已登记位置、一阶矩阵和二阶矩阵，分别作同一常数 $\lambda\in[0,1]$ 的凸组合。整圈和所有 $\lambda$ 满足

| 数量 | 连续界 |
|---|---:|
| 相对固定物理切口度量误差 | $<1.640862\,10^{-7}$ |
| 实际绝对主曲率 | $<3.327600760$ |
| 支撑、包含半径 | $>1.2301281715$、$<1.256502514$ |

在 $g$ 单位基 $\partial_r/\sqrt E,\partial_\theta/R$ 上，记一阶两列为 $J_c,J_s$，二阶双线性矩阵为 $H_c,H_s$，其中使用普通坐标二导后以相同基缩放。由全圈向量上界有 $d=\|J_c-J_s\|<0.000782547460$、$h=\|H_c-H_s\|<0.006317993$，后者由两个对角槽及两份混合槽的平方和开方给出。两者均可取 Frobenius 范数。对 $J_\lambda=(1-\lambda)J_s+\lambda J_c$，精确恒等式

$$ J_\lambda^T J_\lambda=(1-\lambda)J_s^TJ_s+\lambda J_c^TJ_c-\lambda(1-\lambda)(J_c-J_s)^T(J_c-J_s) $$

给出 $\varepsilon=\max(\varepsilon_c,\varepsilon_s)+d^2/4$。原帽、肩的真实物理误差分别小于 $1.099102674\,10^{-8}$、$5.181795\,10^{-9}$。令 $m=\sqrt{1-\varepsilon}$，则所有中间矩阵的最小奇异值均不小于 $m$。端点法向在 $J_\lambda$ 切平面的投影至多 $d/m$；正定向沿不退化线段连续，且 $d/m<1$ 排除了直角，所以中间法向与任一端点的欧氏距离均至多 $\sqrt2 d/m$。

对肩真张量外圈的水平复数 Fourier 系数，将各正负奇频成对并用 $|(x+y)/2|+|(x-y)/2|=\max(|x|,|y|)$，竖直取各频绝对和。按真 $s_r=1/r_s$ 和 $s_{rr}=0$ 缩放，得 $\|H_s\|_{F}<5.873918259$。因 $\|H_c\|\le\|H_s\|+h$，在测试单位材料向量时，向法向投影的凸组合二导至多

$$K_c(1+\varepsilon_c)+h+(\|H_s\|+h)\sqrt2 d/m.$$

除以中间浸入速度平方下界 $1-\varepsilon$，得到表中曲率。以肩自己的外圈实际半径上界 $P$ 和支撑下界 $S$ 计算，整条线段有 $|X_\lambda|\le P+\|\Delta X\|$、$X_\lambda\cdot n_\lambda\ge S-P\sqrt2d/m-\|\Delta X\|$。

每个固定 $\lambda$ 的一、二阶数据沿角方向相容。若把这条线段作为将来实际径向修补的一阶近似，为保持 $10^{-6}$ 门，额外一阶算子误差的一个严格充分余量为 $4.17956799\,10^{-7}$，由 $\sqrt{1+10^{-6}}-\sqrt{1+\varepsilon}$ 得出。实际随半径变化的权重会产生 $\lambda'\Delta X$ 和更高阶项；此处证明的边界线段尚未形成一条跨宽为正、两端连接现有几何的修补，也没有给出全图嵌入。

[核对程序](../scripts/resume_980f70e5/cartesian_rim_collar_budget.py) 同时从真物理度量文件核验固定图册的精确 $s_r$、$s_r^2$ 确实落在原 Cartesian 计算实际使用的两个向外区间内。[逐项回执](../scripts/resume_980f70e5/parameters/strong-cartesian-rim/registered-rim-convex-jets.json) 保存有理数和原文件 SHA；云肩真物理误差回执的 SHA 为 `919668357641569aa5e669a2757418950831a49f73e43a160de7e2a142d2fa58`。
