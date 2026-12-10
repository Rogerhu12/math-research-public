# H060原M28缺失方向的混合力灵敏度

[已核实的低阶矩阵、极片矩方法及条件](H060_M20_actual_recovery_and_original_column_budgets_4f20805d.md) · [直接读数](../results/runs/48521547449/extension-1-read-H060-recovered-M20-and-retained-force-in-2961-directions/output/H060_signed_low_six_dual_force_at_the_actual_point.json) · [计算脚本](../scripts/H060_missing_harmonics_conditional_mixed_force_sensitivity_4f20805d.mjs) · [逐项估计](../results/source_receipts/H060_missing_harmonics_conditional_mixed_force_sensitivity_4f20805d.json)

读的是615原场，来源 run 48521547449；没有增加一次材料积分或接受步。当前已知108方向中新增24方向本身已不驻定。以下只检查在什么附加假设下可以用保留数据控制未知的1152列，不把上估超过阈值当成实测超标。

## 为什么要计入低阶修正

原脚本[嵌套扩展](../scripts/contact_F15_M24_M28_order_map_4f20805d.py)给新增物理坐标作单位抬升，去掉极片控制分量和旧方向的刚度投影，再作对称特征分解与列缩放。后两级新谱均无截断。M24的新列在21–24阶的坐标块为正交阵乘逆平方根谱，算子范数约0.02291276；M28的新列在25–28阶对应为0.01813125。M28新列还含21–24阶分量，不能用第一个数直接限制这个分量。

取六行归一化的原M20控制，把原列写成 (Zt+Rb,v,z)，Z 为低阶控制的核，R 为其正交补；v、z 为两组新阶。下文同一字母在不等式中指欧氏范数。记原低阶限制的刚度下估为 μ，法向块谱范数开方为 C，s 为控制在 R 上的最小奇异值下估，p、r 是两个高阶对角块条件迹上估的平方根（含裕量）。低阶漂移用历史两次相邻 Frobenius 差；其中未知 M24 矩阵的 Frobenius 范数由低阶、对角块迹及半正定交叉块的 Cauchy 估计。

在原自然矩阵半正定、同一离散导数包络适用、给定谱和有限精度余量成立的条件下，能量三角不等式与控制残差给出

    √μ t ≤ E + C b + p v + r z
    (s−err) b ≤ leak + q t + f₁ v + f₂ z

E 为原归一化列自然能量范数的上估。第二式包括六行误差、原归一化泄漏和乘积舍入。先代入第一式而后解第二式；分母非正即停止。已实核 M20 的低阶功估计为 0.00002271020，不作其余列的替代。

## 第二组对第一组的影响

在 M28 中将 (Zt+Rb,v) 表为 W24 c + (R y,0)。用上两式的 Frobenius 形式先约束 W24 的长度和控制泄漏。原 M28 记录中 W24 的最小自然 Gram 特征值为 1.000000。在所列估计下，控制对 R 的最小奇异值和留存列泄漏给 y ≤ intercept + slope·c；原 Gram 给 gramRoot·c ≤ E + r z + C y。脚本检查 gramRoot > C·slope，因此该分解非奇异，并可估计 c 后再用 v ≤ 1.0001·0.02291276·c。最后把两组估计分别代入实际 TOTAL 的低阶对偶功、法向功、两组高阶点积与舍入预算。

这些是对条件、迹和浮点余量的灵敏度读数。没有原 W，也没有以散列差推测矩阵绝对误差；不能代替原余力门。正式接触判定还要求原独立源、面及相邻空间核对。
