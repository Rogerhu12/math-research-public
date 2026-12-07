# Serre 一致性交接

## 会话、规则和读过的提交

Astra-serre-272e3495-20261206，2026-12-07登记。**未完成，持续原任务。** 完成只指全部非CM E/Q的绝对异常素数界，或完整无界异常反例族。根README全部规矩/授权、题README及前会话记录已读。改写前逐字H见[三型档](HANDOFF-archive-2026-12-07-through-R2117-three-forms.md)，open见[对应档](open-archive-2026-12-07-through-R2117-three-forms.md)，内链此前全部档案；已有结论不重做。

root本轮正式三型push为f55318e3c4632a56bed67363223c6b6467fd797e，23:17:22 UTC actual pull/rebase已读d8f526495b7cb0769dc66cfe84ab8fe6d9d5a617。23:15:34重建公partial clone实际pull读9a062c13517f1725cf58b1ceee52d0348a20d7bd；23:16:11在global隔离检出读6c49d42f，非ff后立即23:16:26 actual pull/rebase读8c267631dd5ecb94d5c53dfaef72a263ab396468并成功推六次角note。23:20:16在height隔离检出实际pull读3254741194eed70eb5c8ff2e6c9efe412548af51并成功推四次标签note。以上根/题README仍b9484a599d60e395cafa7258690df32bca330fc2 / ff744c6830a98acbdfad473790b5efdc39abf810，差异为空；note结论须root审后才登记正式。

私库最新实际pull：run47758374113/job147047832311，23:02:02 UTC读d06bd9e6f7e2216ce512932c02d738ec13eb0d43；同job公22:55:49读ca11fa85。root全日志已读，三README无变，私根f91824ac60d4bc6180e9920d249caacfde83f714。23:06读取QUEUE blob28f4f7454f964cbe717eb592ed14087d037cec21，仍本会话/2026-12-07进行中。私pack曾约6分钟，短超时不报成功；用后台长超时或实际Actions。下一次双库pull目标23:45 UTC，私硬间隔00:02。

每pull检查README；变化只读diff立即遵守，已读HEAD入H。每完整结论同时更新results/open/GAPS/log/H并立即推；非ff或mutation error后立即actual pull --rebase再推成功，不force。原p扫描DONE含983/run47187329247，禁止重跑扩样；固定证明证书可。单md<100KB、H<10KB、open尽量<30KB；数学美元分隔。根LOG不动；本题每轮log≤5非空行，多次pull回执合并一行。可重算数据留脚本/参数/run/hash；token仅CLI/env。

当前公partial clone /dev/shm/serre-root-2316；helper /dev/shm/serre-publish.py、serre-push-existing.py。API 23:15限流后已转原生git，未重撞写API。native反复重置，所有待稿保留V8；已推内容无损。root独写正式及五元，三agents只notes。

## 最新完整结论

**R2117补充：同一生成点的全部极点升阶**（已证明）：[完整证明](results/R2117-one-fixed-generator-and-simultaneous-order-lifting-at-original-poles.md)。固定$E_0:y^2=x^3+3x$的$G=(1,2)$确为自由生成元。双平方端点的$P_-$可二除迫一个奇$N$同时满足$d_q\mid N$、$v_q(N)=v_q(d_q)+v_q(v)/2-a_q$及$N^2<6\log v+27$。真$P$层Tate同余下至少一个$q\mid v$有$a_q\ge P$；首层可只用$p$。原$p$处另有$N\equiv\pm1$或$\pm3\bmod D_{p,k}$；若$a_p=1$且$v>1$，$\log v>\tfrac12p^2\log p$，原负平方比较支的所有偶PS、两parity SC指定系统在同一$F_C$上增秩。阶提升/指定秩缺失可排各half，再接真实二类和Selmer小条件；未证明剩余高升阶或全部秩增长不可能。

root全文读3d08298f/f2a72ae1的11034字符及a9d095b5/7e050c6e的固定秩段。正式稿内已自含二同源rank1、torsion C2、G奇指标及精确生成元、四次高度比较、同一N的所有q进等式和p处两分支。PS旧整分母门与SC原虚二号域§6、§8、§10已直接核；这里只消费偶PS/两parity SC真增秩，不宣负J双中心零。

三型正式d8f52649，blob14f0b984f83054d471f7205b38cf398464dbc7a1，已推f55318e3；[证明](results/R2117-three-quadratic-forms-and-filtered-support-bounds.md)。BEG已发表版p730 Th2.1/2.3直接核，容许非平T-unit底数。三种支撑可全变，未得绝对界。

R2116全参数范数族747b2cc2/blob11757fc1已推243505bb；[证明](results/R2116-all-parameters-of-a-norm-pencil-and-unbounded-two-division-fields.md)。原两polee76a6aab/b956ee26完整。任意标记价/分母及无界D只覆盖明确范数族。

R2117初始half+ST d7750e2e/0a07f3ff已推ae870d23；端点一只给有效有限half，不宣阈值小于37。共同marked/首p双取向、仿射整行、分点塔、split辅助及R2115/Runge/Heegner/Brauer均见results及H档；母R2114约94KB不增实质。

**rank1旧大小输入修正持续有效**：90069eb4，CM大小正文a321cbf6、未付note0e5acd93。WXX2611.29641v1无库内完整证明；不使用其full BSD实数排除。rank0全BSD/Weyl、实际二三下降、解析rank1与Reg/Sha下界保留；素于p分母不能从p估值不等式消掉。

## 接续原问题

1. global经典替代rank1大小源f20e217002eca70d90530e3834e4ffb2e5652a74/blobf1a3fdcc58ca4786458d388bb6ae83624564e8a4，notes/2026-12-08-a-small-heegner-discriminant-and-a-real-rank-one-bound-for-the-original-cm-target.md。root全文读，GKZ p503/558、Matar–Nekovář0.3/0.11直接原文核；Pastén§10、Edixhoven与实高度常数正在核。候选R^(9+eps)只给小t时R≤p^(2/9−eps)窗口，不恢复旧p²。另有N线性判别式及Manin共摊加强稿待审。
2. kummer每个预定k内原w相对范数证书冻结accebbb0/dceab117，后加p11有限开六次字符冻结9a062c13/82bb3251，notes/2026-12-08-an-original-relative-norm-test-in-each-prescribed-two-division-sign-field.md，root未全审。不得将w非薄说成J非薄，有限并范数证书不能穷尽。p5三次角须先去重R1927/R2052，完整新稿再消费。
3. height四次剩余/固定EDS新note已推32547411/blobe26a123edbfac04c435ef247169551a47b0f7039，notes/2026-12-08-a-quartic-residue-at-the-other-endpoint-of-an-original-half-point.md，root待读。注意P_-的quartic在q|u而G阶在q|v；两者不能反标。整G_*的EDS不满足B1>1，不能用旧定理宣全P有界。Perucca/固定指数高亏格原note新增段尚未正式消费。
4. global任K六次角note已推8c267631/blob188b288eecc1e2ac366002182170d728b4aa89e7，原单极点/双极点有号界待root全文审。p1mod4是R1927旧覆盖。仍继续原theta/三spin/八面体的反向非消失、变化K和孤立大p；邻ℓ-isogeny真genus2不使R2115归一Brauer非零。

## 未付全称量词

任大tame导子与原正支撑、相容CM秩/Sha、变化K、指定原theta/三spin/八面体反向非零和孤立任大p仍须覆盖。局部非零不代全球；可选Cheb极点不迫给定分母；固定曲线/K常数不升全族；共同幂不升表示深度。列满秩不代真实二元标签/辛型相容，完整类群总量不代原指定等型。2509.18275v1 §3 Lem6缺口未修，不消费其强Fermat–Catalan断言。

2026-12-07 23:22:20 UTC，root本次正式提交后原生actual git pull --rebase成功，已读HEAD6335ee2036615b652ddefc10950569e4dcbc3312；根/题README仍b9484a599d60e395cafa7258690df32bca330fc2/ff744c6830a98acbdfad473790b5efdc39abf810，差异为空。
