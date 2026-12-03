# R938：同一完整宽腰位置的三层恢复、全部相移及公共径钟实际结果

**状态：数值证据；本候选未达到课题标准。** 本次从已经保存的同一188控制量恢复，没有PDE步或优化调用。三持出布局、全部有序角对、真实初始Gram和公共径钟比较都已经完成。下一次应改变实际位置并保护原真腰，不得把本次读数误记成尚未运行。

## 先看决定路线的数据

|持出布局（径/原函数角/读角）|相对原指定单位径钟的最大Gram|相对真实初始度量的四分之一相位最大误差|最优公共径钟仍需的误差|采样最大真主曲率|
|---|---:|---:|---:|---:|
|56/512/64|.4299910223|.5003913546|.2001469091|7.016327251|
|96/768/96|.4437924801|.5109333061|.2035642762|7.025800535|
|144/1024/128|.4411224876|.5107441576|.2034670679|7.016327251|

真实度量的Schur补最小值约.794，故这些有限样点未退化；但相位误差没有接近 $10^{-6}$。中档在 $(t,u,v)=(.562252911022494,5.6286868376817125,.2617993877991494)$ 给正广义特征值比1.5109333061307977。由已证明的 [任意共同度量必要条件](../results/R938-the-entire-quarter-phase-metric-of-a-single-fixed-wide-waist-position.md)，此浮点读数对应必要误差约.20348342382622508。它不是有向严证，但已清楚说明这张候选不能只换公共径向钟来补足五个数量级。

最坏单位径钟Gram在 $t\approx.56$ 的内部纬圈；最大主曲率却在 $t\approx.0092$ 至 $.0097,\ u=0$ 的近腰处。角向单位速度恒等式的读数误差在 $9\times10^{-16}$ 内，主要缺陷是径向速度和混合项。近腰曲率的恶化应在下一定义中消除，不能仅继续降低全域平均残量。

三档样点直径下界约2.763220142，真腰材料半弦差约.935168799，两者的读数比约.338434417。分母只是有限样点直径下界，尚不能将这个比声明成宏幅下界。原曲线宏幅定理与整体直径上界仍须合用。最大曲率约7意味着此图的局部正常半径已远小于按样点直径所要求的.2763；本次仍按浮点几何证据登记，不冒有向reach结论。

有限点对Federer商最小读数为.1563、.1573、.1680，只给真实下确界的上方采样，**不是reach下界**。本次没有全域嵌入或全闭正常管证明。

## 位置、独立导数与相位的一致性

全部相移从实际持出位置的同一六jet计算，没有改用单独积分的Darboux框或另一个拟合位置。三档的全部有序对与四分之一相位最大值差小于 $1.3\times10^{-9}$，实际存储对称误差同量级；独立二维广义特征值核对差小于 $1.7\times10^{-16}$。角向独立差分随步长缩小而收敛，但这只是对同一个非等距候选的读数收敛，不能替代题目第5条的固定度量精确解逼近。

下一定义的目标应直接包含 $E$ 的角变化及 $F$，允许共同正径向因子，保留初始真腰/所需Cauchy数据并加入曲率门。若改变固定度量或形状参数，须明确作为新输入；待选定后，题目要求的实际精化仍保持同一 $g$、参数和相位区间。

## 实际回执与可复现入口

run **47058176406** / job **144086724681** / 触发 `2d8652cfe4b810bc8920f0a3b7ae331c3d8167d8`。
入口 `scripts/r938_restore_the_fixed_whole_wide_position_and_read_every_quarter_phase.py` blob `5b083f754bc0bd0706df2e25d497bb5c1eb1fc43`；配置 `computations/run-restore-wide-waist-complete-map-and-true-quarter-phase-20261203.json` 固定所有父文件及库版本。原已接受188变量 SHA-256 `b69ebc1838ae1625e5b3363d910aa21c7faeb7f3d6bd1bad9f23f830fbf44c6c`，两个已完成fit未重复。

外部实际4557765727 ns，内部3694787904 ns已包含在其中。summary28007 bytes/`6983a0b02e2447068c764825364b06cf69fc07334feeed2958b4ede011d97eed`。artifact **15696296657** /7171606 bytes，ZIP SHA-256 `403ce5febbd72f42110f09de726b05c7c3c1c2ca4b58b11e9599cdc2e8d14a5f`。每张单独位置文件都小于5MB；可重算文件按根规矩15仅存artifact，不提交git。完整小回执如下。

```json
{
  "outer_actual_subprocess_ns": 4557765727,
  "run": "47058176406",
  "commit": "2d8652cfe4b810bc8920f0a3b7ae331c3d8167d8",
  "source_sha256": "879e5f7d91676def55bbbeca1e41e49a7e3afebd22c8297175a5a87fde10502b",
  "config_sha256": "24d8fe7128e5a25df3bcb0508811ae9663778d810ea8dc4fe3169f6a36b9445e",
  "returncode": 0,
  "status": "completed all three restored full-map and phase layouts",
  "error": null,
  "summary_bytes": 28007,
  "summary_sha256": "6983a0b02e2447068c764825364b06cf69fc07334feeed2958b4ede011d97eed",
  "contained_ns": 3694787904,
  "new_PDE": 0,
  "repeated_PDE": 0,
  "new_fits": 0,
  "repeated_fits": 0,
  "recovered_held": [
    {
      "radial_rows": 155,
      "angular": 64,
      "primitive_nodes": 512,
      "relative_Gram_operator": 0.42999102227772623,
      "EFG_max": [
        0.40379927230885126,
        0.14427062167301044,
        6.661338147750939e-16
      ],
      "worst_material": [
        0.5694850538796368,
        5.988660995905543
      ],
      "worst_signed": [
        0.40379927230885126,
        -0.10612359466376502,
        -2.220446049250313e-16
      ],
      "least_area_ratio": 0.89318261492541,
      "true_max_principal": 7.0163272505536245,
      "worst_curvature_material_excluding_pole": [
        0.009197662119123746,
        0
      ],
      "exact_chord_pairs_in_cloud": 46915650,
      "sample_Federer_radius": 0.15630921257795335,
      "sample_worst_pair": [
        64,
        0
      ],
      "sample_duplicate_points": false,
      "D_sample_lower": 2.763220142471586,
      "material_half_chord": 0.9351687993354229,
      "material_fraction_if_sample_D": 0.33843441749775066,
      "full_O3_RMS_sample": 0.5700506327985008,
      "maximum_primitive_closure_residue": 7.765314693347625e-11,
      "normalized_flow_diagnostic_min_a2_minus_v2": -0.22596696533887495,
      "independent_X_derivative": {
        "positions_reread_count": 55,
        "radial_step": 0.00004,
        "angular_step": 0.01227184630308513,
        "maxima_EFG": [
          0.27485889487276394,
          0.11530605249523213,
          0.0002977992328039303
        ],
        "derivative_difference": [
          5.036215572472267e-11,
          0.0009294364571027589
        ]
      },
      "data": {
        "name": "whole-wide-position-0.npz",
        "bytes": 1003733,
        "sha256": "827c0b49e886383bf8ecbc9ec4aa71c532a85c3358ce1ec06ab80cf4384b89c2"
      },
      "continuous_full_metric_verified": false,
      "global_reach_verified": false,
      "unlabeled_mark_modification_applied": false
    },
    {
      "radial_rows": 209,
      "angular": 96,
      "primitive_nodes": 768,
      "relative_Gram_operator": 0.4437924800526165,
      "EFG_max": [
        0.4198823289553497,
        0.14766655445765267,
        6.661338147750939e-16
      ],
      "worst_material": [
        0.562252911022494,
        0.2617993877991494
      ],
      "worst_signed": [
        0.41988232873249176,
        0.10301041380749569,
        0
      ],
      "least_area_ratio": 0.8910618976277151,
      "true_max_principal": 7.025800535058877,
      "worst_curvature_material_excluding_pole": [
        0.009660247219452935,
        0
      ],
      "exact_chord_pairs_in_cloud": 17451506,
      "sample_Federer_radius": 0.15731718622658522,
      "sample_worst_pair": [
        48,
        0
      ],
      "sample_duplicate_points": false,
      "D_sample_lower": 2.7632201421645752,
      "material_half_chord": 0.9351687987953639,
      "material_fraction_if_sample_D": 0.3384344173399073,
      "full_O3_RMS_sample": 0.5336292912379819,
      "maximum_primitive_closure_residue": 7.812332349319921e-11,
      "normalized_flow_diagnostic_min_a2_minus_v2": -0.1587967880029555,
      "independent_X_derivative": {
        "positions_reread_count": 55,
        "radial_step": 0.00002,
        "angular_step": 0.008181230868723419,
        "maxima_EFG": [
          0.2748589231518712,
          0.115360505564766,
          0.00007437517181196895
        ],
        "derivative_difference": [
          4.479950251832856e-11,
          0.00020033349028421006
        ]
      },
      "data": {
        "name": "whole-wide-position-1.npz",
        "bytes": 2017496,
        "sha256": "ff9b563f83c57f35adc0c8a44b8660bf2b18d0684f133930fbf2b5a0f4207486"
      },
      "continuous_full_metric_verified": false,
      "global_reach_verified": false,
      "unlabeled_mark_modification_applied": false
    },
    {
      "radial_rows": 273,
      "angular": 128,
      "primitive_nodes": 1024,
      "relative_Gram_operator": 0.4411224875544225,
      "EFG_max": [
        0.4187143737883745,
        0.1489027165078115,
        8.881784197001252e-16
      ],
      "worst_material": [
        0.556627911022494,
        0.2454369260617026
      ],
      "worst_signed": [
        0.4187143735676422,
        0.09942194417356572,
        2.220446049250313e-16
      ],
      "least_area_ratio": 0.8911983756078434,
      "true_max_principal": 7.016327251033819,
      "worst_curvature_material_excluding_pole": [
        0.009197662119123746,
        0
      ],
      "exact_chord_pairs_in_cloud": 26889410,
      "sample_Federer_radius": 0.1680267338081482,
      "sample_worst_pair": [
        64,
        0
      ],
      "sample_duplicate_points": false,
      "D_sample_lower": 2.763220142141188,
      "material_half_chord": 0.935168798777712,
      "material_fraction_if_sample_D": 0.3384344173363836,
      "full_O3_RMS_sample": 0.5067025038521711,
      "maximum_primitive_closure_residue": 7.842637531150359e-11,
      "normalized_flow_diagnostic_min_a2_minus_v2": -0.22939169526170067,
      "independent_X_derivative": {
        "positions_reread_count": 55,
        "radial_step": 0.000013333333333333335,
        "angular_step": 0.006135923151542565,
        "maxima_EFG": [
          0.27485892311041016,
          0.11535966795215932,
          0.000025647416186602712
        ],
        "derivative_difference": [
          7.956297604180034e-11,
          0.00006937715834986631
        ]
      },
      "data": {
        "name": "whole-wide-position-2.npz",
        "bytes": 3463214,
        "sha256": "e4abd6643bb6abdb1947edfdd7ee315c61100f710ae0973202f7cde76a63a2ed"
      },
      "continuous_full_metric_verified": false,
      "global_reach_verified": false,
      "unlabeled_mark_modification_applied": false
    }
  ],
  "true_phase": [
    {
      "source": {
        "name": "whole-wide-position-0.npz",
        "bytes": 1003733,
        "sha256": "827c0b49e886383bf8ecbc9ec4aa71c532a85c3358ce1ec06ab80cf4384b89c2"
      },
      "rows": 155,
      "labels": 64,
      "ordered_evaluations": 634880,
      "quarter_evaluations": 168640,
      "worst_true_quarter": {
        "location": [
          0.5694850538796368,
          5.595961914206819,
          0.2945243112740431,
          0.9817477042468103
        ],
        "relative_operator": 0.5003913546077494,
        "relative_entries": [
          0.4158694550986119,
          0.2056551185587108,
          -2.2204460492503136e-16
        ],
        "initial_EFG": [
          1.023994701906065,
          -0.10094614935749233,
          0.9999999999999998
        ],
        "shifted_EFG": [
          1.4037992722089032,
          0.1061235948006496,
          0.9999999999999996
        ]
      },
      "all_pairs_max": 0.5003913549666028,
      "quarter_phase_max": 0.5003913546077494,
      "actual_full_minus_quarter": 3.588533914467007e-10,
      "largest_station_full_minus_quarter": 1.2509629998547211e-9,
      "positive_ratio_witness_for_any_common_metric": {
        "location": [
          0.5694850538796368,
          5.595961914206819,
          0.2945243112740431,
          0.9817477042468103
        ],
        "ratio": 1.5003913546077494,
        "any_common_metric_lower": 0.20012521387326931
      },
      "maximum_profile_clock_error": 0.4299910222777261,
      "optimal_common_clock": {
        "t": 0.5694850538796368,
        "optimal_error": 0.2001469090845484,
        "lambda_squared": 1.2165752503577347,
        "E_minmax": [
          1.0239947017468696,
          1.4037992723088513
        ],
        "maximum_abs_F": 0.14201789057490732
      },
      "stations_with_common_clock_at_target": 1,
      "exact_stored_symmetry_departure": 1.2490557871269088e-9,
      "independent_generalized_eigenvalue_error": 1.1102230246251565e-16,
      "quarter_endpoint_error": 0.498534551295249,
      "minimum_base_E_minus_F2_over_G": 0.7977751836049931,
      "sampled_D_lower": 2.763220142471586,
      "continuous_phase_or_grid_certified": false,
      "fields": {
        "name": "whole-phase-pairs-0.npz",
        "bytes": 125962,
        "sha256": "d4c812bca563ded5ff245ba482aa96619d2ade08b981b9eb68ebf35119ed27a4"
      }
    },
    {
      "source": {
        "name": "whole-wide-position-1.npz",
        "bytes": 2017496,
        "sha256": "ff9b563f83c57f35adc0c8a44b8660bf2b18d0684f133930fbf2b5a0f4207486"
      },
      "rows": 209,
      "labels": 96,
      "ordered_evaluations": 1926144,
      "quarter_evaluations": 501600,
      "worst_true_quarter": {
        "location": [
          0.562252911022494,
          5.6286868376817125,
          0.2617993877991494,
          0.916297857297023
        ],
        "relative_operator": 0.5109333061307978,
        "relative_entries": [
          0.42160569632132544,
          0.21363625864706481,
          1.1102230246251568e-16
        ],
        "initial_EFG": [
          1.0370188363351447,
          -0.11319597213229199,
          0.9999999999999999
        ],
        "shifted_EFG": [
          1.4198823287324918,
          0.10301041380749569,
          1
        ]
      },
      "all_pairs_max": 0.5109333061320371,
      "quarter_phase_max": 0.5109333061307978,
      "actual_full_minus_quarter": 1.2393419623890622e-12,
      "largest_station_full_minus_quarter": 1.2843255903227657e-9,
      "positive_ratio_witness_for_any_common_metric": {
        "location": [
          0.562252911022494,
          5.6286868376817125,
          0.2617993877991494,
          0.916297857297023
        ],
        "ratio": 1.5109333061307977,
        "any_common_metric_lower": 0.20348342382622508
      },
      "maximum_profile_clock_error": 0.4437924800526165,
      "optimal_common_clock": {
        "t": 0.562252911022494,
        "optimal_error": 0.20356427620265918,
        "lambda_squared": 1.2230415224364803,
        "E_minmax": [
          1.023457976453068,
          1.4198823289553497
        ],
        "maximum_abs_F": 0.14519034891652977
      },
      "stations_with_common_clock_at_target": 1,
      "exact_stored_symmetry_departure": 1.2562715595335038e-9,
      "independent_generalized_eigenvalue_error": 1.1102230246251565e-16,
      "quarter_endpoint_error": 0.4985345513227603,
      "minimum_base_E_minus_F2_over_G": 0.7939913054039047,
      "sampled_D_lower": 2.7632201421645752,
      "continuous_phase_or_grid_certified": false,
      "fields": {
        "name": "whole-phase-pairs-1.npz",
        "bytes": 244114,
        "sha256": "fe8047e45eb7ab168c62f166c1e2e1a7c73b4ea436035b15ab3f866d20fc4398"
      }
    },
    {
      "source": {
        "name": "whole-wide-position-2.npz",
        "bytes": 3463214,
        "sha256": "e4abd6643bb6abdb1947edfdd7ee315c61100f710ae0973202f7cde76a63a2ed"
      },
      "rows": 273,
      "labels": 128,
      "ordered_evaluations": 4472832,
      "quarter_evaluations": 1153152,
      "worst_true_quarter": {
        "location": [
          0.556627911022494,
          5.595961914206819,
          0.2454369260617026,
          0.9326603190344698
        ],
        "relative_operator": 0.5107441575771903,
        "relative_entries": [
          0.42875384500498337,
          0.2046364413397143,
          0
        ],
        "initial_EFG": [
          1.0272404208994625,
          -0.10682765946941908,
          1.0000000000000002
        ],
        "shifted_EFG": [
          1.4187143735676422,
          0.09942194417356572,
          1.0000000000000002
        ]
      },
      "all_pairs_max": 0.5107441576455094,
      "quarter_phase_max": 0.5107441575771903,
      "actual_full_minus_quarter": 6.831912813254348e-11,
      "largest_station_full_minus_quarter": 1.2390137249518318e-9,
      "positive_ratio_witness_for_any_common_metric": {
        "location": [
          0.556627911022494,
          5.595961914206819,
          0.2454369260617026,
          0.9326603190344698
        ],
        "ratio": 1.5107441575771903,
        "any_common_metric_lower": 0.2034234177288882
      },
      "maximum_profile_clock_error": 0.4411224875544226,
      "optimal_common_clock": {
        "t": 0.556627911022494,
        "optimal_error": 0.20346706787815133,
        "lambda_squared": 1.219223900604636,
        "E_minmax": [
          1.0272404207080177,
          1.4187143737883745
        ],
        "maximum_abs_F": 0.1457911719203134
      },
      "stations_with_common_clock_at_target": 1,
      "exact_stored_symmetry_departure": 1.2612348774225162e-9,
      "independent_generalized_eigenvalue_error": 1.6653345369377348e-16,
      "quarter_endpoint_error": 0.4985345513284,
      "minimum_base_E_minus_F2_over_G": 0.7942345446860588,
      "sampled_D_lower": 2.763220142141188,
      "continuous_phase_or_grid_certified": false,
      "fields": {
        "name": "whole-phase-pairs-2.npz",
        "bytes": 406154,
        "sha256": "bb5dc9d3b764bf4864eafc98be97123c418bc4864d1b57339f508a3d22ca02e0"
      }
    }
  ]
}
```
