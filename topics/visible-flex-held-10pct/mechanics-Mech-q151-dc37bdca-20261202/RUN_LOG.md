# q151 力学计算记录

会话：Mech-q151-4f20805d-20261202。模型、材料与门槛沿用REPORT；接受试步、作业成功和物理收敛分别记录。

## 完整历史

[截至467的完整运行记录](https://github.com/Rogerhu12/math-research-public/blob/9030b756ab9804480fbbeea11203c273fd1c0caf/topics/visible-flex-held-10pct/mechanics-Mech-q151-dc37bdca-20261202/RUN_LOG.md)，15835 B，SHA-256 `f4f121e439b5b3f7476412e3ee46f0f3793ac359d9d6c23fcc92c1392003453f`。该固定原件保留463–467与更早完整历史链接，包括失败及恢复过程；当前保留467并继续追加。工程数值、图和复现入口不因历史归档改变。[当前缺口](notes/global_4f20805d/GAPS.md) · [报告](REPORT.md) · [复现](REPRODUCE.md)

## 467：456实际四步归档、466执行号与R150请求

456实际run47983050557/job147196806340/source18aaa4fa1696516bf8d81d64b845279c228e04ae的270分钟守卫退出，stop6192 B/626b62d032119b1a10f64469f66efc2d72437ea73021fbd5d72c6b10687de61e明确保存已受场和参考边块。真实ZIP16149529601/1358617 B/007d6e5e0b25dfa898fbd16df9b9e06bb5a0e062f8e1f7619da62000a93e0635于08:36:44 UTC生成，Step7failure、8–12success。固定99360ae113bc4199890edae51c67af8490b29a40的run27413 B/a589ee46c419d2193b34731aadc81abec1d1c8c8e89d72d23e70c6c2ef87821d和生产报告10421 B/90b1062e7eb17573a74d3102e5eca00ddb45820670834a34ff0303c708553853已完整核对，原worker/物理plan/job及输出签名相符。

生产报告列四步（原2步后新增i2全步、i3缩步），当前x1a44e216…、d8165835e…，r=.01721657527494047仍未达2e−5；膜.00086047401879963 J、弯.03666255153668164 J、总势.04239370745956114 J，每指2.2008279279720786／2.201005347045862 N、幅比.7401528695607963，均是未驻迭代读数。source_results与face_grids仍为空，不替换604峰或宣称局部空间通过。

本批只派原8825 B/7ce77b5be3b3f9f6f3b43a211ac1c1cf7620edb4b238df098eb2c25bd92ba832纯读器。既有1252 B prebound仅填上述真实ZIP，得到1648 B/d59c9a1d389fae2d0d4423b2b7d0caaf15c12b905bbfe13402ea19ba3cace013，job443 B/aa72638cc0498198b344bc79d42e876924384c249306a861c95009f982391d8b；新保存数组、完整前缀与未完材料块待真实纯读，尚不开始下一次物理运行。[原件与绑定](results/source_receipts/actual_456_four_saved_H040_soft270_steps_and_467_archive_binding_4f20805d.json)。

466已发布e15e7bb461c0e8708a7dc0f633e3eb9664dc8dde，55件逐一读回，B199689049 B。实际run48021038067：H6 pure147324342039、H8 pure147324342062、105探针147324342125、隔离恢复147324342123。08:45 H6/探针/隔离作业Step6，H8随后获runner；没有真实读取或隔离测试结果。完整466 runtime留固定提交、当前改小定位。REPORT/GAPS接受值与图不变。

R150于08:43:31 UTC只重跑已完成R149规则job147308521399，官方接受请求；源码32d796ff3243ab70908c284b07f4d5e956398ef7/run48006481377，真实下一次pull仍待回执。R149实际公开pull08:18:29 UTC，下次必须早于09:18:29 UTC；排队不是完成拉取。

## 468：同场材料源闭合，原空间门决定下一层

466 H6纯读run48021038067/job147324342039完整核验461实际ZIP及原434一步受理场，固定1645b3814cdfde82424053f10a842a65d87ae9a4；23345 B/4059ef70…。8192、G5/4096、G3/4096余力依次8.12410116、7.27211313、11.75150404×10⁻⁶，三源均驻。G5完成4436/4436，原共同中面峰.00312345466956→.00318879153885，差2.04895392167%仍超2%。因此只触发已审F27→F51一级；原4203场、梯度及已完积分不重算。

Stage1与V2模板仅填同一实际461归档、466完成收执和原reader参数，V2另指新Stage1参数，首次continued=null。两plan分别3606 B/9a276df5…、3386 B/a61e9050…，独立复现逐字一致。只派单个V2物理job，由它调用Stage1；不另派重复注册。[实际场、原门与绑定](results/source_receipts/H060_free80_4197_common_G5_verified_and_F51_binding_4f20805d.json)。

466 H8软同步90°纯读job147324342062确认457已接受24步，旧12步前缀保持，654物理坐标/647壳方向/两指簧。四源最大r1.31502647×10⁻⁵；56源量、22读网比较均过，三应变峰读网差为零。原651→654共同48×512中面差3.551274258%仍超门，外/内.003352293%/.000749796%已过。新膜方向只在该原中面门确实失败后准备；没有复算已完654场。REPORT/GAPS按[实际24步](results/source_receipts/H080_soft_sync90_24_steps_four_sources_and_middle_space_gate_4f20805d.json)更新，不替换604整圈峰。

隔离恢复job147324342123在读取稀疏工作区缺失的workflow时失败，测试尚未开始；Step6恢复成功不等于隔离测试通过。最小修复从HEAD读取同一签名Git blob，原workflow SHA、33件目录、恢复器和全部断言不变；反向替换准确回到11191 B/5daadfdb…。本批补跑原隔离作业。R150真实公开/私库pull08:54:51.684529／08:54:54.908752 UTC，根及课题README未变；下一公开pull须早于09:54:51 UTC。[操作来源](results/source_receipts/actual_466_sparse_path_failure_467_read_and_R150_pulls_4f20805d.json)。

467 H4软自由270°pure实际job147330769943完成，仍按原4步非驻场；实际完整数组/前缀/游标已核，i4 alpha1为209/2218、余2009；同原worker只换continued三项，本批续原物理作业，不以工作流success判断驻定。[四步、原游标与原门](results/source_receipts/H040_soft_free270_four_verified_steps_and_209_tile_continuation_4f20805d.json)。上一完整runtime与运行日志固定保留在467提交，仅当前入口换小定位。
