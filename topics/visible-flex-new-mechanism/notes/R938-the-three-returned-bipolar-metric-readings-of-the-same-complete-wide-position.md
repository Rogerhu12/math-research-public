# R938：旧完整宽腰真实度量的三次整体Green读数已完成

**状态：有限元数值证据；未作连续均匀化误差证。** 首run47061338130/job144097304370已完成全部3个新的标量线性系统，并保存3张Green场。之后wrapper收据中的环境变量名误被模板替换成GITHUB_47061338130，产生KeyError；科学没有失败或回滚。恢复任务只读已存summary及三个字段哈希，0重复Green、0旧物理PDE、0旧位置发展/拟合。

|原持出角数|节点数|恢复梯度近腰log λ角振幅Ω|对应初始g0相位误差读数|对应最优共同g必要误差读数|
|---:|---:|---:|---:|---:|
|64|10177|.3781082684|.4595209543|.1868335187|
|96|20449|.3827845510|.4663620698|.1890890537|
|128|35457|.3831646506|.4669195394|.1892723017|

后两层主峰在H≈−.019的近腰叶，故换整体标号也没有消除这张旧图的明显内在波动。原逐面梯度还出现极端薄三角附近的更大峰，随网格变化，未当作真实连续Ω。所有非极半带的离散H沿原径向单调；矩阵残差<4.51e−13，总腰通量与2π相差<1.26e−11。线性方程解准本身并不证明有限元近似在真实光滑/分片C²度量上精确。内部未覆盖极盘、点荷载的近极离散误差和全局嵌入仍须另证。

数学判据见[三镜唯一圆作用](../results/three-mirrors-select-the-only-conformal-waist-circle-and-preserve-four-true-material-marks.md)。本次先补原真实中面到上腰的半柱，以中面H=0、北极点荷载−2π求离散Green。按每个三角形穿过的H区间扫描其Q=|∇H|²，并另用投影面积平均梯度在真实离散叶上读数；这两种近似都保持为数值证据。不把别处λ数值或另一个位置的导数混进来。

入口脚本 git blob c366930a552726217eb3e7060f6c16fa9a2b5b4f，配置 `computations/read-the-existing-whole-wide-metric-by-bipolar-Green-20261203.json`；原触发b52a8e3b66cfda402ab7bac1f196e7fc6e31c9e6。artifact15697492975/2009486 bytes/ZIP ca771f5508fba670bdf08a636e92c652a97363bb4e1b18d36843014ad82a830d。原外部perf-counter收据未返回，不伪造预算；原summary的实际内部计时、长度和SHA由0科学恢复任务读取后补入。本次3个具体输出已全部在原日志：

```json
[
  {
    "input": {
      "name": "whole-wide-position-0.npz",
      "bytes": 1003733,
      "sha256": "827c0b49e886383bf8ecbc9ec4aa71c532a85c3358ce1ec06ab80cf4384b89c2"
    },
    "vertices": 10177,
    "triangles": 20288,
    "new_scalar_Green_solves": 1,
    "boundary": "physical middle equator H=0; pole point load -2pi",
    "pole_H": -8.145555779536602,
    "maximum_absolute_free_residual": 3.877990846303593e-13,
    "equatorial_total_flux": 6.283185307176639,
    "flux_error": 2.9469759965650155e-12,
    "maximum_mirror_departure": 7.173661664694464e-11,
    "maximum_forward_radial_H_difference": -0.00006828569446987176,
    "discrete_radial_levels_monotone": true,
    "maximum_Green_value": 0,
    "physical_hemisphere_rows": 159,
    "omitted_polar_rows": 2,
    "full_resolved_H_interval": [
      -4.449629876864977,
      0
    ],
    "minimum_triangle_twice_area": 0.0000015682752849879422,
    "piecewise_flat_FE_level_sweep": {
      "full_resolved_band": {
        "Q_min": 189.95895272773095,
        "Q_max": 530.1068903059423,
        "log_oscillation": 1.0262706554883025,
        "initial_metric_quarter_error": 1.7906391496364322,
        "best_any_common_metric_error": 0.4723844921530386,
        "H": -3.781106025950799,
        "H_cell": [
          -3.781106025950812,
          -3.781106025950786
        ],
        "min_face": 19874,
        "max_face": 9980
      },
      "H_from_minus_0.25": {
        "Q_min": 0.7368480472049231,
        "Q_max": 1.0890317508440635,
        "log_oscillation": 0.39066258500899587,
        "initial_metric_quarter_error": 0.4779597434980991,
        "best_any_common_metric_error": 0.19288438593573376,
        "H": -0.01588699151544268,
        "H_cell": [
          -0.01653960982866921,
          -0.015234373202216154
        ],
        "min_face": 320,
        "max_face": 336
      },
      "H_from_minus_0.5": {
        "Q_min": 0.7368480472049231,
        "Q_max": 1.0890317508440635,
        "log_oscillation": 0.39066258500899587,
        "initial_metric_quarter_error": 0.4779597434980991,
        "best_any_common_metric_error": 0.19288438593573376,
        "H": -0.01588699151544268,
        "H_cell": [
          -0.01653960982866921,
          -0.015234373202216154
        ],
        "min_face": 320,
        "max_face": 336
      },
      "H_from_minus_1.0": {
        "Q_min": 0.7368480472049231,
        "Q_max": 1.0890317508440635,
        "log_oscillation": 0.39066258500899587,
        "initial_metric_quarter_error": 0.4779597434980991,
        "best_any_common_metric_error": 0.19288438593573376,
        "H": -0.01588699151544268,
        "H_cell": [
          -0.01653960982866921,
          -0.015234373202216154
        ],
        "min_face": 320,
        "max_face": 336
      },
      "H_from_minus_2.0": {
        "Q_min": 0.7368480472049231,
        "Q_max": 1.0890317508440635,
        "log_oscillation": 0.39066258500899587,
        "initial_metric_quarter_error": 0.4779597434980991,
        "best_any_common_metric_error": 0.19288438593573376,
        "H": -0.01588699151544268,
        "H_cell": [
          -0.01653960982866921,
          -0.015234373202216154
        ],
        "min_face": 320,
        "max_face": 336
      },
      "H_from_minus_3.0": {
        "Q_min": 38.59207809631856,
        "Q_max": 57.97882498201735,
        "log_oscillation": 0.40703083262640166,
        "initial_metric_quarter_error": 0.5023504263572727,
        "best_any_common_metric_error": 0.2007514299620119,
        "H": -2.8657549680097008,
        "H_cell": [
          -2.8657549680098042,
          -2.865754968009597
        ],
        "min_face": 19689,
        "max_face": 9781
      },
      "H_from_minus_4.0": {
        "Q_min": 189.95895272773095,
        "Q_max": 530.1068903059423,
        "log_oscillation": 1.0262706554883025,
        "initial_metric_quarter_error": 1.7906391496364322,
        "best_any_common_metric_error": 0.4723844921530386,
        "H": -3.781106025950799,
        "H_cell": [
          -3.781106025950812,
          -3.781106025950786
        ],
        "min_face": 19874,
        "max_face": 9980
      }
    },
    "projected_area_gradient_readings_at_sampled_levels": {
      "full_resolved_band": {
        "H": -0.10428820119214777,
        "Q_min": 0.7446195053850886,
        "Q_max": 1.0867877711145546,
        "log_oscillation": 0.3781082684086429,
        "initial_metric_quarter_error": 0.4595209543329244,
        "best_any_common_metric_error": 0.18683351874818913
      },
      "H_from_minus_0.25": {
        "H": -0.10428820119214777,
        "Q_min": 0.7446195053850886,
        "Q_max": 1.0867877711145546,
        "log_oscillation": 0.3781082684086429,
        "initial_metric_quarter_error": 0.4595209543329244,
        "best_any_common_metric_error": 0.18683351874818913
      },
      "H_from_minus_0.5": {
        "H": -0.10428820119214777,
        "Q_min": 0.7446195053850886,
        "Q_max": 1.0867877711145546,
        "log_oscillation": 0.3781082684086429,
        "initial_metric_quarter_error": 0.4595209543329244,
        "best_any_common_metric_error": 0.18683351874818913
      },
      "H_from_minus_1.0": {
        "H": -0.10428820119214777,
        "Q_min": 0.7446195053850886,
        "Q_max": 1.0867877711145546,
        "log_oscillation": 0.3781082684086429,
        "initial_metric_quarter_error": 0.4595209543329244,
        "best_any_common_metric_error": 0.18683351874818913
      },
      "H_from_minus_2.0": {
        "H": -0.10428820119214777,
        "Q_min": 0.7446195053850886,
        "Q_max": 1.0867877711145546,
        "log_oscillation": 0.3781082684086429,
        "initial_metric_quarter_error": 0.4595209543329244,
        "best_any_common_metric_error": 0.18683351874818913
      },
      "H_from_minus_3.0": {
        "H": -0.10428820119214777,
        "Q_min": 0.7446195053850886,
        "Q_max": 1.0867877711145546,
        "log_oscillation": 0.3781082684086429,
        "initial_metric_quarter_error": 0.4595209543329244,
        "best_any_common_metric_error": 0.18683351874818913
      },
      "H_from_minus_4.0": {
        "H": -0.10428820119214777,
        "Q_min": 0.7446195053850886,
        "Q_max": 1.0867877711145546,
        "log_oscillation": 0.3781082684086429,
        "initial_metric_quarter_error": 0.4595209543329244,
        "best_any_common_metric_error": 0.18683351874818913
      }
    },
    "fields": {
      "name": "whole-metric-green-0.npz",
      "bytes": 314001,
      "sha256": "fa662ae6750ec2b8d33c11628a724d8b66de155385417d2073f773bb06276baa"
    },
    "actual_smooth_metric_uniformization_certified": false,
    "actual_continuous_angular_oscillation_certified": false,
    "full_polar_metric_certified": false,
    "global_embedding_or_reach_certified": false
  },
  {
    "input": {
      "name": "whole-wide-position-1.npz",
      "bytes": 2017496,
      "sha256": "ff9b563f83c57f35adc0c8a44b8660bf2b18d0684f133930fbf2b5a0f4207486"
    },
    "vertices": 20449,
    "triangles": 40800,
    "new_scalar_Green_solves": 1,
    "boundary": "physical middle equator H=0; pole point load -2pi",
    "pole_H": -8.237127040594672,
    "maximum_absolute_free_residual": 4.506849816776299e-13,
    "equatorial_total_flux": 6.28318530717218,
    "flux_error": 7.406519841879344e-12,
    "maximum_mirror_departure": 7.2975070430914e-11,
    "maximum_forward_radial_H_difference": -0.00002430422019751577,
    "discrete_radial_levels_monotone": true,
    "maximum_Green_value": 0,
    "physical_hemisphere_rows": 213,
    "omitted_polar_rows": 2,
    "full_resolved_H_interval": [
      -4.835090171467238,
      0
    ],
    "minimum_triangle_twice_area": 0.0000010464507544409956,
    "piecewise_flat_FE_level_sweep": {
      "full_resolved_band": {
        "Q_min": 560.9640972676862,
        "Q_max": 1384.2328595292672,
        "log_oscillation": 0.9032444673955032,
        "initial_metric_quarter_error": 1.4675961728593938,
        "best_any_common_metric_error": 0.42323157014249674,
        "H": -4.323116535093716,
        "H_cell": [
          -4.323116535093725,
          -4.323116535093706
        ],
        "min_face": 40199,
        "max_face": 20099
      },
      "H_from_minus_0.25": {
        "Q_min": 0.7380435864208431,
        "Q_max": 1.0877263487174123,
        "log_oscillation": 0.3878419950097015,
        "initial_metric_quarter_error": 0.4737968986254084,
        "best_any_common_metric_error": 0.19152619153523828,
        "H": -0.015889153055551587,
        "H_cell": [
          -0.016553071283368817,
          -0.015225234827734356
        ],
        "min_face": 480,
        "max_face": 552
      },
      "H_from_minus_0.5": {
        "Q_min": 0.7380435864208431,
        "Q_max": 1.0877263487174123,
        "log_oscillation": 0.3878419950097015,
        "initial_metric_quarter_error": 0.4737968986254084,
        "best_any_common_metric_error": 0.19152619153523828,
        "H": -0.015889153055551587,
        "H_cell": [
          -0.016553071283368817,
          -0.015225234827734356
        ],
        "min_face": 480,
        "max_face": 552
      },
      "H_from_minus_1.0": {
        "Q_min": 0.7380435864208431,
        "Q_max": 1.0877263487174123,
        "log_oscillation": 0.3878419950097015,
        "initial_metric_quarter_error": 0.4737968986254084,
        "best_any_common_metric_error": 0.19152619153523828,
        "H": -0.015889153055551587,
        "H_cell": [
          -0.016553071283368817,
          -0.015225234827734356
        ],
        "min_face": 480,
        "max_face": 552
      },
      "H_from_minus_2.0": {
        "Q_min": 0.7380435864208431,
        "Q_max": 1.0877263487174123,
        "log_oscillation": 0.3878419950097015,
        "initial_metric_quarter_error": 0.4737968986254084,
        "best_any_common_metric_error": 0.19152619153523828,
        "H": -0.015889153055551587,
        "H_cell": [
          -0.016553071283368817,
          -0.015225234827734356
        ],
        "min_face": 480,
        "max_face": 552
      },
      "H_from_minus_3.0": {
        "Q_min": 0.7380435864208431,
        "Q_max": 1.0877263487174123,
        "log_oscillation": 0.3878419950097015,
        "initial_metric_quarter_error": 0.4737968986254084,
        "best_any_common_metric_error": 0.19152619153523828,
        "H": -0.015889153055551587,
        "H_cell": [
          -0.016553071283368817,
          -0.015225234827734356
        ],
        "min_face": 480,
        "max_face": 552
      },
      "H_from_minus_4.0": {
        "Q_min": 285.5338980515342,
        "Q_max": 560.9706469142552,
        "log_oscillation": 0.6753078270853289,
        "initial_metric_quarter_error": 0.9646376515793202,
        "best_any_common_metric_error": 0.32538129948711914,
        "H": -3.9216678180451807,
        "H_cell": [
          -3.92166781804519,
          -3.9216678180451714
        ],
        "min_face": 40083,
        "max_face": 20059
      }
    },
    "projected_area_gradient_readings_at_sampled_levels": {
      "full_resolved_band": {
        "H": -0.018887071974481806,
        "Q_min": 0.7414938093663168,
        "Q_max": 1.0872983970439356,
        "log_oscillation": 0.3827845510037211,
        "initial_metric_quarter_error": 0.4663620697968398,
        "best_any_common_metric_error": 0.1890890536746112
      },
      "H_from_minus_0.25": {
        "H": -0.018887071974481806,
        "Q_min": 0.7414938093663168,
        "Q_max": 1.0872983970439356,
        "log_oscillation": 0.3827845510037211,
        "initial_metric_quarter_error": 0.4663620697968398,
        "best_any_common_metric_error": 0.1890890536746112
      },
      "H_from_minus_0.5": {
        "H": -0.018887071974481806,
        "Q_min": 0.7414938093663168,
        "Q_max": 1.0872983970439356,
        "log_oscillation": 0.3827845510037211,
        "initial_metric_quarter_error": 0.4663620697968398,
        "best_any_common_metric_error": 0.1890890536746112
      },
      "H_from_minus_1.0": {
        "H": -0.018887071974481806,
        "Q_min": 0.7414938093663168,
        "Q_max": 1.0872983970439356,
        "log_oscillation": 0.3827845510037211,
        "initial_metric_quarter_error": 0.4663620697968398,
        "best_any_common_metric_error": 0.1890890536746112
      },
      "H_from_minus_2.0": {
        "H": -0.018887071974481806,
        "Q_min": 0.7414938093663168,
        "Q_max": 1.0872983970439356,
        "log_oscillation": 0.3827845510037211,
        "initial_metric_quarter_error": 0.4663620697968398,
        "best_any_common_metric_error": 0.1890890536746112
      },
      "H_from_minus_3.0": {
        "H": -0.018887071974481806,
        "Q_min": 0.7414938093663168,
        "Q_max": 1.0872983970439356,
        "log_oscillation": 0.3827845510037211,
        "initial_metric_quarter_error": 0.4663620697968398,
        "best_any_common_metric_error": 0.1890890536746112
      },
      "H_from_minus_4.0": {
        "H": -0.018887071974481806,
        "Q_min": 0.7414938093663168,
        "Q_max": 1.0872983970439356,
        "log_oscillation": 0.3827845510037211,
        "initial_metric_quarter_error": 0.4663620697968398,
        "best_any_common_metric_error": 0.1890890536746112
      }
    },
    "fields": {
      "name": "whole-metric-green-1.npz",
      "bytes": 629959,
      "sha256": "0bf14933c5b0174370c96b5c5baaa2442ec25f92e0c3e0d25d06308247fb12fe"
    },
    "actual_smooth_metric_uniformization_certified": false,
    "actual_continuous_angular_oscillation_certified": false,
    "full_polar_metric_certified": false,
    "global_embedding_or_reach_certified": false
  },
  {
    "input": {
      "name": "whole-wide-position-2.npz",
      "bytes": 3463214,
      "sha256": "e4abd6643bb6abdb1947edfdd7ee315c61100f710ae0973202f7cde76a63a2ed"
    },
    "vertices": 35457,
    "triangles": 70784,
    "new_scalar_Green_solves": 1,
    "boundary": "physical middle equator H=0; pole point load -2pi",
    "pole_H": -8.357400944037792,
    "maximum_absolute_free_residual": 4.105815261346251e-13,
    "equatorial_total_flux": 6.283185307166988,
    "flux_error": 1.2597922705026576e-11,
    "maximum_mirror_departure": 7.322809025822608e-11,
    "maximum_forward_radial_H_difference": -0.000008713642832468282,
    "discrete_radial_levels_monotone": true,
    "maximum_Green_value": 0,
    "physical_hemisphere_rows": 277,
    "omitted_polar_rows": 2,
    "full_resolved_H_interval": [
      -4.8470480449164794,
      0
    ],
    "minimum_triangle_twice_area": 4.3080960725196486e-7,
    "piecewise_flat_FE_level_sweep": {
      "full_resolved_band": {
        "Q_min": 644.1432463457703,
        "Q_max": 1263.711998513473,
        "log_oscillation": 0.6738875658839912,
        "initial_metric_quarter_error": 0.9618493334867997,
        "best_any_common_metric_error": 0.32474620589646086,
        "H": -4.328963802004542,
        "H_cell": [
          -4.3289638020045516,
          -4.328963802004532
        ],
        "min_face": 34783,
        "max_face": 69968
      },
      "H_from_minus_0.25": {
        "Q_min": 0.7383337505595651,
        "Q_max": 1.0872495952369727,
        "log_oscillation": 0.38701052029328104,
        "initial_metric_quarter_error": 0.4725719830807855,
        "best_any_common_metric_error": 0.19112567250396825,
        "H": -0.013958028220128723,
        "H_cell": [
          -0.014150318661432544,
          -0.013765737778824902
        ],
        "min_face": 640,
        "max_face": 35615
      },
      "H_from_minus_0.5": {
        "Q_min": 0.7383337505595651,
        "Q_max": 1.0872495952369727,
        "log_oscillation": 0.38701052029328104,
        "initial_metric_quarter_error": 0.4725719830807855,
        "best_any_common_metric_error": 0.19112567250396825,
        "H": -0.013958028220128723,
        "H_cell": [
          -0.014150318661432544,
          -0.013765737778824902
        ],
        "min_face": 640,
        "max_face": 35615
      },
      "H_from_minus_1.0": {
        "Q_min": 0.7383337505595651,
        "Q_max": 1.0872495952369727,
        "log_oscillation": 0.38701052029328104,
        "initial_metric_quarter_error": 0.4725719830807855,
        "best_any_common_metric_error": 0.19112567250396825,
        "H": -0.013958028220128723,
        "H_cell": [
          -0.014150318661432544,
          -0.013765737778824902
        ],
        "min_face": 640,
        "max_face": 35615
      },
      "H_from_minus_2.0": {
        "Q_min": 0.7383337505595651,
        "Q_max": 1.0872495952369727,
        "log_oscillation": 0.38701052029328104,
        "initial_metric_quarter_error": 0.4725719830807855,
        "best_any_common_metric_error": 0.19112567250396825,
        "H": -0.013958028220128723,
        "H_cell": [
          -0.014150318661432544,
          -0.013765737778824902
        ],
        "min_face": 640,
        "max_face": 35615
      },
      "H_from_minus_3.0": {
        "Q_min": 0.7383337505595651,
        "Q_max": 1.0872495952369727,
        "log_oscillation": 0.38701052029328104,
        "initial_metric_quarter_error": 0.4725719830807855,
        "best_any_common_metric_error": 0.19112567250396825,
        "H": -0.013958028220128723,
        "H_cell": [
          -0.014150318661432544,
          -0.013765737778824902
        ],
        "min_face": 640,
        "max_face": 35615
      },
      "H_from_minus_4.0": {
        "Q_min": 260.09565381611566,
        "Q_max": 389.24992753079516,
        "log_oscillation": 0.4031721618876554,
        "initial_metric_quarter_error": 0.49656452085889113,
        "best_any_common_metric_error": 0.19889913387379965,
        "H": -3.819422304676439,
        "H_cell": [
          -3.819424631591211,
          -3.819419977761667
        ],
        "min_face": 34464,
        "max_face": 69741
      }
    },
    "projected_area_gradient_readings_at_sampled_levels": {
      "full_resolved_band": {
        "H": -0.01893378241764232,
        "Q_min": 0.741133083424792,
        "Q_max": 1.0871826013374548,
        "log_oscillation": 0.38316465059052135,
        "initial_metric_quarter_error": 0.4669195393539316,
        "best_any_common_metric_error": 0.18927230171285378
      },
      "H_from_minus_0.25": {
        "H": -0.01893378241764232,
        "Q_min": 0.741133083424792,
        "Q_max": 1.0871826013374548,
        "log_oscillation": 0.38316465059052135,
        "initial_metric_quarter_error": 0.4669195393539316,
        "best_any_common_metric_error": 0.18927230171285378
      },
      "H_from_minus_0.5": {
        "H": -0.01893378241764232,
        "Q_min": 0.741133083424792,
        "Q_max": 1.0871826013374548,
        "log_oscillation": 0.38316465059052135,
        "initial_metric_quarter_error": 0.4669195393539316,
        "best_any_common_metric_error": 0.18927230171285378
      },
      "H_from_minus_1.0": {
        "H": -0.01893378241764232,
        "Q_min": 0.741133083424792,
        "Q_max": 1.0871826013374548,
        "log_oscillation": 0.38316465059052135,
        "initial_metric_quarter_error": 0.4669195393539316,
        "best_any_common_metric_error": 0.18927230171285378
      },
      "H_from_minus_2.0": {
        "H": -0.01893378241764232,
        "Q_min": 0.741133083424792,
        "Q_max": 1.0871826013374548,
        "log_oscillation": 0.38316465059052135,
        "initial_metric_quarter_error": 0.4669195393539316,
        "best_any_common_metric_error": 0.18927230171285378
      },
      "H_from_minus_3.0": {
        "H": -0.01893378241764232,
        "Q_min": 0.741133083424792,
        "Q_max": 1.0871826013374548,
        "log_oscillation": 0.38316465059052135,
        "initial_metric_quarter_error": 0.4669195393539316,
        "best_any_common_metric_error": 0.18927230171285378
      },
      "H_from_minus_4.0": {
        "H": -0.01893378241764232,
        "Q_min": 0.741133083424792,
        "Q_max": 1.0871826013374548,
        "log_oscillation": 0.38316465059052135,
        "initial_metric_quarter_error": 0.4669195393539316,
        "best_any_common_metric_error": 0.18927230171285378
      }
    },
    "fields": {
      "name": "whole-metric-green-2.npz",
      "bytes": 1069109,
      "sha256": "8adddc71d78d26d7b0b8ede71a6247d3b8b2c317ae4b6f85a2e7a3815fa4fa5c"
    },
    "actual_smooth_metric_uniformization_certified": false,
    "actual_continuous_angular_oscillation_certified": false,
    "full_polar_metric_certified": false,
    "global_embedding_or_reach_certified": false
  }
]
```


## Zero-solve receipt recovery, completed

The scientific matrices and three fields were already finished in the original run. [Recovery run 47063058443](https://github.com/Rogerhu12/math-research-public/actions/runs/47063058443), job `144103065088`, trigger `9a198f4ff81f215fd84f66c9d517e16fcb82f297`, successfully downloaded the original artifact, verified every saved field against its original hash, and read the original summary. It performed zero Green solves, zero physical PDE steps, zero old position developments, and zero fits.

Original source SHA-256: `7b2538725e8de9b8c9bc1e8075aee9335c925f578b76d20f65fd7fd5ab79e157`. Original summary: `16412` bytes / `42bef7e9899d2c02789d10a5cd48218015dc6f3a23a19b4ff8128a7414c1f0da`. Original actual internal scientific time: `2717191966 ns`. The original outer perf-counter never reached its receipt because of the wrapper's wrong environment-variable key; no outer duration is inferred or invented. Recovery-only time: `12259295 ns`, separate from the original computation.

Recovery artifact `15698860289`, `3106` bytes, ZIP SHA-256 `bcf4b73b416b8a77fb25bc7069bd6728ad2c16152a3badb39dc32d73c37426a1`. The original three numerical readings, limitations, and all three field hashes above are unchanged; there is no new convergence evidence from this metadata recovery.
