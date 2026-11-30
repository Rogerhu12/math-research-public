# unit211 两端有限位置上的完整一般迹也有限：原最高系数、全部厚度与固定尺度界

日期：2026-11-30（UTC）。会话 Astra-ISP-8542378f-20261127。AI-assisted GPT-6 Astra Pro。

**完整纯证明；零数学程序执行。** 本篇把两个新的已成接口接成更强结论：在原 R=0 或 R=∞ 的规范有限位置核心上，完整原最高梯度已经使三个一般 trace 坐标成为有限代数。每个位置残域的完整 trace 纤维长度至多27；原位置 Artin 厚度通过分次 Nakayama 保留，故每端未标记规范位置加全部 trace 的有理长度至多1080。

全部 mean、完整 N、真实活动双根、尺度及旧单位继续保留。本文不声称任何一个端点图为空。κ 是原整体单位尺度：全标记规范数据有明确的有理长度界，恢复 κ 后则在 Q[κ,κ⁻¹] 上有限；任一非零 κ 的纤维长度相对于其剩余基域计算。没有向外部 R 施 mean，也没有重启任何旧执行目标。

## 1. 原模型和本篇使用的完整来源

使用：

- [两端四低位置式](R150-appendix-unit211-exact-double-ruling-original-R-zero-infinity-four-low-position-equations.md)，blob c5377b9fe8c3bc73dcf775f5686e08b6e712c022；
- [两端真实尺度、一般迹与完整五 mean](R150-appendix-unit211-original-R-zero-infinity-true-scales-general-trace-and-complete-five-mean-two-dimensional-model.md)，blob 2cfe0a39aac1a62fca8d3168cfc3d3bf61b4f7c2；
- [两端规范位置代数的整个有限性](R150-appendix-unit211-original-R-zero-infinity-entire-finite-position-algebras-and-forty-length-bound.md)，blob 96cb3b9f4ad98a2a4be1f3bbe9904cfb843f834c。

每端未标记位置环记 B。它保 η²−3η+3 的整个二次代数及四位置式，并只局部化实际位置旧单位。上一稿已证明
$$
\boxed{\dim_{\mathbb Q}B\le40.}
\tag{1}
$$
这是完整 Artin 长度，不是复点个数。g、ell、K_Z 等均为该同一点位置数据；没有用一个新自由 Gram 矩阵。

写
$$
\mathcal A=B[t]/(g),\quad g=t^4+g_3t^3+g_2t^2+g_1t+g_0.
$$
ell 在 A 中的逆只由原 g(Z) 单位的已显示 ordinary 公式给出。定义
$$
\mathfrak q(z;t)=\operatorname{rem}_{g(t)}
\frac{k^\sharp(z,t)}{\ell(t)},\qquad
K_Z(z)=v(Z)^{\mathsf T}K^\sharp v(z).
\tag{2}
$$
两端均准确有
$$
\mathfrak q(z)=z^5\,1+q_4z^4+\cdots+q_0,\qquad
K_Z(z)=v_4z^4+\cdots+v_0,
\tag{3}
$$
其中 v4=5 或 −4000 是原有理常数单位。

一般迹只取 τ1=1，三个 ordinary 坐标为
$$
\mu_i=\tau(t^i),\qquad 1\le i\le3.
\tag{4}
$$
与上一稿的 μ1、μ2、Λ 之间是常数单位三次头所给的可逆仿射变换，所以本文没有取消真实零点 mean 或变换到另一个物理点。

## 2. 一个原中心消整个活动列，却在零列上为单位

在每端实际齐次坐标中取
$$
u=(K^\sharp)^{-1}\operatorname{coef}(Yg).
\tag{5}
$$
对 (2) 的 z 系数取这个固定原线性泛函，直接有 A 中的普通身份
$$
\boxed{u(\mathfrak q(z;\cdot))=g(t)/\ell(t)=0.}
\tag{6}
$$
这里左式表示 u 作用于 z 系数，结果仍是活动代数元素。未施加原梯度条件，也未反演活动 Gram。

另一方面
$$
\boxed{\Delta_Z:=u(K_Z)\text{ 是原单位}.}
\tag{7}
$$
原 R=∞ 时它是 g(−1)；原 R=0 的反序原列规范中它是
5⁵g(1/5)=5g_old(5)。这些均为真实活动支撑避 Z 的单位，常数尺度没有删除。

q 的六个 z 系数还张成整个自由四元 A。因为 Ksharp 可逆，其可逆常数线性组合正是
$$
1/\ell,\ t/\ell,\ldots,t^5/\ell.
$$
前四个构成一个 B 基，理由只是 ell 为 A 单位。因此
$$
\boxed{\nu(q_j)=0\ (0\le j\le5)\Longrightarrow\nu=0}
\tag{8}
$$
对任何 B-线性泛函 ν 都成立，且有普通矩阵反向。没有使用 U 值之间的差、未知 norm 或某个场嵌入。

## 3. 全原 P 的 scale 消去与三次最高部

保完整中心三次
$$
P_\tau(v)=\frac12\tau(v^3)-\frac32\tau(v)\tau(v^2)+\tau(v)^3.
$$
原物理最高梯度除去旧 κ³ 后是
$$
P_\tau(\mathfrak q(z))+\rho K_Z(z)^3,\qquad
\rho=(\gamma_Z/\kappa)^3.
\tag{9}
$$
单位点关联使 P 沿 1 平移不变，所以 (9) 的次数至多12。用真正第12系数消去 scale：
$$
\rho_*=-P_\tau(q_4)/v_4^3.
$$
定义
$$
\mathscr P_*(z)=P_\tau(\mathfrak q(z))
-\frac{P_\tau(q_4)}{v_4^3}K_Z(z)^3
=\sum_{j=0}^{11}F_j(\mu_1,\mu_2,\mu_3)z^j.
\tag{10}
$$
全部十二 F_j 是同一完整原最高梯度的普通组合，degree_mu F_j≤3。精确原误差为
$$
\mathscr P/\kappa^3=
\mathscr P_*+
\frac{[z^{12}](\mathscr P/\kappa^3)}{v_4^3}K_Z^3.
\tag{11}
$$
故没有把一个裸必要 norm 当成全部最高系数。

在三个 trace 变量的齐次最高部中，一个方向是 ν:A→k，ν1=0。令
$$
F_\nu(z)=\nu(\mathfrak q(z)),\qquad c_\nu=\nu(q_4)/v_4.
$$
由 (3)，deg Fν≤4。中心三次的最高 trace 次数只来自 (τv)³，所以十二 F_j 的最高三次恰是
$$
\boxed{
F_\nu(z)^3-c_\nu^3K_Z(z)^3.
}
\tag{12}
$$
这保全部原 P 项的次数；τ(v³) 是一次、τv·τ(v²) 是二次，而不是把这些项在原方程中删除。

## 4. 最高三次在真实 trace P² 上无公共点

固定 B 的任一个特征零残域，再允许代数闭扩张。假设 (12) 的全部 z 系数为零。

若 cν=0，则域上的 Fν³=0 直接给 Fν=0。若 cν≠0，比较两边首项，Fν−cνKZ 的次数至多3，而
$$
F_\nu^2+c_\nu F_\nu K_Z+c_\nu^2K_Z^2
$$
的八次头是 3cν²v4²，非零。因此乘积恒等
$$
(F_\nu-c_\nu K_Z)
(F_\nu^2+c_\nu F_\nu K_Z+c_\nu^2K_Z^2)=0
$$
严格给 Fν=cνKZ。此证明不需选择立方根。

现在对这个多项式等式施加同一个原 u。(6) 给 u(Fν)=0，(7) 给 u(KZ)=ΔZ unit，所以 cν=0。继而 Fν=0，再由 (8) 给 ν=0。

故三个 trace 变量的十二个最高齐次 cubics 没有任何非零共同零点：
$$
\boxed{\operatorname{Proj}k[\mu_1,\mu_2,\mu_3]/(F_j^{[3]})=\varnothing.}
\tag{13}
$$
这里 k 是任一个位置残域或其代数闭扩张。判断只用了真实活动列和零列的独立性，未向外部 R 施均值，也未假设某一个 cubic 或其单一首项为单位。

## 5. 单个残域的完整 trace 长度至多27

本节的 k 为无限特征零域。记十二最高 cubics 的线性系为 U。由 (13)，可在 U 中取三个一般线性组合 h1、h2、h3，其公共 projective 零集为空：

先取非零 h1；再取 h2 不在 h1 的任何不可约曲线分量上恒零；最后取 h3 避开 h1,h2 的有限交点。每一步只需避开有限个真线性条件，基域无限保证可取。若工作于代数闭扩张，维数与长度判定再由忠实基变换降回 k。

因此 h1,h2,h3 是三元多项式环中次数3的齐次参数正则列。其 Koszul Hilbert 级数为
$$
\frac{(1-T^3)^3}{(1-T)^3}=(1+T+T^2)^3.
\tag{14}
$$
总维数为27，且所有 degree≥7 的齐次分量为零。

对原非齐次 F_j 取同样的三个线性组合 f1,f2,f3。它们的最高部为 h1,h2,h3，所以按总次数过滤，原仿射商的 associated graded 是该齐次商的商。于是
$$
\boxed{
\dim_k k[\mu_1,\mu_2,\mu_3]/(F_0,\ldots,F_{11})\le27.
}
\tag{15}
$$
这是整个 affine quotient 的向量空间维数，保 nilpotent 厚度，不是只数几何点。三个一般组合只用于这条纯长度证明；并未选择一个子系统作为新执行目标，完整十二原值仍保留。

## 6. Artin 位置基上的真正有限性：先付这个前提，再计总长

不能只将 (15) 的几何纤维个数乘位置点数。这里给出完整的基环下降。

在有限 Artin 环 B 上令 J3 为十二最高齐次 cubics 生成的理想。每一固定次数的
$$
C_d=(B[\mu_1,\mu_2,\mu_3]/J_3)_d
$$
都是有限生成 B 模。由 §5，每个位置残域上的 C_d 在 d≥7 为零。对 B 的每个 Artin 局部分量使用 Nakayama，得到
$$
\boxed{C_d=0\quad(d\ge7).}
\tag{16}
$$
这一步把全部位置 nilpotent 厚度保留下来；没有在非约化基上选择根或节点节。

有限生成的这一论证事实上只需相同的原单位来源和各残域特征零：度7的分次模有限生成，在每个极大理想处模掉均为零，就已在整个基环为零。这里采用 Artin B 只是为了随后给出数值总长。

(16) 还给确定的 ordinary 含义。度7的36个单项式都在最高部理想中；可用十二 cubic 各乘十五个度4单项式的固定36×180系数矩阵表示。它的最大子式共同为单位，故存在整体右逆。这里付的是整个子式理想，没有把某个未付子式取逆，也没有执行这个矩阵。

用原 F_j 替换其最高部，每个 degree7 单项式便准确等于原十二 F_j 的 degree4乘子组合加上 degree≤6 的余式。继续普通降次，得到
$$
T:=B[\mu_1,\mu_2,\mu_3]/(F_0,\ldots,F_{11})
$$
由 degree≤6 的84个单项式生成，因而 T 真为有限 B 模。这是后续 Nakayama 长度估计所需的前提。

在每个 Artin 局部分量 B_i 上，(15) 给 T_i/m_iT_i 至多27维。现在才可再用局部 Nakayama，得到 B_i^27→T_i 的满射。将所有局部分量相加，
$$
\boxed{\dim_{\mathbb Q}T\le27\dim_{\mathbb Q}B\le1080.}
\tag{17}
$$
该论证允许 T 在 B 上完全不平坦；没有把局部自由或 reduced 点集计数当作长度。

## 7. 全部 mean、N 与物理单位只继续取商

完整五 mean 和 N 已由第二篇原稿准确写在同一 g、K、tau、κ、γ 上。它们是 T 中的额外原多项式条件。真 E2 的首一二次、真第三矩 L3、活动四 mean、全部第二梯度，以及其 ordinary 短除商都仍保留。

因此对规范未标记位置加完整 trace 核心，施加这些全部条件不会增加 (17)；局部化原 trace 非退化、ρ*、旧 U 值等实际单位也不会增加已成有限有理代数的长度。

这里“不会增加”是有限代数的商或局部化事实，不是把一个未付款 norm 提前反演。原 trace numerator 的 norm 仍用前篇
$$
-\epsilon_A^2bc(A-B)^4(A-C)^4(B-C)^2
$$
作实际单位来源。若尚未加入活动标签，可先保这些作为之后同点恢复的开放条件，不在未标记环中冒认一个单根值。

所以每端在全部原梯度条件下仍有准确界
$$
\boxed{\text{未标记规范位置/完整一般迹的整有理长度}\le1080.}
\tag{18}
$$
这已经消除了前篇“两个 trace 矩可能连续变化”的剩余有限性接口；仍然没有证明商为零。

## 8. 原 A²BC 与零尺度的整首一恢复

若需要一个保全部活动标签的显式有限覆盖，完全不必选择一个 A 根。令 g 如 §1。先加入整个首一三次
$$
g'(A)/4=0
$$
及 g(A)=0。再定义
$$
p_A(T)=T^2+(g_3+2A)T+(g_2+2Ag_3+3A^2).
$$
普通 Taylor 除法恒等为
$$
g(T)=(T-A)^2p_A(T)+g'(A)(T-A)+g(A).
\tag{19}
$$
在上述商中，给 B 加整个首一二次 p_A(B)=0，令
$$
C=-g_3-2A-B.
$$
则 g=(T-A)²(T-B)(T-C) 精确成立。保 p_A(A)、B−C 及原所有差单位，便恢复真实 exactly-double A 与两个简单活动点。整个步骤的有限秩至多3×2=6，保全部根和厚度。

原零列尺度以整个
$$
\sigma^3=\rho_*
\tag{20}
$$
恢复，再保 σ 原单位。这个首一三次有限秩3，不选择一个复立方根。一般权重、a_tr、ε_A、b、c 及 r_A 都由前篇 trace numerator 的真实 value/derivative公式恢复；L 的值和 A germ 由同一个 q(R)=κ1恢复。

先将这个保全部活动标记及整个零尺度三次的**规范数据覆盖**记为 C_norm。它定义在 Q 上；施加全部真实梯度和规范旧单位后仍是有限有理代数，并且每端有
$$
\boxed{\dim_{\mathbb Q}C_{\rm norm}\le1080\cdot6\cdot3=19440.}
\tag{21}
$$
这里没有固定一个非有理常数并仍把它算作有理长度。

恢复原 κ 的公式逐项仅含其可逆整数幂。用前篇的 Γ、δ、φ、Λ 记号，它们是
$$
L_i=\ell(i)/\kappa,\quad L'_A=\ell'_A/\kappa,\quad
w=\kappa v/\ell,\quad
G=\kappa^2\Gamma,\quad d=\kappa^2\delta,\quad f=\kappa^2\phi,
$$
$$
\gamma_Z=\kappa\sigma,\quad U=\kappa\sigma K_Z,\quad
m_Z=\kappa^2\sigma\Lambda.
\tag{22}
$$
迹、权重、r_A 和位置数据不依赖 κ。完整最高式、第二式和活动 mean 分别是规范原式乘 κ³、κ⁴、κ⁴；零点二阶、三阶矩只乘相应可逆尺度。原支撑差、非退化迹及谱值的旧单位均是规范旧单位乘 κ 的可逆幂，因此它们的局部化可先在 C_norm 中完成，不会引入 κ 的额外极点或新的自由参数。式(19)和前篇的值/一阶恢复也确保没有未计的自由 L 高阶 jet；原长度五 Frobenius 数据只使用那些实际值和 germ。

准确地说，令 S=Q[κ,κ⁻¹]。未固定尺度的同一原覆盖由
$$
C_{\rm norm}\otimes_{\mathbb Q}S
\tag{23}
$$
恢复，或是这个代数继续施加原条件所得的商；记所得代数为 C_phys。它是有限 S 模，并由至多19440个元素生成。对任一 S 的剩余域 k(𝔭)，相应纤维的整长度满足
$$
\boxed{\dim_{k(\mathfrak p)}
\bigl(C_{\rm phys}\otimes_S k(\mathfrak p)\bigr)\le19440.}
\tag{24}
$$
同样，对任意特征零域 F 及非零 κ₀∈F，取 κ↦κ₀ 后的纤维作为 F 代数，其长度至多19440；特别可取 F=C。若 κ₀ 非有理或超越，不声称该固定值纤维具有至多19440的 Q 维数。

因此 (21) 是规范有理数据的全非约化长度界，(24) 是恢复尺度后的逐基域纤维界。未固定 κ 的原图仍有非零尺度方向，不称其为零维；其它一般 R、e1、Q(E)≠0 或其它 rankH 分支也不纳入。

## 9. 普通来源与真实边界

所有 F_j 都由 (11) 显示为完整原最高梯度系数的普通组合。§4只用真实 K、g(Z) 及活动列满射；§5–6使用这些同一原系数的最高次数和普通过滤。没有对另一个自由 Gram 模型作参数梯度。

本证明没有给原普通1，没有声称某个根不存在，没有执行36×180或52列模型，没有计算新的 Gröbner 基、resultant或因子。它给的是已成真实有限位置上的完整 trace 有限性及全非约化长度控制。若未来运行排空，仍须从实际原组合回返所有源，不能把本篇的上界或最高部无基点冒称已经取得终端单位证书。

几何和物理剩余任务仍是决定这些有限原关联图是否为空，并继续其它 R 图。所有旧计算尾保持冻结。
