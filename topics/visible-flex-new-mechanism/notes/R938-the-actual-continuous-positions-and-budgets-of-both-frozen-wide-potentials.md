# 两个真实宽腰冻结势的完整位置与连续后验回执

run47046435046/job144047248614，源码c53d/a99e/30a1，以同一个已冻结C¹ F重新积分真实H,J与物理径向位置，0原PDE；每一冻结定义用两组空间/径向读精。第一父到T，第二父仅到已归档t=.326517005228893，未补不存在的末圈。细读完整可用段真实Gram分别2.1917192409182107e−5、1.652772684225566e−5，均超过1e−6；不能借原角向原函数约1e−10的数据。首父真实曲率峰由粗读4.40612到细读4.64012，亦尚未空间收敛。

完整连续Arb证明使用同一F和非截断真腰。细盒返回Gram上界.16064769336720597与.163909729581552；它们是充分上界而不是不可行下界。只得到首原生时间段[0,.004598831059561873]的连续界1.107671058954057e−7与1.1095113047428107e−7。两父全部可用域不能称合格，后续追加锥无法抹去此前误差。下一新候选在同g上利用原保存的H,J及强Qt恢复物理矩，另冻结新F；它不是同一旧F的数值加密。

summary451410/b9bb57275da9779ba28a174740fd6dc6a09548ca9fe32430021da8997e9a2187，官方artifact15690995820/19198246/ZIP611ece393c3507d4ef84a1cc237311800c0b980a8eb1104e6c854a1756380df2。外38021168541ns包含内37046054432ns。真实六jets、定义和完整回执全部存；以下为官日志的逐读精及连续界。


```json
[
  {
    "prefix": "2026-12-03T05:58:25.1992254Z SIGNED_PHYSICAL_MAP 0 0 ",
    "data": {
      "worst_true_Gram_t": 0.33111583628845487,
      "worst_sampled_relative_operator": 0.000021916964221269097,
      "actual_principal_max": 4.406115759158922,
      "curvature_peak_t": 0.33111583628845487,
      "largest_nodal_unsigned_budget": 0.000040003276774225144,
      "maximum_independent_Xu_check": 0.0000011225401163916074,
      "maximum_independent_Xuu_check": 0.0002207891728838887,
      "terminal": {
        "relative_entries": [
          2.3280266603364907e-11,
          2.034950660462972e-9,
          0.000021916964221269097
        ],
        "relative_operator": 0.000021916964221269097,
        "worst_Gram_label": 240,
        "worst_Gram_angle": 1.5707963267948963,
        "worst_signed_entries": [
          1.3498091533392653e-11,
          -3.1671285641429146e-26,
          0.000021916964221269097
        ],
        "relative_area_min": 0.9999937277247307,
        "two_reflected_shoulders_diameter_lower": 2.8645040448180117,
        "single_upper_ring_antipodal_chord_max": 2.782166837022416,
        "rank_failures": 0,
        "Xt_minus_transported": 0,
        "actual_principal_max": 4.406115759158922,
        "principal_label": 241,
        "principal_angle": 1.5773413114898753,
        "worst_principal_signed_Gauss": -0.0664533449777325,
        "true_normal_minus_transported": 9.154880924306788e-7,
        "t": 0.33111583628845487,
        "signed_scalar_Gauss_density": 0.7843939837907105,
        "signed_wu_max": 268.60797326216266,
        "actual_Delta_over_p": 0.00001095842206706638,
        "sampled_absolute_double_integral_over_p": 0.00002000143835834437,
        "transported_frame_orthogonality": 3.197975217972271e-11,
        "independent_Xu_minus_signed_Xu": 0.0000011225401163916074,
        "independent_Xuu_minus_signed_Xuu": 0.0002207891728838887,
        "sampled_Gram_budget": 0.000040003276774225144
      }
    }
  },
  {
    "prefix": "2026-12-03T05:58:34.5222121Z SIGNED_PHYSICAL_MAP 0 1 ",
    "data": {
      "worst_true_Gram_t": 0.33111583628845487,
      "worst_sampled_relative_operator": 0.000021917192409182107,
      "actual_principal_max": 4.640119345152527,
      "curvature_peak_t": 0.33111583628845487,
      "largest_nodal_unsigned_budget": 0.00003990442125606404,
      "maximum_independent_Xu_check": 4.065344283589473e-9,
      "maximum_independent_Xuu_check": 0.0000012285245037487994,
      "terminal": {
        "relative_entries": [
          7.713829575095588e-13,
          2.3192916368277384e-9,
          0.000021917192409182107
        ],
        "relative_operator": 0.000021917192409182107,
        "worst_Gram_label": 480,
        "worst_Gram_angle": 1.5707963267948963,
        "worst_signed_entries": [
          4.221067939624845e-13,
          -1.5753296559633722e-27,
          0.000021917192409182107
        ],
        "relative_area_min": 0.9999917088842084,
        "two_reflected_shoulders_diameter_lower": 2.864504044977798,
        "single_upper_ring_antipodal_chord_max": 2.7821668371869377,
        "rank_failures": 0,
        "Xt_minus_transported": 0,
        "actual_principal_max": 4.640119345152527,
        "principal_label": 483,
        "principal_angle": 1.5806138038373647,
        "worst_principal_signed_Gauss": 0.4666450063229485,
        "true_normal_minus_transported": 0.0000010279004400333734,
        "t": 0.33111583628845487,
        "signed_scalar_Gauss_density": 0.8563563599803725,
        "signed_wu_max": 268.6079730783811,
        "actual_Delta_over_p": 0.000010958536159871841,
        "sampled_absolute_double_integral_over_p": 0.00001995201158664884,
        "transported_frame_orthogonality": 1.0011991236069662e-12,
        "independent_Xu_minus_signed_Xu": 4.065344283589473e-9,
        "independent_Xuu_minus_signed_Xuu": 0.0000012285245037487994,
        "sampled_Gram_budget": 0.00003990442125606404
      }
    }
  },
  {
    "prefix": "2026-12-03T05:58:34.8968977Z DIRECTED_POTENTIAL_BUDGET 0 ",
    "data": {
      "budget": {
        "numerator": "3130510964284569916744777213726076701445953",
        "power_of_ten": -43,
        "display_upper": 0.313051096428457
      },
      "alltime": false,
      "greatest_certified_prefix": {
        "index": 1,
        "t": 0.004598831059561873,
        "operator_upper": {
          "numerator": "2484586403343331792099746192171875653821392",
          "power_of_ten": -49,
          "display_upper": 2.4845864033433325e-7
        },
        "prefix_pass": true
      },
      "settings": {
        "angles_per_quarter": 64,
        "parts_per_cell": 6,
        "density_panels": 2048,
        "bits": 120
      }
    }
  },
  {
    "prefix": "2026-12-03T05:58:36.2396031Z DIRECTED_POTENTIAL_BUDGET 0 ",
    "data": {
      "budget": {
        "numerator": "1606476933672059287021606829409086628352506",
        "power_of_ten": -43,
        "display_upper": 0.16064769336720597
      },
      "alltime": false,
      "greatest_certified_prefix": {
        "index": 1,
        "t": 0.004598831059561873,
        "operator_upper": {
          "numerator": "1107671058954056832069681136878893536374937",
          "power_of_ten": -49,
          "display_upper": 1.107671058954057e-7
        },
        "prefix_pass": true
      },
      "settings": {
        "angles_per_quarter": 128,
        "parts_per_cell": 12,
        "density_panels": 8192,
        "bits": 160
      }
    }
  },
  {
    "prefix": "2026-12-03T05:58:41.6901075Z SIGNED_PHYSICAL_MAP 1 0 ",
    "data": {
      "worst_true_Gram_t": 0.326517005228893,
      "worst_sampled_relative_operator": 0.000015910570148434258,
      "actual_principal_max": 3.262441235402152,
      "curvature_peak_t": 0.252935708275903,
      "largest_nodal_unsigned_budget": 0.000029528389782306308,
      "maximum_independent_Xu_check": 6.772982844027363e-8,
      "maximum_independent_Xuu_check": 0.000052886549713575876,
      "terminal": {
        "relative_entries": [
          1.4895862321395725e-11,
          5.069575630688413e-9,
          0.000015910568533117342
        ],
        "relative_operator": 0.000015910570148434258,
        "worst_Gram_label": 1740,
        "worst_Gram_angle": 5.6941366846315,
        "worst_signed_entries": [
          9.928280420012925e-12,
          5.069575630688413e-9,
          0.000015910568533117342
        ],
        "relative_area_min": 0.9999947739029835,
        "two_reflected_shoulders_diameter_lower": 2.8618467456593293,
        "single_upper_ring_antipodal_chord_max": 2.781667821533293,
        "rank_failures": 0,
        "Xt_minus_transported": 0,
        "actual_principal_max": 3.1415726429809583,
        "principal_label": 898,
        "principal_angle": 2.9386981280454525,
        "worst_principal_signed_Gauss": -0.06643942088206217,
        "true_normal_minus_transported": 0.0000012664318767977353,
        "t": 0.326517005228893,
        "signed_scalar_Gauss_density": 0.07458932110421923,
        "signed_wu_max": 52.8762852186847,
        "actual_Delta_over_p": 0.000008055428860699325,
        "sampled_absolute_double_integral_over_p": 0.000014764085902036892,
        "transported_frame_orthogonality": 1.644639979758722e-11,
        "independent_Xu_minus_signed_Xu": 6.772982844027363e-8,
        "independent_Xuu_minus_signed_Xuu": 0.000052886549713575876,
        "sampled_Gram_budget": 0.000029528389782306308
      }
    }
  },
  {
    "prefix": "2026-12-03T05:58:56.7448677Z SIGNED_PHYSICAL_MAP 1 1 ",
    "data": {
      "worst_true_Gram_t": 0.326517005228893,
      "worst_sampled_relative_operator": 0.00001652772684225566,
      "actual_principal_max": 3.2624413272304555,
      "curvature_peak_t": 0.24833687721634115,
      "largest_nodal_unsigned_budget": 0.00002988204100384957,
      "maximum_independent_Xu_check": 1.3134807215544554e-9,
      "maximum_independent_Xuu_check": 0.0000014281591091560624,
      "terminal": {
        "relative_entries": [
          4.902744876744691e-13,
          5.3293088489832115e-9,
          0.000016527725123838266
        ],
        "relative_operator": 0.00001652772684225566,
        "worst_Gram_label": 1559,
        "worst_Gram_angle": 2.550907784867962,
        "worst_signed_entries": [
          2.986499936241671e-13,
          5.3293088489832115e-9,
          0.000016527725123838266
        ],
        "relative_area_min": 0.9999946268539559,
        "two_reflected_shoulders_diameter_lower": 2.8618467458192507,
        "single_upper_ring_antipodal_chord_max": 2.7816678216978272,
        "rank_failures": 0,
        "Xt_minus_transported": 0,
        "actual_principal_max": 3.1436499000394775,
        "principal_label": 1797,
        "principal_angle": 2.940334374219197,
        "worst_principal_signed_Gauss": -0.07459646107614692,
        "true_normal_minus_transported": 0.0000013194949962792571,
        "t": 0.326517005228893,
        "signed_scalar_Gauss_density": 0.07458932099717953,
        "signed_wu_max": 52.87628515082095,
        "actual_Delta_over_p": 0.000008368510618846942,
        "sampled_absolute_double_integral_over_p": 0.000014940908886545608,
        "transported_frame_orthogonality": 5.400124791776761e-13,
        "independent_Xu_minus_signed_Xu": 1.3134807215544554e-9,
        "independent_Xuu_minus_signed_Xuu": 0.0000014281591091560624,
        "sampled_Gram_budget": 0.00002988204100384957
      }
    }
  },
  {
    "prefix": "2026-12-03T05:58:57.1954973Z DIRECTED_POTENTIAL_BUDGET 1 ",
    "data": {
      "budget": {
        "numerator": "3117894804369348338383092642070223664691348",
        "power_of_ten": -43,
        "display_upper": 0.3117894804369349
      },
      "alltime": false,
      "greatest_certified_prefix": {
        "index": 1,
        "t": 0.004598831059561873,
        "operator_upper": {
          "numerator": "2486836756002280744791596265927265578457739",
          "power_of_ten": -49,
          "display_upper": 2.486836756002281e-7
        },
        "prefix_pass": true
      },
      "settings": {
        "angles_per_quarter": 64,
        "parts_per_cell": 6,
        "density_panels": 2048,
        "bits": 120
      }
    }
  },
  {
    "prefix": "2026-12-03T05:58:58.6887168Z DIRECTED_POTENTIAL_BUDGET 1 ",
    "data": {
      "budget": {
        "numerator": "1639097295815519865113962312301107802520948",
        "power_of_ten": -43,
        "display_upper": 0.163909729581552
      },
      "alltime": false,
      "greatest_certified_prefix": {
        "index": 1,
        "t": 0.004598831059561873,
        "operator_upper": {
          "numerator": "1109511304742810525657661075188845352136679",
          "power_of_ten": -49,
          "display_upper": 1.1095113047428107e-7
        },
        "prefix_pass": true
      },
      "settings": {
        "angles_per_quarter": 128,
        "parts_per_cell": 12,
        "density_panels": 8192,
        "bits": 160
      }
    }
  },
  {
    "prefix": "2026-12-03T05:58:58.7089789Z ACTUAL_NUMERIC_RECEIPT ",
    "data": {
      "entry_wall_ns_including_import": 38021168541,
      "source_sha256": "5e16a8f42bf8d81e432dc5f04f216223b47044a1f78c4cc2413b30fa30b49663",
      "commit": "66b0e16cc77e6378fadf409fae3368ae01238a5e",
      "run": "47046435046",
      "contained_inner_ns": 37046054432,
      "status": "returned signed six-jet readings and full material bounds on both genuine available strips",
      "error": null,
      "summary_bytes": 451410,
      "summary_sha256": "b9bb57275da9779ba28a174740fd6dc6a09548ca9fe32430021da8997e9a2187"
    }
  }
]
```
