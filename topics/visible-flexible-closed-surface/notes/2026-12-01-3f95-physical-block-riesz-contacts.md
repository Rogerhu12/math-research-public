# 真实完整正规块逆的物理接触方向

原曲率接触LP虽同时核完整E/F/G和主曲率，其Riesz方向仍仅用逐系数标量D²；这与新的精确meridian块Newton预条件器不同。现把两者统一到同一个实际场、原J/Jᵀ/W和正则项，不更改物理未知、原数据点、完整g或材料下界。

设H=ΣJᵀWJ+λ²I，D为原白化对角，B为DHD的真实子午向对角块，接触协向量矩阵为C。新物理方向使用

```math
U=D B^{-1}D C^T,\qquad G_C=C D B^{-1}D C^T.
```

每个块包含全部时间、角向与XYZ未知；块内Cholesky求解不取进一步标量近似。接触矩阵按真实局部径向支撑装配G_C，只取各块实际非零接触行，不建立全体未知×所有接触的巨型稠密representer。LP解出权重后再通过同一块逆施加其线性组合，仍叠加实际受材料约束的Newton方向，并由原完整非线性网逐一检查。

`PhysicalContactRiesz`绑真实系数SHA、完整形状及D的逐项值，错场或错白化直接拒绝。未选择exact-blocks的旧源保留原算法。

## 已实际完成的六图验证

真实完整13b父加非零XYZ/全部时间场，系数`4c2e989dc80347e3936e01f92964adac513255f550d09d8704c4764669dc792d`；1188未知，三个原网共144592点。48个真实接触分别为24个完整度量Rayleigh协向量和24个主曲率协向量。实际局部Gram对独立全变量块作用：

```json
{
  "stage": "actual-complete-physical-riesz-contact-fixture",
  "source": "4e04d83b98a86445b18f37f149c35c1835cd209d21807146756c6dfeee0211e8",
  "physical_parent": "original-complete-cooriented-13b",
  "field": "4c2e989dc80347e3936e01f92964adac513255f550d09d8704c4764669dc792d",
  "unknowns": 1188,
  "actual_points": 144592,
  "metric_rows": 24,
  "curvature_rows": 24,
  "column_relative_errors": [
    1.2725691839419112e-15,
    4.60811885480537e-16,
    2.3875575911061734e-16,
    6.719591677128586e-16
  ],
  "combined_action_relative_error": 2.950047859472832e-16,
  "positive_quadratic": 6619189.168804047,
  "physical_differential_relative_errors": [
    2.4000489661489306e-10,
    2.7508115575352e-10,
    5.7149930853736286e-11,
    1.4631128517702962e-10
  ],
  "whole_continuous_proof": false
}
```

此核验只验证实际物理协向量单位、局部块装配和方向施加，不是连续曲面结论，也不声称Newton已收敛。命令：

```bash
OPENBLAS_NUM_THREADS=1 OMP_NUM_THREADS=1 MKL_NUM_THREADS=1 python -u scripts/3f95_root_complete_spacetime_block_preconditioner.py --contact-fixture --out block-contact-fixture
```

## 当前真实续算

已从原8f/9f父的a65faed9真48/13/5场继续，保持原26/84/9起三训练网，另加43/115/15参数的原独立全网707200点，故旧独立网从此明确改为训练用途。总点1307750，23328物理未知未减少。新观察改用47/131/19参数网：观察器参数`--radial 30 --angles 100 --phases 13`。实际已开始装配四个网的完整正规块；尚未报新接受步，不能把本源码当数值改善。

```bash
OPENBLAS_NUM_THREADS=1 OMP_NUM_THREADS=1 MKL_NUM_THREADS=1 python -u scripts/3f95_root_rolled_curvature_spacetime.py \
  --parent-kind rolled --linear-solver exact-blocks \
  --shoulder rolled-m108.npz --parent rolled-peak128.npz \
  --out block-contact-registered-93a-48 --warm a65fa-field-3.npz \
  --spans 48 --modes 13 --time-degree 5 --radial 26 --angles 84 --phases 9 \
  --include-independent-fit --exchange-radial 43 --exchange-angles 115 --exchange-phases 15 \
  --steps 5 --iterations 2400
```

真实输出、源副本及日志在会话`root-full-waist/`，大数组不进Git。保存每个实际接受字段后再做新的独立检查；全域Gram与全时几何仍须分别支付。
