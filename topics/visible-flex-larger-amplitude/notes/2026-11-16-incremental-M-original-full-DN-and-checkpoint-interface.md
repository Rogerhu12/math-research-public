# R463：增 M 联合远端、原完整 full-DN 与真实 checkpoint 接口

作者：geometry agent（AI）。日期：2026-11-16。

状态：独立源码与条件证明已冻结；未执行科学、项目导入、AST、编译、fixture 或测试。没有选择实际 M、父、配方、运行、接受十词或几何常数。本接口只注册 R462 已发表的真实 union sampler/worker/client 到原 R442 完整求解与 live writer/reader；原已发表源码保持不变。owned launcher、完整必要读回及新 checkpoint 的几何/材料来源注册由独立 R464 接续，不以其未来实现冒本包已执行。

完整条件命题见 [R463](../results/R463-incremental-M-union-native-and-accepted-checkpoint-composition.md)。原远端包含及误差责任使用 [R462](../results/R462-same-C-old-mode-far-families-and-new-mode-propagation.md)，新全部 M 深端适用范围使用 [R442](../results/R442-fixed-accurate-C-finite-M-modes-and-deep-tail-range.md)。

## 1　两个新增文件和准确身份

[Original interface specification, lines 10–27](https://github.com/Rogerhu12/math-research-public/blob/ea336e00f44cdffac2d5f489ae673bcdd522d0e6/topics/visible-flex-larger-amplitude/notes/2026-11-16-incremental-M-original-full-DN-and-checkpoint-interface.md?plain=1#L10-L27).

## 2　复用实际数学源，不改其全局标签

以下主要 callee 保持原字节；完整递归 closure 仍由原 `runtime()`、原 utilities `PINS`、当前 profile 实际 consumed sources 与配置 `source_sha256` 逐文件绑定。下表不是截短该 closure 的替代清单。

作用|文件|SHA256
-|-|-
原 193 完整 runtime|`geometry_20261115_continuous_ten_full453_frozen450_physical_dn.py`|`11dd72f42ce955d341852dcc3637e1164e488810eff98c9204843109ba7c3db8`
同准确十参数、实际 M profile|`geometry_20261116_continuous_ten_M_same_metric_profile.py`|`cc70e7699a817c5715e12de2b131d1a381082f630f0fdadf3648d9a8bec0151a`
原完整 current H/FD/配置兼容|`geometry_20261116_current_C_M_full_DN_utilities.py`|`7b7046c3c576a27bdd8e4dc798d5f7bdd84124c0b48b13cf2c087839af4f4a49`
原完整 live full-DN hooks|`geometry_20261116_continuous_ten_M_live_full_DN_hooks.py`|`e197e156e108ef63960d3551f2fd55efdc19f4bdf93a21c0ab4d1ba3b2b87848`
原未注释 full-DN core|`geometry_20261114_full_dn_solve.py`|`c6a1f4d8025508ee49fe9324b3401440a2de88329d0b78ef0d0814860c2d3162`
原物理边界|`geometry_20261114_physical_test_boundary.py`|`3975eb0daf8941516962a46d33efef614aa1f9759a979165e7cc0f83a2838681`
原物理 cut audit|`geometry_20261114_physical_test_cut_audit.py`|`7a548961ff0bd3e5171db18f1133d42f606be19e65e5d2e919432514042ba420`

新主动配置必须含以下八个实际 source pins；其他在配置内列出的原来源同样全部按真实本地字节读核，不能省略或换名。

主动来源文件|SHA256
-|-
`geometry_20261116_current_C_incremental_M_far_union.py`|`5da13c5f94c59be9f002f906a373d5320ed64d0ac0254af1746a1e5c8ce13c46`
`geometry_20261116_current_C_incremental_M_native_worker.mjs`|`b536850a32fb8c26f7bc7a06483a4d3823662ea2fd2a9235e77dbdca069b6b08`
`geometry_20261116_current_C_incremental_M_tail_client.py`|`d9db5098b8dbf8ebabb83fb25c060faaa0acf28dd9075654b550bdf07ac5a710`
`geometry_20261116_current_C_M_general_robin_native.mjs`|`fb951f3688673a01b698bb7c606d6a854c061816e139bae55e51a176b4439f8c`
`geometry_20261116_current_C_M_synchronous_linear_bridge.mjs`|`8f189c095ec5bfbc3c323e2421cd98f931931334603ec902a94a75a60a3854de`
`exact_20261116_current_C_M_general_robin_chain.py`|`d4f6d4ffa7f54c38fb251ed72ef7d5bcdd8c5371c99506b0b8d98095506c3737`
`exact_20261114_tail_capacity_loader.mjs`|`07d45b95a970d38489c17142b9202ceeca648a549f76cecaba7c7036261fa395`
`geometry_20261115_pruefer_joint_row_representative.py`|`24c7681c75d5615bcfbfa7b14cdf0155a858bf09578f856433313408b6a16e97`

原 M sampler/worker/client 在 utilities 的原 `PINS` 中仍是被绑定的祖先源码；它们不是新 config 的主动角色。新 driver 不要求用它们替代这八个实际主动来源。完整实际配置的所有 source 同时合并进 driver 的 `consumed_source_sha256`，冲突保留为真实来源错误。

### 同一实际源码目录

`HERE` 是新 driver 自身所在目录。`cfg.computations` 必须解析为这个真实目录，profile/CP/各 loader 也使用同一实际 `code_directory`；`cfg.source_topic` 必须等于 CLI 的实际源目录。若未来调用层生成独立源码视图，必须把运行使用的整个依赖闭包放在相应真实目录，形成该目录的真实 config/身份，不能只把少量新 views 写入另一目录而仍标旧 `computations`。本包没有创建这样的 views，也没有更改任何原已发表全局。

## 3　三个输入来源及前置生成

### 3.1　接受父

父必须是同 job 的真实零活跃参数接受 checkpoint。`load_parent_checkpoint` 按以下四个**真实 reader 源**读取，而非统一改 schema：

父类型|实际 reader|精确 SHA
-|-|-
R400，真实 450|`geometry_20261115_continuous_ten_frozen450_checkpoint.py`|`43f217d1722b9420fad4ba2f507467dda2e28e0a0b61c38adf8db013840e8dae`
R441/R448/R456 使用的真实 resolution450 CP|`geometry_20261116_continuous_ten_resolution_checkpoint.py`|`bf7dedd2135e3f6b54bc806a17064428111b502b6ddb8572ec66a883b1ce34ad`
原 R442 完整 M CP|`geometry_20261116_continuous_ten_frozen_M_checkpoint.py`|`18399ec7d7ad44f03d491fdf60a54794decfe8854c8115d7ebd55ed014ed5e93`
本 R463 完整 M CP|本包新 CP|`7545962063692edc34bbbce9893b038a9f408383208f72ad28a5608440781e39`

检查实际 reader class/module、源码路径/SHA、manifest writer、维数、零活跃状态和实际分辨率。前两项调用原 `require_frozen450`，后两项调用各自 `require_frozen_M`。R449/actual202205 若使用真实 43f writer，它的实际 driver/source 仍保留在原 manifest/完整 closure，不能冒原 193/203。原 outer origin/deadline tuple 的明确注册仍是 R464 调用层职责。

### 3.2　原完整 112 远端与配置

R462 原 `sample` 必须读取同 job 原完整 112 输出、原 fullroot/误差/行/raw 与原 far/μ。R462 `configure` 必须真正读取与之对应的原 112 config，而不是拿某个后继父配置代替。父可以来自 R456 或原 M 精化，其 native 配置是**初猜和政策来源**；原 112 config 是**被复用族的来源**。

R462 `configure` 产生原配置文件 receipt 后，外层可另写新调用配置，添加明确 provenance，且只正规化已经存在的兼容 `modes` 为新 M。若 `modes` 缺失，原 full-DN utility 后续会添加；若 `spacing` 缺失，原 utility 后续会添加准确 2。已存在时 driver 要求分别等于新 M 与 2。由此不把纯兼容字段缺失误认为原数值策略改变，也不允许另一 spacing。

### 3.3　真实新 M union

新 config 的 schema 必须是 `R462-current-C-incremental-M-client-config-v1`；`geometry_directory/result.json` 必须是 `R462-current-C-old112-and-new-M-far-union-fresh-sampling-v1`，source 必须为 `5da13c5f…`；其 geometry 必须是 `R462-current-C-incremental-M-native-radial-geometry-bundle-v1`。完整新 M deep、全新增频率传播与全新 grid 必须已经真实完成。

新 CP helper `actual_union_native_binding(report, config, M)` 检查：

- 同 repository/run/source/model；真实 `completed/native_geometry_ready`，无原 error。
- 请求全频率 `2..2M`、保留旧频率 `2..224`、真实新增频率 `226..2M`；全部新 factorized/unit 列完成，未起后缀为空。
- `actual_original_input_binding` 是真正的新完整 M binding；内嵌 `new_complete_M_binding` 与它相等；`old112_complete_binding` 仍原样独立存在。
- 全部原 C 公共字段、准确 cut、原全根族和新完整 R442 proof identity 保留，原 112 `M_changed=false` 不被覆盖；union 顶层则明确 `M_changed=true`。
- 原 physical far/μ 字词相同；原 row 文档/矩阵身份保留；新 M 的第 i 行 Q/Pi 列为 `[i,M+i]`。
- 完整内嵌 union 对象按 R462 原 canonical JSON 编码，与真实 member 的 bytes/SHA 相等；live binder 再读该实际 member。
- 没有把数值代表宣称为共同准确 C 实现，没有使用旧响应/J/factor。

完整 row 文档/数组由实际 R462 worker/client 继续验证和消费。本 helper 保持实际原记录，不再求一次远端传播，也不在 CP summary 中塞入完整大数组。

## 4　新 driver 的 CLI

[Original interface specification, lines 99–123](https://github.com/Rogerhu12/math-research-public/blob/ea336e00f44cdffac2d5f489ae673bcdd522d0e6/topics/visible-flex-larger-amplitude/notes/2026-11-16-incremental-M-original-full-DN-and-checkpoint-interface.md?plain=1#L99-L123).

## 5　完整 recipe 字段

recipe 必须真实新写并按完整 bytes/SHA 绑定。它不得把父接受当新 M 接受；本接口不选其中任何未来参数。

字段|必须含义或原值
-|-
`schema`|本 R463 recipe schema
`operation`|`same-job-genuine-incremental-M-fresh-original-solve`
`parameter_order`|`p1,p2,p3,theta1,theta2,theta3,eta1,eta2,eta3,xi` 的完整列表
`all_ten_selected_from_actual_parent_without_changes`|`true`；实际仍从完整父读词
`parent_checkpoint_sha256`|实际父 manifest SHA，与 CLI 相等
`accepted_source_sha256`|原 accepted96 文件 SHA
`radial_seed_policy`|`all-parent-nodes-and-all-literal-knots`
`field_modes`|显式新正整数 M，严格大于真实父 M
`physical_state_dimension`|`3*M+2`
`state_dimension`|`4*M+2`
`tail_modes`|M
`active_parameter_count`, `fixed_core_targets`|均 0
`outer_iterations`, `original_inner_trial_count`|8、17
`collocation_tolerance`, `boundary_tolerance`|`1e-6`、`1e-11`
`original_boundary_FD_threshold`|`5e-5`
`native_stage_count`|576
`height_sign`|与实际父物理边界一致的原 ±1
`max_nodes`|显式整数容量，至少 2；不足完整 seed 就资源 partial
`refinement_factors`|下一段四个键各为正整数 ≥1
`actual_resolution`|实际父 resolution 按该四因子和新 M 形成的完整七字段

四因子是 `field_and_native_angles`、`native_steps`、`material_angles`、`physical_angles`。前者同时乘原 `field_angular_quadrature` 与 `native_quadrature`；其他各乘对应字段。新七字段为 `field_modes`、`field_angular_quadrature`、`native_quadrature`、`native_steps_per_stage`、`material_angles`、`physical_angles`、`native_stage_count`。M 本身必须真实增加；四因子可以全为 1，但新 N 必须仍为偶数且 `N>8M`，两角数必须为偶数且各 `>4M`。不能为满足条件暗改 recipe。JS 整数接口容量不足产生明确资源 partial。

本 driver 没有径向倍增因子：它保留真实父的全部节点与全部 literal knots。父若已由 R456 真径向加密产生，这个更细 mesh 会进入本次完整 seed；未做过的径向加密不能由来源名字推定。求解后末 mesh 以原 solver 的实际输出为准。

## 6　配置比较和 R464 provenance

新主动配置必须完整保留原 runtime SHA 表和数值政策。`bind_current_native` 先核所有实际配置源，明确新 tuple，再核实际 N/steps、新 C/准确根族/cut/far/factory/union 数据；不是只检查一个 schema。

与接受父比较时，仅从数值政策比较中排除以下明确键：

```text
schema, field_modes, modes, spacing, source_sha256,
geometry_directory, geometry_result_sha256, quadrature, steps,
current_BVP_adapter_origin, resolution_refinement_origin,
mode_refinement_origin, R456_same_far_fresh_grid_origin,
R462_actual_union_origin, R464_incremental_M_owner_origin
```

这里 `spacing` 并非自由参数：若存在只能是 2；`modes` 若存在只能是真新 M。其余未列出的所有配置字段必须与父逐字段相等，包括原数值阈值、policy 和资源参数；来源元信息差异不放宽数值方法。

driver 对 `R462_actual_union_origin` 核实际 union sampling/geometry receipt、原 112 sampling receipt、原配置 descriptor 与原完整族/fresh 责任字段。它没有仅凭 descriptor 再读原 112 config 文件；真实该原件读取由冻结 R462 `configure` 与外层原配置绑定承担，完整 receipt 继续保留。

可选 `R464_incremental_M_owner_origin` 若存在，按以下六个真实字段核，而不是允许任意 opaque origin：

字段|对应实际来源
-|-
`actual_parent_checkpoint`|当前接受父完整 manifest 的 bytes/SHA
`original112_config`|R462 configure 真读取的原 112 config receipt
`actual_R462_configure_configuration`|原 configure 生成文件 receipt；该原件由外层保留
`actual_new_M_deep_result`|新实际输入 binding 的完整 M deep result
`actual_union_sampling_result`|本次实际 union result
`actual_resolution`|本 recipe 的实际七字段

R464 独立配置只添加自己的 provenance、正规化可选 `modes`；不得改变原 root/RK、linear、native acceptance 等数学 policy。driver 进一步真实读取新 union member 和当前 geometry；原 112 binding 不用新 M 或 owner metadata 覆盖。若外层没有这个可选 provenance，合法原 R462 配置仍可直接作为该 driver 的输入，前提是已存在的兼容字段符合上面的实际值。

## 7　保留的完整求解次序与门

以下原数学函数/连续控制流未因 source 注册被删减：`selected_resolution`、`resolution_seed`、`prepare_refined`、`problem_binding`、`run_phase` 的求解正文以及 main 的原阶段处理。新身份/receipt 字段之外保持原方法。

完整节点并集超过 `max_nodes`，或者实际整数接口容量超限时，返回 75 并记录资源 partial，不截断完整并集。父全部 node 字和原状态块在初猜时按新 M 偏移保持；新增高模只作为初猜零词。所有 M RHS fresh，原 preflight fresh；父 DY/J 不作为当前方程求值。

随后从实际当前边界形成全 M 的 H，真实 native solve 及完整端点 J，然后执行原五项 cut 比较和两组原 FD。FD 使用原三个扰动、全部方向和两层 Richardson，完整阈值 `5e-5`。原 affine 扰动只锚定这个真实当前响应；它不是继承旧 J。

原 full-DN 仍求解完整 `4M+2`、零活跃参数、左 `3M+2` / 右 M 的系统。保原 8 outer / 17 inner、RMS `1e-6`、BC `1e-11`、原 frozen-control RMS、末实际 H/J/fresh audit 及物理 cut/两 mean 记录。native 仍原 32/10/`2e-9`/`eta=1` 和全 `eta=0` 敏感度。576 stage 与显式 steps 参数按原实际 schedule，不把配置数值另写成未核的原子步数保证。

完整新 far 行用于本次边界，所有旧/new 行的误差族保留；没有把它们转成“native tolerance 已经严格达到准确 C 误差”的结论。原数值末门与连续几何责任保持原分工。

## 8　live writer 与 own reader

[Original interface specification, lines 199–235](https://github.com/Rogerhu12/math-research-public/blob/ea336e00f44cdffac2d5f489ae673bcdd522d0e6/topics/visible-flex-larger-amplitude/notes/2026-11-16-incremental-M-original-full-DN-and-checkpoint-interface.md?plain=1#L199-L235).

## 9　CP 读取 CLI 与实际输出

[Original interface specification, lines 237–266](https://github.com/Rogerhu12/math-research-public/blob/ea336e00f44cdffac2d5f489ae673bcdd522d0e6/topics/visible-flex-larger-amplitude/notes/2026-11-16-incremental-M-original-full-DN-and-checkpoint-interface.md?plain=1#L237-L266).

## 10　返回、绝对钟、必要读取和 raw

[Original interface specification, lines 268–276](https://github.com/Rogerhu12/math-research-public/blob/ea336e00f44cdffac2d5f489ae673bcdd522d0e6/topics/visible-flex-larger-amplitude/notes/2026-11-16-incremental-M-original-full-DN-and-checkpoint-interface.md?plain=1#L268-L276).

## 11　原 112 binding、材料与几何的后继责任

`same_original_far_family_reuse.M_changed=false` 是历史原 R456 冻结对象中的真实语义；本包绝不把它改成新 M。新 union 顶层的 `M_changed=true` 与实际新 M 深端/input/source 同时存在。旧原两系数进入新 M 的列位置由 R462 真 raw 给出，不通过本 driver 重算。原误差族包围的是完整候选集合；选择有限数值代表仍不证明它们来自同一个准确 C 根选择。

同准确 C/十词固定不等于同材料坐标分量：当前 M/core 的 Phi 可以变化。全闭合 target 需要真实首次 A/B construction、全部 marker 与物理/材料图绑定；R443/R447 的正确共轭、全部六jet、帽 chart/seam 仍独立负责。现 R442/R451/R457 等消费者若硬锁 18399，不能仅改 manifest writer/source 就读新 CP；R464 必须独立注册真实 R463 loader 及完整当前径向/atlas/shared/metric/reach/held/材料来源。

本包未执行这些几何，不继承旧 metric/reach/held/距离结果，不声称 README 所需的误差持续下降、严格连续解或机器精度。R459 的可比较全域误差证据须由真正新场另行计算，不能把两次 finite 接受或重复固定 eta pass 当下降。

## 12　本次交付边界

实际新增运行件只有两份；原 profile、M utilities、hooks、native、bridge、QR、deep、R462 三源均保持冻结。完整 source 差异只有独立 schema/source 选择、真实 union 输入/列布局/配置 provenance、四父 reader 注册和相应 receipts。原求解正文未新增 rank、误差、域或几何接受门。

本目录内的 `publication-files.json`、两份完整 baseline `.diff`、文首四来源小 `.diff`、`source-build-identities.json` 与文本构造脚本是临时可重建材料；正式刊出仅两源码、R463 条件证明与本接口。没有分配新 request，没有操作 Git refs，没有启动 Actions，也没有预填后继实际父或结果。
