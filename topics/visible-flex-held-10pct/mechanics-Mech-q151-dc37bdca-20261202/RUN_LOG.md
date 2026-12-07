# q151 力学计算记录

第334批固定原文共48398字节、232行，SHA-256 `3b47dbb8396590d11c621ebeb833811e07d1f7ebb7ef8da8702ba2effe924eb2`。各段行号连续，从原标题起算，段摘要包含原文件中的换行。完整命令、参数、历史失败和原链接均可在固定版本查阅。[整份原文](https://github.com/Rogerhu12/math-research-public/blob/0ea7bc8e4f3cdbb91624a7fa70682a0434a88f25/topics/visible-flex-held-10pct/mechanics-Mech-q151-dc37bdca-20261202/RUN_LOG.md)

第1至227批的运行、实际恢复、失败位置和更正记录已整份保存。按原提交浏览时，历史记录中的相对链接仍从原工程根目录打开。[原位置浏览](https://github.com/Rogerhu12/math-research-public/blob/2263f74c1bd13ad645905155b733be204de394b2/topics/visible-flex-held-10pct/mechanics-Mech-q151-dc37bdca-20261202/RUN_LOG.md) · [完整逐字归档](notes/RUN_LOG_through_227_4f20805d.md)

[原文第1–8行](https://github.com/Rogerhu12/math-research-public/blob/0ea7bc8e4f3cdbb91624a7fa70682a0434a88f25/topics/visible-flex-held-10pct/mechanics-Mech-q151-dc37bdca-20261202/RUN_LOG.md#L1-L8) · SHA-256 `f5ec464eaa3cbefebb008264c3725a7e07fab198570fefb69de02b743c4e6be8`

## 最近的实测和接续

604个实受控制覆盖16种握持工况。0.6 mm固定指距、下极自由已受至125°，115°、120°、125°矩绝值先升后降；五项载荷的全表绝峰保持原值，该负矩窗口已闭合。按工况、角度及具体量查阅[正式604控制表](results/source_receipts/sixteen_grip_load_bounds_with_actual_604_controls_4f20805d.json)、[16案工程表](notes/contact_sixteen_grip_cases_measured_peaks_and_engineering_convergence_4f20805d.md)和[当前数值缺口](notes/global_4f20805d/GAPS.md)。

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

第316–340批下列各段保存在固定提交 `ba6cfb449977253cf64cb1c717752d39044234fc`；[完整原文](https://github.com/Rogerhu12/math-research-public/blob/ba6cfb449977253cf64cb1c717752d39044234fc/topics/visible-flex-held-10pct/mechanics-Mech-q151-dc37bdca-20261202/RUN_LOG.md) 共37911字节，SHA-256 `8e1e4a9be6e3f594e73b4a13c4226f6748f939782f67a2baa8277720949e79db`。各原标题保留，链接给出原行号和段摘要。当前接续见第341批以后的记录。

### 第316批：已成档井端小表

[原文第55–58行](https://github.com/Rogerhu12/math-research-public/blob/ba6cfb449977253cf64cb1c717752d39044234fc/topics/visible-flex-held-10pct/mechanics-Mech-q151-dc37bdca-20261202/RUN_LOG.md#L55-L58) · 325字节 · SHA-256 `fbc3f03ab5afc513ad312b7989610774533c1394eb6abf24c8e7c5d5e8164027`

### 第317批：两个原档回读及30°实井对照

[原文第59–62行](https://github.com/Rogerhu12/math-research-public/blob/ba6cfb449977253cf64cb1c717752d39044234fc/topics/visible-flex-held-10pct/mechanics-Mech-q151-dc37bdca-20261202/RUN_LOG.md#L59-L62) · 343字节 · SHA-256 `a710bd3125b4775d84dc383cf16f4d50a3f475ddf0bce5321e64904c7ff6a5c6`

### 第318批：当前2447握持场的独立源与面网

[原文第63–68行](https://github.com/Rogerhu12/math-research-public/blob/ba6cfb449977253cf64cb1c717752d39044234fc/topics/visible-flex-held-10pct/mechanics-Mech-q151-dc37bdca-20261202/RUN_LOG.md#L63-L68) · 1041字节 · SHA-256 `09085ead8c20dde8d742fed2e2f9f9ee2146b61c77cd5124affc073ad1990b3d`

### 第319批：冻结模型导入顺序与原80°回读

[原文第69–72行](https://github.com/Rogerhu12/math-research-public/blob/ba6cfb449977253cf64cb1c717752d39044234fc/topics/visible-flex-held-10pct/mechanics-Mech-q151-dc37bdca-20261202/RUN_LOG.md#L69-L72) · 348字节 · SHA-256 `1bd719ffb6252e20d040b1d94893ff85f37f808d2ccaa63fde3313e8799b37af`

### 第320批：第97次原pull记录与历史来源索引

[原文第73–76行](https://github.com/Rogerhu12/math-research-public/blob/ba6cfb449977253cf64cb1c717752d39044234fc/topics/visible-flex-held-10pct/mechanics-Mech-q151-dc37bdca-20261202/RUN_LOG.md#L73-L76) · 350字节 · SHA-256 `f74aaa272485d03d64ec7fffd8392283df0d3da32d4e42ac608a1bd1c3fa798d`

### 第321批：保留原材料模型的数值类型

[原文第77–80行](https://github.com/Rogerhu12/math-research-public/blob/ba6cfb449977253cf64cb1c717752d39044234fc/topics/visible-flex-held-10pct/mechanics-Mech-q151-dc37bdca-20261202/RUN_LOG.md#L77-L80) · 344字节 · SHA-256 `aaa9ff6d043f60fbd17d0ac2cd5c4af6ea7cdd456f025042747df9e4b423500a`

### 第322批：0.8 mm软指自由270°原场及实际停点

[原文第81–84行](https://github.com/Rogerhu12/math-research-public/blob/ba6cfb449977253cf64cb1c717752d39044234fc/topics/visible-flex-held-10pct/mechanics-Mech-q151-dc37bdca-20261202/RUN_LOG.md#L81-L84) · 352字节 · SHA-256 `99b92d40f69c7b3e0e89ab9d28a0326edea437398912915d2dd6530b9e100a57`

### 0.8 mm固定自由80°受理及600控制

[原文第85–88行](https://github.com/Rogerhu12/math-research-public/blob/ba6cfb449977253cf64cb1c717752d39044234fc/topics/visible-flex-held-10pct/mechanics-Mech-q151-dc37bdca-20261202/RUN_LOG.md#L85-L88) · 336字节 · SHA-256 `ac29dda9681b39df3619008834522545c55d7d5a300603170dd77fc3c55a2bf5`

### 第323批：0.2 mm固定同步270°两侧的原实场

[原文第89–92行](https://github.com/Rogerhu12/math-research-public/blob/ba6cfb449977253cf64cb1c717752d39044234fc/topics/visible-flex-held-10pct/mechanics-Mech-q151-dc37bdca-20261202/RUN_LOG.md#L89-L92) · 349字节 · SHA-256 `8309d16a2fa87dc59fd05163f04e364192b0333d0b7a35ec01b44d027dde6989`

### 第324批：0.8 mm软指270°新场自己的剩余积分

[原文第93–96行](https://github.com/Rogerhu12/math-research-public/blob/ba6cfb449977253cf64cb1c717752d39044234fc/topics/visible-flex-held-10pct/mechanics-Mech-q151-dc37bdca-20261202/RUN_LOG.md#L93-L96) · 352字节 · SHA-256 `df9bfa638c94633ccbc3b4d1ac7755cc566b5057cf4d17a8889b8566d57bd7c1`

### 第325批：正权105°实停点与同厚M17井鞍

[原文第97–100行](https://github.com/Rogerhu12/math-research-public/blob/ba6cfb449977253cf64cb1c717752d39044234fc/topics/visible-flex-held-10pct/mechanics-Mech-q151-dc37bdca-20261202/RUN_LOG.md#L97-L100) · 346字节 · SHA-256 `295cbff6d8bfe431b9998f8a6d27b181e8444c9750acb34d08042d1bcc839c55`

### 第326批：原试步与M17鞍点的实际续算

[原文第101–104行](https://github.com/Rogerhu12/math-research-public/blob/ba6cfb449977253cf64cb1c717752d39044234fc/topics/visible-flex-held-10pct/mechanics-Mech-q151-dc37bdca-20261202/RUN_LOG.md#L101-L104) · 344字节 · SHA-256 `119675672bc586052bee468927dbeda31d444f229ca2d47821b29723fa96e948`

### 0.2 mm固定同步270°及同母场两邻点

[原文第105–110行](https://github.com/Rogerhu12/math-research-public/blob/ba6cfb449977253cf64cb1c717752d39044234fc/topics/visible-flex-held-10pct/mechanics-Mech-q151-dc37bdca-20261202/RUN_LOG.md#L105-L110) · 1012字节 · SHA-256 `d97bdb96c81f0298e1ad3abacc9d75d281ebac0a7a6928698c91970e5310ceda`

### 第327批：H6实测半步与H4原停因

[原文第111–114行](https://github.com/Rogerhu12/math-research-public/blob/ba6cfb449977253cf64cb1c717752d39044234fc/topics/visible-flex-held-10pct/mechanics-Mech-q151-dc37bdca-20261202/RUN_LOG.md#L111-L114) · 336字节 · SHA-256 `7ed6e6403a4e9571b78b810a46b4edfc73d4151a8cc12f73017684d93c0910c5`

### Mech-q151-4f20805d：延续328，真实停止后的同空间校正与五档读取

[原文第115–118行](https://github.com/Rogerhu12/math-research-public/blob/ba6cfb449977253cf64cb1c717752d39044234fc/topics/visible-flex-held-10pct/mechanics-Mech-q151-dc37bdca-20261202/RUN_LOG.md#L115-L118) · 377字节 · SHA-256 `29a0b1acc302ea264ab80045eb3932ce1d5d9647fadb59dfbf073b48b81fe744`

### 第329批：五个实际受理场与未完材料试步

[原文第119–122行](https://github.com/Rogerhu12/math-research-public/blob/ba6cfb449977253cf64cb1c717752d39044234fc/topics/visible-flex-held-10pct/mechanics-Mech-q151-dc37bdca-20261202/RUN_LOG.md#L119-L122) · 350字节 · SHA-256 `bf595f78cc64ba36414d1507aeb3a8fded7bb9e8bccb20a9393519fd92dc03aa`

### 第330批：30°同厚M13鞍点与有符号能垒的原档接收

[原文第123–126行](https://github.com/Rogerhu12/math-research-public/blob/ba6cfb449977253cf64cb1c717752d39044234fc/topics/visible-flex-held-10pct/mechanics-Mech-q151-dc37bdca-20261202/RUN_LOG.md#L123-L126) · 360字节 · SHA-256 `167c6e1f49838aaea0e1953c9615feb474a0a7b930058a05f7020bfcfbf6cec0`

### 第331批：启动失败后的原双仓拉取

[原文第127–130行](https://github.com/Rogerhu12/math-research-public/blob/ba6cfb449977253cf64cb1c717752d39044234fc/topics/visible-flex-held-10pct/mechanics-Mech-q151-dc37bdca-20261202/RUN_LOG.md#L127-L130) · 341字节 · SHA-256 `2214d2bfc2dd70a44d8ddecd447e61d771d3b9f8e7fcd029ec4443075aaefad9`

### 第332批：30°原第三鞍截面的实际续算

[原文第131–136行](https://github.com/Rogerhu12/math-research-public/blob/ba6cfb449977253cf64cb1c717752d39044234fc/topics/visible-flex-held-10pct/mechanics-Mech-q151-dc37bdca-20261202/RUN_LOG.md#L131-L136) · 1267字节 · SHA-256 `f1d8dac394ad098423cc661afe8d582a03cd2b3537d2eb06ccceff685e0ab7c9`

### 第333批：0.6 mm负矩窗口的原数与30°必要的相邻空间

[原文第137–146行](https://github.com/Rogerhu12/math-research-public/blob/ba6cfb449977253cf64cb1c717752d39044234fc/topics/visible-flex-held-10pct/mechanics-Mech-q151-dc37bdca-20261202/RUN_LOG.md#L137-L146) · 2138字节 · SHA-256 `92f5b7bb0c6fcec3b183c4f4a7c38439985459cc04b2ec9e3450d490a6501256`

### 第334批：603控制库存及0.6 mm反矩峰的单点下降侧

[原文第147–157行](https://github.com/Rogerhu12/math-research-public/blob/ba6cfb449977253cf64cb1c717752d39044234fc/topics/visible-flex-held-10pct/mechanics-Mech-q151-dc37bdca-20261202/RUN_LOG.md#L147-L157) · 1522字节 · SHA-256 `fc6da08cccc4278d44ef83c8b89c226611b1293b4fb9778eb74182e26e96825a`

### 第335批：三张既有材料源与面网比较的提前接收

[原文第158–167行](https://github.com/Rogerhu12/math-research-public/blob/ba6cfb449977253cf64cb1c717752d39044234fc/topics/visible-flex-held-10pct/mechanics-Mech-q151-dc37bdca-20261202/RUN_LOG.md#L158-L167) · 1988字节 · SHA-256 `45afaa9ef46d1db6ed56c85314a3ecc6940adce9c4c9bd4dd3c30ca836321ef0`

### 第336批：30°M13第三鞍截面的实际归档接收

[原文第168–177行](https://github.com/Rogerhu12/math-research-public/blob/ba6cfb449977253cf64cb1c717752d39044234fc/topics/visible-flex-held-10pct/mechanics-Mech-q151-dc37bdca-20261202/RUN_LOG.md#L168-L177) · 2536字节 · SHA-256 `65d86a7ecf614670ee9778833771b5d0bdfa23525779046a0c54fb6f39abbed0`

### 第337批：0.4 mm软指自由270°原材料源的实际归档

[原文第178–187行](https://github.com/Rogerhu12/math-research-public/blob/ba6cfb449977253cf64cb1c717752d39044234fc/topics/visible-flex-held-10pct/mechanics-Mech-q151-dc37bdca-20261202/RUN_LOG.md#L178-L187) · 2126字节 · SHA-256 `22cd7bbf76c451059cb1b0ccc1da79a0909c6e24dee1e11ffd310050e11d4700`

### 第338批：同一2447场的775个剩余材料块

[原文第188–191行](https://github.com/Rogerhu12/math-research-public/blob/ba6cfb449977253cf64cb1c717752d39044234fc/topics/visible-flex-held-10pct/mechanics-Mech-q151-dc37bdca-20261202/RUN_LOG.md#L188-L191) · 669字节 · SHA-256 `4b22417ab4a6120d61cf8eb45b7a77de98f4a1082232b909fabb1d59b43c9614`

### 第339批：0.8 mm软指自由270°原324末场接收

[原文第192–201行](https://github.com/Rogerhu12/math-research-public/blob/ba6cfb449977253cf64cb1c717752d39044234fc/topics/visible-flex-held-10pct/mechanics-Mech-q151-dc37bdca-20261202/RUN_LOG.md#L192-L201) · 2425字节 · SHA-256 `8965edfdaa3310dea6d56feca665d7f153971d59030607584158d699b84c063d`

### 第340批：0.8 mm已受270°场的独立源与经角读网

[原文第202–205行](https://github.com/Rogerhu12/math-research-public/blob/ba6cfb449977253cf64cb1c717752d39044234fc/topics/visible-flex-held-10pct/mechanics-Mech-q151-dc37bdca-20261202/RUN_LOG.md#L202-L205) · 820字节 · SHA-256 `cba840cbcf59c298d0f40a8e00281b8d754bee48005d130f35b3e5d2369f1716`

## 341. 90° M17鞍支归档实读（2026-12-07）

固定原文 34396 B，SHA-256 `1718f83c3ae32d9550e725df1bbf15ccddbbf2b6df2d46a7d91389cbee964a85`。[完整原文](https://github.com/Rogerhu12/math-research-public/blob/352a2e3a7cccc236d611d800009634bd5ae25dbd/topics/visible-flex-held-10pct/mechanics-Mech-q151-dc37bdca-20261202/RUN_LOG.md)

原文 L165–170 · `ee6345c199a76f9e66f32ae0d985147ea3ca56c671b69644053bcd870b1d1454`

[原记录](results/runs/47761635857/extension-7-rules-refresh/output/rules.json)

## 342. 30° M15共同负截面实读与90°当前停点（2026-12-07）

原文 L171–176 · `1292f4a297faffdd38c1d301309118782a25eabf42e1d8cded98e1bb80f8e15f`

[实际截面、停止记录与逐项比较](results/runs/47790802259/extension-1-read-a90-M17-resumed-saddle-and-same-thickness-signed-barrier/output/a90_M17_actual_resumed_saddle_and_same_thickness_signed_barrier.json)

## 343. 90° M17第三实截面的接续（2026-12-07）

341原件证明第三C=6.677403259484885 mm、G3源108/328块，实父为第一截面G5 `eafc04a7aa0a71efd73317f3097a5e70863f3d4385d2611863037c9b1fd7b273`。343从同一官方档16044743943接其余220块，再按原流程完成G5与井鞍判定；原六个井／共母状态和五个鞍截面状态分别按原件签名恢复。已受井、前两完整双源截面和原6864／6856物理空间不重求。原4%内缩区间保护Newton及全部门槛沿用。

R109双仓实际pull于09:48:13.957421／09:48:16.801976 UTC完成，根整读两原件并核三README未变。[实际记录](results/runs/47761635857/extension-8-rules-refresh/output/rules.json)。12份早期报告摘录以固定原页、连续行段及全SHA索引保存，原142177 B、索引17791 B；36段共697行全部逐字重构通过，保留23个原标题，未动科学JSON与图。

## 344. 0.6 mm固定／自由80°的8192源与实际试步实读（2026-12-07）

原文 L183–186 · `14445a88f08b59d8f2ffea3d3e07c0dc36623c9fb83c4c0c3d58811133a5368a`

## 345：从已受M15共同截面分接30°井、鞍

2026-12-07 18:15（Asia/Taipei）。342原件12456字节、SHA-256 `d9a3321cf6f975a71e97281278851e35461fe4e073e3c2bd8315b4ce73778893`，333官方归档及各材料索引均核验。共同截面C=6.76198212952455 mm；G3/G5完整328/556块，六量最大相对差.03431819657%，固定截面均正定。两支参数分别绑定已受M13井、鞍和同一M15场`fedffce4…`，复用原参考矩阵、坐标基及幅值导数。当前主圈控制603不变；正式净垒等待同厚两端各自受理。脚本SHA-256 `0c8f2d4ad982bbe85c1d3a6ef93190a07a44a272afd09be6705f6362b43895e8`；井／鞍参数SHA-256 `057bbe54a255e2ece7c51bdbfe2f8549defdec9066a826e456702cf256c93ba5`／`cc033925b293440a51fd07448645d606a836ed75e8453fff3e7033682a9fc035`。

## 346：接收0.6 mm固定／自由125°与原力矩窗口

原文 L191–194 · `8a7f50c631b72e2abdd95e859e68c65fbb183f45e8c52de87b6079cea1bf4574`

## 347：0.6 mm固定／自由80°从实存梯度试步1873块接续

344原件SHA-256 `b3b44b9c11c8ef207a3b624a1f825fa36b6f014d339c944af78b83c497b60b4b`及决策原件`8811a6171f00e57469575ec9043645c28c4b0e55d2d40d56fba4b462080f34ab`均已整读，原327清单核定NPZ与三数组SHA。全／半步各4436块已完，势能分别增加.073751604571072／.01843773327689746 N·mm，均拒。当前accepted仍第0步，G5/8192余力2.0013935238865992×10⁻⁵，未过2×10⁻⁵。梯度候选x=`135b3536…`、方向`aea14915…`已存1873/4436块，余2563。347仅在原327参数追加同签名later_archive，原脚本SHA-256 `f26afa420f2907f64202961562e88b11c1dcb1d7e9bbd9bc851decc721667ae8`不变；不重积两完整试步。主圈603控制不变。

## 348：接收0.4 mm固定／同步返105°原方向与材料游标

原文 L199–202 · `f8233968eab3b9ecf8fc22432f1e56155d107095ddc1d3813c8e5e4e5dab7673`

## 349：125°实场、604控制与2447完整独立源接收

原文 L203–206 · `f48da96e87ef6c7a2129ddc91ea3a5f1c8b4a0fc221d45fb8919af759610315a`

### 350：接收四个实际材料搜索归档

原文 L207–212 · `7f9ea7f95ba83b5ff49be1270b921e8bd8b74af10953d98db72e2a40097c803f`

### 351：0.4 mm软指自由270°的两个表面峰

原文 L213–218 · `79dd6707e92e46bf76a385e00d62b18306a9cc0aefc094af2f80aad8f24695f1`

### 352：接收0.8 mm软指自由270°的完整源和面网

原文 L219–224 · `4b1095e45a21e5f62dfdd01410ab3bf4d37b99d0f8ea71c11aacc868c8656749`

### 353：返105°续接实际第三方向

348第三次纯读已发布，根和独立复核确认两受理步、五个完成试步的真实势差及第三方向397/2218背景游标。353仅给原worker加入#328官方later_archive，从同一650方向和已存割线接续；不把降能迭代当成新平衡点，主圈仍604控制。参数SHA-256 `3766275bb8ebbd44e18dddc2cc51b4d98a7ed1550031092748125029ffff8d4b`。

352同时完整收到0.8 mm软指自由270°的两独立源与三面网。G3/4096已驻、G5/2048未驻；根重放87个源、面网和空间比较。由此只增加同场G5/8192角向核对，暂不进入邻角。原数据与逐项状态已更新REPORT及两张对照表。

### 354–355：同场8192角源与四案已成材料状态

354保留352的3023方向位移、指移、G5/4096与完整G3/4096、三张面网，只增加G5/8192积分。粗G5/2048余力3.93233422×10⁻⁵的失败记录单列保留；新的驻定汇总明列G3/4096和8192，主4096另核，不把粗层改称通过。入口SHA-256 `47b6e1c97d2f7e72a629e6c41e852b0ce45af1cf8f71ffe857b6146b1dae13e3`，参数 `b282443be8f719e9416a7ee6ca8fbb9b0c9c053eedba87edf5979be494ea81f6`；新增驻点和主圈控制均零。

355直接读取350已经生成的官方45186 B纯读归档16054161197（SHA-256 `437f8800de3bb8a8453eb297653b28417a60c08bc00bafeb7849fa85cd58deab`）。四案小表保当前原数、全部受理步、最新方向与其实际试步、所有未完游标；较早重复历史保原成员大小、SHA及ZIP出处。科学阈值不变，没有新积分。入口SHA-256 `b13f941edde6730163d7cedfd0ec86f9406c732cc631e53899d9e22d0058a926`，参数 `7fda253b9222a515b747846e1025b13ca9e171018342743c64bbf10d9aae006a`。两入口均经根及交叉静态复核。

### 357：六分量入口的旧场恢复顺序

原文 L237–242 · `69c9088433ba1b7207dad020ad8625ef7560b0f5dbf123ec73d85c9d13234731`

### 358：续接四案实际材料游标

2026-12-07 11:51:37 UTC，Mech-q151-4f20805d-20261202。355已回收H2自由295°、H4固定自由75°、H8固定自由50°及软同步90°，累计受理步为2／13／3／14；四个当前余力均未过2×10⁻⁵。原完整积分和试步直接复用，分别续1120/2218、342/2218、27/51矩形、329/2218的真实游标，未增主圈控制。

本批只加三份restart_archive参数、四个作业登记及统一请求，两个原worker代码不变。当前数值、源与待完项已更新握法表、GAPS和逐量对照；主圈保持604，根及交叉复核均核对实际归档和方向归属。请求SHA-256 `67aacb85c9ec8c273c40a500db28abdad2c1cb926afc90ac52c5a3d6c3d5c90a`。

### 359：正文同步、直接读档与索引格式

原文 L249–254 · `aef8f4143218329b0390dade595dca4ae2968c96a51492122e5e7c764f616d9b`

### 360：恢复已成六分量，修复结果目录创建

357运行47811770188已通过旧M16场校验，完成G5/4096的六个曲率分量功和自然矩阵边块，随后首次保存fields下的完整梯度时因父目录未创建停止。实际5943 B读件、6370 B错误和4546 B运行清单已完整核对；零嵌入新空间为2457壳坐标、2451允许壳方向加两簧，目前受理更新、独立新场源和面网均空。

360仅在measure与terminal两个保存点各加一次mkdir，从官方ZIP16058450495（124285 B，SHA-256 `cb7bf8b9c784658ff7945a2ff3cb2fd6e87935629c7e57bc7a4389bff4b9c22f`）恢复两身份记录和七NPZ。原材料／天然块与身份门不变，沿同一参数续算；新脚本SHA `97b83d6d0a7a65a78de6d43850209c1ed84b30b88836e4d0290c38214d5d8114`、恢复参数SHA `907aa5c527c56236c7b674c79954ae064c59914af0f5573d052a8c15149f370f`。359索引编码已在此次正常发布生效，索引532217→463395 B，含新增读件后的目录净变化−41719 B；原逐字恢复来源保持。

### 361：整理当前工程状态

2026-12-07 12:25:41 UTC，Mech-q151-4f20805d-20261202。REPORT与GAPS精简重复过程并指向已刊逐量表，原第1–10节、11.7历史段和24图保留。H6固定自由125°已跨反向矩峰，H4软自由2447的第三套材料源已完整；未驻场和超差量仍按原门槛列示。R114实际双pull均成功、规则未变，360续算已进入物理步骤。

本批只有文字整理，未新增主圈控制或平衡场。恢复信息见离主线检查点fc1c14b9b1fbfbc54840aa21546b1cf1ef6dbfb1；H8软指自由的两邻模板位于d1a064b7acd2efd6a349c92c868b62ce5b40ac6c，源档仍空，须待354实际4096→8192核对后才绑定。

### 362：接收0.8 mm软指同步90°的已成材料校正

2026-12-07 12:52:34 UTC，Mech-q151-4f20805d-20261202。358运行47814390232的job146612784627物理步骤于12:48:14 UTC成功，数值归档上传成功，小表提交步骤失败。官方ZIP16061721463为2096078 B，SHA-256 `fd30d59d178a8feb595b91f3e8b7473eccdaaa68faae2691e09da29e367900c0`；原物理不重跑。

本批只把359直接读档入口的H080_soft90绑定到这份真实归档。核355原14步前缀并读当前x/d、完整材料源和面网，是否驻定与各量相邻差均以实际小表为准。其余物理作业继续，主圈仍604控制；参数SHA-256 `44095ecf30983d0c710c7945c1638fffb7bc29b29c78741b64b2430cf124670a`。

## 第363批：16步软指同步90°的四源、三面网与历史索引

362运行47824607744／1、job146647664042纯读成功，首次发布`22d54fd036653196b944a63032d234ddcefb5d3e`。主源余力1.49976306918×10⁻⁵，四源均驻；根从原小表独立复算44非零材料比较、12近零矩绝差及34面网比较。旧14步前缀、两次新整步、651坐标／644壳方向／两簧／七控和能量闭合均核定。新数及来源见[逐量表](results/source_receipts/H080_soft_sync90_four_material_rules_and_three_face_grids_after_16_corrections_4f20805d.json)；旧三面空间超差保留，主圈仍604。

摘要脚本7271 B／SHA-256 `acff0a3d4ade01e1cb6ad69ed48db6afc7125bd75bf682d314a809a3900b3d6d`，结果8219 B／`cbaf0d5e940a7866f6b08b25182ad463a4ff9947a7c8f17091bb3017a5961cd0`；标准库入口已全文审阅，根独立重放数值通过，终端不可用未执行Python。报告原60820 B前段、11.7起4754 B后段及24张原图保留。十份历史说明压缩166506→89318 B，固定原文为352a2e3a7cccc236d611d800009634bd5ae25dbd；核38跨度SHA、全部旧标题及353旧链接，保留362实际追加段。R115根已核，README无变化。本批不触发物理作业。

## 第364批：90°软指同步三曲率分量及两个已成薄壳原档

0.8 mm软指／同步90°从363所核16步实场、四套完整材料梯度续算；原外压和内拉峰同点，先实算两主轴与方向重合度。共用轴成立时只加二次形函数的三个Cartesian分量，651／644壳方向加两簧→654／647加两簧，七平均极控、每指1 N/mm及原四正权窗不变。零嵌入只积新三列虚功，原1308／2218均匀块、各95矩形均复用；位移改变后在该场核四材料规则和三面网。入口保原两环观测、完整接触锚、原NPZ路径及全部SHA门。脚本30400 B／`aa50e604efac98d9876bc85cb18052c569e5ea6506649602bd1ea109ac886a10`，参数6253 B／`fe2500dd4c3767d8e0f49fc6be2f2b042665058613a0de9d86cfc8ae134601db`。根与独立复核均已全文检查，当前未有新空间结果。

343的M17鞍支物理成功、归档16061184083（10574626773 B／`211dfb24808b5ee13a971168694fcffd4aae5743e7335f066e76f0a346df6f0f`）；345的M15井支同样成功、归档16062842629（3467524934 B／`2611cf0b72cf9a46902a6a168be89410d8f520b909846ec0a716f0861cfb44ab`）。两者小表发布失败，使用已审纯读入口接收，不重算物理。M15本次只绑井，鞍档为空，配对须等待两实根；M17原正式配对与另行核定的两根差分分别保留。三作业均由本批固定总参数登记，主圈控制不变。

## 第365批：90°M17净垒收束、30°M15井及H8三列停点接收

364的两纯读job146663048276／146663048264均成功，根整读M17主表32297 B、M15主表9168 B与井追踪15364 B，按同源两端重算净／膜／弯差。90°M17三项M15→M17差.654261%／.640330%／.639381%均过2%，井中面3.83%例外保留；30°M15井的空间16量、源8量均过，按原局部误差门受理，待同母鞍。新数、脚本和归档关系见[新增实测对照](notes/held_and_free_shell_final_comparisons_4f20805d.md#90m17净垒通过及30m15实际井)。

H8三列物理job146663048360于13:32:57停止；官方ZIP16064697167为57131 B／SHA-256 `8053ff3001e47a6496d40771bf9d6733c6f722cea85d1367cdd7c8ad6a8149ab`。本批登记纯读，完整复制停止原因、实际阶段及已存自然矩阵／三列材料功身份，列缺项和父场匹配；不据作业失败推断停因。入口4325 B／`12dfdc872acb1523599c860efcb698e702592312715d082b22a028ca5e4b0224`，参数1526 B／`17cd41264bbe754d1c9eae2ff0b46fb0913253e59a6b873a0b55631d535ea937`，复用原签名下载与小文本读写函数。无新积分或平衡。

两份已闭历史段65988→45879 B，净减20109 B；根核23个原文跨度SHA、33原标题、83旧链接顺序及363最新实场原段。R116根已验两仓实际pull，README不变。GitHub读取限流13:23:45→13:33:46按一次退避恢复，终端13:28:40仍不可用；所有已有物理作业继续。

## 第367批：三列初场的实际停因与保存积分续用

365纯读run47833389363／job146677969728已成功。实际停止为进入solve时源码匹配读到临时enter，见[原停止说明](results/runs/47833389363/extension-1-read-H080-soft-sync90-original-three-column-stop-and-material-work/output/failed_H080_soft_sync90_measured_surface_curvature.json)。此前已完成三列G5虚功、自然矩阵及嵌入场的G5正权4／8阶95跨；两表面主轴平方重合度为1。初场新x=bc27da28…、算子5aa5b1d6…，投影余力.09196159534，尚无受理校正或新表面峰。已有HVP两探针误差7.274×10⁻¹⁶／5.628×10⁻¹⁶，新材料作用.208043067661 N·mm，与中心差分相合。

修复在模块导入时保存原after，solve期间恢复原函数，源匹配和接受门保留。续参绑定原ZIP，两identity与七数组的9个字节／SHA逐项核定；按实初场x/d限定材料目录恢复两套654壳、649投影梯度，保95跨，不重积。原物理参数SHA fe2500dd4c3767d8e0f49fc6be2f2b042665058613a0de9d86cfc8ae134601db不变；新入口32873 B／`ad748fbb13686d94be844b0dbd61d1f8bd60a9422ecbef3633db544539f5ef9b`，续参2722 B／`d6d50e53ef114c2857ae4aaabfb5ae3d281a14c6e707dad9310ee8577739bbf2`。根与独立复核通过，未执行失效终端。

366已将两份through227历史索引指向其完整固定原件，净减35507 B；原119／91标题和全分段SHA留在固定索引。R117两仓pull已整读核定，三README未改。

## 第368–369批：历史边界保留与首答的实际载荷口径

368提交685dc8eba84cc74661132857f4619f0c613c2739将五份已闭历史说明71614→21281 B，净减50333 B；固定原文f91d6cf659ae4a9324e44042f1c40eb1346d82ce的完整字节／SHA逐件核定。严格偏航的相对位姿、零能脱离、零预压阶次及适用条件保留，科学小表未改。

369只更新报告与交接的边界解释和604控摘要。题设只给端部绕轴角不唯一锁定零预压双指接触；已算持端循环另明确平均位置／倾斜。0.6 mm自由下极的腰指开力峰固定／软指在85°／90°，上矩峰在60°／70°，每侧端部切力取上矩除以0.020 m。旧60°样点原数仍列，各自前缀采样峰不称全程峰。根按599→600→603→604原登记复核，独立全局检查同意；没有新控制或物理重算。
