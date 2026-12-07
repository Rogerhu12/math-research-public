# q151 力学计算记录

第1至227批的运行、实际恢复、失败位置和更正记录已整份保存。按原提交浏览时，历史记录中的相对链接仍从原工程根目录打开。[原位置浏览](https://github.com/Rogerhu12/math-research-public/blob/2263f74c1bd13ad645905155b733be204de394b2/topics/visible-flex-held-10pct/mechanics-Mech-q151-dc37bdca-20261202/RUN_LOG.md) · [完整逐字归档](notes/RUN_LOG_through_227_4f20805d.md)

| 截止批次 | 原提交 | 原文字节 | SHA-256 |
|---:|---|---:|---|
| 227 | `2263f74c1bd13ad645905155b733be204de394b2` | 99,552 | `ef9b5d391f4382b21fc3601dd31f71f6cdef9adc253a26df9299ebd491fac23c` |

## 最近的实测和接续

| 批次 | 已实测的范围 | 记录 |
|---:|---|---|
| 225 | H150/.6 mm固定指距、下极自由从自然形到65°。加入三个真控制点后，16种手持工况共有151个受理点。 | [去程原场及当批命令](notes/reproduction_batch225_4f20805d.md) |
| 226 | H150/.2 mm软指自由去295°在2048角点重新驻定。30°近满瓣井鞍得到新增972个方向的虚功。该批登记了625控原数组的保存任务。 | [独立源、折点与原数组](notes/reproduction_batch226_4f20805d.md) |
| 227 | 同一.6 mm真实去45°场分别松腰和松极。.8 mm固定同步返310°获得本场3584维谱。D150/.6 mm五个固定半幅和H150/.8 mm两个增密半幅已有两源读数。 | [释放及离散检验](notes/held_release_stability_and_material_space_checks_4f20805d.md) · [当批来源](results/source_receipts/public_batch_227_sources_4f20805d.json) |

各工况截止角、数值空间和待验收量按真实回件更新。[主报告](REPORT.md) · [当前缺口](notes/global_4f20805d/GAPS.md) · [复现入口](REPRODUCE.md)

## 第228–285批的实际运行

运行号、提交、原参数、失败位置和当时已受理的控制均可按批次打开。个别失败发生在已保存数值后的回写阶段，以下原记录分别注明程序、工件与发布结果。最新各项空间与步长差见[实测表](notes/held_and_free_shell_measurement_tables_4f20805d.md)和[逐量未过项](notes/global_4f20805d/GAPS.md)。

| 工程批次 | 实际工作 | 固定版本的原记录 |
|---|---|---|
| 228–241 | 原载荷、材料空间、固定方位与受持路径 | [原运行与结果][original-run-log-228-285] · [稳定参数与复放命令][original-reproduction-228-285] |
| 242–256 | 曲线峰、折点邻壁、手持细步与整档恢复 | [原运行与结果][original-run-log-228-285] · [稳定参数与复放命令][original-reproduction-228-285] |
| 257–261 | 两个已考察的幅值窗口、手持首返及独立面峰 | [原运行与结果][original-run-log-228-285] · [稳定参数与复放命令][original-reproduction-228-285] |
| 262–270 | 两个软指整圈、三个方向虚功与相邻材料空间 | [原运行与结果][original-run-log-228-285] · [稳定参数与复放命令][original-reproduction-228-285] |
| 271–278 | 定幅端点、同支井鞍、H4/H8局部与原索引恢复 | [原运行与结果][original-run-log-228-285] · [稳定参数与复放命令][original-reproduction-228-285] |
| 279–285 | 受持控制、局部表面峰、满幅源与中间位移空间 | [原运行与结果][original-run-log-228-285] · [稳定参数与复放命令][original-reproduction-228-285] |

[完整运行记录，50,049字节，SHA-256 `4db74e95a02ec57d67f4ae1b4444d0a57418bfb0af4b20d3b833b19b1a5e444a`][original-run-log-228-285]

<a id="batch-286-315-history"></a>

## 第286–315批的运行索引

固定提交 `9a251d49b73a583026a246a778ca8ed187c44f1b` 保存了两份原文。下表的链接保留当时的运行号、实际停因、受理量、命令与逐件来源。完整 [RUN_LOG.md](https://github.com/Rogerhu12/math-research-public/blob/9a251d49b73a583026a246a778ca8ed187c44f1b/topics/visible-flex-held-10pct/mechanics-Mech-q151-dc37bdca-20261202/RUN_LOG.md) 为48,662字节，SHA-256 `91e1ff73f4b85ee610a3c81c7e597febd0fc9760be2177c7d8b0544f84a54c58`。完整 [REPRODUCE.md](https://github.com/Rogerhu12/math-research-public/blob/9a251d49b73a583026a246a778ca8ed187c44f1b/topics/visible-flex-held-10pct/mechanics-Mech-q151-dc37bdca-20261202/REPRODUCE.md) 为49,874字节，SHA-256 `70d2c73812a2d856493c7a476f516c310fb41c3345a09f8d1c2a43b99867cd73`。

| 工程批次 | 当批实测与执行范围 | 固定版本 |
|---|---|---|
| 286 | 0.1 mm、60°两个双源驻定薄壁场及另一个控制剩余88块积分。 | [运行记录](https://github.com/Rogerhu12/math-research-public/blob/9a251d49b73a583026a246a778ca8ed187c44f1b/topics/visible-flex-held-10pct/mechanics-Mech-q151-dc37bdca-20261202/RUN_LOG.md?plain=1#L34-L46) · [复现记录](https://github.com/Rogerhu12/math-research-public/blob/9a251d49b73a583026a246a778ca8ed187c44f1b/topics/visible-flex-held-10pct/mechanics-Mech-q151-dc37bdca-20261202/REPRODUCE.md?plain=1#L145-L163) |
| 287 | 0.4 mm返105°两表面峰、0.1 mm零幅端及已完成的满幅原档。 | [运行记录](https://github.com/Rogerhu12/math-research-public/blob/9a251d49b73a583026a246a778ca8ed187c44f1b/topics/visible-flex-held-10pct/mechanics-Mech-q151-dc37bdca-20261202/RUN_LOG.md?plain=1#L47-L61) · [复现记录](https://github.com/Rogerhu12/math-research-public/blob/9a251d49b73a583026a246a778ca8ed187c44f1b/topics/visible-flex-held-10pct/mechanics-Mech-q151-dc37bdca-20261202/REPRODUCE.md?plain=1#L164-L184) |
| 288 | 0.4／0.8 mm两个3009中间场六主量通过。读回0.6 mm软指自由115°、120°及原井鞍。 | [运行记录](https://github.com/Rogerhu12/math-research-public/blob/9a251d49b73a583026a246a778ca8ed187c44f1b/topics/visible-flex-held-10pct/mechanics-Mech-q151-dc37bdca-20261202/RUN_LOG.md?plain=1#L62-L81) · [复现记录](https://github.com/Rogerhu12/math-research-public/blob/9a251d49b73a583026a246a778ca8ed187c44f1b/topics/visible-flex-held-10pct/mechanics-Mech-q151-dc37bdca-20261202/REPRODUCE.md?plain=1#L185-L209) |
| 289 | 受持原档、0.6 mm满幅原场和90°第二厚度净垒。 | [运行记录](https://github.com/Rogerhu12/math-research-public/blob/9a251d49b73a583026a246a778ca8ed187c44f1b/topics/visible-flex-held-10pct/mechanics-Mech-q151-dc37bdca-20261202/RUN_LOG.md?plain=1#L82-L95) · [复现记录](https://github.com/Rogerhu12/math-research-public/blob/9a251d49b73a583026a246a778ca8ed187c44f1b/topics/visible-flex-held-10pct/mechanics-Mech-q151-dc37bdca-20261202/REPRODUCE.md?plain=1#L210-L234) |
| 290–291 | 30° M13折点及90° M15端点原档、两处270°局部。291曾尝试编码中继，科学表使用后续普通JSON。 | [运行记录](https://github.com/Rogerhu12/math-research-public/blob/9a251d49b73a583026a246a778ca8ed187c44f1b/topics/visible-flex-held-10pct/mechanics-Mech-q151-dc37bdca-20261202/RUN_LOG.md?plain=1#L96-L105) · [复现记录](https://github.com/Rogerhu12/math-research-public/blob/9a251d49b73a583026a246a778ca8ed187c44f1b/topics/visible-flex-held-10pct/mechanics-Mech-q151-dc37bdca-20261202/REPRODUCE.md?plain=1#L235-L238) |
| 292–293 | 同案四条路径实际新增六点，握持受理数572→578；保存0.1 mm两个3009场的原80步。 | [运行记录](https://github.com/Rogerhu12/math-research-public/blob/9a251d49b73a583026a246a778ca8ed187c44f1b/topics/visible-flex-held-10pct/mechanics-Mech-q151-dc37bdca-20261202/RUN_LOG.md?plain=1#L106-L113) · [复现记录](https://github.com/Rogerhu12/math-research-public/blob/9a251d49b73a583026a246a778ca8ed187c44f1b/topics/visible-flex-held-10pct/mechanics-Mech-q151-dc37bdca-20261202/REPRODUCE.md?plain=1#L239-L260) |
| 294–296 | 恢复归档入口并接此前已保存的材料块、状态与源梯度；对应运行号分别为47685393050、47686146545、47687488868。 | [运行记录](https://github.com/Rogerhu12/math-research-public/blob/9a251d49b73a583026a246a778ca8ed187c44f1b/topics/visible-flex-held-10pct/mechanics-Mech-q151-dc37bdca-20261202/RUN_LOG.md?plain=1#L114-L125) · [复现记录](https://github.com/Rogerhu12/math-research-public/blob/9a251d49b73a583026a246a778ca8ed187c44f1b/topics/visible-flex-held-10pct/mechanics-Mech-q151-dc37bdca-20261202/REPRODUCE.md?plain=1#L261-L292) |
| 297–298 | 0.2 mm去295°短步、0.8 mm去50°角向源；读回16个定幅场及0.6 mm去95°、100°。 | [运行记录](https://github.com/Rogerhu12/math-research-public/blob/9a251d49b73a583026a246a778ca8ed187c44f1b/topics/visible-flex-held-10pct/mechanics-Mech-q151-dc37bdca-20261202/RUN_LOG.md?plain=1#L118-L130) · [复现记录](https://github.com/Rogerhu12/math-research-public/blob/9a251d49b73a583026a246a778ca8ed187c44f1b/topics/visible-flex-held-10pct/mechanics-Mech-q151-dc37bdca-20261202/REPRODUCE.md?plain=1#L261-L292) |
| 299–300 | 0.4 mm固定自由75°内面峰、0.8 mm软指同步90°、返310°空间与3009中间场。固定同步125°读回显示120°负矩峰后回落。 | [运行记录](https://github.com/Rogerhu12/math-research-public/blob/9a251d49b73a583026a246a778ca8ed187c44f1b/topics/visible-flex-held-10pct/mechanics-Mech-q151-dc37bdca-20261202/RUN_LOG.md?plain=1#L122-L145) · [复现记录](https://github.com/Rogerhu12/math-research-public/blob/9a251d49b73a583026a246a778ca8ed187c44f1b/topics/visible-flex-held-10pct/mechanics-Mech-q151-dc37bdca-20261202/REPRODUCE.md?plain=1#L261-L298) |
| 301–302 | 四角临界厚度绘图及0.6 mm／90°满幅源；读回0.4 mm软指同步110°、115°。 | [运行记录](https://github.com/Rogerhu12/math-research-public/blob/9a251d49b73a583026a246a778ca8ed187c44f1b/topics/visible-flex-held-10pct/mechanics-Mech-q151-dc37bdca-20261202/RUN_LOG.md?plain=1#L147-L157) · [复现记录](https://github.com/Rogerhu12/math-research-public/blob/9a251d49b73a583026a246a778ca8ed187c44f1b/topics/visible-flex-held-10pct/mechanics-Mech-q151-dc37bdca-20261202/REPRODUCE.md?plain=1#L293-L303) |
| 303 | 已受手持控制593→595；两个270°原局部档读游标。0.1／0.2 mm的90°定幅场按各自中间空间复核。 | [运行记录](https://github.com/Rogerhu12/math-research-public/blob/9a251d49b73a583026a246a778ca8ed187c44f1b/topics/visible-flex-held-10pct/mechanics-Mech-q151-dc37bdca-20261202/RUN_LOG.md?plain=1#L158-L168) · [复现记录](https://github.com/Rogerhu12/math-research-public/blob/9a251d49b73a583026a246a778ca8ed187c44f1b/topics/visible-flex-held-10pct/mechanics-Mech-q151-dc37bdca-20261202/REPRODUCE.md?plain=1#L304-L322) |
| 304 | 普通原档转存及三个受持局部。首次计划因案例名超长停止，九项实际由第二次运行47712100813启动。 | [运行记录](https://github.com/Rogerhu12/math-research-public/blob/9a251d49b73a583026a246a778ca8ed187c44f1b/topics/visible-flex-held-10pct/mechanics-Mech-q151-dc37bdca-20261202/RUN_LOG.md?plain=1#L169-L179) · [复现记录](https://github.com/Rogerhu12/math-research-public/blob/9a251d49b73a583026a246a778ca8ed187c44f1b/topics/visible-flex-held-10pct/mechanics-Mech-q151-dc37bdca-20261202/REPRODUCE.md?plain=1#L323-L329) |
| 305 | 两处定幅六主量接收；0.4／0.8 mm去270°分别从531／2218、3744／4436块接续；30° M13同厚井鞍分别接续。 | [运行记录](https://github.com/Rogerhu12/math-research-public/blob/9a251d49b73a583026a246a778ca8ed187c44f1b/topics/visible-flex-held-10pct/mechanics-Mech-q151-dc37bdca-20261202/RUN_LOG.md?plain=1#L180-L193) · [复现记录](https://github.com/Rogerhu12/math-research-public/blob/9a251d49b73a583026a246a778ca8ed187c44f1b/topics/visible-flex-held-10pct/mechanics-Mech-q151-dc37bdca-20261202/REPRODUCE.md?plain=1#L330-L334) |
| 306 | 60° M11有限放弦折点、井和鞍，正权材料积分及0.2 mm固定同步270°的两个邻点。 | [运行记录](https://github.com/Rogerhu12/math-research-public/blob/9a251d49b73a583026a246a778ca8ed187c44f1b/topics/visible-flex-held-10pct/mechanics-Mech-q151-dc37bdca-20261202/RUN_LOG.md?plain=1#L194-L202) · [复现记录](https://github.com/Rogerhu12/math-research-public/blob/9a251d49b73a583026a246a778ca8ed187c44f1b/topics/visible-flex-held-10pct/mechanics-Mech-q151-dc37bdca-20261202/REPRODUCE.md?plain=1#L335-L343) |
| 307 | 0.6 mm固定自由去80°的8192源恢复；90° M17同厚井鞍。自由30°、3999→4035的局部六主量通过。 | [运行记录](https://github.com/Rogerhu12/math-research-public/blob/9a251d49b73a583026a246a778ca8ed187c44f1b/topics/visible-flex-held-10pct/mechanics-Mech-q151-dc37bdca-20261202/RUN_LOG.md?plain=1#L203-L218) · [复现记录](https://github.com/Rogerhu12/math-research-public/blob/9a251d49b73a583026a246a778ca8ed187c44f1b/topics/visible-flex-held-10pct/mechanics-Mech-q151-dc37bdca-20261202/REPRODUCE.md?plain=1#L344-L350) |
| 308 | 0.4 mm固定自由75°四套正权源在原点余力约0.00124237；0.8 mm去50°同场512与1024源检验。 | [运行记录](https://github.com/Rogerhu12/math-research-public/blob/9a251d49b73a583026a246a778ca8ed187c44f1b/topics/visible-flex-held-10pct/mechanics-Mech-q151-dc37bdca-20261202/RUN_LOG.md?plain=1#L219-L232) · [复现记录](https://github.com/Rogerhu12/math-research-public/blob/9a251d49b73a583026a246a778ca8ed187c44f1b/topics/visible-flex-held-10pct/mechanics-Mech-q151-dc37bdca-20261202/REPRODUCE.md?plain=1#L351-L357) |
| 309 | 在0.4 mm原75°的1824方向内，以实际正权8阶势能校正。 | [运行记录](https://github.com/Rogerhu12/math-research-public/blob/9a251d49b73a583026a246a778ca8ed187c44f1b/topics/visible-flex-held-10pct/mechanics-Mech-q151-dc37bdca-20261202/RUN_LOG.md?plain=1#L233-L237) · [复现记录](https://github.com/Rogerhu12/math-research-public/blob/9a251d49b73a583026a246a778ca8ed187c44f1b/topics/visible-flex-held-10pct/mechanics-Mech-q151-dc37bdca-20261202/REPRODUCE.md?plain=1#L358-L362) |
| 310 | 0.2 mm软指自由295°保存短步；0.8 mm固定自由50°原窗恢复、软指同步90°两簧校正。 | [运行记录](https://github.com/Rogerhu12/math-research-public/blob/9a251d49b73a583026a246a778ca8ed187c44f1b/topics/visible-flex-held-10pct/mechanics-Mech-q151-dc37bdca-20261202/RUN_LOG.md?plain=1#L238-L246) · [复现记录](https://github.com/Rogerhu12/math-research-public/blob/9a251d49b73a583026a246a778ca8ed187c44f1b/topics/visible-flex-held-10pct/mechanics-Mech-q151-dc37bdca-20261202/REPRODUCE.md?plain=1#L363-L371) |
| 311 | 0.8 mm固定同步返310°在3599方向续4096源；60°有限放弦折点的两源读回。 | [运行记录](https://github.com/Rogerhu12/math-research-public/blob/9a251d49b73a583026a246a778ca8ed187c44f1b/topics/visible-flex-held-10pct/mechanics-Mech-q151-dc37bdca-20261202/RUN_LOG.md?plain=1#L247-L255) · [复现记录](https://github.com/Rogerhu12/math-research-public/blob/9a251d49b73a583026a246a778ca8ed187c44f1b/topics/visible-flex-held-10pct/mechanics-Mech-q151-dc37bdca-20261202/REPRODUCE.md?plain=1#L372-L375) |
| 312 | 0.2 mm固定自由去90°从两个实候选选支，受理数595→596。手力、幅及两表面空间比较通过，膜能、中面空间比较未过。 | [运行记录](https://github.com/Rogerhu12/math-research-public/blob/9a251d49b73a583026a246a778ca8ed187c44f1b/topics/visible-flex-held-10pct/mechanics-Mech-q151-dc37bdca-20261202/RUN_LOG.md?plain=1#L256-L259) · [复现记录](https://github.com/Rogerhu12/math-research-public/blob/9a251d49b73a583026a246a778ca8ed187c44f1b/topics/visible-flex-held-10pct/mechanics-Mech-q151-dc37bdca-20261202/REPRODUCE.md?plain=1#L376-L379) |
| 313 | 读取0.4 mm软同步120°、0.8 mm固定自由75°、0.6 mm固定自由105°，并由实数重绘四角临界厚度。 | [运行记录](https://github.com/Rogerhu12/math-research-public/blob/9a251d49b73a583026a246a778ca8ed187c44f1b/topics/visible-flex-held-10pct/mechanics-Mech-q151-dc37bdca-20261202/RUN_LOG.md?plain=1#L260-L271) · [复现记录](https://github.com/Rogerhu12/math-research-public/blob/9a251d49b73a583026a246a778ca8ed187c44f1b/topics/visible-flex-held-10pct/mechanics-Mech-q151-dc37bdca-20261202/REPRODUCE.md?plain=1#L380-L391) |
| 314 | 596→599。0.4 mm去120°合矩绝值回落，0.8 mm去75°每指达到21.39265551 N。另接60°放弦同厚鞍与井净垒。 | [运行记录](https://github.com/Rogerhu12/math-research-public/blob/9a251d49b73a583026a246a778ca8ed187c44f1b/topics/visible-flex-held-10pct/mechanics-Mech-q151-dc37bdca-20261202/RUN_LOG.md?plain=1#L272-L277) · [复现记录](https://github.com/Rogerhu12/math-research-public/blob/9a251d49b73a583026a246a778ca8ed187c44f1b/topics/visible-flex-held-10pct/mechanics-Mech-q151-dc37bdca-20261202/REPRODUCE.md?plain=1#L392-L399) |
| 315 | 30° M13同厚井的实际受理与材料源原档读回；第94次双仓拉取及引用审计。 | [运行记录](https://github.com/Rogerhu12/math-research-public/blob/9a251d49b73a583026a246a778ca8ed187c44f1b/topics/visible-flex-held-10pct/mechanics-Mech-q151-dc37bdca-20261202/RUN_LOG.md?plain=1#L278-L285) · [复现记录](https://github.com/Rogerhu12/math-research-public/blob/9a251d49b73a583026a246a778ca8ed187c44f1b/topics/visible-flex-held-10pct/mechanics-Mech-q151-dc37bdca-20261202/REPRODUCE.md?plain=1#L400-L407) |

<a id="active-20261207-024421"></a>

## 在运行的源与窗口

2026-12-07 02:44:21 UTC时，以下14项仍在执行。每行链接到原运行中的单项作业，以及该项使用的稳定 `*_job.json`，其中保留脚本、全部参数和原前驱身份。第316批读回作业已完成。

| 批次 | 原控制或材料源 | 运行号 | 作业号 | 复现参数 |
|---:|---|---:|---:|---|
| 305 | 30°、K81/M13，h=.00365 mm同厚鞍端 | 47714984157 | [146289076964](https://github.com/Rogerhu12/math-research-public/actions/runs/47714984157/job/146289076964) | [单项作业](parameters/fold_a30_K81_M13_saddle_at_00365_from_the_actual_connected_source_4f20805d_job.json) |
| 305 | 0.8 mm软指自由去270°，五场既有积分游标 | 47714984157 | [146289076996](https://github.com/Rogerhu12/math-research-public/actions/runs/47714984157/job/146289076996) | [单项作业](parameters/H080_soft_free270_finish_the_measured_692_joint_tiles_4f20805d_job.json) |
| 306 | 0.4 mm固定同步返105°，650方向正权4/8阶材料源校正 | 47717105722 | [146295903277](https://github.com/Rogerhu12/math-research-public/actions/runs/47717105722/job/146295903277) | [单项作业](parameters/H040_fixed_sync_return105_positive_material_subdomains_at_the_measured_field_4f20805d_job.json) |
| 306 | 0.2 mm固定同步，从去270°加载至275° | 47717105722 | [146295903303](https://github.com/Rogerhu12/math-research-public/actions/runs/47717105722/job/146295903303) | [单项作业](parameters/contact_H020_fixed_sync_outgoing_275_from_actual_270_4f20805d_job.json) |
| 306 | 0.2 mm固定同步，从去270°局部卸载至265° | 47717105722 | [146295903308](https://github.com/Rogerhu12/math-research-public/actions/runs/47717105722/job/146295903308) | [单项作业](parameters/contact_H020_fixed_sync_local_unloading_265_from_actual_270_4f20805d_job.json) |
| 307 | 90°、K65/M17，h=.00218 mm同厚井、鞍 | 47717520831 | [146297246772](https://github.com/Rogerhu12/math-research-public/actions/runs/47717520831/job/146297246772) | [单项作业](parameters/fold_a90_M17_connected_roots_at_the_measured_M15_pair_thickness_4f20805d_job.json) |
| 307 | 0.6 mm固定自由去80°，4197方向的8192材料源 | 47717520831 | [146297246853](https://github.com/Rogerhu12/math-research-public/actions/runs/47717520831/job/146297246853) | [单项作业](parameters/contact_H060_fixed_free80_actual_8192_correction_and_remaining_material_tiles_4f20805d_job.json) |
| 309 | 0.4 mm固定自由去75°，1824方向正权源校正 | 47722804074 | [146314185342](https://github.com/Rogerhu12/math-research-public/actions/runs/47722804074/job/146314185342) | [单项作业](parameters/contact_H040_fixed_free75_from_complete_positive_source_forces_and_rectangle_integrals_4f20805d_job.json) |
| 310 | 0.8 mm软指同步去90°，原两弹簧及正权源校正 | 47724257271 | [146318786870](https://github.com/Rogerhu12/math-research-public/actions/runs/47724257271/job/146318786870) | [单项作业](parameters/contact_H080_soft_sync90_correct_two_springs_from_complete_positive_material_sources_4f20805d_job.json) |
| 310 | 0.8 mm固定自由去50°，1869方向及原四窗正权源 | 47724257271 | [146318786896](https://github.com/Rogerhu12/math-research-public/actions/runs/47724257271/job/146318786896) | [单项作业](parameters/contact_H080_fixed_free50_positive_sources_with_the_two_signed_K36_windows_4f20805d_job.json) |
| 310 | 0.2 mm软指自由去295°，4096材料源及短步 | 47724257271 | [146318786913](https://github.com/Rogerhu12/math-research-public/actions/runs/47724257271/job/146318786913) | [单项作业](parameters/contact_H020_soft_free295_actual_shorter_step_state_and_remaining_material_tiles_4f20805d_job.json) |
| 311 | 0.8 mm固定同步返310°，3599方向的4096材料源校正 | 47724795299 | [146320483097](https://github.com/Rogerhu12/math-research-public/actions/runs/47724795299/job/146320483097) | [单项作业](parameters/contact_H080_fixed_sync_return310_correct_the_actual_4096_material_residual_4f20805d_job.json) |
| 314 | 0.6 mm固定自由，从已受105°继续110°至120° | 47732832309 | [146345960472](https://github.com/Rogerhu12/math-research-public/actions/runs/47732832309/job/146345960472) | [单项作业](parameters/contact_H060_fixed_free_4131_from_actual_105_and_pending_110_to_120_4f20805d_job.json) |
| 314 | 0.8 mm固定自由，从已受75°继续原80°候选 | 47732832309 | [146345960532](https://github.com/Rogerhu12/math-research-public/actions/runs/47732832309/job/146345960532) | [单项作业](parameters/contact_H080_fixed_free_80_from_its_measured_75_and_current_80_field_4f20805d_job.json) |

### 第316批：已成档井端小表

只读315已完成的7188字节档，保留30°M13井端的实际受理、两源六主量或未完游标；净垒仍空。同作业独立核50份零新增发布票和10份无捕获运行记录的当前引用，不删除文件。[作业及固定源参数](parameters/receive_a30_K81_M13_measured_minimum_and_signed_material_fields_4f20805d_job.json)。

[original-run-log-228-285]: https://github.com/Rogerhu12/math-research-public/blob/ceac90f9891e16549cb745b9250d21748887bc1f/topics/visible-flex-held-10pct/mechanics-Mech-q151-dc37bdca-20261202/RUN_LOG.md

[original-reproduction-228-285]: https://github.com/Rogerhu12/math-research-public/blob/e2b23fd601e52d7608df49b88b52ce0d9798d80a/topics/visible-flex-held-10pct/mechanics-Mech-q151-dc37bdca-20261202/REPRODUCE.md

### 第317批：两个原档回读及30°实井对照

只读0.4 mm软指自由270°完成531块接续后的官方档，核当前2447场、五力向量、两弹簧和原三面比较；若原比较未成，只记录实际停止和游标。另一纯读恢复第95次双仓pull原记录。[270°作业](parameters/read_H040_soft_free_270_actual_field_after_the_531_tile_continuation_4f20805d_job.json) · [R95作业](parameters/read_original_round95_rules_pull_record_from_completed_archive_4f20805d_job.json)。30° M13井的[纯接收比较](results/source_receipts/a30_M13_measured_minimum_and_adjacent_M11_observables_4f20805d.json)已从两份原件逐字重放：六主量源比较全过，相邻空间4/6过，膜能、中面和另列刚度仍超门；鞍及净垒留空。

### 第318批：当前2447握持场的独立源与面网

317原档回读确认0.4 mm软指自由去270°的G5/4096驻定和完整2218块。每指2.20107558 N；两表面1.263057%／1.250064%，相邻空间17.749057%／17.484709%未过。318仅在该x、两实际指簧及原六行约束下新增G3/4096、G5/8192和48×1024；必要时才在同空间校正。已受G5/4096、48×512及旧2435源不重算。[单项作业](parameters/contact_H040_soft_free_out270_independent_material_rules_at_the_2447_field_4f20805d_job.json) · [实场数值与SHA](notes/held_and_free_shell_final_comparisons_4f20805d.md#04-mm软指自由270的2447场)。原表35个标题与515行原文已逐段哈希核对，固定提交索引继续保留全部历史数据。

第96次真实双仓pull分别完成于2026-12-07 03:09:05.309188／03:09:09.508736 UTC，根及课题README均未变。[原记录](results/runs/47601112973/extension-45-rules-refresh/output/rules.json)为1548字节，SHA `213b7383805debaea208ba83f6722d005e8cb66c7f089d1a64d3f6aed103f71e`，原作业146368096546的计算、归档、发布全部成功。

### 第319批：冻结模型导入顺序与原80°回读

318在原壳／接触模型身份检查处停止，未产生新场或积分块。[实际错误](results/runs/47740856602/extension-1-H040-soft-free270-2447-two-material-sources-and-angular-face-grid/output/failure_2447_independent_material_sources.json)及[运行清单](results/runs/47740856602/extension-1-H040-soft-free270-2447-two-material-sources-and-angular-face-grid/run.json)分别为2866／2228字节，SHA `2a35b8c6e494c0d73c2d2cc9c045eee34fcb71379f36eb91e6fdebee4916755e`／`e0c938f08c6f6330bb8a6770c3001088e6370a9d7d00d0b0ff3759d7dabbf3b0`。319将峰窗模块的首次导入移至原模型冻结、身份核验通过后的真实物理回调，保留全部原校验及数值过程；同一参数与job继续恢复305的完整2218块。修订入口SHA `4f471905b9056a945a850db1068d1871c5663e1326fa0f1648d3f908261cc98c`。

314的0.8 mm固定／自由80°原作业146345960532于03:19:33 UTC完成计算，03:19:35完成归档，发布失败。319只读取其真实官方档，80°是否受理、载荷是否回落均以档内原场为准；不从步骤成功标志推定驻定或峰位。

[80°原档纯读任务](parameters/read_H080_fixed_free_80_after_the_measured_75_and_the_saved_same_control_search_4f20805d_job.json)固定原501125字节ZIP及全SHA；本批不新增80°求解，75°是否已夹峰取70/75/80实值。两项任务的原输出和停止范围分开保存。

### 第320批：第97次原pull记录与历史来源索引

R97原作业146379182217（47601112973、attempt46）计算及归档成功，发布失败。该批只从其官方3202字节档16027206167复制原`rules.json`，ZIP SHA `2eb9a74890861f5cfb8e0a78b8584b9e57e8e39ce307ca5ac3e64bf6ff55fbe4`；两库实际完成时间和规则差异取该原件。[固定回读任务](parameters/read_original_round97_rules_pull_record_from_completed_archive_4f20805d_job.json)。第11节历史来源文档的原99326字节以固定提交保存；50个标题与1–593行的连续分段已逐字哈希复核，当前精度仍由GAPS与后续实测表给出。

### 第321批：保留原材料模型的数值类型

319的80°纯读停于材料梯度身份校验，[错误原件](results/runs/47743812913/extension-1-read-H080-fixed-free-80-and-its-75-degree-predecessor/output/failure_H080_fixed_free_80_read.json)为79字节，SHA `65908b8df80d00668817dd02227d76d66d43a636b0a1fceac13fb8838939b9c5`。原指针的指垫数以256.0、1.0存储，登记副本为256、1；数值相等而重编码的JSON哈希不同。321从两个官方档各自的原指针模型计算身份，仍核每一实际场和梯度，并绑定已受[313原件](results/runs/47730851445/extension-1-read-H060-H080-fixed-free-and-H040-soft-synchronous-actual-windows/output/H080_fixed_free/actual_held_window.json)的材料owner `1dc7950abe962b35f1a9372f0fa89c58e0970e03bc3f2dcc97b16a75e39286a4`。该原件12120字节，SHA `c4b40df532e6a0f82e16d1fd45ebd318af5918de0854bfcbcba096056a56d7e9`。不新增80°求解。

### 第322批：0.8 mm软指自由270°原场及实际停点

305原作业146289076996的计算于03:48:45 UTC停止，03:48:47归档成功、03:48:50发布失败。本批只读618522字节官方档16027996025，SHA `ee8de1b73dad168d7e213ac5c80d4e2a1f86d704283e1697f2b66d7a78f20ca0`。入场的五候选3744/4436块单列；末场、每组实际完成块、原停止类型及驻定门均从本次档读取，不把入场游标写成实际终点。[固定回读作业](parameters/read_H080_soft_free_270_actual_material_progress_after_the_five_field_3744_tile_checkpoint_4f20805d_job.json)不新增积分或平衡求解。

第97次实际双仓pull分别在2026-12-07 03:38:22.401184／03:38:27.795211 UTC完成，根及课题README均未变。[1548字节原记录](results/runs/47744231556/extension-1-read-original-round97-two-repository-pull-record/output/rules.json) SHA `3d3b489de39f9268edf7f05c471323aa38eeccc9cd777b5199ee6df7b42f4980`；纯读作业146382284829仅复制原件。

### 0.8 mm固定自由80°受理及600控制

321纯读作业146384499978成功恢复原80°驻点，17控制由原父链逐节点核实，两指力21.3547755138／21.3547755026 N，均低于75°。70／75／80°三点的力峰在75°；不新增85°。80°上／合矩+.30483248995 N·m，余力1.17691569×10⁻⁷，原60°矩峰不变。[原6281字节实测](results/runs/47744920930/extension-1-read-H080-fixed-free-80-and-its-75-degree-predecessor/output/actual_H080_fixed_free_80_after_75.json) SHA `fe5545c353e0ecf536841dc526a44eabd4b8c9493bb6d4b8a0654fc7ad4f531e`。599底表加这一实点为600；只修正本案覆盖及下极零矩同值次数，其余已受数值不重算。

### 第323批：0.2 mm固定同步270°两侧的原实场

306的275°继续加载与265°局部卸载分别于03:53:19／03:54:33 UTC完成计算，均归档成功、原发布失败。本批读取官方档16027387835（5697931字节，SHA `29cf9d10cfa1f6f7570fae2a488449875bddd46c6b1cd36202223ca84a064f38`）及16028206236（5697853字节，SHA `d9210d32e06ba0481a5b02586ea8d04437709d3408385ae2779e758a1bcf187b`），共同亲本为原270°实际细垫场。[双邻角纯读作业](parameters/read_H020_fixed_sync_275_and_local_unloading_265_from_the_same_measured_270_field_4f20805d_job.json)逐端核五力向量、各独立源余力、两指活动集和面峰。新主圈控制计数为零；从270°局部卸到265°不记作完整360°返程。

### 第324批：0.8 mm软指270°新场自己的剩余积分

322从原305档确认真实Timeout及一次场更新。旧c1fc…组完整4436块，新90f660…场余力.000307056823仍高于2×10⁻⁵；新组2752/4436，剩1684。324恢复原17件科学文件、真实新位移与两指行程、G5 raw梯度、两组五候选及六项累计数组，从当前2752游标接续。原3027壳坐标、3021壳方向与2簧、各驻定和独立源门不变，已满旧组不重算；不生成邻角。[原停点](results/runs/47745916090/extension-1-read-H080-soft-free270-actual-material-progress-after-the-five-field-trial/output/actual_H080_soft_free_270_after_the_five_fields_at_tile_3744.json) · [续算作业](parameters/contact_H080_soft_free270_from_the_changed_field_and_2752_complete_material_tiles_4f20805d_job.json)。

第11节历史逐量记录以固定原文提交`27398df2202ee722f802f2ffcf6bbb94e663281d`保存：97924字节、SHA `35bee35be333330835883e467e3b18e82e513e3b17ac3170b6758a94bcd037ee`。[25节索引](notes/section11_measured_comparisons_4f20805d.md)的标题、1–494行连续范围及每段含换行SHA已逐字核验；当前结论仍以报告及后续实际逐量表为准。

第98次实际双仓pull于2026-12-07 04:11:18.880045／04:11:26.027161 UTC完成，根及课题README均未变。[原1548字节记录](results/runs/47601112973/extension-47-rules-refresh/output/rules.json) SHA `f04f033bc1f8aa507e177862b166a0e61723ec57bf971b3c6fdd2806f6dbe026`。截至227批的两份历史日志和复现说明以原提交`d16e0a3e97b0cae0e7da33890d7ef7452227db31`完整保存；两索引的119／91个标题、666／947行和各段SHA已逐字重拼核验。

### 第325批：正权105°实停点与同厚M17井鞍

H4固定同步返105°原作业146295903277计算失败、归档成功；纯读官方488383字节档16028394031，SHA `0c3a4f1755c9aeacb842f5c56b9c3a5711acf76a5e763f2e496d30390cfd37d0`，分开最后已存场、Armijo试场和各自游标，原停止原因以实际成员为准。[105°回读作业](parameters/read_H040_fixed_sync_return105_actual_positive_source_correction_and_material_cursors_4f20805d_job.json)。

90°M17原作业146297246772于04:08:56完成计算，04:11:34完成归档、04:12:12发布失败。纯读官方5492198180字节档16028841574，全SHA `389b172938918e513f8d6cd34a899da14663f9eba403bcc8c58612f2fb183729`；沿真实source `3dc1f12235c0ad425eefe6f3b6f9c92d0f75112d`，同h=.00218 mm的两角色各按G3/G5取鞍减井，并与原M15同源对比。双根未受理则净垒留空，未从步骤成功标志推断数值。[M17回读作业](parameters/read_a90_M17_same_thickness_connected_roots_and_measured_signed_barrier_4f20805d_job.json)。两项均不新增平衡或材料积分。

### 第326批：原试步与M17鞍点的实际续算

325原读回确认H4固定同步返105°因Timeout停止，accepted_updates为空；原657坐标／650方向的G5正权8阶余力.05585044458未过2×10⁻⁵。8个试场已完成2218背景块及30个正权区间，第9个a898ee…只完成1722/2218。续算校验63个原成员和所有试场与原方向的逐x签名，只接剩496背景块及该场正权积分；之后用已测势能与方向导数缩短试步，原Armijo、姿态、驻定、独立源与面网门均保持。[原停点](results/runs/47748669915/extension-1-read-H040-fixed-sync-return105-650-positive-source-correction-and-cursors/output/actual_H040_return105_positive_source_correction_and_material_cursors.json) · [续算作业](parameters/contact_H040_fixed_sync_return105_from_measured_positive_material_trials_and_the_1722_tile_cursor_4f20805d_job.json)。

M17在h=.00218 mm的井已受理：C=7.89642429946 mm，G5能量7.70729828552×10⁻⁹ J；同场G3/G5六量通过，M15→M17中面应变差3.83191012%仍未过。鞍首点C=6.78962107630 mm仅完成G3的155/328块，尚无双根净垒。326流式校验原5.492GB档及七状态／七索引，复用井、共同负母场和完整块，续鞍剩173块及其后G5；不从原步骤success推定配对已成。[原读回](results/runs/47748669915/extension-1-read-a90-M17-measured-connected-roots-and-signed-barrier-at-h00218/output/a90_actual_M17_connected_pair_and_same_thickness_M15_comparison.json) · [续算作业](parameters/fold_a90_M17_saddle_after_155_original_G3_blocks_with_the_measured_well_4f20805d_job.json)。

H6固定自由80°原307作业146297246853计算失败、归档成功、发布失败。只读取官方5864203字节档16029060628，SHA `641240de0c89424eaca4f8bab7082d8e2ab1008ad6925b096c69ccc45ad13baf`，最后受理场与各试场4436块游标分列，原入场余力2.001394×10⁻⁵不冒充新终态。[纯读作业](parameters/read_H060_fixed_free80_saved_8192_field_and_material_trials_after_its_4197_correction_4f20805d_job.json)。

第99次实际双仓pull完成于2026-12-07 04:38:57.716383／04:39:04.050342 UTC，根及课题README均未变。[原1548字节记录](results/runs/47601112973/extension-48-rules-refresh/output/rules.json) SHA `ff66bf41c34b197c24aee7c197b0d3f1ee087e0d117cef516eb2a5c0107ea166`。五份历史索引的320个分段，已从共用原文链接、行号和SHA逐字反向还原旧索引；完整原科学文档仍在原固定提交。

### 0.2 mm固定同步270°及同母场两邻点

323的60962字节实场与原37904字节罚参数对照已逐字段重放为[三点小表](results/source_receipts/H020_fixed_sync_measured_270_and_its_loading_and_unloading_neighbors_4f20805d.json)，新主圈控制数为零。270°／275°加载／265°局卸每指约.336253／.349174／.349174 N，合矩近零／−.002435961／+.002435963 N·m；材料源与面网通过。原罚128→256的手力／面峰通过，接触面积／罚能／穿透未过；近零矩仅报告绝对差。粗圈同角与细局部场仍有显著混合差，局卸265°不当作从360°完整返回。[报告中的三点范围](notes/held_and_free_shell_final_comparisons_4f20805d.md)。

### 第327批：H6实测半步与H4原停因

326纯读确认H6固定自由80°仍为原第0场，G5/8192余力2.00139352389×10⁻⁵。全步4436块已完整，实际总势增加.07375160457 N·mm，原下降斜率仅−6.58914781×10⁻¹¹ N·mm；半步完成2373/4436、剩2063，未受理新场。327复用完整块、原方向与当前游标，用实际同源势差判断Armijo，并在同4197方向内按实测梯度／割线改善搜索方向；浮点等能不记为已验下降。独立源和面网仍按新受理场各自读取。[14002字节原读回](results/runs/47751453902/extension-1-read-H060-fixed-free80-current-8192-field-and-remaining-material-tiles/output/actual_H060_fixed_free80_4197_field_and_8192_trial_cursors.json)，SHA `60f09a3e6bb282c62248faaf80f7a29a0f68c30a17f3b0fbcb2dbe5209d175fe`。

H4返105°续算326于05:01:33 UTC失败，05:01:35归档成功，发布失败；327只从官方档16030766729（489756字节，SHA `dd26a1b55743f11bea9b1b9245d700de16be5ee7eae171f08c014a49a1b13475`）读原停止记录、63件的实际变化和各场游标，不据运行时长猜原因。

R100实际双pull于2026-12-07 05:08:07.119405／05:08:09.937393 UTC完成，根及课题README未变。[原记录](results/runs/47601112973/extension-49-rules-refresh/output/rules.json) SHA `8a054eb7a5aa71c9595626836514ffb15512edac1d100acd46d851c8c741ecf8`。HANDOFF与GAPS按用户六项工程问题更新；已受结果复用，未过的辅助量按原量单列。


### Mech-q151-4f20805d：延续328，真实停止后的同空间校正与五档读取

327纯读已确认0.4 mm固定／同步返105°在旧试步签名匹配处停止，63个材料成员逐字未变；原试步仍1722/2218块，最后正权8阶余力.05585044458。两轮工作流逐字相同，不能把底层差异归因于CPU。新入口仅在旧九场逐签重现时接其游标；否则从已存650方向当前场及完整实测梯度建立有新坐标、方向和缓存身份的校正。积分前保存每个试步坐标；实际N·mm势差判Armijo，驻定和相邻门沿用原值。原停止、试步及受理场分别保留。[原读数](results/runs/47754978080/extension-1-read-H040-sync-return105-actual-stop-and-material-cursors-after-tile-1722/output/actual_return105_650_stop_and_changed_material_trials_after_1722.json)

同批一个纯读作业收五个已结束原档：H040固定／自由75°（47722804074）、H080固定／自由50°、软同步90°及H020软自由295°（47724257271）、H080固定／同步返310°（47724795299）。各案分别接原停止、已接受场、完整或未完材料游标、同场独立源及面网，既不按作业时长推断进展，也不增加新路径控制。两件源码、两件参数和各自job原件均已复核；来源与ZIP签名见本批参数。

R101实际双仓main拉取于公开05:37:30.312960、私有05:37:32.951053 UTC完成；三处README对象与R100相同。原运行47601112973/50、job146423319458，首发表82d64260e2c01f5f6043932df7b051c29a7a8f51。[1548字节原规则记录](results/runs/47601112973/extension-50-rules-refresh/output/rules.json)，SHA `1d6ae7dd8ec30a1888b81a3c696e243e6270a0af2a859a80c06291837518344e`；没有复制私库内容。

为留出新数值空间，主线0c0fa2cd9074c7e46b37aaa996397c365e86189c与dfcc6d4918f127453a680ed37b63fdc7c733e1d9将13份已完成历史Markdown改为同名固定源索引，共释放188457字节。原标题、连续原文行号、整件和分段SHA均保留，逐段可重构原文。科学JSON/CSV、运行中的脚本、当前三份主报告及24图未在这次整理中改动。


### 第329批：五个实际受理场与未完材料试步

328纯读五档均成功，实际小件已发布于`18ada0fbac1493920df825b5faf5d925d5387c53`。H4固定自由75°实际受理1步，正权8阶余力.01366399653；H8软同步90°受理3步，余力.00170066115；H8固定自由50°未受理新步，余力.00178376901。三案未完试场分别停在背景777/2218、正权矩形76/95、背景2060/2218。H2软自由295°受理1个短步后余力2.07029906×10⁻⁵，三组双试步完整、第四组128/2218；H8固定同步返310°仍为原场，余力2.79012760×10⁻⁴，原方向已存、第二试步1815/2218。所有余力仍高于2×10⁻⁵，受理步数不记作新增路径控制，600控制表不变。[逐案实测膜、弯、总势和手力](notes/held_and_free_shell_final_comparisons_4f20805d.md#五个局部材料校正的实际停点)

329在各自原允许空间续算。三正权案只在旧试场坐标与方向逐项重现时接原游标，否则从当前受理场及完整实测梯度建独立新方向。295°先利用三组完整势能和方向导数测有效步长；原方向不能精确复现时在同1931维建立新方向。返310°复用已存3599维方向，先完成第二试场余403块。每个新方向与试步坐标先保存，实际同源N·mm势差判Armijo；原单边接触、两簧、几何和驻定／相邻门未改。

- [0.4 mm固定自由75°](parameters/contact_H040_free75_continue_its_measured_positive_material_trial_4f20805d_job.json)：参数1092字节，SHA `5b98c415fa503d9aa32755323180b559dc41e738255713a4836a67fada494bda`。
- [0.8 mm软指同步90°](parameters/contact_H080_soft90_continue_its_measured_positive_material_trial_4f20805d_job.json)：参数1092字节，SHA `171b3f0122d2af8e5956bb0ad60c9bf45385be0ac18df2bdc28a700d82bfb53c`。
- [0.8 mm固定自由50°](parameters/contact_H080_free50_continue_its_measured_positive_material_trial_4f20805d_job.json)：参数1092字节，SHA `bad33e7d0761658da60d448db788672998f15975d1ee11f78240b4d587b82382`。
- [0.2 mm软指自由295°](parameters/contact_H020_soft_free295_from_the_accepted_short_step_and_measured_trial_groups_4f20805d_job.json)：参数648字节，SHA `ab4c16ad2590148d528a7f0083f862186d7443ab2f46e2fc5fb7397d17eefd46`。
- [0.8 mm固定同步返310°](parameters/contact_H080_fixed_sync_return310_from_the_saved_3599_direction_and_1815_tiles_4f20805d_job.json)：参数648字节，SHA `0a50cf4713989b141e941e158bcdf2e9687a93c5d168d6394eae0f0cd6502957`。

30°M13同厚鞍点原作业146289076964于05:50:30 UTC计算成功、05:52:35归档成功，05:53:08发布失败；其数值另从原官方档读取，本批未由步骤成功标志推定净垒。


### 第330批：30°同厚M13鞍点与有符号能垒的原档接收

原#305运行47714984157、job146289076964完成计算及归档，提交小件失败。本批只流式读取官方档16033207174（3921982786字节，SHA `79e6bba862597b1d53e6891d08823c3140c9e1b2e30fc60bb56edc832b2424c1`），保留原K81/M13、h=.00365 mm、共同负中场和固定截面条件。鞍G3/G5各自通过原受理条件后，分别与316已受井作有符号“鞍减井”，并与同厚M11比较净垒、膜差和弯差；若未受鞍，输出实际停点、进度和空净垒，不从运行成功推定答案。井和已完成材料源不重算。[纯读作业](parameters/read_a30_K81_M13_saddle_and_same_thickness_signed_pair_after_the_independent_continuation_4f20805d_job.json)


### 第331批：启动失败后的原双仓拉取

R102于06:04 UTC请求重跑原已完成规则job，原运行47601112973随后为startup_failure且仍标attempt50，未生成本轮双pull记录。331在独立新运行执行同一原`rules-refresh`任务；入口和命令与原239批逐字相同。此次只拉取两库main、核README对象与差异，实际完成时间和状态以新`rules.json`为准。R101上一实际双pull仍为05:37:30.312960／05:37:32.951053 UTC。科学作业329、330按各自固定提交继续。


### 第332批：30°原第三鞍截面的实际续算

330确认原#305因时间预算停止。已受两个固定截面C=5.64311996805／5.41868441290 mm的力区间负／正；第三点C=5.62948837703 mm的G3仅39/328块。332校验原3.922GB档和六个完整来源，恢复第三点的原状态、原父、39块索引及成员，接剩289块、该点G5及后续必要求根。原6600坐标／6592允许方向、h=.00365 mm和已受井保持原值。[续算作业](parameters/fold_a30_K81_M13_saddle_from_39_G3_blocks_on_the_third_measured_section_4f20805d_job.json) · [实际进度](results/runs/47761349616/extension-1-read-a30-M13-saddle-and-same-wall-signed-barrier-against-the-accepted-well/output/a30_K81_M13_same_thickness_saddle_and_signed_pair_at_00365.json)。M15的后续必要精度比较依据见[双源条件下界](results/source_receipts/a30_M13_connected_arc_energy_bound_from_the_measured_fixed_sections_4f20805d.json)，未据此填入正式M13净垒。

R102实际公开／私有main拉取于06:15:20.022561／06:15:25.394616 UTC完成，三README对象未变。根已整读[原1548字节记录](results/runs/47761635857/extension-1-rules-refresh/output/rules.json)，SHA `62c8da7739a334352a1c49588f665bb042effbaea041495a4c0e2d8fa8c4939e`；原运行47761635857／1、job146437299920。18份已完成历史复现日志以固定57abb729原文和连续分段SHA保存，主线09605cf8c37a4a66eeae2b3aec0c00b2a994a6c0释放138499字节；全部127标题／1430原行经逐字重构核验。


### 第333批：0.6 mm负矩窗口的原数与30°必要的相邻空间

原314的H6固定自由窗口于06:18:37 UTC计算步骤结束、06:18:42完成归档、06:18:51发布失败。纯读官方档16034482238（136468208字节，SHA `f22b2c9186c897de105754e38a3f72040b11ddca06a8cc02c6c13bb748388e4a`），核原105°末场和110°保存候选、全部父链／G5源／驻定及姿态后，分别接实际受理的110／115／120°。只有读回确认后才改600控制表；本批不新增手持求解。[原窗读者](parameters/read_H060_fixed_free_4131_measured_controls_toward_120_after_its_105_degree_field_4f20805d_job.json)。

30°同h=.00365 mm的双源截面差已超M11净垒2%容许上限约3.49472 pJ，见332条件表。333在原K81/M13位移空间上只增加m14、m15的972个笛卡尔分量，6600／6592增至7572／7564。沿30°本身h_ref=.05 mm天然框与39个原端部坐标，保持六刚体+C/S条件；只在旧坐标逐项嵌入且阶次／物理h相同处复用完整原材料块，位移改变后的场计算自身新材料源。此批只求一次新的共同负反力截面，G3/G5受理即保存本场、两源、自然矩阵和已计算幅值导数后返回；后续井、鞍从同一实档分开续，不重复建共母。[共母作业](parameters/fold_a30_K81_M15_common_negative_section_from_the_measured_M13_material_field_4f20805d_job.json)。M13原第三鞍截面仍在332独立接续。


333回读确认原314已受25个连续控制，新增110／115／120°三点。三源余力均过，原60°正峰与120°反矩绝值仅差.0000913%；负矩端点尚无下降侧，只接125°。全库存增至603，既有指力及绝矩峰数不变。[实际17235字节原表](results/runs/47765862921/extension-1-read-H060-fixed-free-4131-measured-controls-from-105-toward-120/output/actual_H060_fixed_free_controls_after_105_toward_120.json)，SHA `f7635bb79acc156bb4af93c801373fb8309c18c1982a3513db029bd71f05b315`；333纯读运行47765862921／1、job146450827978，源08db5b6bd8442938f697085074155318714608de。

R103实际公开／私有main拉取于06:49:30.207405／06:49:33.334043 UTC完成，距R102分别2050.184844／2047.939427秒，三README对象未变。[原1548字节记录](results/runs/47761635857/extension-2-rules-refresh/output/rules.json)，SHA `45b55fad03989e647e55ee732f78637bec7e0f75fa94137699850caa85da7b08`；运行47761635857／2、job146451582677。

### 第334批：603控制库存及0.6 mm反矩峰的单点下降侧

603接收器以599全表、600增量、原105°、新110–120°和333清单五份固定原件重放，原16案五峰均不变，只将0.6 mm固定／自由增22→25点；下极零矩的并列数随之增3。根与独立复核逐字得到同一10484字节输出，SHA `4016c839334f7775711b0e702191b4ec297a6853ccee69c40634ee1ccedf84f4`。[正式载荷表](results/source_receipts/sixteen_grip_load_bounds_with_actual_603_controls_4f20805d.json)。

125°作业从实际120°原母场继续，仅取下一控制。原档完整结束而无Timeout文件，入口以原25节点、末场x／d／G5梯度和实际指针签名识别完整结束状态；不更动原模型和求解准则。恢复后、任何新积分前先摘三原source/face完整小JSON的逐量差及失败项，保留其字节与SHA。原大数组仍只在官方档，未提交。[单点作业](parameters/contact_H060_fixed_free_125_from_the_measured_4131_state_at_120_4f20805d_job.json)。
