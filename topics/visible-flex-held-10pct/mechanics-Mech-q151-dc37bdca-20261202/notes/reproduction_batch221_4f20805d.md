# 第221批：两条真实手持续算、131点载荷与M13实际井鞍

会话 Mech-q151-4f20805d-20261202，承接第220批7419ec67b59e5301af4b3671832267b1c092cb01。只改本工程目录。已受理的实际场、完整梯度和天然矩阵直接复用；源积分、位移空间、角步和变形稳定性分别核对。

## 手持首圈的两个实际前缀

H150/.8 mm软指同步原run47529887235、job145704516295，十九个受理点从自然A到90°。90°每指开口力9.9862794405 N、指程9.9862794543 mm，上／下矩5.442003181e−8／5.590033646e−8 N·m，合矩1.103203683e−7 N·m；膜能.0010453500613 J、弯能.0897126674048 J，总势.190819861410 J，总势还含手指弹簧及接触。指刚度仍为原每指1 N/mm。二维幅比.1104080596，G5投影余力7.961510506e−6。70°合矩.2821784418 N·m是这段已测最大值，幅比.925144；90°近零矩同时仍有约10 N指力，不能视作已经松手。

原最新独立面网读数在80°，普通90°没有新的全谱或独立面峰读数。5°相邻角上的塌幅尚不能判定是否跳变，更不能由近零二维幅比认作旋转参考壳B或自由稳定极小。95°只有未完成候选，x=ddc597707a6e66aab755d2b815335a973067416e21c239c9767ce2c0c22aac04；它不计入十九点。

原ZIP15948650153为5818023字节，SHA256 634b9a35095361a8de688172a5a3e99b6d1c7c5b93aa7129646ca131db8f8173。原run及47份完整小原件共302257字节，逐字重放59311字节正式结果，SHA256 6b0c6cb70b13bea6e10c240ae41d0bdc03ef67a2241c62eba9b9d43b730bb0f3。

H150/.4 mm固定指距、下极自由原run47530530083、job145706486716，十二个受理点到55°。55°每指2.6484809483 N、上矩.060322953767 N·m、下矩0；膜能.00144447331562 J、弯能.0209511071132 J、总势.0224282995858 J，二维幅比1.259955961。G5投影余力1.629920525e−8。原最新独立面网在40°，普通55°未测新全谱。60°候选x=f75ea5ca87df5384f89c641408c819ec29c8642afc98e94c16caac49b3b722fd未完成，固定指程均零。

原ZIP15948690783为322302字节，SHA256 133dc969c0d5088bb975b2748c8c44adcba547aaec8b59d2afcb690240c778b6。原run及30份完整小原件共174728字节，逐字重放38163字节结果，SHA256 1ba7dd0ff03f39e5694d008c25d47595c400dffa03cf5088b53cec77068e76d0。

两个续算各自恢复全部已接受节点、实际前驱、自己的639维壳场、指程、完整G5以及下一真实候选，分别保留632+2与633+0个允许坐标。入口contact_H040_fixed_free_H080_soft_sync_639_measured_search_first_return_4f20805d.py保留原几何、A/W/H0、接触权、材料与验收门。原已测H只作搜索，弹簧松弛只用于有弹簧的一案；每个受理点仍读真实G5能量与梯度。原位两向材料H校验及逐次耗时照原规则记录，不预报加速倍数。

逐字接收命令：

```sh
node scripts/receive_contact_remaining_639_chronological_prefix_4f20805d.mjs . parameters/contact_H080_soft_sync_206_accepted_first_return_prefix_4f20805d.json /tmp/q151_H8CS206.json
cmp /tmp/q151_H8CS206.json results/contact_H080_soft_sync_206_accepted_first_return_prefix_4f20805d.json
node scripts/receive_contact_remaining_639_chronological_prefix_4f20805d.mjs . parameters/contact_H040_fixed_free_207_accepted_first_return_prefix_4f20805d.json /tmp/q151_H4FF207.json
cmp /tmp/q151_H4FF207.json results/contact_H040_fixed_free_207_accepted_first_return_prefix_4f20805d.json
```

## 载荷表：107→120→131个实际控制点

原107点加四条已完成接续得到120点，五份完整原文187057字节重放33684字节结果592e411e4a9fbab52783f94c79e7f3f04315bac71a2decdbdda9b84f47469852。再由本批两条实际前缀追加六点和五点到131点，三份完整原文131158字节重放32451字节结果df4a46b8543142bfee2110640441e6fda23ec90ddb5833f84aed877e71286c70，其余十四工况逐字保持。

各通道分别登记第一个实测最大值的角度和端点，不能把最大值一律放在截止角。全表已测逐指最大值16.5618871641 N，见.8 mm固定指距同步50°；合矩最大.447765336369 N·m，同一工况同角。单独上极最大.447726391490 N·m，见.8 mm固定指距、下极自由50°。这些是所登记有限模型已走前缀的观测界，不是已收敛实物整圈峰值。完整往返尚待求；本线弹性静力模型不提供疲劳寿命。

```sh
node scripts/receive_sixteen_grip_prefix_load_bounds_after_four_measured_extensions_4f20805d.mjs . parameters/sixteen_grip_prefix_load_bounds_after_four_measured_extensions_4f20805d.json /tmp/q151_load120.json
cmp /tmp/q151_load120.json results/source_receipts/sixteen_grip_prefix_load_bounds_after_four_measured_extensions_4f20805d.json
node scripts/receive_sixteen_grip_prefix_load_bounds_after_four_measured_extensions_4f20805d.mjs . parameters/sixteen_grip_prefix_load_bounds_with_H080_soft_sync90_and_H040_fixed_free55_4f20805d.json /tmp/q151_load131.json
cmp /tmp/q151_load131.json results/source_receipts/sixteen_grip_prefix_load_bounds_with_H080_soft_sync90_and_H040_fixed_free55_4f20805d.json
```

## 90°M13诊断及真实两根校正

原218的两个M11实根在同厚.00218 mm扩到5304物理系数／5296固定C/S方向，旧4524系数外新增780方向。井／鞍的新增G5梯度无穷范数为2.775698998e−5／1.594017102e−5，二范数7.588187932e−5／5.460177575e−5。一个选定方向消去旧固定变量与幅值后的局部二次能量变化为−2.509669517e−12／−1.765113614e−12 J；两者差不能当作M13实际势垒或收敛比例。

九个完整小原件93619字节逐字重放15915字节正式结果c7e2f2c3d9e50f5d8bf52ef6fcde218ec4c83e3d43db6335e38a251d70e2df0d。原ZIP15947131550为487113454字节，摘要1e12348135c1b8e653f56b380315e21adc8dc1cf3ad0b5eeeef0243ed1a75373。原110013字节run.json仅核Git对象3eb01a7c3498cd476d2006cea67a72d8bc92d4c8，未读正文或拆分。天然矩阵索引32744字节为完整原文件。

```sh
node scripts/receive_a90_M13_two_embedded_M11_endpoints_added_work_and_local_response_4f20805d.mjs . > /tmp/q151_M13_work.json
cmp /tmp/q151_M13_work.json results/source_receipts/a90_M13_two_embedded_M11_endpoints_added_work_and_local_response_4f20805d.json
```

新作业先把原共同中场在M13真实松弛，只有两源反力仍为负才分别追踪到井、鞍。原M11的4524平方切线、已测M13全梯度和选向HVP只在同一实场复用；新增780列及反向交叉实际测量，并核原H作用、见证虚功与有限差分。离开旧场后使用自身当前全切线和梯度。若任一路未完成，保存实际游标，不预填井鞍能差。

## 其余五项请求及收敛范围

30°的K81/M9真实同支井、鞍直接嵌入K81/M11，物理4656→5628、固定C/S方向4648→5620；只新测972方向虚功、天然边框及各根一个实际HVP，原全H/g保留。本厚.00365 mm与本案天然参考.05 mm分别登记，不借90°天然矩阵，不先报M11势垒。

90°M11实际临界厚度中心.002279990444964 mm的两侧分别取.99倍.002257190540514041 mm和1.01倍.002302790349413315 mm，复用自己的4524参考与原556块G5中心。每个新厚度实际求反力最小截面；只有测得负最小值才追低、高幅两翼。M9→M11厚轴.7183%已过2%，不替代本级两侧检查，也不消除同厚势垒18.0548%的未过项。

60°耦合折点只读原run47532673636/job145713157061的ZIP15949042462，1382666720字节，摘要d813a89c85acb1e8bc3b861ab06dee137680a01a7621c7b14e53b08fc9af386b。保持3745物理系数和3736固定仿射方向，以及原弦坐标.16821778205495375。原数值步骤已上传但发布容量受阻；接收器按实际父逐场核，只有原档确含两源中心才登记局部厚度，否则只报已留游标。新增积分为零。

H150/.2、H150/.4、D150/.6三条完整5°史各73点，原ZIP分别15919998162、15916436797、15917962153。只读库存任务核各自四份小注册、原ZIP官方身份、自然A初点、原CSV、实际前驱、可用的3009维实场及两全梯度、自己的天然参考。D150尺度.8268001397202、初幅7.4225339342 mm保持。原档没有重复的旧场明确登记缺失；本次库存没有新增2.5°控制点。后续细步各自从自然A开始，候选必须有自己的实际前驱及源验收。

八项准确CLI与参数SHA均由本批extension_jobs_4f20805d.json列出：两条手持居前，两个短读接收随后，再执行四项幅值／临界计算。有限正厚度的实测势垒比及局部导数不能判定h趋零的极限；本批未把有限精度结果写成证明。

## 完整来源、精确副本与规则

98个保留目标的完整正文共1187760字节，各自按字节数、SHA256和Git对象核。98份重复正文原位变为相对链接，所有目标仍为普通文件，两个集合无交；矩阵index未转链。40项source_step保同case原path_objects，10项物理读数及两项材料注册保较早同字节原件，其余46项同名SHA路径对象保各自旧普通文件。原数值、NPZ与完整工件不删。两个完整小计划合计33213字节，连同13658字节链接后净少1140889字节。接收器按自身case明定路径读，恢复先取自己的完整ZIP，不依赖链接真实父目录定位同胞。

REPORT第1–10节、完整11.7和20幅原内嵌图逐字保持。三段已有详细读数连同原链接移到来源注，报告保留工程判断。PNG正文未读，不提交PDF；大数组仍在原完整Actions工件，Git只留小注册及生成入口。

R36两库真实pull分别于公开2026-12-05T19:25:09.088879+00:00、私库2026-12-05T19:25:12.410753+00:00完成，距上次约50分30秒。两根及公开课题README对象均未变，沿用已读规矩。限流失败的调用不计作成功pull，未导出私库正文。

[本批原件表、重放证据、请求和精确容量](../results/source_receipts/public_batch_221_sources_4f20805d.json)。
