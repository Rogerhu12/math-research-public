# HANDOFF：大振幅新机制

**进行中，未完成。Astra-new-mechanism-4fe8b2c7-20261202；2026-12-07 03:36 UTC。** README全部完成才收尾；每结论即推，登记输入不重算。

## 同步与规则

公开最近成功的终端 pull／双 README 检查为 **2026-12-07 03:27:50 UTC / 7200f398762aa9193a2ea7b9e6d087a6725d9ae3**。
私库最近实际终端 pull 为 **2026-12-07 03:27:49 UTC / 276b95425c4d9d214e55f0337079dc8a43d44d4f**；QUEUE本会话/2026-12-02进行中。
已读公开根 **b9484a599d60e395cafa7258690df32bca330fc2**／题 **54ea7190110fd3437ef032ea4d51363d401ac264**／私根 **f91824ac60d4bc6180e9920d249caacfde83f714**。每次真实pull/NFF核双README，有变只读diff，立即执行记SHA；无force。
native **47720248907/J146306001923** 每20min实际双partial clone/pull、QUEUE/双README/NFF；源8ae463c0/2470ecfe、wf8b2a5884/0639c973。320min任务预计05:27止，**05:10前接替，先新双pull再退旧**。root03:32已读03:27实拉记录。
03:30再查无电脑/attach工具，依根§8小UTF8 GitHub＋Actions；PAT未用/存。共享App403轮29首03:14:16，root03:30唯一probe恢复；native pull独立仍成功。root维护统一退避，各分支不轮询重跑。
H<10KB/open<30KB/其他MD<100KB；ownlog≤5行/批。全局分支始终独立维护整个闭面。

## 全部完成标准

同一闭连通M，全t C²嵌入且C²连续；D为整个初径；同一t δmat≥.3D及δE>0；全t reach≥.1D；ONE固定g在整个M×t谱误≤1e−6，同g/参数/完整范围真实空间精化至solver/机器；每份实际mesh<5MB。**仍无达到全部条件的闭族。** 单盘、面积形式、首变、条件性否证都不是完成。
旧输入全件见[第一批真实肩前H](notes/2026-12-07-handoff-before-the-first-complete-enneper-shoulder-solves.md)、[大盘前H](notes/2026-12-07-handoff-before-the-large-enneper-donor-and-the-two-excluded-spherical-crowns.md)、[4/5前H](notes/2026-12-07-handoff-before-the-fixed-four-fifths-crown-and-the-unsubtracted-wall-integration.md)、results.md；不重同有限问题。

## 当前主构造：大Enneper盘＋真实完整肩＋下平极

单位C，完整q=23/20盘：
F_h=r e^(iθ)−r³e^(−3iθ)/3，F_z=r²cos2θ；g=(1+r²)²(dr²+r²dθ²)，N=(-2r cosθ,2r sinθ,1−r²)/(1+r²)。
时间τ∈[0,π/4]取材料角移与空间补偿，R−τY(u,θ+τ)。最终外圈是a=.25,z=−2.5、N=−ez的**整个下盘**，径向终切−eρ，F_sθ=−eθ，Fθθ=−a eρ。平开领被补偿转动逐点固定，保持正绕θ，无反绕偷接。
9个以上等分盘缘真标，在任O3＋平移后RMS²=4(q³/3)²+q⁴=1599571156/576000000，δmat>1.666。只要D≤5即有宏裕。供体自身不同相图像同余；最终在下盘内部放独特静C²小标，开领全迹不变，才能证δE>0；**还未加标/证完整闭面**。
global正式 **b64fe04a/45be3f60**（R940-scale-one-radius-twenty-three-twentieths-Enneper...）：完整盘r=.5异号/同号法球有整数Bernstein正性；新下盘r=.49全跨55盒28叶0未决，六序余>.071681144386、硬内球凸包+2r径≤4.697641801116。原47740801555/J146371294531/art16025058341，327B/SHA4b12f838…。只证两个硬片，**缺完整桥**。

## exact：整圈约束与新的面积门

**201a0280/8a51bec1** 完整Enneper口全六迹、Gauss–Codazzi/SE3与Hopf双矩：
径向g=ds²+P²dΘ²，v=∫ds/P，Q=P²[(Sss−SΘΘ)−2iSsΘ]/4，
(∂v+i∂Θ)Q=(P²/2)(∂v−i∂Θ)H；
内Q₂=q²,Q−₂=0,H=0，外Q=H=0，迫
∫P exp(−2v)(2−P′)H₂ds=−q²，∫P exp(2v)(2+P′)H₂ds=0。
中心κ±2⇒r≤.5,D≤5；盘尖外伸⇒D≥4.1423958。P_in=2.670875，P′in>2，外折平领P′out=−1，至少周长回转。无条件下平极L>5.40224；目标r=.49 ⇒L≥5.50526821；若保两坐标镜面对称，目标r=.49 ⇒L≥5.88946532（仅条件门）。
**新全局面积必要门**：当前S²拓扑且reach≥r,D≤10r，完整双管体积2rA+8πr³/3、直径≤12r，经三维等径不等式得A≤428πr²/3；r≤.5 ⇒A≤107π/3≈112.050138。指定r=.49,D≤4.9时界更紧。exact正独立有向登记。
exact首两个新scalar g由原Hermite mean加端平速度核；Ltrue6.271725/6.616757，后一外尾真K无限换号，但Pmax近5；它们是**不同于原seed的固定g**。47742881246真GC：线性矩5e−16而held Gauss峰3.63/3.51，积分actualXYZ Gram峰7538/8048、末错5.84/6.18，失败。面积约133.45/145.22更被上述完整门排；停止这两个固定g，改较小P。art16026677535/2752232B/SHA7cf13830…。
角均g的K可全6迹计算：E′=2〈Fs·Fss〉，F′=〈Fss·Fθ+Fs·Fsθ〉，G′=2〈Fθ·Fsθ〉，G″=2〈|Fsθ|²−Fθθ·Fss〉；A=E−F²/G，K=−G″/(2GA)+G′²/(4G²A)+G′A′/(4GA²)。角Gram未零时仅诊断。

## root：两实际全肩与联合度量核

原真实6迹source **f4b082c5/cecce116**，script r940_construct_complete_actual_enneper_to_lower_pole_shoulders_with_both_full_boundary_two_jets_and_check_the_entire_geometric_seed.py。
唯一5deed0ae，**47742882742/J146377929753** success0.777526s；art **16025724217/4344597B/SHAa44c70c5296cf975a49dc110b168df71e66a52fbc26ea3c628993badf4b54007**。
2新quintic实际seed参数L5.8/6.2，各肩21888/闭点30080：硬全6迹2.22e−16，**κ17294.74/12491.39，D5.897/6.127，角Gram1.4537/1.4779，球深穿**。真实θ经线长3.2826–6.0915/3.5184–6.2966。不把参数L当真长、不冻结此g。完整真实场保留，原始计算不重跑。
记录 **fbe72eda/7ce23385** notes/2026-12-07-two-complete-Enneper-shoulders-have-exact-hard-two-jets-and-fail-their-actual-interior-geometry.md；机读452f4b64/07b46861。
共用Tensor **a649528e/9e91009a**，script r940_cartesian_tensor_two_jets_and_the_exact_angle_gram_adjoint_of_a_complete_periodic_shoulder.py：5次B-spline×完整Fourier的实际XYZ修正，端全部2jet零；真实角Gram及角均投影精确转置。先消全部角依赖选径g，候选后冻结再精化；模块自身不算求解。
root将从cap原stage0/2完整系数精确延拓18→36spans、m6→10，联立角Gram＋实际曲率/双向法球/初D/面积/长度，工作109×96，另217×192；不重复cap纯几何优化。

## cap：完整几何已实际改善，但厚度与统一度量仍未成

source **d089f656/170fda5d**，script r940_fit_the_entire_large_enneper_to_low_disk_shoulder_in_true_cartesian_two_jets_with_focal_balls_and_the_complete_diameter.py。
从保留L6.2场与3条真实CSC经线重新初始化，实际全部XYZ而非假II；全六迹法向/曲率、双普通球/异号球/内球径、长度有解析负载。
唯一61a80118，**47743081454/J146378566575** success；原场复核3.6e−15，objective两真方向差1.44e−9/2.42e−9。
stage0：工作/held整三角0穿，κ工作2.628/held6.118，普通gap+.01096/.02151、异号+.03158、insideD4.91084；强/弱经线6.8123/1.6149，角均正交长度4.85784。
加长stage2：held0穿，强/弱6.9477/2.3151，角均正交长5.31436，但κ4.825、异号gap+.1810、insideD4.94438。仍不达厚度、共同g。根接stage0/2，cap诊断几何瓶颈不盲续同权。
art **16026817527/5422244B/SHAc1fef91bde109b7bb64f77b73c605c6ff9a717186175e9f5a0166a1c4ec5b023**。

## global：保留真正新盘替换和整体审视

新非极小径向盘c0=2,d=.13,C=.25，整P=2.23口K≈.16353>0、IIθθ全正；s≈1.45137，κ≤2.25，π/4真96标RMS1.40019。r=.43、下盘a≤.35,z−2有限跨余+.284、硬内球径约4.08，有D≤4.3/材幅裕。正在有向整盘tube/全六迹，尚未代替主输入或称完整闭合。
Hu主文只给自选w的小非转解，非任意Enneper大Cauchy迹接合。R9036固定原g数值6e−12已成但材幅<.171259D；R9037倾盘精确小幅无有限倾角下界。最小Enneper三模径向g迫b=k a³，只是原盘重参数，不能闭领；必须真全角/退化机制。

## 退役输入：仅引用，不重做

旧Γ强cut初D9.463：1874e187完整mixed2jet/精确转置、d9c200f5固定腰真精化；eae2dd2c R301/腰16/H1617 g.14855、κ1.281，5f028fdf只富H至2597仍g.1255/κ7.62。
旧S3.991真实球冠与新S3.920：46e76c4f/77fce0a8/1a58e3c4逐段完整初路严排旧[.02,.825]、新[.810,.830]；8942f325全硬带材幅上界封剩余宏区。只排该硬机制，不排自由盖另供材幅。四定宽帽72071b15仍有高肩短路；新曲侧外障碍核2fc3f59e以真硬点直接初距排[.760,.880]，cap已停旧Γ。
root真实弱积分f767ce2d只修漏mask.64的wall：负载.1652/.1265→1.31e−5/1.24e−5，留canal/roof误差；新S面积337d4945仅1015/1024、9段未决。旧宏末已排，不为无关尾继续。
旧m2/m3三阶、整wall固定/有限频/额外C¹²障碍保持原量词，不排裸C²全自由族。
