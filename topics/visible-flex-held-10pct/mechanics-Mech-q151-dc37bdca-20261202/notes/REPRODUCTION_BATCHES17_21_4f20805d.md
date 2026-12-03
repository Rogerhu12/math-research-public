# 第17–21计算批原复现说明

会话：Mech-q151-4f20805d-20261202。下列原文来自提交 462ae320b31f586434b7eb2502b06b52df126178 的 REPRODUCE.md 第11.29–11.33节，原段UTF-8 SHA-256为 7122a2de16b03cb7faf5aee7ebfd3ea172b6552e5b2d814ef488bb482a87a2aa。仅转存本会话旧步骤，实际命令、失败和出处不变。

### 11.29 第十七计算批：固定同步端真实续算和D150首次接收（4f20805d）

活动请求与 `parameters/extension_jobs_4f20805d_seventeenth.json` 相同，只有两项。h020固定指距同步端的原任务在300分钟预算结束时保留85态，官方run46926975423/artifact15689905866，ZIP `f59fe03fe5543845ab0eb6cc3a42800d3444cd367ced7d21f76dc8d2e6cfb2c0`。先核完整ZIP及全部实际数组，保留index0–84，index85从回程295°继续60态，之后依原模型选择释放和独立读场。原两个h020父参数逐字段不变；本批不重发其续算。原85态全部本级驻定，4谱未决，独立读场尚无；[小前缀回执](results/contact_h020_fixed_sync_timeout_text_4f20805d.json) 不冒充二进制检验。

D150的接收入口核官方run清单的Git对象、完整ZIP `65379f6dabb44337fb9cd93aba85b99a36dec10db7b7039d329ccd84986c4be6`、333成员、324状态及972原数组和父链，再用原后处理脚本生成三件小结果及实际输出哈希。当前74相位小表仅来自四件小于100KB文本，尚未读取大源件。它与新正式结果核对后，只画D150分项E(C)与六工况C(α)，不重画五个H150单图；同作业内对h080已返回ZIP作首次独立数组核验，重建旧三表只验哈希而不发布替代旧结果。该接收总计零次新积分、零次平衡。各子阶段独立实记成功或失败。

```bash
python scripts/contact_resume_h020_4f20805d.py --case contact-h020-fixed-sync-L2 --cache "$Q151_CACHE" --grid-dir "$Q151_GRID" --out "$Q151_OUT/contact-h020-fixed-sync"
python scripts/free_paths_D150_first_reception_4f20805d.py --out "$Q151_OUT/D150-first-reception" --also-audit-h080
```

另外接收三个已发生结果，不触发重算：run47036070638中sync-binary和compact两个子阶段各自通过；run47016983500局部2.5/1.25°的24态在原规则驻定但独立场0/24、局部功差25.4064%；同run的30°自由幅源平衡在G3/G5全569切向驻定。最后两端同规则能差由 `amplitude_aligned_zero_well30_4f20805d.cjs` 读取已验四份小源字节相减。代码、父场、子回执、两规则和未过的物理门均由本批小回执链接。已通过的软件检查不再运行。[软件接收](results/contact_sync_binary_compact_receipts_4f20805d.json) · [角步摘要](results/contact_local_angle_return_4f20805d.json) · [30°源积分](results/free_shell_H060_K17_well30_aligned_observed_4f20805d.json)

### 11.30 第十八计算批：实际握持父场的源积分与源折点空间核对（4f20805d）

活动请求与 `parameters/extension_jobs_4f20805d_eighteenth.json` 相同，共五个独立作业。前两项优先处理第0条；它们各从run47016983500中1.25°实际序列的30°增角/减角第4态出发，整ZIP15688949018及原NPZ成员签名先核。原627系数、621允许方向、上极片平均位姿A/W、腰积分分界3L/16、指垫半径10mm、48×1536接触与kp128全部冻结，仅壳积分改为855肩跨度的G3/帽16与G5/帽32，各256角点。输入场未过原2e−5才重新平衡；实际接触解析切线经原全梯度及双侧步半核验才用于Newton，未决时用原全梯度L-BFGS。每个接受步、各级端点及真实失败可恢复。

两条最终同场只补缺的G3余力，G5若已有同x结果直接引用；这一检查零次平衡，不重复谱。两个源规则的同场全余力、分能、节点峰和细分母差均写小summary。最后读全621维切线及最弱模态实际梯度交叉检查；角向512、丰富位移空间和连续极值仍是独立轴。原24/48均匀热点报告另列，不把其失败偷换成源积分失败。双超对偶小局部式检查已经实算，不能代替上述真实场校准。[物理控制与入口](notes/CONTACT_F15_30DEG_FINE_4f20805d.md)

```bash
python scripts/contact_F15_30deg_fine_4f20805d.py --cache "$Q151_CACHE" --grid-dir "$Q151_GRID" --out "$Q151_OUT/held30-increasing" --direction increasing --rules g3t256,g5t256 --kernel-cache-mib 6500 --tile-rings 4 --source-final-check radial --spectrum
python scripts/contact_F15_30deg_fine_4f20805d.py --cache "$Q151_CACHE" --grid-dir "$Q151_GRID" --out "$Q151_OUT/held30-decreasing" --direction decreasing --rules g3t256,g5t256 --kernel-cache-mib 6500 --tile-rings 4 --source-final-check radial --spectrum
```

后三项共用 `amplitude_returned_continuations_4f20805d.py`，每项使用独立run工件身份，不重求已通过场：

| --task | 实际父及操作 |
|---|---|
| fold-G5 | run47036070638/artifact15690587643 的真K25/G3折点，h=.01874972286169935、NPZ abcd6114…；保持原64×128环和h_seed=.024，仅续G5源积分。 |
| full90-K33 | run47024586442/artifact15690975048 的K25真满幅源解，x796ae8a8…；严格嵌入K33、原48×128材料环/M5不变，再求必要平衡和G5读回。 |
| full90-tangents | 同一工件K21与K25真场，各G3/G5完整切线；四子阶段独立输出、每项52分钟并有真实部分矩阵恢复，无平衡求解。 |

```bash
python scripts/amplitude_returned_continuations_4f20805d.py --cache "$Q151_CACHE" --grid-dir "$Q151_GRID" --out "$Q151_OUT/fold-G5" --task fold-G5
python scripts/amplitude_returned_continuations_4f20805d.py --cache "$Q151_CACHE" --grid-dir "$Q151_GRID" --out "$Q151_OUT/full90-K33" --task full90-K33
python scripts/amplitude_returned_continuations_4f20805d.py --cache "$Q151_CACHE" --grid-dir "$Q151_GRID" --out "$Q151_OUT/full90-tangents" --task full90-tangents
```

恢复入口只接受真实上一作业 `--resume RUN/ATTEMPT/CASE/ARTIFACT/SHA`；完整子阶段按签名跳过，不把同名未核输出算完成。G3折点当前截面余力3.32e−15、幅反力2.17e−10N、曲率3.50e−10N/mm仍只是一空间/一规则；满幅K21→25膜能差17.94%，空间门尚未过。所有本批新求解与谱在本次准备时未运行。

此外，本批原字节接收已完成的D150三小表、参数、D150与h080两份数组审计，以及F90已完成G3/G5固定路径小回执。前者各核324 NPZ/972原数组，后者完整436/742块；两者均零次新平衡。四张新PNG继续引用实际run路径，不通过API下载或重新画图。SOURCE_MANIFEST已由真实publisher合入16–22回执，9旧键相同、4新键无冲突；本批新增来源另由发布时插入。[正式接收与输出SHA](results/D150_H080_archive_returned_4f20805d.json) · [F90读场与其余缺口](results/F90_source_span_returned_4f20805d.json)

### 11.31 第十九计算批：真实释放断点与F90必要读场（4f20805d）

活动请求与 `parameters/extension_jobs_4f20805d_nineteenth.json` 同字节，只有两项；第十八批正在执行的五项保持原身份。

h020弹性指距同步端run46926975423/job143624525628在06:14:57 UTC返回145加载态和1释放态，工件15692072087、ZIP `381cd150e27ad945c051f11f5671f95c6ade744d69515693a7da60b12836aabc`。第四父适配先在runner内核完整ZIP、原145加载与已存1释放的全部六组数组、元数据和生产顺序。只从原能峰、幅谷及45/90/360°选择行构造原释放集合，已有释放跳过；不猜剩余条数，不访问不存在的第145加载角。已存释放只在原坐标重读能量和余力，不重求。前三个父参数逐字段未变。

```bash
python scripts/contact_resume_h020_4f20805d.py --case contact-h020-compliant-sync-L2 --cache "$Q151_CACHE" --grid-dir "$Q151_GRID" --out "$Q151_OUT/h020-compliant-sync-release"
```

原全部释放及独立场完成后，同一job调用 `contact_complete_small_4f20805d.py`，从本地大cycle/NPZ/读场形成小JSON/CSV，逐态x、双指位移、镜像记录与独立场哈希对应。它给整圈峰值、分能、六应变、手指力/面积/行程、上下力矩、去返功、同角差、逐释放结果及原/严格门；每输出实际检查小于100KB。独立再用时仅运行 `python scripts/contact_complete_small_4f20805d.py --out 已完成目录`，零次新积分和平衡。本次准备只读原3472/1965B小签收，未通过API读取或切片大cycle/trace/NPZ。

F90唯一新读场先执行制造解、Gram和恢复自测，再核原位移ZIP和已成G5积分ZIP。128角仅新增首连接尾部31/32、63/64、127/128、255/256、511/512五点，并以两端和界核身份；256角读首连接22点及零幅端。其余24连接不重积分。协变Gram按相同源一阶导分别用float64/longdouble读实际误差；原等距恒等式的膜能0、原浮点膜/弯与新浮点结果分列，保留原2%和严格参考上界门。每8块JSON摘要及NPZ可跨runner恢复，两者均符合既有工件上传列表。

```bash
python scripts/F90_source_targeted_4f20805d.py --cache "$Q151_CACHE" --grid-dir "$Q151_GRID" --out "$Q151_OUT/F90-targeted" --minutes 90
```

只在两级实际齐备后生成 `F90_targeted_comparison_4f20805d.json`；中断保留真实前缀，不填结果。该脚本不求平衡，不把固定场路径当成全空间最小能曲线。[实际父、误差与恢复](notes/F90_SOURCE_TARGETED_4f20805d.md)

### 11.32 第二十计算批：真实源父场、K41和首次K25归档接收（4f20805d）

本批参数为 [不可变快照](parameters/extension_jobs_4f20805d_batch20.json)。五个入口都只使用各参数文件签名的真实父；没有重算已接受规定族、手持源径向两点或F90固定路径。相应JSON/CSV的运行、脚本、参数和工件散列汇入本批小回执。

```bash
python scripts/contact_F15_source_angular_4f20805d.py --cache "$GEOMETRY" --grid-dir "$GRID" --out "$OUT_HAND" --kernel-cache-mib 6500 --tile-rings 4
python scripts/amplitude_zero_well_tangent_4f20805d.py --cache "$GEOMETRY" --grid-dir "$GRID" --out "$OUT_TANGENT" --minutes 250
python scripts/free_paths_H150_K25_dual_reception_4f20805d.py --out "$OUT_K25"
python scripts/fold_source_portable_G5_4f20805d.py --cache "$GEOMETRY" --grid-dir "$GRID" --out "$OUT_FOLD" --minutes 245
python scripts/amplitude_full90_K41_4f20805d.py --cache "$GEOMETRY" --grid-dir "$GRID" --out "$OUT_K41"
```

手持入口逐个核两G5×256实际NPZ，保持原上极片6行控制、W、kp128和接触48×1536；新增G5×512驻点检查和48×512区域峰。场未改变时复用原256峰，只有驻点失效才修正并补同场256读数；不重算原621谱。零幅/30°谷入口仅取其已纠正场的G3/G5完整H、两谐波反力和Schur/射线分类，不新求平衡；零幅若一阶非驻定则不称自由鞍点。

K25首次接收核H150/.1、.6的两个正式ZIP，各405成员、396状态、1188数组与父链；每例原250固定幅与146方位态只做既有数据汇总和PNG再生，不重积分。它们的原64×128控制环与源48×128环不同，不能当作嵌套物理驻点；只有显式场和控制映射后可用作下一计算初值。

90°折点原G5入口在任何积分前因重建网格身份不同退出。portable入口先保留原G3 NPZ与旧指纹；精确指纹相同时直接复用，否则检源物理量、13数组形状/类型、闭式积分轴、原控制环/规范/算子作用/六jet，再以原x在同一G3读能量、峰、面积和余力。通过原门及额外同场比较后才产生带旧新关系的版本元数据，并由原核心再次核身份进入G5。原13大数组未保存完整，不声称逐元素一致或已查明变化原因。[原零块失败](results/free_shell_fold90_K25_G5_initial_transfer_failure_4f20805d.json)

K41从#23实际K33系数1104→1368无损嵌入，逐项检查176点六jet、同原材料环和体架；新G3平衡、盲G5读回后与真实K33比较分项能量、三峰及幅反力。保持M5；任一物理轴未过仍留未收敛。每迭代保存，程序支持签名partial恢复。

本批同时接收源90°完整25点双规则50行CSV、K33和K21/K25四份完整谱、两个手持30°源摘要、F90定向小回执。数表链接在REPORT第11节；未打开大NPZ的文本接收与正式工件验二进制分别标注。公共根README新规则要求保留一名专职全局成员，执行后的[缺口表](notes/global_4f20805d/GAPS.md)只放本工程notes。真实终端仍不可用，云端README差分核对不记作git pull。

第24批同作业还实际返回0.2 mm弹性指距/同步端的完整145+8态。用 `node scripts/contact_h020_compliant_sync_completed_receive_4f20805d.mjs` 可从正式小JSON/CSV重核153行、所有释放父关联、原145加载三数组官方哈希、功积分与三重门，零次新平衡。文本接收不声称本地重新打开大NPZ。

### 11.33 第二十一计算批：留手边界、完整分类与必要空间续算（4f20805d）

主要手持工况是捏端手保持极片平均位置和倾角、只给平均轴角，片内自由；所需额外五反力表示手腕支承。纯轴角允许相对两腰指漂移的零力路径只作对照，不能替代留手工况的16组合收敛。接收脚本 `node scripts/free_shell_H150_K25_received_4f20805d.mjs` 从#25正式小表再生双K25紧凑回执；原ZIP/405成员/396状态/1188数组核验已在同一个CI读者完成。

[本批不可变参数](parameters/extension_jobs_4f20805d_batch21.json)请求六项必要计算。恢复入口先在Actions本地读取旧失败job日志，只保存去敏的<10KB异常；原严格驱动的文件SHA、A/W/物理父核验不变。两父原本各0新规则/0新平衡，若前置检查仍失败即记录类型、文件和行号，不猜测成网格身份问题或放宽门。

```bash
python scripts/contact_F15_source_angular_recovery_4f20805d.py --cache "$GEOMETRY" --grid-dir "$GRID" --out "$OUT_HAND" --kernel-cache-mib 6500 --tile-rings 4
python scripts/amplitude_full90_K49_4f20805d.py --cache "$GEOMETRY" --grid-dir "$GRID" --out "$OUT_K49"
python scripts/fold_source_K33_from_G5_4f20805d.py --cache "$GEOMETRY" --grid-dir "$GRID" --out "$OUT_FOLD" --minutes 250
python scripts/amplitude_branch_source_levels_4f20805d.py --cache "$GEOMETRY" --grid-dir "$GRID" --out "$OUT_WELL" --plan parameters/amplitude_branch_source_well30_4f20805d.json --plan-sha 76060a6f475fa99a3503b9f0c78a72f93a8b2e03a017d23f846db98df2d963f3 --levels 41 49
python scripts/amplitude_branch_source_levels_4f20805d.py --cache "$GEOMETRY" --grid-dir "$GRID" --out "$OUT_ZERO" --plan parameters/amplitude_branch_source_zero90_4f20805d.json --plan-sha 8425f2344a5ee1b22f2e69cb3595637a9c62c1139386e202977ee05f3021ee37 --levels 41 49
python scripts/amplitude_branch_source_levels_4f20805d.py --cache "$GEOMETRY" --grid-dir "$GRID" --out "$OUT_H010" --plan parameters/amplitude_branch_source_H010_phase5_4f20805d.json --plan-sha d4de1a302f09263de1d4b0891358d37ea15cad59d0b743a629fc8ed5c9ab4e31 --levels 41
```

满幅K49仅接实际K41 NPZ并保持原48环/M5；K33折点仅接实际K25/G5原64环中心，先作G3实际松弛及二维折点方程，不预报相邻空间通过。30°谷和零幅分别从已接受的原K17源父直接无损嵌入K41，再以真实K41接K49；各自G3/G5及相邻物理量独立核验。谷若撞C=0则保存该边界，不继续冒称同一内点支。

H010/5°先只在K41/F15生成真实源父，用于分辨相位载体误差；这个单层未作相邻K验收。后续 `amplitude_source_phase_space_4f20805d.py` 需该实际工件的完整 `--producer run/attempt/case/artifact/SHA`，并显式 `--parent-scope single-K-diagnostic --K 41 --axis phase_snapshots` 才可作F15→F7.5轴。当前只合代码，尚未请求该后续。保持M5、控制环及原父支；直接积分的真F5只作同控制竞争场，不能用插值或仅提高K替代相位空间核对。[设计与范围](notes/AMPLITUDE_PHASE_SPACE_H010_4f20805d.md)

第25次运行已实得：K25/G3和G5折点中心、零/谷四完整切线及K41满幅场，本批只接收不重复求解。G5折点恢复时13原网格数组逐字相同，没有执行portable迁移，也没有新G3平衡。零幅完整释放余力非零，不分类为自由驻定鞍点；45°近零一阶保留容差和条件曲率。报告手持30°现同时列C分量和sqrt(C²+S²)/|C0|，其余全圈最小瓣幅本来即采用后者；两者不可混称。

