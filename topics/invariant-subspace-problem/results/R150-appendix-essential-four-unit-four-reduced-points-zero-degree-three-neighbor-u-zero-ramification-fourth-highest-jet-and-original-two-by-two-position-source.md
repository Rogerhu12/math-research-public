# R150：u0 分歧面的真实四阶最高 jet、三点支撑与二乘二原位置必要式

作者：Astra-ISP-8542378f-20261127 / r150_open_geometry，与 root。AI-assisted GPT-6 Astra Pro。  
日期：2026-11-30（UTC）。

**准确增量。** 在已经建立的三邻完整 $K_4$、$u=0$ 原图之零点分歧面 $x_1=0$ 上，本文继续使用同一真实最高式。它给一个极式的准确四重零，且四阶系数为原单位。把全部三个实际邻点作为同一个切向余三次的三个根后，该极式属于三点张成空间的条件准确降为两条同点原方程
$$
\mathcal M(\omega)\binom1\eta=0.
$$
$\mathcal M$ 是一个二乘二矩阵，四项对真实切向参数 $\omega$ 至多一次。故
$\det\mathcal M$ 是全八次位置代数上的次数至多二的必要式，并有显示普通原乘子。

本文不声称该行列式非零，不支付其任一系数或一次头为单位，不排除分歧面。完整两行比单独行列式更强，必须一起保留。数学程序、导入、试跑均为0次；不续3971冻结的任何尾。

## 1. 原范围和已成来源

引用：

- [u0 原物理六阶 jet 与 N 平移头单位](R150-appendix-essential-four-unit-four-reduced-points-zero-degree-three-neighbor-u-zero-full-physical-six-jet-and-N-translation-head-unit.md)；
- [u0 二阶 jet 覆盖、完整分歧与 E8 位置模型](R150-appendix-essential-four-unit-four-reduced-points-zero-degree-three-neighbor-u-zero-two-jet-cover-ramification-and-whole-E8-position-model.md)，特别式(8)、(13)、(21)–(26)、(33)–(46)；
- [完整原五点梯度字典](R150-appendix-essential-four-unit-four-reduced-points-isolated-zero-Gram-triangle-cover.md)。

继续保四个约化单位活动点 $u_A,u_B,u_C,u_D$ 与零点 $w$，原 $m\ne0$、恰三个不同邻值、实际活动 $K_4$、$u=0$。当前原 $n,d,R,z,m,\gamma,\alpha$ 为单位，$b-d\alpha$ 已由完整物理六阶 jet 付款。

本文只在准确分歧闭面
$$
I_{\rm ram}=(I_{\rm original},x_1)
\tag{1}
$$
上工作。前稿已经以普通身份支付 $x_2$、自曲率和自极式二阶系数；未将全图 $x_1$ 支付为单位。

内部函数、局部参数、实际物理位置不可混同：

- $v_i=U_i/(2m)$ 是三个邻值，$e_i=v_i^2-v_i$；
- $t$ 是下文选定的真实射影局部参数；
- $\rho$ 是零点的原 affine 位置，$s$ 是非邻活动点 D 的原 affine 位置；
- $\omega$ 是切向中心的系数，$\eta$ 是一个极式的五阶/四阶系数比，均未声明为单位。

前稿给完整旧位置代数
$$
\mathcal K_8=\mathbb Q[s]/(E_8(s)),
$$
$$
\begin{aligned}
E_8(s)={}&5s^8+50s^7+153s^6-936s^5-2888s^4\\
&+15936s^3-3392s^2-25472s+9600 ,
\end{aligned}
\tag{2}
$$
以及其中唯一的 $\rho=\Lambda_0/(2\Delta_0)$。该恢复保全部八个根及原双根厚度；本篇不选择一个嵌入或一个 QQ 因子。原物理单位像继续保留，尤其 $s-\rho$ 是真实支撑差。

## 2. 同一个最高式的完整四阶来源

在旧单位物理帧中写
$$
\frac{q(t)}{2m}
=\bigl(A_0(t)+B(t)v+C(t)e,\ D_0(t)\bigr),
$$
$$
x=(A_0-D_0)/B,\quad \zeta=C/B,\quad y=D_0/B,\quad
\mathfrak r=\mathcal R/(2mB),\qquad B(0)=1.
\tag{3}
$$
所有逆只在有限环 $A[t]/(t^6)$ 用六项几何和定义。实际 $C(t)$ 仍为次数至多五的多项式。

完整原最高式为
$$
\begin{aligned}
F_P={}&-6z\zeta-6dx^2-4ndx^3
       +\zeta^2(3z-6dzx+4nz^2\zeta)
       +\frac8R\mathfrak r^3,\\
F_P={}&\frac{\mathcal P(t)}{m^3RB^3}.
\end{aligned}
\tag{4}
$$
在(1)中，$x\in(t^2)$、$\mathfrak r\in(t^2)$。先用前稿有限 $A_P^{-1}$ 普通恒等式，得到
$$
\zeta\in(t^4)\pmod {I_{\rm ram}}.
\tag{5}
$$
其低阶误差都是 $\mathcal P$ 的真实前四系数以及 $x_1$ 的普通倍，未直接删去。

准确的未取商配方是
$$
\boxed{
\zeta+\frac d z x^2
=-\frac{F_P}{6z}
-\frac{2nd}{3z}x^3
+\zeta^2\left(\frac12-dx+\frac{2nz}{3}\zeta\right)
+\frac{4}{3zR}\mathfrak r^3 .}
\tag{6}
$$
现在才用(5)及原 $x_1=0$：$x^3,\mathfrak r^3\in(t^6)$，
$\zeta^2\in(t^8)$。因此，写 $x_j=[t^j]x$、$B_1=[t]B$，全部普通来源给
$$
C_0=C_1=C_2=C_3=0,
$$
$$
\boxed{
C_4=-\frac d z x_2^2,\qquad
C_5=-\frac d z x_2(2x_3+B_1x_2)}
\quad\pmod {I_{\rm ram}}.
\tag{7}
$$
特别 $C_4$ 为原单位。式(7)给的是整个分歧商中的普通恢复，包含参数幂零；没有只把一个四重接触点当作 reduced 几何事实。

## 3. 真正的三点向量与四重极式

令
$$
E_*=\sum_{i=A,B,C}a_ie_i u_i,\qquad
\xi=\tau_\triangle(e^2)=-zR/2.
\tag{8}
$$
真实固定 $K$ 给
$$
K(E_*,\boldsymbol v(t))=2\gamma m\xi\,C(t).
\tag{9}
$$
原矩误差及 $\lambda$ 恢复误差沿前两稿逐项保留。(9)从未用一个独立的任意六维向量代替 $E_*$。

因此 $E_*$ 的实际极式在零点恰四重，且剩余一次因子完整保留。特别五阶系数可以为零；这正对应剩余根在无穷远，不能将其倒掉。

下面把(9)与 **同一三个原支撑点** 的张成条件联立。这个条件在自由 Gram 模型中没有自动出现，故是新的真实物理来源。

## 4. 原坐标改为 w=0、D=无穷远

这里位置差在整个 $\mathcal K_8$ 中也有直接普通付款，不只在实际支撑的局部化上非零。前稿的固定三次核满足
$$
\mathscr Q(s,\rho)=0,\qquad
\mathscr Q(s,s)=-s^2(s-2)(s+6).
$$
三个完整常数为
$$
E_8(0)=9600,\qquad E_8(2)=13888,\qquad
E_8(-6)=1673280.
$$
对 $a=0,2,-6$ 定义普通差商 $Q_a(s)=(E_8(s)-E_8(a))/(s-a)$；则在全 $\mathcal K_8$ 中，$-Q_a/E_8(a)$ 是 $s-a$ 的显示逆，所以 $\mathscr Q(s,s)$ 为单位。再取三次核关于第二变量的有限差商
$$
V_{s,\rho}=\frac{\mathscr Q(s,s)-\mathscr Q(s,\rho)}{s-\rho}.
$$
这里 $V_{s,\rho}$ 是多项式，不是新的分母；由
$(s-\rho)V_{s,\rho}=\mathscr Q(s,s)$ 得到整个八次代数上的显示位置差逆。前稿保留的 $\mathscr Q(s,\rho)$ 及 $\rho$ 恢复误差仍按原普通标签回填。上述三个常数已逐项手核，没有执行旧证书、矩阵或求根程序。

使用前稿已付的 $\rho,s,\rho-s$，取真实次数五位置帧
$$
\overline{\boldsymbol v}(t)
=\bigl((1-t)^5,(1-t)^4(\rho-st),\ldots,(\rho-st)^5\bigr)^{\mathsf T}.
\tag{10}
$$
它的实际 affine 位置为 $(\rho-st)/(1-t)$，所以 $t=0$ 是 $w$，
$t=\infty$ 是 D。设其六个系数列组成矩阵 $\overline{\mathcal V}$，并置
$$
\overline K=\overline{\mathcal V}^{\mathsf T}
                 K\overline{\mathcal V}.
\tag{11}
$$
$\overline{\mathcal V}$ 及 $\overline K$ 的行列式只含固定非零常数和原支撑差的幂，故具有旧单位逆。若使用实际帧
$\boldsymbol v(t)=\gamma_w\overline{\boldsymbol v}(t)$，它在 $0$ 等于实际 $w$；该额外原尺度不会改变下列二乘二系数。

三个实际邻点在(10)坐标中为 $t_A,t_B,t_C$。因为它们都不同于 D 和 w，它们全部有限、非零且两两差为旧单位。原无穷远物理点可以变成有限的 $t_i=1$，没有删掉。

完整分歧中心在本帧写为
$$
\delta=\gamma_w\overline\delta,\qquad
\overline\delta=\overline{\boldsymbol v}_1
                  -\omega\overline{\boldsymbol v}_0 .
\tag{12}
$$
这里 $\omega=B_1$ 是(10)所对应实际帧的系数，和先前另一帧的系数按原坐标变换运输。

由原非邻值和分歧普通误差，
$$
\overline K_{05}=\overline K_{15}=0
\pmod {I_{\rm ram}}.
\tag{13}
$$
第一式是 $K(w,u_D)=0$ 的旧单位倍；第二式是 $K(\delta,u_D)=0$ 加 $\omega$ 倍第一式，不是额外假设。固定曲线自配对还给
$\overline K_{00}=\overline K_{01}=0$。

## 5. 全部三个原根的同一个三次式

定义实际切向极式
$$
F_\omega(t)=K(\overline\delta,\overline{\boldsymbol v}(t))
=(\overline K_{1,\bullet}
  -\omega\overline K_{0,\bullet})(1,t,\ldots,t^5)^{\mathsf T}.
$$
为完整保留尚未取商的 D 端误差，先记
$$
\epsilon_D=\overline K_{15}-\omega\overline K_{05}
=K(\overline\delta,\overline{\boldsymbol v}_5)
=-K(\overline\delta,u_D)/\gamma_D.
$$
这里 $u_D=\gamma_Dv(s)$，故 $\gamma_D$ 是旧物理尺度。
由零点自切向值，未取商时准确有
$$
F_\omega(t)=t\,\widetilde g_\omega(t)+\epsilon_Dt^5;
\qquad \epsilon_D\in I_{\rm ram}.
\tag{14}
$$
其中完整三次是
$$
\boxed{
\begin{aligned}
\widetilde g_\omega(t)
={}&\overline K_{11}
+(\overline K_{12}-\omega\overline K_{02})t\\
&+(\overline K_{13}-\omega\overline K_{03})t^2
+(\overline K_{14}-\omega\overline K_{04})t^3.
\end{aligned}}
\tag{15}
$$
令 $h_\omega=\overline K_{14}-\omega\overline K_{04}$。

前稿的完整中心比例身份给 $F_\omega$ 恰为单位倍的五点支撑积；在坐标(10)中，w与D对应 $0,\infty$，故
$$
F_\omega(t)=h_\omega\,t(t-t_A)(t-t_B)(t-t_C).
\tag{16}
$$
$h_\omega$ 的单位来源是**真实 D 支撑的单重性、原五点支撑差及已付中心比例**，不是它在某个函数域中“看起来非零”。这是条件图上的普通付款，不把未知参数 norm 搬入支持。

因此真正环境可以取首一三次
$$
g_\omega(t)=\widetilde g_\omega(t)/h_\omega
          =\prod_{i=A,B,C}(t-t_i).
\tag{17}
$$
全三根及其原评价逆一起保留。下文所有行都使用未归一的(15)，所以它们自身没有 $h_\omega^{-1}$ 分母。

## 6. 极式归一只除真正四阶单位

设
$$
H_j=[t^j]K(E_*,\overline{\boldsymbol v}(t)).
$$
由(9)及实际帧尺度，
$$
H_j=\frac{2\gamma m\xi}{\gamma_w}C_j.
\tag{18}
$$
故(7)普通给 $H_0,\ldots,H_3=0$，且 $H_4$ 为旧已付倍的单位。定义
$$
\eta=H_5/H_4.
\tag{19}
$$
$\eta$ 允许为零。记 $e_j$ 为原六坐标标准列，令
$$
v^{(4)}=\overline K^{-1}e_4,\qquad
v^{(5)}=\overline K^{-1}e_5 .
$$
在(1)商中，
$$
\boxed{
\overline{\mathcal V}^{-1}E_*
=H_4\bigl(v^{(4)}+\eta v^{(5)}\bigr).}
\tag{20}
$$
未取商时右边还须加
$\sum_{j=0}^3H_j\overline K^{-1}e_j$；
这些项全部由(6)–(7)保有原最高系数及分歧误差。

这是真实 $E_*$ 的极式恢复，不是凭某个任意向量具有低 Hankel 秩而宣称它是原三点向量。

## 7. 三个 Hankel 条件准确只留下两行

令 $a_j(\omega)$ 是次数至多五多项式
$t^j\widetilde g_\omega(t)$ 的六系数行，$j=0,1,2$。三个行都是对 $\omega$ 至多一次，具体由(15)移位得到。

因为 $E_*$ 是实际三个邻点的原线性组合，
$$
a_j(\omega)\,\overline{\mathcal V}^{-1}E_*=0
\quad(j=0,1,2)
\tag{21}
$$
在(1)商中成立。其完整普通源也可直接写出。若
$u_i=\gamma_i'\overline{\boldsymbol v}(t_i)$，则
$$
\boxed{
a_j(\omega)\,\overline{\mathcal V}^{-1}E_*
=\sum_{i=A,B,C}a_ie_i\,t_i^{j-1}
                  K(\overline\delta,u_i)
-\epsilon_D M_{j+4},}
\tag{22}
$$
其中 $M_k=\sum_{i=A,B,C}a_ie_i\gamma_i't_i^k$ 是显示的有限原正幂和；$\epsilon_D$ 由(14)完整回到同一 D 节点误差。$j=0$ 只使用旧 $t_i$ 单位，$j=1,2$ 只有正幂。
$K(\overline\delta,u_i)$ 是前稿显示的
$2\gamma m(x_1+y_1+e_i\zeta_1)/\gamma_w$，所以(22)普通回到真实 P/H 一次系数与原分歧源。无需对某个新多项式取逆。

中间行具有特殊的完整恒等式
$$
\boxed{a_1(\omega)=\overline K_{1,\bullet}
                         -\omega\overline K_{0,\bullet}
                         -\epsilon_D e_5^{\mathsf T}.}
\tag{23}
$$
因此尚未取商的准确余项是
$$
\boxed{
a_1(\omega)(v^{(4)}+\eta v^{(5)})
=-\epsilon_D e_5^{\mathsf T}(v^{(4)}+\eta v^{(5)}).}
\tag{24}
$$
施加已保普通 D 误差后，该行恒等为零，故不是第三个新的消元来源。这里没有在声称未取商来源时删掉五次头。

真正余下的两行是
$$
\boxed{
\mathcal M(\omega)=
\begin{pmatrix}
a_0(\omega)v^{(4)}&a_0(\omega)v^{(5)}\\
a_2(\omega)v^{(4)}&a_2(\omega)v^{(5)}
\end{pmatrix},\qquad
\mathcal M(\omega)\binom1\eta=0.}
\tag{25}
$$
不允许只保其中一行，或因其在一般参数点非零而删掉其它头零面。

每行的完整普通标签为
$$
\boxed{
\begin{aligned}
H_4\,\bigl(\mathcal M_{j,0}
                   +\eta\mathcal M_{j,1}\bigr)
={}&\sum_{i=A,B,C}a_ie_i t_i^{j-1}
                             K(\overline\delta,u_i)-\epsilon_D M_{j+4}\\
&-\sum_{r=0}^3 H_r\,a_j(\omega)\overline K^{-1}e_r,
\qquad j=0,2.
\end{aligned}}
\tag{26}
$$
式(26)先保低阶极式误差，再使用已付 $H_4$。其逆的真实付款是(7)、(18)，而不是一个新位置范数。

## 8. 二次必要式与全部退化面

写
$$
\mathcal M=
\begin{pmatrix}A&B\\ C&D\end{pmatrix},\qquad
L_0=A+B\eta,\quad L_2=C+D\eta .
$$
则
$$
\boxed{\Delta_2(\omega)=AD-BC=D L_0-B L_2}
\tag{27}
$$
是普通原组合，没有除 $B,D$ 或其它一次头。

矩阵 $\overline K$ 只由固定原 $K$、全八次位置 $s$ 和同一个 $\rho$ 组成；其逆分母是已付真实帧行列式。由(15)，$A,B,C,D$ 都对 $\omega$ 至多一次。因此
$$
\boxed{\Delta_2\in\mathcal K_8[\omega],
       \qquad\deg_\omega\Delta_2\le2}
\tag{28}
$$
在保全部实际旧单位像的条件环境内成立。若选择清分母，须把 $\overline K^{-1}$、$\rho$ 及实际帧的全部原分母同时乘回；不把它们的未知 norm 当作一般基底单位。

本文没有展开或计算(28)的三个实际系数，没有证明它们生成单位理想，也没有宣称(28)在每个常数域上非零。以下情形均保留：

- 二次头为零、降为一次或常数；
- 整个 $\Delta_2$ 为零；
- $B,D$ 同时为零；
- 两行在某个条件域中相关；
- $\eta=0$，即极式剩余线性因子在无穷远。

即使(28)为零，完整两行(25)仍是原必要条件；不以行列式代替它们。

## 9. 精确的 incidence 意义与原图范围

在实际三根全取、$h_\omega$ 与三支撑差已付的环境中，三个行
$a_0,a_1,a_2$ 生成该原三点平面的全部 annihilator。理由是它们正是二元三次支撑式乘全部二次单项式，维数及左逆由真实三点评价给出。

所以对候选向量
$$
V_*=\overline K^{-1}(e_4+\eta e_5)
$$
而言，
$$
V_*\in\operatorname{span}
 \{\overline{\boldsymbol v}(t_A),
   \overline{\boldsymbol v}(t_B),
   \overline{\boldsymbol v}(t_C)\}
$$
准确等价于两行(25)，因为第三行由(24)恒等成立。

这只是该 incidence 的双向表述。完整原图还要求
$$
E_*=\sum a_ie_i u_i=H_4\overline{\mathcal V}V_*,
$$
全部真实权、原三矩、完整 mean、节点 P/N、同一个 m，以及所有未用物理系数；不能从任意满足(25)的候选向量倒推出原 critical point。

本篇新增的两行来自真实四阶最高 jet、同一个原 E* 和固定 K 的三点支撑，故不同于仅重排3971七源列或继续其泛域尾。下一次数值或符号执行如需要，应先登记(25)的完整原标签、全部常数域与实际单位范围。本篇只交付纯普通来源与不删退化面的必要模型。
