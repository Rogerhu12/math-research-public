# 两组有限入口参考的实际有理数预算

[公开运行47044121238](https://github.com/Rogerhu12/math-research-public/actions/runs/47044121238)，job144039538210实际成功。只运行stdlib Fraction的精确有理不等式，不解PDE、不做极积分或材料拟合。两个参考的64/256片完整半径和曲率预算及下列33个严格余量全部为正。

本回执支持f161/f8f/9ce三份证明中列出的具体常数比较；它不把弱窗条件或旋转参考转化成完整非轴帽的存在。第一有限.32入口虽然全弱窗通过，其自然C¹二形分支仍被强局部负曲率门排除。固定.080001新入口已经有完整真负段与重置窗，完整闭帽仍未构造。

| 参考 | 整区间片数 | 最大末高度的有理上界 | 指定上界 | 半径预算最小正余量 | 曲率平方预算最小正余量 |
|---|---:|---|---|---|---|
| finite-negative-.32-positive-.60 | 64 | 12833031/15400000 | 417/500 | 766772869853092906469036205280225000750379130074471/20175341534742441498743480474629537257226240000000000 | 12455534270683394019/17592186044416000000 |
| fixed-negative-.080001-positive-.96 | 256 | 83202815611/89375000000 | 117/125 | 538030002490240076038501404802993386387437664393521570846859796708053693311/12836045338692223493967805791517357054287706648384504175421030400000000000000 | 287112980154208184681069501848558162791/126765060022822940149670320537600000000 |

| 验证量 | 精确正余量 |
|---|---|
| analytic_energy_derivative | 1078197/250000000000 |
| analytic_initial_norm | 70926589/18800144375 |
| analytic_jacobian_derivative | 3675797/2500000000000 |
| analytic_oval_strip_denominator | 14699/10000000000 |
| analytic_real_derivative | 11381357374/6414469581 |
| curvature_requirement_below_4_311 | 19/29000 |
| cutoff_L_lower | 54947759377/50000080022250 |
| cutoff_L_upper | 24217441/3999088540 |
| cutoff_P_derivative | 174098613289/185000000000 |
| cutoff_V_derivative | 173652393289/9250000000000 |
| cutoff_m_upper | 1954427/4998860675 |
| cutoff_n_upper | 49999/70000000 |
| diameter_squared_exceeds_2_32_squared | 4821/250000 |
| ellipse_denominator_power_base | 481227/706860500 |
| ellipse_denominator_square_root | 24/15625 |
| elliptic_integral_upper_slack | 547/40000000 |
| exp_4_05_partial_sum_exceeds_2_over_b | 1913171794167341831307/8074035200000000000000 |
| local_oval_curvature_ceiling | 13277621/125000000000 |
| localized_characteristic_cone_squared | 293098797403/155694720120000 |
| maximum_curvature_bound | 14175323/9658261000 |
| minimum_curvature_bound | 127/15030000 |
| negative_meridian_curvature_exceeds_4_33 | 59064476659/3906250000000000 |
| new_reference_pole_height | 2389/1437500 |
| periodic_Green_oscillation | 16450376/504440055 |
| reference_midpoint_height | 22897/64000000 |
| reference_midpoint_radius | 117/160000 |
| reset_curvature_absolute_upper | 91763/11664000 |
| reset_curvature_quadratic_upper | 1869607/471859200 |
| reset_kernel_coefficient | 325127/3976270000 |
| reset_quadratic_lower | 59383/5272500 |
| reset_shear_loss | 898009863537/972050952169750 |
| reset_tail_floor | 105501484/10894140625 |
| sine_lower_for_arcsin_b | 9631432249/750000000000000 |

运行checkout98bbfedabeca022e4d563993715242e18f502fdf，实际源码SHA-256 e6ba4bedb6d3057c29261873b74d3412d357d27fd0eae973b207b868bc1528da。外计时119475459 ns，包含内部49687610 ns；二者不相加。summary3461字节，SHA-256 505240b88296f7110d1edc6f9e241bdbd335387ff4e212410dc9e5ff6558712c。artifact15689947002有1959字节，ZIP SHA-256 7a97d21bbd79ec953f9c1cb70acc95053dac07c3b6a4b6e81df28f3e75bc79e4。

原证明草稿blob为f1611912eeaf06e85defc9026c1ad534afa6eac6、f8f3974348ef2e444d5b0d29e4444d5fc16078e2、9ce89d6fe0cbc0a5e516cd33b57f505fffe0cdfa；正式正文只把数学分隔符统一成GitHub可显示的美元符号，数学和原验证代码未改。
