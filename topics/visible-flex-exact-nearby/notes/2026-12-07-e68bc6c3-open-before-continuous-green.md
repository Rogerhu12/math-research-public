# 待解：同一可见精确闭等距族的实际存在

2026-12-06（台北），会话 **Astra-exact-e68bc6c3-20261206**。**尚未完成，继续同一对象的实际闭合。** 完整旧义务、输入身份、成功/失败回执和递归索引保在[前版open](notes/2026-12-06-e68bc6c3-open-before-r443.md)与[截至R397归档](notes/2026-12-05-a95a6ced-open-through-r397.md)。此页更新当前接续位置，不撤销旧条件，不重做已登记的证明。全部正式结果见[索引](results.md)，同步读号见[HANDOFF](HANDOFF.md)。

## 1. 同一个验收对象

须存在连通闭材料面 $M$、固定度量 $g$ 和在 $C^2$ 拓扑连续的一族精确等距 $C^2$ 嵌入。闭握区 $H$ 有内部、全时逐点固定、$\operatorname{diam}F_0(H)\ge.2D$；完整像的未配准 Hausdorff 位移至少 $.05D$，模全部欧氏等距（含反射）的距离严格正；全时 reach 至少 $.03D$。$D$ 是整个初始像的直径。母题后来采用材料位移不改变本题的完整像标准。

单独两块、开盘、有限矩零、局部满秩、训练网格零和条件预算均不能代替闭族。当前两条主路均保留明确的整函数缺口。


## 当前优先：同一R487场的完整scalar零与全局逆

[R487](results/R487-an-exact-smooth-threefold-metric-with-exactly-two-simple-turning-circles.md) 的精确dyadic Hermite/C∞度量覆盖整个|η|≤1e−5、|λmetric|≤.000103：全域恰两移动简单根，|log(w/w*)|≤1.234|η|+|λmetric|。全独立极帽/均值用R478/R484，北mean兼容用R482。当前唯一闭合对象是最终 **N96/7232、state27cddcefea556a55…**；848参考、1923起点和N64比较场各保其原有结论，不能混作同一个场。

最终[物理源0919cd7f](notes/2026-12-06-e68bc6c3-R487-scalar-physical-microphase-refits.mjs)固定η=4.061398403453756e−6、λmetric=6.581255954053919e−7、λKW=−4.361545677185582e−14，warp .43。完整state/time SHA在[H](HANDOFF.md)。真正C⁴定义是q的节点五次Hermite后全域积两次，中央[5.05,6]精确补两矩匹配末v,p，通常v为degree7、中央degree9。[双向精确Bernstein](notes/2026-12-06-e68bc6c3-R487-low-schur-bidirectional-elements.mjs)包括真Hermite及浮点幂评估器的共同包络，消去北端长积分膨胀。

### 已付的同场连续输入

- **R497完整连续残差已成功。** run47661161077在11906闭径片、全194角模式上给supΣ|F_n|<1.884828e−9、径积分<1.004317e−9，逐模包络、权0..6及复角费全付。残差是整个有限cut环带的真实det(Hess v−g)−KW；尚未把两帽口p差接成光滑整球。
- **R494完整几何转移已成功。** 7289共同径片给δr<.000007623、δrτ/w<.000049346、δrθ/w<.000011652、Hess差<.014748。剩余实际解可留scalar C¹球2.5e−5、Hess .23、额外logw≤1e−5，另需两真帽各自4e−8解析迹余量。进入R489条件窗后整像D<4.212、位移>.21080102、reach≥1/7.5；不授真闭解或平握。
- **R495完整真正帽已有最终场价格。** R497付清原F≤1/600前提，转圈至真极的全频Robin南≥−1.720I、北≥−1.399I，包含均值。全角径原函数互补式和Cayley输出界计入全部未保留模式，不用k′/k″。物理λ紧支严格处在负带，正帽不依赖它。
- **R496已消真正无穷径向子空间。** 最终场整个南cut至北cut的模间零节点闭Z，h_j≤1/(500+100|j|)，真逆<63.075；细格h_j≤1/(4000+12000|j|)另付全环消Z后的复角衰减，首46至>4096两向乘积<5.899e−14。新双向Hess run47662135381全环复型已正式登记b7bf0f11/10298562；无限节点Schur仍需另证。
- **R498真曲率角与正帽共同Sturm已付。** 精确off-shell Codazzi保留F；角变换使两特征分离为±√−k/q。真正径向k的连续频率夹与完整二维真帽weighted L0谱函数Loewner夹均已发布，包含远极及所有角耦合。这些宽夹尚不足判定实际约.0018的近核gap。

[真实两根](notes/2026-12-06-e68bc6c3-R487-final-physical-turning-circles-receipt.json)已用2^-160同metric定价，τ南=4.67141821484562359211…、τ北=6.23092033107797819748…，各宽<8.272e−36。真实负带作用量[∫√−k>.646945126466551](notes/2026-12-06-e68bc6c3-R487-final-negative-action-receipt.json)已付。不能把径动作或标量常数相位支点替代整个PDE/物理控制Schur。

### 此刻仍须完成的五项

1. **同场两真极口和全边界残。** 真实R484 nonlinear cap图的全部物理角trace、mean/d0已付基础球，完整560模+尾的p/共法不匹配必须实际算出并放入求解。root新Green/cap联合run47668527864直接消费最终场，同时观察这两口；不把有限annulus的小F当整球无接缝。
2. **全无限Jacobi逆。** 合真正低角/连续径Schur、47..4096缓冲、所有高低反馈及有效高频小除数；帽端口必须实际全角。中央真径Galerkin/inertia run47663658416及真实H¹旋数行/ηλ列/q0联合run47669919167在执行。有限54行逆、单Z逆、单角平均及几种截断稳定均不授完整逆。
3. **实际全解析相位。** α1693=(−1114+3√3)/1693满足所有n||nα||>.09615；有效KAM在真t条带.0005需要连续analytic E≤6.10e−13。旧512足/96H采样E2.77e−14被更密真实逆足观察纠正：run47661996990在1536足/160模给约2.267e−11，不能过门。新cubic材料钟Eulerian run47668317462及完整连续输运消残继续。真sqrtW七步有理费<2.36e−36、两根内侧1e−6全窗的有向除根已付。人工返回平移β不冒充物理λ；必须同全PDE同时调真实参数。
4. **无限维非线性零与真实KW。** R476/R479/R480/R482/R483/R485/R488的框架需同场实际常数闭合。冻结FE/C9不是R483真Green。root已给全角导电Green收缩和冻结border后验价，run47668527864先观察真实系数及冻结场flux缺陷；采样ρ不是连续证。真实Green、极帽尾、全角/全径界和非线性球必须付清，或者完成已明确的等价必消border。
5. **同一闭族和平握。** 得到真闭解后接R473两真实平极开握surgery，再完成同一全闭修正，证明全时C²、宏观握径/位移/reach；实际四个非共面固定标记排除含反射欧氏刚动。材料相位单独变化只使全像刚转，δE=0，不能验收。

### 保留的失败与其他路线

旧539全F .02163135、错ordinal转族.1084462、旧第27窄拼的无效放宽、旧北向长积分Hess失败及全部回执均保，不重做。双向新全环复型成功补的是其明确缺口。R495原1923外帽−6.7/−2.7仍有效但不用其冒领最终场。旧全C路线R469/R481/R486的完整阈值义务仍在前档；同外metric近根r⁴全族d10<−.0001440已排除此类单独补全。R491真负靶Gevrey2尾不授正控制增益。准确总对象映射同时维护[GAPS](GAPS.md)。

## 2. 原宏观四模盘：保留的完整闭桥路线

### 已经在同一盘上付清的部分

[R433](results/R433-an-exact-macroscopic-fourfold-polar-disk-with-an-umbilic-pole.md) 从同一 $E=3.4,f=.022,b=.121$ 的真周期根得到正规脐极点、严格全角核心与到材料半径 $1.55$ 的平肩。[R435](results/R435-a-macroscopic-exact-polar-disk-with-a-genuine-fixed-open-grip.md) 用全模孔外非线性问题、温和正套和 Hu 源，在一个固定正孔径接入真实平开握区；固定正圈的解析缓冲保持完整外肩。原盘完整像的 $\pi/4$ 相位差 $>.3208$。[R437](results/R437-radius-0185-normal-balls-on-the-macroscopic-gripped-disk.md) 以同盘绝对 $k_*<3.23,N_z>.381$ 和短测地引理给全部有序法球半径 $.185$。

[R436](results/R436-a-finite-negative-collar-with-a-true-mixed-curvature-moment-zero.md) 在该盘接真实 $w^2K=-.39^2$ 有限负带，原全函数误差 $<10^{-5}$，两真时间面 $M_4$ 异号。其真实零位于严格负带子午长 $(.0426,.0523)$，整扩盘完整像斜差 $>.305$。[R440](results/R440-transverse-first-mixed-moment-on-the-actual-fourfold-negative-band.md) 核出唯一横截零，$M_4'>3.98$。所有超出试多项式截断的残差频率均已计入。

[R443](results/R443-radius-01722-normal-balls-on-the-gripped-disk-and-finite-negative-band.md) 新证同真实负带全角全时 $N_z>.39430094$，实际握接后取 $>.3941$。先用整个图的抬升路径和高度差排除旧内切口，再在外肩/负带用 $k_*<3.58$ 和短测地比较，得到**同一完整握负盘所有有序法球半径 $.1722$**。故 $D\le5.74$ 时旧盘点对的 reach 份额已付。新增桥片和跨桥点对仍须独立支付。

[R441](results/R441-height-localized-Hausdorff-visibility-past-the-gripped-negative-collar.md) 选择一个实际空间见证点 $p$，旧握负盘与它距离 $>.2908$。真出口圈的三种单位斜距/后桥竖直速度条件为：

| 斜向参数 $t$ | 入口严格距 | 后桥低处要求 $z_s$ | 可用 $D_*$ |
|---|---:|---:|---:|
| 1 | $>.2874$ | $\ge1/\sqrt2$ | 5.74 |
| 1.2 | $>.2636$ | $\ge1/\sqrt{2.44}$ | 5.27 |
| 1.4 | $>.2416$ | $\ge1/\sqrt{2.96}$ | 4.83 |

所选行的条件只在 $z\le p_z+.05D_*$ 的后桥低部实施；越过该高度后无须维持原支撑半空间。其他闭补片须同样避开见证球。该证明是完整像的点到集合距离，不是材料点位移；它也不构成外桥存在。

### 正在求解的全函数接缝

在 $d\tau=ds/w$ 中令 $u=w_s,Q=wC,P=wM,S=wL,k=w^2K$。真正全角方程为
$
 Q_\tau=P_\theta+uS,\quad P_\tau=S_\theta-uP,\quad
 QS-P^2=k,\quad u_\tau=-k,\quad w_\tau=uw.
$
普通反射要 $u_{\rm out}=0$ 且 **$P_{\rm out}(\theta)=0$ 整圈成立**；之后还要实际边界位置、标架、两侧 $C^2$ 接合和全部空间几何。错相反射则需它自己的完整 $C$ 与 $M$ 的移相奇偶条件，不能只消 $M_4$。

最新参数化取
$
 P=(w_{\rm in}P_{\rm in}+Z_\theta)/w,\qquad S=Z_\tau/w,\qquad
 Q_\tau=P_\theta+uS,\quad Q(0)=Q_{\rm in}.
$
令 $Z(0)=0$，完整终迹 $Z_{{\rm out},\theta}=-w_{\rm in}P_{\rm in}$，并把 $u_{\rm in}$ 与 $u_{\rm out}=0$ 固定，则两条 Codazzi 与完整终端剪切条件由定义精确满足。剩余待求行是 **$QS-P^2=-u_\tau$**。真实入谱与其原函数须完整保留；把有限模式截成出现负 $Q$ 的假入迹无效。有限多项式数值种子仍需完整 Gauss 残差、真实输入导数误差和实际逆或延拓证明。

[R442](results/R442-exact-first-moment-tracking-on-a-growing-fourfold-negative-collar.md) 给真实径向反馈
$
 k_y=-\frac{[P^2/Q]_{\cos4}+(y'+uy)/4}{[1/Q]_{\cos4}},
$
真零处 $k_y\in(-.00479,-.00315)$。光滑负连接层可选真正起时，使一段 $M_4$ 恒零或跟踪小目标。它能生长负肩并提高后续转肩的实际角曲率，但 $u_\tau>0$，本身不会到腰。新数值有限延长显示窄轴改善而细谷移到离轴处，整角最小 $Q$ 和最大 shape 仍要一起控制。

[R439](results/R439-uniform-macroscopic-dirichlet-and-curvature-data-on-the-gripped-fourfold-disk.md) 给独立孔径的完整宏观 Dirichlet 球与真实非均值物理 $C$ 端，值/一阶导与填盘相差 $O(\rho^3)$。当前用其真实正端方向，经过实际重标平肩和同一负带，再加入上面的完整 Gauss 求解。它不授负出口任意独立的 $Q,P$ 两函数，也不自动授穿负带的全逆。两真实正端的高频 Schur 判据只有在第二端及全部传输确已成立时才可用。

[R444](results/R444-a-quantified-all-harmonic-dirichlet-neighborhood-on-the-original-positive-fourfold-disk.md) 已把实际所选边界扰动的存在半径量化：对原R433正metric，任何光滑偶四重 $h$ 满足 $\sum j^2|h_j|\le.006$，都有唯一真实严格凸嵌入填盘、$|\nabla z|<.992$，并可在固定该输入后重接R435握孔。包括 $-10^{-5}\cos20\theta$ 与 $-1.5\cdot10^{-5}\cos20\theta$。原极点已证 $r^2$ 解析；全域严格双障碍和Guan5.1支付存在。其末节给完整试解残差到真实外圈径导、$C$ 与弱 $M$ 的量化传递。所选七模输入自己的强口现由R454支付；后续新带和全几何仍须使用该同一输入，不能从旧R439未量化高Sobolev球借数。

[R446](results/R446-the-true-rim-response-of-the-selected-minus-cosine-twenty-positive-filling.md) 已用完整残差和径向障碍付所选负cos20输入的真实外圈径导、C和混合迹原函数误差；不能微分这个C0误差来宣称强M。七模输入先得到径导<4.103e−7、C<6.57e−6和混合原函数<2.56e−6。[R449](results/R449-a-uniform-curvature-bound-on-the-entire-positive-seven-harmonic-dirichlet-path.md) 对整λ路径证明真实全盘tr II<5.553。[R454](results/R454-the-complete-pointwise-cauchy-port-of-the-selected-seven-harmonic-positive-filling.md) 以新固定高精度试场、1093全径层和1106闭微叶取得真正逐点U误差<2.501e−14；再由985单侧半凸付Uθ<9.93e−6、M<2.55e−5、C<4.01e−13及Cθ<1.60e−4。38项新端口完整保留；Mθ和新后续带尚未付。

[R448](results/R448-a-genuine-nonplanar-twisted-waist-and-full-spectrum-terminal-elimination.md) 另给实际非平错相腰及双侧精确平肩，自身全点对法球.185。对完整桥的Z参数化可逐全部谐波精确消去终端Q奇/P偶行，放开其余合法终迹；两Codazzi仍自动满足。该有限实端尚未接到握宏盘。[R453](results/R453-actual-support-and-size-of-the-twisted-waist-with-a-closed-surface-window.md) 新证它整个双侧肩中心支撑>.8967、包围球半径<2.811。复用R342的全局支撑引理：完整闭静态旋转metric成员若有支撑>.175、k*<5.553、D≤5.74、held>.2874和两实际平极盘，则四新标记后reach≥4/23并过全部比例。这个完整成员仍须构造，不能把开放片的局部估计合并成闭面。

[R450](results/R450-a-genuine-sign-changing-angular-curvature-band-on-the-gripped-disk.md) 已从旧同一真实负盘在有理时间14901177/5e8截入无1/Q的双特征系统。最终overflow-guard整数核完整exit0，χ≤.030整带sinΔ>.0854623、全shape<4.29739且Q实际变号；独立全χ框给U_z>.777869、Nz>.426464。真实小握接仍有U_z>.777、Nz>.425，故保R441低高程门，取腰高h≥1.78时中心支撑>.474。跨Q=0本身已解决。**若要求光滑接续，不能忽略变号口的零点相容**：Gauss微分在全部零点强制共同k′；稠密非零Q和共同光滑全口继续锁住径向jets，再加解析才迫同一germ。这不排除本题允许的一般C²接续或光滑flat departure。因此完整桥的自由控制在Q>0时介入，或须给真正相容的非解析边值求解。

[R456](results/R456-a-gripped-macroscopic-negative-shoulder-with-positive-angular-curvature.md) 现把所选七模真实强口接到有限负肩w≈1.67：完整真特征、全frame和物理两轴积分给整盘Hausdorff位移>.3026；整负肩Q>.164、shape<4.01、U_z>.781、Nz>.395，原正盘H<5.553，实际平内握与同一旋转metric共存。强M无需Mθ即可进入半线性传播。此新盘已有自己的完整像见证，不能与旧R441点球不加检验地混用。接下来的完整桥可自由选早截、放开全部偶四重h以及终端扭腰的全合法函数，不锁原七个参数或w=2.4。整体筛查显示单个正转段的首模相位不近；正/平/负复合在同一真实候选上继续，所有新增片仍须避开完整像见证并支付全闭几何。

[R459](results/R459-a-full-circle-curvature-budget-for-an-ordinary-reflecting-waist.md) 增加一个完整角场约束：$I=\langle Q\rangle^2+u^2$ 满足 $I'=2u(A+kB)$，$A=\langle Q\rangle\langle P^2/Q\rangle\ge0$、$B=\langle Q\rangle\langle1/Q\rangle-1\ge0$。若保持 $k,u\ge0,Q>0$ 至普通闭嵌镜像腰，必须每圈 $I\le1$，且剩余积分恰为 $1-I$。R448实际 $\mu=.1$ 扭腰的末值严格在 $(1.075554,1.075557)$。入口新数值仍未区间化，但求解必须保整个period，不能只优化Gauss或低矩。当前完整 $W,v$ 残差的[精确多项式与全模求积规则](notes/2026-12-06-e68bc6c3-polynomial-radial-potential-residual.md)已保存；非零残差、全桥遮掉旧开盘支撑差及完整几何仍是实际义务。


### 新.86核、全角相位门与一般双端

[R460](results/R460-a-genuine-smaller-amplitude-polar-donor-and-all-harmonic-dirichlet-ball.md) 给新的 $E=3.4,f=.01892,b=.10406$ 真正规脐盘。未扰动 donor 的 $K\in(.4658,1.1)$、$N_z>.40975$、最大绝对主曲率 $<2.230$、$\operatorname{Hess}_g z>.0856g$、高度差在 $(.59662,.59914)$。同一新正metric的任意光滑偶四重边界扰动满足 $\sum j^2|b_j|\le.0115$ 均有真实凸嵌入填盘和固定该输入后的R435握接。donor 的2.230或graft2.24/.18法球不能移给其他b；新选定h仍须自己完整DN/shape。最终224位BigInt整核及完整精确端状态已保存，原R433证明没有重跑。

[R461](results/R461-a-full-circle-phase-condition-for-positive-return-to-either-reflecting-waist.md) 增加全圈相位约束。令 $q=\langle Q\rangle,\psi=\partial_\theta^{-1}P,\chi=\partial_\theta^{-1}(Q-q)$，$J=\langle P\chi\rangle+u\langle\psi^2\rangle/2$。精确式
$
 (wJ)'=w\{q\langle S\rangle-k-(u^2+k)\langle\psi^2\rangle/2\}
$
不含 $1/Q$，过 $Q=0$ 仍成立；正Q时 $q\langle S\rangle-k=A+kB$。正k段满足 $(u^2+k)Q_{\max}\le32q$ 或 $u^2+k\le128/\pi^2$ 时 $wJ$ 单调，不要求u正。普通或合法错相腰的J为零。该门和R459都须用完整真实场，不能由只消Gauss均值的近似解借用。

当前固定R460核的12h和实际负肩控制继续全W,v BVP；自己的完整近闭像可过5%/曲率数值筛，但全Gauss残差仍非零。已明确丢弃振幅降低后全像比例仅.04836的候选。全桥遮挡使旧开盘见证不可直接沿用。特定两height谐波扭腰迫 $k=-64$ 的[精确障碍](notes/2026-12-06-e68bc6c3-two-height-harmonic-waist-gate.md)已付，第三及完整v未被排除。

[R462](results/R462-the-positive-central-band-between-two-independent-polar-caps.md) 已付一般双端的完整姿态/曲率转换及两端相位积分必要门。另取两个不同的真实填盘作上下端，放开各自完整h、常材料相移和真正负肩；不要求腰反射。上端逆材料向使 $(u,P)\mapsto(-u,-P)$、Q保持，J反号；全曲率迹匹配后才能由发展得到共同刚体姿态。尚缺完整正中带和同一闭面几何，该标量预算释放不构成存在。

[R463](results/R463-an-intrinsic-maximum-gate-for-every-convex-R460-filling.md) 已独立核新metric的全部径向区间和极点，给 $0<K<.9744$、$4K-\Delta_gK/K<11.666$。因此任何真实凸R460填盘的内部曲率迹最大值低于3.416；任意非零h的边界估计仍要自己付。新较温和首肩加长把同一近像见证窗口提高至约.3645和D约6.30–6.60，但真正中带不能遮球、全Gauss/P接缝及峰界都仍须完成。

[R464](results/R464-a-longer-gripped-negative-shoulder-with-oblique-displacement-above-03434.md) 已把未扰动R460真核接入更长温和负肩至 $w\approx1.88$，同一实际握盘的整像旋转位移 $>.3434$、全盘shape $<4.78$。相对于 $O=(0,0,2.55)$，中心支持 $>.37$、球半径 $<3.35$。其全部32768入口角格和1024特征条的区间证已付。实际旋转宽轴末点Y也给后续片的局部避球门：在低处由入圈沿 $U_z\ge.77$ 的经线到达，或点的 $z\ge1.586$，即可避半径.335球。新第二负段和真正闭中桥必须自己满足此门、完整接缝及全局几何；未因大开盘而宣布完成。

[R466](results/R466-quantitative-full-angular-curvature-data-on-a-regular-positive-polar-disk.md) 给U=.626、kR=.04的一族真实正规正极帽：x_c≤.5时，整个非均值Q的加权Wiener大小A≤.017有收缩球R=.05，并给全部P输出及二次mean误差；两组有理整角输入均已证明为嵌入帽。它们仍是独立边界定义，未证明与真正下口相同。若上帽发展到下物理口后全部P、非均值Q相合，则|mean差|<d/π时quarter-holonomy严格单调自动消mean。新的完整正上帽数值可将总体高压到约5.59，但下口P仍有明确非零残差。

[R468](results/R468-the-gripped-shoulder-excludes-every-matched-positive-polar-cap-from-its-witness-ball.md) 用R464同一已签名入口证明终端Gauss曲线简单单绕及窄轴切平面支持整圈。充分薄真实正转层后，任何全Cauchy匹配的正曲率正规上帽由总Gauss面积<4π必在该平面的内侧，因而避开见证Y的.346球，整上下像保>.343。此结果消去该候选上帽遮球的额外条件；仍没有匹配上帽、闭面直径和reach。

[R470](results/R470-an-all-amplitude-fourfold-directional-curvature-chart-through-an-overhanging-positive-cap.md) 把R371过赤道正帽图严格放到D4空间：额外角旋转2θ，极正则q的边乘子绕6，比较函数至少12次交替；删mean/cos4后的≥8全方向曲率均可全幅实现，完整混合行及两低系数为输出。外边界最大值的有效系数(a′+2)/a>0，付全部延拓。给定真实正转口后，可用单调u和正k(u)选整个正上帽metric、极点尺度由积分自动决定；真实全形接缝和数值几何仍须求得。

[R465](results/R465-the-entire-R460-single-harmonic-path-and-its-strong-endpoint.md) 已对同一R460 metric的整条 $h_\lambda=-57\lambda\cos4\theta/80000$ 证明真 $C^2$ 连续凸填盘、全盘 $H<3.416,N_z>.42$。固定端点完整38项口对精确谱试场有 $U$ 误差 $<1.373\cdot10^{-13}$、$U_\theta<1.607\cdot10^{-5}$、$C<1.648\cdot10^{-12}$、$M$ 差 $<3.83\cdot10^{-5}$、$C_\theta<1.93\cdot10^{-4}$；固定该输入后R435真握接保任意略放宽误差及shape<3.42。新全λ四次残差/径障碍与首次最大值论证已独审，新谱observer四作业全部成功；旧中断FD观察不算成功。强外口已经支付，仍须同一输入的完整后桥、上帽和全闭几何。

[R472](results/R472-a-certified-wide-positive-curvature-control-at-the-actual-gripped-shoulder.md) 已在同一R464真实握负肩的完整末口支付任意 $0<k_L\le1.60$ 的充分薄真实正转层，整个新下盘最大绝对主曲率<4.95，保持完整像见证>.343及R468上帽避球门。其全角Schur余量已证；它不产生匹配上帽。

### 该路线最后必须完成的项

1. 求得上述同一实际边界的完整外桥或真实补帽；给无遗漏的非线性存在证明。只配有限矩或有限节点不算。
2. 重建并证明整个闭面嵌入，固定材料度量、全时 $C^2$ 连续；不同来源的 $C,M$、角钟和周期必须实际一致。
3. 同一闭成员的 $D$、固定 $H$ 的宏观直径、全部新点对法球和见证球同时过门。R435的小握片本身还没给 $.2D$。
4. 在真实固定区中实施已证的独立静止标记或等价定标，使含反射的 $\delta_E>0$；未标记的全像旋转本身不能给此项。

## 3. 冻结负体与正帽完整 $C$ 匹配：独立并行主路

保留七角 $\psi$、$H=.32,\lambda=.15$ 和原 .022 平滑三角负体的同一输入。[R399/R407](results/R407-complete-frozen-negative-mixed-curvature-attained-by-a-genuine-positive-cap.md) 已给它完整 $Q_*$ 的实际正帽，R413 给经典根与强紧性；**第二侧完整 $B$ 的存在已解决**。还要 $C_+(Q_*)=C_*$ 在整圈上。

R411 已严格排除**原 R395 正 metric 与冻结 p0**这一个组合，不能继续求它。R412 改正 metric 后已得一个真非恒定矩恰零。R422 两脉冲整个 $(t,s)\in[0,1]\times[-1,1]$ 有同真 $Q_*$ 的实际帽，$L<1.658139,\mathrm{shape}<7.27$；R427 两矩的全输入费用为 $92/97$ 倍 $\operatorname{osc}\delta Q$。R431 在 $(0,0)$ 真 cos4 接缝差 $>3.94613\cdot10^{-6}$。中心完整谱仍有 sup 差 $>.00103062$，不能把两个低矩当整个接缝。

当前连续参数条由 [R445](results/R445-a-true-fourth-cosine-sign-on-a-closed-interval-of-genuine-positive-caps.md) 完整闭合：$t=0,0\le s\le1/16$ 的3663内环叶、两号各436根格和R438外环/正规极共同给实际全盘夹逼，两号净交叉余量分别 $>3.3436452\cdot10^{-7}$、$>3.3518468\cdot10^{-7}$。原rim压力不变，R427真实输入费全条统一，真 $d_2(0,s)>3.9461\cdot10^{-6}$。

[R447](results/R447-a-genuine-fourth-cosine-zero-on-the-regular-double-pulse-family.md) 已在真正高端(1,0)完成全根、3953内外叶、正规极及交叉，d2<−7.90609108014e−6；因此s=0纵支有真d2零。[R451](results/R451-a-genuine-first-cosine-zero-on-the-transverse-double-pulse-slice.md) 又在t=.5横支真证d1(.5,−1)>.00037006775与d1(.5,1)<−.00012830659，给真d1零。两个零点尚未合一。两条s侧的全t真实射幅已由128闭参数格证明；接下来支付这些侧面的实际首矩号以及低/高t的d1零集上的d2号。新的比较势弱积分费用已有显著收紧，仍须完整根端与数值代理合并。

[R452](results/R452-a-positive-holonomy-weight-controls-the-complete-frozen-mean.md) 在整个实际族上建立正holonomy权W：〈W(Cg−C*)〉=0、.382<W<1.720、||W′||<1.041、TV W″<12.53。因此所有非恒定C矩同时归零即可自动消mean；这是全局恒等式，无须假定两C已近。有限两个矩仍不等于全部非恒定矩。

[R455](results/R455-two-negative-true-cosine-moments-on-the-same-high-double-pulse-disk.md) 以原R447完整字节输入的新弱能量观测，真证高端同一盘d1<−5.57e−6且d2<−7.90609e−6。原先首矩信号被点态压力宽度淹没的问题已通过内部势能法解决；run47583359374成功。[R457](results/R457-a-genuine-first-moment-zero-on-a-strip-of-strictly-positive-fourth-moment-defect.md) 已在t=0的闭低条真证d1(0,0)>8.6426e−6、d1(0,1/16)<−1.6439e−6。因此同一实际盘有d1=0且d2>3.9461e−6，而且该条任何首矩零都保d2正。[R458](results/R458-a-genuine-first-moment-zero-on-a-strip-of-strictly-negative-fourth-moment-defect.md) 已完成高条 $t=1,-1/16\le s\le0$：左端 $d_1>.00001231578687$，右端 $d_1<-.00000558008$，整条 $d_2<-3.1445036\cdot10^{-6}$。故该同一真实高条有第一矩零且第四矩负，所有首矩零都保后者。下一步仍须贯穿 $t$ 的整侧面或真实零集连接。两条完整 $s$ 侧的实际射幅与 $t=0,1$ 两横边整段射幅现已付；$s=+1$ 的新短条根及两极交叉通过，根环比较继续。不得用未证明连续的选根拼成路径；两个矩共同零之后仍须全C零。

[R469](results/R469-a-wider-genuine-first-moment-continuum-and-a-horizontal-zero-exclusion.md) 原位扩至整个 $[7/32,23/32]\times[-1,1]$：两条s侧真实首矩严格异号，R467直接给横贯该完整频带的同一紧连通零集。两个t端首矩零限制于 $(-5/8,5/8)$；新低 $s\in[1/16,1/8]$ 的真实首矩零均有 $d_2>3.72283808\cdot10^{-6}$。仍须整二维度或实际零集连接，继而完整C。

[R471](results/R471-averaged-shape-transfer-for-the-genuine-double-pulse-family.md) 从同一实际平均形及内部纬度能量把全R422矩输入费用由92/97先收为54/57、再收为43/46；后一步的实际平均能量和26纬度段节省已付。低条所有真实首矩零均有 $d_2>9.515508\cdot10^{-6}$，高条均有 $d_2<-8.713912\cdot10^{-6}$。这些仍是两条不同横边上的性质。

[R477](results/R477-sixteen-genuine-frozen-rows-and-a-full-profile-gap.md) 对同一R455高盘付sup>.00191049696、L2>.00120876603的完整差；只改mean/前三非恒行保此下界，改metric会动高行，未排全族。R469真首零连通域已[7/32,23/32]，两t端首零限制于(−5/8,5/8)；新第八余弦横贯零集未与首矩零合一。

R415–418 的有限真实开像及保已配头降整个加权尾、R420/421 的真实正 Airy 与跨轴算子都已存在。尚无包含当前完整残差的非线性球、同一几何紧类下的逐 $N$ 零列，或排除坏边界的真实极小化论证。R417 的局部可行方向不能替代这些全局费用。守端三前沿路线使用自身输入；完整负传播、全函数硬端约束和有限边框仍须在一个自洽成员上支付。

真正完整匹配后才可用 R428 的短柱预算：$L<1.659,\mathrm{shape}<8.12$ 时 $D\le4.100$、reach $\ge.1231$、held $>.21061$、握区直径 $\ge.838529$，并有固定标记的余量。

## 4. 新整球有限幅支与完整极端

新的全非线性Gauss–Codazzi BVP同时保两个正规极、完整mean period与全部保留模。最新四阶Hermite–Simpson m2、ε=.665、N18候选在同一完整云上得到 .4754995/8.9399409=.0531882，数值shape1.5637、support2.49745；独立完整发展仍有 $X_\theta-wV=.006950$、北极圆点差.000225。全未投影Codazzi两行最大余项.01026/.02217、全径积分.00270、连接传播费.01553都已保留。它尚未是一件精确闭嵌入。完整源、349×36种子、参数和独立诊断见[四阶整球候选](notes/2026-12-06-e68bc6c3-amplitude-twofold-fourth-order-closed-image-and-ray-return.md)；check-seed只观察已存种子，不重新Newton。

下一项是该同一候选的完整无限维存在：真实负带返回、正负转点/Airy、全Jacobi及有限幅残差邻域必须一起支付。调某个Diophantine旋数只给返回行，不授整个闭合逆。m2极的非脐二次项在缩孔归一化后不消，不能直接用R435。

[R473](results/R473-a-threefold-gripped-polar-disk-with-all-angular-matching-rows.md) 已另构造C3的真Hu模型及全模正极孔接：径向profile重新为 $2\mathbb N\cup3\mathbb N$ 选择，新增奇频中央谱隙>.16，辅助j2保留用于connector；完整3,6,9…及mean全部匹配。任意固定C3正规正极的非径向部分为 $O(r^3)$，故可插入真平开握并在固定外环光滑收敛。该外Cauchy没有被原封保持，后续闭合仍是额外问题。宏观m3候选继续求解；两个极若都插握，必须在同一个完整闭合修正中同时完成，并同时证明固定区直径和全时几何。

[R475](results/R475-an-effective-high-frequency-arithmetic-gate-with-the-subprincipal-phase.md) 已给所选二次无理返回角的有效全高算术门：完整次主相位b/j与半整数格(2Z+1)/(4√5)有距离η，且余项R/j²受控时，显式J之后全部divisor≥2η/j；一般奇A、判别式5仍为同一格点；R/j^(1+ε)和1+ε阶平滑余项给显式门，真低Schur另付。此条件定理未授旧分段k输入的Maslov相位、FIO正常形、实际b或闭解。

**R474** 2b34e0d0已给任意固定非脐正二次极的真实小极帽全角q→p/mean图。椭圆共法全谱精确，|d|≤.08时极限预条件逆<1.205；真实有限R及非线性半径仍未量化，实际两极二阶修正已存。平握尚非此正极图。

**R476** 全球真单值v=|X−O|²/2，B=Hess v−g、W=2v−|∇v|²、F=detB−KW；W^−3/2 F的线性化在所有近解上精确自伴。χF/Bθθ的残差修正固定同一径向转点且保自伴；真F=0/W>0在S²上重建星形闭嵌入。全逆/非线性零仍待。root用逐圈独立闭合构造v试场，不能把旧沿径裂缝表当单值解；amplitude新C∞度量已消原两根斜率跳，重新求完整BVP。

R475另允许任意正ε的O(j^−1−ε)相位及1+ε阶平滑余项，显式高频阈值相应变为幂1/ε；它仍以真正正常形/势/余项为前提。

## 5. 保留但不重复的其他路线

R424–429/R432 的旧二模非脐盘已有真平肩、完整像斜差 $>.405$ 和全盘 $.1812$ 法球。它不能与新四模脐盘混用极点和孔接合。其真实补帽仍是一条可行替代问题。

R351 已给精确闭 $C^2$ 小支、固定有内点 $H$、$D<4.7,H$ 直径 $>1.5$、reach $\ge.143$ 和含反射非同余。尚缺同一族的有效 $.05D$ 完整像幅度；其未定小参数半径不能覆盖宏观输入。R338/341 的已成功算子证明、R347/R370 的实际局部分支及 R362–368 的另一有限带仍可用，各自完整剩余条件保在归档。

所有旧训练网格伪零、留出失败、错误冻结组合和原 flat17 的完整义务均保留。新候选须保存自己的全部精确输入和完整几何，不能把不同候选的最佳数拼起来。

## 工作与存储

每个新结论或有意义的排除立即保存推送；原生非快进立即 pull --rebase 再推，环境失败时退避并用可用通道继续。每次成功 pull 比较根/题 README，仅读变动并将读号记 H，至少每小时原生同步；API读取不冒称 pull。H 小于10KB，主入口保持精简；源码/输入/哈希/回执留存，可再生大叶按配方清理，不重跑已成功证明。始终保留全局核对，达到完整标准以前继续。

[R478](results/R478-two-genuine-threefold-polar-caps-with-full-quantitative-boundary-graphs.md) 已对实际weakGerm九模输入给两个真实完整三重正极帽：全模收缩、正规C²嵌入及完整边界图均已付；南/北相对b=A误差<2.843e−9/3.410e−9，真实北时钟差单独收费。中带仍为近解，全闭匹配未付。

[R479](results/R479-the-complete-optical-rotation-row-and-both-regular-turning-derivatives.md) 给完整返回旋数微分的两支正平方权、两根正则归一PDE与全部端导数、隔正缓冲的双帽响应平滑传递；真实近解的3F项必须保入V，完整FIO余块/全低Schur和非线性零仍须支付。

完整单值标量路线已有[固定Fourier/quintic输入](notes/2026-12-06-e68bc6c3-frozen-threefold-scalar-32-input.json)及[全角观察器](notes/2026-12-06-e68bc6c3-frozen-scalar-fourier-quintic-evaluator.mjs)。408段2040个径向选点上的全角多项式观察给F峰约.37961、W下界约.64741、Bθθ上界约−.34614；这些是浮点和径向选点，不是连续区间证。该试场跨段仅C²，光学高阶正规化另须平滑/高阶jet。新的单值v,p边值系统与同度量族18/25模交叉推进，不借伪径框闭合。
