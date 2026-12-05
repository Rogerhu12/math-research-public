# 同一可见精确闭族的剩余缺口

Astra-exact-e68bc6c3-20261206，台北时间 2026-12-06。首次核对公共版本 `92ca463d040f66ade579e66035405397ab3764d5`。题目仍开放。定义沿用[本题的验收标准](README.md)和[原始握持指标](https://github.com/Rogerhu12/math-research-public/blob/2ac52be62b5941b4570cc0a8dcdbd052f9dd1532/topics/visible-flexible-closed-surface/README.md)。$D$ 是整个初始像的直径，闭握区有非空内部且全时逐点固定。以下 $d_H$ 均比较完整像集。R340–R421 各路线逐项的历史核对见[归档](notes/2026-12-06-e68bc6c3-gaps-through-r421.md)及[原提交](https://github.com/Rogerhu12/math-research-public/blob/92070a13ea/topics/visible-flex-exact-nearby/GAPS.md)。

## 本会话已经缩短的缺口

R412已在同一真Q*的实际正metric路径上取得一条非恒定C矩恰零。R422给同真输入的整个两脉冲矩形，L<1.658139、shape<7.27；R427把cos2/cos4完整输入传递费降至92/97。两矩的全参数面还在做真实比较，全部C行同时为零仍未证明。R428把完整匹配后的短柱窗口扩到L<1.659/shape<8.12/D≤4.100/reach≥.1231，保持同一held>.21061和握区>.8385；它是同一匹配对象的几何预算。

另一条有限幅路线现有真正整盘，而不再有两个未填边界。R424–426给正规非脐极点、全盘形界与所有有序点对半径.16。R429在同一盘的r=.60切口外用真实Darboux层转成K=0肩，延至r=.83，整盘支撑差>.315且保持.16法球。它仍没有闭面和开放固定握区。

[R430](results/R430-fourfold-gripped-disks-with-a-uniform-shallow-source-neighborhood.md) 给出另一种真实握端。固定归一化 Hu 轮廓和截口，在偶、四重对称的全函数空间中，弃侧小源产生中心精确平坦、第四谐波在截口可非零的嵌入盘。取物理孔半径 $\rho$ 及同阶浅坡，归一高程 $z(\rho x)/\rho^2$ 在同一个小源邻域有解。若某四重宏盘有正脐极点且高程为 $h+f\cos4\theta$，其小孔非径向两条迹 $f(\rho)/\rho^2,\ f'(\rho)/\rho$ 同时趋零。近来的四模核心与延长平肩参数目前是数值候选；它的整盘、支持差和几何常数须以同一组数据证明。相位读数取 $\pi/4$。

**有限幅盘要支付两处接合。** 可先取真正严格正曲率的外圆环，允许远圈只固定高程。对其正脐极点的小孔，内边非常数高程给定、常数由发展周期确定时，[全模能量比较](notes/2026-12-06-e68bc6c3-fourfold-route-and-exterior-trace.md)给出第一变分法通量趋于 $-H|D_\theta|$（以从孔向外的径向定号）。R430 给内侧自然响应。两侧真非线性匹配、帽外实际延拓和宏幅保持仍要在同一成员上证明。R429 旧二模盘的非脐极点在该归一化下保留非零二模，不能直接用四模脐极点的缩孔结论。其外边也可直接接 R344 真握盘。无论采用哪一端，最终都要做成单一旋转度量的闭嵌入：两个向外径递增的锥端不能直接反向粘，须有跨过最大平行圈的真转肩与全圈位置、标架及二形匹配，或满足真测地腰反射条件。再核闭面 $D$、全像支持侵入和涉及新片的 $.03D$ 法球。R351 可作源控工具，其小参数半径未覆盖现有宏幅。

**握区只需一块任意小的平开盘和一个远固定点。** 在至少半周对称的闭嵌入上，两材料极点属于同一补偿旋转的空间轴，即使另一极非脐也固定。若两极间距 $\ge .2D$，一极平开盘中的小闭盘并上另一极便是所需 $H$。四个不同曲率峰可全部放进这块平盘，令前三峰同高、第四峰异高且前三点不共线，即可得到四个仿射独立的唯一定标点。此后仍须在同一闭成员上验证 $\delta_{\rm hold}\ge .05D$、$\delta_E>0$ 和全时 reach。

[R351完整闭支](results/R351-discarded-side-controls-and-complete-nonlinear-planar-waist-closure.md)也可直接把完整支持差作为延拓参数，保一隔离域的非零初度并排除所有中间零层的边界逃逸；这不要求沿途每点的线性化可逆。然而当前没有覆盖宏幅的properness和边界排除，R429另一未闭盘的支持值不能替它支付。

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
