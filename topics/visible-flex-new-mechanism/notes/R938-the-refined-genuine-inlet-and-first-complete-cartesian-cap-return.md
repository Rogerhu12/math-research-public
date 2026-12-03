# 新2048真实入口通过，首次完整XYZ帽仍远非等距

run47048922707/job144055576097只新增2048/192，旧512/1024两场0重复，首次进入整帽拟合。新入口三相对Gram为[3.10862446895e−15,1.86551653306e−13,1.33313360351e−11]，1024→2048同材料X,T,T_t差[3.20886155542e−7,7.77093948276e−9,4.08785933668e−9]；原门全部通过。完整源b59a60，继承c8b83的同p负口和完整极正则Cartesian参数化，首次两级拟合都保真实入口。

固定同一最终控制向量后两组完整空间读取的Gram算子峰均为.7147237583522404，三项约[.71472,.30337,.19038]，不是1e−6解。新候选已含约1.99负转向、规则极和完整闭位置；参考和终态的有限材料半弦差.7183250573给强静态两端比较，但没有同g路径。原参考直径有向上界2.35300058397；保守κ上5.32712与reach下.1877187只表示这个证书不足，**不能单独推出实际厚度失败**。终态最细真实采样κ6.00321，亦需以完整族自身D检查。

若用9ce原oval闭面自身作初态，自身D至少两真实长轴半径，而原腰的最大曲率已有4.14量级，不能借较小旋转参考的D来声称单载体内在相移达厚度。若沿参考到oval走，必须真正构造全区间C²同g嵌入路径。该计算尚未做到任一项。

summary14458/5aa73a41cf5127d1017c25dcbf27ef0e7cba637637a84f404aa6b063c2baf90d；官方artifact15690963883/4870210，ZIP830849a34d29c8c78abefaed98a88b6e61b637bb7d82465995f65ec15d7921d3。外9129691607ns包含内8432387167ns。固定两读只检同一近似图，不冒充固定g求解误差下降。下一只读取此存态定位真实误差方向和可改空间自由度，不机械重复拟合。


```json
{
  "actual_entry_imports_and_output_ns": 9129691607,
  "source_commit": "9ccedb89ef362ca1166c7496a77d33549220b518",
  "source_sha256": "630b8594041c470128a4ceb09f06704fa9079849de3558d5fbf60b5a1c5b8cc9",
  "config_sha256": "f1873b9c8afb3a6ef3e000800757ddfa29dea86ab1cddaa21e531910e93aa1d6",
  "run": "47048922707",
  "returncode": 0,
  "timing_scope": "science subprocess and I/O, exclusive of setup; internal clock contained",
  "summary_bytes": 14458,
  "summary_sha256": "5aa73a41cf5127d1017c25dcbf27ef0e7cba637637a84f404aa6b063c2baf90d",
  "reported_internal_ns": 8432387167,
  "status": "completed the first closed-cap fit and two frozen validations",
  "error": null,
  "old_PDE_levels_repeated": 0,
  "new_PDE_calls": 1,
  "recovered_old_interlevel": {
    "raw_xyz_velocity_acceleration": [
      0.0000661224912612367,
      1.047079147456714e-7,
      7.110587167351352e-8
    ],
    "finite_xyz_velocity_acceleration": [
      2.0934212807033946e-9,
      1.047079147456714e-7,
      7.110587167351288e-8
    ],
    "source_frame_angular_Xu_Xtu_Xuu": [
      0.00003340272709211257,
      0.000022682563981470978,
      0.0005294741532824186
    ],
    "max_L_m_n_on_common_normal_angles": 0.00017264745279454985
  },
  "new_negative": {
    "size": 2048,
    "steps": 192,
    "waist_perimeter": 6.2831853071795765,
    "min_material_jacobian": 0.24145862389016431,
    "y_derivative_error": 7.245315458703772e-13,
    "initial_spline_angular_Xu_Xtu_Xuu_errors": [
      9.094578427140466e-7,
      1.4504519735327803e-8,
      0.0002817576384046522
    ],
    "L_range": [
      0.02920276757812785,
      4.141496310572147
    ],
    "M_max": 0.00042979588868225573,
    "n_max": 0.0000031807345808044856,
    "negative_position_EFG": [
      3.1086244689504383e-15,
      1.8655165330646206e-13,
      1.3331336035093955e-11
    ],
    "integrated_Hermite_position_vs_original_GW": 2.0385760790632254e-8,
    "checkpoint": {
      "name": "true-negative-2048.npz",
      "bytes": 3276583,
      "sha256": "089c9ddcb925cdf0ffad607549e656cb579974a02cba1e2ca775c654980179e9"
    }
  },
  "new_interlevel": {
    "raw_xyz_velocity_acceleration": [
      3.20886155542421e-7,
      7.770939482759157e-9,
      4.087859336676767e-9
    ],
    "finite_xyz_velocity_acceleration": [
      1.5542623890729842e-10,
      7.770939482759157e-9,
      4.0878593366764495e-9
    ],
    "source_frame_angular_Xu_Xtu_Xuu": [
      0.0000016318140882165821,
      9.198864400485787e-9,
      0.000017668304874884528
    ],
    "max_L_m_n_on_common_normal_angles": 1.21925048723881e-7
  },
  "inlet_gate": {
    "relative_entry_tolerance": 0.000001,
    "shared_X_T_Tt_tolerance": 0.00001,
    "highest_Gram_pass": true,
    "common_field_pass": true
  },
  "fits": [
    {
      "level": 0,
      "settings": [
        40,
        36,
        13
      ],
      "initial_norm": 27.12212007949204,
      "status": "finished",
      "jacobian_requests": 12,
      "last_requested_norm": 10.271365672016163,
      "last_requested_state": {
        "name": "fit-0-last-jacobian.npz",
        "bytes": 855,
        "sha256": "5335e25d9e945409ef67d9feff0e16009a3ea8065128dfcb64ca8c92437944d0"
      },
      "end_norm": 10.271365672016163,
      "nfev": 13,
      "optimizer_status": 0,
      "physical_change": 1.2046296427633976,
      "frozen_material": [
        -0.3444246081410804,
        -0.1970830616861236,
        0.38372277377244873,
        0.708032734278865,
        0.3936727224740485
      ],
      "checkpoint": {
        "name": "fit-0.npz",
        "bytes": 855,
        "sha256": "5335e25d9e945409ef67d9feff0e16009a3ea8065128dfcb64ca8c92437944d0"
      }
    },
    {
      "level": 1,
      "settings": [
        63,
        52,
        11
      ],
      "initial_norm": 14.267153936652118,
      "status": "finished",
      "jacobian_requests": 8,
      "last_requested_norm": 13.755186225076267,
      "last_requested_state": {
        "name": "fit-1-last-jacobian.npz",
        "bytes": 853,
        "sha256": "f6f36eae791553eee69cffacc3c3a2e5efacaff6357b508880ef1486f1893101"
      },
      "end_norm": 13.755186225076267,
      "nfev": 11,
      "optimizer_status": 0,
      "physical_change": 0.3923812712407439,
      "frozen_material": [
        -0.35334797893515124,
        -0.4708619916661407,
        0.35469069604767056,
        0.7192349231774915,
        0.40151366933823646
      ],
      "checkpoint": {
        "name": "fit-1.npz",
        "bytes": 853,
        "sha256": "f6f36eae791553eee69cffacc3c3a2e5efacaff6357b508880ef1486f1893101"
      }
    }
  ],
  "frozen": {
    "name": "one-signed-material-and-cap.npz",
    "bytes": 1800,
    "sha256": "85d78b495e0fa550486b5a200a1b96289a3439c3c800f0bb34305c28c818555a"
  },
  "reference_certificate": [
    2.348516248216962,
    2.353000583972035,
    5.32711942685624,
    0.18771871247312033
  ],
  "validation": [
    {
      "true_relative_Gram": [
        0.7147237583522403,
        0.302199011134608,
        0.19028420553799785
      ],
      "true_Gram_operator": 0.7147237583522404,
      "true_principal_peak": 6.010575166869917,
      "minimum_area": 0.8727963177045114,
      "conditional_negative_turn_integral": 1.989818372073672,
      "common_polar_jet": {
        "regular": true,
        "position_spread": 0,
        "area": 0.991489027942412,
        "Gram": [
          [
            0.9811097031688889,
            6.007564287990949e-17
          ],
          [
            6.007564287990949e-17,
            1.0019781573406434
          ]
        ],
        "principal": [
          -2.694521103899345,
          -0.2721336443656749
        ],
        "pole": [
          0,
          0,
          0.6960249628013642
        ]
      },
      "sampled_restarted_all_angle_sufficient_excess_at_B4": {
        "maximum": 0.02235092179954852,
        "station": 0.157,
        "nonpositive_count": 78,
        "station_count": 80,
        "interval_certificate": false
      },
      "C2_allocated_same_map_junction": [
        1.0022799304547519e-15,
        5.551115229935479e-16,
        3.3010841545094077e-13,
        0,
        6.480873274025805e-14,
        2.458807143041102e-10
      ],
      "true_GW_outlet_six_trace_discrepancies": [
        1.8117471965932372e-8,
        5.551115229935479e-16,
        9.719218225508311e-8,
        2.1177478135724035e-21,
        1.098410395602911e-8,
        9.360427477394129e-7
      ],
      "full_labeled_comparison": {
        "paired_full_labels": 2434,
        "O3_RMS_lower": 0.3577656867099171,
        "half_pair_distortion": 0.7183250572846144,
        "reference_sampleD": 2.3485858279934857,
        "terminal_sampleD": 2.876843291166848,
        "O3_RMS_fraction_using_sampleD": 0.15233238762050022,
        "sampled_normal_chord": 0.17465049299700916,
        "sample_ratio_is_not_a_directed_D_upper_bound": true,
        "finite_O3_RMS_over_enclosed_reference_D_upper": 0.15204657795111243,
        "finite_terminal_sample_diameter_excess_over_reference_D_upper": 0.5238427071948131
      },
      "checkpoint": {
        "name": "complete-closed-map-0.npz",
        "bytes": 459131,
        "sha256": "7a3a1fa635490387c90211e4d8f01e84c9c6e19040a810d5c76513e57862677c"
      }
    },
    {
      "true_relative_Gram": [
        0.7147237583522403,
        0.3033665289283781,
        0.19038103376209503
      ],
      "true_Gram_operator": 0.7147237583522404,
      "true_principal_peak": 6.003214727611762,
      "minimum_area": 0.8726130657632659,
      "conditional_negative_turn_integral": 1.9883444860354242,
      "common_polar_jet": {
        "regular": true,
        "position_spread": 0,
        "area": 0.991489027942412,
        "Gram": [
          [
            0.9811097031688889,
            6.007564287990949e-17
          ],
          [
            6.007564287990949e-17,
            1.0019781573406434
          ]
        ],
        "principal": [
          -2.694521103899345,
          -0.2721336443656749
        ],
        "pole": [
          0,
          0,
          0.6960249628013642
        ]
      },
      "sampled_restarted_all_angle_sufficient_excess_at_B4": {
        "maximum": 0.02737471771757312,
        "station": 0.15125,
        "nonpositive_count": 111,
        "station_count": 115,
        "interval_certificate": false
      },
      "C2_allocated_same_map_junction": [
        1.0007415106216803e-15,
        5.551115546700402e-16,
        2.8887912234321005e-13,
        0,
        9.379011372967538e-14,
        2.640002809745243e-10
      ],
      "true_GW_outlet_six_trace_discrepancies": [
        1.8676227060618357e-8,
        5.551115546700402e-16,
        7.066565788513316e-8,
        3.3882352102588754e-21,
        1.3083498158955184e-8,
        9.734428372814046e-7
      ],
      "full_labeled_comparison": {
        "paired_full_labels": 3094,
        "O3_RMS_lower": 0.3602003032369676,
        "half_pair_distortion": 0.7183250572846144,
        "reference_sampleD": 2.349043575062565,
        "terminal_sampleD": 2.8715824188099943,
        "O3_RMS_fraction_using_sampleD": 0.15333913217313302,
        "sampled_normal_chord": 0.17479009156113628,
        "sample_ratio_is_not_a_directed_D_upper_bound": true,
        "finite_O3_RMS_over_enclosed_reference_D_upper": 0.15308126385116466,
        "finite_terminal_sample_diameter_excess_over_reference_D_upper": 0.5185818348379594
      },
      "checkpoint": {
        "name": "complete-closed-map-1.npz",
        "bytes": 1180084,
        "sha256": "30be8ec675b199d580051d9eff1a26db6c896d2e2aaeca82bfa103b5ffbc968b"
      }
    }
  ]
}
```
