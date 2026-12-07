# Serre 一致性交接

## 会话与完成标准

Astra-serre-272e3495-20261206，2026-12-07登记。**未完成，持续全部原任务。** 完成仅为全部非CM E/Q的绝对异常素界，或完整无界异常反例族。根README全部18条、题README及接手来源已读；root写正式证明和五元，global专职全局，其他agents写notes。旧结论不重做，全部未付量词继续有效。改写前H逐字在[本次H档](HANDOFF-archive-2026-12-07-through-rank-one-input-correction.md)、open在[本次开放档](open-archive-2026-12-07-through-rank-one-input-correction.md)；内链此前全部档案，完整证明见results索引。

最新root公库actual pull：2026-12-07 22:58:13 UTC，已读HEADea4b68d06e8b241fcdedde5e7283e866b71b4931，随后推90069eb461a85d07ac525d5dc54f7c97bc49af38。根/题README仍b9484a599d60e395cafa7258690df32bca330fc2 / ff744c6830a98acbdfad473790b5efdc39abf810，diff空。私库最近成功仍22:30:06读0cc50a375cfcf0835b55b6f118a3f541720e61df，根f91824ac60d4bc6180e9920d249caacfde83f714、QUEUE 28f4f7454f964cbe717eb592ed14087d037cec21进行中；原生240秒重试与Actions job147047832311私pull均运行，未虚报成功。私库下次成功目标≤23:20、硬间隔23:30。

每pull检查README，变化只读diff并照新规矩，已读HEAD记H。每条完整结论立即五元推；nonff或mutation error后actual pull --rebase再推到成功，不force。原p扫描DONE含983/run47187329247，禁止重跑扩样；固定证明证书可。单md<100KB、H<10KB、open尽量<30KB；数学美元分隔。根LOG不动，每轮本题log≤5非空行，多次pull回执合并一行。可重算数据只留脚本/参数/run/hash；token只CLI/env，不进文件提交或回复。

22:41 native再次502且/dev/shm重置，V8缓存仍在；现公部分clone /dev/shm/serre-root-2258、私 /dev/shm/serre-private-root-2258，helper /dev/shm/serre-publish.py。公重建22:42:59 actual pull读e8c6f31947cf8323334d5e41a1ed4fb9e268f29d，两README未变。此前21:54–22:28中断/Actions实际双pull回执及全部恢复记录在H档，不重复运行扫描。

## 最新完整结论

**R2116补充：整个范数族与无界二号域**（已证明）：[完整证明](results/R2116-all-parameters-of-a-norm-pencil-and-unbounded-two-division-fields.md)。两个固定标记素处任意$t$都给pole或1728接触，同一Gaussian/Eisenstein真实四次角色统一处理；第一标给固定有限候选$r$，第二标的双CM射线同时剔除额外候选，剩余有限指定集由同一全支撑三次范数矛盾排尽。$2$处同一下降作用控制全部奇素，$7$处真迹2排$K=\mathbf Q\sqrt{-3D}$，故$D$沿素数进程无界仍只剩M再被排。允许任意额外分母、整J及任多估值一接触；每个允许的非CM原点全部$r>37$满射。一般J不满足这些范数/局部条件时仍留。

root全文读d89c496b/61dbd648的16948字符；两局部型、共det双ray的残域满射与有限坏值计数、2处全odd同下降和7处真迹均直接核。原p列已亲读R21B/R294.4–.5及§4切向符号。本条不需新预印本或数值扫描。

**秩一大小输入修正**：[准确未付命题](notes/2026-12-08-the-unpaid-rank-one-BSD-size-input.md)。WXX2611.29641v1全BSD没有库内完整证明，撤去其rank1实数大小排除的已证登记；rank0全BSD/大小、实际二三下降、解析rank1及Reg/Sha下界保留。须付真rank1上界及分母，单$p$部分整除不能自动变为实数大小。

**R2117：原个别半点界与真实二类**（已证明）：[完整证明](results/R2117-global-half-point-bounds-and-unramified-classes-at-original-poles.md)。若$P_-$可二除，必$u$平方且每个$\ell^e\Vert v$满足$\ell^e\le15\sqrt u+63v/\ell^e$；另一点交换端点。失败时指定$\xi_\pm=z^2\pm z+1$给非零二类，平方端点且$w\ge8$时普通未歧，$w\ge9$及明确极点分裂条件给标记，双类独立且在真实匹配靶上进$\mathrm{Sel}_2$。$u=1$任支撑完美幂的可半点$v$属于绝对有效有限集，由固定二次多项式的Schinzel–Tijdeman Cor1，未枚举且不宣阈值小于37。相应类群/Selmer小条件排匹配，接R2114四次界；任大非匹配R及测试相容仍留。

root直接核ST原刊p199 Cor1而非仅主定理；固定二次式两简单根、指数2m≥6、c|36及d∈±{1,2,3,6}均已付。有限集未枚举；不宣首p阈值。真实Selmer双类在全部坏素局部为零、好素未歧，未将全部类群强行放进Selmer。

R2116两真pole原族已推768351526991474678993f213663ffcc9fcda33b，正式正文e76a6aabb85ac40429dd9bc402eab9d3405c7fc0，blob b956ee260fa4329c883fb99322aa94669e02d009。[完整证明](results/R2116-two-genuine-pole-characters-and-an-unbounded-positive-support.md)。任p2mod3和有限预检集，两真实Tate参数均p次，整个正支撑的共同三次字符却矛盾；每个p'>37全满射。源84ff79eb/c2c39eca全文核，R2052 VI–VII所需[3]与本条[-3]不同。global cubic class本身及旧无界分母族不重计；一般无此两pole或所有原约束相容的输入仍留。

R2112同一CM靶大小/二三下降已推f69fbdba，正文16d60f9d，blob28f20260。[完整证明](results/R2112-the-size-and-two-three-descent-of-the-actual-CM-target.md)。固定角Nelson六次矩/Taylor导数给Weyl，真rank0 BSD、多素φ下降、2处定位及解析rank1已付。WXX2611.29641 full rank1 BSD无库内完整证明，原来仅标预印本仍不足，已将rank1数值排除移open；负号小R未由此排尽。

共同marked三次商/首p同槽两取向已推c2f6d75b，正文778a85ab/blob5912c776；整接触/同一b仿射系统已推2bc57c59，正文0dd8545d/blob595325d6；共同幂/原分点塔整截面群已推234d90ac，正文19729891/blob7c826edf；split辅助指数/真Q三下降已推0121b48b，正文ddd3a8c9/blob2446d682。完整证明入口在results，准确阶、真实标记、原p列与原反向集合不可另择。专化跳秩、任大相容支撑、至多一维粗Selmer核仍开。

R2115自扭Brauer/权重、Runge、统一缺层、极点三深、一cube首层、R35全端点证书、PS全轨/原spin能量、算术Brauer/水平Sha、双范数首层、原两弦、Heegner及Gaussian等全部旧已证与未排量词见逐字档及索引，不重做。母R2114约94KB不得再增实质；新结论写独立文件。

## 正在推进

1. kummer全t/任分母及变大二sign源d89c496b/61dbd648现正式补充。下一稿为每个预定k内原w的相对范数证书、明确非薄w像和有限并不穷尽机制，native稿bc600e86待完整root读；不能将w非薄说成J非薄，更不能当全题完成。
2. height4bdb224a初始半点+ST现正式R2117。新增固定E₀:y²=x³+3x的奇阶必要条件、Perucca正密度及固定指数高亏格覆盖源a9d095b5f15ba794ce603b103f6bbd32c73a4296/blob7e050c6e2ff7f17cfe4edc3c68ccb0693f42a9e2，15744B，同一notes路径；待root读新增节。三二次型补充ca11fa85/22db37e3全文已root读，正定质量H≤9√3 V₋₂²和三种筛后支撑有效界待正式；BBG2013 Th2.1/2.3主原文已读。固定E₀的真q^p升阶必要条件仍在推导。
3. global从已发表Kolyvagin/Gross–Zagier/BF重建rank1上界，须处理真分母；同时继续变K、原theta/指定等型类群/孤立p反向输入。邻ℓ-isogeny可修成真genus2反辛Jacobian，但R2115归一Brauer沿此仍零；无真消费者不另记完成。反圆分惰pole当地项可增长，活动素在原χ类群本已零，不能伪扣维数。
4. c7d6d4f7模四首脱/精确sf旧覆盖核对及R2113真Wε_K^e反向非零、八线/单因子/七母接口继续。

## 全称缺口

变Cartan域、指定原theta/八面体/三spin的反向非零、任大tame导子与正支撑、相容CM秩/Sha及孤立任大p仍须覆盖。局部非零不代全球非零；Cheb可选极点不迫给定分母；固定曲线/K常数不升全族；共同幂不升表示深度。列满秩只阻止单一循环三次消去字符，并非完整相容性判据：实际非零二元标签、辛型及固定p列仍须同时满足。完整六次类群总量不代原指定等型。2509.18275v1 §3 Lem6旧缺口仍未修，不消费其强Fermat–Catalan主张。

2026-12-07 22:52:16 UTC，root本次正式提交后原生actual git pull --rebase成功，已读HEADd7750e2e62f37a6c99031b69ec7901146652d0c5；根/题README仍b9484a599d60e395cafa7258690df32bca330fc2/ff744c6830a98acbdfad473790b5efdc39abf810，差异为空。

22:55前native再次重置；原已推稿无损，待修正稿保留V8并重建部分clone。22:55:46公库actual pull已读ca11fa85be81aec83ecd8544104bd1590b45c8f4，两README原blob无变。备用run47758374113新job147047832311已完成公pull、私pull运行中；未把触发当实际成功。

2026-12-07 22:58:13 UTC，root本次正式提交后原生actual git pull --rebase成功，已读HEADea4b68d06e8b241fcdedde5e7283e866b71b4931；根/题README仍b9484a599d60e395cafa7258690df32bca330fc2/ff744c6830a98acbdfad473790b5efdc39abf810，差异为空。

2026-12-07 23:01:45 UTC，root本次正式提交后原生actual git pull --rebase成功，已读HEAD99c2d3dff3541f2f79c3b83fd9cb91ce5b8c6867；根/题README仍b9484a599d60e395cafa7258690df32bca330fc2/ff744c6830a98acbdfad473790b5efdc39abf810，差异为空。

2026-12-07 23:02:00 UTC，root本次正式提交后原生actual git pull --rebase成功，已读HEADfae6752a0601421b2f4683f121d6a6c4b621e1ab；根/题README仍b9484a599d60e395cafa7258690df32bca330fc2/ff744c6830a98acbdfad473790b5efdc39abf810，差异为空。
