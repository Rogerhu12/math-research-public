# 保留全部真实点的逐时间片完整网与算子

四网1307750点完整layout在实际正规块装配第三网中被SIGKILL/137终止，maxRSS709720KiB；只有输入a65真场另存field-0，尚未有新的实际接受步，不把终止当作改良。源、旧日志与原a65系数均保留。

新网把原六图父的实际base六jet按原chart和每一个原时间片逐个写入本地可重建mmap。点列表、材料坐标、参考完整g、Christoffel、Gauss、周期物理未知和原Sobolev对角全部保留。每次真实观察、完整metric Jacobian、adjoint及metric/curvature接触选择逐原时间片运行原公式，最后对全部时间归约。adjoint只改变加法次序，不删方程；全部数据仍由同一原正常权重进入正规算子。清洁mmap页可回收，旧实际输入和已接受位置不删除。

## 实际同场对照

真实13b完整父加非零XYZ/时间系数，原1188未知，47064点、六原时间片。新旧全base、完整metric/gamma/kg、点集、时间/角矩阵及Sobolev对角逐项完全相同。实际重新算出的度量/曲率摘要相同；完整J/adjoint以及全部Rayleigh接触分数差如下。

```json
{
  "stage": "actual-time-sliced-complete-grid-fixture",
  "source": "03117f972a1a9688f7cda93149627e0594d899378bd3b7454a22ac35c9e242e3",
  "field": "fa8d69900fcfecac55fdc54a51bfa333e2de97a4221e7281aec9a5bc6e805a2e",
  "unknowns": 1188,
  "actual_points": 47064,
  "actual_time_slices": 6,
  "literal_base_and_metric_equal": true,
  "errors": {
    "details": 2.888314587501384e-16,
    "summary": 0.0,
    "jacobian": 1.0842021724855044e-19,
    "adjoint_relative": 2.4745793774833456e-16,
    "adjoint_pairing": 1.3877787807814457e-17,
    "all_contact_scores": 4.440892098500626e-16
  },
  "max_rss_KiB": 110268,
  "physical_points_removed": false,
  "whole_continuous_proof": false
}
```

完整wrapper的36个实际父/线性算子/时间片选项组合也运行通过，所有下游--parent等参数逐项不变。它并不证明整体metric或法管，也没有证明CG到求解容差。新增入口是`--time-sliced`，其余科学命令与[分块接触](2026-12-01-3f95-physical-block-riesz-contacts.md)相同；完整场从a65保存位置续算，原三网和新第四网全部保留。不同求和次序产生的新实际系数须用自身SHA记录。

```bash
OPENBLAS_NUM_THREADS=1 OMP_NUM_THREADS=1 MKL_NUM_THREADS=1 python -u scripts/3f95_root_complete_spacetime_time_sliced_grid.py --out time-sliced-fixture
python scripts/3f95_root_rolled_curvature_spacetime.py --parser-fixture
```

此源可用于新全六图时空父；独立g与物理父仍由真实Space确定，时间切片不改变二者身份。
