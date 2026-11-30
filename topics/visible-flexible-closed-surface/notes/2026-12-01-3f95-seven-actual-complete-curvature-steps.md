# 真实四次48阶与三次96阶完整时空曲率校正

实际 run46530358833 / job142242327623，冻结公开源 477384a053a4654c9b350adfeb60910ee216b30f。记录来自已经终止的完整实际日志；没有把未运行的96阶独立观察算作成功。

## 同一实际物理问题

固定原完整 R395 g，六图全部XYZ、全部时间自由。实际M108肩 45c91e510f56461926448810e32dc09e8ccd95c85ef053b2aca72672a393a017；128带包 c9df3038c9791543886972a76eb6a44d9ec027024a80f841ac34f96383031e2c，系数 e9b72297513cfec2e04028d79495dca6d7f9905689cb616eeea977bc42ebe0de；完整法向标父 physical id 506d0ddf301b924f5f1fa0a9931fea9d76bf55b89ebb72cbc2e59b7dfbf46ebb。这是 fresh-normal，registered_R427=false；不借93a或R427证。该肩及带在46527284071与46530358833两个实际runner逐字重生相同。零校正六图三相位置与NPZ回读已真实通过。

48/13/5 共23328自由，三个实际训练网总600550点；96/17/7共80640自由，1051451点。二者均用原完整E/F/G残差、完整位置六jet的主曲率行和全部O(3)材料见证。下表都是有限观察，不是连续域界。

## 七个实际接受的子场

| 空间与步 | coeff SHA256 | archive SHA256 | 三训练峰 | 最高采样K | 原正规方程相对残差 |
|---|---|---|---|---|---|
| 48/1 | ed4507c77a9fc1a969a15a7b5a73e2e72759f5daf3df2e67c66730ade7db70d6 | f2f52190da53747e4e20a309912f53c6b9d73fd2588a54ec3dfd733ba07afdef | 0.0044259462280 / 0.0045803332419 / 0.0045084247477 | 2.69499948040 | 0.02996293240 |
| 48/2 | 2b0d24ac4cc170a10ffeeae5e1408da281c808edd38882db13e6216902e0d784 | 4df746519a682d680ae83fc077a69aa78217bba809904d7cc6b5c94360d274b2 | 0.0043751579363 / 0.0045084932073 / 0.0044416687163 | 2.69499961030 | 0.03901791872 |
| 48/3 | 94f0443b7e88b40a4cf2c20a6a6768d1375f75758e7b5645326333860d00740f | c29d0ba46d4740a07e4d06124542873156e4b5153c4ee99f760b9cb79d18fa96 | 0.0043281316794 / 0.0044458634610 / 0.0043983474396 | 2.69499980432 | 0.03595178201 |
| 48/4 | 3204257107ed9de4346411041956f762c698d7166db63e3e837b059db7fbf93b | 91a8dc14c2b03ccadf95609e879029f176a587bc47ce095ca4fb4b6c9382b419 | 0.0043102410685 / 0.0043900417176 / 0.0043544024187 | 2.69499985316 | 0.03078417928 |
| 96/1 | 6a084a5e093d18550b330ae68f89bb65ecba0e12214e937947a6fe335d9b106f | f91f1af4fffca8e0daebd22155f72c87e0aa2baee92214a673e46499bcc589df | 0.0045884673211 / 0.0044714938922 / 0.0043909432450 | 2.70017889377 | 0.05115544624 |
| 96/2 | f89d33608832e6d0314b586745ec9ded48383711258762ab436bbd947b0534a5 | 8577d00a7d63a5c6a3540798557d6d890726981322adf32da3d56936c7791e8f | 0.0045612024185 / 0.0044564952896 / 0.0043850064714 | 2.69956762611 | 0.04873623143 |
| 96/3 | c4f3a99c9b75b29ec484198d4fdb1d9dbcde1db114eaf52a034466945988cf34 | ff22bcc940265a13c0e002613f98d07a7a462e8da5e1ed0e30fc012d33424ce5 | 0.0045467214118 / 0.0044358082177 / 0.0043739590976 | 2.69872356554 | 0.07164626888 |

48的四步各实际CG240，96的三步各实际CG360，全部info等于迭代上限，尚未线性收敛。约束非线性验收仍逐场执行，但不能把小幅被接受的校正宣称为求解到容差。预条件器后继针对这一实际瓶颈。

## 固定材料独立观察揭示的剩余风险

48的零场及四子场，原Grid逐一覆盖707200个点、16个实际时间片。没有删掉材料点。

| 48场 | 独立完整峰 | 独立最高K |
|---|---|---|
| 0 | 0.004805899593168 | 2.697535689245 |
| 1 | 0.004735192665211 | 2.705909514334 |
| 2 | 0.004690264697541 | 2.705909788988 |
| 3 | 0.004657471616418 | 2.705929442689 |
| 4 | 0.004656341829517 | 2.705942124821 |

最高独立曲率位于图0，x=0.9101627906976745、u=0.9363038835577093、h=0。四子场都超出训练搜索门2.701，末K=2.7059421248207443也高于1/.370，不能领取.370法管。较小管是否足以达到自身.1D，尚须自己的连续D和全管证明；这里不作推断。后续搜索应纳入这些真实漏掉的点，并继续独立观察。

## 真正升阶与停止位置

旧shape [6,48,27,3] → 新shape [8,96,35,3]。真有理周期二尺度掩码binomial(6)/32，非逐点插值；C0传递上界为 7312623/19342813113834066795298816 < 3.7805374828183493e-19. 升阶所得系数 a81ca50c0a5d717288e14c31076745aa65a0767fdcdc64f30d85130032ea0bd4，随后才计算96空间的新方向。

96第三步系数 c4f3a99c9b75b29ec484198d4fdb1d9dbcde1db114eaf52a034466945988cf34 已真实保存、打印接受行；随后的自动小结推送遇两个runner同时改HANDOFF读规行，public pull --rebase返回1，发布控制器终止。96终摘要及其独立观察没有执行。原日志仍保留此真实接受行；不能把发布失败说成没有这一步，也不能把未执行观察说成通过。

后续控制器191722009d7d651cb68c78dca57d6b79291dc8ee对唯一HANDOFF冲突保留main全部科学内容、重新生成本runner自己的读规行并继续rebase；没有强推。新精确径块完整线46532137083在运行，保持各自实际字段身份。

完整有限记录按字段如下；这是小型数值结果而不是生成数组或完整证明证书。

```json
{
  "parent_physical_id": "506d0ddf301b924f5f1fa0a9931fea9d76bf55b89ebb72cbc2e59b7dfbf46ebb",
  "accepted": [
    {
      "space": "complete-curvature-48",
      "field": "ed4507c77a9fc1a969a15a7b5a73e2e72759f5daf3df2e67c66730ade7db70d6",
      "archive": "f2f52190da53747e4e20a309912f53c6b9d73fd2588a54ec3dfd733ba07afdef",
      "alpha": 1,
      "material": {
        "material_lower": 0.20628804319252803,
        "weighted_all_O3_rms": 0.20415485651844084,
        "triple_lower": 0.20628804319252803,
        "singular_values": [
          1.0888605926743946,
          1.0888596830008932,
          0.028562681621969552
        ],
        "optimal_orthogonal_determinant": 1.0000000000000009,
        "material_floor": 0.1855,
        "diameter_search": 3.7,
        "ratio_search": 0.055753525187169736,
        "C0_bound": 0.0007998505210452388,
        "exact_weights": "six times 49/300 and six times 1/300",
        "directed": false
      },
      "linear": {
        "stage": "actual-streamed-complete-material-direction",
        "solver": "normal-CG",
        "info": 240,
        "iterations": 240,
        "constrained": false,
        "relative_residual": 0.5465902567152777,
        "projected_normal_relative": 0.029962932395542343,
        "predicted_material": 0.20065728035253005,
        "unconstrained": {
          "info": 240,
          "iterations": 240,
          "predicted_material": 0.20065728035253005
        },
        "field_bound": 0.01217151613350615,
        "max_rss_KiB": 409284
      }
    },
    {
      "space": "complete-curvature-48",
      "field": "2b0d24ac4cc170a10ffeeae5e1408da281c808edd38882db13e6216902e0d784",
      "archive": "4df746519a682d680ae83fc077a69aa78217bba809904d7cc6b5c94360d274b2",
      "alpha": 1,
      "material": {
        "material_lower": 0.20628812686595643,
        "weighted_all_O3_rms": 0.20415500644238313,
        "triple_lower": 0.20628812686595643,
        "singular_values": [
          1.088860746365184,
          1.0888599207224152,
          0.028562681540798707
        ],
        "optimal_orthogonal_determinant": 0.9999999999999997,
        "material_floor": 0.1855,
        "diameter_search": 3.7,
        "ratio_search": 0.05575354780160984,
        "C0_bound": 0.0007998694829515387,
        "exact_weights": "six times 49/300 and six times 1/300",
        "directed": false
      },
      "linear": {
        "stage": "actual-streamed-complete-material-direction",
        "solver": "normal-CG",
        "info": 240,
        "iterations": 240,
        "constrained": false,
        "relative_residual": 0.5823116016138562,
        "projected_normal_relative": 0.03901791872212016,
        "predicted_material": 0.19912078449275544,
        "unconstrained": {
          "info": 240,
          "iterations": 240,
          "predicted_material": 0.19912078449275544
        },
        "field_bound": 0.010988082671607068,
        "max_rss_KiB": 462340
      }
    },
    {
      "space": "complete-curvature-48",
      "field": "94f0443b7e88b40a4cf2c20a6a6768d1375f75758e7b5645326333860d00740f",
      "archive": "c29d0ba46d4740a07e4d06124542873156e4b5153c4ee99f760b9cb79d18fa96",
      "alpha": 1,
      "material": {
        "material_lower": 0.20626343815143744,
        "weighted_all_O3_rms": 0.20412488218307157,
        "triple_lower": 0.20626343815143744,
        "singular_values": [
          1.0889092217751184,
          1.0889077198369026,
          0.028562513978943126
        ],
        "optimal_orthogonal_determinant": 1,
        "material_floor": 0.1855,
        "diameter_search": 3.7,
        "ratio_search": 0.05574687517606417,
        "C0_bound": 0.000867815426436031,
        "exact_weights": "six times 49/300 and six times 1/300",
        "directed": false
      },
      "linear": {
        "stage": "actual-streamed-complete-material-direction",
        "solver": "normal-CG",
        "info": 240,
        "iterations": 240,
        "constrained": false,
        "relative_residual": 0.5789006359016483,
        "projected_normal_relative": 0.035951782011538626,
        "predicted_material": 0.19922834189575533,
        "unconstrained": {
          "info": 240,
          "iterations": 240,
          "predicted_material": 0.19922834189575533
        },
        "field_bound": 0.011008898840121668,
        "max_rss_KiB": 462340
      }
    },
    {
      "space": "complete-curvature-48",
      "field": "3204257107ed9de4346411041956f762c698d7166db63e3e837b059db7fbf93b",
      "archive": "91a8dc14c2b03ccadf95609e879029f176a587bc47ce095ca4fb4b6c9382b419",
      "alpha": 1,
      "material": {
        "material_lower": 0.20625532689395465,
        "weighted_all_O3_rms": 0.20411497933824463,
        "triple_lower": 0.20625532689395465,
        "singular_values": [
          1.0889250457629487,
          1.0889233150673827,
          0.028562460459594877
        ],
        "optimal_orthogonal_determinant": 1.0000000000000002,
        "material_floor": 0.1855,
        "diameter_search": 3.7,
        "ratio_search": 0.05574468294431206,
        "C0_bound": 0.000889535967708251,
        "exact_weights": "six times 49/300 and six times 1/300",
        "directed": false
      },
      "linear": {
        "stage": "actual-streamed-complete-material-direction",
        "solver": "normal-CG",
        "info": 240,
        "iterations": 240,
        "constrained": false,
        "relative_residual": 0.5799404893387757,
        "projected_normal_relative": 0.030784179283752985,
        "predicted_material": 0.1990837266347091,
        "unconstrained": {
          "info": 240,
          "iterations": 240,
          "predicted_material": 0.1990837266347091
        },
        "field_bound": 0.010890460599223386,
        "max_rss_KiB": 462340
      }
    },
    {
      "space": "complete-curvature-96",
      "field": "6a084a5e093d18550b330ae68f89bb65ecba0e12214e937947a6fe335d9b106f",
      "archive": "f91f1af4fffca8e0daebd22155f72c87e0aa2baee92214a673e46499bcc589df",
      "alpha": 0.7,
      "material": {
        "material_lower": 0.2062550632116642,
        "weighted_all_O3_rms": 0.20411556122329538,
        "triple_lower": 0.2062550632116642,
        "singular_values": [
          1.0889175866837624,
          1.0889158994966108,
          0.028562480927158917
        ],
        "optimal_orthogonal_determinant": 0.9999999999999997,
        "material_floor": 0.1855,
        "diameter_search": 3.7,
        "ratio_search": 0.05574461167882816,
        "C0_bound": 0.0007557669956953708,
        "exact_weights": "six times 49/300 and six times 1/300",
        "directed": false
      },
      "linear": {
        "stage": "actual-streamed-complete-material-direction",
        "solver": "normal-CG",
        "info": 360,
        "iterations": 360,
        "constrained": false,
        "relative_residual": 0.5691412054906055,
        "projected_normal_relative": 0.05115544623978984,
        "predicted_material": 0.20344996204179722,
        "unconstrained": {
          "info": 360,
          "iterations": 360,
          "predicted_material": 0.20344996204179722
        },
        "field_bound": 0.01145551038232667,
        "max_rss_KiB": 605708
      }
    },
    {
      "space": "complete-curvature-96",
      "field": "f89d33608832e6d0314b586745ec9ded48383711258762ab436bbd947b0534a5",
      "archive": "8577d00a7d63a5c6a3540798557d6d890726981322adf32da3d56936c7791e8f",
      "alpha": 0.45,
      "material": {
        "material_lower": 0.20625494187386306,
        "weighted_all_O3_rms": 0.20411581897948286,
        "triple_lower": 0.20625494187386306,
        "singular_values": [
          1.0889141670681217,
          1.0889124758230997,
          0.02856249020211239
        ],
        "optimal_orthogonal_determinant": 0.9999999999999999,
        "material_floor": 0.1855,
        "diameter_search": 3.7,
        "ratio_search": 0.05574457888482785,
        "C0_bound": 0.0007525993371636104,
        "exact_weights": "six times 49/300 and six times 1/300",
        "directed": false
      },
      "linear": {
        "stage": "actual-streamed-complete-material-direction",
        "solver": "normal-CG",
        "info": 360,
        "iterations": 360,
        "constrained": false,
        "relative_residual": 0.5674822174326504,
        "projected_normal_relative": 0.04873623143194063,
        "predicted_material": 0.2034897800150935,
        "unconstrained": {
          "info": 360,
          "iterations": 360,
          "predicted_material": 0.2034897800150935
        },
        "field_bound": 0.011492179014705114,
        "max_rss_KiB": 696784
      }
    },
    {
      "space": "complete-curvature-96",
      "field": "c4f3a99c9b75b29ec484198d4fdb1d9dbcde1db114eaf52a034466945988cf34",
      "archive": "ff22bcc940265a13c0e002613f98d07a7a462e8da5e1ed0e30fc012d33424ce5",
      "alpha": 0.7,
      "material": {
        "material_lower": 0.20625479134200075,
        "weighted_all_O3_rms": 0.2041161783362833,
        "triple_lower": 0.20625479134200075,
        "singular_values": [
          1.0889095215522229,
          1.088907848780648,
          0.02856250271458898
        ],
        "optimal_orthogonal_determinant": 1.0000000000000004,
        "material_floor": 0.1855,
        "diameter_search": 3.7,
        "ratio_search": 0.05574453820054074,
        "C0_bound": 0.0007483921770582707,
        "exact_weights": "six times 49/300 and six times 1/300",
        "directed": false
      },
      "linear": {
        "stage": "actual-streamed-complete-material-direction",
        "solver": "normal-CG",
        "info": 360,
        "iterations": 360,
        "constrained": false,
        "relative_residual": 0.5661599378141527,
        "projected_normal_relative": 0.07164626888163612,
        "predicted_material": 0.20347487600517344,
        "unconstrained": {
          "info": 360,
          "iterations": 360,
          "predicted_material": 0.20347487600517344
        },
        "field_bound": 0.011533153933248571,
        "max_rss_KiB": 696784
      }
    }
  ],
  "transfer": {
    "stage": "actual-rolled-periodic-refinement",
    "parent_correction": "3204257107ed9de4346411041956f762c698d7166db63e3e837b059db7fbf93b",
    "field": "a81ca50c0a5d717288e14c31076745aa65a0767fdcdc64f30d85130032ea0bd4",
    "parent_kind": "fresh-complete-rolled-normal-marked-world-Cartesian",
    "parent_archive": "c9df3038c9791543886972a76eb6a44d9ec027024a80f841ac34f96383031e2c",
    "parent_coefficients": "e9b72297513cfec2e04028d79495dca6d7f9905689cb616eeea977bc42ebe0de",
    "shoulder_archive": "45c91e510f56461926448810e32dc09e8ccd95c85ef053b2aca72672a393a017",
    "metric": "R395-original-angular-mean",
    "parent_physical_id": "506d0ddf301b924f5f1fa0a9931fea9d76bf55b89ebb72cbc2e59b7dfbf46ebb",
    "registered_R427": "false",
    "old_shape": [
      6,
      48,
      27,
      3
    ],
    "new_shape": [
      8,
      96,
      35,
      3
    ],
    "C0_transfer_error_upper": 3.7805374828183493e-19,
    "exact_error_numerator": "7312623",
    "exact_error_denominator": "19342813113834066795298816",
    "coefficient_difference_max": 2.710505431213761e-20,
    "mathematical_rule": "exact-rational-cardinal-two-scale-mask-binomial-6-over-32",
    "pointwise_interpolation": false
  }
}
```
