# The actual two cap peaks and the rejected first physical Hermite step

**状态：启发式／数值证据。首新实体步被全局几何门拒，原8bf曲面保持不变；课题未完成。**

Run [47064954150](https://github.com/Rogerhu12/math-research-public/actions/runs/47064954150), job `144109454549`, trigger `3af7722aff8b42bfef96a3a39c435248642afb28`, successfully read the three existing complete cap evaluations and the preserved 75-circle physical prefix. It did not repeat the old PDE, moment positions, or old fits. It computed one new local Hermite tangent problem and finite nonlinear checks of that new direction.

## Physical causes of the two actual peaks

At the low axis `t=.344517005228893`, `u=3pi/2`, the normalized true first form is `[.9745906990178708,-1.896899446677648e-11,1.0019537965290772]` and its second form is `[-4.094794963693141,-3.1889627983163286e-12,-4.479916541553566]`. The radial and circumferential normal curvatures are respectively `-4.201553501197589` and `-4.471180764095799`. Both directions exceed the planned `10/3` curvature bound. This is not merely a cross-term or incorrect normalization of one reported principal curvature.

At the finest high-axis metric peak `t=.47609402310296245`, `u=pi`, the actual first form is `[1.7013040211962789,1.677247648938633e-10,.9491037882197337]`. Its radial curvature is `-.2245733724500811`, and circumferential curvature `-2.7941309011081126`. The remote metric error and the near-rim curvature failure therefore require distinct physical shape changes on the same surface.

## The whole saved prefix passes the finite normal-tube signs

For the protected single-moment position, all available labels on all 75 original latitudes give positive minima for the four normal-tube polynomials over the entire signed offset interval `[-.30,.30]`:

| Polynomial | Smallest sampled material value after analytic minimization in normal offset |
|---|---:|
| A | 0.022189957181192432 |
| B | 0.14638726894682325 |
| C | 0.032258064512128204 |
| D | 0.022615579979916096 |

The normal-offset variable was minimized exactly as a quadratic or affine polynomial at each sampled material point. Angular and radial material gaps are not enclosed. Therefore these readings are a candidate for the [whole normal-tube theorem](../results/R938-a-pointwise-Cartesian-two-jet-test-for-the-global-normal-tube-of-the-wide-carrier.md), not yet a continuous radius-.30 certificate. The new cap itself has negative values for all four sufficient gates.

## Why the new finite step was rejected

The physical tangent problem has `9280` inequality rows and `60` controls, `59` effective columns; `57` controls are nonzero in the proposed correction. The linearized common-category violation budget can be reduced by `.3961770697515539`. Two independent central finite differences agree with the analytic physical derivatives to below `3e-10` in the reported relative max norm. The problem imposes a category-wide maximum budget: an individual previously feasible row is guaranteed to retain a zero budget only when its whole category has zero budget. The phase metric is tested in the nonlinear gate; it was not a separate linear objective.

| Fraction of proposed shape | Common metric error | Entire ordered phase error | Sampled curvature–diameter product / 10 | Accepted |
|---|---:|---:|---:|---|
| 1 | 0.7775370480520267 | 0.9916129918337973 | 94.7546701418572 | false |
| 0.5 | 0.18970218166448571 | 0.42956921682442994 | 47.0062991532552 | false |
| 0.25 | 0.21262275443588918 | 0.48561425649080825 | 23.240904300509047 | false |
| 0.125 | 0.22419432527176997 | 0.5168609172438361 | 11.592280117202142 | false |
| 0.0625 | 0.2300072545760763 | 0.5329788685159725 | 5.850118757738362 | false |
| 0.03125 | 0.2329204170143946 | 0.5411638652501268 | 3.0023792014223623 | false |
| 0 | 0.23583801032635354 | 0.5494338109676898 | 1.3166232683689683 | true |

Every nonzero fraction fails the simultaneous physical gates. In particular the half-step lowers the common metric error to `.18970218166448571` and the phase error to `.42956921682442994`, but raises the sampled curvature product to `47.0062991532552`. Even `1/32` gives `3.0023792014223623`, above the baseline `1.3166232683689683`. The accepted fraction is exactly zero. The initial peak-selected Loewner rows and coarse coverage missed constraints activated elsewhere by the short-support second derivatives. This is a failure of that finite correction, not a proof that all cap corrections or this full candidate are impossible.

Continue from the saved tangent plan by separating every newly violated spatial direction of both semidefinite curvature inequalities and controlling the real second derivatives. If the short support itself is incompatible, change the physical support shapes. Do not repeat the same 60-column initial solve and call it a new result.

## Actual reproduction metadata

Source `scripts/r938_separate_the_two_real_axis_peaks_and_take_one_clamped_physical_Hermite_step.py`, SHA-256 `f63065af73cc1f341e05bdb16afe5cb26c873ea83e86a06da3d018fcd726187d`; config `computations/run-one-physical-Hermite-minimax-step-on-the-frozen-wide-cap-20261203.json`, SHA-256 `b1bb1ad818524160a41a3f77fbe02027c40e13254cc4c63e26e277c31ea03009`.
Summary `44659` bytes / `efce21582014b1e44a32368eb1cb40786c8c0247455db146fec2ac686721f295`.
Artifact `15697853210`, `5439444` bytes, ZIP SHA-256 `10f41c1b7a5c2011d363fec97eda821e0cad91b93ee20bfc0a03bf8134a0ade1`.
Saved tangent plan `actual-physical-tangent-plan.npz`, `1018788` bytes / `9c30967a612c4d78d7c27b3a61dfa07e0f91565ee6922e250d724d7ed15e2407`.
The zero increment is `frozen-local-Hermite-physical-increment.npz`, `3100` bytes / `7259ac94edd04d0ab5daf7669480b4d048cf26a23ac0b4f686bc2987a26fde32`.
Actual external subprocess time `6900249020 ns` contains internal `6235879700 ns`; do not add them.

## Returned small receipt

```json
{
  "outer_actual_subprocess_ns": 6900249020,
  "run": "47064954150",
  "commit": "3af7722aff8b42bfef96a3a39c435248642afb28",
  "source_sha256": "f63065af73cc1f341e05bdb16afe5cb26c873ea83e86a06da3d018fcd726187d",
  "config_sha256": "b1bb1ad818524160a41a3f77fbe02027c40e13254cc4c63e26e277c31ea03009",
  "returncode": 0,
  "status": "completed the frozen cap curvature decomposition and one new local minimax step",
  "error": null,
  "summary_bytes": 44659,
  "summary_sha256": "efce21582014b1e44a32368eb1cb40786c8c0247455db146fec2ac686721f295",
  "contained_ns": 6235879700,
  "old_PDE": 0,
  "old_fits": 0,
  "old_eval": 0,
  "baseline": [
    {
      "metric": 0.2295338820332664,
      "actual_k": 4.471180764095806,
      "D_sample": 2.944688076450931,
      "curvature_product": 1.3166232683689683,
      "radius_ratio": 0.08679868771576217,
      "radius": 0.25559506076819277,
      "pair": [
        828,
        876
      ],
      "duplicate": false,
      "metric_witness": {
        "index": [
          12,
          24
        ],
        "t": 0.48651700522889296,
        "u": 3.1415926535897927,
        "g": [
          1.686121522367299,
          1.5212813601633775e-10,
          0.9447337038060316
        ],
        "II": [
          1.066112119523982,
          -1.2026176806550182e-9,
          -2.6633881056487705
        ],
        "common_residual": [
          0.2295338820332664,
          1.3042786089955366e-10,
          -0.04768760839811004
        ],
        "curvatures": [
          -2.819194546483127,
          0.632286644456783
        ],
        "g_unit_material_directions": [
          [
            1.3678715814151972e-10,
            1.0288339700511577
          ],
          [
            -0.7701149672577389,
            3.0675031686385946e-10
          ]
        ],
        "signed_radial_curvature": 0.632286644456783,
        "signed_longitudinal_curvature": -2.819194546483127,
        "true_normal": [
          -0.9538284066687919,
          7.964767019745911e-12,
          0.30035207778817513
        ],
        "XYZ": [
          -1.361328206563332,
          -2.4730067412503816e-11,
          0.513240175378309
        ]
      },
      "curvature_witness": {
        "index": [
          3,
          36
        ],
        "t": 0.344517005228893,
        "u": 4.71238898038469,
        "g": [
          0.9745906990178708,
          -1.896899446677648e-11,
          1.0019537965290772
        ],
        "II": [
          -4.094794963693141,
          -3.1889627983163286e-12,
          -4.479916541553566
        ],
        "common_residual": [
          -0.025190997898599576,
          -1.8971154597006496e-11,
          0.0019575751841871547
        ],
        "curvatures": [
          -4.471180764095799,
          -4.20155350119759
        ],
        "g_unit_material_directions": [
          [
            3.3456954787051024e-10,
            0.999024530904059
          ],
          [
            -1.0129520059411519,
            3.107922071070155e-10
          ]
        ],
        "signed_radial_curvature": -4.201553501197589,
        "signed_longitudinal_curvature": -4.471180764095799,
        "true_normal": [
          3.8660854096403457e-13,
          -0.7000745256733074,
          -0.7140697854574816
        ],
        "XYZ": [
          1.2715174531110548e-11,
          -0.599708277743905,
          0.30226772364510057
        ]
      },
      "all_ordered_phase": 0.5333500146060445,
      "phase_index": [
        11,
        44,
        25
      ],
      "necessary_common_lower": 0.21053151421280586,
      "continuous_global_reach": false,
      "polynomial_gates": [
        {
          "minimum": -0.1288631435701385,
          "index": [
            3,
            36
          ],
          "negative_or_zero": 108
        },
        {
          "minimum": -0.13217342096946177,
          "index": [
            55,
            12
          ],
          "negative_or_zero": 1022
        },
        {
          "minimum": -0.2292261009873583,
          "index": [
            3,
            36
          ],
          "negative_or_zero": 1090
        },
        {
          "minimum": -0.4648533182323199,
          "index": [
            11,
            12
          ],
          "negative_or_zero": 608
        }
      ]
    },
    {
      "metric": 0.23583801032635354,
      "actual_k": 4.471180764095806,
      "D_sample": 2.944688076450931,
      "curvature_product": 1.3166232683689683,
      "radius_ratio": 0.08628696931977652,
      "radius": 0.25408820970903323,
      "pair": [
        895,
        943
      ],
      "duplicate": false,
      "metric_witness": {
        "index": [
          15,
          48
        ],
        "t": 0.47075198675031704,
        "u": 3.141592653589793,
        "g": [
          1.6839086385963191,
          1.7098580759431057e-10,
          0.9519378665335803
        ],
        "II": [
          -1.0285064721625383,
          -8.552297954152841e-10,
          -2.6552690401667243
        ],
        "common_residual": [
          0.23583801032635354,
          1.4730393767394126e-10,
          -0.03733725734467941
        ],
        "curvatures": [
          -2.7893302005473464,
          -0.610785198548471
        ],
        "g_unit_material_directions": [
          [
            1.0569148445677595e-10,
            1.0249335244411315
          ],
          [
            -0.7706208187517756,
            2.7898863072511586e-10
          ]
        ],
        "signed_radial_curvature": -0.610785198548471,
        "signed_longitudinal_curvature": -2.7893302005473464,
        "true_normal": [
          -0.9539337331329871,
          2.5136513592191558e-11,
          0.3000173874810641
        ],
        "XYZ": [
          -1.3675352752726502,
          -2.1969384099756582e-11,
          0.4936608516139212
        ]
      },
      "curvature_witness": {
        "index": [
          4,
          72
        ],
        "t": 0.344517005228893,
        "u": 4.71238898038469,
        "g": [
          0.9745906990178708,
          -1.896899446677648e-11,
          1.0019537965290772
        ],
        "II": [
          -4.094794963693141,
          -3.1889627983163286e-12,
          -4.479916541553566
        ],
        "common_residual": [
          -0.025190997898599576,
          -1.8971154597006496e-11,
          0.0019575751841871547
        ],
        "curvatures": [
          -4.471180764095799,
          -4.20155350119759
        ],
        "g_unit_material_directions": [
          [
            3.3456954787051024e-10,
            0.999024530904059
          ],
          [
            -1.0129520059411519,
            3.107922071070155e-10
          ]
        ],
        "signed_radial_curvature": -4.201553501197589,
        "signed_longitudinal_curvature": -4.471180764095799,
        "true_normal": [
          3.8660854096403457e-13,
          -0.7000745256733074,
          -0.7140697854574816
        ],
        "XYZ": [
          1.2715174531110548e-11,
          -0.599708277743905,
          0.30226772364510057
        ]
      },
      "all_ordered_phase": 0.5494338109676898,
      "phase_index": [
        15,
        88,
        51
      ],
      "necessary_common_lower": 0.2155120908038562,
      "continuous_global_reach": false,
      "polynomial_gates": [
        {
          "minimum": -0.1288631435701385,
          "index": [
            4,
            72
          ],
          "negative_or_zero": 196
        },
        {
          "minimum": -0.13249674752207083,
          "index": [
            85,
            24
          ],
          "negative_or_zero": 3420
        },
        {
          "minimum": -0.2292261009873583,
          "index": [
            4,
            72
          ],
          "negative_or_zero": 3556
        },
        {
          "minimum": -0.43361745084021286,
          "index": [
            14,
            24
          ],
          "negative_or_zero": 1696
        }
      ]
    },
    {
      "metric": 0.23756646170161866,
      "actual_k": 4.471180764095806,
      "D_sample": 2.944688076450931,
      "curvature_product": 1.3166232683689683,
      "radius_ratio": 0.08690986879449415,
      "radius": 0.2559224543650618,
      "pair": [
        828,
        780
      ],
      "duplicate": false,
      "metric_witness": {
        "index": [
          20,
          96
        ],
        "t": 0.47609402310296245,
        "u": 3.1415926535897927,
        "g": [
          1.7013040211962789,
          1.677247648938633e-10,
          0.9491037882197337
        ],
        "II": [
          -0.38206758160293264,
          -9.971299561075073e-10,
          -2.6519202230235277
        ],
        "common_residual": [
          0.23756646170161866,
          1.437908507427817e-10,
          -0.041051626532801255
        ],
        "curvatures": [
          -2.794130901108112,
          -0.2245733724500811
        ],
        "g_unit_material_directions": [
          [
            1.2408964560452182e-10,
            1.0264626389125129
          ],
          [
            -0.766670999557192,
            3.0162366612160235e-10
          ]
        ],
        "signed_radial_curvature": -0.2245733724500811,
        "signed_longitudinal_curvature": -2.7941309011081126,
        "true_normal": [
          -0.9530556527831244,
          1.962300034133723e-11,
          0.3027951827525212
        ],
        "XYZ": [
          -1.3654381677160632,
          -2.294829618756093e-11,
          0.5002898651533045
        ]
      },
      "curvature_witness": {
        "index": [
          4,
          144
        ],
        "t": 0.344517005228893,
        "u": 4.71238898038469,
        "g": [
          0.9745906990178708,
          -1.896899446677648e-11,
          1.0019537965290772
        ],
        "II": [
          -4.094794963693141,
          -3.1889627983163286e-12,
          -4.479916541553566
        ],
        "common_residual": [
          -0.025190997898599576,
          -1.8971154597006496e-11,
          0.0019575751841871547
        ],
        "curvatures": [
          -4.471180764095799,
          -4.20155350119759
        ],
        "g_unit_material_directions": [
          [
            3.3456954787051024e-10,
            0.999024530904059
          ],
          [
            -1.0129520059411519,
            3.107922071070155e-10
          ]
        ],
        "signed_radial_curvature": -4.201553501197589,
        "signed_longitudinal_curvature": -4.471180764095799,
        "true_normal": [
          3.8660854096403457e-13,
          -0.7000745256733074,
          -0.7140697854574816
        ],
        "XYZ": [
          1.2715174531110548e-11,
          -0.599708277743905,
          0.30226772364510057
        ]
      },
      "all_ordered_phase": 0.5485911125314957,
      "phase_index": [
        20,
        176,
        101
      ],
      "necessary_common_lower": 0.21525269778822403,
      "continuous_global_reach": false,
      "polynomial_gates": [
        {
          "minimum": -0.1288631435701385,
          "index": [
            4,
            144
          ],
          "negative_or_zero": 480
        },
        {
          "minimum": -0.1323221309993216,
          "index": [
            121,
            48
          ],
          "negative_or_zero": 10196
        },
        {
          "minimum": -0.2292261009873583,
          "index": [
            4,
            144
          ],
          "negative_or_zero": 10500
        },
        {
          "minimum": -0.4536846064157558,
          "index": [
            19,
            48
          ],
          "negative_or_zero": 4768
        }
      ]
    }
  ],
  "protected": {
    "sampled_Gram": 2.9341684171273473e-7,
    "actual_k": 3.2624412354143457,
    "rectangular_normal_gates_at_point_three": [
      {
        "minimum": 0.022189957181192432,
        "index": [
          0,
          523
        ],
        "negative_or_zero": 0
      },
      {
        "minimum": 0.14638726894682325,
        "index": [
          0,
          720
        ],
        "negative_or_zero": 0
      },
      {
        "minimum": 0.032258064512128204,
        "index": [
          0,
          520
        ],
        "negative_or_zero": 0
      },
      {
        "minimum": 0.022615579979916096,
        "index": [
          52,
          700
        ],
        "negative_or_zero": 0
      }
    ]
  },
  "jac": [
    {
      "N": 8.156129244207833e-11,
      "M": 1.7545208515212796e-10,
      "h": 9.783892022114829e-11,
      "g": 2.050865935410151e-10
    },
    {
      "N": 7.92389799608717e-11,
      "M": 1.9152074587705514e-10,
      "h": 2.949740011078894e-10,
      "g": 2.338348221650466e-10
    }
  ],
  "LP": {
    "optimal_fraction": 0.3961770697515539,
    "category_baseline": {
      "chord": 0.15799866538089335,
      "radius": 0,
      "metric": 0.23583801032635354,
      "curvature": 1.1400705531233082
    },
    "rows": 9280,
    "columns": 60,
    "dual_total_by_category": {
      "metric": 3.7584328159986966,
      "curvature": 0.08808497109744258,
      "chord": 0.08351716754612858,
      "radius": 0
    },
    "closest_sample_pair": [
      552,
      520
    ],
    "original_sample_chord_radius": 0.25906765609382015,
    "normalized_peak_linear_excess": 1.276713734732482e-10,
    "nonzero_controls": 57,
    "effective_columns": 59,
    "min_L1_stage": true
  },
  "plan": {
    "name": "actual-physical-tangent-plan.npz",
    "bytes": 1018788,
    "sha256": "9c30967a612c4d78d7c27b3a61dfa07e0f91565ee6922e250d724d7ed15e2407"
  },
  "fraction": 0,
  "new_state": {
    "name": "frozen-local-Hermite-physical-increment.npz",
    "bytes": 3100,
    "sha256": "7259ac94edd04d0ab5daf7669480b4d048cf26a23ac0b4f686bc2987a26fde32"
  },
  "finite_line": [
    [
      1,
      false,
      0.7775370480520267,
      0.9916129918337973,
      94.7546701418572,
      0.017032942994148786
    ],
    [
      0.5,
      false,
      0.18970218166448571,
      0.42956921682442994,
      47.0062991532552,
      0.03017013253860981
    ],
    [
      0.25,
      false,
      0.21262275443588918,
      0.48561425649080825,
      23.240904300509047,
      0.050002383695650514
    ],
    [
      0.125,
      false,
      0.22419432527176997,
      0.5168609172438361,
      11.592280117202142,
      0.0686489784587787
    ],
    [
      0.0625,
      false,
      0.2300072545760763,
      0.5329788685159725,
      5.850118757738362,
      0.08429156448432229
    ],
    [
      0.03125,
      false,
      0.2329204170143946,
      0.5411638652501268,
      3.0023792014223623,
      0.0904110136425661
    ],
    [
      0,
      true,
      0.23583801032635354,
      0.5494338109676898,
      1.3166232683689683,
      0.08797796213650581
    ]
  ],
  "held": [
    {
      "metric": 0.2295338820332664,
      "actual_k": 4.471180764095806,
      "D_sample": 2.944688076450931,
      "curvature_product": 1.3166232683689683,
      "radius_ratio": 0.08679868771576217,
      "radius": 0.25559506076819277,
      "pair": [
        828,
        876
      ],
      "duplicate": false,
      "metric_witness": {
        "index": [
          12,
          24
        ],
        "t": 0.48651700522889296,
        "u": 3.1415926535897927,
        "g": [
          1.686121522367299,
          1.5212813601633775e-10,
          0.9447337038060316
        ],
        "II": [
          1.066112119523982,
          -1.2026176806550182e-9,
          -2.6633881056487705
        ],
        "common_residual": [
          0.2295338820332664,
          1.3042786089955366e-10,
          -0.04768760839811004
        ],
        "curvatures": [
          -2.819194546483127,
          0.632286644456783
        ],
        "g_unit_material_directions": [
          [
            1.3678715814151972e-10,
            1.0288339700511577
          ],
          [
            -0.7701149672577389,
            3.0675031686385946e-10
          ]
        ],
        "signed_radial_curvature": 0.632286644456783,
        "signed_longitudinal_curvature": -2.819194546483127,
        "true_normal": [
          -0.9538284066687919,
          7.964767019745911e-12,
          0.30035207778817513
        ],
        "XYZ": [
          -1.361328206563332,
          -2.4730067412503816e-11,
          0.513240175378309
        ]
      },
      "curvature_witness": {
        "index": [
          3,
          36
        ],
        "t": 0.344517005228893,
        "u": 4.71238898038469,
        "g": [
          0.9745906990178708,
          -1.896899446677648e-11,
          1.0019537965290772
        ],
        "II": [
          -4.094794963693141,
          -3.1889627983163286e-12,
          -4.479916541553566
        ],
        "common_residual": [
          -0.025190997898599576,
          -1.8971154597006496e-11,
          0.0019575751841871547
        ],
        "curvatures": [
          -4.471180764095799,
          -4.20155350119759
        ],
        "g_unit_material_directions": [
          [
            3.3456954787051024e-10,
            0.999024530904059
          ],
          [
            -1.0129520059411519,
            3.107922071070155e-10
          ]
        ],
        "signed_radial_curvature": -4.201553501197589,
        "signed_longitudinal_curvature": -4.471180764095799,
        "true_normal": [
          3.8660854096403457e-13,
          -0.7000745256733074,
          -0.7140697854574816
        ],
        "XYZ": [
          1.2715174531110548e-11,
          -0.599708277743905,
          0.30226772364510057
        ]
      },
      "all_ordered_phase": 0.5333500146060445,
      "phase_index": [
        11,
        44,
        25
      ],
      "necessary_common_lower": 0.21053151421280586,
      "continuous_global_reach": false,
      "polynomial_gates": [
        {
          "minimum": -0.1288631435701385,
          "index": [
            3,
            36
          ],
          "negative_or_zero": 108
        },
        {
          "minimum": -0.13217342096946177,
          "index": [
            55,
            12
          ],
          "negative_or_zero": 1022
        },
        {
          "minimum": -0.2292261009873583,
          "index": [
            3,
            36
          ],
          "negative_or_zero": 1090
        },
        {
          "minimum": -0.4648533182323199,
          "index": [
            11,
            12
          ],
          "negative_or_zero": 608
        }
      ],
      "relative_to_same_frozen_layout": true,
      "phase_nonincreasing": true,
      "data": {
        "name": "held-local-cap-0.npz",
        "bytes": 347436,
        "sha256": "24ba022aeda9434d8c0c06db137cb2fe6af2335d4d2abadb60c6d24c748204ec"
      }
    },
    {
      "metric": 0.23583801032635354,
      "actual_k": 4.471180764095806,
      "D_sample": 2.944688076450931,
      "curvature_product": 1.3166232683689683,
      "radius_ratio": 0.08628696931977652,
      "radius": 0.25408820970903323,
      "pair": [
        895,
        943
      ],
      "duplicate": false,
      "metric_witness": {
        "index": [
          15,
          48
        ],
        "t": 0.47075198675031704,
        "u": 3.141592653589793,
        "g": [
          1.6839086385963191,
          1.7098580759431057e-10,
          0.9519378665335803
        ],
        "II": [
          -1.0285064721625383,
          -8.552297954152841e-10,
          -2.6552690401667243
        ],
        "common_residual": [
          0.23583801032635354,
          1.4730393767394126e-10,
          -0.03733725734467941
        ],
        "curvatures": [
          -2.7893302005473464,
          -0.610785198548471
        ],
        "g_unit_material_directions": [
          [
            1.0569148445677595e-10,
            1.0249335244411315
          ],
          [
            -0.7706208187517756,
            2.7898863072511586e-10
          ]
        ],
        "signed_radial_curvature": -0.610785198548471,
        "signed_longitudinal_curvature": -2.7893302005473464,
        "true_normal": [
          -0.9539337331329871,
          2.5136513592191558e-11,
          0.3000173874810641
        ],
        "XYZ": [
          -1.3675352752726502,
          -2.1969384099756582e-11,
          0.4936608516139212
        ]
      },
      "curvature_witness": {
        "index": [
          4,
          72
        ],
        "t": 0.344517005228893,
        "u": 4.71238898038469,
        "g": [
          0.9745906990178708,
          -1.896899446677648e-11,
          1.0019537965290772
        ],
        "II": [
          -4.094794963693141,
          -3.1889627983163286e-12,
          -4.479916541553566
        ],
        "common_residual": [
          -0.025190997898599576,
          -1.8971154597006496e-11,
          0.0019575751841871547
        ],
        "curvatures": [
          -4.471180764095799,
          -4.20155350119759
        ],
        "g_unit_material_directions": [
          [
            3.3456954787051024e-10,
            0.999024530904059
          ],
          [
            -1.0129520059411519,
            3.107922071070155e-10
          ]
        ],
        "signed_radial_curvature": -4.201553501197589,
        "signed_longitudinal_curvature": -4.471180764095799,
        "true_normal": [
          3.8660854096403457e-13,
          -0.7000745256733074,
          -0.7140697854574816
        ],
        "XYZ": [
          1.2715174531110548e-11,
          -0.599708277743905,
          0.30226772364510057
        ]
      },
      "all_ordered_phase": 0.5494338109676898,
      "phase_index": [
        15,
        88,
        51
      ],
      "necessary_common_lower": 0.2155120908038562,
      "continuous_global_reach": false,
      "polynomial_gates": [
        {
          "minimum": -0.1288631435701385,
          "index": [
            4,
            72
          ],
          "negative_or_zero": 196
        },
        {
          "minimum": -0.13249674752207083,
          "index": [
            85,
            24
          ],
          "negative_or_zero": 3420
        },
        {
          "minimum": -0.2292261009873583,
          "index": [
            4,
            72
          ],
          "negative_or_zero": 3556
        },
        {
          "minimum": -0.43361745084021286,
          "index": [
            14,
            24
          ],
          "negative_or_zero": 1696
        }
      ],
      "relative_to_same_frozen_layout": true,
      "phase_nonincreasing": true,
      "data": {
        "name": "held-local-cap-1.npz",
        "bytes": 1063197,
        "sha256": "1420712be5933702f65ee7328675a45959df7b1135775a1dbb53d3c131f349d4"
      }
    },
    {
      "metric": 0.23756646170161866,
      "actual_k": 4.471180764095806,
      "D_sample": 2.944688076450931,
      "curvature_product": 1.3166232683689683,
      "radius_ratio": 0.08690986879449415,
      "radius": 0.2559224543650618,
      "pair": [
        828,
        780
      ],
      "duplicate": false,
      "metric_witness": {
        "index": [
          20,
          96
        ],
        "t": 0.47609402310296245,
        "u": 3.1415926535897927,
        "g": [
          1.7013040211962789,
          1.677247648938633e-10,
          0.9491037882197337
        ],
        "II": [
          -0.38206758160293264,
          -9.971299561075073e-10,
          -2.6519202230235277
        ],
        "common_residual": [
          0.23756646170161866,
          1.437908507427817e-10,
          -0.041051626532801255
        ],
        "curvatures": [
          -2.794130901108112,
          -0.2245733724500811
        ],
        "g_unit_material_directions": [
          [
            1.2408964560452182e-10,
            1.0264626389125129
          ],
          [
            -0.766670999557192,
            3.0162366612160235e-10
          ]
        ],
        "signed_radial_curvature": -0.2245733724500811,
        "signed_longitudinal_curvature": -2.7941309011081126,
        "true_normal": [
          -0.9530556527831244,
          1.962300034133723e-11,
          0.3027951827525212
        ],
        "XYZ": [
          -1.3654381677160632,
          -2.294829618756093e-11,
          0.5002898651533045
        ]
      },
      "curvature_witness": {
        "index": [
          4,
          144
        ],
        "t": 0.344517005228893,
        "u": 4.71238898038469,
        "g": [
          0.9745906990178708,
          -1.896899446677648e-11,
          1.0019537965290772
        ],
        "II": [
          -4.094794963693141,
          -3.1889627983163286e-12,
          -4.479916541553566
        ],
        "common_residual": [
          -0.025190997898599576,
          -1.8971154597006496e-11,
          0.0019575751841871547
        ],
        "curvatures": [
          -4.471180764095799,
          -4.20155350119759
        ],
        "g_unit_material_directions": [
          [
            3.3456954787051024e-10,
            0.999024530904059
          ],
          [
            -1.0129520059411519,
            3.107922071070155e-10
          ]
        ],
        "signed_radial_curvature": -4.201553501197589,
        "signed_longitudinal_curvature": -4.471180764095799,
        "true_normal": [
          3.8660854096403457e-13,
          -0.7000745256733074,
          -0.7140697854574816
        ],
        "XYZ": [
          1.2715174531110548e-11,
          -0.599708277743905,
          0.30226772364510057
        ]
      },
      "all_ordered_phase": 0.5485911125314957,
      "phase_index": [
        20,
        176,
        101
      ],
      "necessary_common_lower": 0.21525269778822403,
      "continuous_global_reach": false,
      "polynomial_gates": [
        {
          "minimum": -0.1288631435701385,
          "index": [
            4,
            144
          ],
          "negative_or_zero": 480
        },
        {
          "minimum": -0.1323221309993216,
          "index": [
            121,
            48
          ],
          "negative_or_zero": 10196
        },
        {
          "minimum": -0.2292261009873583,
          "index": [
            4,
            144
          ],
          "negative_or_zero": 10500
        },
        {
          "minimum": -0.4536846064157558,
          "index": [
            19,
            48
          ],
          "negative_or_zero": 4768
        }
      ],
      "relative_to_same_frozen_layout": true,
      "phase_nonincreasing": true,
      "data": {
        "name": "held-local-cap-2.npz",
        "bytes": 3033792,
        "sha256": "ff1eaddb5b7f2048ab6687e1a62a6c12557ce8be2027d2244a816c178fcff1c3"
      }
    }
  ]
}
```
