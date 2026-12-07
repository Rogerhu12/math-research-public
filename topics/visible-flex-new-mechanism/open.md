# OPEN：完整共同度量闭族仍未完成

## 必须完成的整体命题

构造连通闭材料面M、固定g及空间C²连续的C²嵌入族F_t。整个M×[0,1]相对Gram谱误≤1e−6，并在g、所有参数与时段固定后继续精化至solver／机器容差；全t reach≥.1D(F0)，同一t满足δmat≥.3D(F0)、δE>0；完整可复现脚本及若干<5MB真网。初始厚闭体、局部g、标点窗和宏门分别通过，均不替代整族。

初始形状、初g、补帽、genus都可选。构造候选期间自由初g；找到候选后才固定它精化。全时厚度只相对**初始**D0，不另强加每时刻Dt≤D0。任一有限空间的失败不是全类否证。旧已登记结论不重算；每个新结论即推，并保持HANDOFF里的真实run、工件和规则已读SHA。

## A. root：完整非凸载体的真实F／球图Q／径λ联合

### 已有整体几何

[完整非凸球](results/R940-an-entire-nonconvex-racetrack-sphere-has-equal-long-mirror-meridians-and-a-continuous-normal-radius-above-one-tenth-of-its-diameter.md)已通过全高度正卷积修复。真实V290050/F580096，原生成47823196877、连续证47824581336给裸reach≥.944、D<9.4190、固定材料钟4.00的宏>2.90336。完整装件引理保径2.08/深.055凹片后的reach≥.943。两镜经线等长不等于有S¹共同度量。

[精确联合方程与伴随](results/R940-the-complete-static-carrier-metric-has-an-exact-joint-physical-coordinate-and-radial-density-differential.md)求F*e=λ(q_y)q*g_round，只锁完整平柱硬带。实际物形和球坐标全XYZ自由，不强迫软横截面凸或两镜轴不动。最终g*=λg_round固定后，辅助图q可继续改，物理嵌入须用F∘q⁻¹并验证真整体可逆。

### 已完成的实际新结果

[首轮三步](notes/2026-12-07-three-joint-updates-on-the-complete-nonconvex-carrier-do-not-yet-give-a-rotational-metric.md)47824637171接受3真实更新，均恢复全290k几何；但真实H相对g误由3377.94升到9988.98。当前均值目标下降不能替代真实相对误。第四方向在12次二分下均无held下降，非驻点/no-go。

[真实帽角球图](notes/2026-12-07-the-actual-cap-angle-produces-a-positive-whole-sphere-chart-but-not-a-low-strain-metric.md)47829646317给全580096面正向／次数1、hard六迹不变，改变的仅是自由球图初值；真实g误19592.90，没有改善。旧物理三步绝未重跑。

[非饱和SPD对数残差与完整伴随](results/R940-an-unsaturated-log-metric-residual-has-an-exact-joint-physical-coordinate-and-radial-adjoint.md)同时求导目标逆平方根、矩阵log、物理切向、球图及自由λ，含重根。它是新求解核，不是存在性。

### 当前执行

唯一 **47833071480/J146676741101**，触bdae2512，恢复已存三步C并逐项核held六迹。更换帽图，保原小坐标校正，统一完整物理面积权；ADMM查原、对偶两残差，固定零中心阻尼；每次接受仍检查全290k真实g／κ／两号球／两径／球图。不要重触原作业，等原完成回执；若失败，改变实际输入或数学表示继续，不能把预算终点当研究终点。

## B. global：真正不同的Γ、完整正宽肩与两极之间的中环

旧Γ的长强恒曲率弧被第一K≤0肩的特征域／中央直径约束卡住；该限制量词已明确，不能推广成全部闭面不可能。

真正新Γ把强角改成θ=s−.08s(1−(s/sp0)²)^6，保弱半径300的6.20座与材料钟4.00。已从可靠host原生核实最初3294f7c7没有任何run。新47833682500已实际产生κ、κ_s、两固定径度量表及两个完整真球冠六迹。原FFT在v=.315失真实k正性，不冒出口。当前唯一e2ec6fe8改用单调特征转运及真实整框更新，复用已完成的密度／极／角数据。

这里必须完成的是**整个全周正宽Cauchy肩→退K平口→完整中环→两个真正极**的物理接合与同一g。定性小退肩存在、轴上形式jet、两侧独立厚度、球冠小自由度都不能代替中环。帽可以使用严格保持其内g的非轴对称Weyl控制，其完整Dirichlet-to-Neumann二迹要实际支付，不能指定任意自由边。

## C. exact：明确解析厚初球＋近直径材料标，释放初g的整族

[选定34355中心解析球](results/R940-a-selected-analytic-34355-center-entropy-sphere-has-a-certified-normal-graph-reach-above-0_43571-and-diameter-below-4_346153.md)固定ε=2⁻²⁷，是原sharp球0..1e−6法图中的一个明确解析零面分支；reach>.435712、D0<4.346153，拓扑、真实g/II来自同一世界函数。它不保持原Enneper hard盘，不混用原相对光顺g。

实际47832775579已解决该ε下的数值投影，7242/7242真初面全收，level3.8e−16。原固定此任意初g、末弦1.27的whole bend只是初猜；后续 **47833116011** 的220真全自由后续步仍g3.21836/κ10.28386，已经退役，不续相同预算。

新的 **47834533362** 在同一厚球上选择接近真正直径的材标：初弦4.3448257633。30次正规最近投影小映射给1051真实六迹、全像仍是已证厚球；末弦1.719659、有限宏1.3125832，g误122.99。它只作几何可行的全域初猜，不计可见变形或共同g。

当前下一真正输入同时放开t=0全XYZ和所有时间物形。可用缩放自由固定Dbar=4.346153、r=.1Dbar，初D0≤Dbar且初弦−末弦≥.6Dbar；两初点、两末点都由当前同一物理场重算，其他Dt不封顶。用非饱和度量核，避免当前均值残差把压缩饱和为−1。找到候选后才固定所选g和参数作全空间／全时精化。恒像材料映射的δE=0，最终必须实际改变像并验证δE>0。

## D. cap：停止任意初g的无结构GN，寻找可执行的完整柔性结构

[旧短相窗口及后来的排除](results/R940-two-independent-cap-marks-open-a-macroscopic-short-phase-window-on-the-certified-Enneper-sphere.md)已证明一个关键区别：旧七时两自由点的全部连续hard法球都过，仍可由未指定测地追逐排除每一个末N，甚至坐标有小扰动也不救。真D0下界使r=.434的排除覆盖题设所需半径。不得再回旧XYZ只换N。

新放开XYZ/N的次对窗口虽然连续hard六序球过，t=.175还有完整面的追逐缺；它也只是热启。既有两标局部片升级不解决整面连接。

[原生hard完整帽的实际首速度和八相](results/R940-the-entire-certified-native-Enneper-cap-has-a-real-Cartesian-first-velocity-and-eight-physical-extensions-but-the-complete-metric-fails.md)47832551830已完成：22862真站、221自由XYZ核，首速三应变峰10.39618/RMS1.19118；末共同g峰6.0632，法球严重穿。该输入退役，不再扩大同一固定g的GN。

cap下一任务是完整闭C²等距柔性机制、全周期闭合方程或能跨过宏门的已知局部精确分支延拓。先核已读primary与旧档：Sabitov的旋转内度量归类不自动供应非旋转闭嵌入；Hu/Weyl小分支并不自动给本题的大宏幅。任genus可选，但不能把局部面、浸入、自交或薄软铰链替换题设嵌入与厚度。

## E. 共同收口门

任一路先同时得到完整共同g及几何可行物形。随后固定同一个g、全部形参／材料时钟／宏标与时段，做真实独立空间和时间精化，完整控制所有未采点。reach必须给全表面两号法球与全时证书；若采用有限网，局部余量和覆盖误须全部付清。必须同一时刻满足全O3商下δmat与δE；禁止只取不同分支各自的有利条件。最后生成真物理网和可复现文件，再按README全部标准核验。

## 已登记历史与退役边界

此前open全文已原样保存在[初形释放前的完整开放账](notes/2026-12-07-open-before-releasing-the-initial-shape-and-continuing-the-complete-nonconvex-log-metric.md)。其中旧34000/旧117k/旧P4/单高口杆等的具体工件、失败量词和已成引理保留，不重已登记计算。最新状态以本页与HANDOFF为准；所有正式结论仍由results.md和历史索引访问。
