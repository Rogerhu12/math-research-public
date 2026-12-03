# R938：同一精确锥的联合角Taylor宽界与既成全宽Gram归档读取

**状态：实际有向计算；没有获得新的正宽度或主半径证。** run47058460600/job144087671118，触发d1d07c63266168dad77c55ebe7303764d443350a；原fine曲线a7c6bd78…保持不变，0PDE、0六jet发展、0旧Darboux独立因子cover重算。

4096/4阶和8192/5阶两层联合角Taylor均为有限值，但最终余项过宽，连入口j的下界也分别为−3.21e10和−1.889e7，正宽处更宽。这些负下界仅表示本次充分证未通过，不是实际Jacobian为负、不是推翻此前width1/65536的真嵌入证明。不会盲目再加阶或倍网格；保留旧短宽证，当前主线转整张真实闭图与新光滑真实匹配入口。

科学入口 `scripts/r938_read_the_fine_marked_cone_with_joint_angular_ruling_invariants.py` blob22342d373714848b2727e4d95f92cea6288c1c3c；核心71fbd2291cf70d85538ccaeb18dab5e71b52c7e0；完整配置 `computations/validate-the-joint-angular-model-of-the-fine-marked-wide-waist-cone-20261203.json`。实际外13211873129ns包含内13026913172ns。summary8270 bytes/101c65aafac74e56767b2c0044f039b5f8e3ba725c44c5c7fa3d29df8f20dc63；artifact15695629143/3128 bytes/ZIP fc206a35174dde53e5618052dee0de0c6f84667eea9809172c0a2861c7f9c533。可重算输出不入git。

同job先作了既成连续Gram summary的纯读取，严格JSON、745个有向记录全部finite、74个前缀恰为有理running maximum、全部<1e−6、151时间格身份、原单矩与source哈希全吻合。这没有重新计算原480秒的科学，没有旧位置重读。它补全归档层的有限性检查；未保存的内部节点由已发表源的正分母、有限Taylor余项和非负范数运算保证，不假称仅凭summary可回看所有中间变量。第68圈精确向上界为26677137314865985594153075008548092052537×10^-47。

下面是两层实际结果和纯读取回执；`immersed`/`embedded`/`exact_first_form`字段均为本次证书是否给出相应门，不是对真实几何的否定结论。

```json
{
  "audit": {
    "original_run": 47055245033,
    "original_summary_sha256": "7d7a6551fd848061b424e5c8440a3e9e87c7d57e3ef75dd1fd2ce28365108b60",
    "directed_finite_records": 745,
    "original_time_intervals": 74,
    "original_time_cells": 151,
    "every_prefix_strictly_below_one_millionth": true,
    "all_prefixes_are_running_maxima": true,
    "global_upper": {
      "finite": true,
      "numerator": "77115945974500400054173516901566993682194",
      "power_of_ten": -47,
      "display_upper": 7.711594597450042e-7
    },
    "cut68": {
      "finite": true,
      "numerator": "26677137314865985594153075008548092052537",
      "power_of_ten": -47,
      "display_upper": 2.667713731486599e-7
    },
    "PDE_calls": 0,
    "interval_recomputations": 0,
    "old_position_reads": 0
  },
  "coverage": [
    {
      "all_combined_angular_models_finite": true,
      "quarter_cells": 4096,
      "order": 4,
      "tangent_polynomial_degree": 960,
      "widths": [
        {
          "width": [
            0,
            1
          ],
          "whole_j_lower": {
            "numerator": "-3211356204756156947577951025662220008640821",
            "power_of_ten": -32,
            "display_lower": -32113562047.561573
          },
          "whole_principal_radius_lower": {
            "numerator": "-3175456655354302128039673910489800357086522",
            "power_of_ten": -31,
            "display_lower": -317545665535.4303
          },
          "worst_far_radius_sector": 4009,
          "immersed": false,
          "embedded": false,
          "inherited_angular_and_height_width": [
            0,
            1
          ],
          "exact_first_form": false,
          "global_normal_reach": false
        },
        {
          "width": [
            1,
            65536
          ],
          "whole_j_lower": {
            "numerator": "-876356641566226349293567561813281326245999",
            "power_of_ten": -18,
            "display_lower": -8.763566415662265e+23
          },
          "whole_principal_radius_lower": {
            "numerator": "-2739895446707234240724991430529655261216324",
            "power_of_ten": -18,
            "display_lower": -2.739895446707235e+24
          },
          "worst_far_radius_sector": 4009,
          "immersed": false,
          "embedded": false,
          "inherited_angular_and_height_width": [
            1,
            4096
          ],
          "exact_first_form": false,
          "global_normal_reach": false
        },
        {
          "width": [
            1,
            4096
          ],
          "whole_j_lower": {
            "numerator": "-1351157868939416645612339156547003524231803",
            "power_of_ten": -17,
            "display_lower": -1.3511578689394169e+25
          },
          "whole_principal_radius_lower": {
            "numerator": "-4224348355217609859897753543528199672768800",
            "power_of_ten": -17,
            "display_lower": -4.224348355217611e+25
          },
          "worst_far_radius_sector": 4009,
          "immersed": false,
          "embedded": false,
          "inherited_angular_and_height_width": [
            1,
            4096
          ],
          "exact_first_form": false,
          "global_normal_reach": false
        },
        {
          "width": [
            1,
            1024
          ],
          "whole_j_lower": {
            "numerator": "-4805915115840320325235507157716750243477655",
            "power_of_ten": -17,
            "display_lower": -4.805915115840321e+25
          },
          "whole_principal_radius_lower": {
            "numerator": "-1502558542382260755439288314504841021105754",
            "power_of_ten": -16,
            "display_lower": -1.502558542382261e+26
          },
          "worst_far_radius_sector": 4009,
          "immersed": false,
          "embedded": false,
          "inherited_angular_and_height_width": [
            1,
            1024
          ],
          "exact_first_form": false,
          "global_normal_reach": false
        },
        {
          "width": [
            1,
            512
          ],
          "whole_j_lower": {
            "numerator": "-824143991707364369461411835927543165089467",
            "power_of_ten": -16,
            "display_lower": -8.241439917073645e+25
          },
          "whole_principal_radius_lower": {
            "numerator": "-2576681097535202043594014714707408283095399",
            "power_of_ten": -16,
            "display_lower": -2.5766810975352024e+26
          },
          "worst_far_radius_sector": 4009,
          "immersed": false,
          "embedded": false,
          "inherited_angular_and_height_width": [
            1,
            512
          ],
          "exact_first_form": false,
          "global_normal_reach": false
        },
        {
          "width": [
            1,
            256
          ],
          "whole_j_lower": {
            "numerator": "-1222617441264371319827333116238944249008322",
            "power_of_ten": -16,
            "display_lower": -1.2226174412643715e+26
          },
          "whole_principal_radius_lower": {
            "numerator": "-3822546758506343039814860795112107182112767",
            "power_of_ten": -16,
            "display_lower": -3.822546758506344e+26
          },
          "worst_far_radius_sector": 4009,
          "immersed": false,
          "embedded": false,
          "inherited_angular_and_height_width": [
            1,
            256
          ],
          "exact_first_form": false,
          "global_normal_reach": false
        }
      ]
    },
    {
      "all_combined_angular_models_finite": true,
      "quarter_cells": 8192,
      "order": 5,
      "tangent_polynomial_degree": 960,
      "widths": [
        {
          "width": [
            0,
            1
          ],
          "whole_j_lower": {
            "numerator": "-1889050087279755219703903595562383047362310",
            "power_of_ten": -35,
            "display_lower": -18890500.872797556
          },
          "whole_principal_radius_lower": {
            "numerator": "-2187596769302128033095523268090260725998088",
            "power_of_ten": -34,
            "display_lower": -218759676.93021283
          },
          "worst_far_radius_sector": 8018,
          "immersed": false,
          "embedded": false,
          "inherited_angular_and_height_width": [
            0,
            1
          ],
          "exact_first_form": false,
          "global_normal_reach": false
        },
        {
          "width": [
            1,
            65536
          ],
          "whole_j_lower": {
            "numerator": "-6391308892364813107156181328081990629534790",
            "power_of_ten": -23,
            "display_lower": -63913088923648140000
          },
          "whole_principal_radius_lower": {
            "numerator": "-1975261369305399295994287923309650436355762",
            "power_of_ten": -22,
            "display_lower": -197526136930539960000
          },
          "worst_far_radius_sector": 8017,
          "immersed": false,
          "embedded": false,
          "inherited_angular_and_height_width": [
            1,
            4096
          ],
          "exact_first_form": false,
          "global_normal_reach": false
        },
        {
          "width": [
            1,
            4096
          ],
          "whole_j_lower": {
            "numerator": "-1004205982970120503295565470034733628359223",
            "power_of_ten": -21,
            "display_lower": -1.0042059829701206e+21
          },
          "whole_principal_radius_lower": {
            "numerator": "-3103308523401023324159433371898844411832535",
            "power_of_ten": -21,
            "display_lower": -3.103308523401024e+21
          },
          "worst_far_radius_sector": 8017,
          "immersed": false,
          "embedded": false,
          "inherited_angular_and_height_width": [
            1,
            4096
          ],
          "exact_first_form": false,
          "global_normal_reach": false
        },
        {
          "width": [
            1,
            1024
          ],
          "whole_j_lower": {
            "numerator": "-3790961958633619849215577167501918579642045",
            "power_of_ten": -21,
            "display_lower": -3.7909619586336204e+21
          },
          "whole_principal_radius_lower": {
            "numerator": "-1171246023449575738572744802128921583612330",
            "power_of_ten": -20,
            "display_lower": -1.171246023449576e+22
          },
          "worst_far_radius_sector": 8017,
          "immersed": false,
          "embedded": false,
          "inherited_angular_and_height_width": [
            1,
            1024
          ],
          "exact_first_form": false,
          "global_normal_reach": false
        },
        {
          "width": [
            1,
            512
          ],
          "whole_j_lower": {
            "numerator": "-7022854404263139868671592754315982769869998",
            "power_of_ten": -21,
            "display_lower": -7.022854404263141e+21
          },
          "whole_principal_radius_lower": {
            "numerator": "-2169084686864440780390346754144188983534086",
            "power_of_ten": -20,
            "display_lower": -2.169084686864441e+22
          },
          "worst_far_radius_sector": 8017,
          "immersed": false,
          "embedded": false,
          "inherited_angular_and_height_width": [
            1,
            512
          ],
          "exact_first_form": false,
          "global_normal_reach": false
        },
        {
          "width": [
            1,
            256
          ],
          "whole_j_lower": {
            "numerator": "-1207359375551543587635162389442435479745334",
            "power_of_ten": -20,
            "display_lower": -1.2073593755515438e+22
          },
          "whole_principal_radius_lower": {
            "numerator": "-3727259518270789648383951121071750164631615",
            "power_of_ten": -20,
            "display_lower": -3.72725951827079e+22
          },
          "worst_far_radius_sector": 8018,
          "immersed": false,
          "embedded": false,
          "inherited_angular_and_height_width": [
            1,
            256
          ],
          "exact_first_form": false,
          "global_normal_reach": false
        }
      ]
    }
  ],
  "receipt": {
    "entry_wall_ns_including_import": 13211873129,
    "source_sha256": "d8ecfa067fe62a8887f9c9a47ea598055e9bb61a6c5bb9092f58b57a227b6075",
    "commit": "d1d07c63266168dad77c55ebe7303764d443350a",
    "run": "47058460600",
    "contained_inner_ns": 13026913172,
    "status": "full material Taylor enclosures of the registered ruling returned",
    "error": null,
    "summary_bytes": 8270,
    "summary_sha256": "101c65aafac74e56767b2c0044f039b5f8e3ba725c44c5c7fa3d29df8f20dc63"
  }
}
```
