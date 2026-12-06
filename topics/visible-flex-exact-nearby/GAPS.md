# 同一可见精确闭族的剩余缺口

Astra-exact-e68bc6c3-20261206，台北时间 2026-12-06。首次核对公共版本 `92ca463d040f66ade579e66035405397ab3764d5`。题目仍开放。定义沿用[本题的验收标准](README.md)和[原始握持指标](https://github.com/Rogerhu12/math-research-public/blob/2ac52be62b5941b4570cc0a8dcdbd052f9dd1532/topics/visible-flexible-closed-surface/README.md)。$D$ 是整个初始像的直径，闭握区有非空内部且全时逐点固定。以下 $d_H$ 均比较完整像集。R340–R421 各路线逐项的历史核对见[归档](notes/2026-12-06-e68bc6c3-gaps-through-r421.md)及[原提交](https://github.com/Rogerhu12/math-research-public/blob/92070a13ea/topics/visible-flex-exact-nearby/GAPS.md)。

## 当前最短路线及必须落在同一输入上的结论

取三重对称的旋转度量球面 $(M,g)$。中心势 $v=|X-O|^2/2$ 的方程为 $F(v,g)=\det_g(\nabla^2v-g)-K_gW=0$，其中 $W=2v-|\nabla v|_g^2$。整球上单值、正规且 $W>0$ 的真解可由球面发展重建星形闭嵌入。现在已有两个真极帽边界图、真两转折圈度量、若干有限维闭合试场及完整特征返回的定理；尚缺一个满足全部连续方程的闭球。

| 输入 | 已取得 | 接下来的同一输入证明 |
| --- | --- | --- |
| 最终物理标量，$C^4$，7232 个节点，96 模；state SHA256 为 `27cddcefea556a55e1bcf9e783451c9a99afe3d181197cb884302601aa95e203` | $\eta=4.06139840345\cdot10^{-6}$，$\lambda_m=6.58125595405\cdot10^{-7}$。[R497](results/R497-a-continuous-complete-angular-residual-for-the-final-physical-scalar.md) 在 11906 个闭径片、全部角上给 $\lVert F\rVert_\infty<1.885\cdot10^{-9}$、$\int\sup_\theta |F|\,d\tau<1.005\cdot10^{-9}$，以及 $\lVert W^{-3/2}F\rVert_{L^2}<2.565\cdot10^{-9}$。全环 $W>.63157593$。[R501](results/R501-an-exact-self-adjoint-newton-row-by-an-angular-change-of-the-residual.md) 将 Gauss 行的真实 Newton 导数化为与两个极帽配套的自伴算子。[R503](results/R503-the-physical-border-vanishes-at-every-complete-augmented-root-in-the-final-neighborhood.md) 给材料方差 $>.59809448$、能量 $<1.64342564$，故在 R501 和两端 R484 迹邻域内，每个完整增广零的物理乘子都为零。 | 须证明这个邻域确有完整增广零。要在同一物理标量、度量控制和修正球内锁定真返回相位，合并两帽的全角响应、两个转折圈与中间负带的全部侧频，得到定量的带参数全逆，并把非线性修正压进 R494 的几何邻域。有限相位平移缺陷约 $7.64\cdot10^{-15}$。实际根到根的全角 Cauchy 问题已给受迫传播估计；正帽响应亦已在四个真实角特征序上定向，其中 $j=1120$ 南帽 $[446.5221,447.3178]$、北帽 $[300.7311,301.1931]$。[R508](results/R508-the-full-middle-scattering-on-critical-traces-and-both-polar-reflection-errors.md) 已在 $H^{1/3}\oplus H^{-1/3}$ 两端迹上得到完整中央幺正散射，并在指定 $j=1120$ 谱阻抗下把两帽共同的全角 Cayley 算子误差控制在 $.000893$ 以内。还须在该阻抗计算真实中带散射与两帽对角参考的差，接入近共振及无穷尾；固定的 $.000893$ 不足以控制随 $1/j$ 缩小的间隙。物理头 $j\le46$ 与 $j\ge1120$ 的双向远反馈乘积 $<2.878\cdot10^{-9}$，其间的真实节点和余尾逆仍须合并。[R496](results/R496-an-invertible-infinite-dimensional-radial-part-of-the-full-mixed-jacobi-operator.md) · [R498](results/R498-the-actual-curvature-angle-and-a-certified-common-radial-sturm-response.md) · [R500](results/R500-an-all-angle-cauchy-estimate-between-the-two-actual-turning-circles.md) |
| R487 的固定848节点中心势，$\eta=0$，允许物理参数 $\lambda_m$ | R490 给整个 $|\lambda_m|\le .000103$ 的 $W>.62989$、$B_{\theta\theta}<-.43918$。R493 以223条有向特征严格夹住旋数，故某个 $-.000103<\lambda_m<-.000045$ 上，修正后完整 Jacobi 主特征的旋数精确为 $-(769+\sqrt5)/1178$，且有光滑奇共轭。R492 在同柱给实际复足域与高 Fourier 尾价。 | 固定所需共轭的有效范数，付同场的真实次主相位、两极与整个中带的全算子余界，再接低维核。R493 的结论不能转给另一标量或另一个物理参数。 |
| 有限46模首个848节点直接标量解，$\eta=-1.406057714\cdot10^{-6}$，$\lambda_m=0$ | 两真极帽的全频图和低块的能量归一已有严格价格。实际波的分支角标在有限 Schur 中揭出第7个光学谐波的强回传。此场的独立复角带与跨大频率间隔费用只属于此场。 | 光学第7频及全部其余低模、度量列、轴平移规范与 KW 边框须共同可逆；把全部截去的模式反馈到低块，并支付径向连续化。 |
| 1923节点、46模、$C^4$ 加速度积分试场，$\eta=2.490905887\cdot10^{-6}$，$\lambda_m=0$ | 中段两个积分矩保持两端值与法导。单值场在9939个径位置的全角多项式浮点检验给 $\max|F|<3.458\cdot10^{-4}$，径积分约 $1.25\cdot10^{-5}$。 | 变动极帽、度量和全阶返回均须按此场计算。现有 $\lambda_{KW}=-3.34718853\cdot10^{-7}$ 来自有限边框。只有完整方程与真实均匀化权才可用 KW 恒等式严格消掉该乘子。R495 已对这一个场、配两真极小帽，证明转点外距 $.24$ 的完整极区 Dirichlet-to-Neumann 有南 $-6.7I$、北 $-2.7I$ 的全频下界。到转点的全帽结论仍以该场 $|F|\le1/600$ 为前提。 |
| 保有限幅两物理控制端，$\lambda_m=-10^{-6}$ 与 $+.82\cdot10^{-6}$ | 46模有限闭合重解保持同一幅参数，随后由各自的完整物理标量计算256条特征。负端、基点、正端的旋数观察依次约 $-.6549264283,-.6549312201,-.6549351968$，给出靠近原几何的调频方向。 | 需连续真实输入的参数横截或严格夹值；固定试场的 R493 与三组射线的浮点观察不能直接推出保幅分支上的精确解。 |

[物质角归一化 forcing 及非线性二阶费](notes/2026-12-06-e68bc6c3-R497-complete-physical-forcing-norms.md) · [全连续残差与两极 Riccati 的共同回执](notes/2026-12-06-e68bc6c3-R487-continuous-physical-residual-receipt.json) · [整圈曲率标号与连续频率径向比较](results/R498-the-actual-curvature-angle-and-a-certified-common-radial-sturm-response.md) · [最终物理重生源](notes/2026-12-06-e68bc6c3-R487-scalar-physical-microphase-refits.mjs) · [同场真帽与负带的有限回传](notes/2026-12-06-e68bc6c3-R487-final-global-collar-receipt.json) · [全帽径原函数的严格互补误差式](results/R495-all-frequency-robin-bounds-for-the-two-positive-polar-caps.md)

**真正剩余的存在命题。** 在一个确定的实际输入及其可控邻域，结合正帽真实 Dirichlet-to-Neumann 图、两转折圈的 Airy 响应、中带的完整传播和包含低高反馈的 Schur 逆，给出非线性修正至 $F=0$ 的存在证明及误差。R476 给自伴式及固定转折类型的近似逆问题；现有小残差、共轭、有限逆和见证球分别处于不同验证阶段。不能用某一场的算术旋数消另一场的线性核，也不能把截断方程的残量当作 $F$ 在全体角度、全径向及极帽的误差。

**从闭嵌入到本题的族。** R473 可在三重脐极植入真实开放平握盘，但会改变外侧 Cauchy 数据。在正则供体的小邻域，孔径 $\rho$ 的[双握片估计](notes/2026-12-06-e68bc6c3-R473-two-open-grips-and-positive-overlapping-cuts.md)把固定内裁正环四条完整 Cauchy 迹的改变量控制为 $O(\rho^3)$；两侧各在极帽外留一条正环。若原来的全局非线性求解器允许两条正环上紧支的小体力，且在共同 Hölder 球的较弱拓扑连续，[双端体力固定点](notes/2026-12-06-e68bc6c3-R473-two-open-grips-by-exterior-body-forcing.md)即可同时接入两个握盘，无需另算改握后的整条负带逆。须证明这样的求解器，或给出等效的带参数接合证明。同一双握估计已将 R503 的消乘子余量传到这些充分小的真实平握帽：两帽合球面面积（以 $2\pi$ 归一）$<.000051275$，导电张量范数 $<1.000409$。该结论要求环带仍在 R503 实邻域并已完成两端接合。可以取两个真实固定开极盘的闭包之并为 $H$，用实际极间距付 $\operatorname{diam}F_0(H)\ge .2D$。[R494](results/R494-complete-geometry-transfer-to-the-final-phase-corrected-threefold-scalar.md) 把R489整像与法层预算严格转移到最终96模中心。在真实闭解满足径/角加权一阶误差各 $\le2.5\cdot10^{-5}$、Hessian误差 $\le.23$、度量及极帽条件时，可保证旋相完整像分离 $>.21080102$、$D<4.212$、reach $\ge1/7.5$。还要让带握片的整族保住这些余量，并用全像中内在可辨的固定非共面标记或其他论证排除包括反射在内的欧氏全等。单纯旋转材料角及整像刚转仍不能给 $\delta_E>0$。

原固定 $p_0$ 接缝路线仍有独立价值。R469 已有更宽的真首矩横贯零集，R481 把完整接缝写成整条阈值曲线相等，R486 给真实紧无限维正帽族，R491 给负目标的真实正则性和尾价。目前既没有同一帽全部矩为零，也没有覆盖目标整曲线的下界或度。下列各节保留较早路线、对象和已付几何的详细出处。

[完整返回证明](results/R493-an-exact-quadratic-rotation-of-the-complete-corrected-scalar-return.md) · [1923节点标量重生入口](notes/2026-12-06-e68bc6c3-R487-sixth-order-replay.mjs) · [正物理端观测](notes/2026-12-06-e68bc6c3-R487-46-positive-scalar-receipt.json)

## 早先实际推进（R465、R469、R471–R473）

[R465](results/R465-the-entire-R460-single-harmonic-path-and-its-strong-endpoint.md) 已对同一R460 metric的整条 $h_\lambda=-57\lambda\cos4\theta/80000$ 证明真 $C^2$ 连续凸填盘、全盘 $H<3.416,N_z>.42$。固定端点完整38项口对精确谱试场有 $U$ 误差 $<1.373\cdot10^{-13}$、$U_\theta<1.607\cdot10^{-5}$、$C<1.648\cdot10^{-12}$、$M$ 差 $<3.83\cdot10^{-5}$、$C_\theta<1.93\cdot10^{-4}$；固定该输入后R435真握接保任意略放宽误差及shape<3.42。新全λ四次残差/径障碍与首次最大值论证已独审，新谱observer四作业全部成功；旧中断FD观察不算成功。强外口已经支付，仍须同一输入的完整后桥、上帽和全闭几何。

[R472](results/R472-a-certified-wide-positive-curvature-control-at-the-actual-gripped-shoulder.md) 已在同一R464真实握负肩的完整末口支付任意 $0<k_L\le1.60$ 的充分薄真实正转层，整个新下盘最大绝对主曲率<4.95，保持完整像见证>.343及R468上帽避球门。其全角Schur余量已证；它不产生匹配上帽。

[R469](results/R469-a-wider-genuine-first-moment-continuum-and-a-horizontal-zero-exclusion.md) 原位扩至整个 $[11/32,9/16]\times[-1,1]$：两侧真首矩分别 $>244.6659964\cdot10^{-6}$ 和 $<-7.95318948455\cdot10^{-6}$，故同一紧连通零集横贯该完整频率带。t=0及t=1的两外四分之一均已真实排首矩零；低晚 $s\in[3/4,1]$ 有 $d_1<-.8829698266\cdot10^{-6}$。不拼未知连通分量，不假设连续选根；尚须将横贯零集接到实际d2异号区或取得相应二维边界度，再支付全部高矩。

[R471](results/R471-averaged-shape-transfer-for-the-genuine-double-pulse-family.md) 从同一实际平均形及内部纬度能量把全R422矩输入费用由92/97先收为54/57、再收为43/46；后一步的实际平均能量和26纬度段节省已付。低条所有真实首矩零均有 $d_2>9.515508\cdot10^{-6}$，高条均有 $d_2<-8.713912\cdot10^{-6}$。这些仍是两条不同横边上的性质。

整球m2四阶候选的完整云数值超过5%，但仍有未投影Codazzi及空间发展缺口，不能按其有限阶小残差登记存在。R473实际支付三重对称脐极的全模平握插入；它也没有保留外Cauchy不变，完整闭合逆和同一成员的所有几何仍须支付。m2有限非脐极另需自己的握接，不能借三重脐点的缩孔结论。

R466的全角小幅正帽和R470的全幅D4方向图都已成立；后者仍有mean/cos4及完整混合输出要匹配。R468把全匹配正上帽的避球义务变为已证，但匹配本身、全闭diam/reach/握区和定标尚未完成。

## 本会话已经缩短的缺口

当前有两条实际主路，各自的完整接口与几何必须在同一成员上合并。

**握宏盘与真实外桥。** R433 已给正规脐极点的宏观四模精确盘，R435 已用完整内外 Cauchy/period 接出真实平开握区并保外侧平肩。这个内孔接缝已经解决，不应再列成一个未给非线性问题。R437 将同一握盘的全部有序法球提升到 .185，完整像 $\pi/4$ 位移仍 $>.3208$。R436 给同盘有限真负带的第一剪切矩零；R440 证明该零唯一且横截。R442 给一段严格负肩上的真实反馈，可使该矩恒零或跟踪小目标，但径向斜率仍正且增长，其余剪切行仍在。

R443 又核同一负带的完整材料角、时间法向，选择实际握接后 $N_z>.3941$。结合旧盘、两轮高度隔离和短测地比较，**整个同一握负盘已具有 .1722 的所有有序法球**，足付 $D\le5.74$ 的旧盘点对。R441 在同一盘给一个实际空间见证点，旧像避球距离 $>.2908$，真出口对 $t=1$ 的单位斜距 $>.2874$。在低于见证高程加 $.05D$ 的后桥区域维持 $z_s\ge1/\sqrt2$，其余片避球，即可保 $D\le5.74$ 的完整像5%门；高处可自由外伸。这些已付的见证与法球来自同一对象。仍没有实际外桥、闭面直径及涉及新桥的全点对。

R444 已在原正metric支付显式边界邻域 $\sum j^2|h_j|\le.006$ 的真实凸嵌入填盘，涵盖实际测试的两组cos20输入，并可固定新输入后重接R435。原极解析性和全域上下障碍已证；R446已付弱端，R449已付七模整λ真H<5.553；[R454](results/R454-the-complete-pointwise-cauchy-port-of-the-selected-seven-harmonic-positive-filling.md) 进一步付所选七模真正强端U误差<2.501e−14、M<2.55e−5、C<4.01e−13及Cθ<1.60e−4。新负传播及其几何仍须独立认证。

R439 提供同一真实握盘的完整宏观 Dirichlet 球和非均值物理 $C$ 端，外口值及一阶导与填盘相差 $O(\rho^3)$。当前正用其真实方向穿过重标平肩及负带，与满足两 Codazzi 和完整终 $M=0$ 的 $Z$ 参数化联解最后 Gauss 行。它不授任意独立负端 $C,M$，也不自动授第二正帽或完整负传播。只有实际完成整个接合，才能由反射/补帽得到闭嵌入，再核固定握区宏观直径和四个静止标记，排除含反射的全等。宏盘单独的空间旋转尚无 $\delta_E>0$。

[R450](results/R450-a-genuine-sign-changing-angular-curvature-band-on-the-gripped-disk.md) 真双特征整核已跨过Q=0，全χ≤.030主曲率<4.29739，真实帧保U_z>.777/Nz>.425及中心支撑>.474；光滑接续的径向改变须付Gauss零点相容；解析jet锁不排除一般C²或光滑flat departure。[R448](results/R448-a-genuine-nonplanar-twisted-waist-and-full-spectrum-terminal-elimination.md) 的另一端是真非平错相腰和完整双侧平肩，终端整谱行已精确消元。[R453](results/R453-actual-support-and-size-of-the-twisted-waist-with-a-closed-surface-window.md) 证该实际肩的中心支撑>.8967/球半径<2.811，并复用R342给整个闭体的支持/曲率窗口。[R456](results/R456-a-gripped-macroscopic-negative-shoulder-with-positive-angular-curvature.md) 已从新七模真强口接出Q>.164至w≈1.67的真正负肩，整握盘完整像位移>.3026、全负形<4.01、原正形<5.553；这是新的可控真口，不同于旧Q变号端。真正全Gauss桥、两端完整接缝和闭体存在仍是缺口。全h、腰全函数与正/平/负复合应在同一成员上求解，不能只增加局部端。

旧 R424–429/R432 二模非脐盘另有真平肩、完整像斜差 $>.405$、所有法球 .1812；其极与四模握接不能混用。

**冻结负体的全 $C$ 匹配。** R412 在同一真 $Q_*$ 的实际正 metric 路径上取得一条非恒定 $C$ 矩零。R422 整个两脉冲矩形有真实帽，$L<1.658139,\mathrm{shape}<7.27$；R427 输入费用为92/97。R445 已由R438外环/极、3663内环叶及双号各436根格接通真实全盘，$t=0,s\in[0,1/16]$ 全闭条真cos4差 $>3.9461\cdot10^{-6}$。该条根环真交叉已解决。R447高端真d2<−7.906091e−6，给同纵支真d2零；R451横截t=.5又给真正首矩零。二者还不是同一点。R455又在高端同一盘真证d1<−5.57e−6，与已有负d2同存；R457又给低条同一实际盘d1=0且d2>3.9461e−6，并在整条所有d1零点保这个号。高端相应零集合、完整首矩侧面与共同零点继续。R452的全族正holonomy权严格约束mean，全部非恒定矩若零则mean自动零；目前全部 $C$ 行仍未同时为零。

R428 的共同完整匹配后短柱窗口已到 $L<1.659,\mathrm{shape}<8.12,D\le4.100,\mathrm{reach}\ge.1231$，保 held $>.21061,H$ 直径 $>.8385$。这是完整匹配后的装配蕴含，不是正帽存在或零覆盖。

**已闭小支。** R351 完整闭支仍可用；可在同一分支把完整支撑差作为延拓参数并用度排除边界逃逸，但目前没有覆盖宏幅的 properness、边界排除或有效非线性球。其余已证与剩余全函数义务如下，不以增加局部命题替代最终存在。


## R458–R461 后的实际边界

R458 已付真正高条 $t=1,-1/16\le s\le0$ 的首矩零，且整条 $d_2<-3.1445036\cdot10^{-6}$；R457低条所有首矩零的 $d_2>3.9461\cdot10^{-6}$。缺口现在是两条间的真实零集连接或边界度，不能假定可连续选根。全s侧/全t横边射幅已存在，新短条正做完整根环极比较。共同两矩零以后还须所有非恒定矩同时为零，R452才消mean。

R460 已给新.86正规脐核与 $\sum j^2|b_j|\le.0115$ 全谐波真实填盘球；b=0的shape2.230、握接2.24/.18法球不覆盖任意b。实际12h候选具有自己的完整近像几何筛，但全Gauss误差仍非零。原生首尝试的guard失败及终版V8完整BigInt成功均保存，未重跑原R433成功证。

R461的无除Q恒等式 $(wJ)'=w[q\langle S\rangle-k-(u^2+k)\langle\psi^2\rangle/2]$ 已过独立审计；正Q/k下的两个充分门使wJ单调，腰J0。真实负流到真正正尾的全部Q/P、轴高程和空间见证尚未匹配，有限谱接近不够。R462已付一般两端不同真盘的精确方向、完整接缝蕴含及加权相位必要门；它可释放腰反射约束，逆材料向后上端J变号，仍须实际解全中带。R342已有全闭support/reach工具，未给本次缺失的闭成员。

R463已付新R460 metric的全盘内禀最大值门，任何真凸填盘内部曲率迹H<3.416；边界H未被此式控制。新的长温和负肩扩大完整近像窗口，但不授完整闭桥。

R464现把同一真实长握负盘的整像下界提高到.3434，shape<4.78、中心支持>.37、半径<3.35同时成立。新的实际局部见证门只约束后续低处Uz≥.77，z≥1.586后自动避半径.335球。缺失的真正中桥/上帽须满足这个条件或自己的完整像见证，不能继承开盘位移。

## 同一候选上的存在命题

设 $\xi$ 是一次完整选择，包括腰半径与材料角钟、负侧和正侧径向度量，以及需要时三个前沿的位置和系数。对这同一个选择，令 $Q_-(\xi)$ 是真负盘外圈混合二形的原函数，按 R399 的匹配法向定号并固定加法常数。令 $C_-(\xi)$ 为同一外圈的圆向二形，$C_+(\xi,Q_-)$ 为规定该完整混合行、闭至正规极点的真正正帽的圆向二形。当前宏幅路线的充分命题只有一条
$
 \exists\xi\in\mathcal A_{\rm geom}\quad
 Q_-(\xi)\text{ 落在该正帽真实定义域},\qquad
 C_+(\xi,Q_-(\xi))=C_-(\xi)\quad\hbox{在整圈上}.                 \tag{*}
$
这里 $\mathcal A_{\rm geom}$ 要求原有向反射、材料与标架周期、保留足宽的精确圆弧、负带存在嵌入、正帽主曲率及极长等**同一成员**的预算。R385 的插柱、固定标记和反射随后给连通闭面、固定 $g$ 的精确 $C^2$ 连续嵌入族以及含反射的 $\delta_E>0$。R395 的冻结窗有 $D\le4.432$，R401/R404 的守端窗有 $D\le4.445$；在各自适用的共同形状预算下，$H$ 含内点、直径至少 $.900$，$\delta_{\rm hold}>.22358$，reach 至少 $.135$。后两个常数分别严格高于 $.05\cdot4.445$ 与 $.03\cdot4.445$。证明 (*) 就完成题目；选择某一种求零技术不是验收条件。

**哪些门确实已消去。** [R399](results/R399-finite-amplitude-full-physical-mixed-curvature-chart-on-the-R395-disks.md)、[R407](open.md)、[R413](results/R413-classical-root-curvature-and-strong-continuity-of-the-complete-mixed-chart.md) 已给冻结七角 $p=0$ 原负体一张同完整 $B$ 的真实正帽，且真实 $C_+$ 至根连续、全盒有共同 $C^{2/3}$ 界；寻找第二侧全 $B$ 不能再列作这一输入的未知。[R415](results/R415-true-rim-circular-moment-differentiability-under-interior-metric-control.md) 给固定 $Q$ 的正度量变分对真实根矩的导数。[R417](results/R417-open-finite-circular-images-at-the-true-parabolic-rim.md) 在该同一基点及其已证正度量族，给任意有限非恒定 $C$ 矩真局部开像，并给保持已配有限头、下降整个加权尾的实际方向。它的对偶证明还排除了除原四分之一周期泛函以外的光滑湮灭子。[R416](results/R416-local-smooth-positive-root-jets-on-smooth-primitive-arcs.md)、[R418](results/R418-differentiating-the-complete-positive-root-primitive-chart.md)、[R420](results/R420-positive-airy-calderon-symbol-on-the-genuine-physical-jacobi-space.md) 给光滑接收弧的真正正端根 jets、完整 $Q$ 方向的 Hadamard 导数、该 Jacobi 态上的 $-1/3$ 阶 Airy 主行及严格更低阶余项。[R421](results/R421-cross-axis-parametrix-for-the-true-positive-mixed-response.md) 随后给跨 $B=0$ 的正侧参数子和无损的同 $B$ 双侧输入估计，使用实际 $C_+$、$C_-$ 各自的值。[R419](results/R419-smooth-two-foot-coordinates-and-punctured-three-cycle-return.md) 证明 R404 自身三个前沿外的真实双脚及返回图光滑。上述结果消除了真实单侧算子和根正则的存在门。它们没有把零放入一张已证明大小的非线性像。

**不用全逆的存在命题。** 从冻结 $p=0$、同一个 $Q_-$ 出发，找一个保正帽/几何的可容许正度量族，其中
$
 \mathcal E=\tfrac12\sum_{n\ge1}(1+n^2)^{-4}
       |\langle(C_+-C_-)\cos(2n\theta)\rangle|^2
$
有一个可以实施 R417 极部双向变化的局部极小点。R417 的完整尾下降排除 $\mathcal E>0$，而真周期和单号比较排除剩余非零常数。等价的充分方案是取**同一个**几何可容许紧类，在对每一 $N$ 的真实帽上消前 $N$ 个非恒定矩，或使这些矩各自趋零，并保持穿过弱根极限所需的全域同度量控制；由 R396/R413 的同子列紧性和周期再得 (*)。在固定 $N$ 的局部开像不能推出这样的公共紧类；置入任意有界控制球只保证在闭球上取得最小值，还须排除激活边界上的非零最小值。正度量族中第一矩的严格过零即使完成，也只支付 $N=1$。按这条路线，三周期、折点和高频逆都不是必要条件。其核心剩余命题是公共可行域、边界或总步长的控制。

**若采用守端三前沿控制，需合并的命题如下。**

1. 在某一 R404/R409 的真实自洽成员上，先付 $Q_-$ 的整个 R399 盒或另一真正物理正帽图。把守端参数改变后的真实 $C_-$、正度量、两端斜率和几何一起冻结。$p=0$ 的 Q 盒及其正帽数值不能移给 $p_*$；平滑守端腰与另加三前沿的腰也必须区分。自洽三周期及 $ .939<d<.956$ 已证。真实 $G=(F^\phi)^3-\pi$ 的曲率符号、实际需要的翼和扫描范围仅在采用相应 Abel 方案时需要；有限轨道本身不蕴含 $G$ 在整翼恒等。R419 付了去掉前沿后的高阶光滑性。
2. 对这一成员的**完整**几何匹配导数，证明实际腰端到严格负带、径向变分产生的两类特征换支、再到末端简单根的双支传播公式。须给每支相位、非零系数、正负根实际背景、与正侧 R420/R421 同一范数中低阶紧余项。R398 已付特定单侧前沿的首值与首角导；R419 的坐标光滑性也已付。它们均未提供该完整负传播。三个双侧前沿在同一真实周期的兼容需逐支证明，包括反射给的实条件、其主系数的全周乘积和可能的剩余共振。三个独立可选腰系数并不保证三个接收约束在匹配方程中同时消失。
3. 在保硬圆弧的真实控制空间证明整个高频行可解。若消元得到 $u\circ G-u=f$ 且 $u=0$ 于固定弧 $I$，则 $f=0$ 须在 $I\cap G^{-1}I$ **逐点**成立。在无固定点的开翼另有 Abel 钟中双边轨道和的整周期函数条件。须证明实际径向和弧外腰自由度同时支付它们，含两函数块互相反馈、所有符号和两端正则。抽象慢支 Fredholm 引理、有限三脚、冻结共振或单个周期条件均不能单独替代此命题。
4. 对同一完整算子给有限边框（含独立周期/标量及任何前沿相位条件），随后证明可达真实全函数零。可用含当前全残差的有效 Newton 邻域，或有同一几何紧性的延拓/度。若以随控制变化的自洽前沿为坐标，需实际 $S_p\ne0$ 的局部选支或将有限配位一并放入真实的度。小邻域的满射、形式上 Fredholm 指数零、或不同对象上分别很小的残差都不提供此非线性存在。

## 两条候选路线的判断

**已证的闭族 R351。** 设 $P_\alpha,R_\alpha$ 分别为材料圆作用和空间绕极轴的转动，$X_q$ 为 R351 真正闭合的未标记静态嵌入，$X_0$ 为其同材料参数下的轴对称参考。四个峰值不同的定点标记加上同一个材料位移 $b(p)e_z$。因此在旋转族 $F_\alpha=R_\alpha X_q\circ P_{-\alpha}+b e_z$ 上
$$
 d_H(F_\alpha(M),F_0(M))
 \le \sup_{p\in M}|F_\alpha(p)-F_0(p)|
 \le 2\|X_q-X_0\|_\infty.
$$
第二式使用 $R_\alpha X_0\circ P_{-\alpha}=X_0$。当 $q\to0$ 时右端趋零，已证握区直径给 $D>1.5$。故充分靠近该分支起点的所有参数均低于 $0.05D$，即使允许任意转相。四个非共面的峰中心逐点固定、峰值各异，排除了任何非恒等的环境等距配准；水平支撑有非零二次谐波，故该带标族确实非同余。

在同一已闭分支有一个可直接核验的充分条件。记 $h(\theta)$ 为 $X_q(M)$ 沿 $(\cos\theta,\sin\theta,0)$ 的完整支撑函数，$\widehat h_2=(2\pi)^{-1}\int h(\theta)e^{-2i\theta}\,d\theta$。标记只改变竖直坐标，故两个端点的支撑差为 $f=h-h(\cdot-\pi/2)$，满足 $\widehat f_2=2\widehat h_2$。选取相位使二阶系数为正实数可得 $|\widehat f_2|\le(2/\pi)\|f\|_\infty$。支撑差逐向由闭集 Hausdorff 距离控制，所以
$$
 \delta_{\rm hold}\ \ge\ \pi|\widehat h_2|.
$$
若在同一真参数处证明 $|\widehat h_2|\ge .05D/\pi$ 且保留 R351 的握区与厚度界，即完成题目。$D<4.7$ 时 $0.235/\pi$ 是统一充分下界。R351 给出的 $qU_E+O(q^2)$ 无已付有限参数半径或该数值下界。故 R351 所缺的标量虽少，尚无通向验收阈值的有限区间。上式也说明仅把同一小分支重新标定相位不会放大。见 [R351 §II.3–5](results/R351-discarded-side-controls-and-complete-nonlinear-planar-waist-closure.md)。

**冻结腰的宏幅匹配。** 这里的已有几何在完整相接后确实跨过两条数值阈值，R411 已排除一个正度量。对接下来的真实正度量族，R417 允许把整圈匹配写成带实际目标的最小化问题。一个可分解的充分命题如下。令 $K$ 是非空紧的真实可容许帽参数类，固定原负体与 $Q_*$，一切限制到同一几何窗口内，所有非恒定圆矩随参数连续。定义
$$
 d_n(k)=\langle(C_+(k)-C_-)\cos(2n\theta)\rangle,\quad
 E_N(k)=\tfrac12\sum_{n=1}^N(1+n^2)^{-4}d_n(k)^2,\quad
 E(k)=\lim_{N\to\infty}E_N(k),
$$
其中平均使用 $d\theta/(2\pi)$。给定一个真候选 $k_0\in K$，设整个类上 $\|C_+(k)-C_-\|_\infty\le M$。令 $B\subset K$ 包含一切无法证明在 $E>0$ 时沿 $K$ 内可行曲线严格下降的点。若对某个 $N$ 有
$$
 \inf_{k\in B} E_N(k)>
 E_N(k_0)+\frac{M^2}{4(1+(N+1)^2)^4},
 \tag{1}
$$
则存在 $k\in K$ 使整圈匹配。证明如下。Bessel 不等式给 $2\sum_{n\ge1}d_n^2\le\|C_+-C_-\|_2^2\le M^2$，因而 (1) 右端支配 $E(k_0)$，同时 $E_N\to E$ 一致。连续的 $E$ 在 $K$ 上取极小；(1) 排除 $B$，在其余点可行的严格下降排除正极小值。$E=0$ 时所有非恒定矩消失，R389、R394 的四分之一周期与同完整 $B$ 排除剩余非零常数。R417 给潜在的下降方向；曲线留在 $K$ 的可行性和 (1) 的实际验证仍未取得。

寻找 $K$ 时有一个边界限制。若 $K$ 的每个点都能在 $K$ 内双向实施 R417 的全部有限径向变分，则在第一个真实圆矩取最大值处，该矩应既可增大又已最大，矛盾。只需在**与本目标有关**的非零极小处有向内下降；在其他点允许约束激活。(1) 给出了以有限矩在坏边界排除该极小的充分条件。单个端点二矩异号，只能消去一行，不能代替其余可行性条件。现有证据优先支持继续在已付几何的宏幅对象上求真匹配，同时保留 R351 的有限支撑阈值作为另一项明确测试。

## 邻题与文献

- 母题的 R9036 已完成数值标准，固定度量全时相对误差上界仍为 $6.00171258471\,10^{-12}$。R9037 已有另一件精确厚闭球和正的实际内盘倾角 $\Theta$，其定量式给的是材料弦的位移 $2|\sin\Theta|$，未给该成员足够的倾角或本题的整像下界。[母题交接](../visible-flexible-closed-surface/HANDOFF.md)与 [R9037](../visible-flexible-closed-surface/results/R9037-reflected-tilted-disks-in-a-thick-exact-common-metric-sphere.md)。
- larger-amplitude 的 R1320 已给一件数值闭族的全时几何。提交 `5fd51115e3` 新增固定完整目标上 $C^2$ 物理法向方向及接受检验，文中记载基点两个独立网仍测得约 $.00386$、$.00387$ 的误差。new-mechanism 提交 `92ca463d04` 的五个纺锤候选在一次实算后的最大固定度量误差约 $.20007$，滚动球预算也仍有穿入。held-10pct 的 `53e5c95ba3` 更新五个厚度循环和接触源，属于力学计算。[固定目标法向](../visible-flex-larger-amplitude/notes/2026-12-05-c9e73f4a-normal-refinement.md)、[五个纺锤实测](../visible-flex-new-mechanism/notes/2026-12-05-47546445343-a-signed-darboux-height-and-two-integrable-horizontal-coordinates-lower-the-metric-error-on-each-spindle-layout.md)及[厚度循环](https://github.com/Rogerhu12/math-research-public/commit/53e5c95ba3)。
- Boyang Hu, *Smooth isometric bending of a closed sphere* (2026), Theorem A，给光滑精确非同余闭球面族及两个逐点固定区，未给本题的两个比例。Michael T. Anderson, *Local rigidity of surfaces in space forms* (2007) 的一般局部刚性预印本在 arXiv 已撤；它不能用来排除此题。[Hu 定理 A，第 4 页](https://hexagonmath.org/pdf/2611.00534v1#page=4)，[Anderson 撤稿记录](https://arxiv.org/abs/0709.3202)。
