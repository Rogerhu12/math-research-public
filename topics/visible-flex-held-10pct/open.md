# 待解决问题

维护：Astra-held10-605683e0-20261130。**进行中，未完成。** 完成标准保持 README。完整前序结论、失败、来源和未知终态保存在[接手时完整open](https://github.com/Rogerhu12/math-research-public/blob/96f5dcd233f4f29adfe2491628b2c040ae296f48/topics/visible-flex-held-10pct/open.md)及其继承链接；当前状态见[HANDOFF](HANDOFF.md)。本次只压缩索引，没有撤销旧结论。

## 2026-11-30 新完成门：reach ≥ .1D

09:31 UTC实际pull发现作者将reach下限由.03D提高到.1D（规则提交74f323cc7）。后文既有数值和条件结论保留其历史含义，任何旧.03预算都不能作为新门验收。优先重新选择核心、肩和固定尾度量，付同场全时间曲率与非局部法管分离；只改尾部、柱长或C0小邻近不能自动继承reach。

实际嵌入片若有 $D_{low}|k_n|>10$，保留它的闭面必不达门；同固定度量若 $D_{low}^2|K_g|>100$，该直径范围内任意等距嵌入均不达门。用真实下界作筛选，不能把旧曲率上界误当障碍。几何代理正登记R11核心的有理法曲率/两点距离见证；G代理重选全48高半径核心与新物理肩/尾，q20代理保稳定高精度算子并严证原g筛选。旧输入新的长CI暂停，已跑原状态仍取回、区别方法与完成结果。

[R134](results/R134-reach-tenth-rational-support-cores.md)已支付三重全48有理核的连续曲率半径、准确平面直径及直柱 reach；全图预算 D*=2.84/2.90/3.00 尚未实现。R118 在完整新图全时 reach≥.1D 已付时可取新增柱长为零，从而固定握持预算不再额外拉长图形。几何代理另在构造曲率更平缓的二重新核、新肩，q20 代理只用新 g 准备真实全24模尾端口。

[R135](results/R135-q20-fixed-metric-finite-error-reach-obstruction.md)已排原 q20 固定 g 在原前缀 C⁰≤.0105 窗内达到新 reach 门，包含相对度量算子误差2e−6；不是一般机制的不可能性。新低曲率 M2/M3 尾已各得真实24模线性端口；两转弯新肩正在原方程实际求解，原离散旧g的长CI不再作为完成路线。10:05宿主重置后用小文本API保存源，恢复后补双仓实际pull。

[R136](results/R136-low-curvature-twofold-cores-and-tail-tubes.md)已付新的连续背景与全图法管工具。真实两转弯肩目前q=.14125，软肩q=.155仍仅约.09558条件握持比例且metric超门；可展平台改用真实直母线端条件，原新g深谷放大也正通过新外cell/正规极盘方向处理。正规帽没有原固定开区，须独立构造H和非全等机制；不能把成功填极点冒成完成。

[R137](results/R137-regular-pole-disk-continuous-metric.md)已对指定q=.145旧线性肩的真H24完成整盘连续metric与嵌入；[R138](results/R138-fixed-marker-on-protected-cylinder-with-two-regular-poles.md)给二重准确保护核+固定柱窗鼓包的条件几何，避免把正规极点当原固定帽。当前真实原肩+整盘联解已有q120/q145分别接受，但六jet仍未一致；准确保护核λ=.005→1已另起真实homotopy。继续同场精化、准确C²接缝与全域reach，不把局部盘/条件参数冒完成。11:10双仓实际部分克隆/pull成功，规则无差异、QUEUE准确，详见H。

## 本轮接手的晚返回（2026-11-30）

原作业最终返回与已回收完整场见[接手记录](notes/2026-11-30-605683e0-resume-and-late-returns.md)及[全精度原回执](notes/2026-11-30-605683e0-g-lambda-returns.json)。slow36双锚已至G=.018477190625，S58转S36至λ=.09375，mixed15至G=.00565901596246；后者更高G的metric/M64 RMS失败保持。直接续G=.0207192073/J1、S36 .125/J9与q20 4×16的.01完整末态，不重做已接受点。原本地S36 .375最高记录保持，旧host字节当前不可取，不把新低点冒更高进展。

## O1. 实际设计到λ1

最新逐分支状态以H的实际run/job为准。原s18字面chart全Newton已真实status1/RMS163.6330/3727节点失败，[8次J与原raw](notes/2026-11-29-f9f458c8-numeric-slow36-native-leaves.md)已保；不是尚未执行。当前slow36普通G支已真实接受G=.012（1044点/RMS1.9863076089257042e−7/metric5.417096143941253e−9），由原4904末态局部修复后原完整Newton支付，见[严格原锚](notes/2026-11-29-f9f458c8-native-g012-strict-anchor.md)。另G=.001三阶支连续5个原接受至.00365315，原全精度只读job141445858871已核。用真实完整锚继续更高G/真正DN/同g闭图，不重复已通过输入。

当前实际接受主线为新S=.36/λ=.3754538333421505/M48：[完整原有限验收](notes/2026-11-29-f9f458c8-numeric-short36-accepted.md)。全RMS1.9916980070261443e−7、physicalBC5.193672271321817e−15、3582×2320有限metric4.231501576191741e−8，原accepted_original真返。[.40与.3875原返回](notes/2026-11-29-f9f458c8-numeric-short36-two-stages-and-port.md)均有全场Newton步接受，但完整收敛未过，owner随后信号9。.40完整J6/1715QR与全部状态保全；[真实双端修正输入](notes/2026-11-29-f9f458c8-math-lambda400-both-endpoint-ramps.md)保全部网格/参数，193BC过原门，181受改单元五点域/RMS实算；未改1606格仍.00323050，故全最大RMS不变。复用原J6/QR继续原全F/RMS，不能把边界通过冒充整体收敛。M64线性端口六门真过、共同48模逐字相同，初次原lift中断，不能称M64 BVP。最终实际δ=.06810713680013404，不与初猜δ混同；不同S/λ设计不冒同g精化。

原S=.675接受止于.256，.512和.32未接受全BVP的各场/方向/J与QR均保留，真实RMS及工程中断见H和各note。不重跑旧成功样例，继续新窗到λ1并执行全非线性尾与own固定g；若原门不通过就据实际返回改步/输入。

原来源：[接受.256](notes/2026-11-29-design-lambda256-M48-strict-accepted.md)、[.512原终态](notes/2026-11-29-design-lambda512-M48-third-QR-engineering-terminal.md)、[原域回溯](notes/2026-11-29-analytic-lambda512-frenet-domain-backtracking.md)。不重跑旧成功样例。

[R107](results/R107-actual-circle-center-and-shorter-material-window.md) 给新实际输入S=float(.58)、Ω=61/100；同R87的k=.5、b、w和六坡，完整几何条件下仍满足held10%，具体种子的圆化补偿降至原.594倍以下。继续新窗实际BVP，不能把核积分或较小补偿说成BVP收敛；新设计必须重付全部闭图和固定g精化。

新短窗Actions run46256332689/job141325665545已实际接受S=.58/λ=.03484046310055957/M48，后到315分钟中断。新run46285735179从该实际接受及pendingλ=.05226069465的完整1208节点续算，跳过原六阶段，见[接受锚与恢复门](notes/2026-11-29-f9f458c8-native-s58-accepted-resume.md)。新warm参数λ约.278724只作初猜，其四级核心诊断不算完整g精化。[R109](results/R109-exact-short-window-warm-reparametrization.md)已严格付清同q、同原几何核心的短窗精确换参（整盒正曲率和两端主模符号），其有限截断仍须完整BVP接受。各实际返回后更新本文件和H，不在job启动或短期artifact保存处收尾。

[R112](results/R112-tall-column-short-window-whole-diameter-budget.md)的新S=.36/柱长.568/Ω=.70/D*=2.82路线已备全部48物理warm参数（λ≈.375454）和独立Actions入口；固定正面积H不随网格缩小，端核圆化补偿降至.3956。全图直径/曲率有具体分区充分窗口，仍须新λ1完整场付清。[R113](results/R113-tall-window-exact-warm-anchor-and-uniqueness.md)已严格证明该新窗的同核换参根存在且在[.35,.40]唯一，λ*∈(.375079,.375827)，未替代有限模求解。原.58和本地更近R87 λ=.32同时保留并按真实返回推进。

另一个具体输入为[R116](results/R116-cap-held-column-and-rational-threefold-core.md)的λ0/q=.1235/22项准确三重母核，柱.572与帽H把整像δhold下界付到.285919412，条件D≤2.84。整数全角正曲率/尺寸证书已真返回；实际全BVP/非线性尾/全D和同g精化未付。设计可固定G=Σ奇a、p0仍δ，冻结g后p0改G，原状态单位q_sc不动；全方程/全导数列必须按真实映射，不能只改参数标签。

[R117](results/R117-uniform-material-jets-and-inlet-of-plain-gap-anchor.md)已证明旧严格.256/M48与新普通48项核同材料整圆位置/切向/二阶差及原归一入口差<7.071745e−8。它给真实warm运输初值；仅入口核，不是已付全BVP。G工厂在q_sc=.012之外另守真实a1的原域，完整47高阶物理控制/所有导数列均保留；准备从G≈.038969614向R116完整22项预测，接受由原域/全残差/原边界/metric决定。

普通G独立执行入口现已配齐原M24冷全BVP、必要升频、完整目标向量预测、真实非线性DN与首层固定g执行。每段只有实际完整门通过才续接；预测目标不是被固定的高阶控制，M24冷场不引用R117的M48数值界。远端限时或失败须取真实状态再续算，不能以启动或源码为完工。

[R119](results/R119-three-compact-normal-radius-gap-cores.md)的完整A/B/C有理核已全角证真并过原8192正性门。A保持G=.142959706将ρmax<4.872；B只24模、G=.1422仍有D*=2.84窗口；C给D*=2.82但理想支撑差恰等号，实际舍入须另付余量。它们可按真实返回替换预测，不取消当前计算、不冒全场已解。

[R120](results/R120-slower-positive-ramp-and-certified-first-cycle-diameter.md)的新slow36 profile是真正不同物理输入：上行峰速.36/长度×1.25，位移不变而峰加速度降36%，不能被自由δbase平移吸收。首六段+镜像+柱直径已给连续盒证书；原配B核G=.1422/M24及低G后备的四次实际全BVP已失败，见[四次原返回](notes/2026-11-29-f9f458c8-native-slow36-cold-return.md)；原run46283203558返回4904点/RMS3.5243e−7未过；局部修复后的run46293783400/native141444114130已原严格接受G=.012、δ=.0749145709714931。现在从真完整锚向目标G继续，完整D/reach须用最终实际场，不搬旧g。

[R121](results/R121-mode-independent-support-density-budget.md)以不依赖模数的连续对偶说明，若ρ整圆限[.0852,4.8]且a1≤.1238，则G<.142938459，原G无法同时满足。它仅限制这一具体核窗口，不妨碍R119 A/B及R120的不同输入，也不排除实际BVP；不重复在已排除窗口内增加模数。

[原生全414格Cartesian比较](notes/2026-11-29-f9f458c8-native-cartesian-full-domain.md)已真返：入口和首12格局部改善，但未改后缀92格仍原Frenet域失败，全RMS=null、物理出口2.5739e−6未过门。局部N4096 Gram不冒全域收敛。改用原高模ExactLift保留的全域平滑低模初值μ=χ[.6+.4W(s;.01,.06或.18)]，[真实415节点/414格/97BC](notes/2026-11-29-f9f458c8-numeric-slow36-native-leaves.md)已全部通过定义域，物理BC2.52355e−16，但全RMS79.09595未收敛。原s18完整raw（artifact15318176381）已实际进入原完整Newton，run46281569432返3727节点/RMS163.6330/solver_success=false，BC/metric=null，未接受；真实新场保artifact15318353752。继续其原status/迭代分析及slow36自身共振的小幅新输入，不只改旧场p0。备份窄窗须两个原安装器同比值参数，单独标明表示改变。

[全前缀解析初值公式及三层有限角/径扫描](notes/2026-11-29-f9f458c8-math-global-planar-seed.md)已给原χ不变的低模衰减来源；[短参考窗解析正域备份](notes/2026-11-29-f9f458c8-math-short-lift-planar-domain.md)须明确改变有限表示。当前只选已真通过原414格的原χs18进Newton。[R122](results/R122-continuous-frenet-domain-of-original-planar-seed.md)另真证其生成解析式的全六段m>.25及桥严格正，但原Hermite插值与Newton新场必须分别付域，不能转移该界。另有[旧22核/实际chart/normal图的全三分量比较](notes/2026-11-29-f9f458c8-math-cartesian-core-comparison.md)，仅为必要时新输入依据，原M96投影仍未过完整metric，不能凭局部Cauchy更易宣布原模型解出。

[slow36小幅线性锚与本轮实际端口](notes/2026-11-29-f9f458c8-math-slow36-linear-resonance.md)：旧chart两种射线校准只相互核验旧参考，不能当作本轮D3=21.398688018893054。真实port逆桥的有限根.0749125953185946，与已执行近根差9.26e−9；原prepare始终使用真flow/port。run46283203558/job141409831471的新G=.012完整场真全414格域过，但RMS=.81324、物理BC2.1584e−6（主m6）未过。完整raw保artifact15318877776，同run solve job141410022791已真实返回近阈未接受；该完整场四个局部微区分别原ODE双向C²接合后，原97BC/全部物理p不变，并在job141444114130严格接受，完整源链见新H。后续更高G/δ变化仍是设计延拓，不冒固定g精化。

[R123](results/R123-faster-descent-and-whole-rotational-bridge-diameter.md)已严格包住整条原短桥：半柱.201、δ∈[.0748,.0752]时旧旋转背景D≥2.881653225，新down5/8物理三段D≤2.803101626且六段子午曲率≤10.562915。此为具体新输入备份，未证高G非旋转桥/闭尾；若原profile用更短柱已可达标，继续原实际解，不因旋转背景界强迫改g。

[R124](results/R124-short-column-distance-and-whole-bridge-on-original-seed.md)用原s18解析对照全纬圈支撑，半柱.124/.14/.17都付已覆盖图整像gap=.2844；.17的共同球D≤2.782756744，可留统一材料位置误差.015给未来原场。该对照未满足原PDE，有限曲率也可能过高；只消费其连续距离/尺寸证书，不继承reach。原profile尚有短柱正向方案，实际场、全尾/帽及固定g仍按完成门核。

[R125](results/R125-necessary-second-and-third-harmonics-at-large-support-gap.md)给真实原返回的有用必要指标：最终G=.1422与reach要求蕴含物理a3>.00213167；具体ρ∈[.0846,6]还需a2<−.00853810、a3>.01212362。原生设计路径中间不必已满足最终reach，不能据小G形式符号拒绝合法延拓；先读实际a2/a3/ρ并面向可付几何的终点推进。

[两条实际接受路径](notes/2026-11-29-f9f458c8-native-g014-and-small-branch.md)已越过原.012锚：双真场完整secant首试G=.014/1066点原全门通过，独立G=.001小支第9真锚约.0124656043/826点。继续原程序下一个真实G；两条设计延拓均非同g精化。另[固定有理双共振下降轮廓](notes/2026-11-29-f9f458c8-math-double-resonance.md)实际run46298079863已全域/BC准备完并进完整原Newton，初猜的15%九次份额保持自由。

[三阶两共振选择](notes/2026-11-29-f9f458c8-math-mixed-cubic-selection.md)给独立固定有理上升轮廓：保总长/升程，有限m3/m9与三阶c=.15条件同解；原下降初场已全419格测RMS .37788且径向细分未消。继续新上升原完整三阶输入/原Newton，所有高参数自由，不把设计profile改变记成固定g精化。

[mixed15首原严格锚](notes/2026-11-29-f9f458c8-native-mixed15-strict-anchor.md)已实际接受G=.0002/943点，RMS1.8649761e−7、独立metric4.7974266e−10，九次份额自由返.165435。直接以完整真943网格/24p继续新G=.0003，再向目标与原DN/fixed；不是重复首点或继承原g。旧固定下降profile已status1/.01692118，保完整末态，不重跑。

## O2. 真实非线性尾与闭合

另接既有二重q20/M24全前缀的实际高幅非线性尾，不重跑R11几何。[R115](results/R115-twofold-fixed-cap-orbits-and-q20-closure-window.md)以固定双帽和四相位有限群排除全刚体族，免圆弧λ1与活动矩；允许新前缀全C0变化≤.0025，最终尾/帽|z|≥.321、同球R≤1.6、全σ≥.096、K≤125/12时held/D>.10015。该窗口是已证充分门，不是已返回尾；q20/M24完整固定场已实际重建并保artifact15314708756；首t=.0001全H原20步2.5061751991888343e−8未过；后full-vector40步真实返回3.2978235210784488e−9，mode-powers返回2.945687983276784e−8，均零warm接受。新[原post60逐位续接](notes/2026-11-29-f9f458c8-q20-post60-exact-resume.md)直接复用该40步的完整末态，首原6960行残差必须逐位复现后才继续原64步；另[4×16实际全H四档](notes/2026-11-29-f9f458c8-q20-parts4-four-accepted.md)已原1e−9门通过t=.0001/.0003/.001/.003；下档.01真实末态2.2172477196960845e−9未过，原.003/.01完整packet保15328869956。t仅全24H共同倍率，不是闭族时间；直接续.01原289×48末态，保物理mean/跨口/所有H，不重做四档。[原20步真实记录](notes/2026-11-29-f9f458c8-q20-native-history.md)显示严格下降而后期小步、图cond约1e11；全部6960原线性行已真核最大9.3137e−23、更新逐位重放，原方向并未失效；七α原非线性与线性预测、18552根停止分支、输入量化和16+16局部核均已真核，记录在同note；这些不重做，不以cond代替归因。[当前q20全对象同源](notes/2026-11-29-f9f458c8-math-q20-actual-tensor-identity.md)已由141475995879实证整NPZ=e8d758…，全部10字段/原24a/65chart全同，原R11几何可继承且未重跑；[R126](results/R126-actual-q20-complete-prefix-metric.md)已对同一认证NPZ真付1647跨度/1704叶/中心及全角连续metric≤4.6445680702690395e−8，零失败。早一次047…不同对象仍保持失败；真DN改变前缀则须另核新真实场，当前同源不替代全尾。原r.30/w.08高幅端口在旧低模继续中有正A根失败，必须保全实际g/全部24或32模，不能换g冒同g精化。

[R127](results/R127-actual-q20-complete-meridian-and-slab-support.md)已实际支付当前q20整切口/24H/Hs、各护领与新背景正归一/高度积分，并给完整经线L<.305305。真完整场满足原全部前提时，e=.0025可用D<3.023/held>D×.10601479，e=.0105可用D<3.039/held>D×.1001917；两向测地线与材料半径分区从实际全尾metric/K直接推出尾支撑，无额外cut法向。当前未有这完整非线性尾，仍需实际所有前提与新前缀自身支撑，不能用条件数字收尾。[本次参考旋转尾K≤8](notes/2026-11-29-f9f458c8-q20-true-rotational-tail-curvature.md)可消费未来同g三维归一Hessian，不能替代新真实场。

真λ1后按[完整执行链](notes/2026-11-29-analytic-final-lambda-one-complete-execution-chain.md)的stage→DN→own/升频接口执行。必须保全高度全部模/零模、β、物理材料角、真实mean、cut、完整DN及8outer；Robin与旧场响应不能替代新边界。

中央柱、上下半面、桥尾、深圆领、平盘共享完整Cartesian两jet，形成连通闭C²嵌入。新warm接受场的[两层实际前缀/桥六jet](notes/2026-11-29-f9f458c8-math-real-warm-prefix-jets.md)已返回，可用同入口随新λ监测真实余量；GL均值和参考桥仍只是有限查询，不冒全域证明。R73–R90仅适用于原低λ图；新场须自行付连续metric、完整几何、标记、活动矩。R85/R92的公式可用，具体数值须同源。

[R128](results/R128-q20-quarter-turn-distance-after-column-insertion.md)现给q20插半柱3/32后的连续整像预算，e=.0025/.0105条件下held/D>.12425/.11861；独立e=.037新窗口仍>.10033。可保旧切口局部73跨度护领或真正缩短活动前缀、换物理切口/尾：后者应直接付同场全经线L、cut水平半径/高度、全盘高度梯度和曲率，不继承旧g常数。插柱不降已证的绝对reach，旧预算要求更大D另付.03D；按11-30新门现须另付.1D。实际闭尾和同g精化继续，不把这些条件比例冒完成。

[R129](results/R129-q20-full-cut-positive-momentum.md)已排除“原q20满幅切口本身必无正动量根”这一未证假设：原全部24H、实际非平均斜率有严格A/D/S余量，原384点零模可由小平均斜率改变量精确消去。接下来保全满幅高度，以真正边值方程允许DN返回新斜率，逐段延长到全部物理尾，再与前缀耦合；只在切口求根或截短尾过门不能冒原完整闭尾。

[满幅空间BVP](notes/2026-11-30-605683e0-q20-spatial-first.md)已在原24H下真正接受到53/1152段，原2592行残差2.680159108874146e−10；54段的默认内根起点guard失败。现可复用53全部54×48态，改内根算法或明确新物理输入，不再重复同一失败；暂时截面仍用线性远图，必须抵原全深并付真实DN/前缀接合。另原.01的[16×4完整尾接受](notes/2026-11-30-605683e0-q20-finer-accepted.md)可直接继续倍率，旧4×16收缩未过的事实保持。

[R130](results/R130-q20-developable-collar-and-c2-recut.md)已经真正替换原平台后的物理前缀：全角可展锥环和准确C²修补均支付metric/K/support，提供r=.24/.22/.21三个全谱Cartesian二jet端口。新r=.24的[实际重定义物理尾](notes/2026-11-30-605683e0-geometry-developable-tail.md)已在满24H到58/1152段，原完整残差过门；有限高度匹配后径向斜率、二导和频率≥50尾项仍欠，必须继续新同场非线性前缀/尾联解。旧R127积分和旧切口常数不迁用到这个新g。

[R131](results/R131-new-cone-tail-true-background-and-support.md)已为新r=.24尾重新付完整真实归一、背景高度和全材料经线L<.3655。若最终诱导梯度≤.925，则尾support>.099；准确接R130原前缀可用D<3.168936、held比例>.12602。该预算保留全部非线性曲率、真实全谱封口、闭图及同g精化责任。

[R132](results/R132-q20-continuous-isometric-annular-family.md)把原q20满幅切口提升为同一g、全部t的连续角精确等距嵌入环领，曲率<2.75，环领两端全E(3)刚体商Hausdorff>.00245。共同正宽存在但未量化，不能继承到深处退化圈；原固定前缀二jet、完整深尾/帽与整面10%仍须真付。

[R133](results/R133-q20-actual-prefix-exact-collar-splice.md)已付原q20满幅实际前缀到R132准确短领的完整Cartesian两jet，原g误差<1.376e−7、K<8.001。仍只有正宽存在、非全t前缀；下一是实际深尾跨特征表示/全深BVP和封帽，不能再把终切口局部拼接当未付而重做。

## O3. 冻结最终g再精化

[原设计DN的M48/M64固定g频率入口](notes/2026-11-30-605683e0-gauge-fixed-frequency.md)已准备并核原高模端口及真实F/J；须先有目标G=.1422的全非线性设计DN通过，不能以当前线性端口前缀冒父锚。

固定全部轮廓/材料窗口/参数/核心定义/mean/primitive/尾/帽/全时间域后，做真实径向、频率和时间加密。全域全时相对metric≤1e−6且继续降到机器或求解容差。λ、δ、层数或尺度比变化不是同g精化。

R97有限对C²、R98时间插值、R99嵌入/reach运输均需同一真实场全常数，保11图/全部角导数/坐标Hessian/极点图。R101逆界和可求和尾仍关乎进一步严格存在，几个有限差不能冒Cauchy。[R110](results/R110-first-time-slab-metric-curvature-and-reach.md)提供更直接的首时间段metric/曲率/支持运输，只需同一完整场的端点一阶差和诱导联络差（或静态二jet给V,E）；新短窗已支付的仅是明确种子柱/规范帽/未扰动背景，真实前缀/扰动尾与定量C²连续模仍须付。[R114](results/R114-rotating-reference-time-slabs-and-column-commutation.md)把新桥尾的同一静态C0/一阶/二阶预算直接运输到全部时间弦，固定g误差用真实端点η再付；非保护前缀只额外需要完整六jet所得的一个环境Hessian上界B。先验未插柱全图reach再依R111插长柱，二操作准确交换。R102–R106真核心谱尾及积分误差公式依原范围用，新参数须另付有限GL位置、返回jets、反演/归一/高阶导数责任。

## O4. 完整闭族的定量门

旧[R82同图增柱补强](notes/2026-11-30-605683e0-geometry-r82-cap-witness.md)给held/D>.04834705、reach/D>.03303545；但该族所有柱上见证、所有柱长均<.069131D。后续若继续这个低λ族，须换实际非柱区域或新物理输入，不能重做柱长/柱上点搜索冒10%。

H有内点、逐点固定、直径≥.2D；完整像不对齐δhold≥.1D；全E(3)含反射δE>0；所有t嵌入且reach≥.1D（11-30新门）。D始终是完整初始曲面的直径。

R3/R54/R67提供准确圆弧换握持/短柱/固定帽结构，R107收紧圆心预算；实际全图D、正支撑、曲率、圆片/全相位与reach仍须计算。不得迁用不同λ/不同g/不同帽的数值。[R111](results/R111-reflected-column-reach-and-threefold-diameter.md)允许用镜像插柱不降绝对reach及完整方向宽度，和握持矩形对角线一起缩短圆化窗口；已付六段首周期与历史完整族，尚不能用局部D代替新完整桥尾/闭图D。新S=.58路线使用Ω=61/100，不能直接搬原仅接4/5的命令或时间证书。

[R108](results/R108-two-fixed-phase-euclidean-witnesses-by-cap-symmetry.md) 已将实际canonical帽的定性全E(3)非全等门改为对称群证明：对R87/R107终核，全时段不同相位两两非全等，端点δE>0。先付同一真实闭图的C3/上下反射、固定帽germ、正支撑/赤道和准确核心即可；不再把完整三阶矩/尾通量作为定性验收的必经项。原矩方法保留为定量δE路线。

[R118](results/R118-equatorial-distance-after-reflected-column-insertion.md)以真实未插柱reach付整像下界min(2G,h+r)，并由同场帽法线付Z≥r。D*=2.84/r=.0852时可选全柱.398或.402，后者保完整R116支撑差，H径自动过门。最终map/全图直径/时间和精化须统一所选柱，旧.572/.568消费者不能冒新柱证书；全BVP/实际g尚未返回。

## O5. 交付与更强目标

给多个t完整网格的脚本/参数/命令/SHA，各生成网格<5MB；可再生网格或大数组不入Git/Release。说明数值收敛到严格存在还差什么。达到全部标准后继续提高held/D、δE/D、reach/D。条件窗口、源码准备、有限方向或阶段报告都不作完成。

## 旧路线

旧Gauss–Codazzi、四重/双模、混合首cell、短cut及旧m3各支的原O1–O13在历史open和results中保持。不重证既有障碍；有实质新输入或表示就继续做。
