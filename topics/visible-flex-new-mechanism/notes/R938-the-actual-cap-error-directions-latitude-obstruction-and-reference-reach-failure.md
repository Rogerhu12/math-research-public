# 首次完整帽的真实主误差、同纬圈重标限制及参考厚度反证

run47050712854/job144061642501只读47048922707所存两完整六jet场，0旧/新PDE、0旧/新fit。

两层的最大Gram误差都在s=.38,u=π/2，主方向为径向。三归一误差[.71472375835,1.68e−14,.02006536272]。该点位于真帽内部，并非入口或极点；空间基的局部线性修正有约.05564的最小范数，三误差线性残量约1.3e−14。因此不能以此单峰宣称已有基局部不可调。

然而完整同纬圈上的法向推进速度不恒定：即使允许任意纬圈角重标与共同径钟，其相对Gram必要Schur缺陷在两网分别达到.34074896979/.34047604414。故这一空间图不能只靠这样的重标变等距；必须改变空间纬圈。此结论是对当前固定场的有限读，非所有新图的排除。

原参考初面此前只有保守κ上界不足，现有真正严格反证：在有理t=1288780093365857/1125899906842624，用固定控制的精确Fraction公式得到κ²Dlower²/100>1.4136994>1；所以这个固定参考不可能有reach≥D/10。这是一个真实点的下界，不再依赖κ上界。原完整两态材料半弦比.30528044仍不提供同度量路径。

summary9226/6f8ce0ed08fcc96a8588e977c90b8df369213370acc3092e39e8a3ea6f7a246f，源码497a4a968de066bec718503a4d09f14a70ba88567d3d26301a28231884a7564a。外740706480ns包含内79794776ns。严格有理余量和所有点、方向、两网读数如下。

```json
{
  "actual_entry_imports_and_output_ns": 740706480,
  "source_commit": "8600aaba53cb6787d08ec4ea843f754bee3368da",
  "source_sha256": "497a4a968de066bec718503a4d09f14a70ba88567d3d26301a28231884a7564a",
  "config_sha256": "64d7a30bc7d966bd60a74a863057d4ec7073b8ca44485916dc27e117ce71c92d",
  "run": "47050712854",
  "returncode": 0,
  "timing_scope": "science subprocess and I/O, exclusive of setup; internal clock contained",
  "summary_bytes": 9226,
  "summary_sha256": "6f8ce0ed08fcc96a8588e977c90b8df369213370acc3092e39e8a3ea6f7a246f",
  "reported_internal_ns": 79794776,
  "status": "read both immutable complete maps and the frozen reference witnesses",
  "error": null,
  "repeated_PDE": 0,
  "new_PDE": 0,
  "repeated_fits": 0,
  "new_fits": 0,
  "levels": [
    {
      "level": 0,
      "size": [
        90,
        64
      ],
      "worst": {
        "s": 0.38,
        "u": 1.5707963267948966,
        "indices": [
          18,
          16
        ],
        "entries": [
          0.7147237583522403,
          1.6835887063358114e-14,
          0.020065362724940083
        ],
        "principal_values": [
          0.020065362724940083,
          0.7147237583522403
        ],
        "worst_material_frame": [
          -1,
          -2.4236210444350467e-14
        ],
        "X": [
          -1.1597246375904645e-16,
          1.305780417952199,
          0.48903756166048734
        ],
        "Xt": [
          5.093565292662012e-16,
          -0.7317136839763593,
          1.085964475953972
        ],
        "p": 0.9894504426372318,
        "original_u_speed": 0.9993279806487189,
        "local_kinematic_jacobian": [
          {
            "space": "shape",
            "singular_values": [
              12.857667708613404,
              8.27514254787687,
              8.506865186248912e-14
            ],
            "local_linear_least_norm": 0.05564021689358795,
            "predicted_irreducible_linear_residual": 1.3176347423954793e-14
          },
          {
            "space": "shape_and_metric",
            "singular_values": [
              12.857667708613404,
              8.275157170273651,
              8.506885254099119e-14
            ],
            "local_linear_least_norm": 0.055640216706865656,
            "predicted_irreducible_linear_residual": 1.3176346352479963e-14
          },
          {
            "space": "box_interior",
            "singular_values": [
              12.857667708613404,
              8.275157170273651,
              8.506885254099119e-14
            ],
            "local_linear_least_norm": 0.055640216706865656,
            "predicted_irreducible_linear_residual": 1.3176346352479963e-14
          }
        ],
        "strict_inside_open_cap": true
      },
      "fixed_label_longitudes": {
        "length_reference": 1.6729937953441958,
        "minimum": 1.6368899732955793,
        "maximum": 1.8121194381471215,
        "minimum_u": 0,
        "maximum_u": 1.5707963267948966,
        "simpson_trapezoid_difference": 0.00011908592342479984
      },
      "latitude_registration": {
        "worst_lapse_necessary": {
          "index": 15,
          "s": 0.30500000000000005,
          "lapse": [
            0.8911951693672976,
            1.2709285951582652
          ],
          "growth": [
            -1.6037296575245321,
            0.33303707782313163
          ],
          "maximum_material_angular_drift": 0.294447424392282,
          "circumferential_radius": 0.97851802335183,
          "measured_circle_speed": -0.08488542566145157,
          "original_p": 0.9934279253543077,
          "best_common_lapse_necessary_defect": 0.34074896978968766,
          "post_registration_operator": 0.344396847593307
        },
        "old_peak_slice": {
          "index": 18,
          "s": 0.38,
          "lapse": [
            0.9580298153178243,
            1.309474611572229
          ],
          "growth": [
            -1.5692515222853887,
            0.5965380966478019
          ],
          "maximum_material_angular_drift": 0.3169714766819204,
          "circumferential_radius": 0.974092444964215,
          "measured_circle_speed": -0.03646072778164737,
          "original_p": 0.9894504426372318,
          "best_common_lapse_necessary_defect": 0.30271188754915923,
          "post_registration_operator": 0.388542213326643
        },
        "sampled_worst_retimed_operator": {
          "index": 20,
          "s": 0.43,
          "lapse": [
            0.955240789114549,
            1.2937293915938008
          ],
          "growth": [
            -1.5132702357734307,
            0.6887692082625164
          ],
          "maximum_material_angular_drift": 0.3182166892777573,
          "circumferential_radius": 0.972520484767444,
          "measured_circle_speed": -0.03289246463418952,
          "original_p": 0.9832724393089289,
          "best_common_lapse_necessary_defect": 0.29434872760424063,
          "post_registration_operator": 0.4023954570630062
        },
        "maximum_growth_spread": 2.202039444035947,
        "minimum_new_lambda_squared_minus_radius_prime_squared": 0.0009428662213737393,
        "sampled_angular_registration_only": true
      },
      "frozen_initial_reference": {
        "sampled_max": 5.032452459254241,
        "physical_s": 1.1467142857142858,
        "polynomial_station_certificate": {
          "in_polynomial_domain": true,
          "t_exact": "2582171014921641/2251799813685248",
          "p_v_pdd_float": [
            0.5009040529821973,
            -0.9561076250364925,
            1.4745876564974953
          ],
          "kappa_squared_float": 25.32557775465394,
          "squared_kappa_times_Dlower_over_10": 1.3968394761042127,
          "strict_initial_reach_failure": true,
          "strict_margin_rational": "54881194055575529391008290412002189894438965909890215111942618533110124412390337526578210692439489199999476688724292459513845004820858534166569947397092392759017431401432376119453552695811304107146580590649616735345096973800601095245290756310697293668126733769985232626489277356923801291828783404060541314826291371668391654757699003164086926502989948305831040195277537180555529681/138295702318595352718624225527063784519193162487238637446052442313096070615868018262712500839662528505051491686558856004193658229105736233921260268163399176045789978086725385775511196393785260768515747309929425574918322449221988717392807687465061175438755789982783332971059361160351649128493908744539831023544109935827134190084960982952096014357073004289052041679974877538438610944"
        }
      },
      "physical_corridor": {
        "half_pair_over_enclosed_reference_D_upper": 0.3052804415679446
      }
    },
    {
      "level": 1,
      "size": [
        132,
        112
      ],
      "worst": {
        "s": 0.38,
        "u": 1.5707963267948966,
        "indices": [
          28,
          28
        ],
        "entries": [
          0.7147237583522403,
          1.6835887063358114e-14,
          0.020065362724940083
        ],
        "principal_values": [
          0.020065362724940083,
          0.7147237583522403
        ],
        "worst_material_frame": [
          -1,
          -2.4236210444350467e-14
        ],
        "X": [
          -1.1597246375904645e-16,
          1.305780417952199,
          0.4890375616604874
        ],
        "Xt": [
          5.093565292662012e-16,
          -0.7317136839763593,
          1.085964475953972
        ],
        "p": 0.9894504426372318,
        "original_u_speed": 0.9993279806487189,
        "local_kinematic_jacobian": [
          {
            "space": "shape",
            "singular_values": [
              12.857667708613404,
              8.27514254787687,
              8.506865186248912e-14
            ],
            "local_linear_least_norm": 0.05564021689358795,
            "predicted_irreducible_linear_residual": 1.3176347423954793e-14
          },
          {
            "space": "shape_and_metric",
            "singular_values": [
              12.857667708613404,
              8.275157170273651,
              8.506885254099119e-14
            ],
            "local_linear_least_norm": 0.055640216706865656,
            "predicted_irreducible_linear_residual": 1.3176346352479963e-14
          },
          {
            "space": "box_interior",
            "singular_values": [
              12.857667708613404,
              8.275157170273651,
              8.506885254099119e-14
            ],
            "local_linear_least_norm": 0.055640216706865656,
            "predicted_irreducible_linear_residual": 1.3176346352479963e-14
          }
        ],
        "strict_inside_open_cap": true
      },
      "fixed_label_longitudes": {
        "length_reference": 1.6729937953441958,
        "minimum": 1.6368912285635226,
        "maximum": 1.8121355061111861,
        "minimum_u": 0,
        "maximum_u": 1.5707963267948966,
        "simpson_trapezoid_difference": 0.000029078544909744153
      },
      "latitude_registration": {
        "worst_lapse_necessary": {
          "index": 22,
          "s": 0.2942857142857143,
          "lapse": [
            0.8832573345147106,
            1.259219653741767
          ],
          "growth": [
            -1.5946969676857068,
            0.2980060903274018
          ],
          "maximum_material_angular_drift": 0.2884901099855834,
          "circumferential_radius": 0.9794529657816877,
          "measured_circle_speed": -0.09224085593245158,
          "original_p": 0.9937805118597896,
          "best_common_lapse_necessary_defect": 0.3404760441354866,
          "post_registration_operator": 0.34468914083360364
        },
        "old_peak_slice": {
          "index": 28,
          "s": 0.38,
          "lapse": [
            0.9577320767807856,
            1.309474611572229
          ],
          "growth": [
            -1.5692515222853887,
            0.6042260985532267
          ],
          "maximum_material_angular_drift": 0.3158068672880485,
          "circumferential_radius": 0.9740718978032936,
          "measured_circle_speed": -0.036514220355185305,
          "original_p": 0.9894504426372318,
          "best_common_lapse_necessary_defect": 0.30299420861238474,
          "post_registration_operator": 0.3877687173513572
        },
        "sampled_worst_retimed_operator": {
          "index": 31,
          "s": 0.4228571428571428,
          "lapse": [
            0.9550590505251817,
            1.2979186188210308
          ],
          "growth": [
            -1.5201077710349495,
            0.7022200262660359
          ],
          "maximum_material_angular_drift": 0.32277099014036803,
          "circumferential_radius": 0.9727255482725295,
          "measured_circle_speed": -0.03088531346070093,
          "original_p": 0.9843600317754396,
          "best_common_lapse_necessary_defect": 0.29747212575547266,
          "post_registration_operator": 0.4008187012537062
        },
        "maximum_growth_spread": 2.47828433476613,
        "minimum_new_lambda_squared_minus_radius_prime_squared": 0.0011799676713180052,
        "sampled_angular_registration_only": true
      },
      "frozen_initial_reference": {
        "sampled_max": 5.062732360712333,
        "physical_s": 1.1446666666666667,
        "polynomial_station_certificate": {
          "in_polynomial_domain": true,
          "t_exact": "1288780093365857/1125899906842624",
          "p_v_pdd_float": [
            0.5028648607924899,
            -0.9590859246855512,
            1.4333362398541576
          ],
          "kappa_squared_float": 25.631258956203773,
          "squared_kappa_times_Dlower_over_10": 1.4136994101031248,
          "strict_initial_reach_failure": true,
          "strict_margin_rational": "62692371854938001528040520186375922116397468010435205378504501525362942551831322291927082499154090784750581900130596328886535760673351197717056262536986828481634003623042634694134839122423308185827497630665941544902577596856917314167404207740237899049839107902877747745407491997698097828882585638613100556261324169232373404929192813853210270598537549994653830707065392421717/151540878047929504610131386491196066920819687821069505680467019606680763426811338792847645073284607232305016605622793639179467059045970442887189125148327135106333805969073753341101516679599608914892683088755784649964957732926073946017453632760973454649390758492458169595728176064059165132186308096879311244954958158690630645443282997088349681627040802461779480874590203281408"
        }
      },
      "physical_corridor": {
        "half_pair_over_enclosed_reference_D_upper": 0.3052804415679446
      }
    }
  ]
}
```
