# 三种物理时间矩重建的真实返回：细单Z场进入采样门，连续证明仍开

run47049343096/job144057004715完成全部两父×三定义×两读精的位置重建，旧PDE及原cubic解均0重复。每一新定义固定旧F,Q原端点、同一p与原腰，新增径向泡恢复强Qt、单物理形矩Z或可辨双矩H/J。下表是每一定义的细读结果；cut固定t=.30131541102249393，完整可用域分别为T与原细最后圈.326517005228893。

| 新定义 | 粗父到cut最大Gram | 细父到cut最大Gram | 粗父完整可用域 | 细父完整可用域 |
|---|---:|---:|---:|---:|
| strong_Qt | 2.02797215429e−6 | 3.27411160012e−6 | 2.16024906792e−5 | 3.60955372619e−6 |
| physical_shape_moment | 1.69380210958e−6 | 5.24430382385e−8 | 2.17604156723e−5 | 2.93416841935e−7 |
| resolved_two_moments | 1.69405140672e−6 | 5.33052657548e−8 | 2.17685342931e−5 | 2.93534937468e−7 |

这些是原生时间圈上的真实物理位置读数，包含各圈完整工作角网；尚非整个时间×连续角域的证明。单Z细定义921728字节/6fd6b36e98672f8184b14464a9ddf545f121216c1fd7fdaf6c6e5171dd5311c3保留为有希望的同g候选。同一个新定义两读精的六jet差是求值收敛检查；从旧cubic改为新泡仍是换定义，不冒作旧同图加密。

粗父单Z连续Arb两级整界.39555047814/.20607398224，首短原生段可证；细父第一次连续包围产生非有限量，JSON禁止NaN在保存处中止。最后原子summary仍有效并含全部新物理位置、两父所有新定义以及粗父两级Arb；不得把这次输出阶段失败当成所有科学都没跑，也不得重跑12次已完成位置读。后续只恢复这些工件，改小残的整体有向包围及非有限结果显式报告。

官方summary1293856/0b943b3682921cac24658dd1810b6f57d6359ac7b143c8eb484c0bd2e0a94a60；artifact15692780558/47668266/ZIPacb2dd44dfd757965dd5aa0315f1ff10ca2c7b41138318714f349fb322a7127a。外120934415441ns包含最后已存内118872396656ns；后者停在失败save前，外计时还含未写回的证明与输出。所有记录来自官方job日志：

```json
[
  {
    "prefix": "2026-12-03T06:21:29.9885105Z ACTUAL_ORIGINAL_CUT 0 ",
    "data": {
      "index": 68,
      "t": 0.30131541102249393,
      "terminal": {
        "relative_entries": [
          3.3240077357277187e-13,
          1.2793005040222818e-8,
          0.000011359776282637846
        ],
        "relative_operator": 0.000011359790689679205,
        "worst_Gram_label": 775,
        "worst_Gram_angle": 2.53618156930426,
        "worst_signed_entries": [
          2.5357493882438575e-13,
          -1.2793005040222818e-8,
          -0.000011359776282637846
        ],
        "relative_area_min": 0.9999943200958548,
        "two_reflected_shoulders_diameter_lower": 2.8478191346685495,
        "single_upper_ring_antipodal_chord_max": 2.7789860420513515,
        "rank_failures": 0,
        "Xt_minus_transported": 0,
        "actual_principal_max": 3.141201552765067,
        "principal_label": 58,
        "principal_angle": 0.18980455615438335,
        "worst_principal_signed_Gauss": -0.4024764063626773,
        "true_normal_minus_transported": 8.078466270834501e-7,
        "t": 0.30131541102249393,
        "signed_scalar_Gauss_density": 0.00014044452656697404,
        "signed_wu_max": 0.038672878589170345,
        "actual_Delta_over_p": 0.000005737080150067193,
        "sampled_absolute_double_integral_over_p": 0.000011947029644256343,
        "transported_frame_orthogonality": 3.3240077357277187e-13,
        "independent_Xu_minus_signed_Xu": 3.5647663242171695e-9,
        "independent_Xuu_minus_signed_Xuu": 0.000001078702039044748,
        "sampled_Gram_budget": 0.000023894202020030006
      },
      "maximum_sampled_Gram": 0.000011359790689679205,
      "maximum_sampled_actual_curvature": 3.2627477545824717,
      "maximum_signed_potential_density": 0.0011716736693181962,
      "maximum_independent_Xu_error": 3.5647663242171695e-9,
      "maximum_independent_Xuu_error": 0.000001078702039044748
    }
  },
  {
    "prefix": "2026-12-03T06:21:33.4730371Z NEW_FIXED_TIME_PHYSICAL 0 strong_Qt 0 ",
    "data": {
      "cut_t": 0.30131541102249393,
      "measured_cut_max": 0.0000020277299093640294,
      "actual_cut_Gram": 0.0000020277299093640294,
      "all_true_Gram": 0.00002160296791342553,
      "actual_curvature": 4.404368261100597,
      "true_cut_curvature": 3.1411973329959504,
      "original_six": [
        1.6340704386757755e-7,
        1.5849035968505448e-7,
        0.000032682007118462825,
        0.00006762576340266007,
        0.000025641148169858186,
        0.009330688530190204
      ],
      "maximum_independent_Xu": 0.0000010615043688766294,
      "same_map": null
    }
  },
  {
    "prefix": "2026-12-03T06:21:42.7858401Z NEW_FIXED_TIME_PHYSICAL 0 strong_Qt 1 ",
    "data": {
      "cut_t": 0.30131541102249393,
      "measured_cut_max": 0.00000202797215428784,
      "actual_cut_Gram": 0.00000202797215428784,
      "all_true_Gram": 0.000021602490679173414,
      "actual_curvature": 4.638908712376795,
      "true_cut_curvature": 3.141197333824228,
      "original_six": [
        1.6100370429809807e-7,
        1.5850920479368195e-7,
        0.00003266389946107786,
        0.00006761357879440565,
        0.000025686580662903635,
        0.009329009982231637
      ],
      "maximum_independent_Xu": 4.1036800414164606e-9,
      "same_map": [
        4.641320453310082e-9,
        1.8784290713765834e-8,
        1.8140579696996296e-8,
        3.2257465874012245e-8,
        4.543249304544972e-8,
        0.0000016785757453425392
      ]
    }
  },
  {
    "prefix": "2026-12-03T06:21:46.2579602Z NEW_FIXED_TIME_PHYSICAL 0 physical_shape_moment 0 ",
    "data": {
      "cut_t": 0.30131541102249393,
      "measured_cut_max": 0.00000169384436183503,
      "actual_cut_Gram": 0.00000169384436183503,
      "all_true_Gram": 0.000021760834236328463,
      "actual_curvature": 4.404636094526843,
      "true_cut_curvature": 3.1411964722703054,
      "original_six": [
        1.4632693826951892e-7,
        1.722533031779182e-7,
        0.00002941781449913091,
        0.000055793931942921515,
        0.000026955507558462655,
        0.00850047353699703
      ],
      "maximum_independent_Xu": 0.0000010642340939841202,
      "same_map": null
    }
  },
  {
    "prefix": "2026-12-03T06:21:55.5565695Z NEW_FIXED_TIME_PHYSICAL 0 physical_shape_moment 1 ",
    "data": {
      "cut_t": 0.30131541102249393,
      "measured_cut_max": 0.0000016938021095838544,
      "actual_cut_Gram": 0.0000016938021095838544,
      "all_true_Gram": 0.000021760415672256173,
      "actual_curvature": 4.639156643028842,
      "true_cut_curvature": 3.141196472752779,
      "original_six": [
        1.4398388710564347e-7,
        1.7227725203246435e-7,
        0.000029398400622742353,
        0.00005577701418646063,
        0.000027002083884952732,
        0.008498462801569627
      ],
      "maximum_independent_Xu": 4.132247423178945e-9,
      "same_map": [
        4.641187094282174e-9,
        1.8775905077804243e-8,
        1.9444542355920775e-8,
        3.2204684068701924e-8,
        4.657632649007759e-8,
        0.000002010752124937166
      ]
    }
  },
  {
    "prefix": "2026-12-03T06:21:59.0197741Z NEW_FIXED_TIME_PHYSICAL 0 resolved_two_moments 0 ",
    "data": {
      "cut_t": 0.30131541102249393,
      "measured_cut_max": 0.0000016944712761087849,
      "actual_cut_Gram": 0.0000016944712761087849,
      "all_true_Gram": 0.00002176928829467073,
      "actual_curvature": 4.404636109403995,
      "true_cut_curvature": 3.1411964715512877,
      "original_six": [
        1.4621656994030106e-7,
        1.7219035966509322e-7,
        0.000029417784422271753,
        0.00005579394970790907,
        0.000026998237140640757,
        0.008500472667627039
      ],
      "maximum_independent_Xu": 0.000001064231096603733,
      "same_map": null
    }
  },
  {
    "prefix": "2026-12-03T06:22:08.2754367Z NEW_FIXED_TIME_PHYSICAL 0 resolved_two_moments 1 ",
    "data": {
      "cut_t": 0.30131541102249393,
      "measured_cut_max": 0.0000016940514067185314,
      "actual_cut_Gram": 0.0000016940514067185314,
      "all_true_Gram": 0.00002176853429314285,
      "actual_curvature": 4.6391566623435185,
      "true_cut_curvature": 3.141196472617648,
      "original_six": [
        1.4396043654073775e-7,
        1.722727541732177e-7,
        0.00002939839707452644,
        0.00005577699207443678,
        0.000027049864305767057,
        0.008498462331396733
      ],
      "maximum_independent_Xu": 4.161835217479679e-9,
      "same_map": [
        4.640937751886808e-9,
        5.059980179417144e-8,
        1.9416183137052183e-8,
        9.182998019714505e-8,
        5.1627165126300056e-8,
        0.0000020103511641174434
      ]
    }
  },
  {
    "prefix": "2026-12-03T06:22:16.8295699Z ACTUAL_ORIGINAL_CUT 1 ",
    "data": {
      "index": 68,
      "t": 0.30131541102249393,
      "terminal": {
        "relative_entries": [
          3.341771304121721e-13,
          1.804146303998833e-8,
          0.000014875937696112729
        ],
        "relative_operator": 0.000014875959576677353,
        "worst_Gram_label": 1559,
        "worst_Gram_angle": 2.550907784867962,
        "worst_signed_entries": [
          2.844391389089651e-13,
          1.804146303998833e-8,
          0.000014875937696112729
        ],
        "relative_area_min": 0.9999951743677357,
        "two_reflected_shoulders_diameter_lower": 2.8478191375755286,
        "single_upper_ring_antipodal_chord_max": 2.778986045065329,
        "rank_failures": 0,
        "Xt_minus_transported": 0,
        "actual_principal_max": 3.141031862492155,
        "principal_label": 3721,
        "principal_angle": 6.088472012503969,
        "worst_principal_signed_Gauss": -0.4024127715985028,
        "true_normal_minus_transported": 0.0000010784085700588248,
        "t": 0.30131541102249393,
        "signed_scalar_Gauss_density": 0.00011087643669344116,
        "signed_wu_max": 0.0356696414915163,
        "actual_Delta_over_p": 0.000007515734715963904,
        "sampled_absolute_double_integral_over_p": 0.000013482607094291734,
        "transported_frame_orthogonality": 3.3439917501709715e-13,
        "independent_Xu_minus_signed_Xu": 1.1764912669689609e-9,
        "independent_Xuu_minus_signed_Xuu": 0.0000012782533205274446,
        "sampled_Gram_budget": 0.00002696539596927753
      },
      "maximum_sampled_Gram": 0.000014875959576677353,
      "maximum_sampled_actual_curvature": 3.2624413272304555,
      "maximum_signed_potential_density": 0.001478194697587809,
      "maximum_independent_Xu_error": 1.1764912669689609e-9,
      "maximum_independent_Xuu_error": 0.0000012782533205274446
    }
  },
  {
    "prefix": "2026-12-03T06:22:22.2075473Z NEW_FIXED_TIME_PHYSICAL 1 strong_Qt 0 ",
    "data": {
      "cut_t": 0.30131541102249393,
      "measured_cut_max": 0.0000032293449707219364,
      "actual_cut_Gram": 0.0000032293449707219364,
      "all_true_Gram": 0.000003573426670961473,
      "actual_curvature": 3.2624412353976533,
      "true_cut_curvature": 3.1410300855855064,
      "original_six": [
        7.769157130905327e-8,
        1.7735591203417584e-7,
        0.000020663757180942307,
        0.00003172559284359215,
        0.00002902958633546236,
        0.004436849334707859
      ],
      "maximum_independent_Xu": 6.759897530433769e-8,
      "same_map": null
    }
  },
  {
    "prefix": "2026-12-03T06:22:37.2097458Z NEW_FIXED_TIME_PHYSICAL 1 strong_Qt 1 ",
    "data": {
      "cut_t": 0.30131541102249393,
      "measured_cut_max": 0.0000032741116001174177,
      "actual_cut_Gram": 0.0000032741116001174177,
      "all_true_Gram": 0.0000036095537261914872,
      "actual_curvature": 3.2624413272303183,
      "true_cut_curvature": 3.1410311088371268,
      "original_six": [
        7.589108904364073e-8,
        1.7736738214437826e-7,
        0.00002066002614879705,
        0.000031719865316872497,
        0.000029025276122401573,
        0.004436050418577462
      ],
      "maximum_independent_Xu": 3.252401649885927e-9,
      "same_map": [
        4.641320183853225e-9,
        5.481637452834225e-9,
        1.4383419538601459e-8,
        1.9186297001700898e-8,
        2.0384806288900315e-8,
        7.994748730601591e-7
      ]
    }
  },
  {
    "prefix": "2026-12-03T06:22:42.5595452Z NEW_FIXED_TIME_PHYSICAL 1 physical_shape_moment 0 ",
    "data": {
      "cut_t": 0.30131541102249393,
      "measured_cut_max": 5.2313196310018e-8,
      "actual_cut_Gram": 5.2313196310018e-8,
      "all_true_Gram": 2.9353523700624417e-7,
      "actual_curvature": 3.262441235397555,
      "true_cut_curvature": 3.141030134208765,
      "original_six": [
        8.07507810800889e-8,
        2.0401531592384062e-7,
        0.00001979009400832528,
        0.00003037218134764504,
        0.00003628453866072123,
        0.004885760918382452
      ],
      "maximum_independent_Xu": 6.749518006221793e-8,
      "same_map": null
    }
  },
  {
    "prefix": "2026-12-03T06:22:57.4987777Z NEW_FIXED_TIME_PHYSICAL 1 physical_shape_moment 1 ",
    "data": {
      "cut_t": 0.30131541102249393,
      "measured_cut_max": 5.244303823846288e-8,
      "actual_cut_Gram": 5.244303823846288e-8,
      "all_true_Gram": 2.9341684193477933e-7,
      "actual_curvature": 3.2624413272303108,
      "true_cut_curvature": 3.1410307327817515,
      "original_six": [
        7.893924640161985e-8,
        2.0403670586975056e-7,
        0.000019786013759679905,
        0.00003036591255388912,
        0.0000362831227311719,
        0.004885141721167325
      ],
      "maximum_independent_Xu": 3.3974410070918695e-9,
      "same_map": [
        4.64118676943192e-9,
        5.480020091265998e-9,
        1.4336287123626287e-8,
        1.91807471495847e-8,
        2.1747825865584154e-8,
        7.680676410838978e-7
      ]
    }
  },
  {
    "prefix": "2026-12-03T06:23:02.8609931Z NEW_FIXED_TIME_PHYSICAL 1 resolved_two_moments 0 ",
    "data": {
      "cut_t": 0.30131541102249393,
      "measured_cut_max": 5.273810226779882e-8,
      "actual_cut_Gram": 5.273810226779882e-8,
      "all_true_Gram": 2.941149719328574e-7,
      "actual_curvature": 3.262441235397551,
      "true_cut_curvature": 3.1410301332924684,
      "original_six": [
        8.072351401629548e-8,
        2.0392238972597285e-7,
        0.0000197898951458518,
        0.0000303721689490595,
        0.00003628825069812951,
        0.004885791713676274
      ],
      "maximum_independent_Xu": 6.924934181574364e-8,
      "same_map": null
    }
  },
  {
    "prefix": "2026-12-03T06:23:17.8423321Z NEW_FIXED_TIME_PHYSICAL 1 resolved_two_moments 1 ",
    "data": {
      "cut_t": 0.30131541102249393,
      "measured_cut_max": 5.330526575477296e-8,
      "actual_cut_Gram": 5.330526575477296e-8,
      "all_true_Gram": 2.9353493746809383e-7,
      "actual_curvature": 3.262441327230312,
      "true_cut_curvature": 3.1410307325914557,
      "original_six": [
        7.89211576570158e-8,
        2.0401362369174695e-7,
        0.000019785804722759848,
        0.00003036589974132749,
        0.00003628759478469883,
        0.004885172492403512
      ],
      "maximum_independent_Xu": 2.334070476040277e-9,
      "same_map": [
        4.640937581921144e-9,
        8.993744820617049e-9,
        1.4327056767309723e-8,
        2.1093940786967493e-8,
        2.2247545935754827e-8,
        7.675594076962184e-7
      ]
    }
  },
  {
    "prefix": "2026-12-03T06:23:18.7391834Z TRUE_MOMENT_GLOBAL_ENCLOSURE 0 physical_shape_moment ",
    "data": {
      "settings": {
        "angles_per_quarter": 64,
        "parts_per_cell": 6,
        "density_panels": 2048,
        "bits": 120
      },
      "signed": {
        "numerator": "3955504781408152658605128018037950011604433",
        "power_of_ten": -43,
        "display_upper": 0.39555047814081534
      },
      "absolute_d": {
        "numerator": "1813341940961563759879055668647933585243173",
        "power_of_ten": -43,
        "display_upper": 0.1813341940961564
      },
      "last_certified": {
        "index": 1,
        "t": 0.004598831059561873,
        "operator_upper": {
          "numerator": "2511092335399629228584426979577320124869759",
          "power_of_ten": -49,
          "display_upper": 2.5110923353996296e-7
        },
        "prefix_pass": true
      },
      "cut": {
        "index": 68,
        "t": 0.30131541102249393,
        "operator_upper": {
          "numerator": "3041275101086306996232487728386757836610488",
          "power_of_ten": -43,
          "display_upper": 0.30412751010863076
        },
        "prefix_pass": false
      }
    }
  },
  {
    "prefix": "2026-12-03T06:23:22.0893585Z TRUE_MOMENT_GLOBAL_ENCLOSURE 0 physical_shape_moment ",
    "data": {
      "settings": {
        "angles_per_quarter": 128,
        "parts_per_cell": 12,
        "density_panels": 8192,
        "bits": 160
      },
      "signed": {
        "numerator": "2060739822361390215253075273410590851128840",
        "power_of_ten": -43,
        "display_upper": 0.20607398223613904
      },
      "absolute_d": {
        "numerator": "982139965581111739964655507820290246591621",
        "power_of_ten": -43,
        "display_upper": 0.0982139965581112
      },
      "last_certified": {
        "index": 1,
        "t": 0.004598831059561873,
        "operator_upper": {
          "numerator": "1119519000385118978443067660095582086209110",
          "power_of_ten": -49,
          "display_upper": 1.119519000385119e-7
        },
        "prefix_pass": true
      },
      "cut": {
        "index": 68,
        "t": 0.30131541102249393,
        "operator_upper": {
          "numerator": "1596082181508649810084856742553132927445000",
          "power_of_ten": -43,
          "display_upper": 0.159608218150865
        },
        "prefix_pass": false
      }
    }
  },
  {
    "prefix": "2026-12-03T06:23:23.1716617Z ACTUAL_NUMERIC_RECEIPT ",
    "data": {
      "entry_wall_ns_including_import": 120934415441,
      "source_sha256": "729a5d4535ce8ab82b19a80eda3e7f5d97c449c9e966874b017593e9e3c8d303",
      "commit": "488535bb59da5bc797e6361f8a22d659d711081b",
      "run": "47049343096",
      "contained_inner_ns": 118872396656,
      "status": "entered",
      "error": null,
      "summary_bytes": 1293856,
      "summary_sha256": "0b943b3682921cac24658dd1810b6f57d6359ac7b143c8eb484c0bd2e0a94a60"
    }
  }
]
```
