# 原材料核心的条件浮点前向预算与成功反演的后验界

## 范围与真实执行

本条推进 R106 尚未支付的浮点层，不重算 R102 的真实系数、正曲率半径下界、理想 Gauss 核或已经完成的 weighted／position／supplied jet 预算。独立源码为 [material_core_elementary_forward_bounds.py](../scripts/resume_20261128/analytic/material_core_elementary_forward_bounds.py)。它只用 `Fraction`、整数运算及原完整系数报告，未导入 NumPy，未构造核心、生成规则、求值数值场、组装 Jacobian 或运行 BVP。

2026-11-29 01:59:12 UTC 的完整外部报告已落盘，内部计时为 0.034724727 秒，记录的进程峰值为 13772 KiB。原工具回包在会话上下文截断后未保留可独立读回的退出码，因此本条只登记**报告完整写出及随后只读核对成功**，不补造原工具退出码。源码、原材料源、原支持函数源、两个已有 R102 报告、完整系数与结果均在报告中逐项绑定。伴随小 JSON 只保留这些来源、执行范围和四个向上有理端点；科学系数及长有理数全部留在外部报告。

本条实际计算的结论是：对于原 `PlanarSupportCore.evaluate` 的**成功最终残差检查**，若下述基本运算及正弦原语合同成立，则每个返回的反演角满足

$$
|\widehat\varphi-\varphi(\theta)|\le C_0+C_s\varepsilon_{\sin}.
\tag{1}
$$

本条没有给 $\varepsilon_{\sin}$ 赋值，没有证明历史或当前 NumPy/libm 的统一误差，也没有证明当前运行时确实满足所声明的浮点环境。因而 (1) 是具有已付完整真实系数的条件后验界，不是原有限核心已经获得完整前向误差证书。

## 1. 基本运算合同及与理想求积的分层

令

$$
u=2^{-53},\qquad \eta=2^{-1075}.
$$

对下面涉及的每个基本实运算，条件为 binary64 的 round-to-nearest、ties-to-even、渐进下溢、无溢出，并采用

$$
|\operatorname{fl}(z)-z|\le u|z|+\eta.
\tag{2}
$$

源码的 `round_binary64` 用有理数精确选择正常数或次正常数间距，并以整数余数处理 ties-to-even。它是 (2) 所声明环境的**精确模型**；没有从计算机当前舍入模式或某次 NumPy 调用反推该环境已经成立。符号零的位形不参与本条实数误差，但实际数组来源的字节身份仍由独立捕获协议处理。

理想 Gauss 求积、实际规则的节点／权扰动、实际仿射点、点值函数浮点误差、逐点权和、累计表与中心是不同责任。R106 的 Peano 测度余项只支付其中的积分层。已有独立 binary Gauss12 reference 也仍须与真实对象的十二个 `gx/gw` 位形逐项匹配，才能移用到该对象；本条不以 reference 代替对象捕获。

设某个真值 $x$ 与计算值 $\widehat x$ 已有

$$
|x|\le M_x,\qquad |\widehat x-x|\le E_x.
$$

源码以 `Bound(M_x,E_x)` 表示它们。和、积、商分别可取

$$
E_{x+y}\le E_x+E_y+u(M_x+M_y+E_x+E_y)+\eta,
\tag{3}
$$

$$
\begin{aligned}
T_{xy}&=M_xE_y+M_yE_x+E_xE_y,\\
E_{xy}&\le T_{xy}+u(M_xM_y+T_{xy})+\eta,
\end{aligned}
\tag{4}
$$

以及在 $|y|\ge d>E_y$ 时

$$
E_{x/y}\le
\frac{E_x+(M_x/d)E_y}{d-E_y}
+u\frac{M_x+E_x}{d-E_y}+\eta.
\tag{5}
$$

式 (3)–(5) 由输入差的直接展开、计算分母的下界 $d-E_y$ 和一次 (2) 得到。减法采用同样的绝对值预算；不能用它宣称相消后的相对误差很小。

## 2. 原完整权和、累计与仿射点

记

$$
\gamma_n=\frac{nu}{1-nu},\qquad
\zeta_n=\frac{n\eta}{1-nu},\qquad nu<1.
$$

给定全部 $N$ 个实际权 $w_i$ 和点值预算 $|f_i|\le M_i$、$|\widehat f_i-f_i|\le E_i$，若原权和由至多 $2N$ 次乘／加的直接归约树完成，则

$$
\begin{aligned}
M&=\sum_{i=1}^N|w_i|M_i,\qquad
E=\sum_{i=1}^N|w_i|E_i,\\
\left|\operatorname{fl}\!\left(\sum_iw_i\widehat f_i\right)-\sum_iw_if_i\right|
&\le E+\gamma_{2N}(M+E)+\zeta_{2N}.
\end{aligned}
\tag{6}
$$

证明是沿每个乘／加路径展开 (2)；每项经历的路径长度不超过总运算数，乘性积由 $1/(1-2Nu)$ 包围，所有加性下溢项同样累加。该界不依赖具体线性或成对相加次序，但要求实际实现属于所声明的直接归约模型；没有在本条审计 BLAS/SIMD 的运行时选择。

对全部 $p$ 个已算增量的前缀和，令 $M^{(p)}=\sum_{i\le p}M_i$、$E^{(p)}=\sum_{i\le p}E_i$，同理

$$
E_{\mathrm{prefix},p}\le E^{(p)}+
\gamma_{p-1}(M^{(p)}+E^{(p)})+\zeta_{p-1}.
\tag{7}
$$

`complete_cumsum_prefixes` 保留每个前缀，未用最后总和替代所有查询。它覆盖原 `omega_grid` 与 `position_grid` 的累计层；应用时必须输入每个实际分片的完整增量误差，原接头、额外网格点、所有参数列以及最后查询的局部积分仍不可省略。

`source_affine_node` 对实际 binary64 的 $a,b,g_x$ 精确模拟原表达式的每次舍入：

$$
\begin{aligned}
s&=\mathrm{RN}(a+b),&m&=\mathrm{RN}(s/2),\\
w&=\mathrm{RN}(b-a),&v&=\mathrm{RN}(wg_x),\\
t&=\mathrm{RN}(v/2),&x&=\mathrm{RN}(m+t).
\end{aligned}
\tag{8}
$$

weighted 内层若还有真实 `halfperiod` 的加法，则再模拟 $\mathrm{RN}(\widehat L+x)$。返回值与同一 literal $a,b,g_x,\widehat L$ 的精确仿射点作差，**没有把这些 literal 端点直接等同理想等宽分片端点**。后一个差仍需 R106 的接头／collar 合同。

`source_gauss_real_component` 使用全部十二个原未归一化 `gw`，按原 `einsum`、乘 `b-a`、除二的顺序组合 (4)–(6)。它支付给定点值预算下的一个实分量。复向量及全部物理参数列须分别付齐，再用完整欧氏／Frobenius 合同组合；它没有代替尚未输入的点值误差。

以上 API 已随源码保存，**本次实际计算没有调用它们去假造未捕获的原仿射点、累计表或中心**。

## 3. 原成功反演的真实变量与精确系数

设原完整支持系数为 $a_j$，$m_j=3j$，定义真实材料弧长函数

$$
A(\varphi)=\varphi+\sum_{j=1}^M c_j\sin(m_j\varphi),
\qquad c_j=\frac{(1-m_j^2)a_j}{m_j}.
\tag{9}
$$

$\varphi$ 是支持函数的正常角，$\theta=A(\varphi)$ 是基底材料弧长参数。$m_j$ 不是有限前缀计算图中的 $\psi$ bin。R102 给出同一完整系数的严格全角下界

$$
A'(\varphi)=\rho(\varphi)\ge\rho_*>0.
\tag{10}
$$

故 $A$ 在实轴严格递增、满射，存在唯一逆函数，且逆函数 Lipschitz 常数不超过 $1/\rho_*$。这不依赖原 Newton／二分迭代使用的浮点 $\rho$ 是否精确。

原 `_arc` 表达式实际函数名为 `PlanarSupportCore.arc`，先形成完整频率矩阵，再调用正弦及全部列点积。对两个现有输入，$m_j^2<2^{53}$ 且整型平方无溢出，因此频率及 $1-m_j^2$ 可精确表示。在 (2) 的环境内，其字面系数为

$$
\widehat c_j=\mathrm{RN}\!\left(
\frac{\mathrm{RN}((1-m_j^2)a_j)}{m_j}\right).
\tag{11}
$$

本次用精确有理 RN 模型逐项支付全部 24 或 32 个系数，包括首个物理 $q=a_1$ 和最高列；未从标量 $q$ 代替多模系数。若后继采用固定形状的 $a_j(q)$、solver `pscale` 或 `log q` 坐标，它们的全链式变换仍须另接，(9)–(11) 不自动成为该参数列的导数。

定义可实际计算的非负有理数

$$
C=\sum_j|c_j|,\quad S=\sum_j|\widehat c_j|,\quad
S_m=\sum_jm_j|\widehat c_j|,\quad
B=\sum_j|\widehat c_j-c_j|.
\tag{12}
$$

## 4. 正弦原语的显式条件与最终残差

只对实际参与最终残差的有限正弦参数，保留明确原语合同

$$
|\widehat{\sin}(z)-\sin z|\le\varepsilon_{\sin}.
\tag{13}
$$

这里 $\varepsilon_{\sin}\ge0$ 是**未赋值的待付常数**。不能把经验 ULP、通常正确舍入或另一次库调用当成 (13) 的证明。原迭代中用了余弦，但下述成功残差蕴含只需要最终正弦误差和独立真 $\rho_*$；它不需要证明全部 80 次迭代的收敛，也不需要给余弦误差赋值。

设目标满足 $|\theta|\le U$，返回值的绝对大小为 $\Phi=|\widehat\varphi|$。频率乘法及正弦的 Lipschitz 性给出

$$
|\widehat{\sin}(\mathrm{fl}(m_j\widehat\varphi))-
\sin(m_j\widehat\varphi)|
\le\varepsilon_{\sin}+u m_j\Phi+\eta.
\tag{14}
$$

令 $g=\gamma_{2M}$、$h=\zeta_{2M}$，$\widehat D$ 是原完整浮点点积。由 (6)、(12)–(14)，

$$
\begin{aligned}
|\widehat D-D|&\le
uS_m\Phi+B+S\eta+gS+h+(1+g)S\varepsilon_{\sin},\\
|\widehat D|&\le (1+g)S+h+(1+g)S\varepsilon_{\sin}.
\end{aligned}
\tag{15}
$$

原 residual 是先算 $\mathrm{fl}(\widehat\varphi+\widehat D)$，再减目标并舍入。因此再加两次 (2)，得到

$$
|\widehat r-(A(\widehat\varphi)-\theta)|
\le a\Phi+b_0+b_s\varepsilon_{\sin},
\tag{16}
$$

其中

$$
\begin{aligned}
D_0&=(1+g)S+h,\\
a&=uS_m+u(2+u),\\
b_0&=B+S\eta+gS+h+u(2+u)D_0+uU+(2+u)\eta,\\
b_s&=(1+u)^2(1+g)S.
\end{aligned}
\tag{17}
$$

设 $\tau$ 是源码 literal `3e-13` 的精确 binary64 有理值。原函数在循环后重新算全 residual，并在

$$
\max|\widehat r|>\mathrm{fl}(\tau\max(1,\max|\theta|))
$$

时抛异常。对有限值的真实成功返回，因而

$$
|\widehat r|\le R=(1+u)\tau\max(1,U)+\eta.
\tag{18}
$$

这使用原最后较宽的成功门；没有把内部 `8*eps` 的早停条件强加到没有早停的点，也没有改原阈值。

## 5. 消去未知反演角大小并得到完整后验界

由 (9) 有 $|A(\varphi)-\varphi|\le C$。用 (16)–(18) 即得

$$
\Phi\le U+C+R+a\Phi+b_0+b_s\varepsilon_{\sin}.
$$

本次准确有理计算核过 $a<1$，故

$$
\Phi\le\frac{U+C+R+b_0+b_s\varepsilon_{\sin}}{1-a}.
\tag{19}
$$

将其代回 (16)，再用 (10)，得到完整闭式

$$
\boxed{\quad
|\widehat\varphi-\varphi(\theta)|
\le
\underbrace{\frac{R+b_0+a(U+C)}{(1-a)\rho_*}}_{C_0}
+\underbrace{\frac{b_s}{(1-a)\rho_*}}_{C_s}\varepsilon_{\sin}.
\quad}
\tag{20}
$$

此证明不需要假设计算的 bracket 正确，也不根据迭代次数估计误差。$C_0$ 包括原成功阈值和基本运算预算，不是纯舍入误差。$U$ 是明确条件；本次取 $U=3$，没有宣称它覆盖任何任意传入的完整角查询。

两个原完整输入实际产生的向上有理端点如下。表中每个有限小数均为精确有理端点，展示值不是新的浮点证书。

| 原输入及其真实角色 | 完整物理列数 | $C_0$ 上界 | $C_s$ 上界 |
|---|---:|---:|---:|
| $\lambda=.128$，M24，历史原全门 accepted | 24 | $1.23712053653\times10^{-12}$ | $0.0699234781658$ |
| $\lambda=.256$，M32，原 BVP/RMS/BC 返回但 metric 失败，未 accepted | 32 | $1.68365222408\times10^{-12}$ | $0.128954724593$ |

两行是两个各自完整物理系数输入的条件界，不能转贴为当前 M40 场的数值结论。当前主求解保持原输入、原门与唯一 owner。

## 6. 单位复指数与中心的不同责任

对真实相位 $\phi$ 及计算相位 $\widehat\phi$，若完整相位误差为 $E_\phi$，且实际复指数原语另有

$$
|\widehat{\exp}(i\widehat\phi)-e^{i\widehat\phi}|
\le\varepsilon_{\exp i},
$$

则

$$
|\widehat{\exp}(i\widehat\phi)-e^{i\phi}|
\le\min(2,E_\phi)+\varepsilon_{\exp i}.
\tag{21}
$$

`unit_complex_error` 强制提供第二个参数，没有默认零值。weighted 的真实曲率及物理参数列还使用余弦、除法及多模链式；其各自原语误差须由 (3)–(5) 与完整 R102 导数界继续传递，不能只将 (20) 当成所有 supplied jets 已付。

另一方面，**已有中心输出**可以通过精确残差绕过对原 `expm1` 和复除法的精度猜测。令真实三重旋转分母

$$
D_*=-\frac32+i\frac{\sqrt3}{2},\qquad |D_*|=\sqrt3,
$$

真实完整一扇区位置增量为 $P_*$，真实中心为 $c_*=P_*/D_*$。若现有对象的实际 `_position_grid[-1]` 为 $\widehat P$、实际 `_origin` 为实数 $\widehat c$，且已有**完整复欧氏**端点误差 $|\widehat P-P_*|\le E_P$，则直接恒等式给出

$$
|\widehat c-c_*|
\le\frac{|D_*\widehat c-\widehat P|+E_P}{\sqrt3}.
\tag{22}
$$

用整数平方根得到 $l<\sqrt3<h$ 后，可取

$$
\begin{aligned}
r_c={}&|-3\widehat c/2-\Re\widehat P|\\
&+\max\{|\widehat c l/2-\Im\widehat P|,
          |\widehat c h/2-\Im\widehat P|\},\\
|\widehat c-c_*|&\le (r_c+E_P)/l.
\end{aligned}
\tag{23}
$$

该步骤只读取已有计算输出并作有理包围，不重新调用 `expm1`、除法或核心积分。即使原复除法及取实部有误差，它们也已体现在 $D_*\widehat c-\widehat P$ 中；没有把它们设为零。

这里 $E_P$ 必须指向真实数学扇区端点 $2\pi/3$：原 literal `period` 与数学周期的差、完整 position 积分、weighted 内层误差、全部点算术、累计及参数列均必须包含。不能仅用在 literal 终点上的求积误差替代它。R106 的 endpoint collar 可以承担相应差额，但本条尚未输入实际完整 `_position_grid[-1]` 或 `_origin`，故 (22)–(23) 目前是可直接消费真实输出的接口，而不是已经得到某个实际中心误差数值。

## 7. 接回 R106 的最小输入及未付范围

后继无须重做本次系数预算或理想积分结果。最小的新增真实输入是：原对象实际 `gx/gw` 与面板／半周期 literal、相关点查询和最终成功 residual 的定义范围、已有累计与中心输出，以及能覆盖实际参数域的明确正弦／余弦／复指数误差证书。参数链必须保持原所有物理列，再接 solver `pscale`／`log q` 坐标。

若原求解自然构造了对象，可用既有只读 metadata 观察器在原 `initial` 返回后捕获；普通 metadata 失败不得拒绝原求解，更不能为捕获额外构造核心或改原字段。当前普通盘 retained-CSR 主线由 design 唯一运行，本条不读取、保活或改变其完整因子。

本条已经实际支付的是两个原完整系数输入的 (11)–(20) 有理常数，并给出可执行的基本运算、完整仿射、求和、累计与中心残差 API。尚未支付的运行时舍入／原语误差、实际对象位形匹配与完整点值传播，均不能被源码准备或本条四个标量替代。
