# q151 工程续算交接 — Mech-q151-4f20805d-20261202

Q0–Q5继续，七个手持局部门与H8软自由265/275仍影响答案。只写本工程目录；不重算已接受数值，不动课题README/QUEUE/研究会话，不提交PDF或大数组。普通原文/API<100000 B，工程Git树<200000000 B，HANDOFF<10000 B。

## 最新可复现来源

当前notes/batch463_root_runtime_incremental_checkpoint_4f20805d.json；完整462固定a9cd4ded055a561fa23a153c42a919915b0c88f1，32760 B/65d8c30123aabed3bddb55c12e202a00bd9305ce2e4e5352bea300f72264a98c；完整461固定38505603724742a9de445ca124e214da7aea2666，41844 B/36c5f50cc2b0f3b8c67a54b5a17fa3d16659b5d8033b204d51761d5615c59cd5；460完整原件固定2f4b5040b9552cb7e2384833d8124a28facf2fc9，57549 B/109ded9c6e7c060479e03cc15ae7d7ad14d846b2a04120a1e093937cd54611ee；前459固定faa2c34aeb677c73e2f04f2aa4a4b2d7f92d6a47，65539 B/1dfdb943e04b4d6661de8719b70792cf715f0a3d3e206f260e4a2938661a513a。基础helper取335固定2cb2906fa3eda33bbc653afcba3bc0811a746e1f的notes/batch335_root_runtime_checkpoint_4f20805d.json（75070 B/1a69d6699b56e9bda5cd7862329e4d28da561ac277706c28f9eadf0ca06e979b），再应用459 helper_overrides。完整458、457及旧数字按459指针恢复，不猜缺失key。REPORT原60820 B前缀、4754 B尾段与25图保留。

30°M15、90°M17净/膜/弯垒、H4固定自由75三门、H8软自由270三源/三面已闭合；604载荷图MAIN435不重画。不开完整新细圈、疲劳、rank、M19辅助、额外45°或初0–2.5°门。只在原驻定、同场控制/指定峰及2%相邻比较上收尾。

## 460已登记入口与原接受场

H6原459 run47991702953/job147225323544实际post第104行TypeError，回调after被原run局部字符串遮蔽。trace定位在warm→ctrl.read→原四条件之后，尚无验证回执/独立新块。修后四处record_verified_primary更名，新8298 B/62d2436f…，反向更名精确旧8226/45781cc4…。原plan2812/e69a7cc4…、job552/fc5eb5cd…、pure9136/f6ee57c6…不变，template648/db2bde82…只改生产源码SHA。461 run47999128853/job147249716262已通过两准备步，Step7实际在算；原四条件及新积分待回执。

H6沿434一步、4197允许方向、x d83ef1e8…、g4f0f0e77…、主r8.124101155847779e−6PASS，原G5/4096继续3040/4436、余1396，随后原控制源/面。4185共同G5中面.0031234546695618997；旧4197 .0031887910359013425差2.0489384724%FAIL，新完成同源峰须直接算原差。不能用8192或96×512替代。若仍超2%，用既有F27→F51加24方向设计，先补本场，不自动扩成新门。

H2新scaled-gradient epoch从441六步继续，worker15087/b4b839d9…、plan1825/d41e0291…、job527/9cc7ef46…、pure11463/78324ab1…、template792/49025dd8…。原六步x1e78d780…/d05076e91…、r2.0697196333312162e−5未驻；旧i6 direction/choice/points/work10/2218全部保留为abandoned_unfinished。新标准组80–92，旧64–76，防同名覆盖；原diagonal(matrix,g,2.)与原4割线、成对材料功、gtol/Armijo不改。模板未知归档留null。

H8 fixed/free50新epoch从441十七步继续，worker14202/4158c88f…、plan3874/a1caf954…、job595/55624844…、pure8707/c0739b52…、template1150/0110b2c5…。x27510f8c…、r2.5118839475648804e−5未驻，原i17方向功−2.8163e−23Nmm；当前2168/2218及较早2060/2218材料游标冻结保存。原395缩放梯度分支在新held_scaled_gradient_search_since_accepted_17目录选择，core407物理不变。旧inner与真实outer来源分开，17步/割线前缀精确核。460数值被跳过，462按同参数重启；以新实际回执判断。

邻角459纯读job147225323510成功，fixed02e32821bd4a9cacbdf6532d9e0ec39647c2122e。265 actual16520/746885b6…、restore596/4dc56eba…；275 actual16661/03c6499f…、restore596/ec1e96e7…。两者物理源仍442run47949211849，source04000b7e…。265 x d4f4a6ef…、r.8484678188、Pi.181243584730、F9.417594/9.417587、amp.15925366，新五候选2592/4436余1844；275 x debf395a…、r1.7874642391、Pi.182169098875、F9.438950/9.438934、amp.12563094，新候选544/4436余3892。均未驻，不能作为最终手力。保持原411 worker和物理plan，只传459实际restore到原--resume。265为去270局卸，不冒作全圈返程。不要回退旧3616/1184。

## 四项仍运行，勿重复派发

05:38实际四者均step7在算。448 H8fixedsync返310：run47967771270/job147145854972/source10dc568f…，4步3599allowed、r.0002151552FAIL，i4全步1997/2218，约06:30 UTC到时。
452 H4fixedsync返105：run47975698215/job147172464533/source4b1e344a…，21步650allowed、r.016504419FAIL，i21全步2009/2218，约07:42到时。
456 H4softfree270：run47983050557/job147196806340/source18aaa4fa…，2步2453allowed、r.014065824FAIL，i2细Gram1630/2218，约08:34到时。
457 H8softsync90：run47983889243/job147199539676/source3eee5a79…，四原矩阵恢复路径不改；原12步654phys/649allowed，r.000770635FAIL，i12 alpha.3586090585已1979/2218，约08:40到时。四futurepure的正确预绑定见完整461 next_pure_prebound；完成后只绑真实归档读一次。

## 环境、容量与规则

05:04终端再次offline，05:19 functions.store也重置；已从公开不可变检查点逐字恢复。不要假定/tmp克隆、下载ZIP或旧toolstore存在。459实际172件条件更新两次后成功，tree0a34713d…，工程树2c4df04c…合198810269 B；新树容量以当前main的差量计算。API已05:29恢复，不能把旧rate reset当现状态。终端恢复后原生部分克隆/pull --rebase并检查README；非快进立即rebase再推，不force。PAT仅CLI/env，不写文件或输出。

151完成receive程序为固定458位置记录；表48719/dccf7e97…、restorer5003/a26d577c…、audit5264/292d0324…，151件实际恢复与幂等/拒覆盖均通过，净回收1003648 B。所有incoming/604/load-bound保留。旧43tuple catalogrestorer93736/519ee53a…仍完整；活动archived_prior_phase_summaries保持25603/8baaaaee…，不可改指针。不要API读或编辑巨SOURCE_MANIFEST和巨archived_run_manifest registry。

R146 run47999128853/job147249716215实际双pull06:08:19.495998/06:09:43.211260 UTC；公开根b9484a59…、课题97184886…、私根f91824ac…未变。原收执1548/4a29da1b18bb62fb8c952d007de20d2c87ad59d190421cd496e96d4d2dd401af，固定17d4c8c11d84fd05d31872338c79e2cc95d60508。R147由463的唯一规则job触发，实际完成截止07:08:19 UTC。462实际执行见下。


## 461准备恢复的实际障碍与下一步

460五job均step5 HTTP403、step7 skipped、发布success：H8free50 147241314083、275 147241314113、H2free295 147241314130、H6 147241314154、265 147241314277。均在原artifact15391678210 metadata的短退避后停止；日志61–74k已逐件保存hash于actual_460_five_input_recovery_failures_before_numerical_work_4f20805d.json。原日志无实际HTTP头，不能预断限流种类。Step5使用github.token，不是用户PAT；Step7规则独立私库secret只供双仓pull，不拿来绕限流。

新IO包装8436/3f4871a0…与recover_inputs5451/7fe6e973…已审，反向替换逐字还原旧5079/e9cb9f69…。限api.github.com GET/HEAD的明确限流等待，尊重实际RetryAfter/reset、ceil+2s，父recover的两个下载进程共用3600s截止；每段sleep≤60s，预算不足不提前请求。原topic4056/e00dc492…、所有源/成员SHA、数值拟合与缓存不变。14条无网络策略断言待真实执行。461矩阵只H6+rules-refresh；待原输入恢复成功才再开H2/H8/265/275四入口，不重新测旧接受场。

两旧runtime检查点459/460已转不可变原件定位，净回收121964B；现成bootstrap必须按fixed335+459读取完整body。四长作业未来pure准确绑定在461 checkpoint.next_pure_prebound（保留真实448/452/456/457源，archive=null）；不要沿459旧H4/90键的440/446绑定。真实ZIP到齐后只填archive并重签参数/job。H6 F51条件设计在重建，只有当前完整共同G5场比较仍FAIL才可启动；原临时10056稿未保存正文，只剩sha，不能冒作已恢复同稿。


## 463当前动作

462实际提交a9cd4ded055a561fa23a153c42a919915b0c88f1/run48000530125，H2新方向147254321362、H8free50新方向147254321530、265 147254321304、275 147254321238。06:27已全部通过两准备步并进入数值step7。461 H6仍在原step7；448已生成真ZIP16141913140/2425249/8c4b5e49cfe9723c0c6ac0253a47c471a61c4bb95fd4874bdb3198666cfdb165；本批以1975/8794d20c…计划只纯读，原Step7 TimeoutError保存游标，8–12成功。

F51条件源码31339/642e676b…与template2763/34e6c393…已经作者/独立/root静态核；两件及5036B源审查入本批，三个实源槽null且无F51job。必须完整当前G5共同中面仍>2%才执行；旧字节块保留、新24功实算。8192新work的rows2是新分块，未声称继承434旧partial。后继controller接点在准备，仍不执行。

REPORT修为99822/545e1c05…，纠正自然A面积权重与B配准目标，明确只控方位的0.6 mm近零平台及井鞍折点定义，旧数字与25图及原首尾逐字保护。七门不前移。463含规则pull+448纯读；App中断后06:47恢复。旧461规则job不能重跑，因为同run的H6仍在算（GitHub403）；本批新规则job完成deadline07:08:19。新基线bbcabfb2…，树199239016B。
