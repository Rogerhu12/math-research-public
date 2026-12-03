# 原熵外供体与完整二维肩的第一次真实张量优化

固定原解析外皮、全部19,392材料地址和真实入口/出口二jet。047a4e源码在run47047255764/job144050001417重新求解且只求解5,916个新原熵供体柱；旧投影、λ根、供体根、第三导数与所有调和求解均0重复。纯供体把旧峰6.2349488787降为5.8915506078。四次完整二维张量方向并逐候选读全节点两主曲率后，最终峰5.4933934582；仍有6,247节点大于10/D*=4.5568202315。最大点在s=5.00261623976,u=.07833333333，二主曲率[-5.4933934582,-1.4351810568]。因minimax只降峰，超阈数可以上升；此处由2,740升到6,247，未达厚度设计。

每LP用真实物理Rayleigh导数，但三个有限割平面轮次没有穷尽所有方向；每接受步已逐全部材料节点复读真实两特征值。最细径结间及错角尚未新增，有限点通过也不能代全域II或短法弦证书。局部步导数约束不是累计场的导数上界。全局饱和保持已证闭C²/管内单射/直径上界，原19,969外皮地址全部不动；共同g仍未解决。后续优先原解析片是否容许自由内在圆作用的真实不变量证书，避免先精修无法承担共同g的外皮。

summary21926/76cc003e56a6e458726cad5a57278b56294a5c4fb67d4bbb776a5bf2fe654fb3；官方artifact15690797410/23320336，ZIP SHA256 21934aa6dabed6a3f408c5aac44c05a7fc25e39f6ddc6e6117eb0398f0bd6502。外计时60479722182ns包含内59400599174ns，不能相加。全部供体、各步控制和最终4,494,905字节场哈希见回执。


```json
{
  "source_sha256": "9e07954f7a32daf697c9c9d02e410eb834e6308fde8bf16beb30a60864774c23",
  "original_exterior_vertex_projections": 0,
  "old_endpoint_lambda_solves": 0,
  "old_donor_column_solves": 0,
  "old_third_derivative_solves": 0,
  "old_and_new_harmonic_solves": 0,
  "iterations": [
    {
      "lp_0": {
        "status": 0,
        "message": "Optimization terminated successfully. (HiGHS Status 7: Optimal)",
        "rows": 1364,
        "restricted_epigraph": 5.239605461245646,
        "all_supporting_direction_peak": 7.786410948361041,
        "new_violating_cells": 455
      },
      "lp_1": {
        "status": 0,
        "message": "Optimization terminated successfully. (HiGHS Status 7: Optimal)",
        "rows": 1819,
        "restricted_epigraph": 5.241594179886979,
        "all_supporting_direction_peak": 6.676379490265454,
        "new_violating_cells": 285
      },
      "lp_2": {
        "status": 0,
        "message": "Optimization terminated successfully. (HiGHS Status 7: Optimal)",
        "rows": 2104,
        "restricted_epigraph": 5.241780319148213,
        "all_supporting_direction_peak": 7.008887096966435,
        "new_violating_cells": 187
      },
      "working_direction": {
        "name": "pure_spline_direction_01.npz",
        "sha256": "b1b8dc898dbab2a29626a6bdc54a4f9622d9285dc6c4fa665125e0e3a5a4696f",
        "bytes": 12290
      },
      "trials": [
        {
          "scale": 1,
          "peak": 6.997974179451468,
          "count_above": 6390,
          "minimum_area": 0.9870474136270699
        },
        {
          "scale": 0.5,
          "peak": 5.755954211867216,
          "count_above": 4806,
          "minimum_area": 0.9870474136270699
        }
      ],
      "accepted": true,
      "accepted_full_geometry": {
        "peak": 5.755954211867216,
        "count_above": 4806,
        "min_area": 0.9870474136270699,
        "worst": [
          6559,
          3.973138942831215,
          0.0625,
          -5.755954211867216,
          -0.716296318257849
        ],
        "groups": {
          "all": {
            "count": 19392,
            "peak": 5.755954211867216,
            "above": 4806,
            "longitudinally_locked": 0,
            "mixed_locked": 16,
            "transverse_outside_while_interval_exists": 4790,
            "index": 6559,
            "s": 3.973138942831215,
            "u": 0.0625
          },
          "moving_tent": {
            "count": 2304,
            "peak": 5.590802224492405,
            "above": 592,
            "longitudinally_locked": 0,
            "mixed_locked": 0,
            "transverse_outside_while_interval_exists": 592,
            "index": 17202,
            "s": 3.233202135664268,
            "u": 0.06495767549679238
          },
          "outer_log": {
            "count": 3456,
            "peak": 5.570848096684129,
            "above": 486,
            "longitudinally_locked": 0,
            "mixed_locked": 8,
            "transverse_outside_while_interval_exists": 478,
            "index": 16441,
            "s": 2.23589600426534,
            "u": 0.08600000000000001
          },
          "inner_log": {
            "count": 3456,
            "peak": 5.313129698187499,
            "above": 400,
            "longitudinally_locked": 0,
            "mixed_locked": 0,
            "transverse_outside_while_interval_exists": 400,
            "index": 14960,
            "s": 0.2412837414674827,
            "u": 0.020355123843562313
          },
          "old_material_rows": {
            "count": 10176,
            "peak": 5.755954211867216,
            "above": 3328,
            "longitudinally_locked": 0,
            "mixed_locked": 8,
            "transverse_outside_while_interval_exists": 3320,
            "index": 6559,
            "s": 3.973138942831215,
            "u": 0.0625
          }
        }
      }
    },
    {
      "lp_0": {
        "status": 0,
        "message": "Optimization terminated successfully. (HiGHS Status 7: Optimal)",
        "rows": 1418,
        "restricted_epigraph": 5.228911015428012,
        "all_supporting_direction_peak": 8.169266976521818,
        "new_violating_cells": 582
      },
      "lp_1": {
        "status": 0,
        "message": "Optimization terminated successfully. (HiGHS Status 7: Optimal)",
        "rows": 2000,
        "restricted_epigraph": 5.229376399459244,
        "all_supporting_direction_peak": 6.984806777288164,
        "new_violating_cells": 330
      },
      "lp_2": {
        "status": 0,
        "message": "Optimization terminated successfully. (HiGHS Status 7: Optimal)",
        "rows": 2330,
        "restricted_epigraph": 5.229387800189962,
        "all_supporting_direction_peak": 6.454684627218364,
        "new_violating_cells": 202
      },
      "working_direction": {
        "name": "pure_spline_direction_02.npz",
        "sha256": "e149199ed4801d40a5ce62aac69e1f3d463a20664d8d5a0f963870c07b07e40c",
        "bytes": 21344
      },
      "trials": [
        {
          "scale": 1,
          "peak": 6.509863722581408,
          "count_above": 7750,
          "minimum_area": 0.9870474136270699
        },
        {
          "scale": 0.5,
          "peak": 5.717503062548988,
          "count_above": 5609,
          "minimum_area": 0.9870474136270699
        }
      ],
      "accepted": true,
      "accepted_full_geometry": {
        "peak": 5.717503062548988,
        "count_above": 5609,
        "min_area": 0.9870474136270699,
        "worst": [
          8259,
          5.002616239759141,
          0.07833333333333332,
          -5.717503062548988,
          -1.4545487296752893
        ],
        "groups": {
          "all": {
            "count": 19392,
            "peak": 5.717503062548988,
            "above": 5609,
            "longitudinally_locked": 0,
            "mixed_locked": 23,
            "transverse_outside_while_interval_exists": 5586,
            "index": 8259,
            "s": 5.002616239759141,
            "u": 0.07833333333333332
          },
          "moving_tent": {
            "count": 2304,
            "peak": 5.544564838441547,
            "above": 645,
            "longitudinally_locked": 0,
            "mixed_locked": 3,
            "transverse_outside_while_interval_exists": 642,
            "index": 16583,
            "s": 2.3967518319103283,
            "u": 0.04862237932331932
          },
          "outer_log": {
            "count": 3456,
            "peak": 5.5822227633393755,
            "above": 676,
            "longitudinally_locked": 0,
            "mixed_locked": 8,
            "transverse_outside_while_interval_exists": 668,
            "index": 13465,
            "s": 4.423535260237183,
            "u": -0.08600000000000001
          },
          "inner_log": {
            "count": 3456,
            "peak": 5.264515126160588,
            "above": 555,
            "longitudinally_locked": 0,
            "mixed_locked": 0,
            "transverse_outside_while_interval_exists": 555,
            "index": 14936,
            "s": 0.209112575938485,
            "u": 0.020355123843562313
          },
          "old_material_rows": {
            "count": 10176,
            "peak": 5.717503062548988,
            "above": 3733,
            "longitudinally_locked": 0,
            "mixed_locked": 12,
            "transverse_outside_while_interval_exists": 3721,
            "index": 8259,
            "s": 5.002616239759141,
            "u": 0.07833333333333332
          }
        }
      }
    },
    {
      "lp_0": {
        "status": 0,
        "message": "Optimization terminated successfully. (HiGHS Status 7: Optimal)",
        "rows": 1579,
        "restricted_epigraph": 5.216358821894749,
        "all_supporting_direction_peak": 8.471313893729333,
        "new_violating_cells": 609
      },
      "lp_1": {
        "status": 0,
        "message": "Optimization terminated successfully. (HiGHS Status 7: Optimal)",
        "rows": 2188,
        "restricted_epigraph": 5.216761843844821,
        "all_supporting_direction_peak": 7.646067030342486,
        "new_violating_cells": 377
      },
      "lp_2": {
        "status": 0,
        "message": "Optimization terminated successfully. (HiGHS Status 7: Optimal)",
        "rows": 2565,
        "restricted_epigraph": 5.2168229727483535,
        "all_supporting_direction_peak": 7.067556173272359,
        "new_violating_cells": 227
      },
      "working_direction": {
        "name": "pure_spline_direction_03.npz",
        "sha256": "0e72caf4af464d4b3a26364afcd7479632dac054bd5f0c19a6f64882711d57b2",
        "bytes": 23688
      },
      "trials": [
        {
          "scale": 1,
          "peak": 7.064983162223632,
          "count_above": 7734,
          "minimum_area": 0.9870474136270699
        },
        {
          "scale": 0.5,
          "peak": 5.8519329056161515,
          "count_above": 6363,
          "minimum_area": 0.9870474136270699
        },
        {
          "scale": 0.25,
          "peak": 5.59044299972624,
          "count_above": 5988,
          "minimum_area": 0.9870474136270699
        }
      ],
      "accepted": true,
      "accepted_full_geometry": {
        "peak": 5.59044299972624,
        "count_above": 5988,
        "min_area": 0.9870474136270699,
        "worst": [
          8259,
          5.002616239759141,
          0.07833333333333332,
          -5.59044299972624,
          -1.4432711421738489
        ],
        "groups": {
          "all": {
            "count": 19392,
            "peak": 5.59044299972624,
            "above": 5988,
            "longitudinally_locked": 0,
            "mixed_locked": 26,
            "transverse_outside_while_interval_exists": 5962,
            "index": 8259,
            "s": 5.002616239759141,
            "u": 0.07833333333333332
          },
          "moving_tent": {
            "count": 2304,
            "peak": 5.463409305740531,
            "above": 662,
            "longitudinally_locked": 0,
            "mixed_locked": 4,
            "transverse_outside_while_interval_exists": 658,
            "index": 16583,
            "s": 2.3967518319103283,
            "u": 0.04862237932331932
          },
          "outer_log": {
            "count": 3456,
            "peak": 5.491005473362274,
            "above": 739,
            "longitudinally_locked": 0,
            "mixed_locked": 8,
            "transverse_outside_while_interval_exists": 731,
            "index": 13465,
            "s": 4.423535260237183,
            "u": -0.08600000000000001
          },
          "inner_log": {
            "count": 3456,
            "peak": 5.4670496035243215,
            "above": 782,
            "longitudinally_locked": 0,
            "mixed_locked": 0,
            "transverse_outside_while_interval_exists": 782,
            "index": 15608,
            "s": 1.1099052107504204,
            "u": 0.020355123843562313
          },
          "old_material_rows": {
            "count": 10176,
            "peak": 5.59044299972624,
            "above": 3805,
            "longitudinally_locked": 0,
            "mixed_locked": 14,
            "transverse_outside_while_interval_exists": 3791,
            "index": 8259,
            "s": 5.002616239759141,
            "u": 0.07833333333333332
          }
        }
      }
    },
    {
      "lp_0": {
        "status": 0,
        "message": "Optimization terminated successfully. (HiGHS Status 7: Optimal)",
        "rows": 1586,
        "restricted_epigraph": 5.210078180436541,
        "all_supporting_direction_peak": 8.583102572298367,
        "new_violating_cells": 584
      },
      "lp_1": {
        "status": 0,
        "message": "Optimization terminated successfully. (HiGHS Status 7: Optimal)",
        "rows": 2170,
        "restricted_epigraph": 5.210572589593345,
        "all_supporting_direction_peak": 7.0063726322894135,
        "new_violating_cells": 382
      },
      "lp_2": {
        "status": 0,
        "message": "Optimization terminated successfully. (HiGHS Status 7: Optimal)",
        "rows": 2552,
        "restricted_epigraph": 5.210572792337132,
        "all_supporting_direction_peak": 6.317185625947344,
        "new_violating_cells": 234
      },
      "working_direction": {
        "name": "pure_spline_direction_04.npz",
        "sha256": "b476759b6c1729b72589860b7cce902cd9dd0b3e0d664f4153f4bfd678e0e25e",
        "bytes": 24179
      },
      "trials": [
        {
          "scale": 1,
          "peak": 6.3669366094366975,
          "count_above": 7877,
          "minimum_area": 0.9870474136270699
        },
        {
          "scale": 0.5,
          "peak": 5.65199613008841,
          "count_above": 6850,
          "minimum_area": 0.9870474136270699
        },
        {
          "scale": 0.25,
          "peak": 5.493393458181991,
          "count_above": 6247,
          "minimum_area": 0.9870474136270699
        }
      ],
      "accepted": true,
      "accepted_full_geometry": {
        "peak": 5.493393458181991,
        "count_above": 6247,
        "min_area": 0.9870474136270699,
        "worst": [
          8259,
          5.002616239759141,
          0.07833333333333332,
          -5.493393458181991,
          -1.4351810567791827
        ],
        "groups": {
          "all": {
            "count": 19392,
            "peak": 5.493393458181991,
            "above": 6247,
            "longitudinally_locked": 0,
            "mixed_locked": 27,
            "transverse_outside_while_interval_exists": 6220,
            "index": 8259,
            "s": 5.002616239759141,
            "u": 0.07833333333333332
          },
          "moving_tent": {
            "count": 2304,
            "peak": 5.398421169744959,
            "above": 669,
            "longitudinally_locked": 0,
            "mixed_locked": 4,
            "transverse_outside_while_interval_exists": 665,
            "index": 16583,
            "s": 2.3967518319103283,
            "u": 0.04862237932331932
          },
          "outer_log": {
            "count": 3456,
            "peak": 5.420901956883122,
            "above": 770,
            "longitudinally_locked": 0,
            "mixed_locked": 8,
            "transverse_outside_while_interval_exists": 762,
            "index": 13465,
            "s": 4.423535260237183,
            "u": -0.08600000000000001
          },
          "inner_log": {
            "count": 3456,
            "peak": 5.403070666967381,
            "above": 893,
            "longitudinally_locked": 0,
            "mixed_locked": 0,
            "transverse_outside_while_interval_exists": 893,
            "index": 15608,
            "s": 1.1099052107504204,
            "u": 0.020355123843562313
          },
          "old_material_rows": {
            "count": 10176,
            "peak": 5.493393458181991,
            "above": 3915,
            "longitudinally_locked": 0,
            "mixed_locked": 15,
            "transverse_outside_while_interval_exists": 3900,
            "index": 8259,
            "s": 5.002616239759141,
            "u": 0.07833333333333332
          }
        }
      }
    }
  ],
  "science_ns": 59400599174,
  "original_returned_shape": {
    "peak": 6.234948878728131,
    "count_above": 2588,
    "min_area": 0.9870474136270699,
    "worst": [
      11893,
      2.300238335323335,
      -0.10747041861051526,
      -3.0739224756187036,
      6.234948878728131
    ],
    "groups": {
      "all": {
        "count": 19392,
        "peak": 6.234948878728131,
        "above": 2588,
        "longitudinally_locked": 0,
        "mixed_locked": 16,
        "transverse_outside_while_interval_exists": 2572,
        "index": 11893,
        "s": 2.300238335323335,
        "u": -0.10747041861051526
      },
      "moving_tent": {
        "count": 2304,
        "peak": 5.891550607761616,
        "above": 536,
        "longitudinally_locked": 0,
        "mixed_locked": 0,
        "transverse_outside_while_interval_exists": 536,
        "index": 14898,
        "s": 0.14477024488048962,
        "u": 0.06495767781023444
      },
      "outer_log": {
        "count": 3456,
        "peak": 6.234948878728131,
        "above": 388,
        "longitudinally_locked": 0,
        "mixed_locked": 8,
        "transverse_outside_while_interval_exists": 380,
        "index": 11893,
        "s": 2.300238335323335,
        "u": -0.10747041861051526
      },
      "inner_log": {
        "count": 3456,
        "peak": 4.93886192664335,
        "above": 164,
        "longitudinally_locked": 0,
        "mixed_locked": 0,
        "transverse_outside_while_interval_exists": 164,
        "index": 14574,
        "s": 5.903408874571077,
        "u": -0.022791659216600393
      },
      "old_material_rows": {
        "count": 10176,
        "peak": 5.861638088080799,
        "above": 1500,
        "longitudinally_locked": 0,
        "mixed_locked": 8,
        "transverse_outside_while_interval_exists": 1492,
        "index": 252,
        "s": 0.14477024488048962,
        "u": 0.0625
      }
    }
  },
  "pure_entropy_outer_donor": {
    "new_pure_entropy_columns": 5916,
    "maximum_zero_residual": 1.6047889907839332e-12,
    "saved_new_donor": {
      "name": "new_pure_entropy_outer_column_jets.npz",
      "sha256": "8b5f0975f0dcb0c026ac91fdfc9ad4223de56b19b61b65c4a9066a5d6c9290f6",
      "bytes": 242654
    },
    "full_site_rescued_queries": 0
  },
  "new_seed": {
    "peak": 5.891550607761616,
    "count_above": 2740,
    "min_area": 0.9870474136270699,
    "worst": [
      14898,
      0.14477024488048962,
      0.06495767781023444,
      -5.891550607761616,
      -1.8831006062011146
    ],
    "groups": {
      "all": {
        "count": 19392,
        "peak": 5.891550607761616,
        "above": 2740,
        "longitudinally_locked": 0,
        "mixed_locked": 16,
        "transverse_outside_while_interval_exists": 2724,
        "index": 14898,
        "s": 0.14477024488048962,
        "u": 0.06495767781023444
      },
      "moving_tent": {
        "count": 2304,
        "peak": 5.891550607761616,
        "above": 568,
        "longitudinally_locked": 0,
        "mixed_locked": 0,
        "transverse_outside_while_interval_exists": 568,
        "index": 14898,
        "s": 0.14477024488048962,
        "u": 0.06495767781023444
      },
      "outer_log": {
        "count": 3456,
        "peak": 5.472989216354934,
        "above": 376,
        "longitudinally_locked": 0,
        "mixed_locked": 8,
        "transverse_outside_while_interval_exists": 368,
        "index": 12493,
        "s": 3.1045174735482775,
        "u": -0.10747041861051526
      },
      "inner_log": {
        "count": 3456,
        "peak": 4.93886192664335,
        "above": 164,
        "longitudinally_locked": 0,
        "mixed_locked": 0,
        "transverse_outside_while_interval_exists": 164,
        "index": 14574,
        "s": 5.903408874571077,
        "u": -0.022791659216600393
      },
      "old_material_rows": {
        "count": 10176,
        "peak": 5.861638088080799,
        "above": 1632,
        "longitudinally_locked": 0,
        "mixed_locked": 8,
        "transverse_outside_while_interval_exists": 1624,
        "index": 252,
        "s": 0.14477024488048962,
        "u": 0.0625
      }
    }
  },
  "original_exterior_sampled_floor": 4.458716006005071,
  "pure_seed_state": {
    "name": "pure_entropy_outer_seed.npz",
    "sha256": "4997a709e8713a1bfbad145edc10625fbadfbf447d712c7856c006a64845d5f5",
    "bytes": 787694
  },
  "best": {
    "name": "pure_spline_best_04.npz",
    "sha256": "f7d5131ced78b4ee77fdf7d6e50349476d1bdc2dd831d5a96931d55a50f4d689",
    "bytes": 4494905
  },
  "final": {
    "peak": 5.493393458181991,
    "count_above": 6247,
    "min_area": 0.9870474136270699,
    "worst": [
      8259,
      5.002616239759141,
      0.07833333333333332,
      -5.493393458181991,
      -1.4351810567791827
    ],
    "groups": {
      "all": {
        "count": 19392,
        "peak": 5.493393458181991,
        "above": 6247,
        "longitudinally_locked": 0,
        "mixed_locked": 27,
        "transverse_outside_while_interval_exists": 6220,
        "index": 8259,
        "s": 5.002616239759141,
        "u": 0.07833333333333332
      },
      "moving_tent": {
        "count": 2304,
        "peak": 5.398421169744959,
        "above": 669,
        "longitudinally_locked": 0,
        "mixed_locked": 4,
        "transverse_outside_while_interval_exists": 665,
        "index": 16583,
        "s": 2.3967518319103283,
        "u": 0.04862237932331932
      },
      "outer_log": {
        "count": 3456,
        "peak": 5.420901956883122,
        "above": 770,
        "longitudinally_locked": 0,
        "mixed_locked": 8,
        "transverse_outside_while_interval_exists": 762,
        "index": 13465,
        "s": 4.423535260237183,
        "u": -0.08600000000000001
      },
      "inner_log": {
        "count": 3456,
        "peak": 5.403070666967381,
        "above": 893,
        "longitudinally_locked": 0,
        "mixed_locked": 0,
        "transverse_outside_while_interval_exists": 893,
        "index": 15608,
        "s": 1.1099052107504204,
        "u": 0.020355123843562313
      },
      "old_material_rows": {
        "count": 10176,
        "peak": 5.493393458181991,
        "above": 3915,
        "longitudinally_locked": 0,
        "mixed_locked": 15,
        "transverse_outside_while_interval_exists": 3900,
        "index": 8259,
        "s": 5.002616239759141,
        "u": 0.07833333333333332
      }
    }
  },
  "status": "complete finite true-material whole-tensor minimax on the restored exterior",
  "scope": "The globally height-saturated spline is C2, fixed on open end neighborhoods. Full principal spectra here refer to all 19392 stored material nodes; the original 19969 exterior samples stay unchanged. Continuum curvature, all normal chords, and a common metric remain separate."
}
```
