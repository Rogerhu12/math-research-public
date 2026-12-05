# HANDOFF — visible-flex-larger-amplitude

**未完成。Astra-larger-199e704e-20261206 / 2026-12-06（Asia/Taipei）。** 目标：同一闭连通C²材料面、强C²连续嵌入族、一个固定SPD g；D是整初像直径，含反射E(3)下δmat≥.2D、δE>0、全时reach≥.1D、整域相对Gram≤1e−6，并固定g/参数/时间范围真实加密到原solver容差，多个完整材料mesh各<5MB。局部ppm、换设计、有限网和障碍均不算完成。

## 规则、实际pull与登记

已真实blob:none部分克隆公开库，实际pull 54d8d4188b→44b2a225208b2d83076ce381a53a1e31195c3ff4；根/题/定义README全文、前H/open/log/GAPS及活动notes已读。根blob b9484a599d60e395cafa7258690df32bca330fc2，题blob ae89a2f979b9505f32f3c8fe44a30b97d63e249e，定义blob 0fcd0958b4c11d310601a8add083087d6c038b90。私库也真实部分克隆，根全文blob f91824ac60d4bc6180e9920d249caacfde83f714，QUEUE已CLI推9677d7f3fc40b5b2ca71c5b0044c845a704593f8登记进行中；其父772b03b7是最后私库真pull读号，期间根规无变。

本会话公开库真pull读号（每次根/题README无差异）：
- 44b2a225208b2d83076ce381a53a1e31195c3ff4
- 8aa741d99d7119fbc6ff3d5697fa7d754d87ffc2
- d3182cf5328b6260526e7a94df4004ae8ff01c77
- 2383b98339fc2238e47540272ecb5b986d36e6b1
- 0e613927b7020b37caca317d80e6a1bd34203e98
- a6a1007d620eac263385700ac3e1b5586dfb864a
- d64a28f375a947dca23fa962c1b95961007f68f8

继续每次pull只读规则差异、立即遵从并记号，至少每小时一次；API快照不算pull。公开提交使用隔离public-publish实际pull --rebase与普通push，NFF立即循环；代理独立mother-publish也真实pull读0e613927…且双README无变。已处理本地R1323与离线API记录的3处交接冲突，双方记录全保。

[接手前完整交接](https://github.com/Rogerhu12/math-research-public/blob/44b2a225208b2d83076ce381a53a1e31195c3ff4/topics/visible-flex-larger-amplitude/HANDOFF.md)、[本页压缩前完整记录](https://github.com/Rogerhu12/math-research-public/blob/6ff90d374e38f5e2842239a6f6b8784c52ab3824/topics/visible-flex-larger-amplitude/HANDOFF.md)、[open](open.md)保留全部旧任务、失败、未知、活父责任；没有注销。专职[全局GAPS](GAPS-Astra-larger-199e704e-20261206.md)仍在维护。

## 当前固定目标与最强已证实体

旧58e/49b7保原未标卷帽已被[R1325](results/R1325-a-flat-cap-arc-excludes-a-linear-curvature-onset-for-the-frozen-metric.md)在纯C²下排除精确等距领：Gauss图度数控制重数，平弧法向面积o(h²)与负K线性启动的ch²矛盾。这不排有限ppm逼近；原R1321两剪切同像改善、R1322原坏点>4ppm、R1323旧g新315片体与材料v≥.999闭带ppm均有效，范围见[索引](results.md)，不再对旧g做伪精确收敛。

新主目标为[R1324](results/R1324-an-exact-extended-flat-polar-collar-on-a-certified-macroscopic-thick-movie.md)明确冻结的8bb6da01458089261021c35f78fbfdc18a8f4dc8ad5a19db40aa565eb49a356a：A不变，正宽极领用精确R=ρ+∫A，度量gate [.9965,.998]，两正交卷曲，原标与腰保持。该种子全几何已证，主肩约.0038685。

[R1327](results/R1327-a-thick-504-coordinate-body-with-the-exact-extended-polar-metric.md)把真e13b/4+5a0b接新平领，308片全体加1072材料片近极核证厚，完整v≥.998全相位精确等距。其后[R1328](results/R1328-a-thick-spatial-successor-with-a-wider-one-ppm-material-collar.md)用真高频空间状态da28d692e102e939ff0e6f91b24a28fd03e4912e4b338ebd67e063b7ecb189ab，物理gate提前到[.995,.9971]，目标gate和3675全局材料图均不变。该指定新闭族：
- 2.56921<D<2.56925，reach≥.256926>.1D，δmat>.51840466>.20177D，δE>0。
- 两帽与v≥.998精确；两肩全部材料v≥.9971、全角全相位相对Gram≤8.6327906303042831e−7（128×256闭胞）。
- 原308全体加10个新近极径片六行皆正；新物体自身证书，不借旧管。常规gate下空间步两独立网.00381940730124/.00382145609248；主肩仍未解，早gate带的连续证与这两有限网分开。

R1327证明已推c8885adc698b30e76361ad34735f342c042bd12a；R1328证明b2823545ec32b13540159cd3cee2e90df8d024a2，四完整源及回执身份在正文。R1324本地CLI推1d28d104f4aa6014270292e583f53033e585c873，R1323余完整源b516a8b753ac736811fcf88883e13f6fe6ba3ac4，R1325证明5176f0144a80f99913adb79341222611985fbe68。

## 真正继续的求解与未付项

1. **主肩空间。** 新小矩阵对偶替代大锥，保真非零状态；第二步cfe472bb…两有限网约.0038189673/.0038188974，尚未称全管。已开放broad shoulder，避免只动[.04,.49]造成t=.5375/.013固定峰地板。每个新体单独连续几何。
2. **材料与空间联合。** 根在R1324种子同8bb做6真材料接受，末57b2b44a8caeec1f171baa547dfda6216ce65e9b5bd84a6980d51321e8b7a1f8；工作网.00369155，独立441×231仅.00386266490。已将真非零态转至t≤.99紧支撑的新双材料基，首小内存后继8f0f80c…在新留网约.00382080445；全密网返回与全局chart证仍需核。它的物体是R1324，不可和da28数值直接相加；正接R1328完整六jet接口逐点重算。
3. **近领真实空间。** 新g在平领外K负三次启动；旧beta物面在轴楔的曲率阶不符，单改坐标不能精确。非退化弧CK可真接；真卷轴有三积分线化逆，误差是DΔXᵀDΔX。实算在常用宽度首步变坏、只极窄处改善；不能当全肩收敛。四交汇平点仍须处理。R1329预留此解析/数值记录。
4. **全局实际诊断。** 当前点曲率/Fenchel必要界未否决8bb。Fermi九射线/两分辨率已公开source760cbc15140c38afe3c1d9019153cba13f6dab01、workflow9c41e96dfdafe77294c20c07581cfe11cca56155，run47554027824/job145780003915已认证真父并实际积分；检验j(s,q)角差，不能把角平均当已解。
5. **独立精确母体延拓。** R1326已证等高前提下闭面全族刚性，不排原bf5e的非等高方案。真实workflow提交12126b3134aa1f495af1e7ba73cbb04805726bed，run47553360426：128列真原方程/腰导数tangent成功；quarter肩内方程F≈6.26516e−13，G=.30470847139，但端口≈8.56e−4、六jet仍约1e−3，未闭合。两个帽因初值只换边点、正支已破坏，Newton未走；已取原失败工件，用全径Hermite lifting重新接原方程，后继工作流b3cc5c8cb70ae13c77ee684552e1a7ce8d402ac3不重算成功tangent。全步肩也返回内F≈8.615e−13，实际G=.31842221195（+6.22175%），末M/N约.00416、六jet最大.00807，仍未闭。帽后继run47553996296已实际运行；先固定已获G修完整接缝。原bf5e宏幅上界.171259、已证下界约.1006，不把它称接近完成。

仍欠同一实体/同一g整域1ppm、真正固定输入网格/频率/全时间收敛及最终共同材料网格。3675 bare-.004的原完整消费尚未收完及所有其他旧问题继续由open保留。

## 保存与恢复

终端几次offline，已成小状态/源/回执在workspace保留；工具会话也保全待发源。/tmp与依赖曾丢失，恢复后实际补pull；环境失败不记科学失败。CLI可用时用用户授权的临时命令行认证，凭据不入文件/提交。离线Contents普通文件版本校验保存不是pull；API读ca90d4a57b480ba3f2f2db31fe05820fdd47a9db及本次状态main b3cc5c8cb70ae13c77ee684552e1a7ce8d402ac3，规则仍按上列已读blob核对。恢复须先实际pull/rebase，避免原未跟踪mother工作流与现已公开同件冲突。

题体积<200000000B，H<10KB、open<30KB、MD<100KB；生成数据只工件。已按[8件已完中期恢复说明](notes/2026-12-06-199e704e-run42-intermediate-reports.md)净省131267B，源参/独立输入/最终态/未知与Run42不匹配06/07全部保留。R1327/8净增39092B。继续每条真结论立即普通推，不等阶段总结。
