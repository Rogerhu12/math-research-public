# 两个真实平口的精确直纹回执及有向覆盖的非有限分母问题

**分类：混合。** 给定冻结曲线的平锥公式和左侧解析小环存在性见[已证定理](../results/R938-an-actual-space-curve-determines-an-exact-flat-collar-and-an-inner-negative-analytic-annulus.md)。本次取得两个新空间曲线定义及其完整六项位置导数，数值读取稳定；整条带的有向浸入/嵌入门未通过。部分指定角点给出严格厚度与焦点障碍，不能把全部非有限区间写成不存在结论。

## 实际做了什么

[run47053493381](https://github.com/Rogerhu12/math-research-public/actions/runs/47053493381)，job144071008574；源码提交4192b5c56fe29a80aced6850a10cd48f0f2740ba。恢复上一新关断的两个真实B圈ring0080，B=.30912791102249393。旧同一关断的两输入以及原0..68圈身份保持不变；本次没有新的PDE步，也没有重做旧PDE。按真实空间切向的有限系数及严格镜像奇偶定义新 $e=E/|E|$、精确闭原函数 $C$ 与 Darboux 相容 $T_*$。它是两个明确的新解析曲线/初标架，不自动等于旧径积分位置的六jets。

实际四倍角网读取：

| 量 | 粗父定义 | 细父定义 |
|---|---:|---:|
| 真B处位置与旧角积分位置差 | 2.83098678e−9 | 2.81778066e−11 |
| 真B处 $T_*$ 与旧 $X_t$ 差 | 2.59994629e−5 | 7.65286526e−7 |
| 真B处 $X_{tt}$ 与旧角位置导数差 | .02782899659 | .001451345591 |
| 真B处 $X_{tu}$ 与旧角位置导数差 | .007127857623 | .000514200532 |
| 新宽1/1024处最大主曲率样本 | 3.137337332 | 3.136585948 |
| 新宽1/128处最大主曲率样本 | 4.000499591 | 4.550361032 |

细定义从两倍到四倍角读数，B处位置差4.44955726e−16、$X_{tt}$差1.94000888e−13；宽1/1024处分别4.44955726e−16和1.78909750e−13。这是同一定义的读取收敛，不是旧负段与新平段在C²中吻合，也不证明固定整个共同g问题的求解收敛。粗、细两定义相互也必须在实际材料标签对照，不能当成一个相同对象。

## 严格可用部分与未通过部分

1024/2048个四分之一角区、112/144bit两套覆盖都严格证明 $|E|>0$ 及 $|e_u|>|v|$；因而真实 Darboux 入口存在且解析，定理的某个左侧CK负曲率小环存在。实际宽度尚未量化。

但是后续所有宽度，包括0，返回的 $j$、主曲率半径、星形及法向/高度相关下界均非有限。标志 all_cells_regular=true 在这个版本仅说明前述切向及曲率分母的检查通过，**不能**解释为整个直纹浸入已通过。宽度行 all_time_all_angle_immersed=false、whole_strip_embedded=false 才是完整状态。对所有宽度都没有连续整带正则/嵌入认证，更没有全局正常管。

优先检查有向实现中有符号量的平方：Darboux 分母含 $L^2+\tau^2$，若把跨零区间用独立乘法 $\tau\cdot\tau$ 估计，可产生错误宽的负下界，随后开方非有限却未立即抛错。修复应使用严格非负平方及完整有限性检查，并直接恢复本次已经归档的两个曲线定义做新的有向覆盖；无需重复这四次六jets读取。若仍未通过，再根据实际坏区间收紧，不能简单把非有限结果改成正界。

另有不依赖全部区间成功的严格**指定角点**证据。两层在宽1/128均有一个真点满足 $j>0$ 且其唯一非零主曲率半径严格小于初圈实际弦长的1/10；144bit记录粗层角标签2009/8192、细层2010/8192。初圈弦长下界分别为2.778429218881703及2.778429206420248。因此任何含该初圈和这个真实点、且保持该局部几何的闭嵌入，都不能满足自身 reach $\ge D/10$。这是曲率给reach上界与同一对象直径下界的直接比较，未用一个曲率上界冒充反证。

宽1/64又在粗2009/8192、细2010/8192严格得到出口 $j<0$；同一根直纹在初圈 $j>0$，中间必有焦点。因此不能把这根已定直纹无修改地延至该宽度。上述结论都不排除改形后续肩帽，也不排除更短的精确平锥。

## 已保存的新对象

| 文件 | 字节数 | SHA256 |
|---|---:|---|
| registered-tangent-of-exact-cone-0.npz | 7500 | 093156a7e610ee1c60bd133c1517a16817fb6c1610ac11606c3e3def11e141e8 |
| registered-tangent-of-exact-cone-1.npz | 13215 | a7c6bd78cfed08f56b828d6d48b394836177a8690d7e653076f409ae06e07b8d |
| exact-ruled-physical-six-jets-1-0.npz | 1277176 | a05329e8fdd18c2f298148c7faab6193ffcadc2e7ca87942ec26c3162845ebfb |
| exact-ruled-physical-six-jets-1-3.npz | 1292460 | 8ac49fb3f270932ef3513e287753d66815effc0a7a3f92bbd95e59441e08d2a1 |
| exact-ruled-physical-six-jets-1-6.npz | 1298426 | 0b31c6e03bd6804310dadbef1b63b264630643776fcaf2298cfde72152ddbdf4 |

上面细层后三项分别在宽0、1/1024、1/128；保存了真实材料角与生成线角之间的映射及全部六jets。全部状态只留官方artifact，按根规矩15不提交可重算数据。证明的精确物理 $p_0,v$ 由原固定轮廓与1/128多项式关断的精确积分定义；数值六jets使用保存的近似标量，完整有向包围重新包含真标量，不把近似标量擅自改定义。

入口 blob920cb7d2723dc23c90b4551b6112e5cfdd4c64de；核心c44a21af2fe025b4c2428c2666a9d63e234950f9；[配置](../computations/enclose-the-true-ruled-cones-from-the-two-returned-flat-entrances-20261203.json)。summary66419B、SHA256 a6305df356ababbfd20f0d439d3322ef3826d6d9406b9badc75d5c6a9186a938；artifact15694771023/ZIP11111766B、SHA256 ac94bd45a3cbb4487786f9606bc8c652c940efbe0d19ebab5177f7db92ee8f5f。外计时4822117834ns包含内计时4218782825ns，不相加。

## 直接读取的官方记录

以下保留完整两层×两精度有向记录及选定六jets记录，未补写任何未运行数值。

```json
{
  "receipt": {
    "entry_wall_ns_including_import": 4822117834,
    "source_sha256": "aa4801d39f4d5e3228ad58091e392c838b85a00dab9d94455fc491328d401074",
    "commit": "4192b5c56fe29a80aced6850a10cd48f0f2740ba",
    "run": "47053493381",
    "contained_inner_ns": 4218782825,
    "status": "actual developable positions and directed whole-strip conditions returned",
    "error": null,
    "summary_bytes": 66419,
    "summary_sha256": "a6305df356ababbfd20f0d439d3322ef3826d6d9406b9badc75d5c6a9186a938"
  },
  "records": [
    {
      "kind": "CORRECTED_RULED_JETS",
      "level": 0,
      "multiplier": 4,
      "data": [
        {
          "s": 0,
          "regular": true,
          "min_j": 0.4136022768484007,
          "min_material_derivative": 0.9999999999999989,
          "true_maximum_principal_sample": 3.1378385390030576,
          "worst_label": 120,
          "requested_s": [
            0,
            1
          ],
          "native_generator_coordinate_difference": 0,
          "same_generators_six_jet_reading_difference": [
            4.47545209131181e-16,
            0,
            0,
            0,
            0,
            0
          ],
          "actual_angular_X_six_jets_mismatch": [
            2.8309867818588495e-9,
            0.000025999462902937335,
            3.2368347193909956e-15,
            0.027828996586253117,
            0.007127857623227868,
            0.000007134269466903819
          ],
          "actual_radial_X_six_jets_mismatch": [
            5.322521791641098e-9,
            0.00002599944726113289,
            0.0020895696935617864,
            0.027824357499720537,
            0.01733006490180479,
            0.5416285619770834
          ],
          "actual_ruled_jets_mismatch": [
            2.8309867818588495e-9,
            0.00002599946290289875,
            3.2368347193909956e-15,
            0.6898238456355323,
            0.17043853302314638,
            0.000007134269466903819
          ],
          "position": {
            "name": "exact-ruled-physical-six-jets-0-0.npz",
            "bytes": 548618,
            "sha256": "b6abfa17c17be2764b277c160113a8c714449f854a66efd66b8ef0d5e5f44c56"
          }
        },
        {
          "s": 0.0009765625,
          "regular": true,
          "min_j": 0.4110956836966293,
          "min_material_derivative": 0.9226396675524162,
          "true_maximum_principal_sample": 3.137337331681918,
          "worst_label": 120,
          "requested_s": [
            1,
            1024
          ],
          "native_generator_coordinate_difference": 0,
          "same_generators_six_jet_reading_difference": [
            4.47545209131181e-16,
            0,
            0,
            0,
            0,
            0
          ],
          "actual_angular_X_six_jets_mismatch": [
            3.775882018997623e-8,
            0.000028994976977578347,
            0.000008624476878402404,
            0.03780400098190863,
            0.011770807543731696,
            0.0035998246787929877
          ],
          "actual_radial_X_six_jets_mismatch": [
            3.762320013038613e-8,
            0.000028995950789577034,
            0.0019454513124839976,
            0.0377805509583764,
            0.011804725963285039,
            0.4358876725282746
          ],
          "actual_ruled_jets_mismatch": [
            2.53904094889464e-8,
            0.0003527174762743819,
            0.00017751404460512567,
            0.7297689100714007,
            0.20580982774055917,
            0.02041398974266368
          ],
          "position": {
            "name": "exact-ruled-physical-six-jets-0-3.npz",
            "bytes": 556729,
            "sha256": "eb80eb281c934de3454104ce3fe5419f2acc2f013c6bf5a04f99cb8640168f42"
          }
        },
        {
          "s": 0.0078125,
          "regular": true,
          "min_j": 0.2300529674193062,
          "min_material_derivative": 0.3831570316688003,
          "true_maximum_principal_sample": 4.000499591427949,
          "worst_label": 974,
          "requested_s": [
            1,
            128
          ],
          "native_generator_coordinate_difference": 0,
          "same_generators_six_jet_reading_difference": [
            4.47545209131181e-16,
            0,
            0,
            0,
            0,
            0
          ],
          "actual_angular_X_six_jets_mismatch": [
            8.735992529426176e-7,
            0.0007692897833904827,
            0.0003510589597954373,
            0.4893483003837033,
            0.39187028921017314,
            0.19418279228873245
          ],
          "actual_radial_X_six_jets_mismatch": [
            8.736369589321435e-7,
            0.0007690352053445035,
            0.0021901029705726415,
            0.48880669888610817,
            0.39186215791632867,
            0.5775194154104092
          ],
          "actual_ruled_jets_mismatch": [
            2.0245362483379963e-7,
            0.004934268989382578,
            0.0031073916243697574,
            3.594346151816935,
            2.285576204352644,
            1.1927508618399867
          ],
          "position": {
            "name": "exact-ruled-physical-six-jets-0-6.npz",
            "bytes": 560197,
            "sha256": "f30770997429e9c3f31cd914cded6913f9b3f29c3aa58001215898ff49256545"
          }
        },
        {
          "s": 0.015625,
          "min_j": -0.1561475364021757,
          "regular": false,
          "requested_s": [
            1,
            64
          ]
        }
      ]
    },
    {
      "kind": "TRUE_CONICAL_COVER",
      "level": 0,
      "data": {
        "all_cells_regular": true,
        "bits": 112,
        "quarter_count": 1024,
        "taylor_order": 4,
        "p0": "[1.0269 +/- 6.28e-5]",
        "v": "[0.168882246783599734414025218390642 +/- 4.68e-34]",
        "entrance_chord_lower": {
          "numerator": "2777052468904720104934295689531969501632988",
          "power_of_ten": -42,
          "display_lower": 2.77705246890472
        },
        "tangent_norm_lower": {
          "numerator": "9975461773574352264404296875000000000000000",
          "power_of_ten": -43,
          "display_lower": 0.9975461773574351
        },
        "cut_angular_curvature_lower": {
          "numerator": "3149105645716190338134765625000000000000000",
          "power_of_ten": -43,
          "display_lower": 0.314910564571619
        },
        "analytic_inner_width_exists": true,
        "inner_width_quantified": false,
        "widths": [
          {
            "width": [
              0,
              1
            ],
            "all_time_all_angle_immersed": false,
            "whole_strip_embedded": false,
            "relative_Gram_exact_identity_on_regular_strip": false,
            "all_interval_j_lower": {
              "finite": false,
              "display_lower": null
            },
            "all_principal_radius_lower": {
              "finite": false,
              "display_lower": null
            },
            "star_lower": {
              "finite": false,
              "display_lower": null
            },
            "radial_normal_lower": {
              "finite": false,
              "display_lower": null
            },
            "azimuth_degree_lower": {
              "finite": false,
              "display_lower": null
            },
            "first_proved_focal_tag": null,
            "first_proved_too_thin_tag": null,
            "sample_tag_denominator": 4096,
            "global_normal_tube_certified": false
          },
          {
            "width": [
              1,
              4096
            ],
            "all_time_all_angle_immersed": false,
            "whole_strip_embedded": false,
            "relative_Gram_exact_identity_on_regular_strip": false,
            "all_interval_j_lower": {
              "finite": false,
              "display_lower": null
            },
            "all_principal_radius_lower": {
              "finite": false,
              "display_lower": null
            },
            "star_lower": {
              "finite": false,
              "display_lower": null
            },
            "radial_normal_lower": {
              "finite": false,
              "display_lower": null
            },
            "azimuth_degree_lower": {
              "finite": false,
              "display_lower": null
            },
            "first_proved_focal_tag": null,
            "first_proved_too_thin_tag": null,
            "sample_tag_denominator": 4096,
            "global_normal_tube_certified": false
          },
          {
            "width": [
              1,
              2048
            ],
            "all_time_all_angle_immersed": false,
            "whole_strip_embedded": false,
            "relative_Gram_exact_identity_on_regular_strip": false,
            "all_interval_j_lower": {
              "finite": false,
              "display_lower": null
            },
            "all_principal_radius_lower": {
              "finite": false,
              "display_lower": null
            },
            "star_lower": {
              "finite": false,
              "display_lower": null
            },
            "radial_normal_lower": {
              "finite": false,
              "display_lower": null
            },
            "azimuth_degree_lower": {
              "finite": false,
              "display_lower": null
            },
            "first_proved_focal_tag": null,
            "first_proved_too_thin_tag": null,
            "sample_tag_denominator": 4096,
            "global_normal_tube_certified": false
          },
          {
            "width": [
              1,
              1024
            ],
            "all_time_all_angle_immersed": false,
            "whole_strip_embedded": false,
            "relative_Gram_exact_identity_on_regular_strip": false,
            "all_interval_j_lower": {
              "finite": false,
              "display_lower": null
            },
            "all_principal_radius_lower": {
              "finite": false,
              "display_lower": null
            },
            "star_lower": {
              "finite": false,
              "display_lower": null
            },
            "radial_normal_lower": {
              "finite": false,
              "display_lower": null
            },
            "azimuth_degree_lower": {
              "finite": false,
              "display_lower": null
            },
            "first_proved_focal_tag": null,
            "first_proved_too_thin_tag": null,
            "sample_tag_denominator": 4096,
            "global_normal_tube_certified": false
          },
          {
            "width": [
              1,
              512
            ],
            "all_time_all_angle_immersed": false,
            "whole_strip_embedded": false,
            "relative_Gram_exact_identity_on_regular_strip": false,
            "all_interval_j_lower": {
              "finite": false,
              "display_lower": null
            },
            "all_principal_radius_lower": {
              "finite": false,
              "display_lower": null
            },
            "star_lower": {
              "finite": false,
              "display_lower": null
            },
            "radial_normal_lower": {
              "finite": false,
              "display_lower": null
            },
            "azimuth_degree_lower": {
              "finite": false,
              "display_lower": null
            },
            "first_proved_focal_tag": null,
            "first_proved_too_thin_tag": null,
            "sample_tag_denominator": 4096,
            "global_normal_tube_certified": false
          },
          {
            "width": [
              1,
              256
            ],
            "all_time_all_angle_immersed": false,
            "whole_strip_embedded": false,
            "relative_Gram_exact_identity_on_regular_strip": false,
            "all_interval_j_lower": {
              "finite": false,
              "display_lower": null
            },
            "all_principal_radius_lower": {
              "finite": false,
              "display_lower": null
            },
            "star_lower": {
              "finite": false,
              "display_lower": null
            },
            "radial_normal_lower": {
              "finite": false,
              "display_lower": null
            },
            "azimuth_degree_lower": {
              "finite": false,
              "display_lower": null
            },
            "first_proved_focal_tag": null,
            "first_proved_too_thin_tag": null,
            "sample_tag_denominator": 4096,
            "global_normal_tube_certified": false
          },
          {
            "width": [
              1,
              128
            ],
            "all_time_all_angle_immersed": false,
            "whole_strip_embedded": false,
            "relative_Gram_exact_identity_on_regular_strip": false,
            "all_interval_j_lower": {
              "finite": false,
              "display_lower": null
            },
            "all_principal_radius_lower": {
              "finite": false,
              "display_lower": null
            },
            "star_lower": {
              "finite": false,
              "display_lower": null
            },
            "radial_normal_lower": {
              "finite": false,
              "display_lower": null
            },
            "azimuth_degree_lower": {
              "finite": false,
              "display_lower": null
            },
            "first_proved_focal_tag": null,
            "first_proved_too_thin_tag": 1005,
            "sample_tag_denominator": 4096,
            "global_normal_tube_certified": false
          },
          {
            "width": [
              9,
              1024
            ],
            "all_time_all_angle_immersed": false,
            "whole_strip_embedded": false,
            "relative_Gram_exact_identity_on_regular_strip": false,
            "all_interval_j_lower": {
              "finite": false,
              "display_lower": null
            },
            "all_principal_radius_lower": {
              "finite": false,
              "display_lower": null
            },
            "star_lower": {
              "finite": false,
              "display_lower": null
            },
            "radial_normal_lower": {
              "finite": false,
              "display_lower": null
            },
            "azimuth_degree_lower": {
              "finite": false,
              "display_lower": null
            },
            "first_proved_focal_tag": null,
            "first_proved_too_thin_tag": 1004,
            "sample_tag_denominator": 4096,
            "global_normal_tube_certified": false
          },
          {
            "width": [
              5,
              512
            ],
            "all_time_all_angle_immersed": false,
            "whole_strip_embedded": false,
            "relative_Gram_exact_identity_on_regular_strip": false,
            "all_interval_j_lower": {
              "finite": false,
              "display_lower": null
            },
            "all_principal_radius_lower": {
              "finite": false,
              "display_lower": null
            },
            "star_lower": {
              "finite": false,
              "display_lower": null
            },
            "radial_normal_lower": {
              "finite": false,
              "display_lower": null
            },
            "azimuth_degree_lower": {
              "finite": false,
              "display_lower": null
            },
            "first_proved_focal_tag": null,
            "first_proved_too_thin_tag": 1003,
            "sample_tag_denominator": 4096,
            "global_normal_tube_certified": false
          },
          {
            "width": [
              11,
              1024
            ],
            "all_time_all_angle_immersed": false,
            "whole_strip_embedded": false,
            "relative_Gram_exact_identity_on_regular_strip": false,
            "all_interval_j_lower": {
              "finite": false,
              "display_lower": null
            },
            "all_principal_radius_lower": {
              "finite": false,
              "display_lower": null
            },
            "star_lower": {
              "finite": false,
              "display_lower": null
            },
            "radial_normal_lower": {
              "finite": false,
              "display_lower": null
            },
            "azimuth_degree_lower": {
              "finite": false,
              "display_lower": null
            },
            "first_proved_focal_tag": null,
            "first_proved_too_thin_tag": 1003,
            "sample_tag_denominator": 4096,
            "global_normal_tube_certified": false
          },
          {
            "width": [
              3,
              256
            ],
            "all_time_all_angle_immersed": false,
            "whole_strip_embedded": false,
            "relative_Gram_exact_identity_on_regular_strip": false,
            "all_interval_j_lower": {
              "finite": false,
              "display_lower": null
            },
            "all_principal_radius_lower": {
              "finite": false,
              "display_lower": null
            },
            "star_lower": {
              "finite": false,
              "display_lower": null
            },
            "radial_normal_lower": {
              "finite": false,
              "display_lower": null
            },
            "azimuth_degree_lower": {
              "finite": false,
              "display_lower": null
            },
            "first_proved_focal_tag": null,
            "first_proved_too_thin_tag": 1002,
            "sample_tag_denominator": 4096,
            "global_normal_tube_certified": false
          },
          {
            "width": [
              1,
              64
            ],
            "all_time_all_angle_immersed": false,
            "whole_strip_embedded": false,
            "relative_Gram_exact_identity_on_regular_strip": false,
            "all_interval_j_lower": {
              "finite": false,
              "display_lower": null
            },
            "all_principal_radius_lower": {
              "finite": false,
              "display_lower": null
            },
            "star_lower": {
              "finite": false,
              "display_lower": null
            },
            "radial_normal_lower": {
              "finite": false,
              "display_lower": null
            },
            "azimuth_degree_lower": {
              "finite": false,
              "display_lower": null
            },
            "first_proved_focal_tag": 1005,
            "first_proved_too_thin_tag": 1002,
            "sample_tag_denominator": 4096,
            "global_normal_tube_certified": false
          }
        ]
      }
    },
    {
      "kind": "TRUE_CONICAL_COVER",
      "level": 0,
      "data": {
        "all_cells_regular": true,
        "bits": 144,
        "quarter_count": 2048,
        "taylor_order": 4,
        "p0": "[1.0269 +/- 4.15e-5]",
        "v": "[0.168882246783599734414025218390641834296857 +/- 4.94e-44]",
        "entrance_chord_lower": {
          "numerator": "2778429218881703249825507326545910274072944",
          "power_of_ten": -42,
          "display_lower": 2.778429218881703
        },
        "tangent_norm_lower": {
          "numerator": "9987753443419933319091796875000000000000000",
          "power_of_ten": -43,
          "display_lower": 0.9987753443419932
        },
        "cut_angular_curvature_lower": {
          "numerator": "3151430562138557434082031250000000000000000",
          "power_of_ten": -43,
          "display_lower": 0.3151430562138557
        },
        "analytic_inner_width_exists": true,
        "inner_width_quantified": false,
        "widths": [
          {
            "width": [
              0,
              1
            ],
            "all_time_all_angle_immersed": false,
            "whole_strip_embedded": false,
            "relative_Gram_exact_identity_on_regular_strip": false,
            "all_interval_j_lower": {
              "finite": false,
              "display_lower": null
            },
            "all_principal_radius_lower": {
              "finite": false,
              "display_lower": null
            },
            "star_lower": {
              "finite": false,
              "display_lower": null
            },
            "radial_normal_lower": {
              "finite": false,
              "display_lower": null
            },
            "azimuth_degree_lower": {
              "finite": false,
              "display_lower": null
            },
            "first_proved_focal_tag": null,
            "first_proved_too_thin_tag": null,
            "sample_tag_denominator": 8192,
            "global_normal_tube_certified": false
          },
          {
            "width": [
              1,
              4096
            ],
            "all_time_all_angle_immersed": false,
            "whole_strip_embedded": false,
            "relative_Gram_exact_identity_on_regular_strip": false,
            "all_interval_j_lower": {
              "finite": false,
              "display_lower": null
            },
            "all_principal_radius_lower": {
              "finite": false,
              "display_lower": null
            },
            "star_lower": {
              "finite": false,
              "display_lower": null
            },
            "radial_normal_lower": {
              "finite": false,
              "display_lower": null
            },
            "azimuth_degree_lower": {
              "finite": false,
              "display_lower": null
            },
            "first_proved_focal_tag": null,
            "first_proved_too_thin_tag": null,
            "sample_tag_denominator": 8192,
            "global_normal_tube_certified": false
          },
          {
            "width": [
              1,
              2048
            ],
            "all_time_all_angle_immersed": false,
            "whole_strip_embedded": false,
            "relative_Gram_exact_identity_on_regular_strip": false,
            "all_interval_j_lower": {
              "finite": false,
              "display_lower": null
            },
            "all_principal_radius_lower": {
              "finite": false,
              "display_lower": null
            },
            "star_lower": {
              "finite": false,
              "display_lower": null
            },
            "radial_normal_lower": {
              "finite": false,
              "display_lower": null
            },
            "azimuth_degree_lower": {
              "finite": false,
              "display_lower": null
            },
            "first_proved_focal_tag": null,
            "first_proved_too_thin_tag": null,
            "sample_tag_denominator": 8192,
            "global_normal_tube_certified": false
          },
          {
            "width": [
              1,
              1024
            ],
            "all_time_all_angle_immersed": false,
            "whole_strip_embedded": false,
            "relative_Gram_exact_identity_on_regular_strip": false,
            "all_interval_j_lower": {
              "finite": false,
              "display_lower": null
            },
            "all_principal_radius_lower": {
              "finite": false,
              "display_lower": null
            },
            "star_lower": {
              "finite": false,
              "display_lower": null
            },
            "radial_normal_lower": {
              "finite": false,
              "display_lower": null
            },
            "azimuth_degree_lower": {
              "finite": false,
              "display_lower": null
            },
            "first_proved_focal_tag": null,
            "first_proved_too_thin_tag": null,
            "sample_tag_denominator": 8192,
            "global_normal_tube_certified": false
          },
          {
            "width": [
              1,
              512
            ],
            "all_time_all_angle_immersed": false,
            "whole_strip_embedded": false,
            "relative_Gram_exact_identity_on_regular_strip": false,
            "all_interval_j_lower": {
              "finite": false,
              "display_lower": null
            },
            "all_principal_radius_lower": {
              "finite": false,
              "display_lower": null
            },
            "star_lower": {
              "finite": false,
              "display_lower": null
            },
            "radial_normal_lower": {
              "finite": false,
              "display_lower": null
            },
            "azimuth_degree_lower": {
              "finite": false,
              "display_lower": null
            },
            "first_proved_focal_tag": null,
            "first_proved_too_thin_tag": null,
            "sample_tag_denominator": 8192,
            "global_normal_tube_certified": false
          },
          {
            "width": [
              1,
              256
            ],
            "all_time_all_angle_immersed": false,
            "whole_strip_embedded": false,
            "relative_Gram_exact_identity_on_regular_strip": false,
            "all_interval_j_lower": {
              "finite": false,
              "display_lower": null
            },
            "all_principal_radius_lower": {
              "finite": false,
              "display_lower": null
            },
            "star_lower": {
              "finite": false,
              "display_lower": null
            },
            "radial_normal_lower": {
              "finite": false,
              "display_lower": null
            },
            "azimuth_degree_lower": {
              "finite": false,
              "display_lower": null
            },
            "first_proved_focal_tag": null,
            "first_proved_too_thin_tag": null,
            "sample_tag_denominator": 8192,
            "global_normal_tube_certified": false
          },
          {
            "width": [
              1,
              128
            ],
            "all_time_all_angle_immersed": false,
            "whole_strip_embedded": false,
            "relative_Gram_exact_identity_on_regular_strip": false,
            "all_interval_j_lower": {
              "finite": false,
              "display_lower": null
            },
            "all_principal_radius_lower": {
              "finite": false,
              "display_lower": null
            },
            "star_lower": {
              "finite": false,
              "display_lower": null
            },
            "radial_normal_lower": {
              "finite": false,
              "display_lower": null
            },
            "azimuth_degree_lower": {
              "finite": false,
              "display_lower": null
            },
            "first_proved_focal_tag": null,
            "first_proved_too_thin_tag": 2009,
            "sample_tag_denominator": 8192,
            "global_normal_tube_certified": false
          },
          {
            "width": [
              9,
              1024
            ],
            "all_time_all_angle_immersed": false,
            "whole_strip_embedded": false,
            "relative_Gram_exact_identity_on_regular_strip": false,
            "all_interval_j_lower": {
              "finite": false,
              "display_lower": null
            },
            "all_principal_radius_lower": {
              "finite": false,
              "display_lower": null
            },
            "star_lower": {
              "finite": false,
              "display_lower": null
            },
            "radial_normal_lower": {
              "finite": false,
              "display_lower": null
            },
            "azimuth_degree_lower": {
              "finite": false,
              "display_lower": null
            },
            "first_proved_focal_tag": null,
            "first_proved_too_thin_tag": 2007,
            "sample_tag_denominator": 8192,
            "global_normal_tube_certified": false
          },
          {
            "width": [
              5,
              512
            ],
            "all_time_all_angle_immersed": false,
            "whole_strip_embedded": false,
            "relative_Gram_exact_identity_on_regular_strip": false,
            "all_interval_j_lower": {
              "finite": false,
              "display_lower": null
            },
            "all_principal_radius_lower": {
              "finite": false,
              "display_lower": null
            },
            "star_lower": {
              "finite": false,
              "display_lower": null
            },
            "radial_normal_lower": {
              "finite": false,
              "display_lower": null
            },
            "azimuth_degree_lower": {
              "finite": false,
              "display_lower": null
            },
            "first_proved_focal_tag": null,
            "first_proved_too_thin_tag": 2006,
            "sample_tag_denominator": 8192,
            "global_normal_tube_certified": false
          },
          {
            "width": [
              11,
              1024
            ],
            "all_time_all_angle_immersed": false,
            "whole_strip_embedded": false,
            "relative_Gram_exact_identity_on_regular_strip": false,
            "all_interval_j_lower": {
              "finite": false,
              "display_lower": null
            },
            "all_principal_radius_lower": {
              "finite": false,
              "display_lower": null
            },
            "star_lower": {
              "finite": false,
              "display_lower": null
            },
            "radial_normal_lower": {
              "finite": false,
              "display_lower": null
            },
            "azimuth_degree_lower": {
              "finite": false,
              "display_lower": null
            },
            "first_proved_focal_tag": null,
            "first_proved_too_thin_tag": 2005,
            "sample_tag_denominator": 8192,
            "global_normal_tube_certified": false
          },
          {
            "width": [
              3,
              256
            ],
            "all_time_all_angle_immersed": false,
            "whole_strip_embedded": false,
            "relative_Gram_exact_identity_on_regular_strip": false,
            "all_interval_j_lower": {
              "finite": false,
              "display_lower": null
            },
            "all_principal_radius_lower": {
              "finite": false,
              "display_lower": null
            },
            "star_lower": {
              "finite": false,
              "display_lower": null
            },
            "radial_normal_lower": {
              "finite": false,
              "display_lower": null
            },
            "azimuth_degree_lower": {
              "finite": false,
              "display_lower": null
            },
            "first_proved_focal_tag": null,
            "first_proved_too_thin_tag": 2004,
            "sample_tag_denominator": 8192,
            "global_normal_tube_certified": false
          },
          {
            "width": [
              1,
              64
            ],
            "all_time_all_angle_immersed": false,
            "whole_strip_embedded": false,
            "relative_Gram_exact_identity_on_regular_strip": false,
            "all_interval_j_lower": {
              "finite": false,
              "display_lower": null
            },
            "all_principal_radius_lower": {
              "finite": false,
              "display_lower": null
            },
            "star_lower": {
              "finite": false,
              "display_lower": null
            },
            "radial_normal_lower": {
              "finite": false,
              "display_lower": null
            },
            "azimuth_degree_lower": {
              "finite": false,
              "display_lower": null
            },
            "first_proved_focal_tag": 2009,
            "first_proved_too_thin_tag": 2003,
            "sample_tag_denominator": 8192,
            "global_normal_tube_certified": false
          }
        ]
      }
    },
    {
      "kind": "CORRECTED_RULED_JETS",
      "level": 1,
      "multiplier": 4,
      "data": [
        {
          "s": 0,
          "regular": true,
          "min_j": 0.41739010300489315,
          "min_material_derivative": 0.9999999999999989,
          "true_maximum_principal_sample": 3.137089385444054,
          "worst_label": 235,
          "requested_s": [
            0,
            1
          ],
          "native_generator_coordinate_difference": 0,
          "same_generators_six_jet_reading_difference": [
            4.449557262054371e-16,
            1.424016739897208e-15,
            3.376789744267131e-16,
            1.9400088834912782e-13,
            4.607111201216822e-14,
            3.0848671026814444e-15
          ],
          "actual_angular_X_six_jets_mismatch": [
            2.8177806590507563e-11,
            7.652865261023651e-7,
            3.227297317656776e-15,
            0.001451345591477727,
            0.0005142005316920418,
            9.435401558086924e-8
          ],
          "actual_radial_X_six_jets_mismatch": [
            5.333040939077522e-11,
            7.652690668552327e-7,
            0.0000527197935348383,
            0.0014511932061914065,
            0.000583774453253326,
            0.019131622172718445
          ],
          "actual_ruled_jets_mismatch": [
            2.8177806590507563e-11,
            7.65286526211052e-7,
            3.227297317656776e-15,
            0.002799975151756511,
            0.0009186851970022805,
            9.435401558086924e-8
          ],
          "position": {
            "name": "exact-ruled-physical-six-jets-1-0.npz",
            "bytes": 1277176,
            "sha256": "a05329e8fdd18c2f298148c7faab6193ffcadc2e7ca87942ec26c3162845ebfb"
          }
        },
        {
          "s": 0.0009765625,
          "regular": true,
          "min_j": 0.4166545314841809,
          "min_material_derivative": 0.9206238725626418,
          "true_maximum_principal_sample": 3.136585948204827,
          "worst_label": 235,
          "requested_s": [
            1,
            1024
          ],
          "native_generator_coordinate_difference": 8.881784197001252e-16,
          "same_generators_six_jet_reading_difference": [
            4.449557262054371e-16,
            1.4255838893471057e-15,
            3.510833469606887e-16,
            1.7890974977364506e-13,
            3.809590011952236e-14,
            4.299592886405434e-15
          ],
          "actual_angular_X_six_jets_mismatch": [
            1.1928166604380379e-9,
            0.0000013157730233652707,
            5.230846712720706e-7,
            0.0019488257874847286,
            0.0008155698261088884,
            0.00035928064967557643
          ],
          "actual_radial_X_six_jets_mismatch": [
            1.2020577108766347e-9,
            0.000001315792250890223,
            0.00003143533646143548,
            0.00195083256885164,
            0.000819250229725629,
            0.013537390785349417
          ],
          "actual_ruled_jets_mismatch": [
            7.695386277167195e-10,
            0.0000015148361435544921,
            9.740748682829613e-7,
            0.0030878115068051705,
            0.0011123800971986671,
            0.0003115413925786251
          ],
          "position": {
            "name": "exact-ruled-physical-six-jets-1-3.npz",
            "bytes": 1292460,
            "sha256": "8ac49fb3f270932ef3513e287753d66815effc0a7a3f92bbd95e59441e08d2a1"
          }
        },
        {
          "s": 0.0078125,
          "regular": true,
          "min_j": 0.20740410575329155,
          "min_material_derivative": 0.36798466851472855,
          "true_maximum_principal_sample": 4.55036103231683,
          "worst_label": 5730,
          "requested_s": [
            1,
            128
          ],
          "native_generator_coordinate_difference": 8.881784197001252e-16,
          "same_generators_six_jet_reading_difference": [
            1.1779168392484991e-15,
            1.4475480705703521e-15,
            4.002966042486721e-16,
            6.657571612605681e-13,
            3.4968676823729443e-13,
            1.7798807538070085e-13
          ],
          "actual_angular_X_six_jets_mismatch": [
            1.1235521072380032e-7,
            0.0001482960925200482,
            0.00007403269930445202,
            0.331177847704293,
            0.13218420532321884,
            0.07619858280449009
          ],
          "actual_radial_X_six_jets_mismatch": [
            1.1235896498623934e-7,
            0.00014827674468026637,
            0.00007405038837079071,
            0.3305885965882353,
            0.1321800951817929,
            0.07620062178589243
          ],
          "actual_ruled_jets_mismatch": [
            5.995208701085313e-9,
            0.000027780784497598158,
            0.000019380276150534525,
            0.022111116420404416,
            0.010738926826955656,
            0.008448759746354393
          ],
          "position": {
            "name": "exact-ruled-physical-six-jets-1-6.npz",
            "bytes": 1298426,
            "sha256": "0b31c6e03bd6804310dadbef1b63b264630643776fcaf2298cfde72152ddbdf4"
          }
        },
        {
          "s": 0.015625,
          "min_j": -0.15480957149684638,
          "regular": false,
          "requested_s": [
            1,
            64
          ]
        }
      ]
    },
    {
      "kind": "TRUE_CONICAL_COVER",
      "level": 1,
      "data": {
        "all_cells_regular": true,
        "bits": 112,
        "quarter_count": 1024,
        "taylor_order": 4,
        "p0": "[1.0269 +/- 6.28e-5]",
        "v": "[0.168882246783599734414025218390642 +/- 4.68e-34]",
        "entrance_chord_lower": {
          "numerator": "2777052465430445773004552352358777982131749",
          "power_of_ten": -42,
          "display_lower": 2.777052465430445
        },
        "tangent_norm_lower": {
          "numerator": "9975455421954393386840820312500000000000000",
          "power_of_ten": -43,
          "display_lower": 0.9975455421954392
        },
        "cut_angular_curvature_lower": {
          "numerator": "3177207540720701217651367187500000000000000",
          "power_of_ten": -43,
          "display_lower": 0.31772075407207007
        },
        "analytic_inner_width_exists": true,
        "inner_width_quantified": false,
        "widths": [
          {
            "width": [
              0,
              1
            ],
            "all_time_all_angle_immersed": false,
            "whole_strip_embedded": false,
            "relative_Gram_exact_identity_on_regular_strip": false,
            "all_interval_j_lower": {
              "finite": false,
              "display_lower": null
            },
            "all_principal_radius_lower": {
              "finite": false,
              "display_lower": null
            },
            "star_lower": {
              "finite": false,
              "display_lower": null
            },
            "radial_normal_lower": {
              "finite": false,
              "display_lower": null
            },
            "azimuth_degree_lower": {
              "finite": false,
              "display_lower": null
            },
            "first_proved_focal_tag": null,
            "first_proved_too_thin_tag": null,
            "sample_tag_denominator": 4096,
            "global_normal_tube_certified": false
          },
          {
            "width": [
              1,
              4096
            ],
            "all_time_all_angle_immersed": false,
            "whole_strip_embedded": false,
            "relative_Gram_exact_identity_on_regular_strip": false,
            "all_interval_j_lower": {
              "finite": false,
              "display_lower": null
            },
            "all_principal_radius_lower": {
              "finite": false,
              "display_lower": null
            },
            "star_lower": {
              "finite": false,
              "display_lower": null
            },
            "radial_normal_lower": {
              "finite": false,
              "display_lower": null
            },
            "azimuth_degree_lower": {
              "finite": false,
              "display_lower": null
            },
            "first_proved_focal_tag": null,
            "first_proved_too_thin_tag": null,
            "sample_tag_denominator": 4096,
            "global_normal_tube_certified": false
          },
          {
            "width": [
              1,
              2048
            ],
            "all_time_all_angle_immersed": false,
            "whole_strip_embedded": false,
            "relative_Gram_exact_identity_on_regular_strip": false,
            "all_interval_j_lower": {
              "finite": false,
              "display_lower": null
            },
            "all_principal_radius_lower": {
              "finite": false,
              "display_lower": null
            },
            "star_lower": {
              "finite": false,
              "display_lower": null
            },
            "radial_normal_lower": {
              "finite": false,
              "display_lower": null
            },
            "azimuth_degree_lower": {
              "finite": false,
              "display_lower": null
            },
            "first_proved_focal_tag": null,
            "first_proved_too_thin_tag": null,
            "sample_tag_denominator": 4096,
            "global_normal_tube_certified": false
          },
          {
            "width": [
              1,
              1024
            ],
            "all_time_all_angle_immersed": false,
            "whole_strip_embedded": false,
            "relative_Gram_exact_identity_on_regular_strip": false,
            "all_interval_j_lower": {
              "finite": false,
              "display_lower": null
            },
            "all_principal_radius_lower": {
              "finite": false,
              "display_lower": null
            },
            "star_lower": {
              "finite": false,
              "display_lower": null
            },
            "radial_normal_lower": {
              "finite": false,
              "display_lower": null
            },
            "azimuth_degree_lower": {
              "finite": false,
              "display_lower": null
            },
            "first_proved_focal_tag": null,
            "first_proved_too_thin_tag": null,
            "sample_tag_denominator": 4096,
            "global_normal_tube_certified": false
          },
          {
            "width": [
              1,
              512
            ],
            "all_time_all_angle_immersed": false,
            "whole_strip_embedded": false,
            "relative_Gram_exact_identity_on_regular_strip": false,
            "all_interval_j_lower": {
              "finite": false,
              "display_lower": null
            },
            "all_principal_radius_lower": {
              "finite": false,
              "display_lower": null
            },
            "star_lower": {
              "finite": false,
              "display_lower": null
            },
            "radial_normal_lower": {
              "finite": false,
              "display_lower": null
            },
            "azimuth_degree_lower": {
              "finite": false,
              "display_lower": null
            },
            "first_proved_focal_tag": null,
            "first_proved_too_thin_tag": null,
            "sample_tag_denominator": 4096,
            "global_normal_tube_certified": false
          },
          {
            "width": [
              1,
              256
            ],
            "all_time_all_angle_immersed": false,
            "whole_strip_embedded": false,
            "relative_Gram_exact_identity_on_regular_strip": false,
            "all_interval_j_lower": {
              "finite": false,
              "display_lower": null
            },
            "all_principal_radius_lower": {
              "finite": false,
              "display_lower": null
            },
            "star_lower": {
              "finite": false,
              "display_lower": null
            },
            "radial_normal_lower": {
              "finite": false,
              "display_lower": null
            },
            "azimuth_degree_lower": {
              "finite": false,
              "display_lower": null
            },
            "first_proved_focal_tag": null,
            "first_proved_too_thin_tag": null,
            "sample_tag_denominator": 4096,
            "global_normal_tube_certified": false
          },
          {
            "width": [
              1,
              128
            ],
            "all_time_all_angle_immersed": false,
            "whole_strip_embedded": false,
            "relative_Gram_exact_identity_on_regular_strip": false,
            "all_interval_j_lower": {
              "finite": false,
              "display_lower": null
            },
            "all_principal_radius_lower": {
              "finite": false,
              "display_lower": null
            },
            "star_lower": {
              "finite": false,
              "display_lower": null
            },
            "radial_normal_lower": {
              "finite": false,
              "display_lower": null
            },
            "azimuth_degree_lower": {
              "finite": false,
              "display_lower": null
            },
            "first_proved_focal_tag": null,
            "first_proved_too_thin_tag": 1005,
            "sample_tag_denominator": 4096,
            "global_normal_tube_certified": false
          },
          {
            "width": [
              9,
              1024
            ],
            "all_time_all_angle_immersed": false,
            "whole_strip_embedded": false,
            "relative_Gram_exact_identity_on_regular_strip": false,
            "all_interval_j_lower": {
              "finite": false,
              "display_lower": null
            },
            "all_principal_radius_lower": {
              "finite": false,
              "display_lower": null
            },
            "star_lower": {
              "finite": false,
              "display_lower": null
            },
            "radial_normal_lower": {
              "finite": false,
              "display_lower": null
            },
            "azimuth_degree_lower": {
              "finite": false,
              "display_lower": null
            },
            "first_proved_focal_tag": null,
            "first_proved_too_thin_tag": 1005,
            "sample_tag_denominator": 4096,
            "global_normal_tube_certified": false
          },
          {
            "width": [
              5,
              512
            ],
            "all_time_all_angle_immersed": false,
            "whole_strip_embedded": false,
            "relative_Gram_exact_identity_on_regular_strip": false,
            "all_interval_j_lower": {
              "finite": false,
              "display_lower": null
            },
            "all_principal_radius_lower": {
              "finite": false,
              "display_lower": null
            },
            "star_lower": {
              "finite": false,
              "display_lower": null
            },
            "radial_normal_lower": {
              "finite": false,
              "display_lower": null
            },
            "azimuth_degree_lower": {
              "finite": false,
              "display_lower": null
            },
            "first_proved_focal_tag": null,
            "first_proved_too_thin_tag": 1004,
            "sample_tag_denominator": 4096,
            "global_normal_tube_certified": false
          },
          {
            "width": [
              11,
              1024
            ],
            "all_time_all_angle_immersed": false,
            "whole_strip_embedded": false,
            "relative_Gram_exact_identity_on_regular_strip": false,
            "all_interval_j_lower": {
              "finite": false,
              "display_lower": null
            },
            "all_principal_radius_lower": {
              "finite": false,
              "display_lower": null
            },
            "star_lower": {
              "finite": false,
              "display_lower": null
            },
            "radial_normal_lower": {
              "finite": false,
              "display_lower": null
            },
            "azimuth_degree_lower": {
              "finite": false,
              "display_lower": null
            },
            "first_proved_focal_tag": null,
            "first_proved_too_thin_tag": 1004,
            "sample_tag_denominator": 4096,
            "global_normal_tube_certified": false
          },
          {
            "width": [
              3,
              256
            ],
            "all_time_all_angle_immersed": false,
            "whole_strip_embedded": false,
            "relative_Gram_exact_identity_on_regular_strip": false,
            "all_interval_j_lower": {
              "finite": false,
              "display_lower": null
            },
            "all_principal_radius_lower": {
              "finite": false,
              "display_lower": null
            },
            "star_lower": {
              "finite": false,
              "display_lower": null
            },
            "radial_normal_lower": {
              "finite": false,
              "display_lower": null
            },
            "azimuth_degree_lower": {
              "finite": false,
              "display_lower": null
            },
            "first_proved_focal_tag": null,
            "first_proved_too_thin_tag": 1003,
            "sample_tag_denominator": 4096,
            "global_normal_tube_certified": false
          },
          {
            "width": [
              1,
              64
            ],
            "all_time_all_angle_immersed": false,
            "whole_strip_embedded": false,
            "relative_Gram_exact_identity_on_regular_strip": false,
            "all_interval_j_lower": {
              "finite": false,
              "display_lower": null
            },
            "all_principal_radius_lower": {
              "finite": false,
              "display_lower": null
            },
            "star_lower": {
              "finite": false,
              "display_lower": null
            },
            "radial_normal_lower": {
              "finite": false,
              "display_lower": null
            },
            "azimuth_degree_lower": {
              "finite": false,
              "display_lower": null
            },
            "first_proved_focal_tag": 1005,
            "first_proved_too_thin_tag": 1002,
            "sample_tag_denominator": 4096,
            "global_normal_tube_certified": false
          }
        ]
      }
    },
    {
      "kind": "TRUE_CONICAL_COVER",
      "level": 1,
      "data": {
        "all_cells_regular": true,
        "bits": 144,
        "quarter_count": 2048,
        "taylor_order": 4,
        "p0": "[1.0269 +/- 4.15e-5]",
        "v": "[0.168882246783599734414025218390641834296857 +/- 4.94e-44]",
        "entrance_chord_lower": {
          "numerator": "2778429206420248412035230953515129127557993",
          "power_of_ten": -42,
          "display_lower": 2.778429206420248
        },
        "tangent_norm_lower": {
          "numerator": "9987750435248017311096191406250000000000000",
          "power_of_ten": -43,
          "display_lower": 0.9987750435248016
        },
        "cut_angular_curvature_lower": {
          "numerator": "3179228533990681171417236328125000000000000",
          "power_of_ten": -43,
          "display_lower": 0.31792285339906806
        },
        "analytic_inner_width_exists": true,
        "inner_width_quantified": false,
        "widths": [
          {
            "width": [
              0,
              1
            ],
            "all_time_all_angle_immersed": false,
            "whole_strip_embedded": false,
            "relative_Gram_exact_identity_on_regular_strip": false,
            "all_interval_j_lower": {
              "finite": false,
              "display_lower": null
            },
            "all_principal_radius_lower": {
              "finite": false,
              "display_lower": null
            },
            "star_lower": {
              "finite": false,
              "display_lower": null
            },
            "radial_normal_lower": {
              "finite": false,
              "display_lower": null
            },
            "azimuth_degree_lower": {
              "finite": false,
              "display_lower": null
            },
            "first_proved_focal_tag": null,
            "first_proved_too_thin_tag": null,
            "sample_tag_denominator": 8192,
            "global_normal_tube_certified": false
          },
          {
            "width": [
              1,
              4096
            ],
            "all_time_all_angle_immersed": false,
            "whole_strip_embedded": false,
            "relative_Gram_exact_identity_on_regular_strip": false,
            "all_interval_j_lower": {
              "finite": false,
              "display_lower": null
            },
            "all_principal_radius_lower": {
              "finite": false,
              "display_lower": null
            },
            "star_lower": {
              "finite": false,
              "display_lower": null
            },
            "radial_normal_lower": {
              "finite": false,
              "display_lower": null
            },
            "azimuth_degree_lower": {
              "finite": false,
              "display_lower": null
            },
            "first_proved_focal_tag": null,
            "first_proved_too_thin_tag": null,
            "sample_tag_denominator": 8192,
            "global_normal_tube_certified": false
          },
          {
            "width": [
              1,
              2048
            ],
            "all_time_all_angle_immersed": false,
            "whole_strip_embedded": false,
            "relative_Gram_exact_identity_on_regular_strip": false,
            "all_interval_j_lower": {
              "finite": false,
              "display_lower": null
            },
            "all_principal_radius_lower": {
              "finite": false,
              "display_lower": null
            },
            "star_lower": {
              "finite": false,
              "display_lower": null
            },
            "radial_normal_lower": {
              "finite": false,
              "display_lower": null
            },
            "azimuth_degree_lower": {
              "finite": false,
              "display_lower": null
            },
            "first_proved_focal_tag": null,
            "first_proved_too_thin_tag": null,
            "sample_tag_denominator": 8192,
            "global_normal_tube_certified": false
          },
          {
            "width": [
              1,
              1024
            ],
            "all_time_all_angle_immersed": false,
            "whole_strip_embedded": false,
            "relative_Gram_exact_identity_on_regular_strip": false,
            "all_interval_j_lower": {
              "finite": false,
              "display_lower": null
            },
            "all_principal_radius_lower": {
              "finite": false,
              "display_lower": null
            },
            "star_lower": {
              "finite": false,
              "display_lower": null
            },
            "radial_normal_lower": {
              "finite": false,
              "display_lower": null
            },
            "azimuth_degree_lower": {
              "finite": false,
              "display_lower": null
            },
            "first_proved_focal_tag": null,
            "first_proved_too_thin_tag": null,
            "sample_tag_denominator": 8192,
            "global_normal_tube_certified": false
          },
          {
            "width": [
              1,
              512
            ],
            "all_time_all_angle_immersed": false,
            "whole_strip_embedded": false,
            "relative_Gram_exact_identity_on_regular_strip": false,
            "all_interval_j_lower": {
              "finite": false,
              "display_lower": null
            },
            "all_principal_radius_lower": {
              "finite": false,
              "display_lower": null
            },
            "star_lower": {
              "finite": false,
              "display_lower": null
            },
            "radial_normal_lower": {
              "finite": false,
              "display_lower": null
            },
            "azimuth_degree_lower": {
              "finite": false,
              "display_lower": null
            },
            "first_proved_focal_tag": null,
            "first_proved_too_thin_tag": null,
            "sample_tag_denominator": 8192,
            "global_normal_tube_certified": false
          },
          {
            "width": [
              1,
              256
            ],
            "all_time_all_angle_immersed": false,
            "whole_strip_embedded": false,
            "relative_Gram_exact_identity_on_regular_strip": false,
            "all_interval_j_lower": {
              "finite": false,
              "display_lower": null
            },
            "all_principal_radius_lower": {
              "finite": false,
              "display_lower": null
            },
            "star_lower": {
              "finite": false,
              "display_lower": null
            },
            "radial_normal_lower": {
              "finite": false,
              "display_lower": null
            },
            "azimuth_degree_lower": {
              "finite": false,
              "display_lower": null
            },
            "first_proved_focal_tag": null,
            "first_proved_too_thin_tag": null,
            "sample_tag_denominator": 8192,
            "global_normal_tube_certified": false
          },
          {
            "width": [
              1,
              128
            ],
            "all_time_all_angle_immersed": false,
            "whole_strip_embedded": false,
            "relative_Gram_exact_identity_on_regular_strip": false,
            "all_interval_j_lower": {
              "finite": false,
              "display_lower": null
            },
            "all_principal_radius_lower": {
              "finite": false,
              "display_lower": null
            },
            "star_lower": {
              "finite": false,
              "display_lower": null
            },
            "radial_normal_lower": {
              "finite": false,
              "display_lower": null
            },
            "azimuth_degree_lower": {
              "finite": false,
              "display_lower": null
            },
            "first_proved_focal_tag": null,
            "first_proved_too_thin_tag": 2010,
            "sample_tag_denominator": 8192,
            "global_normal_tube_certified": false
          },
          {
            "width": [
              9,
              1024
            ],
            "all_time_all_angle_immersed": false,
            "whole_strip_embedded": false,
            "relative_Gram_exact_identity_on_regular_strip": false,
            "all_interval_j_lower": {
              "finite": false,
              "display_lower": null
            },
            "all_principal_radius_lower": {
              "finite": false,
              "display_lower": null
            },
            "star_lower": {
              "finite": false,
              "display_lower": null
            },
            "radial_normal_lower": {
              "finite": false,
              "display_lower": null
            },
            "azimuth_degree_lower": {
              "finite": false,
              "display_lower": null
            },
            "first_proved_focal_tag": null,
            "first_proved_too_thin_tag": 2009,
            "sample_tag_denominator": 8192,
            "global_normal_tube_certified": false
          },
          {
            "width": [
              5,
              512
            ],
            "all_time_all_angle_immersed": false,
            "whole_strip_embedded": false,
            "relative_Gram_exact_identity_on_regular_strip": false,
            "all_interval_j_lower": {
              "finite": false,
              "display_lower": null
            },
            "all_principal_radius_lower": {
              "finite": false,
              "display_lower": null
            },
            "star_lower": {
              "finite": false,
              "display_lower": null
            },
            "radial_normal_lower": {
              "finite": false,
              "display_lower": null
            },
            "azimuth_degree_lower": {
              "finite": false,
              "display_lower": null
            },
            "first_proved_focal_tag": null,
            "first_proved_too_thin_tag": 2008,
            "sample_tag_denominator": 8192,
            "global_normal_tube_certified": false
          },
          {
            "width": [
              11,
              1024
            ],
            "all_time_all_angle_immersed": false,
            "whole_strip_embedded": false,
            "relative_Gram_exact_identity_on_regular_strip": false,
            "all_interval_j_lower": {
              "finite": false,
              "display_lower": null
            },
            "all_principal_radius_lower": {
              "finite": false,
              "display_lower": null
            },
            "star_lower": {
              "finite": false,
              "display_lower": null
            },
            "radial_normal_lower": {
              "finite": false,
              "display_lower": null
            },
            "azimuth_degree_lower": {
              "finite": false,
              "display_lower": null
            },
            "first_proved_focal_tag": null,
            "first_proved_too_thin_tag": 2007,
            "sample_tag_denominator": 8192,
            "global_normal_tube_certified": false
          },
          {
            "width": [
              3,
              256
            ],
            "all_time_all_angle_immersed": false,
            "whole_strip_embedded": false,
            "relative_Gram_exact_identity_on_regular_strip": false,
            "all_interval_j_lower": {
              "finite": false,
              "display_lower": null
            },
            "all_principal_radius_lower": {
              "finite": false,
              "display_lower": null
            },
            "star_lower": {
              "finite": false,
              "display_lower": null
            },
            "radial_normal_lower": {
              "finite": false,
              "display_lower": null
            },
            "azimuth_degree_lower": {
              "finite": false,
              "display_lower": null
            },
            "first_proved_focal_tag": null,
            "first_proved_too_thin_tag": 2006,
            "sample_tag_denominator": 8192,
            "global_normal_tube_certified": false
          },
          {
            "width": [
              1,
              64
            ],
            "all_time_all_angle_immersed": false,
            "whole_strip_embedded": false,
            "relative_Gram_exact_identity_on_regular_strip": false,
            "all_interval_j_lower": {
              "finite": false,
              "display_lower": null
            },
            "all_principal_radius_lower": {
              "finite": false,
              "display_lower": null
            },
            "star_lower": {
              "finite": false,
              "display_lower": null
            },
            "radial_normal_lower": {
              "finite": false,
              "display_lower": null
            },
            "azimuth_degree_lower": {
              "finite": false,
              "display_lower": null
            },
            "first_proved_focal_tag": 2010,
            "first_proved_too_thin_tag": 2004,
            "sample_tag_denominator": 8192,
            "global_normal_tube_certified": false
          }
        ]
      }
    }
  ]
}
```
