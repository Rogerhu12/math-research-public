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

## 349：125°实场、604控制与2447完整独立源接收

346原件23782字节、SHA-256 `5f8207392883835aca7832180b3c164cf586e40243399244f07225ecf3963899`；其原run.json已转入固定提交 `ffd5d27ff5d5173fea8dc609b7d7a55904a5eb75`，2260字节、SHA-256 `a917f5dc6dd6c529d7aaf4d73ce24fb801ec60dd146979c2bcb7d3ef9f1a622c`。349接收脚本逐字重放9343字节的604表，SHA-256 `f1344bd5481d78b5f11e750df8db3a9af61ee5d415b1cb9ecfa7520e71da7295`；五项全表峰不变，下极零矩并列计数25→26。125°后矩绝值已下降，未增130°。338原件27978字节、SHA-256 `40d3a239e5b4d7d3e69148ea756b7a899c5880a23ff884418d46657d5d573d69`，三源驻场及65个源／面／空间数值元组复核通过；外内两空间差仍保留未过。R110两仓实际pull时刻10:20:51.073892／10:20:55.527001 UTC，距上次1957.116471／1958.725025秒，三README对象未变。348仅重试纯读取发布，不新增物理计算。

### 350：接收四个实际材料搜索归档

第329批 H020 软指自由295°、H040 固定自由75°、H080 固定自由50°、H080 软指同步90°的物理作业已各自留下官方归档。只运行纯读取入口，分别保留最后受理场、已存方向和实际步长、完整/未完材料积分及面网归属；不重算物理，不把停点当作新驻点，不增加主路径控制。H080 固定同步返310°仍由原作业计算，本次不绑定未到归档。四个 ZIP 的运行号、大小及 SHA-256 均写入参数。

入口 `read_five_held_material_fields_after_their_measured_search_directions_and_saved_trials_4f20805d.py`，SHA-256 `236db16cbb2d3efe8cb7a1592c461c415a5d2d9a3509c7c2dd6910bc51d77c95`；参数 `read_four_held_material_fields_after_their_measured_search_directions_and_saved_trials_4f20805d.json`，SHA-256 `bc90387640c42c148017c9654c8483bf588b4a528fa3dae7f1c7492395b797f1`。根和独立复核均通过实际归档登记及静态归属检查；数值结论待完整小表返回。

### 351：0.4 mm软指自由270°的两个表面峰

338已核定原2447方向的三源驻定、两面网一致。2435→2447外／内面峰差17.749057%／17.484709%仍未过2%，故只在两个实峰位增加六个局部曲率分量。保留原2451个物理分量、2445个壳允许方向、六个刚体控制与两指簧；新层分别为2457、2451，计指移共2453方向。原场零嵌入时复用完整三源梯度，仅补新增六列虚功；发生位移后核该新场的实际积分与面峰。新的位移空间是否收敛仍待运行，不增加主圈控制。

入口脚本 SHA-256 `28e310bf02f284fe966faa8aaa8fe5cba9284c824d0f23b419c1280e79f0666c`；参数 SHA-256 `e27ad2741cf068c0c3fe75c41723a58173207a8de5024f959f1e7fc1b6b4fc00`。原338官方ZIP与八个完整梯度／积分成员逐一验签，根及独立复核通过静态归属检查。

### 352：接收0.8 mm软指自由270°的完整源和面网

340物理步骤已成功，官方归档16051033614为266539 B、SHA-256 `502583e7d62548953805a49717ee7a997eedf048d00a025757c020815f3a8235`，小表发布步骤失败。本批仅从原ZIP读取完整结果，保留339受场、三源实际驻定标记、两方向面网差及原空间比较。原物理不重算；相邻275°加载／265°局卸须在这些实际量核过后启动。

纯读脚本 SHA-256 `e920bab81ee73e5b583cc74f6b5fda6557af587bb75315772a2512196ff1a565`，参数 SHA-256 `5b5e3af2630cd685832082d1dbad861040065d87c89c2570223fcb26fd91ae56`；根及独立复核通过静态检查，数值结论待回读。

### 353：返105°续接实际第三方向

348第三次纯读已发布，根和独立复核确认两受理步、五个完成试步的真实势差及第三方向397/2218背景游标。353仅给原worker加入#328官方later_archive，从同一650方向和已存割线接续；不把降能迭代当成新平衡点，主圈仍604控制。参数SHA-256 `3766275bb8ebbd44e18dddc2cc51b4d98a7ed1550031092748125029ffff8d4b`。

352同时完整收到0.8 mm软指自由270°的两独立源与三面网。G3/4096已驻、G5/2048未驻；根重放87个源、面网和空间比较。由此只增加同场G5/8192角向核对，暂不进入邻角。原数据与逐项状态已更新REPORT及两张对照表。

### 354–355：同场8192角源与四案已成材料状态

354保留352的3023方向位移、指移、G5/4096与完整G3/4096、三张面网，只增加G5/8192积分。粗G5/2048余力3.93233422×10⁻⁵的失败记录单列保留；新的驻定汇总明列G3/4096和8192，主4096另核，不把粗层改称通过。入口SHA-256 `47b6e1c97d2f7e72a629e6c41e852b0ce45af1cf8f71ffe857b6146b1dae13e3`，参数 `b282443be8f719e9416a7ee6ca8fbb9b0c9c053eedba87edf5979be494ea81f6`；新增驻点和主圈控制均零。

355直接读取350已经生成的官方45186 B纯读归档16054161197（SHA-256 `437f8800de3bb8a8453eb297653b28417a60c08bc00bafeb7849fa85cd58deab`）。四案小表保当前原数、全部受理步、最新方向与其实际试步、所有未完游标；较早重复历史保原成员大小、SHA及ZIP出处。科学阈值不变，没有新积分。入口SHA-256 `b13f941edde6730163d7cedfd0ec86f9406c732cc631e53899d9e22d0058a926`，参数 `7fda253b9222a515b747846e1025b13ca9e171018342743c64bbf10d9aae006a`。两入口均经根及交叉静态复核。

### 357：六分量入口的旧场恢复顺序

351原运行47806390854在恢复旧M16父场时停止，错误为 `Unmatched frozen M16 chart or source geometry`。真实失败原件3532 B、SHA-256 `fb6fd40c8624ab1c7ed7fcc5fb121999ed3a41b9bcb045f140bc1b792252b254`；尚未进入新增六列的材料积分。该守卫合并检查网格、富集系数和参考矩阵，日志未区分具体哪项不同。

与成功338的入口相比，351提前导入NumPy。原4096模块会先设置native profile再初始化数学库；357改为在导入父模块后使用其 `previous.np`，复用成功入口的顺序。脚本新SHA-256 `9c17032a03c7b100796205c9ddd9fef92f9156fd1e6f75c448fbe32946e21ba8`，只有此导入顺序及一行空白改变，全部身份门和数学函数保留，原参数／job不变。实际是否通过旧场校验待本次运行。

### 358：续接四案实际材料游标

2026-12-07 11:51:37 UTC，Mech-q151-4f20805d-20261202。355已回收H2自由295°、H4固定自由75°、H8固定自由50°及软同步90°，累计受理步为2／13／3／14；四个当前余力均未过2×10⁻⁵。原完整积分和试步直接复用，分别续1120/2218、342/2218、27/51矩形、329/2218的真实游标，未增主圈控制。

本批只加三份restart_archive参数、四个作业登记及统一请求，两个原worker代码不变。当前数值、源与待完项已更新握法表、GAPS和逐量对照；主圈保持604，根及交叉复核均核对实际归档和方向归属。请求SHA-256 `67aacb85c9ec8c273c40a500db28abdad2c1cb926afc90ac52c5a3d6c3d5c90a`。

### 359：正文同步、直接读档与索引格式

2026-12-07 12:02:16 UTC，Mech-q151-4f20805d-20261202。REPORT更新四个358续算场的355实际状态，并把0.6 mm固定自由的125°负峰下降侧写实；原数、24图及原章节均保留。R113实际双仓pull于11:52:30.518914／11:52:37.594119 UTC完成，规则不变；358四案运行47814390232，均承接原保存工作。

五案纯读入口直接复用350验真与355小表逻辑，五档尚空、未启动；避免再次分两次读取同一结果。运维writer只将原manifest恢复索引的编码改为紧凑JSON，并用同编码估算容量，原成员及SOURCE_MANIFEST其它键保持原值；实际节省待下一次正常发布，不另发格式任务。

### 360：恢复已成六分量，修复结果目录创建

357运行47811770188已通过旧M16场校验，完成G5/4096的六个曲率分量功和自然矩阵边块，随后首次保存fields下的完整梯度时因父目录未创建停止。实际5943 B读件、6370 B错误和4546 B运行清单已完整核对；零嵌入新空间为2457壳坐标、2451允许壳方向加两簧，目前受理更新、独立新场源和面网均空。

360仅在measure与terminal两个保存点各加一次mkdir，从官方ZIP16058450495（124285 B，SHA-256 `cb7bf8b9c784658ff7945a2ff3cb2fd6e87935629c7e57bc7a4389bff4b9c22f`）恢复两身份记录和七NPZ。原材料／天然块与身份门不变，沿同一参数续算；新脚本SHA `97b83d6d0a7a65a78de6d43850209c1ed84b30b88836e4d0290c38214d5d8114`、恢复参数SHA `907aa5c527c56236c7b674c79954ae064c59914af0f5573d052a8c15149f370f`。359索引编码已在此次正常发布生效，索引532217→463395 B，含新增读件后的目录净变化−41719 B；原逐字恢复来源保持。

### 361：整理当前工程状态

2026-12-07 12:25:41 UTC，Mech-q151-4f20805d-20261202。REPORT与GAPS精简重复过程并指向已刊逐量表，原第1–10节、11.7历史段和24图保留。H6固定自由125°已跨反向矩峰，H4软自由2447的第三套材料源已完整；未驻场和超差量仍按原门槛列示。R114实际双pull均成功、规则未变，360续算已进入物理步骤。

本批只有文字整理，未新增主圈控制或平衡场。恢复信息见离主线检查点fc1c14b9b1fbfbc54840aa21546b1cf1ef6dbfb1；H8软指自由的两邻模板位于d1a064b7acd2efd6a349c92c868b62ce5b40ac6c，源档仍空，须待354实际4096→8192核对后才绑定。

### 362：接收0.8 mm软指同步90°的已成材料校正

2026-12-07 12:52:34 UTC，Mech-q151-4f20805d-20261202。358运行47814390232的job146612784627物理步骤于12:48:14 UTC成功，数值归档上传成功，小表提交步骤失败。官方ZIP16061721463为2096078 B，SHA-256 `fd30d59d178a8feb595b91f3e8b7473eccdaaa68faae2691e09da29e367900c0`；原物理不重跑。

本批只把359直接读档入口的H080_soft90绑定到这份真实归档。核355原14步前缀并读当前x/d、完整材料源和面网，是否驻定与各量相邻差均以实际小表为准。其余物理作业继续，主圈仍604控制；参数SHA-256 `44095ecf30983d0c710c7945c1638fffb7bc29b29c78741b64b2430cf124670a`。
