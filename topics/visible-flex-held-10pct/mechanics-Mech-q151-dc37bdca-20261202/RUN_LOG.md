# q151 力学计算记录

第334批固定原文共48398字节、232行，SHA-256 `3b47dbb8396590d11c621ebeb833811e07d1f7ebb7ef8da8702ba2effe924eb2`。各段行号连续，从原标题起算，段摘要包含原文件中的换行。完整命令、参数、历史失败和原链接均可在固定版本查阅。[整份原文](https://github.com/Rogerhu12/math-research-public/blob/0ea7bc8e4f3cdbb91624a7fa70682a0434a88f25/topics/visible-flex-held-10pct/mechanics-Mech-q151-dc37bdca-20261202/RUN_LOG.md)

第1至227批的运行、实际恢复、失败位置和更正记录已整份保存。按原提交浏览时，历史记录中的相对链接仍从原工程根目录打开。[原位置浏览](https://github.com/Rogerhu12/math-research-public/blob/2263f74c1bd13ad645905155b733be204de394b2/topics/visible-flex-held-10pct/mechanics-Mech-q151-dc37bdca-20261202/RUN_LOG.md) · [完整逐字归档](notes/RUN_LOG_through_227_4f20805d.md)

[原文第1–8行](https://github.com/Rogerhu12/math-research-public/blob/0ea7bc8e4f3cdbb91624a7fa70682a0434a88f25/topics/visible-flex-held-10pct/mechanics-Mech-q151-dc37bdca-20261202/RUN_LOG.md#L1-L8) · SHA-256 `f5ec464eaa3cbefebb008264c3725a7e07fab198570fefb69de02b743c4e6be8`

## 最近的实测和接续

603个实受控制覆盖16种握持工况。0.6 mm固定指距、下极自由的110°、115°、120°均已受理；五项载荷的全表绝峰保持原值，当前单点125°用于核实反矩下降侧。按工况、角度及具体量查阅[正式603控制表](results/source_receipts/sixteen_grip_load_bounds_with_actual_603_controls_4f20805d.json)、[16案工程表](notes/contact_sixteen_grip_cases_measured_peaks_and_engineering_convergence_4f20805d.md)和[当前数值缺口](notes/global_4f20805d/GAPS.md)。

各工况截止角、数值空间和待验收量按真实回件更新。[主报告](REPORT.md) · [当前缺口](notes/global_4f20805d/GAPS.md) · [复现入口](REPRODUCE.md)

[原文第9–18行](https://github.com/Rogerhu12/math-research-public/blob/0ea7bc8e4f3cdbb91624a7fa70682a0434a88f25/topics/visible-flex-held-10pct/mechanics-Mech-q151-dc37bdca-20261202/RUN_LOG.md#L9-L18) · SHA-256 `43019d612a96d9794b8c574ceb54ee653ea28bde43257c636e9d96259c5a11fe`

## 第228–285批的实际运行

[完整运行记录，50,049字节，SHA-256 `4db74e95a02ec57d67f4ae1b4444d0a57418bfb0af4b20d3b833b19b1a5e444a`][original-run-log-228-285]

[原文第19–35行](https://github.com/Rogerhu12/math-research-public/blob/0ea7bc8e4f3cdbb91624a7fa70682a0434a88f25/topics/visible-flex-held-10pct/mechanics-Mech-q151-dc37bdca-20261202/RUN_LOG.md#L19-L35) · SHA-256 `e93f3faa851d2d97a35e956433a8d842a70959e422428c56153f8438a0f0c74c`

<a id="batch-286-315-history"></a>

## 第286–315批的运行索引

固定提交 `9a251d49b73a583026a246a778ca8ed187c44f1b` 保存了两份原文。下表的链接保留当时的运行号、实际停因、受理量、命令与逐件来源。完整 [RUN_LOG.md](https://github.com/Rogerhu12/math-research-public/blob/9a251d49b73a583026a246a778ca8ed187c44f1b/topics/visible-flex-held-10pct/mechanics-Mech-q151-dc37bdca-20261202/RUN_LOG.md) 为48,662字节，SHA-256 `91e1ff73f4b85ee610a3c81c7e597febd0fc9760be2177c7d8b0544f84a54c58`。完整 [REPRODUCE.md](https://github.com/Rogerhu12/math-research-public/blob/9a251d49b73a583026a246a778ca8ed187c44f1b/topics/visible-flex-held-10pct/mechanics-Mech-q151-dc37bdca-20261202/REPRODUCE.md) 为49,874字节，SHA-256 `70d2c73812a2d856493c7a476f516c310fb41c3345a09f8d1c2a43b99867cd73`。

[原文第36–67行](https://github.com/Rogerhu12/math-research-public/blob/0ea7bc8e4f3cdbb91624a7fa70682a0434a88f25/topics/visible-flex-held-10pct/mechanics-Mech-q151-dc37bdca-20261202/RUN_LOG.md#L36-L67) · SHA-256 `0975c75ee45ab843944884d8853f20b7b456de1377316b1ac15c141c49a88755`

<a id="active-20261207-024421"></a>

## 在运行的源与窗口

02:44 UTC登记的14个作业保存在[当时的运行清单](https://github.com/Rogerhu12/math-research-public/blob/0ea7bc8e4f3cdbb91624a7fa70682a0434a88f25/topics/visible-flex-held-10pct/mechanics-Mech-q151-dc37bdca-20261202/RUN_LOG.md#L68-L88)。截至第334批，下表列出各数值作业的原始入口和入场时已测的前驱。运行链接可查作业状态。每次新增受理控制、源比较或面网比较，以该运行的实测回件为准。

| 批次 | 工况 | 受理场或实际续接游标 | 作业参数 |
|---:|---|---|---|
| [319](https://github.com/Rogerhu12/math-research-public/actions/runs/47743812913) | 0.4 mm 软指自由去270° | 2447已受场，核G3/4096、G5/8192及48×1024面网 | [登记命令](parameters/contact_H040_soft_free_out270_independent_material_rules_at_the_2447_field_4f20805d_job.json) |
| [324](https://github.com/Rogerhu12/math-research-public/actions/runs/47747641183) | 0.8 mm 软指自由去270° | 新场五候选从2752/4436续接，余1684块 | [登记命令](parameters/contact_H080_soft_free270_from_the_changed_field_and_2752_complete_material_tiles_4f20805d_job.json) |
| [326](https://github.com/Rogerhu12/math-research-public/actions/runs/47751453902) | 90° K65/M17同厚鞍 | h=.00218 mm，首个鞍截面G3从155/328续接，保留已受井 | [登记命令](parameters/fold_a90_M17_saddle_after_155_original_G3_blocks_with_the_measured_well_4f20805d_job.json) |
| [327](https://github.com/Rogerhu12/math-research-public/actions/runs/47754978080) | 0.6 mm 固定自由去80° | 4197方向；半步8192积分从2373/4436续接 | [登记命令](parameters/contact_H060_fixed_free80_from_the_rejected_full_step_and_2373_half_step_tiles_4f20805d_job.json) |
| [328](https://github.com/Rogerhu12/math-research-public/actions/runs/47758404375) | 0.4 mm 固定同步返105° | 650方向；旧九试场逐签匹配后续块，否则从受理场和实测梯度建立独立试步 | [登记命令](parameters/contact_H040_return105_positive_material_search_after_the_measured_direction_mismatch_4f20805d_job.json) |
| [329](https://github.com/Rogerhu12/math-research-public/actions/runs/47761076997) | 0.4 mm 固定自由去75° | 已受1步，试场背景777/2218 | [登记命令](parameters/contact_H040_free75_continue_its_measured_positive_material_trial_4f20805d_job.json) |
| [329](https://github.com/Rogerhu12/math-research-public/actions/runs/47761076997) | 0.8 mm 软指同步去90° | 已受3步，试场正权矩形76/95 | [登记命令](parameters/contact_H080_soft90_continue_its_measured_positive_material_trial_4f20805d_job.json) |
| [329](https://github.com/Rogerhu12/math-research-public/actions/runs/47761076997) | 0.8 mm 固定自由去50° | 已受0步，试场背景2060/2218 | [登记命令](parameters/contact_H080_free50_continue_its_measured_positive_material_trial_4f20805d_job.json) |
| [329](https://github.com/Rogerhu12/math-research-public/actions/runs/47761076997) | 0.2 mm 软指自由去295° | 已受1步，三组完整，第四组128/2218 | [登记命令](parameters/contact_H020_soft_free295_from_the_accepted_short_step_and_measured_trial_groups_4f20805d_job.json) |
| [329](https://github.com/Rogerhu12/math-research-public/actions/runs/47761076997) | 0.8 mm 固定同步返310° | 原3599维方向；第二试步1815/2218，余403块 | [登记命令](parameters/contact_H080_fixed_sync_return310_from_the_saved_3599_direction_and_1815_tiles_4f20805d_job.json) |
| [332](https://github.com/Rogerhu12/math-research-public/actions/runs/47765298998) | 30° K81/M13同厚鞍 | h=.00365 mm，第三截面G3从39/328续接，保留已受井 | [登记命令](parameters/fold_a30_K81_M13_saddle_from_39_G3_blocks_on_the_third_measured_section_4f20805d_job.json) |
| [333](https://github.com/Rogerhu12/math-research-public/actions/runs/47765862921) | 30° K81/M15共同负反力截面 | 同一壁厚，7572坐标、7564方向；井和鞍后续共用受理的G3/G5源 | [登记命令](parameters/fold_a30_K81_M15_common_negative_section_from_the_measured_M13_material_field_4f20805d_job.json) |
| 334 | 0.6 mm 固定自由去125° | 从已受120°和25节点接索引25，核反矩下降侧 | [登记命令](parameters/contact_H060_fixed_free_125_from_the_measured_4131_state_at_120_4f20805d_job.json) |

[原文第68–88行](https://github.com/Rogerhu12/math-research-public/blob/0ea7bc8e4f3cdbb91624a7fa70682a0434a88f25/topics/visible-flex-held-10pct/mechanics-Mech-q151-dc37bdca-20261202/RUN_LOG.md#L68-L88) · SHA-256 `4c29328da87048a24ede72267aa1a6c0d0f90a5e255e4290feda8eacc6ac3cf7`

### 第316批：已成档井端小表

[原文第89–96行](https://github.com/Rogerhu12/math-research-public/blob/0ea7bc8e4f3cdbb91624a7fa70682a0434a88f25/topics/visible-flex-held-10pct/mechanics-Mech-q151-dc37bdca-20261202/RUN_LOG.md#L89-L96) · SHA-256 `e1603170a830dcc9c8c91dccafc60d8d4b209cf93320cae65e43afd4914ff159`

### 第317批：两个原档回读及30°实井对照

[原文第97–100行](https://github.com/Rogerhu12/math-research-public/blob/0ea7bc8e4f3cdbb91624a7fa70682a0434a88f25/topics/visible-flex-held-10pct/mechanics-Mech-q151-dc37bdca-20261202/RUN_LOG.md#L97-L100) · SHA-256 `fc6cb848ac0eafd256d7c8fdbbeb0bd9c34b9b1c860f2dae91d12b529b908817`

### 第318批：当前2447握持场的独立源与面网

317原档回读确认0.4 mm软指自由去270°的G5/4096驻定和完整2218块。每指2.20107558 N；两表面1.263057%／1.250064%，相邻空间17.749057%／17.484709%未过。318仅在该x、两实际指簧及原六行约束下新增G3/4096、G5/8192和48×1024；必要时才在同空间校正。已受G5/4096、48×512及旧2435源不重算。[单项作业](parameters/contact_H040_soft_free_out270_independent_material_rules_at_the_2447_field_4f20805d_job.json) · [实场数值与SHA](notes/held_and_free_shell_final_comparisons_4f20805d.md#04-mm软指自由270的2447场)。原表35个标题与515行原文已逐段哈希核对，固定提交索引继续保留全部历史数据。

[原文第101–106行](https://github.com/Rogerhu12/math-research-public/blob/0ea7bc8e4f3cdbb91624a7fa70682a0434a88f25/topics/visible-flex-held-10pct/mechanics-Mech-q151-dc37bdca-20261202/RUN_LOG.md#L101-L106) · SHA-256 `3aa4ea93b9173155e346fd35fd1afd8ff30b95621c820fa3c5f142653590b7c4`

### 第319批：冻结模型导入顺序与原80°回读

[原文第107–114行](https://github.com/Rogerhu12/math-research-public/blob/0ea7bc8e4f3cdbb91624a7fa70682a0434a88f25/topics/visible-flex-held-10pct/mechanics-Mech-q151-dc37bdca-20261202/RUN_LOG.md#L107-L114) · SHA-256 `e69e42a3942bcc87c72f0a24fdf176d2a773ff020498ad7b1835d49e88cc965d`

### 第320批：第97次原pull记录与历史来源索引

[原文第115–118行](https://github.com/Rogerhu12/math-research-public/blob/0ea7bc8e4f3cdbb91624a7fa70682a0434a88f25/topics/visible-flex-held-10pct/mechanics-Mech-q151-dc37bdca-20261202/RUN_LOG.md#L115-L118) · SHA-256 `4a3966c6ef78304d1ed51e1365a494673a8ad95a5b96c62a5ce4b4c2feca22f3`

### 第321批：保留原材料模型的数值类型

[原文第119–122行](https://github.com/Rogerhu12/math-research-public/blob/0ea7bc8e4f3cdbb91624a7fa70682a0434a88f25/topics/visible-flex-held-10pct/mechanics-Mech-q151-dc37bdca-20261202/RUN_LOG.md#L119-L122) · SHA-256 `99e00c51b3229794d13112b2279b5cffc168abea0400202da733b3b07d69c19c`

### 第322批：0.8 mm软指自由270°原场及实际停点

[原文第123–128行](https://github.com/Rogerhu12/math-research-public/blob/0ea7bc8e4f3cdbb91624a7fa70682a0434a88f25/topics/visible-flex-held-10pct/mechanics-Mech-q151-dc37bdca-20261202/RUN_LOG.md#L123-L128) · SHA-256 `2e1e3c975492d4dca15b734e4b9f1bb2804ca02e55dd866c56af6f37206e2991`

### 0.8 mm固定自由80°受理及600控制

[原文第129–132行](https://github.com/Rogerhu12/math-research-public/blob/0ea7bc8e4f3cdbb91624a7fa70682a0434a88f25/topics/visible-flex-held-10pct/mechanics-Mech-q151-dc37bdca-20261202/RUN_LOG.md#L129-L132) · SHA-256 `590efc3fc26ce0aee2106b1cb7bb5d6e1e3fa5c756e931d39d1a79a6dbd160da`

### 第323批：0.2 mm固定同步270°两侧的原实场

[原文第133–136行](https://github.com/Rogerhu12/math-research-public/blob/0ea7bc8e4f3cdbb91624a7fa70682a0434a88f25/topics/visible-flex-held-10pct/mechanics-Mech-q151-dc37bdca-20261202/RUN_LOG.md#L133-L136) · SHA-256 `d728067a0c1c3fe440ef6343b12f6ff66e87ade70504379802fea0c2a00b0d57`

### 第324批：0.8 mm软指270°新场自己的剩余积分

[原文第137–144行](https://github.com/Rogerhu12/math-research-public/blob/0ea7bc8e4f3cdbb91624a7fa70682a0434a88f25/topics/visible-flex-held-10pct/mechanics-Mech-q151-dc37bdca-20261202/RUN_LOG.md#L137-L144) · SHA-256 `19cc7278f5d14c33cc420f34ff999dc0062a0bbcb7e2efad9bf1ace6fa8057cf`

### 第325批：正权105°实停点与同厚M17井鞍

[原文第145–150行](https://github.com/Rogerhu12/math-research-public/blob/0ea7bc8e4f3cdbb91624a7fa70682a0434a88f25/topics/visible-flex-held-10pct/mechanics-Mech-q151-dc37bdca-20261202/RUN_LOG.md#L145-L150) · SHA-256 `659b9878126b96698139692d79e421c3818a06c6a92fa64d07b26e3e1100c732`

### 第326批：原试步与M17鞍点的实际续算

[原文第151–160行](https://github.com/Rogerhu12/math-research-public/blob/0ea7bc8e4f3cdbb91624a7fa70682a0434a88f25/topics/visible-flex-held-10pct/mechanics-Mech-q151-dc37bdca-20261202/RUN_LOG.md#L151-L160) · SHA-256 `cfaa05093044fd5aacb816ab028145f30fca24ca1e56d4d251cd8a44489f3bbb`

### 0.2 mm固定同步270°及同母场两邻点

323的60962字节实场与原37904字节罚参数对照已逐字段重放为[三点小表](results/source_receipts/H020_fixed_sync_measured_270_and_its_loading_and_unloading_neighbors_4f20805d.json)，新主圈控制数为零。270°／275°加载／265°局卸每指约.336253／.349174／.349174 N，合矩近零／−.002435961／+.002435963 N·m；材料源与面网通过。原罚128→256的手力／面峰通过，接触面积／罚能／穿透未过；近零矩仅报告绝对差。粗圈同角与细局部场仍有显著混合差，局卸265°不当作从360°完整返回。[报告中的三点范围](notes/held_and_free_shell_final_comparisons_4f20805d.md)。

[原文第161–164行](https://github.com/Rogerhu12/math-research-public/blob/0ea7bc8e4f3cdbb91624a7fa70682a0434a88f25/topics/visible-flex-held-10pct/mechanics-Mech-q151-dc37bdca-20261202/RUN_LOG.md#L161-L164) · SHA-256 `fdda8443a2ca71686990900e48c1b4be7c694cc9b3268c5ef9f9b1139808709d`

### 第327批：H6实测半步与H4原停因

[原文第165–173行](https://github.com/Rogerhu12/math-research-public/blob/0ea7bc8e4f3cdbb91624a7fa70682a0434a88f25/topics/visible-flex-held-10pct/mechanics-Mech-q151-dc37bdca-20261202/RUN_LOG.md#L165-L173) · SHA-256 `cd058b795d30180245bd686986554452129cb6a430dc0223c4e0b04b314a4ae1`

### Mech-q151-4f20805d：延续328，真实停止后的同空间校正与五档读取

[原文第174–184行](https://github.com/Rogerhu12/math-research-public/blob/0ea7bc8e4f3cdbb91624a7fa70682a0434a88f25/topics/visible-flex-held-10pct/mechanics-Mech-q151-dc37bdca-20261202/RUN_LOG.md#L174-L184) · SHA-256 `abe70c4d66d1bad558f60a81e05588bdf6d59921136bf0f133232d559fd5c153`

### 第329批：五个实际受理场与未完材料试步

[原文第185–199行](https://github.com/Rogerhu12/math-research-public/blob/0ea7bc8e4f3cdbb91624a7fa70682a0434a88f25/topics/visible-flex-held-10pct/mechanics-Mech-q151-dc37bdca-20261202/RUN_LOG.md#L185-L199) · SHA-256 `531f2f0035964f9870de557dfaa955826af0a74ce2dc26cbdbd7f0b9a2935faf`

### 第330批：30°同厚M13鞍点与有符号能垒的原档接收

[原文第200–204行](https://github.com/Rogerhu12/math-research-public/blob/0ea7bc8e4f3cdbb91624a7fa70682a0434a88f25/topics/visible-flex-held-10pct/mechanics-Mech-q151-dc37bdca-20261202/RUN_LOG.md#L200-L204) · SHA-256 `bb96f02c79a58ab65e2613ba23c7829e41fea69628bdb6fd28fcb1565fbde191`

### 第331批：启动失败后的原双仓拉取

[原文第205–209行](https://github.com/Rogerhu12/math-research-public/blob/0ea7bc8e4f3cdbb91624a7fa70682a0434a88f25/topics/visible-flex-held-10pct/mechanics-Mech-q151-dc37bdca-20261202/RUN_LOG.md#L205-L209) · SHA-256 `e0e6762d1adcdb30227383ee95e86c81b1769e9081eaadee63630c691ffafaeb`

### 第332批：30°原第三鞍截面的实际续算

330确认原#305因时间预算停止。已受两个固定截面C=5.64311996805／5.41868441290 mm的力区间负／正；第三点C=5.62948837703 mm的G3仅39/328块。332校验原3.922GB档和六个完整来源，恢复第三点的原状态、原父、39块索引及成员，接剩289块、该点G5及后续必要求根。原6600坐标／6592允许方向、h=.00365 mm和已受井保持原值。[续算作业](parameters/fold_a30_K81_M13_saddle_from_39_G3_blocks_on_the_third_measured_section_4f20805d_job.json) · [实际进度](results/runs/47761349616/extension-1-read-a30-M13-saddle-and-same-wall-signed-barrier-against-the-accepted-well/output/a30_K81_M13_same_thickness_saddle_and_signed_pair_at_00365.json)。M15的后续必要精度比较依据见[双源条件下界](results/source_receipts/a30_M13_connected_arc_energy_bound_from_the_measured_fixed_sections_4f20805d.json)，未据此填入正式M13净垒。

[原文第210–216行](https://github.com/Rogerhu12/math-research-public/blob/0ea7bc8e4f3cdbb91624a7fa70682a0434a88f25/topics/visible-flex-held-10pct/mechanics-Mech-q151-dc37bdca-20261202/RUN_LOG.md#L210-L216) · SHA-256 `9bb12844ca249b01627e63fe0f7fc847ab6866ed047b7bf98b1aa5c0041c7923`

### 第333批：0.6 mm负矩窗口的原数与30°必要的相邻空间

30°同h=.00365 mm的双源截面差已超M11净垒2%容许上限约3.49472 pJ，见332条件表。333在原K81/M13位移空间上只增加m14、m15的972个笛卡尔分量，6600／6592增至7572／7564。沿30°本身h_ref=.05 mm天然框与39个原端部坐标，保持六刚体+C/S条件；只在旧坐标逐项嵌入且阶次／物理h相同处复用完整原材料块，位移改变后的场计算自身新材料源。此批只求一次新的共同负反力截面，G3/G5受理即保存本场、两源、自然矩阵和已计算幅值导数后返回；后续井、鞍从同一实档分开续，不重复建共母。[共母作业](parameters/fold_a30_K81_M15_common_negative_section_from_the_measured_M13_material_field_4f20805d_job.json)。M13原第三鞍截面仍在332独立接续。

333回读确认原314已受25个连续控制，新增110／115／120°三点。三源余力均过，原60°正峰与120°反矩绝值仅差.0000913%；负矩端点尚无下降侧，只接125°。全库存增至603，既有指力及绝矩峰数不变。[实际17235字节原表](results/runs/47765862921/extension-1-read-H060-fixed-free-4131-measured-controls-from-105-toward-120/output/actual_H060_fixed_free_controls_after_105_toward_120.json)，SHA `f7635bb79acc156bb4af93c801373fb8309c18c1982a3513db029bd71f05b315`；333纯读运行47765862921／1、job146450827978，源08db5b6bd8442938f697085074155318714608de。

R103实际公开／私有main拉取于06:49:30.207405／06:49:33.334043 UTC完成，距R102分别2050.184844／2047.939427秒，三README对象未变。[原1548字节记录](results/runs/47761635857/extension-2-rules-refresh/output/rules.json)，SHA `45b55fad03989e647e55ee732f78637bec7e0f75fa94137699850caa85da7b08`；运行47761635857／2、job146451582677。

[原文第217–227行](https://github.com/Rogerhu12/math-research-public/blob/0ea7bc8e4f3cdbb91624a7fa70682a0434a88f25/topics/visible-flex-held-10pct/mechanics-Mech-q151-dc37bdca-20261202/RUN_LOG.md#L217-L227) · SHA-256 `563fd2fad07aa7ae96ca1daff435011054ac2d3c8014c76b5519ba8602c76ad4`

### 第334批：603控制库存及0.6 mm反矩峰的单点下降侧

603接收器以599全表、600增量、原105°、新110–120°和333清单五份固定原件重放，原16案五峰均不变，只将0.6 mm固定／自由增22→25点；下极零矩的并列数随之增3。根与独立复核逐字得到同一10484字节输出，SHA `4016c839334f7775711b0e702191b4ec297a6853ccee69c40634ee1ccedf84f4`。[正式载荷表](results/source_receipts/sixteen_grip_load_bounds_with_actual_603_controls_4f20805d.json)。

125°作业从实际120°原母场继续，仅取下一控制。原档完整结束而无Timeout文件，入口以原25节点、末场x／d／G5梯度和实际指针签名识别完整结束状态；不更动原模型和求解准则。恢复后、任何新积分前先摘三原source/face完整小JSON的逐量差及失败项，保留其字节与SHA。原大数组仍只在官方档，未提交。[单点作业](parameters/contact_H060_fixed_free_125_from_the_measured_4131_state_at_120_4f20805d_job.json)。

[原文第228–232行](https://github.com/Rogerhu12/math-research-public/blob/0ea7bc8e4f3cdbb91624a7fa70682a0434a88f25/topics/visible-flex-held-10pct/mechanics-Mech-q151-dc37bdca-20261202/RUN_LOG.md#L228-L232) · SHA-256 `13e2dd98dcf527da9a8530d940b4c5c459c6fce8ece74c19a3904b3e19e7e783`

[original-run-log-228-285]: https://github.com/Rogerhu12/math-research-public/blob/ceac90f9891e16549cb745b9250d21748887bc1f/topics/visible-flex-held-10pct/mechanics-Mech-q151-dc37bdca-20261202/RUN_LOG.md


### 第335批：三张既有材料源与面网比较的提前接收

334的125°单点已于07:03:59 UTC进入物理计算（运行47768057529、job146457800114）。335独立读取原314档中110／115／120°三件已完成比较，调用已验334的原指针与摘录函数，新增平衡、材料积分和面采样均为零。只为分清三源驻定与逐量2%判断；原603控制及全部载荷峰保持原值。[读取作业](parameters/read_H060_fixed_free_original_material_and_surface_differences_at_110_115_and_120_4f20805d_job.json)。

R104实际公开／私有main拉取完成于07:19:39.730318／07:19:46.221955 UTC，三README对象未变。[原1548字节记录](results/runs/47761635857/extension-3-rules-refresh/output/rules.json) SHA `0f288cde090f069853d4c29be2e18378e0ddcaa86db49a3a7f2351394dc51c86`，运行47761635857／3、job146464511673；原1700字节清单SHA `838cc0c4789bb66ee0eb8e6ac3d2201491672513c295cfc480e0c04a48c3dd0c`。根遇07:21:34 API限流后，使用另一代理此前已取的完整两原件核字节与SHA，未重复请求。


335实际纯读取于07:34:34–07:34:39 UTC完成，原三表23487字节、SHA `f9fc846fb5883f73d9c453d02004100c9b1b4e900505741b15243576bf4b4b7d`，运行47772134097／1、job146470882927、源2c806e5439a22461104c150f8487df5789df5d4e；发布于07:35:27完成。根与独立复核重算186个原比较元组的绝差与非零相对差：源96项通过，24项零分母绝差为0；面网66项通过。源／面网最大差.55877384%／.34493260%。[完整原件](results/runs/47772134097/extension-1-read-H060-fixed-free-110-115-120-original-material-and-surface-differences/output/H060_110_115_120_original_material_and_surface_differences.json) · [能量、三面峰与适用精度](notes/held_and_free_shell_final_comparisons_4f20805d.md)。125°仍在原334求解，未计为第604点。另明确Q3原轨迹在初段0–2.5°内没有已读的更细加载序列，未以四非零角的hc外推该区间。


### 第336批：30°M13第三鞍截面的实际归档接收

原332运行47765298998／job146449022312的物理步骤于07:53:47 UTC完成，归档于07:55:10成功，小件发布于07:55:38失败；源为8b0efd85c9f1556df843274687509c5759023e0c。官方ZIP16040461323为3183787551字节，SHA `9f90811f8a3162972dfde752cfe36ede73f9b07269be3a2a01c14af1e9af5742`。08:02主线原run.json与分支报告均不存在，336从实际档核第三G3的原39块、两已受截面、原父与已受井；只有原G3/G5都受理鞍根，才计算同源鞍减井及同厚M11差。[纯读作业](parameters/read_a30_K81_M13_saddle_after_the_third_material_section_and_same_wall_pair_4f20805d_job.json)。未受理则保留实际截面和游标，新增求解与材料积分均为0。

R105实际公开／私有pull在07:48:04.068486／07:48:06.708456 UTC完成，三README对象未变。原1548字节记录SHA `2df52da80021ff6c4c3c74e2f27d1c8a7e03d1ced78bf6e579852f0cc5c4a9d1`、1700字节清单SHA `55353f7ee139208a9e3949932bfc1c8cd144b61e9d73133793ff9a2c0c6ce266`，均已整读核验。[原pull记录](results/runs/47761635857/extension-4-rules-refresh/output/rules.json)。

336实际读取于08:10:21–08:10:53 UTC完成，08:11:22发布成功。原井与第三鞍均满足原受理条件；G5鞍幅5.62948837703 mm，净／膜／弯差3.24843561710e−10／+1.76318578963e−9／−1.43834222792e−9 J。净垒双源差.0000213662%，M11→M13差5.25261947%未过，已启动333的M15共母继续作必要空间核对。[30372字节实际井鞍](results/runs/47777281390/extension-1-read-a30-M13-third-saddle-section-and-signed-same-thickness-barrier/output/a30_K81_M13_actual_third_saddle_section_and_signed_pair_at_00365.json) SHA `ca3f64dcfc8ee96c3547b43f76b498fc40d54824686c208f370d1145f2db2899`，运行47777281390／1、源88915fec4768ec3cead5a2927eae2c669070b0d5。根与独立复核均以原源鞍减井重算，未用任务成功代替根受理。

R106实际两仓pull于08:19:02.705208／08:19:05.957928 UTC完成，三README对象未变。[1548字节原记录](results/runs/47761635857/extension-5-rules-refresh/output/rules.json) SHA `c631dfc5bd07cc74845bfcfc16978b06124ef38f1ad0d8041e7685650fc909f3`，1700字节清单SHA `66b48687275eecc65cd4ff7b7be91195617bcbe4e068ed71dfbc41cfdd831185`。八份≤226旧复现历史经连续461行、45题头与逐段SHA重建后改作固定原文索引，原件保存在88915fec4768ec3cead5a2927eae2c669070b0d5；主线提交670b0f59fef2d376528c3c8d426a52a7cbff11ae，节省50476字节。

### 第337批：0.4 mm软指自由270°原材料源的实际归档

原319运行47743812913／job146380964454的计算步骤于08:17:35 UTC失败退出，08:17:36归档成功，小件发布失败；不由退出状态判定源积分进度。官方ZIP16041777620共96626字节，SHA `379a827782df4fb8f5b2db82c3ad311f0ea238b75f0c2562ceb2f962d271ceee`。337沿原2451坐标／2445壳方向加两指簧、原算子与场身份，只读取真正保存的G3/4096、G5/4096、G5/8192源、48×512/48×1024表面峰、停因和块游标；缺失量留空，原317的G5源明确标注继承。[纯读作业](parameters/read_H040_soft_free270_2447_measured_independent_material_rules_and_actual_angular_face_grid_4f20805d_job.json)。新增求解、积分、路径控制均为0。

08:27:03 UTC唯一终端探测仍返回环境不可用，当前通过已授权仓库小件通道与Actions继续，不重复发起无效终端调用。

337实际纯读取于08:34:00–08:34:01 UTC完成，08:34:17发布。已证319完成G3/4096全部1308块且余力1.49891665926×10⁻⁵；G5/8192止于1443/2218块，原TimeoutError位于该积分预算检查，尚无新校正场。两角网三绝峰相同，六有号峰最大差.00283876%；原外／内位移空间差17.749057%／17.484709%保持未过。根逐项重算原17个空间、17个G3源和11个面网比较元组，近零量保留绝差。[原27718字节读数](results/runs/47780609256/extension-1-read-H040-soft-free270-2447-actual-sources-faces-and-material-cursors/output/actual_H040_soft_free270_2447_independent_sources_faces_and_cursors.json) SHA `1178278f8b6ab4f3d4307356c36cdaf85b09d4b6fe603bc78c847e815a786d7b`，run.json2161字节／SHA `62c075b65667b840466587348915ebbe3327632fbc762f0e3f2668eaf1d67239`。

24份旧工程历史在固定a73cecf65eb299e018063fcea391afb6913b0eae保留全文，当前改为原题头及连续行段哈希索引。根重拼103段、1167行并核102个围栏外标题，全部逐字相同；主线c781d820cf559db5fa33d8455b759d331e4a6b4e，183820→23251字节，净省160569字节。原数值JSON、图、当前报告及课题文件均未改。

### 第338批：同一2447场的775个剩余材料块

337已证原319的G3/4096全部1308块及两角网完整，G5/8192仅剩775块。338先用337原接收器重新核同一96626字节归档及完整27718字节回执，再恢复原G3四件和G5/8192的1443块部分缓存。已有x、d、operator、A、W、H0全部相同时复用两面网；旧317主源沿用原力数组。原2451系数／2445形变方向加两指簧、六刚体行和2×10⁻⁵门不变。完整第三源若需校正，仍在原空间，之后新场各验自身三源与两面网。[登记续算](parameters/contact_H040_soft_free270_2447_from_its_measured_1443_8192_tiles_4f20805d_job.json)。

### 第339批：0.8 mm软指自由270°原324末场接收

原324运行47747641183／job146393076578于08:51:18 UTC停止计算，归档08:51:20、小件发布08:51:32成功；源d16e0a3e97b0cae0e7da33890d7ef7452227db31。官方ZIP16044008190为881843字节，SHA `a0d1894b1adb865632ff987ca5bd01ec04e5167dd2d92533a5a3ee45a499f88c`。主线原[终场JSON](results/runs/47747641183/extension-1-H080-soft-free270-finish-five-current-material-trials-from-tile-2752/output/peak_field/terminal.json)13803字节／SHA `5ffbf0ccaedcfdfccf8dc28336e4dc3acc950761c8ba602f7cc796da48e3808e`写出G5/4096余力2.49902121×10⁻⁶，原停止位于独立G3源积分。339只从该实际档验证末场及五个力数组、原3027／3021+2空间和已成面峰，并抽取真实独立源游标；源未齐仍留未定。[纯读命令](parameters/read_H080_soft_free270_actual_3023_field_after_the_changed_material_group_at_tile_2752_4f20805d_job.json)。

R107实际双仓pull于08:48:32.107726／08:48:35.047874 UTC完成，三README对象未变。[原1548字节记录](results/runs/47761635857/extension-6-rules-refresh/output/rules.json) SHA `785ed888fd08ee2538e58c061814ae3c2388a3a03742db896b4a12766afccab7`，原1700字节清单SHA `826fdfc6d73cd400cc0b959afea0b6622146ca7563f78664616acd0bc7965a65`，根均整读核验。

339纯读取于09:02:13–09:02:14 UTC完成，09:02:24发布。原末场3023方向G5/4096余力2.49902120530×10⁻⁶，主源已驻；同规则、同48×512网的3017→3023十四个非零量均过2%，最大外峰差1.096997747%，三近零矩保留绝差。原旧候选组已完整，并新增下一完整组，当前端点为bab0898e676e5365241d6a1e0b70642bdc6409811a5ff2114f34e49cca9d3282。独立G3/4096止2455/2614，余159；G5/2048未成。[36236字节原件](results/runs/47785237853/extension-1-read-H080-soft-free270-3023-current-material-sources-after-tile-2752/output/actual_H080_soft_free270_3023_field_and_material_sources_after_2752_tiles.json) SHA `1f5e93ff8308894c44da130836d666ec58dc71c4840cadf6d83959de9def5c3a`。根核26成员签和原三个小JSON，完整源未齐仍留未定。

30份20–253批旧笔记的原文冻结于73ce69b697ee0f48020a729b1b37a911c168d6f1，当前索引逐段重拼132段、1027行，130个原标题完整保留。主线366b957961590dad468ab78c12245d8911e633bf，150430→28845字节，净省121585。科学JSON与图、当前报告和课题文件未改。

### 第340批：0.8 mm已受270°场的独立源与经角读网

339核实的3023方向主场、两指位移及五个力数组保持原值。340恢复原九份框架／材料工作缓存，在原3023控制入口转到同场读取；G5/4096通过已签能量和梯度命中缓存，遍历数不得增加。G3/4096从2455/2614续159块，另测原G5/2048源；原三个已完整五候选组不重算。原48×512面峰复用，96×512与48×1024分别验经向、角向，逐项保留六有号峰及VM差，面网近似能量与正式材料能量分列。[已审续读作业](parameters/contact_H080_soft_free270_3023_complete_independent_sources_and_face_grids_after_2455_tiles_4f20805d_job.json)。本批不移动受理场，不增加角度、位移方向或主圈控制；独立余力和面网差按实际结果判。

## 341. 90° M17鞍支归档实读（2026-12-07）

326物理运行47751453902、作业146405063747的计算步骤于09:15:44 UTC成功结束，09:24:25完成官方归档，小件发布失败。归档16044743943共8412313019 B，SHA-256 `53ba57872b34ac39c59845115be8f11e1c167f39b20090284c06608b6a3d603c`。341复用已核纯读取器，绑定该档并核原共母、已受M17井和实际鞍记录；同厚.00218 mm的G3/G5各自相减三能，并与对应M15比较。计算步骤成功不代替鞍点受理判定，最终结果待原件。若未受理，保留实际末场与材料游标。没有新增平衡或材料积分，数组仅留归档。

R108双仓实际pull于09:19:41／09:19:49 UTC完成，三份README签名未变；[原记录](results/runs/47761635857/extension-7-rules-refresh/output/rules.json)。本地终端09:27:29仍不可用，继续已授权的小件发布与Actions。

## 342. 30° M15共同负截面实读与90°当前停点（2026-12-07）

333原计算run47765862921、job146450828055在09:36:21 UTC结束，09:37:33完成归档，小件发布失败。正式ZIP16047725919共2266179367 B，SHA-256 `6e1803a17213c6441a9da4a0b4f8e6955f17b89cb8f027ce8f0cb00ef394027e`。342只读已有原件，核两套材料截面、原7572×7564固定幅方向、共同负反力和已存幅值导数；实际通过后才可从同一共母分别求井和鞍。没有启动新平衡。

341的90°原件已实际接收：前两截面各自G3/G5完整，第三C6.67740325948 mm的G3仅108/328块，剩220；已受井未变，鞍与净垒仍空。原读取输出15559 B，SHA-256 `80ef4bba81cb597223d64fe780e28138522abebf2b03ec1ff94772c05e3e0aa4`，原manifest2132 B／`ed8e54d332ca7fd3643a38e97bc6b3e7f89c0c6a3f22058945439044322dbd86`。[实际截面、停止记录与逐项比较](results/runs/47790802259/extension-1-read-a90-M17-resumed-saddle-and-same-thickness-signed-barrier/output/a90_M17_actual_resumed_saddle_and_same_thickness_signed_barrier.json)。

## 343. 90° M17第三实截面的接续（2026-12-07）

341原件证明第三C=6.677403259484885 mm、G3源108/328块，实父为第一截面G5 `eafc04a7aa0a71efd73317f3097a5e70863f3d4385d2611863037c9b1fd7b273`。343从同一官方档16044743943接其余220块，再按原流程完成G5与井鞍判定；原六个井／共母状态和五个鞍截面状态分别按原件签名恢复。已受井、前两完整双源截面和原6864／6856物理空间不重求。原4%内缩区间保护Newton及全部门槛沿用。

R109双仓实际pull于09:48:13.957421／09:48:16.801976 UTC完成，根整读两原件并核三README未变。[实际记录](results/runs/47761635857/extension-8-rules-refresh/output/rules.json)。12份早期报告摘录以固定原页、连续行段及全SHA索引保存，原142177 B、索引17791 B；36段共697行全部逐字重构通过，保留23个原标题，未动科学JSON与图。

## 344. 0.6 mm固定／自由80°的8192源与实际试步实读（2026-12-07）

327的run47754978080／job146416209214在09:54:48 UTC结束计算步骤，归档09:54:50成功。正式ZIP16047447921共5936338 B，SHA-256 `5536bccce6a6d0a4044c31111e796021a330040f543abe52cd07a69c030ee9d2`。344只读原最后接受指针、原全／半步、新测割线及梯度方向、每组实际势差和Armijo判定、三种材料源及面网。原入场全步4436/4436已拒绝、半步2373/4436；后续完成数和新场驻定状态须据本次归档，未由运行时长推断。纯读取不新增主圈控制或积分。

## 345：从已受M15共同截面分接30°井、鞍

2026-12-07 18:15（Asia/Taipei）。342原件12456字节、SHA-256 `d9a3321cf6f975a71e97281278851e35461fe4e073e3c2bd8315b4ce73778893`，333官方归档及各材料索引均核验。共同截面C=6.76198212952455 mm；G3/G5完整328/556块，六量最大相对差.03431819657%，固定截面均正定。两支参数分别绑定已受M13井、鞍和同一M15场`fedffce4…`，复用原参考矩阵、坐标基及幅值导数。当前主圈控制603不变；正式净垒等待同厚两端各自受理。脚本SHA-256 `0c8f2d4ad982bbe85c1d3a6ef93190a07a44a272afd09be6705f6362b43895e8`；井／鞍参数SHA-256 `057bbe54a255e2ece7c51bdbfe2f8549defdec9066a826e456702cf256c93ba5`／`cc033925b293440a51fd07448645d606a836ed75e8453fff3e7033682a9fc035`。

## 346：接收0.6 mm固定／自由125°与原力矩窗口

334物理任务于2026-12-07 18:00:31（Asia/Taipei）结束，官方归档16049265720完整保留136573727字节，SHA-256 `05f518c6b34babecb8e0b1554a78d70306e07365713f795fc2f980e12daf4098`；小文件发布未成功。346只读原归档的父120°、新125°、三个独立材料源和面网；受理控制数与120°后的力矩绝值增减均由实际记录决定。脚本SHA-256 `bee209416d2f4718e3373f2e37c5efb053f96e44d28e7ba728047b907d1e3703`，绑定参数SHA-256 `063efaa10572b82c8c5954fd806db2e2bc9ae2f8c33541236b754df363186331`。不预填第604个连续控制。

## 347：0.6 mm固定／自由80°从实存梯度试步1873块接续

344原件SHA-256 `b3b44b9c11c8ef207a3b624a1f825fa36b6f014d339c944af78b83c497b60b4b`及决策原件`8811a6171f00e57469575ec9043645c28c4b0e55d2d40d56fba4b462080f34ab`均已整读，原327清单核定NPZ与三数组SHA。全／半步各4436块已完，势能分别增加.073751604571072／.01843773327689746 N·mm，均拒。当前accepted仍第0步，G5/8192余力2.0013935238865992×10⁻⁵，未过2×10⁻⁵。梯度候选x=`135b3536…`、方向`aea14915…`已存1873/4436块，余2563。347仅在原327参数追加同签名later_archive，原脚本SHA-256 `f26afa420f2907f64202961562e88b11c1dcb1d7e9bbd9bc851decc721667ae8`不变；不重积两完整试步。主圈603控制不变。

## 348：接收0.4 mm固定／同步返105°原方向与材料游标

328于2026-12-07 18:18:03（Asia/Taipei）停止，官方归档16050431000已保留901156字节，SHA-256 `d0fe9ba8cb25219e46703ab5269c8ae6ddad3542a65ff7ea7f6dcdd78dee980c`；小文件发布未成功。348仅从此归档读原650方向的真实试步、实际材料块和已受场变化，并区别原九个试场与此次实方向；没有新积分、控制或门槛。脚本SHA-256 `07ba59eb4a1a8f57ff356a490d7e879108a5fa67ca4476ac60e9166933e7b0a6`，绑定参数SHA-256 `63b99fc744932e173145f73d0aeba3672f471baeb04ed0cf85b80ce392e8e712`。是否新增受理场及停因由原件确定。
