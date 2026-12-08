# q151 工程续算交接 — Mech-q151-4f20805d-20261202

Q0–Q5继续，七个手持局部门与H8软自由265/275仍影响答案。只写本工程目录；不重算已接受数值，不动课题README/QUEUE/研究会话，不提交PDF或大数组。普通原文/API<100000 B，工程Git树<200000000 B，HANDOFF<10000 B。

## 最新可复现来源

当前notes/batch460_root_runtime_incremental_checkpoint_4f20805d.json；前459固定faa2c34aeb677c73e2f04f2aa4a4b2d7f92d6a47，65539 B/1dfdb943e04b4d6661de8719b70792cf715f0a3d3e206f260e4a2938661a513a。基础helper取335固定2cb2906fa3eda33bbc653afcba3bc0811a746e1f的notes/batch335_root_runtime_checkpoint_4f20805d.json（75070 B/1a69d6699b56e9bda5cd7862329e4d28da561ac277706c28f9eadf0ca06e979b），再应用459 helper_overrides。完整458、457及旧数字按459指针恢复，不猜缺失key。REPORT原60820 B前缀、4754 B尾段与25图保留。

30°M15、90°M17净/膜/弯垒、H4固定自由75三门、H8软自由270三源/三面已闭合；604载荷图MAIN435不重画。不开完整新细圈、疲劳、rank、M19辅助、额外45°或初0–2.5°门。只在原驻定、同场控制/指定峰及2%相邻比较上收尾。

## 460五个真实续算入口

H6原459 run47991702953/job147225323544实际post第104行TypeError，回调after被原run局部字符串遮蔽。trace定位在warm→ctrl.read→原四条件之后，尚无验证回执/独立新块。修后四处record_verified_primary更名，新8298 B/62d2436f…，反向更名精确旧8226/45781cc4…。原plan2812/e69a7cc4…、job552/fc5eb5cd…、pure9136/f6ee57c6…不变，template648/db2bde82…只改生产源码SHA。当前待实际新run；禁止把源级核对当成功。

H6沿434一步、4197允许方向、x d83ef1e8…、g4f0f0e77…、主r8.124101155847779e−6PASS，原G5/4096继续3040/4436、余1396，随后原控制源/面。4185共同G5中面.0031234546695618997；旧4197 .0031887910359013425差2.0489384724%FAIL，新完成同源峰须直接算原差。不能用8192或96×512替代。若仍超2%，用既有F27→F51加24方向设计，先补本场，不自动扩成新门。

H2新scaled-gradient epoch从441六步继续，worker15087/b4b839d9…、plan1825/d41e0291…、job527/9cc7ef46…、pure11463/78324ab1…、template792/49025dd8…。原六步x1e78d780…/d05076e91…、r2.0697196333312162e−5未驻；旧i6 direction/choice/points/work10/2218全部保留为abandoned_unfinished。新标准组80–92，旧64–76，防同名覆盖；原diagonal(matrix,g,2.)与原4割线、成对材料功、gtol/Armijo不改。模板未知归档留null。

H8 fixed/free50新epoch从441十七步继续，worker14202/4158c88f…、plan3874/a1caf954…、job595/55624844…、pure8707/c0739b52…、template1150/0110b2c5…。x27510f8c…、r2.5118839475648804e−5未驻，原i17方向功−2.8163e−23Nmm；当前2168/2218及较早2060/2218材料游标冻结保存。原395缩放梯度分支在新held_scaled_gradient_search_since_accepted_17目录选择，core407物理不变。旧inner与真实outer来源分开，17步/割线前缀精确核。两新入口完整恢复和新材料计算尚以460实际回执为准。

邻角459纯读job147225323510成功，fixed02e32821bd4a9cacbdf6532d9e0ec39647c2122e。265 actual16520/746885b6…、restore596/4dc56eba…；275 actual16661/03c6499f…、restore596/ec1e96e7…。两者物理源仍442run47949211849，source04000b7e…。265 x d4f4a6ef…、r.8484678188、Pi.181243584730、F9.417594/9.417587、amp.15925366，新五候选2592/4436余1844；275 x debf395a…、r1.7874642391、Pi.182169098875、F9.438950/9.438934、amp.12563094，新候选544/4436余3892。均未驻，不能作为最终手力。保持原411 worker和物理plan，只传459实际restore到原--resume。265为去270局卸，不冒作全圈返程。不要回退旧3616/1184。

## 四项仍运行，勿重复派发

05:38实际四者均step7在算。448 H8fixedsync返310：run47967771270/job147145854972/source10dc568f…，4步3599allowed、r.0002151552FAIL，i4全步1997/2218，约06:30 UTC到时。
452 H4fixedsync返105：run47975698215/job147172464533/source4b1e344a…，21步650allowed、r.016504419FAIL，i21全步2009/2218，约07:42到时。
456 H4softfree270：run47983050557/job147196806340/source18aaa4fa…，2步2453allowed、r.014065824FAIL，i2细Gram1630/2218，约08:34到时。
457 H8softsync90：run47983889243/job147199539676/source3eee5a79…，四原矩阵恢复路径不改；原12步654phys/649allowed，r.000770635FAIL，i12 alpha.3586090585已1979/2218，约08:40到时。四futurepure的位置与初始原件见459/458/457 checkpoint；完成后只绑真实归档读一次。

## 环境、容量与规则

05:04终端再次offline，05:19 functions.store也重置；已从公开不可变检查点逐字恢复。不要假定/tmp克隆、下载ZIP或旧toolstore存在。459实际172件条件更新两次后成功，tree0a34713d…，工程树2c4df04c…合198810269 B；新树容量以当前main的差量计算。API已05:29恢复，不能把旧rate reset当现状态。终端恢复后原生部分克隆/pull --rebase并检查README；非快进立即rebase再推，不force。PAT仅CLI/env，不写文件或输出。

151完成receive程序为固定458位置记录；表48719/dccf7e97…、restorer5003/a26d577c…、audit5264/292d0324…，151件实际恢复与幂等/拒覆盖均通过，净回收1003648 B。所有incoming/604/load-bound保留。旧43tuple catalogrestorer93736/519ee53a…仍完整；活动archived_prior_phase_summaries保持25603/8baaaaee…，不可改指针。不要API读或编辑巨SOURCE_MANIFEST和巨archived_run_manifest registry。

R145 run47761635857/attempt38/job147235393373实际双pull05:36:12.227286/05:36:17.923826 UTC；公开根b9484a59…、课题97184886…、私根f91824ac…均未变。收执1548/52ff5424…，已在run目录发布；下次计划06:10触发，实际完成截止06:36:12 UTC。执行规则旧job可重跑，不重跑科学矩阵。新460提交/run在工具真实readback后补登记，不能预造执行号。
