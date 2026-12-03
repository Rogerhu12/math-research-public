# 同一两个精确Darboux曲线的正分母恢复与真正短宽度

**实际新结果**：非有限根式已排除并逐类定位；原先所有正宽度的直接独立盒下界仍未通过。利用同一次细层8192记录的有限界，已进一步严格得到全圈宽1/65536的精确嵌入平锥，见[短宽度定理](../results/R938-an-embedded-exact-fine-wide-waist-conical-collar-of-width-one-over-65536.md)。没有把负的充分下界当作真实负值，也没有把很短的局部嵌入当作完整载体或正常管。

[run47054985434](https://github.com/Rogerhu12/math-research-public/actions/runs/47054985434)，job144075997587，源码提交ad62433dfd7230da075225a930a2a47942ef1ce3。原始定义严格为7500B/093156a7及13215B/a7c6bd78两文件（完整hash见上次回执和配置），0新PDE、0重拟合、0旧位置六jets读取。此次仅做同一定义的新有向2048/8192覆盖，实际范围改变的是证明网格和根式表达式。

## 根式修复后的实际状态

旧表达式的非有限项实际来自两类：有符号区间独立乘积用于平方，及径平方差丢失相关性。细层2048区间分别有105和290处，8192区间分别240和155处；这些计数取不同分辨率，不能按数量直接比较实际几何。粗层同样有这两类。新实现以非负平方、单调函数 $t/\sqrt{1+t^2}$、正和
$$
\rho(s)^2=\rho_0^2+vs(2p_0+vs)
$$
处理，并显式拒绝所有新非有限字段。全部四次覆盖完成并得到有限结果。

细层8192：初圈 $j>.15997650795905322$；在完整 $0\le s\le1/4096$ 的大条带上，原独立盒给 $j>-1.96351822722519$，所以该正宽度的直接正则充分门未过。与此同时三个不除以 $j$ 的水平几何门全条带分别大于 .58809708485、.37173125860、.57299962696。利用每根母线上 $j$ 对 $\lambda$ 仿射和 $0\le\lambda(s)/\lambda(1/4096)<1.01s/(1/4096)$，可严缩至 $s\le1/65536$ 得 $j>.0249$。这是已返回有向数的解析推论，无新科学调用。

半径下界甚至在宽0仍给负值，说明对正量乘除的宽球运算过于保守；这不改变 $j>0$ 的真结论，也不证明reach低。指定角点的1/128过薄和1/64焦点继续严格通过，它们来自另行计算的窄点包围，限制原直纹的长延伸。为扩大短宽度，应在同一角变量的Taylor模型里先组合 $\theta',j,cj/L$ 再包围，保持相关性；不继续重复旧四次浮点六jets。

## 运行身份

入口50830eb68bfbb85193b6087ed8eec7e581d09e6e，核心fb7d99f3c673f8a6dc158bf111dcff2f91048cc0；[配置](../computations/restore-directed-widths-of-the-two-actual-Darboux-cone-inlets-20261203.json)。summary54846B，SHA256 097384e661f16e48ba9532a8b9e0a32254e75aa7535f50a756c6e9309850e8ab。artifact15693463656/ZIP10113B，SHA256 cfe546b2b9a0b3b6392ef8d9d3e25b1f7838a39c17e3d670ffeac15defb9f2da。外16221900751ns包含内16046891245ns，不相加。

下面是官方完整覆盖与计时原始记录；它们不含任何未经运行补写的数值。

```json
[
  {
    "kind": "cover",
    "level": 0,
    "settings": "{'quarter_cells': 2048, 'bits': 144, 'taylor_order': 4}",
    "data": {
      "all_cells_regular": true,
      "old_nonfinite_at_entrance": {
        "difference_of_radial_squares": {
          "count": 1192,
          "first_sector": 488
        },
        "signed_square_in_Darboux_denominator": {
          "count": 148,
          "first_sector": 499
        }
      },
      "bits": 144,
      "quarter_count": 2048,
      "taylor_order": 4,
      "p0": "[1.0269 +/- 4.15e-5]",
      "v": "[0.168882246783599734414025218390641834296857 +/- 4.94e-44]",
      "entrance_chord_lower": {
        "numerator": "2778429218849102505399216386056088471610457",
        "power_of_ten": -42,
        "display_lower": 2.778429218849102
      },
      "tangent_norm_lower": {
        "numerator": "9987768558785319328308105468750000000000000",
        "power_of_ten": -43,
        "display_lower": 0.9987768558785318
      },
      "cut_angular_curvature_lower": {
        "numerator": "3151431949809193611145019531250000000000000",
        "power_of_ten": -43,
        "display_lower": 0.3151431949809193
      },
      "analytic_inner_width_exists": true,
      "inner_width_quantified": false,
      "widths": [
        {
          "width": [
            0,
            1
          ],
          "all_time_all_angle_immersed": true,
          "whole_strip_embedded": true,
          "relative_Gram_exact_identity_on_regular_strip": true,
          "all_interval_j_lower": {
            "numerator": "6080184535684792658393905373548499390801473",
            "power_of_ten": -44,
            "display_lower": 0.06080184535684792
          },
          "all_principal_radius_lower": {
            "numerator": "-1603695200756192207336425781250000000000000",
            "power_of_ten": -42,
            "display_lower": -1.6036952007561924
          },
          "star_lower": {
            "numerator": "5881214392919692289956877756825315702133276",
            "power_of_ten": -43,
            "display_lower": 0.5881214392919691
          },
          "radial_normal_lower": {
            "numerator": "3430356418979205495351567571632278236858871",
            "power_of_ten": -43,
            "display_lower": 0.3430356418979205
          },
          "azimuth_degree_lower": {
            "numerator": "5727370260583701052142275770989425821399964",
            "power_of_ten": -43,
            "display_lower": 0.57273702605837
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
            "numerator": "-1756411871772537422736145654527416411370990",
            "power_of_ten": -41,
            "display_lower": -17.56411871772538
          },
          "all_principal_radius_lower": {
            "numerator": "-5732078459858894348144531250000000000000000",
            "power_of_ten": -41,
            "display_lower": -57.32078459858895
          },
          "star_lower": {
            "numerator": "5861830240356431726350871854225425557604572",
            "power_of_ten": -43,
            "display_lower": 0.586183024035643
          },
          "radial_normal_lower": {
            "numerator": "3425477524900864678095102091886033750441002",
            "power_of_ten": -43,
            "display_lower": 0.3425477524900864
          },
          "azimuth_degree_lower": {
            "numerator": "5712620918239691741492554080112617906595009",
            "power_of_ten": -43,
            "display_lower": 0.571262091823969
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
            "numerator": "-3500302658464660093638657116323861883028114",
            "power_of_ten": -41,
            "display_lower": -35.003026584646605
          },
          "all_principal_radius_lower": {
            "numerator": "-1125814071893692016601562500000000000000000",
            "power_of_ten": -40,
            "display_lower": -112.58140718936922
          },
          "star_lower": {
            "numerator": "5841805487530181469555893197620034283213408",
            "power_of_ten": -43,
            "display_lower": 0.5841805487530181
          },
          "radial_normal_lower": {
            "numerator": "3420499666940822178774276815826895068975967",
            "power_of_ten": -43,
            "display_lower": 0.34204996669408216
          },
          "azimuth_degree_lower": {
            "numerator": "5694765303958590015266605716035327439821602",
            "power_of_ten": -43,
            "display_lower": 0.5694765303958589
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
            "numerator": "-693419394700752192389865352971081747454955",
            "power_of_ten": -40,
            "display_lower": -69.34193947007523
          },
          "all_principal_radius_lower": {
            "numerator": "-2213361809253692626953125000000000000000000",
            "power_of_ten": -40,
            "display_lower": -221.3361809253693
          },
          "star_lower": {
            "numerator": "5802154794500910560542066372059028213156153",
            "power_of_ten": -43,
            "display_lower": 0.580215479450091
          },
          "radial_normal_lower": {
            "numerator": "3409986354607965105151444125566076663449525",
            "power_of_ten": -43,
            "display_lower": 0.34099863546079645
          },
          "azimuth_degree_lower": {
            "numerator": "5659624703138030373282198644462505368636059",
            "power_of_ten": -43,
            "display_lower": 0.565962470313803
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
            "numerator": "-1360107921166805358831758327702637952638659",
            "power_of_ten": -40,
            "display_lower": -136.01079211668056
          },
          "all_principal_radius_lower": {
            "numerator": "-4326053049564361572265625000000000000000000",
            "power_of_ten": -40,
            "display_lower": -432.6053049564362
          },
          "star_lower": {
            "numerator": "5724336417174910995976373537685731199988450",
            "power_of_ten": -43,
            "display_lower": 0.572433641717491
          },
          "radial_normal_lower": {
            "numerator": "3387382154866339929044987193872057743180347",
            "power_of_ten": -43,
            "display_lower": 0.33873821548663396
          },
          "azimuth_degree_lower": {
            "numerator": "5591465781685206128256633416994273430051669",
            "power_of_ten": -43,
            "display_lower": 0.5591465781685205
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
            "numerator": "-2622956131451126334920844406250345090286629",
            "power_of_ten": -40,
            "display_lower": -262.29561314511267
          },
          "all_principal_radius_lower": {
            "numerator": "-833344914436340332031250000000000000000000",
            "power_of_ten": -39,
            "display_lower": -833.3449144363404
          },
          "star_lower": {
            "numerator": "5573883450468368241033484351419647697690058",
            "power_of_ten": -43,
            "display_lower": 0.5573883450468368
          },
          "radial_normal_lower": {
            "numerator": "3303454460533591149577485916028825913021379",
            "power_of_ten": -43,
            "display_lower": 0.3303454460533591
          },
          "azimuth_degree_lower": {
            "numerator": "5462568858496223252232202114063848809388012",
            "power_of_ten": -43,
            "display_lower": 0.5462568858496222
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
            "numerator": "-4924079678692923575906798959756712017117398",
            "power_of_ten": -40,
            "display_lower": -492.4079678692924
          },
          "all_principal_radius_lower": {
            "numerator": "-1561810970306396484375000000000000000000000",
            "power_of_ten": -39,
            "display_lower": -1561.8109703063967
          },
          "star_lower": {
            "numerator": "5289370205235221053259787470398600782746665",
            "power_of_ten": -43,
            "display_lower": 0.528937020523522
          },
          "radial_normal_lower": {
            "numerator": "3132163225345584440287523836173061187245908",
            "power_of_ten": -43,
            "display_lower": 0.3132163225345584
          },
          "azimuth_degree_lower": {
            "numerator": "5228259516557155617444128825146143852190610",
            "power_of_ten": -43,
            "display_lower": 0.5228259516557154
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
            "numerator": "-546135711611081133942023654403213323633664",
            "power_of_ten": -39,
            "display_lower": -546.1357116110812
          },
          "all_principal_radius_lower": {
            "numerator": "-1731634443283081054687500000000000000000000",
            "power_of_ten": -39,
            "display_lower": -1731.6344432830813
          },
          "star_lower": {
            "numerator": "5220999582880300105083408113712170252657175",
            "power_of_ten": -43,
            "display_lower": 0.5220999582880299
          },
          "radial_normal_lower": {
            "numerator": "3091223135010070295259100865849070257280631",
            "power_of_ten": -43,
            "display_lower": 0.309122313501007
          },
          "azimuth_degree_lower": {
            "numerator": "5173636207254179833812606085461836236218355",
            "power_of_ten": -43,
            "display_lower": 0.5173636207254179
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
            "numerator": "-598569228265021177148202632029358286385950",
            "power_of_ten": -39,
            "display_lower": -598.5692282650213
          },
          "all_principal_radius_lower": {
            "numerator": "-1897286223411560058593750000000000000000000",
            "power_of_ten": -39,
            "display_lower": -1897.2862234115603
          },
          "star_lower": {
            "numerator": "5153564046380212264572966828437848609690534",
            "power_of_ten": -43,
            "display_lower": 0.5153564046380211
          },
          "radial_normal_lower": {
            "numerator": "3050202334803052450798410314746096885690500",
            "power_of_ten": -43,
            "display_lower": 0.3050202334803052
          },
          "azimuth_degree_lower": {
            "numerator": "5120354716363478594598111659107287569202217",
            "power_of_ten": -43,
            "display_lower": 0.5120354716363478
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
            "numerator": "-649798292170531831742771825279400955350655",
            "power_of_ten": -39,
            "display_lower": -649.7982921705319
          },
          "all_principal_radius_lower": {
            "numerator": "-2059061128616333007812500000000000000000000",
            "power_of_ten": -39,
            "display_lower": -2059.0611286163335
          },
          "star_lower": {
            "numerator": "5086997184569275188583773331497296368436617",
            "power_of_ten": -43,
            "display_lower": 0.5086997184569274
          },
          "radial_normal_lower": {
            "numerator": "3010053815607132718306219847467631777198944",
            "power_of_ten": -43,
            "display_lower": 0.3010053815607132
          },
          "azimuth_degree_lower": {
            "numerator": "5068320211010121961228717820531872587156649",
            "power_of_ten": -43,
            "display_lower": 0.5068320211010121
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
            "numerator": "-699902853353663373539190448140644750120552",
            "power_of_ten": -39,
            "display_lower": -699.9028533536634
          },
          "all_principal_radius_lower": {
            "numerator": "-2217220945358276367187500000000000000000000",
            "power_of_ten": -39,
            "display_lower": -2217.220945358277
          },
          "star_lower": {
            "numerator": "5021240012740102810654212148121817478923507",
            "power_of_ten": -43,
            "display_lower": 0.5021240012740101
          },
          "radial_normal_lower": {
            "numerator": "2970723784997661119874664217396897450588627",
            "power_of_ten": -43,
            "display_lower": 0.29707237849976603
          },
          "azimuth_degree_lower": {
            "numerator": "5017448489195530167684782279088649028322008",
            "power_of_ten": -43,
            "display_lower": 0.501744848919553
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
            "numerator": "-890401655484368547344855994057825122949149",
            "power_of_ten": -39,
            "display_lower": -890.4016554843687
          },
          "all_principal_radius_lower": {
            "numerator": "-2818039754867553710937500000000000000000000",
            "power_of_ten": -39,
            "display_lower": -2818.039754867554
          },
          "star_lower": {
            "numerator": "4765332518498487237731994321707938629846922",
            "power_of_ten": -43,
            "display_lower": 0.4765332518498487
          },
          "radial_normal_lower": {
            "numerator": "2820684858284685538613055685431622117143044",
            "power_of_ten": -43,
            "display_lower": 0.2820684858284685
          },
          "azimuth_degree_lower": {
            "numerator": "4824196573344959932579313408404102901449349",
            "power_of_ten": -43,
            "display_lower": 0.48241965733449593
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
    "kind": "cover",
    "level": 0,
    "settings": "{'quarter_cells': 8192, 'bits': 176, 'taylor_order': 4}",
    "data": {
      "all_cells_regular": true,
      "old_nonfinite_at_entrance": {
        "difference_of_radial_squares": {
          "count": 1107,
          "first_sector": 2019
        },
        "signed_square_in_Darboux_denominator": {
          "count": 235,
          "first_sector": 2070
        }
      },
      "bits": 176,
      "quarter_count": 8192,
      "taylor_order": 4,
      "p0": "[1.02692 +/- 5.55e-6]",
      "v": "[0.1688822467835997344140252183906418342968570187593134 +/- 5.81e-53]",
      "entrance_chord_lower": {
        "numerator": "2779459616562464574239754883474609513770763",
        "power_of_ten": -42,
        "display_lower": 2.7794596165624643
      },
      "tangent_norm_lower": {
        "numerator": "9996943520382046699523925781250000000000000",
        "power_of_ten": -43,
        "display_lower": 0.9996943520382046
      },
      "cut_angular_curvature_lower": {
        "numerator": "3152285958640277385711669921875000000000000",
        "power_of_ten": -43,
        "display_lower": 0.3152285958640277
      },
      "analytic_inner_width_exists": true,
      "inner_width_quantified": false,
      "widths": [
        {
          "width": [
            0,
            1
          ],
          "all_time_all_angle_immersed": true,
          "whole_strip_embedded": true,
          "relative_Gram_exact_identity_on_regular_strip": true,
          "all_interval_j_lower": {
            "numerator": "1755065856961432559663259214590241064840820",
            "power_of_ten": -43,
            "display_lower": 0.17550658569614322
          },
          "all_principal_radius_lower": {
            "numerator": "-1107374206185340881347656250000000000000000",
            "power_of_ten": -42,
            "display_lower": -1.107374206185341
          },
          "star_lower": {
            "numerator": "5886697817529452121221989780232131113112807",
            "power_of_ten": -43,
            "display_lower": 0.5886697817529452
          },
          "radial_normal_lower": {
            "numerator": "3721602100673376059641764508602943688430167",
            "power_of_ten": -43,
            "display_lower": 0.37216021006733757
          },
          "azimuth_degree_lower": {
            "numerator": "5732452057825630724532375220612232982613044",
            "power_of_ten": -43,
            "display_lower": 0.573245205782563
          },
          "first_proved_focal_tag": null,
          "first_proved_too_thin_tag": null,
          "sample_tag_denominator": 32768,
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
            "numerator": "-1261451268734022188268303273819973173293925",
            "power_of_ten": -42,
            "display_lower": -1.2614512687340225
          },
          "all_principal_radius_lower": {
            "numerator": "-5436877761036157608032226562500000000000000",
            "power_of_ten": -42,
            "display_lower": -5.4368777610361585
          },
          "star_lower": {
            "numerator": "5881795599942414044393298624185618714551444",
            "power_of_ten": -43,
            "display_lower": 0.5881795599942413
          },
          "radial_normal_lower": {
            "numerator": "3720980663853867945075403131652580417070984",
            "power_of_ten": -43,
            "display_lower": 0.3720980663853867
          },
          "azimuth_degree_lower": {
            "numerator": "5730954857549146105274041228197808469928420",
            "power_of_ten": -43,
            "display_lower": 0.5730954857549145
          },
          "first_proved_focal_tag": null,
          "first_proved_too_thin_tag": null,
          "sample_tag_denominator": 32768,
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
            "numerator": "-2700068944900343983088202741909773021985178",
            "power_of_ten": -42,
            "display_lower": -2.7000689449003445
          },
          "all_principal_radius_lower": {
            "numerator": "-984609571099281311035156250000000000000000",
            "power_of_ten": -41,
            "display_lower": -9.846095710992815
          },
          "star_lower": {
            "numerator": "5875928841180575003803292539531798035289514",
            "power_of_ten": -43,
            "display_lower": 0.5875928841180574
          },
          "radial_normal_lower": {
            "numerator": "3720334006379602641383947155440754271960261",
            "power_of_ten": -43,
            "display_lower": 0.3720334006379602
          },
          "azimuth_degree_lower": {
            "numerator": "5725875863085760411866255858112988915072336",
            "power_of_ten": -43,
            "display_lower": 0.572587586308576
          },
          "first_proved_focal_tag": null,
          "first_proved_too_thin_tag": null,
          "sample_tag_denominator": 32768,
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
            "numerator": "-5571814971672708837963573760051651113374277",
            "power_of_ten": -42,
            "display_lower": -5.57181497167271
          },
          "all_principal_radius_lower": {
            "numerator": "-1865112614631652832031250000000000000000000",
            "power_of_ten": -41,
            "display_lower": -18.651126146316532
          },
          "star_lower": {
            "numerator": "5864180034134455274863793382271495584469111",
            "power_of_ten": -43,
            "display_lower": 0.5864180034134454
          },
          "radial_normal_lower": {
            "numerator": "3718972539552789867302517991631041957110695",
            "power_of_ten": -43,
            "display_lower": 0.37189725395527895
          },
          "azimuth_degree_lower": {
            "numerator": "5715470378312059123753555156419727207433074",
            "power_of_ten": -43,
            "display_lower": 0.5715470378312058
          },
          "first_proved_focal_tag": null,
          "first_proved_too_thin_tag": null,
          "sample_tag_denominator": 32768,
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
            "numerator": "-1129354971055370635626876094371704727836849",
            "power_of_ten": -41,
            "display_lower": -11.293549710553709
          },
          "all_principal_radius_lower": {
            "numerator": "-3619263097643852233886718750000000000000000",
            "power_of_ten": -41,
            "display_lower": -36.19263097643853
          },
          "star_lower": {
            "numerator": "5840665588409408610038494650660508323668135",
            "power_of_ten": -43,
            "display_lower": 0.5840665588409407
          },
          "radial_normal_lower": {
            "numerator": "3715946526613995705971966346875846619468433",
            "power_of_ten": -43,
            "display_lower": 0.3715946526613995
          },
          "azimuth_degree_lower": {
            "numerator": "5694609050999734675476477431291697633995321",
            "power_of_ten": -43,
            "display_lower": 0.5694609050999734
          },
          "first_proved_focal_tag": null,
          "first_proved_too_thin_tag": null,
          "sample_tag_denominator": 32768,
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
            "numerator": "-2265155209931693651491710579155646769183432",
            "power_of_ten": -41,
            "display_lower": -22.65155209931694
          },
          "all_principal_radius_lower": {
            "numerator": "-710064563751220703125000000000000000000000",
            "power_of_ten": -40,
            "display_lower": -71.00645637512208
          },
          "star_lower": {
            "numerator": "5793597699329268497213595723796738702086889",
            "power_of_ten": -43,
            "display_lower": 0.5793597699329267
          },
          "radial_normal_lower": {
            "numerator": "3708553991511085316391307372161317312501979",
            "power_of_ten": -43,
            "display_lower": 0.3708553991511085
          },
          "azimuth_degree_lower": {
            "numerator": "5653147936031326159416292084735992471900542",
            "power_of_ten": -43,
            "display_lower": 0.5653147936031325
          },
          "first_proved_focal_tag": null,
          "first_proved_too_thin_tag": null,
          "sample_tag_denominator": 32768,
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
            "numerator": "-4503760500411644842075705849210930705150225",
            "power_of_ten": -41,
            "display_lower": -45.03760500411646
          },
          "all_principal_radius_lower": {
            "numerator": "-1407293497323989868164062500000000000000000",
            "power_of_ten": -40,
            "display_lower": -140.72934973239902
          },
          "star_lower": {
            "numerator": "5699309810428616470420947920737140320222124",
            "power_of_ten": -43,
            "display_lower": 0.5699309810428616
          },
          "radial_normal_lower": {
            "numerator": "3676345323299982378211364113202770888882561",
            "power_of_ten": -43,
            "display_lower": 0.3676345323299982
          },
          "azimuth_degree_lower": {
            "numerator": "5571455412820707845120005476742474956086669",
            "power_of_ten": -43,
            "display_lower": 0.5571455412820707
          },
          "first_proved_focal_tag": null,
          "first_proved_too_thin_tag": 8034,
          "sample_tag_denominator": 32768,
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
            "numerator": "-5056773991284106976921955621677109000640449",
            "power_of_ten": -41,
            "display_lower": -50.56773991284108
          },
          "all_principal_radius_lower": {
            "numerator": "-1580005640983581542968750000000000000000000",
            "power_of_ten": -40,
            "display_lower": -158.00056409835818
          },
          "star_lower": {
            "numerator": "5675706916487458619095328749942215231720285",
            "power_of_ten": -43,
            "display_lower": 0.5675706916487457
          },
          "radial_normal_lower": {
            "numerator": "3663537220391757628456235928126829315340868",
            "power_of_ten": -43,
            "display_lower": 0.3663537220391757
          },
          "azimuth_degree_lower": {
            "numerator": "5551283702471107926038670365465203274478814",
            "power_of_ten": -43,
            "display_lower": 0.5551283702471107
          },
          "first_proved_focal_tag": null,
          "first_proved_too_thin_tag": 8025,
          "sample_tag_denominator": 32768,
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
            "numerator": "-5607209508193098378123208630413793933587467",
            "power_of_ten": -41,
            "display_lower": -56.07209508193099
          },
          "all_principal_radius_lower": {
            "numerator": "-1751894252300262451171875000000000000000000",
            "power_of_ten": -40,
            "display_lower": -175.18942523002627
          },
          "star_lower": {
            "numerator": "5652091904959952007379218920492702820248680",
            "power_of_ten": -43,
            "display_lower": 0.565209190495995
          },
          "radial_normal_lower": {
            "numerator": "3650546419782310617229023406217192214938886",
            "power_of_ten": -43,
            "display_lower": 0.365054641978231
          },
          "azimuth_degree_lower": {
            "numerator": "5531209532735013252143916329257008682442589",
            "power_of_ten": -43,
            "display_lower": 0.5531209532735012
          },
          "first_proved_focal_tag": null,
          "first_proved_too_thin_tag": 8021,
          "sample_tag_denominator": 32768,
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
            "numerator": "-6155103881547227885812670982380248505825077",
            "power_of_ten": -41,
            "display_lower": -61.55103881547229
          },
          "all_principal_radius_lower": {
            "numerator": "-1922971354722976684570312500000000000000000",
            "power_of_ten": -40,
            "display_lower": -192.2971354722977
          },
          "star_lower": {
            "numerator": "5628464894782065023753646586861021635909098",
            "power_of_ten": -43,
            "display_lower": 0.5628464894782064
          },
          "radial_normal_lower": {
            "numerator": "3637405679087756704285041048736219620990060",
            "power_of_ten": -43,
            "display_lower": 0.3637405679087756
          },
          "azimuth_degree_lower": {
            "numerator": "5511231458198802990940184590891416342786491",
            "power_of_ten": -43,
            "display_lower": 0.5511231458198802
          },
          "first_proved_focal_tag": null,
          "first_proved_too_thin_tag": 8018,
          "sample_tag_denominator": 32768,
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
            "numerator": "-670049329540061995984748941618681313649858",
            "power_of_ten": -40,
            "display_lower": -67.00493295400621
          },
          "all_principal_radius_lower": {
            "numerator": "-2093248754739761352539062500000000000000000",
            "power_of_ten": -40,
            "display_lower": -209.32487547397616
          },
          "star_lower": {
            "numerator": "5604825997589280764229263159430807009065719",
            "power_of_ten": -43,
            "display_lower": 0.560482599758928
          },
          "radial_normal_lower": {
            "numerator": "3624183227993207380701799770332023220753801",
            "power_of_ten": -43,
            "display_lower": 0.3624183227993207
          },
          "azimuth_degree_lower": {
            "numerator": "5491345169793438396226462382773468470284138",
            "power_of_ten": -43,
            "display_lower": 0.5491345169793437
          },
          "first_proved_focal_tag": null,
          "first_proved_too_thin_tag": 8016,
          "sample_tag_denominator": 32768,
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
            "numerator": "-885769290140023420181821851066566056634290",
            "power_of_ten": -40,
            "display_lower": -88.57692901400236
          },
          "all_principal_radius_lower": {
            "numerator": "-2766586716175079345703125000000000000000000",
            "power_of_ten": -40,
            "display_lower": -276.658671617508
          },
          "star_lower": {
            "numerator": "5510153840693991244362792811889660218393482",
            "power_of_ten": -43,
            "display_lower": 0.551015384069399
          },
          "radial_normal_lower": {
            "numerator": "3570917321468013578985502171663035939256814",
            "power_of_ten": -43,
            "display_lower": 0.3570917321468013
          },
          "azimuth_degree_lower": {
            "numerator": "5412714558300828907774369378758792003390673",
            "power_of_ten": -43,
            "display_lower": 0.5412714558300827
          },
          "first_proved_focal_tag": 8034,
          "first_proved_too_thin_tag": 8010,
          "sample_tag_denominator": 32768,
          "global_normal_tube_certified": false
        }
      ]
    }
  },
  {
    "kind": "cover",
    "level": 1,
    "settings": "{'quarter_cells': 2048, 'bits': 144, 'taylor_order': 4}",
    "data": {
      "all_cells_regular": true,
      "old_nonfinite_at_entrance": {
        "difference_of_radial_squares": {
          "count": 290,
          "first_sector": 489
        },
        "signed_square_in_Darboux_denominator": {
          "count": 105,
          "first_sector": 500
        }
      },
      "bits": 144,
      "quarter_count": 2048,
      "taylor_order": 4,
      "p0": "[1.0269 +/- 4.15e-5]",
      "v": "[0.168882246783599734414025218390641834296857 +/- 4.94e-44]",
      "entrance_chord_lower": {
        "numerator": "2778429206364445531137388273637162732628019",
        "power_of_ten": -42,
        "display_lower": 2.778429206364445
      },
      "tangent_norm_lower": {
        "numerator": "9987765578553080558776855468750000000000000",
        "power_of_ten": -43,
        "display_lower": 0.998776557855308
      },
      "cut_angular_curvature_lower": {
        "numerator": "3179229232482612133026123046875000000000000",
        "power_of_ten": -43,
        "display_lower": 0.31792292324826116
      },
      "analytic_inner_width_exists": true,
      "inner_width_quantified": false,
      "widths": [
        {
          "width": [
            0,
            1
          ],
          "all_time_all_angle_immersed": true,
          "whole_strip_embedded": true,
          "relative_Gram_exact_identity_on_regular_strip": true,
          "all_interval_j_lower": {
            "numerator": "5239425216746628351712095800457392669472489",
            "power_of_ten": -44,
            "display_lower": 0.05239425216746628
          },
          "all_principal_radius_lower": {
            "numerator": "-1560655923560261726379394531250000000000000",
            "power_of_ten": -42,
            "display_lower": -1.560655923560262
          },
          "star_lower": {
            "numerator": "5881214243599900520335766923686123131100114",
            "power_of_ten": -43,
            "display_lower": 0.5881214243599899
          },
          "radial_normal_lower": {
            "numerator": "3420725444466322384232324820658755227019960",
            "power_of_ten": -43,
            "display_lower": 0.3420725444466322
          },
          "azimuth_degree_lower": {
            "numerator": "5727370396979485257367060311454383483350524",
            "power_of_ten": -43,
            "display_lower": 0.5727370396979484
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
            "numerator": "-2832933461320300013203396455055184243050462",
            "power_of_ten": -41,
            "display_lower": -28.329334613203002
          },
          "all_principal_radius_lower": {
            "numerator": "-844725617766380310058593750000000000000000",
            "power_of_ten": -40,
            "display_lower": -84.47256177663805
          },
          "star_lower": {
            "numerator": "5857988298281090955227555452850423492738120",
            "power_of_ten": -43,
            "display_lower": 0.5857988298281089
          },
          "radial_normal_lower": {
            "numerator": "3416042520622861606143693463141878797101504",
            "power_of_ten": -43,
            "display_lower": 0.3416042520622861
          },
          "azimuth_degree_lower": {
            "numerator": "5708914227317819810320206445553134624085154",
            "power_of_ten": -43,
            "display_lower": 0.5708914227317818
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
            "numerator": "-5630749454392360042527702539443060451293946",
            "power_of_ten": -41,
            "display_lower": -56.30749454392361
          },
          "all_principal_radius_lower": {
            "numerator": "-1664118865728378295898437500000000000000000",
            "power_of_ten": -40,
            "display_lower": -166.41188657283786
          },
          "star_lower": {
            "numerator": "5834316422230863606731952589698669881031959",
            "power_of_ten": -43,
            "display_lower": 0.5834316422230863
          },
          "radial_normal_lower": {
            "numerator": "3411365702335654066636186048709650856910015",
            "power_of_ten": -43,
            "display_lower": 0.34113657023356536
          },
          "azimuth_degree_lower": {
            "numerator": "5687849899980111546374435910844032746026094",
            "power_of_ten": -43,
            "display_lower": 0.5687849899980111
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
            "numerator": "-1111163004732492006609863010457536800319166",
            "power_of_ten": -40,
            "display_lower": -111.11630047324921
          },
          "all_principal_radius_lower": {
            "numerator": "-3269292123317718505859375000000000000000000",
            "power_of_ten": -40,
            "display_lower": -326.9292123317719
          },
          "star_lower": {
            "numerator": "5787655614319645746983230555928314294454821",
            "power_of_ten": -43,
            "display_lower": 0.5787655614319644
          },
          "radial_normal_lower": {
            "numerator": "3387099058888652149580646664495610661232961",
            "power_of_ten": -43,
            "display_lower": 0.3387099058888652
          },
          "azimuth_degree_lower": {
            "numerator": "5646617612017158698820110603680691839321312",
            "power_of_ten": -43,
            "display_lower": 0.5646617612017157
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
            "numerator": "-2165499947625340798168873902227764373670627",
            "power_of_ten": -40,
            "display_lower": -216.5499947625341
          },
          "all_principal_radius_lower": {
            "numerator": "-636498115539550781250000000000000000000000",
            "power_of_ten": -39,
            "display_lower": -636.4981155395509
          },
          "star_lower": {
            "numerator": "5696815409193184670480594595469839158421902",
            "power_of_ten": -43,
            "display_lower": 0.5696815409193183
          },
          "radial_normal_lower": {
            "numerator": "3333390123420641514062835150424042407790480",
            "power_of_ten": -43,
            "display_lower": 0.3333390123420641
          },
          "azimuth_degree_lower": {
            "numerator": "5567410334826955975417949532336926197551884",
            "power_of_ten": -43,
            "display_lower": 0.5567410334826954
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
            "numerator": "-4132674794313274006151890657507344289164528",
            "power_of_ten": -40,
            "display_lower": -413.26747943132744
          },
          "all_principal_radius_lower": {
            "numerator": "-1214703203201293945312500000000000000000000",
            "power_of_ten": -39,
            "display_lower": -1214.7032032012942
          },
          "star_lower": {
            "numerator": "5523478716496688674328771998027483427552120",
            "power_of_ten": -43,
            "display_lower": 0.5523478716496688
          },
          "radial_normal_lower": {
            "numerator": "3224463169457232180522878166371318213773722",
            "power_of_ten": -43,
            "display_lower": 0.3224463169457232
          },
          "azimuth_degree_lower": {
            "numerator": "5419951463411422630393782783528450856504614",
            "power_of_ten": -43,
            "display_lower": 0.5419951463411421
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
            "numerator": "-764089118533630621971339189977086419035146",
            "power_of_ten": -39,
            "display_lower": -764.0891185336308
          },
          "all_principal_radius_lower": {
            "numerator": "-2245861444473266601562500000000000000000000",
            "power_of_ten": -39,
            "display_lower": -2245.861444473267
          },
          "star_lower": {
            "numerator": "5201720036129447401524677108417662290945583",
            "power_of_ten": -43,
            "display_lower": 0.5201720036129446
          },
          "radial_normal_lower": {
            "numerator": "3021376870214111889918139686793630411364077",
            "power_of_ten": -43,
            "display_lower": 0.30213768702141114
          },
          "azimuth_degree_lower": {
            "numerator": "5157767349338406898956476113039872277985553",
            "power_of_ten": -43,
            "display_lower": 0.5157767349338406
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
            "numerator": "-844902235302386984595790305702827554387438",
            "power_of_ten": -39,
            "display_lower": -844.9022353023871
          },
          "all_principal_radius_lower": {
            "numerator": "-2483392723083496093750000000000000000000000",
            "power_of_ten": -39,
            "display_lower": -2483.3927230834965
          },
          "star_lower": {
            "numerator": "5125282138587007653603732324146397955941050",
            "power_of_ten": -43,
            "display_lower": 0.5125282138587006
          },
          "radial_normal_lower": {
            "numerator": "2973450935224807375028147418203480040230723",
            "power_of_ten": -43,
            "display_lower": 0.2973450935224807
          },
          "azimuth_degree_lower": {
            "numerator": "5097482607091604239830498654986988975207008",
            "power_of_ten": -43,
            "display_lower": 0.5097482607091604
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
            "numerator": "-923439164713710435275694079055948502544785",
            "power_of_ten": -39,
            "display_lower": -923.4391647137105
          },
          "all_principal_radius_lower": {
            "numerator": "-2714233671188354492187500000000000000000000",
            "power_of_ten": -39,
            "display_lower": -2714.233671188355
          },
          "star_lower": {
            "numerator": "5050159470138935476436651646876389921580109",
            "power_of_ten": -43,
            "display_lower": 0.5050159470138934
          },
          "radial_normal_lower": {
            "numerator": "2926816119408327840239393291892082722418363",
            "power_of_ten": -43,
            "display_lower": 0.29268161194083275
          },
          "azimuth_degree_lower": {
            "numerator": "5038928217944509977188702176760219786836063",
            "power_of_ten": -43,
            "display_lower": 0.5038928217944509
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
            "numerator": "-999882950123902814021520598863928085661730",
            "power_of_ten": -39,
            "display_lower": -999.8829501239029
          },
          "all_principal_radius_lower": {
            "numerator": "-2938922321319580078125000000000000000000000",
            "power_of_ten": -39,
            "display_lower": -2938.9223213195805
          },
          "star_lower": {
            "numerator": "4976244010323755992288623599774173743572079",
            "power_of_ten": -43,
            "display_lower": 0.49762440103237554
          },
          "radial_normal_lower": {
            "numerator": "2881372867485200289562400796723034471433700",
            "power_of_ten": -43,
            "display_lower": 0.28813728674851996
          },
          "azimuth_degree_lower": {
            "numerator": "4981962554774632056180070338084052027386848",
            "power_of_ten": -43,
            "display_lower": 0.49819625547746316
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
            "numerator": "-1074393471500726756722793472104455243425687",
            "power_of_ten": -39,
            "display_lower": -1074.393471500727
          },
          "all_principal_radius_lower": {
            "numerator": "-3157928592681884765625000000000000000000000",
            "power_of_ten": -39,
            "display_lower": -3157.928592681885
          },
          "star_lower": {
            "numerator": "4903441553084280729771558096428397148042900",
            "power_of_ten": -43,
            "display_lower": 0.490344155308428
          },
          "radial_normal_lower": {
            "numerator": "2837033678890483091402066326650033374755759",
            "power_of_ten": -43,
            "display_lower": 0.28370336788904826
          },
          "azimuth_degree_lower": {
            "numerator": "4926462173520357150885897662717973477610766",
            "power_of_ten": -43,
            "display_lower": 0.4926462173520357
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
            "numerator": "-1355683783607261024088720664837179791821425",
            "power_of_ten": -39,
            "display_lower": -1355.6837836072611
          },
          "all_principal_radius_lower": {
            "numerator": "-3984715738296508789062500000000000000000000",
            "power_of_ten": -39,
            "display_lower": -3984.7157382965092
          },
          "star_lower": {
            "numerator": "4621847510699631081145211842426919366032271",
            "power_of_ten": -43,
            "display_lower": 0.46218475106996304
          },
          "radial_normal_lower": {
            "numerator": "2669294641721341209167624845109711941228653",
            "power_of_ten": -43,
            "display_lower": 0.2669294641721341
          },
          "azimuth_degree_lower": {
            "numerator": "4717128444580871018079382897178922174933445",
            "power_of_ten": -43,
            "display_lower": 0.47171284445808703
          },
          "first_proved_focal_tag": 2010,
          "first_proved_too_thin_tag": 2004,
          "sample_tag_denominator": 8192,
          "global_normal_tube_certified": false
        }
      ]
    }
  },
  {
    "kind": "cover",
    "level": 1,
    "settings": "{'quarter_cells': 8192, 'bits': 176, 'taylor_order': 4}",
    "data": {
      "all_cells_regular": true,
      "old_nonfinite_at_entrance": {
        "difference_of_radial_squares": {
          "count": 155,
          "first_sector": 2020
        },
        "signed_square_in_Darboux_denominator": {
          "count": 240,
          "first_sector": 2068
        }
      },
      "bits": 176,
      "quarter_count": 8192,
      "taylor_order": 4,
      "p0": "[1.02692 +/- 5.55e-6]",
      "v": "[0.1688822467835997344140252183906418342968570187593134 +/- 5.81e-53]",
      "entrance_chord_lower": {
        "numerator": "2779459599854969360395820602056546948124222",
        "power_of_ten": -42,
        "display_lower": 2.779459599854969
      },
      "tangent_norm_lower": {
        "numerator": "9996942756697535514831542968750000000000000",
        "power_of_ten": -43,
        "display_lower": 0.9996942756697534
      },
      "cut_angular_curvature_lower": {
        "numerator": "3179677552543580532073974609375000000000000",
        "power_of_ten": -43,
        "display_lower": 0.317967755254358
      },
      "analytic_inner_width_exists": true,
      "inner_width_quantified": false,
      "widths": [
        {
          "width": [
            0,
            1
          ],
          "all_time_all_angle_immersed": true,
          "whole_strip_embedded": true,
          "relative_Gram_exact_identity_on_regular_strip": true,
          "all_interval_j_lower": {
            "numerator": "1599765079590532414376696875490408470157232",
            "power_of_ten": -43,
            "display_lower": 0.15997650795905322
          },
          "all_principal_radius_lower": {
            "numerator": "-1100038433447480201721191406250000000000000",
            "power_of_ten": -42,
            "display_lower": -1.1000384334474804
          },
          "star_lower": {
            "numerator": "5886697963160197108664365978908454021031276",
            "power_of_ten": -43,
            "display_lower": 0.5886697963160196
          },
          "radial_normal_lower": {
            "numerator": "3718004348202368258932352171241333851316264",
            "power_of_ten": -43,
            "display_lower": 0.3718004348202368
          },
          "azimuth_degree_lower": {
            "numerator": "5732451875743827395154056276179246457123782",
            "power_of_ten": -43,
            "display_lower": 0.5732451875743826
          },
          "first_proved_focal_tag": null,
          "first_proved_too_thin_tag": null,
          "sample_tag_denominator": 32768,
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
            "numerator": "-1963518227225189823925583857677734485128038",
            "power_of_ten": -42,
            "display_lower": -1.96351822722519
          },
          "all_principal_radius_lower": {
            "numerator": "-7090857081115245819091796875000000000000000",
            "power_of_ten": -42,
            "display_lower": -7.090857081115247
          },
          "star_lower": {
            "numerator": "5880970848518047731021289504164662610338667",
            "power_of_ten": -43,
            "display_lower": 0.5880970848518047
          },
          "radial_normal_lower": {
            "numerator": "3717312586029503377746469155451812333588246",
            "power_of_ten": -43,
            "display_lower": 0.3717312586029503
          },
          "azimuth_degree_lower": {
            "numerator": "5729996269597277746262645794447881271959240",
            "power_of_ten": -43,
            "display_lower": 0.5729996269597276
          },
          "first_proved_focal_tag": null,
          "first_proved_too_thin_tag": null,
          "sample_tag_denominator": 32768,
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
            "numerator": "-4087657311816521723682886336823233915320776",
            "power_of_ten": -42,
            "display_lower": -4.087657311816523
          },
          "all_principal_radius_lower": {
            "numerator": "-1317231256514787673950195312500000000000000",
            "power_of_ten": -41,
            "display_lower": -13.172312565147879
          },
          "star_lower": {
            "numerator": "5874395888498253649546848007210396539285728",
            "power_of_ten": -43,
            "display_lower": 0.5874395888498253
          },
          "radial_normal_lower": {
            "numerator": "3716606773601259411852591377999540756059285",
            "power_of_ten": -43,
            "display_lower": 0.37166067736012587
          },
          "azimuth_degree_lower": {
            "numerator": "5724201532442316903718966633521895205233204",
            "power_of_ten": -43,
            "display_lower": 0.5724201532442316
          },
          "first_proved_focal_tag": null,
          "first_proved_too_thin_tag": null,
          "sample_tag_denominator": 32768,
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
            "numerator": "-832764836395107617306146406567592112802143",
            "power_of_ten": -41,
            "display_lower": -8.327648363951077
          },
          "all_principal_radius_lower": {
            "numerator": "-2530664838850498199462890625000000000000000",
            "power_of_ten": -41,
            "display_lower": -25.306648388504986
          },
          "star_lower": {
            "numerator": "5861233565055231561247400126847709861476950",
            "power_of_ten": -43,
            "display_lower": 0.586123356505523
          },
          "radial_normal_lower": {
            "numerator": "3715116945357445472331605774021220482532034",
            "power_of_ten": -43,
            "display_lower": 0.3715116945357445
          },
          "azimuth_degree_lower": {
            "numerator": "5712529370135375289028129129428562070513298",
            "power_of_ten": -43,
            "display_lower": 0.5712529370135374
          },
          "first_proved_focal_tag": null,
          "first_proved_too_thin_tag": null,
          "sample_tag_denominator": 32768,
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
            "numerator": "-1676994478011457963249390403039409757303770",
            "power_of_ten": -41,
            "display_lower": -16.76994478011458
          },
          "all_principal_radius_lower": {
            "numerator": "-4946228760480880737304687500000000000000000",
            "power_of_ten": -41,
            "display_lower": -49.462287604808814
          },
          "star_lower": {
            "numerator": "5834902985223935436989200410839053529030688",
            "power_of_ten": -43,
            "display_lower": 0.5834902985223934
          },
          "radial_normal_lower": {
            "numerator": "3711889893037979863934710820140374095304809",
            "power_of_ten": -43,
            "display_lower": 0.37118898930379796
          },
          "azimuth_degree_lower": {
            "numerator": "5689243835491257497662859866144764521838213",
            "power_of_ten": -43,
            "display_lower": 0.5689243835491257
          },
          "first_proved_focal_tag": null,
          "first_proved_too_thin_tag": null,
          "sample_tag_denominator": 32768,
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
            "numerator": "-3350651402495876093466055392483287582472571",
            "power_of_ten": -41,
            "display_lower": -33.50651402495877
          },
          "all_principal_radius_lower": {
            "numerator": "-974223937392234802246093750000000000000000",
            "power_of_ten": -40,
            "display_lower": -97.4223937392235
          },
          "star_lower": {
            "numerator": "5782218334806293280245552649718354404551819",
            "power_of_ten": -43,
            "display_lower": 0.5782218334806292
          },
          "radial_normal_lower": {
            "numerator": "3704456343899398075584557946789302224311230",
            "power_of_ten": -43,
            "display_lower": 0.37044563438993977
          },
          "azimuth_degree_lower": {
            "numerator": "5643066410484313072159949013989352438942755",
            "power_of_ten": -43,
            "display_lower": 0.5643066410484312
          },
          "first_proved_focal_tag": null,
          "first_proved_too_thin_tag": null,
          "sample_tag_denominator": 32768,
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
            "numerator": "-664115510331342915647335918106468263157512",
            "power_of_ten": -40,
            "display_lower": -66.4115510331343
          },
          "all_principal_radius_lower": {
            "numerator": "-1930260205268859863281250000000000000000000",
            "power_of_ten": -40,
            "display_lower": -193.02602052688601
          },
          "star_lower": {
            "numerator": "5676756884146710795452127052896473757176127",
            "power_of_ten": -43,
            "display_lower": 0.567675688414671
          },
          "radial_normal_lower": {
            "numerator": "3649010153073656669723702163948106000135637",
            "power_of_ten": -43,
            "display_lower": 0.36490101530736563
          },
          "azimuth_degree_lower": {
            "numerator": "5552378684644685875543454617680777028795030",
            "power_of_ten": -43,
            "display_lower": 0.5552378684644684
          },
          "first_proved_focal_tag": null,
          "first_proved_too_thin_tag": 8038,
          "sample_tag_denominator": 32768,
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
            "numerator": "-745241704680971636249896286488881477813562",
            "power_of_ten": -40,
            "display_lower": -74.52417046809718
          },
          "all_principal_radius_lower": {
            "numerator": "-2165873475074768066406250000000000000000000",
            "power_of_ten": -40,
            "display_lower": -216.58734750747684
          },
          "star_lower": {
            "numerator": "5650372680639012132435394736897725700421506",
            "power_of_ten": -43,
            "display_lower": 0.5650372680639011
          },
          "radial_normal_lower": {
            "numerator": "3633894407774565500583711244530148805947452",
            "power_of_ten": -43,
            "display_lower": 0.3633894407774565
          },
          "azimuth_degree_lower": {
            "numerator": "5530039396935516884134921180469101372545148",
            "power_of_ten": -43,
            "display_lower": 0.5530039396935515
          },
          "first_proved_focal_tag": null,
          "first_proved_too_thin_tag": 8033,
          "sample_tag_denominator": 32768,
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
            "numerator": "-825928618483149789180008956762530880904341",
            "power_of_ten": -40,
            "display_lower": -82.592861848315
          },
          "all_principal_radius_lower": {
            "numerator": "-2400175249576568603515625000000000000000000",
            "power_of_ten": -40,
            "display_lower": -240.0175249576569
          },
          "star_lower": {
            "numerator": "5623981049791721732700867725737012721059994",
            "power_of_ten": -43,
            "display_lower": 0.5623981049791721
          },
          "radial_normal_lower": {
            "numerator": "3618720541366072409210928780560768681461972",
            "power_of_ten": -43,
            "display_lower": 0.36187205413660717
          },
          "azimuth_degree_lower": {
            "numerator": "5507828429738708821778224124608472179920556",
            "power_of_ten": -43,
            "display_lower": 0.5507828429738708
          },
          "first_proved_focal_tag": null,
          "first_proved_too_thin_tag": 8029,
          "sample_tag_denominator": 32768,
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
            "numerator": "-906183508736193310998685622542434013928483",
            "power_of_ten": -40,
            "display_lower": -90.61835087361935
          },
          "all_principal_radius_lower": {
            "numerator": "-2633187873363494873046875000000000000000000",
            "power_of_ten": -40,
            "display_lower": -263.31878733634954
          },
          "star_lower": {
            "numerator": "5597582053909975799386793874589627794549057",
            "power_of_ten": -43,
            "display_lower": 0.5597582053909975
          },
          "radial_normal_lower": {
            "numerator": "3603563884110630524166730803642186894098934",
            "power_of_ten": -43,
            "display_lower": 0.360356388411063
          },
          "azimuth_degree_lower": {
            "numerator": "5485743541759582442666978908324372819727655",
            "power_of_ten": -43,
            "display_lower": 0.5485743541759581
          },
          "first_proved_focal_tag": null,
          "first_proved_too_thin_tag": 8026,
          "sample_tag_denominator": 32768,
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
            "numerator": "-986013443171107569119459908397552484192075",
            "power_of_ten": -40,
            "display_lower": -98.60134431711077
          },
          "all_principal_radius_lower": {
            "numerator": "-2864932982921600341796875000000000000000000",
            "power_of_ten": -40,
            "display_lower": -286.4932982921601
          },
          "star_lower": {
            "numerator": "5571175743170661277613920830804165957724206",
            "power_of_ten": -43,
            "display_lower": 0.557117574317066
          },
          "radial_normal_lower": {
            "numerator": "3588351164535958277500697441150401103622092",
            "power_of_ten": -43,
            "display_lower": 0.3588351164535958
          },
          "azimuth_degree_lower": {
            "numerator": "5463782549844836773483513837369843225527455",
            "power_of_ten": -43,
            "display_lower": 0.5463782549844836
          },
          "first_proved_focal_tag": null,
          "first_proved_too_thin_tag": 8023,
          "sample_tag_denominator": 32768,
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
            "numerator": "-1301218517937497495596762536522712259574153",
            "power_of_ten": -40,
            "display_lower": -130.12185179374978
          },
          "all_principal_radius_lower": {
            "numerator": "-3779650650024414062500000000000000000000000",
            "power_of_ten": -40,
            "display_lower": -377.96506500244146
          },
          "star_lower": {
            "numerator": "5465478345912389329220476086705906479266825",
            "power_of_ten": -43,
            "display_lower": 0.5465478345912388
          },
          "radial_normal_lower": {
            "numerator": "3527888931868616011499870285383785545393965",
            "power_of_ten": -43,
            "display_lower": 0.3527888931868615
          },
          "azimuth_degree_lower": {
            "numerator": "5377136000082083227073064787199382039264552",
            "power_of_ten": -43,
            "display_lower": 0.5377136000082082
          },
          "first_proved_focal_tag": 8039,
          "first_proved_too_thin_tag": 8016,
          "sample_tag_denominator": 32768,
          "global_normal_tube_certified": false
        }
      ]
    }
  },
  {
    "kind": "receipt",
    "data": {
      "entry_wall_ns_including_import": 16221900751,
      "source_sha256": "2e199b3a36bb363f2758b1c3d5744af8e0b4e64f633a7ab4a518dbf837d94d89",
      "commit": "ad62433dfd7230da075225a930a2a47942ef1ce3",
      "run": "47054985434",
      "contained_inner_ns": 16046891245,
      "status": "same two registered curve definitions enclosed",
      "error": null,
      "summary_bytes": 54846,
      "summary_sha256": "097384e661f16e48ba9532a8b9e0a32254e75aa7535f50a756c6e9309850e8ab"
    }
  }
]
```
