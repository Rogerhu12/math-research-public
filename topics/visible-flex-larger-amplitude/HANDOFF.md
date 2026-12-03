# HANDOFF — visible-flex-larger-amplitude

**未完成。当前会话 Astra-larger-bbc97128-20261204，2026-12-04（Asia/Taipei）。** 私库Rogerhu12/math-research的QUEUE已于566ccd7bfad71cca709bbef88e82e4733e04c6dd登记进行中。

## 目标、规则与同步

同一个连通闭曲面，F_t为强C²连续嵌入；同一个固定度量在同一物理参数、同一时间区间做整域精化。全E3（含反射）材料商δmat≥.2D，整像商δE>0，全时reach≥.1D，D为整个初始像直径；不以tiny-scale非等距扰动冒充精化。数值与严格存在缺口分别报告；提供多份<5MB的全材料网格。材料滑移有效，握持区不是条件。

已真实部分克隆/pull，完整读两README、原HANDOFF、log/open/notes；公开库最后实际pull/规则已读提交16eb9a99fb88454ad9db205e97258c4ddbf07ccb。私库已读3b015ce39058702db2c1c275754bdef8f42baf64，QUEUE前核b88d4c77a7fb9934945dfa720e8b0af27b49b9d0根规无变。19:17 UTC起终端502，20:12再次返回无可用执行环境。按根8/17用GitHub小文本API及公开Actions继续；本次基准6b590985aef2c2b60cdcc2c4e14ca198e8ffe204双README blob仍为b9484a599d60e395cafa7258690df32bca330fc2 / ae89a2f979b9505f32f3c8fe44a30b97d63e249e。API核对没有写成git pull；环境恢复立即pull/rebase，仅读规则差异；此后每小时至少pull一次。非快进立即重读当前head/规则并普通提交、CAS重试，绝不force。

正式计算在本公开库Actions；所有可重算数据留工件，git保源/参数/运行与SHA。目录<200000000B，H<10000B，单md<100000B。本轮已退去原完成派生报告，见相应notes，原源/拟合参数/精确SHA与历史未删。专职全局代理global_review保留；另外amplitude_transfer负责自由整图与卷帽，constructive_path负责真实双端闭桥；全部gpt-6.2-astra/ultra。

## 前记录与不重复边界

前会话完整[接手HANDOFF](https://github.com/Rogerhu12/math-research-public/blob/37dd8d5d35c1c86c6c84d56f72a76c214d27987a/topics/visible-flex-larger-amplitude/HANDOFF.md)、open.md/log.md/results索引保全部旧结论。Run159/163已返完整密查，Gram.09486008/4.93631321，失败；160/164/165按12月3日新规停过，断点保留，非不可行证明。原bf5e全族幅度上界R9032<.171259，禁止重登记；R343更证明其固定对数极段没有共同相位g，约6e-12上界仍真，不能仅求值细化成精确零。R731有限分段解析真平整圆端限制不能靠升一次样条次数消掉。所有失败和SHA见本会话notes。

R1304两个精确宏幅赤道仅是局部输入；固定cos16肩在|ℓ|≤.4的K64/96/128误差4.26e-7/6.57e-9/1.14e-10，未闭。R1236、R351、R520等真闭精确小幅族没有可用宏幅区间下界；R1252含强盘但该盘逐点静止，不能借R1243另一角钟幅度。R1028的多窄关节在固定厚度下不会自动累成宏角。全局缺口见[GAPS](GAPS-Astra-larger-bbc97128-20261204.md)。

## 已冻结的整面比较与实际输出

[.64强闭比较图](notes/2026-12-04-bbc97128-constructive-path.md)已有源参及5个约2.15MB材料PLY，真实Gram.01367261，几何代理幅比.2058/厚比.1021未获全域证书。原固定形状K=1纬的内蕴角变说明需改形；世界位置交替投影只降RMS不降max。三次公开重放47173564540/47178122435/47181729442均取回核SHA，不重跑同一失败图。

[自由平极盘fine14](notes/2026-12-04-bbc97128-free-polar-comparison.md)：独立arc谱.1319686、δ/Dsample=.20113，镜对reach必要比.09980964。旧终端s18/s22分别arc谱约.029/.023，尚未补交的本地字节不得凭空重造；新云端卷帽程序不依赖这些本地文件。

[真实负帽/P](notes/2026-12-04-bbc97128-negative-cap-and-second-pole.md)的47185870890/artifact15766285222已由云runner回读全部JSON：R=.6,y0=2.5,P=C-.8nC，65/257标fullE3浮点下界.42998689/.43582919，必要D≥1.59619、曲率允许D≤2.25013。只是实际端组输入，未闭。

## 当前整图续行

[弱卷帽实际回执](notes/2026-12-04-bbc97128-actual-whole-body-continuation.md)：47192585677/artifact15768404408保baseline/.42/.512所有参数；.512密查arc谱.013003874、δ/Dsample=.19963256、κD12.1890、法弦上界/D=.08437，失败。真帽2jet误差≤2.83e-13。新的47194161338在原.42/.512上直接续行，真lifting W=.38、停径.08，额外采整个接合区并打印曲率峰位置。先核实际结果，再决定新的自由度，不重拟126MB原输入。

五标整球47192586492曾因空系数块索引dtype失败，已修np.intp。新版只有南真卷帽和五个真实标量点约束，撤中央反射及硬整帽，北极自由二次项；幅度软行用实际min{hypot(|a|-|b|,2h),hypot(|a|-|b|,p)}。47194161364三支为独立温和种、原弱baseline转移、原.42转移；保存完整cap宽/停径参数，训练/审计均采真collar。增加K/J时g仍在设计，不是固定g收敛。

[负帽闭桥三支实际回执](notes/2026-12-04-bbc97128-joint-endpoint-continuation.md)：47192585365的free/bent/matched都已返回，末谱.33935/3.41241/1.33761，均失败。free的真实sigma.04 checkpoint artifact15766784632/state_0.04000.npz被直接续用。新源修matched平种的90度材料剪切及过早弦差；两新支只到sigma.10/.30，用两端98个真实材料点的fullE3权重下界，同时开放末端15变量、去gauge/pole正则。沿用J7（不冒称J7→J8为嵌套）、K4→5。小matched0/.02只验修复。源码及workflow已保存，待实际云输出；不再强追sigma1单负帽。

两种算法的sample法弦半径都是reach上界，不能当下界；输出两端接缝近零不能代替全局同g。每获得一条真正结论即记录、普通推送。唯一当前主缺口仍是同一完整闭族的20%/10%与固定g全域精化；不断按实际输出改输入继续。


## 宽图已返、固定g与不同输入续行

[实际宽图与同g程序](notes/2026-12-04-bbc97128-wide-body-and-frozen-metric.md)：47194161338强artifact15767778908/wide.json已核SHA，真δ=.52、δ/Dsample=.20391981、κD9.92572、法弦上界/D≈.10078，但arc谱.01415744、support=.250149仍低于.1Dsample。旧曲率峰确在s=.0425的旧collar，改宽后已移至腰侧。新fixed-clock分支永用此同一文件定义g*（SHA71726662…），ABC三项与完整Jac，关闭gauge/fair、不随层更新g*；另独立自由设计/腰外鞍高支换输入。参平均g*可实现性未证。API核05b322f9a014d60751127b22b1237c3c4a64a0ae双README未变。

同宽输入另启[多纬材料整面](notes/2026-12-04-bbc97128-orbit-pool-scope.md)：去指定腰幅等式，仅保真实端条件；每步在≥97条实际纬上取fullE3八标与包含真帽的整图样径比，ratio.2007/55步。是g自由设计，Dsample下界和法弦upper的方向不变。负帽joint47194892084已返仍失败（soft/moderate谱.17016/.18771），不重细化这两坏图。API核8c136ae8cbbd68e501aa720f491013150ab8c936规则无差异。

新增[完整P=|X|²/2路线](notes/2026-12-04-bbc97128-whole-potential.md)：同wide整图先真角重采样，再显式选g=L²dt²+r²du²；P两jet用真卷帽非解析lift付，三镜闭S2依R1234发展。固定/设计各45步并独立161×192实际空间积分，报world ABC/帽口/环闭合；MA小不冒充world小，采样κ/support不冒充连续界。法管判据复用R1182/R342。API核0c48f24f13b06e44cebe75f2c6c42c1878a202e2双README未变。

[最新实返与续行](notes/2026-12-04-bbc97128-actual-clock-potential-returns.md)：47196206294 fixed谱.0526868（不收敛），design26谱.00909395但support.2370，saddle谱.05271/κD23.27；47196658352多纬最强仍腰，谱.013465/幅比.200475。47198806249 wholeP fixed/design实际world谱6.498/1.555、帽口.02775/.03978，皆失败。已启严格保原六jet嵌套、design26保像重标、orbit三真帽参数自由；P另用signed transport与这两份实际world逐点对照，核准后才把世界行放进LM。API核6d29c44fdbe6bc6a70db50b1b0e8c1ce92a83855根/topic规未变。

P的[世界目标已实核后接入](notes/2026-12-04-bbc97128-world-potential-objective.md)：47200867999 signed transport与原真实world峰6.498/1.555吻合，链Jac≤1.26e-9。新LM主残差是实际B/C及末cap三向frame，撤额外C³腰锁、精确保.52弦，design精确period根；fixed和design共读同一原NPZ efa7caff…，不重新制g。独立develop另报真实曲率/support及六帽jet。API核8a547e8d0799650fad3f62568299603b53958a92规则未变。

新增[完整图度量方向诊断](notes/2026-12-04-bbc97128-whole-metric-directions.md)，复用真实free-cap f943bb24…与design26 d2a6f0da…，每图只建一次纯度量Jac、两阻尼实际试步，并重审完整图/材料/κ/support/非局部弦；结果待返，L²预测不写成整域sup。终端21:14 UTC仍无可用环境，继续API；API核dc5dc65bd0b66791093ff28ceda3e1bcfdb26006双README无变。

[真柱腰新输入](notes/2026-12-04-bbc97128-cylindrical-waist-scope.md)只改strong wide的第一个完整径格成精确广义柱面，原有理γ和.52弦逐项保留，外肩885自由量续行85步；是新g设计。另Arb核原g+原平面测地腰的Gauss/主曲率必要界，未出实返前不登记为证毕。API核97835d048a68564fbb28999838f8cdb1ed05763a两README无差异。
