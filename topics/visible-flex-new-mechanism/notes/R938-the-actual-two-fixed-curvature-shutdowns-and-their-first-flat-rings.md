# 同一新关断后的真实平锥入口、部分开锥和失稳

run47048948420/job144055662822保两父前0..68圈原字节，只新增固定C²关断p及开锥。两层到真flat起点B=.30912791102249393；随后各有22/23个新圈，失步分别t=.3192224354557381/.32017146344049746，未完成请求末端。共同末index90/t=.31889353602249393的真实六jet差已大，不再把缩CFL当下一主方向。

细层B的角向位置Gram1.28600614365588e−9、真实κ3.137057905；同圈径向积分位置Gram3.2357641296e−5。用原姿态直接接直纹，在B的Xtt/Xtu差仍.00279887963/.000911790969；首开圈的直纹Gram3.21221055e−6，末可用细圈为.0002188769且κ11.89685。故不能用‘p″=0’或位置/一jet相合代真正C²等距接头。下一从同一真纬圈推相容的完整平锥切向场、量出所有入口二jet差与首次焦距；不复制旧PDE，也不把独立精确环片称已接帽。

两原+新归档分别35918559/40e530ceb52c285d2a2ac81ad18c89077ad8eda23a99de26c7ec98a67e8df814、73013417/3ea659c64589935e2f3d0e8f9969297748356672993ebbefca4d337dfd9db768。summary282070/65a95422c72bd130a35789ef3dd44281a11a18935a0b1af17f2b92d21d07b73f；官方artifact15692267486/107687959/ZIPbde8f406c6e9b99ce106ba2cc4fe20f793b3085861b2838a71f2436942d7fdf7。外20358421071ns包含内19450595334ns。


```json
{
  "receipt": [
    {
      "raw": "2026-12-03T06:18:20.1331125Z NEW_COLLAR_PARTIAL 0 ArithmeticError('Lost timestep on new material at t=0.3192224354557381, h=5.1922706095741694e-09, actual speed=63008.49581750904') Traceback (most recent call last):"
    },
    {
      "raw": "2026-12-03T06:18:32.7457788Z NEW_COLLAR_PARTIAL 1 ArithmeticError('Lost timestep on new material at t=0.32017146344049746, h=6.3192346323419e-09, actual speed=51785.50717330637') Traceback (most recent call last):"
    },
    {
      "prefix": "2026-12-03T06:18:32.9910254Z NEW_FIXED_FLAT_COMPARISON ",
      "data": {
        "index": 90,
        "t": 0.31889353602249393,
        "fixed_profile_error": 0,
        "radial_X_six_jets": [
          0.000002873121331945697,
          0.002641791634821283,
          0.002091293697653707,
          2.1709668404065923,
          0.24348764086531988,
          0.5965703239530832
        ],
        "angular_X_six_jets": [
          0.0000028714858985576347,
          0.002648190327831299,
          0.0009388697928542453,
          2.3140112234622165,
          0.24251556088522738,
          0.440901981312046
        ],
        "F": 0.0027207486671873005,
        "H": 0.0000027934362717974004,
        "J": 0.00044679078488740753,
        "Q": 2.3771384715356985,
        "shape": 2.3403087560538,
        "ruled_six_jets_on_shared_moving_material_labels": [
          1.8530751019032307e-7,
          0.008881345637700626,
          0.006076989193710162,
          13.27435058357458,
          9.044024037875614,
          5.469052327215989
        ]
      }
    },
    {
      "raw": "2026-12-03T06:18:32.9983209Z PERSISTED_TRUE_OPEN_COLLAR 0 {'name': 'wide-retained-prefix-and-new-flat-collar-0.zip', 'bytes': 35918559, 'sha256': '40e530ceb52c285d2a2ac81ad18c89077ad8eda23a99de26c7ec98a67e8df814'} 22 False ArithmeticError('Lost timestep on new material at t=0.3192224354557381, h=5.1922706095741694e-09, actual speed=63008.49581750904')"
    },
    {
      "raw": "2026-12-03T06:18:32.9989526Z PERSISTED_TRUE_OPEN_COLLAR 1 {'name': 'wide-retained-prefix-and-new-flat-collar-1.zip', 'bytes': 73013417, 'sha256': '3ea659c64589935e2f3d0e8f9969297748356672993ebbefca4d337dfd9db768'} 23 False ArithmeticError('Lost timestep on new material at t=0.32017146344049746, h=6.3192346323419e-09, actual speed=51785.50717330637')"
    },
    {
      "prefix": "2026-12-03T06:18:32.9992630Z ACTUAL_NUMERIC_RECEIPT ",
      "data": {
        "entry_wall_ns_including_import": 20358421071,
        "source_sha256": "ae2a3e7cae8695bed4426f852d4168812c9e5b0b1ffcf735377cbf96dfa55bfa",
        "commit": "c949ed0803d6a12af3d9deaf674c47793cc89057",
        "run": "47048948420",
        "contained_inner_ns": 19450595334,
        "status": "incomplete fixed-new-metric comparison",
        "error": "ArithmeticError('At least one new collar remains partial; each available circle was retained')",
        "summary_bytes": 282070,
        "summary_sha256": "65a95422c72bd130a35789ef3dd44281a11a18935a0b1af17f2b92d21d07b73f"
      }
    }
  ],
  "first_flat_and_open": [
    {
      "prefix": "2026-12-03T06:18:18.1123614Z NEW_PHYSICAL_RING 0 12 ",
      "data": {
        "t": 0.30912791102249393,
        "profile": [
          1.0269202295194775,
          0.16888224678359973,
          0
        ],
        "raw_integrated": {
          "relative_entries": [
            4.2416958834223806e-11,
            0.0008678869948974729,
            0.0006500238732775054
          ],
          "relative_operator": 0.0012517592449929455,
          "worst_Gram_label": 564,
          "worst_Gram_angle": 3.691371367968007,
          "worst_signed_entries": [
            3.544431415036797e-11,
            0.0008678869948974729,
            -0.0006500238732775054
          ],
          "relative_area_min": 0.9996745585110725,
          "two_reflected_shoulders_diameter_lower": 2.8520656585460724,
          "single_upper_ring_antipodal_chord_max": 2.779802694185927,
          "rank_failures": 0,
          "Xt_minus_transported": 1.7977995376478833e-10,
          "actual_principal_max": 3.1384952408947573,
          "principal_label": 30,
          "principal_angle": 0.19634954084936204,
          "worst_principal_signed_Gauss": -0.008626051869512881,
          "true_normal_minus_transported": 0.001811716049628053
        },
        "angular": {
          "relative_entries": [
            4.628227801006801e-9,
            7.258185525888531e-8,
            6.661338147750939e-16
          ],
          "relative_operator": 7.262481427761368e-8,
          "worst_Gram_label": 437,
          "worst_Gram_angle": 2.8601583117057077,
          "worst_signed_entries": [
            8.589262634473016e-11,
            7.258185525888531e-8,
            0
          ],
          "relative_area_min": 0.9999999979153501,
          "two_reflected_shoulders_diameter_lower": 2.8520656587956186,
          "single_upper_ring_antipodal_chord_max": 2.7798026938925813,
          "rank_failures": 0,
          "Xt_minus_transported": 7.258247200690766e-8,
          "actual_principal_max": 3.1378363868795183,
          "principal_label": 510,
          "principal_angle": 3.3379421944391554,
          "worst_principal_signed_Gauss": -0.008625355246606053,
          "true_normal_minus_transported": 1.2153186310590085e-8
        },
        "continuous_material_sampling": {
          "minimum_dense_L": 0.26632982883108836,
          "dense_positive": true,
          "true_dense_Gauss_max": 0.008870087867804502,
          "worst_dense_label": 1035,
          "angle": 3.3870295796514958,
          "dense_flux_quadrature_shift": 0.000009988777299185791,
          "dense_speed": 2.1974424119779057
        },
        "ruled": {
          "relative_entries": [
            4.628228911229826e-9,
            7.258185525888531e-8,
            6.661338147750939e-16
          ],
          "relative_operator": 7.262481427761368e-8,
          "worst_Gram_label": 437,
          "worst_Gram_angle": 2.8601583117057077,
          "worst_signed_entries": [
            8.589262634473016e-11,
            7.258185525888531e-8,
            0
          ],
          "relative_area_min": 0.999999997915349,
          "two_reflected_shoulders_diameter_lower": 2.8520656587956186,
          "single_upper_ring_antipodal_chord_max": 2.7798026938925813,
          "rank_failures": 0,
          "Xt_minus_transported": 7.292294244257041e-8,
          "actual_principal_max": 3.1378363568376826,
          "principal_label": 510,
          "principal_angle": 3.3379421944391554,
          "worst_principal_signed_Gauss": -0.0000012401314550505506,
          "true_normal_minus_transported": 1.2153186310590085e-8,
          "ruled_chart": true,
          "minimum_actual_initial_angular_form": 0.2756775166910837,
          "min_material_map_derivative": 1,
          "ruling_speed_departure_from_one": 1.4133904713276024e-8,
          "native_PDE_position_jet_differences": [
            0,
            2.0419721757801984e-15,
            0,
            0.6899511993365991,
            0.17050212894181135,
            0
          ]
        },
        "steps": 96,
        "calls": 384
      }
    },
    {
      "prefix": "2026-12-03T06:18:18.1984493Z NEW_PHYSICAL_RING 0 13 ",
      "data": {
        "t": 0.31010447352249393,
        "profile": [
          1.027085153588602,
          0.16888224678359973,
          0
        ],
        "raw_integrated": {
          "relative_entries": [
            3.6095793021218014e-11,
            0.0008795291775802964,
            0.0006562450799099118
          ],
          "relative_operator": 0.0012668642283602085,
          "worst_Gram_label": 564,
          "worst_Gram_angle": 3.691371367968007,
          "worst_signed_entries": [
            2.9300784021302206e-11,
            0.0008795291775802964,
            -0.0006562450799099118
          ],
          "relative_area_min": 0.9996714367119814,
          "two_reflected_shoulders_diameter_lower": 2.8526022264860535,
          "single_upper_ring_antipodal_chord_max": 2.779904961848415,
          "rank_failures": 0,
          "Xt_minus_transported": 1.1865239400693104e-9,
          "actual_principal_max": 3.1387424007162865,
          "principal_label": 30,
          "principal_angle": 0.19634954084936204,
          "worst_principal_signed_Gauss": -0.007510500026757598,
          "true_normal_minus_transported": 0.0018222546545527205
        },
        "angular": {
          "relative_entries": [
            1.1156875867612825e-8,
            1.0473683924044197e-7,
            4.440892098500626e-16
          ],
          "relative_operator": 1.0476567869933549e-7,
          "worst_Gram_label": 43,
          "worst_Gram_angle": 0.2814343418840856,
          "worst_signed_entries": [
            5.767075705875868e-11,
            -1.0473683924044197e-7,
            2.220446049250313e-16
          ],
          "relative_area_min": 0.999999994421562,
          "two_reflected_shoulders_diameter_lower": 2.852602226736659,
          "single_upper_ring_antipodal_chord_max": 2.7799049615561393,
          "rank_failures": 0,
          "Xt_minus_transported": 1.0473718728686213e-7,
          "actual_principal_max": 3.138079670891887,
          "principal_label": 510,
          "principal_angle": 3.3379421944391554,
          "worst_principal_signed_Gauss": -0.007511389776254765,
          "true_normal_minus_transported": 1.2153661169806915e-8
        },
        "continuous_material_sampling": {
          "minimum_dense_L": 0.2659086520604211,
          "dense_positive": true,
          "true_dense_Gauss_max": 0.009693981965703735,
          "worst_dense_label": 480,
          "angle": 1.5707963267948963,
          "dense_flux_quadrature_shift": 0.000022204177986984153,
          "dense_speed": 2.195243141096754
        },
        "ruled": {
          "relative_entries": [
            0.0007054389842211517,
            0.00017262852092244765,
            0.000001914976773598198
          ],
          "relative_operator": 0.0007440952089893347,
          "worst_Gram_label": 715,
          "worst_Gram_angle": 4.681639296966386,
          "worst_signed_entries": [
            0.0007054389842211517,
            -0.00016962811793404088,
            -2.53173875197632e-7
          ],
          "relative_area_min": 0.999711929951205,
          "two_reflected_shoulders_diameter_lower": 2.8526022244154565,
          "single_upper_ring_antipodal_chord_max": 2.779904959145147,
          "rank_failures": 0,
          "Xt_minus_transported": 0.0003528360678672336,
          "actual_principal_max": 3.137968778438376,
          "principal_label": 510,
          "principal_angle": 3.33794237600844,
          "worst_principal_signed_Gauss": -0.0000012403434103328123,
          "true_normal_minus_transported": 0.000016263846078801553,
          "ruled_chart": true,
          "minimum_actual_initial_angular_form": 0.2756775166910837,
          "min_material_map_derivative": 0.9200773392514904,
          "ruling_speed_departure_from_one": 1.4133904713276024e-8,
          "native_PDE_position_jet_differences": [
            1.2371568316763945e-8,
            0.0003528355805842348,
            0.00017760829046626006,
            0.7306469564429856,
            0.20581123187469072,
            0.02027816957180156
          ]
        },
        "steps": 104,
        "calls": 416
      }
    },
    {
      "prefix": "2026-12-03T06:18:30.9336060Z NEW_PHYSICAL_RING 1 12 ",
      "data": {
        "t": 0.30912791102249393,
        "profile": [
          1.0269202295194775,
          0.16888224678359973,
          0
        ],
        "raw_integrated": {
          "relative_entries": [
            2.5447866036643063e-11,
            0.00002375506783389277,
            0.000014918061192803478
          ],
          "relative_operator": 0.0000323576412959786,
          "worst_Gram_label": 1131,
          "worst_Gram_angle": 3.701188845010475,
          "worst_signed_entries": [
            2.4630075756704173e-11,
            -0.00002375506783389277,
            0.000014918061192803478
          ],
          "relative_area_min": 0.9999931141657652,
          "two_reflected_shoulders_diameter_lower": 2.8520656419896935,
          "single_upper_ring_antipodal_chord_max": 2.7798026769905224,
          "rank_failures": 0,
          "Xt_minus_transported": 4.1524889689698853e-10,
          "actual_principal_max": 3.1370702709154297,
          "principal_label": 901,
          "principal_angle": 2.94851560508792,
          "worst_principal_signed_Gauss": -0.00013464480830227213,
          "true_normal_minus_transported": 0.000044895804241143425
        },
        "angular": {
          "relative_entries": [
            6.668399166187555e-11,
            1.283765760092916e-9,
            6.661338147750939e-16
          ],
          "relative_operator": 1.28600614365588e-9,
          "worst_Gram_label": 869,
          "worst_Gram_angle": 2.8437958499682607,
          "worst_signed_entries": [
            -4.477085369103406e-12,
            -1.283765760092916e-9,
            2.220446049250313e-16
          ],
          "relative_area_min": 0.9999999999666581,
          "two_reflected_shoulders_diameter_lower": 2.8520656420012243,
          "single_upper_ring_antipodal_chord_max": 2.779802676997434,
          "rank_failures": 0,
          "Xt_minus_transported": 1.2837719086497886e-9,
          "actual_principal_max": 3.13705790503969,
          "principal_label": 1861,
          "principal_angle": 6.090108258677714,
          "worst_principal_signed_Gauss": -0.0001346345057305036,
          "true_normal_minus_transported": 1.4421680149256057e-10
        },
        "continuous_material_sampling": {
          "minimum_dense_L": 0.2694286909105654,
          "dense_positive": true,
          "true_dense_Gauss_max": 0.00043417895206607253,
          "worst_dense_label": 2880,
          "angle": 4.71238898038469,
          "dense_flux_quadrature_shift": 8.2538391676934e-8,
          "dense_speed": 2.1880590828485698
        },
        "ruled": {
          "relative_entries": [
            6.668610108562234e-11,
            1.2837657634714133e-9,
            6.661338147750939e-16
          ],
          "relative_operator": 1.2860062582502817e-9,
          "worst_Gram_label": 91,
          "worst_Gram_angle": 0.2977968036215325,
          "worst_signed_entries": [
            -4.477307413708331e-12,
            1.2837657634714133e-9,
            2.220446049250313e-16
          ],
          "relative_area_min": 0.9999999999666571,
          "two_reflected_shoulders_diameter_lower": 2.8520656420012243,
          "single_upper_ring_antipodal_chord_max": 2.779802676997434,
          "rank_failures": 0,
          "Xt_minus_transported": 1.2866577943328914e-9,
          "actual_principal_max": 3.1370579053004968,
          "principal_label": 1861,
          "principal_angle": 6.090108258677714,
          "worst_principal_signed_Gauss": -2.595777767381265e-11,
          "true_normal_minus_transported": 1.442168494287968e-10,
          "ruled_chart": true,
          "minimum_actual_initial_angular_form": 0.2770115438267976,
          "min_material_map_derivative": 1,
          "ruling_speed_departure_from_one": 3.246267699097416e-10,
          "native_PDE_position_jet_differences": [
            0,
            1.957223239090222e-15,
            0,
            0.0027988796315890734,
            0.0009117909685216026,
            0
          ]
        },
        "steps": 96,
        "calls": 384
      }
    },
    {
      "prefix": "2026-12-03T06:18:31.0208226Z NEW_PHYSICAL_RING 1 13 ",
      "data": {
        "t": 0.31010447352249393,
        "profile": [
          1.027085153588602,
          0.16888224678359973,
          0
        ],
        "raw_integrated": {
          "relative_entries": [
            4.006805998102436e-11,
            0.00002408532930262097,
            0.00001506745856572067
          ],
          "relative_operator": 0.00003276982430042345,
          "worst_Gram_label": 1131,
          "worst_Gram_angle": 3.701188845010475,
          "worst_signed_entries": [
            1.848410313698423e-11,
            -0.00002408532930262097,
            0.00001506745856572067
          ],
          "relative_area_min": 0.9999930448476879,
          "two_reflected_shoulders_diameter_lower": 2.852602195407631,
          "single_upper_ring_antipodal_chord_max": 2.7799049295659217,
          "rank_failures": 0,
          "Xt_minus_transported": 2.7977688913489808e-9,
          "actual_principal_max": 3.1366402661715185,
          "principal_label": 901,
          "principal_angle": 2.94851560508792,
          "worst_principal_signed_Gauss": 0.00021249681461437984,
          "true_normal_minus_transported": 0.00004516070621605225
        },
        "angular": {
          "relative_entries": [
            2.1331869604068743e-10,
            1.287369033479105e-9,
            6.661338147750939e-16
          ],
          "relative_operator": 1.289374991212364e-9,
          "worst_Gram_label": 1818,
          "worst_Gram_angle": 5.9493910877356715,
          "worst_signed_entries": [
            -4.009237386526365e-12,
            1.287369033479105e-9,
            4.440892098500626e-16
          ],
          "relative_area_min": 0.9999999998933408,
          "two_reflected_shoulders_diameter_lower": 2.852602195419167,
          "single_upper_ring_antipodal_chord_max": 2.779904929572843,
          "rank_failures": 0,
          "Xt_minus_transported": 1.28737293129026e-9,
          "actual_principal_max": 3.1366278285685407,
          "principal_label": 1861,
          "principal_angle": 6.090108258677714,
          "worst_principal_signed_Gauss": 0.00021085775268942617,
          "true_normal_minus_transported": 1.44324826616301e-10
        },
        "continuous_material_sampling": {
          "minimum_dense_L": 0.26950501342246247,
          "dense_positive": true,
          "true_dense_Gauss_max": 0.0009463120143946777,
          "worst_dense_label": 960,
          "angle": 1.5707963267948963,
          "dense_flux_quadrature_shift": 2.3620041433858319e-7,
          "dense_speed": 2.1864099034877404
        },
        "ruled": {
          "relative_entries": [
            0.0000029562484362699593,
            9.536252850644936e-7,
            3.156064298792671e-8
          ],
          "relative_operator": 0.00000321221055099107,
          "worst_Gram_label": 1432,
          "worst_Gram_angle": 4.6877939616653554,
          "worst_signed_entries": [
            0.0000029562484362699593,
            -9.039050376029409e-7,
            2.015879796424258e-8
          ],
          "relative_area_min": 0.9999986128630656,
          "two_reflected_shoulders_diameter_lower": 2.8526021953859764,
          "single_upper_ring_antipodal_chord_max": 2.779904929538368,
          "rank_failures": 0,
          "Xt_minus_transported": 0.000001900170340231107,
          "actual_principal_max": 3.1366260961502688,
          "principal_label": 1861,
          "principal_angle": 6.090108282238532,
          "worst_principal_signed_Gauss": -2.594348661202924e-11,
          "true_normal_minus_transported": 0.0000013502872421457902,
          "ruled_chart": true,
          "minimum_actual_initial_angular_form": 0.2770115438267976,
          "min_material_map_derivative": 0.9208846291631488,
          "ruling_speed_departure_from_one": 3.246267699097416e-10,
          "native_PDE_position_jet_differences": [
            1.2403441362379432e-9,
            0.0000019001240393028656,
            0.0000010773080438998813,
            0.003226020563035119,
            0.0011497696348949371,
            0.00026223418749054633
          ]
        },
        "steps": 104,
        "calls": 416
      }
    }
  ]
}
```
