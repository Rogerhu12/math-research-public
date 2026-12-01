# 六正时间真实周期 Newton：完整导数已核，裸全步违反配对度量门

这是对字面 ef48 闭曲面、全部 3168 个真实初相/径/角/XYZ 系数的计算。时间终点为 π/3，取五点 Gauss 正节点加终点，权重分别为总权 .8 和 .2。每相的两个势在自己的同一 Q3、8径×24角、五点积分 Rule 上驻值（10367 个非恒定势未知），没有把旧势用于独立 Rule。初相逆平方根的完整 Sylvester 导数见前一多时间证明稿。

代码现在将同一相的三个对称矩阵基伴随合算；应力与位置回传都对这个矩阵线性，真实六jet、势、径角基只计算一次。原子断点以实际全系数、物理母身份、时间/材料平移、完整 Rule 和三份实际源 SHA 绑定。断点只用于恢复同一算式，不把缓存数值当连续证明。

## 实际裸全步与失败

- 原目标 4.9196197877073984e−12；18个残差对3168未知的真矩阵秩为18（阈值1e−10）。方向范数 .00014064072963881913。
- 一个随机完整XYZ方向、中心差分步1e−5，全18个导数误差最大2.572058885319528e−11；目标方向导数 −9.839239575414792e−12，与 −2||投影残差||² 一致。
- 实际加法逐位核过，child cc15b6f994ac04dff33669dd4b37aa593c59e9992e564e23ed704943477455eb，原始档 feb2d04eef7179b06e0079f9535a17130946449f160903540a41beeb0ced17e1，方向 829dadf427a98b686845f0f856f0ba283274c641717a5cdc6f79fbd268042c6f。重新求其七组真实势后目标为7.10917151979506e−17。
- 原四网加第五，共960744个完整时空点，峰分别902.4214084309、917.6417938650、918.8660888598、923.5281541404、920.9677005881 ppm。**这违反200 ppm硬门，不接受。**
- 其他全部既定有限物理门通过；Kmax2.570709769833039、材料下界.19604763145837079、2373条原射线最小余量.0005868268261712399、法向姿态债≤1.7764e−15。连续P=1.069580344036364e−6，另报。

按H/√detH归一化后重新使用两端真实导数，实际秩为12，方向范数仍.00012699871646332665，故小奇值的行列式分量不能独自解释全部大位移。归一新实体3a4f56c5cb796b47bd66b821d6baf59ea035a3e6d376958a647165676bee0497、档69becb715f9f501ce4154b2134c74a35b97f4fe29c6067441bbbe6192d6865fc的真目标6.787833625720167e−17；其五网尚未计接受。

## 接着用完整度量法方程选方向

系数Euclidean最小范数没有控制真实局部Gram增量。令N为所有原网、全部耦合和正则项的正定法矩阵，D为上面的真实周期残差导数。G=D N⁻¹Dᵀ，d=−N⁻¹DᵀG⁺r；若不截断非零特征值，这给剩余最小二乘解中N范数最小者。只保数值特征子空间时，准确式是Dd=−Π_kept r、F′d=−2||Π_kept r||²；不能冒完整范围。这个方向仍须真实五网、旧射线和周期目标全验收，随后可由超限点增加实际不等式。当前稿不声称已运行这个完整N方向。

## 复算

用 `3f95_root_marked_period_multiphase_newton.py`，原 ef48 包中同一完整factory与两个原档，参数 `--radial 8 --angles 24 --degree 3 --quadrature 5 --directions 1 --fd-step .00001`；取 `--checkpoint DIR --save FILE --coefficient-archive EF48 --candidate-out CHILD`。归一候选另加 `--normalize`。原母与 ef48 的完整构造见实际双端周期稿。

完整五网观察用 `3f95_r262_material_grid_bridge.py` 的 `--bridge-observe-only --retained-grid-count 4 --additional-fit 30 120 11`，前三网7/67/3、12/80/5、18/92/7，第四24/98/9，保持各原偏移及所有原材料结；射线文件绑定 ef48+上述方向+α1。该模式仅观察新场，不把桥目标或任何有限门冒成连续证明。

下面是实际报告的参数、身份和方向检查；不保存可重生数值数组。

### 未归一真实周期报告

```json
{
  "stage": "actual-multiphase-marked-period-Newton-direction",
  "physical": "ea1c36ef74d6104592c87a2a47421cc56d12c56270a974cdd867fcb9c98fc2a5",
  "coefficients": "ef48d964f823a5ab22e252dae91a61c5276d323ba16087e64e5c46e45ef05922",
  "source": "a37e5193bccc0779c00e908bbbbc7e6a64775a5499a208f5863222e41bdb7654",
  "adjoint_source": "4eba342007899faa5a19e340e694cd3021acc842e73ddd3240d5218a9c68f00e",
  "period_source": "2f0bf2fcd332895cb18fe0bddd63be5ce2a1fa0147a1f87d4c871807897bec0d",
  "phases": [
    0.04912411779295931,
    0.24165690412970248,
    0.5235987755982988,
    0.8055406470668951,
    0.9980734334036383,
    1.0471975511965976
  ],
  "weights": [
    0.09477075402247571,
    0.19145146819974654,
    0.22755555555555548,
    0.19145146819974654,
    0.09477075402247571,
    0.2
  ],
  "endpoint": 1.0471975511965976,
  "radial": 8,
  "angles": 24,
  "degree": 3,
  "quadrature": 5,
  "same_stationary_quadrature": true,
  "determinant_normalized": false,
  "full_initial_square_root_derivative": true,
  "potential_unknowns_per_period": 10367,
  "actual_position_unknowns": 3168,
  "residual_rows": 18,
  "period_objective": 4.9196197877073984e-12,
  "singular_values": [
    1.2234134325197052,
    0.4491862699152263,
    0.26988676364099623,
    0.02490824531744298,
    0.00920735567115959,
    0.005518083920022189,
    0.0003449522020340579,
    0.0003112295605981673,
    9.048370872217595e-05,
    8.026640826511238e-05,
    2.022928609990129e-05,
    1.8262583247292764e-05,
    7.760191914297493e-06,
    2.847648553840606e-06,
    1.7110822778025857e-06,
    9.158115408612774e-09,
    2.4237359834558556e-09,
    5.204716918767085e-10
  ],
  "retained_rank": 18,
  "relative_cutoff": 1e-10,
  "predicted_residual_squared": 4.70605507672295e-41,
  "true_directional_derivative": -9.839239575414792e-12,
  "retained_projection_identity": -9.839239575414808e-12,
  "direction_norm": 0.00014064072963881913,
  "direction_sha": "829dadf427a98b686845f0f856f0ba283274c641717a5cdc6f79fbd268042c6f",
  "gradient_sha": "b21e604ce8eb66c892ab56395b9501026e6d9c0d7acaac5224db35c3748938ab",
  "finite_difference": [
    {
      "index": 0,
      "step": 1e-05,
      "direction_sha": "4c3e05ef2df67cae9fa9785befafa9be1103aa8e21095effe02f5e92865c8cda",
      "maximum_error": 2.572058885319528e-11,
      "maximum_derivative": 0.013444708147875975,
      "objective_derivative": 5.814188622061776e-08,
      "objective_central": 5.814186978884007e-08
    }
  ],
  "physical_acceptance": false,
  "continuous_enclosure": false,
  "trial": {
    "field": "cc15b6f994ac04dff33669dd4b37aa593c59e9992e564e23ed704943477455eb",
    "scale": 1.0,
    "archive": "feb2d04eef7179b06e0079f9535a17130946449f160903540a41beeb0ced17e1",
    "period_objective": 7.10917151979506e-17,
    "physical_acceptance": false
  }
}
```

### 归一真实周期报告

```json
{
  "stage": "actual-multiphase-marked-period-Newton-direction",
  "physical": "ea1c36ef74d6104592c87a2a47421cc56d12c56270a974cdd867fcb9c98fc2a5",
  "coefficients": "ef48d964f823a5ab22e252dae91a61c5276d323ba16087e64e5c46e45ef05922",
  "source": "a37e5193bccc0779c00e908bbbbc7e6a64775a5499a208f5863222e41bdb7654",
  "adjoint_source": "4eba342007899faa5a19e340e694cd3021acc842e73ddd3240d5218a9c68f00e",
  "period_source": "2f0bf2fcd332895cb18fe0bddd63be5ce2a1fa0147a1f87d4c871807897bec0d",
  "phases": [
    0.04912411779295931,
    0.24165690412970248,
    0.5235987755982988,
    0.8055406470668951,
    0.9980734334036383,
    1.0471975511965976
  ],
  "weights": [
    0.09477075402247571,
    0.19145146819974654,
    0.22755555555555548,
    0.19145146819974654,
    0.09477075402247571,
    0.2
  ],
  "endpoint": 1.0471975511965976,
  "radial": 8,
  "angles": 24,
  "degree": 3,
  "quadrature": 5,
  "same_stationary_quadrature": true,
  "determinant_normalized": true,
  "full_initial_square_root_derivative": true,
  "potential_unknowns_per_period": 10367,
  "actual_position_unknowns": 3168,
  "residual_rows": 18,
  "period_objective": 4.9196197877410705e-12,
  "singular_values": [
    1.2234134325326613,
    0.4491862699198401,
    0.2698867636434921,
    0.02490824531771699,
    0.009207355671258691,
    0.005518083920078087,
    0.0003449522020374327,
    0.0003112295605924665,
    9.048370872146505e-05,
    8.026640817397674e-05,
    2.0229284511303567e-05,
    1.8262582093099015e-05,
    5.748168377679577e-16,
    2.619024676601079e-16,
    1.4309720000482784e-16,
    1.2983478913994635e-16,
    4.123163477146065e-17,
    6.998648108318068e-18
  ],
  "retained_rank": 12,
  "relative_cutoff": 1e-10,
  "predicted_residual_squared": 5.496887597340357e-24,
  "true_directional_derivative": -9.839239575471153e-12,
  "retained_projection_identity": -9.839239575471147e-12,
  "direction_norm": 0.00012699871646332665,
  "direction_sha": "c325cb82810e62a34c8e022b3e19d29dc29f3173ffe7a665610ef8bbb1e552ba",
  "gradient_sha": "7019e59e121ef71f20d76ec2c6d3791f6d1399cc3325b8d1735d97ee97efe9da",
  "finite_difference": [
    {
      "index": 0,
      "step": 1e-05,
      "direction_sha": "4c3e05ef2df67cae9fa9785befafa9be1103aa8e21095effe02f5e92865c8cda",
      "maximum_error": 2.5754636270858278e-11,
      "maximum_derivative": 0.013444684658598702,
      "objective_derivative": 5.814188622391079e-08,
      "objective_central": 5.8141869802002426e-08
    }
  ],
  "physical_acceptance": false,
  "continuous_enclosure": false,
  "trial": {
    "field": "3a4f56c5cb796b47bd66b821d6baf59ea035a3e6d376958a647165676bee0497",
    "scale": 1.0,
    "archive": "69becb715f9f501ce4154b2134c74a35b97f4fe29c6067441bbbe6192d6865fc",
    "period_objective": 6.787833625720167e-17,
    "physical_acceptance": false
  }
}
```

