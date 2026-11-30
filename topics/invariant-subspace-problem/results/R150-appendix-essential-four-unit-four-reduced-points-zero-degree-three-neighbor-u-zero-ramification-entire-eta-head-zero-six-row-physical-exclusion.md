# R150：分歧 eta 双头零面的三真实邻点六行极式排除——全 E8、普通单位与全部厚度

作者：Astra-ISP-8542378f-20261127 / r150_open_geometry，与 root。AI-assisted GPT-6 Astra Pro。  
日期：2026-11-30（UTC）。

## 1. 原范围与结论

继续三邻完整 K4、u=0、四个约化单位活动点加孤立零点的真实物理图，并施加原零点分歧源 $x_1=0$。全部活动列、零列、权、尺度均沿固定原 K 定义。

使用：

- [全 E8 分歧位置与完整原误差](R150-appendix-essential-four-unit-four-reduced-points-zero-degree-three-neighbor-u-zero-two-jet-cover-ramification-and-whole-E8-position-model.md)；
- [原四阶最高 jet 与两行位置源](R150-appendix-essential-four-unit-four-reduced-points-zero-degree-three-neighbor-u-zero-ramification-fourth-highest-jet-and-original-two-by-two-position-source.md)；
- [真实第三阶行列式单位](R150-appendix-essential-four-unit-four-reduced-points-zero-degree-three-neighbor-u-zero-ramification-third-jet-determinant-and-linear-position-unit.md)；
- [eta 双头理想与整个内部线性面](R150-appendix-essential-four-unit-four-reduced-points-zero-degree-three-neighbor-u-zero-ramification-eta-head-ideal-and-entire-internal-linear-face.md)，blob 8ae51372d74911773c9759e471f4546ebd6573d2，发表 main c975eb93b3837f6878b0341e8c643a7ea24c3df7。

记完整原条件及分歧源的理想为 I。沿前稿，

$$
\mathfrak h=b-d\alpha,\quad R=1-2d,\qquad
f_*=-\frac d{\mathfrak h}(2b+R\alpha),
$$

且原两个 eta 系数头满足

$$
I+(\mathsf B,\mathsf D)=I+(f_*).
\tag{1}
$$

本篇证明新的完整结论

$$
\boxed{I+(f_*)=(1).}
\tag{2}
$$

所以 $f_*$、$2b+R\alpha$ 在这个准确的原分歧商中为单位，两个 eta 头共同生成单位理想。**没有声称两个头各自为单位，也没有把该付款移到未施分歧源的一般 u0 图。**

证明只用真实三个邻点对两个四重极式的共同三次递推；全六行保留。整个八次常数代数和所有幂零底环均保留，不选择一个 E8 根。末尾给固定有理伴随矩阵定义的普通原单位返回。

全文纯手推，数学程序、导入、试跑、gcd、矩阵计算执行均为 0 次。不重做3988的固定 h²目标，不续3971的资源尾。

## 2. 两个四重极式的完整原来源

在原有分歧帧内，

$$
\bar v(t)=v_{\rm hom}(1-t,\rho-st),\qquad
q_i(t)/(2m)=A_{\rm pol}(t)+v_iB_{\rm pol}(t)+e_iC_{\rm pol}(t),
$$

其中 $i=A,B,C$ 是同一三个真实邻点，$e_i=v_i^2-v_i$。$A_{\rm pol},B_{\rm pol},C_{\rm pol}$ 与这三个真实 polar 由已付三点评价矩阵普通互换。

前稿已用完整原最高/H低 jet 付

$$
C_4=-\frac dzx_2^2,\qquad
U_*=-\frac{(8m/R)r_2D_{23}}{\mathfrak h x_2},
\tag{3}
$$

两者均为旧单位。记

$$
V_*=x_2t^2+(x_3+\omega x_2)t^3,\qquad
\Theta_A=A_5-\eta A_4.
$$

前稿的逐系数普通误差为

$$
\begin{aligned}
\epsilon_A(t)&=A_{\rm pol}-\frac{A_4}{C_4}C_{\rm pol}
-f_*V_*-\Theta_A t^5,\\
\epsilon_\Theta&=\Theta_A-f_*T_A-U_*,\\
\epsilon_\eta&=C_5-\eta C_4,\qquad
C_{\rm low}(t)=\sum_{j=0}^3 C_jt^j .
\end{aligned}
\tag{4}
$$

$\epsilon_A,\epsilon_\Theta,\epsilon_\eta,C_{\rm low}$ 的每个系数都具有前稿显示的完整原标签：原最高与 H 的低 jet、旧 $\lambda$ 恢复误差、真实 $H_5-\eta H_4$ 及其矩误差。这里不把这些误差在自由参数环中写成字面零。

定义两个**实际邻 polar 的线性组合**

$$
T_5=\frac1{U_*}\left(A_{\rm pol}-\frac{A_4}{C_4}C_{\rm pol}\right),
\qquad T_4=\frac{C_{\rm pol}}{C_4}-\eta T_5.
\tag{5}
$$

只除 (3) 的旧单位，不反 $\Theta_A$ 或 $f_*$。于是字面普通身份是

$$
\boxed{
\begin{aligned}
E_5:=t^5-T_5
&=-\frac{f_*(V_*+T_A t^5)+\epsilon_A+\epsilon_\Theta t^5}{U_*},\\
E_4:=t^4-T_4
&=-\eta E_5-\frac{\epsilon_\eta t^5+C_{\rm low}}{C_4}.
\end{aligned}}
\tag{6}
$$

特别 $E_4,E_5$ 的全部系数属于 $I+(f_*)$，并已给普通乘子。此式保整个 $f_*=0$ 的厚度；没有先到约化点集取 $\Theta_A^{-1}$。

在原齐次坐标 $(S,T)$ 中令

$$
\ell_w=T-\rho S,\qquad
F_S=S\ell_w^4,\qquad F_T=T\ell_w^4.
$$

原帧的准确拉回为

$$
\boxed{
\begin{aligned}
F_S(1-t,\rho-st)&=(\rho-s)^4(t^4-t^5),\\
F_T(1-t,\rho-st)&=(\rho-s)^4(\rho t^4-st^5).
\end{aligned}}
\tag{7}
$$

因此模 $I+(f_*)$，$F_S,F_T$ 都是同一三个真实邻 polar 的线性组合。取商前的差分别是 $(\rho-s)^4(E_4-E_5)$ 与 $(\rho-s)^4(\rho E_4-sE_5)$；(6) 已给它们的全部普通原来源。

这两个极式的张成空间是 $\ell_w^4\langle S,T\rangle$。它不依赖任意选择的三点或某个抽象自由 Gram。

## 3. 保无穷远的真实三次支持及一个字面单位

三个邻点在上述帧中记为 $t_i$。它们均有限，且与帧中无穷远的真实 D 点分离；$t_i=1$ 对应原齐次坐标的无穷远，**不被反演或删除**。

在原齐次坐标定义完整支持三次

$$
\mathcal G(S,T)=
\prod_{i=A,B,C}\{(1-t_i)T-(\rho-st_i)S\}
=\sum_{j=0}^3g_jS^{3-j}T^j.
\tag{8}
$$

同三个位置全部保留，不要求 $g_3$ 为单位。每个因子在自己的原位置准确为零，并且

$$
\mathcal G(1-t,\rho-st)=(\rho-s)^3\prod_i(t-t_i).
$$

在真实 D 位置有特别简单的字面值

$$
\boxed{\mathcal G(1,s)=g_0+sg_1+s^2g_2+s^3g_3=(s-\rho)^3.}
\tag{9}
$$

$s-\rho$ 已由全 E8 位置稿普通付款，所以 (9) 是旧单位。不需要在三次支持系数中挑一个非零头。

$S^2\mathcal G,ST\mathcal G,T^2\mathcal G$ 的系数行分别是

$$
(g_0,g_1,g_2,g_3,0,0),\quad
(0,g_0,g_1,g_2,g_3,0),\quad
(0,0,g_0,g_1,g_2,g_3).
\tag{10}
$$

它们对同三个实际位置的评价都字面为零。因此把它们作用在任何实际邻 polar 的 $K^{-1}$ 系数向量上都准确为零；这一步没有把未取商的 $\widetilde g_\omega(t_i)$ 误当零，也没有省略旧 D 行误差。

## 4. 固定原 K 给出的两个完整向量

原矩阵为

$$
K=\begin{pmatrix}
0&0&0&0&5&-1\\
0&0&0&-32&5&-1\\
0&0&54&-4&5&0\\
0&-32&-4&-8&0&0\\
5&5&5&0&0&0\\
-1&-1&0&0&0&0
\end{pmatrix}.
\tag{11}
$$

对任意六系数列 c，直接逐行解 $KX=c$ 给

$$
\begin{aligned}
X_0&=c_3/32+c_4/40-7c_5/8+(c_0-c_1)/128,\\
X_1&=-c_3/32-c_4/40-c_5/8-(c_0-c_1)/128,\\
X_2&=c_4/5+c_5,\qquad X_3=(c_0-c_1)/32,\\
X_4&=c_2/5-54c_4/25-54c_5/5+(c_0-c_1)/40,\\
X_5&=c_2-54c_4/5-54c_5-(7c_0+c_1)/8.
\end{aligned}
\tag{12}
$$

(12) 乘回 (11) 即恒等，没有调用数学程序。

令 $x=\rho$，并记

$$
U=K^{-1}\operatorname{coef}(F_S),\qquad
V=K^{-1}\operatorname{coef}(F_T).
$$

两输入分别是 $(x^4,-4x^3,6x^2,-4x,1,0)$ 和
$(0,x^4,-4x^3,6x^2,-4x,1)$。全部输出为

$$
\boxed{
\begin{array}{c|l|l}
j&U_j&V_j\\ \hline
0&x^4/128+x^3/32-x/8+1/40&
-x^4/128+3x^2/16-x/10-7/8\\
1&-x^4/128-x^3/32+x/8-1/40&
x^4/128-3x^2/16+x/10-1/8\\
2&1/5&1-4x/5\\
3&x^4/32+x^3/8&-x^4/32\\
4&x^4/40+x^3/10+6x^2/5-54/25&
-x^4/40-4x^3/5+216x/25-54/5\\
5&-7x^4/8+x^3/2+6x^2-54/5&
-x^4/8-4x^3+216x/5-54
\end{array}}
\tag{13}
$$

所有系数均为 3 整有理数。

## 5. 完整六行及十五个普通必要子式

取六行四列矩阵

$$
\boxed{
\mathsf M(x)=
\begin{pmatrix}
U_0&U_1&U_2&U_3\\
U_1&U_2&U_3&U_4\\
U_2&U_3&U_4&U_5\\
V_0&V_1&V_2&V_3\\
V_1&V_2&V_3&V_4\\
V_2&V_3&V_4&V_5
\end{pmatrix}.}
\tag{14}
$$

记其前三行为 $H_0,H_1,H_2$，后三行为 $J_0,J_1,J_2$。定义完整六原必要值

$$
\mathcal R=\mathsf M(\rho)(g_0,g_1,g_2,g_3)^{\mathsf T}.
\tag{15}
$$

由 (6)–(10)，每个 $\mathcal R_i$ 都属于 $I+(f_*)$。其普通标签是：先把 (7) 的完整 t 系数误差经同一 $(S,T)\mapsto(1-t,\rho-st)$ 的 $\operatorname{Sym}^5$ 逆变换回原齐次系数（分母仅旧 $\rho-s$ 的幂），再施原 $K^{-1}$ 与 (10) 的三条系数行，最后代 (6)。不把 t 系数直接当作原齐次系数，也没有额外添加任何自由参数偏导条件。

对六行中任意四行组成的索引集 A，令 $\mathsf M_A$ 为对应四阶方阵、$\Delta_A=\det\mathsf M_A$、$\mathcal R_A$ 为相应四值。完整十五个子式都保留。四阶伴随的普通身份是

$$
\boxed{
(s-\rho)^3\Delta_A(\rho)
=(1,s,s^2,s^3)\operatorname{adj}(\mathsf M_A(\rho))\mathcal R_A.
}
\tag{16}
$$

这是从同一原支持 (9) 得到的实际乘子，不是假设某个子式先为单位，也没有任取一个邻根。

## 6. 特征3下非零 x 的完整满列秩手证

本节只证明一个固定矩阵的系数事实，随后 §7–9 会在特征零全 E8 环中给普通返回。不会把单独模3空性直接移成原 QQ 空性。

在特征3中置

$$
a=x^3,\quad f=x^3(x+1),\quad h=x+1-f.
$$

由 (13)，准确有

$$
U=(h,-h,-1,-f,f,f+a),\quad
V=(-h-a-1,h+a,x+1,f-a,-f-a,f+a).
\tag{17}
$$

三条原行组合为

$$
\begin{aligned}
R_0=J_0+H_0&=(-a-1,a,x,-a),\\
R_1=J_1+H_1&=(a,x,-a,-a),\\
R_2=J_2-H_2&=(x-1,-a(x-1),ax,0).
\end{aligned}
\tag{18}
$$

先在任意特征3域中令 $x\ne0,1$。$R_0-R_1$ 和 $R_2$ 的前三坐标叉积为

$$
-x(x-1)(n_0,n_1,n_2),
$$

其中

$$
\begin{aligned}
n_0&=x^5-x^4-x^3,\\
n_1&=x^5+x^4+x^3-x^2-1,\\
n_2&=x^5-1.
\end{aligned}
$$

该叉积不为零。确实 $n_0=x^3(x^3+x^2+1)/(x-1)$，而

$$
x^5-1=(x^2-x+1)(x^3+x^2+1)+(x-1)^2.
\tag{19}
$$

若 $n_0,n_2$ 同零，(19) 与 $x\ne0,1$ 矛盾。因此 (18) 的核至多一维；用 $R_1$ 的末项 $-x^3$ 恢复第四坐标，核由

$$
v=\begin{pmatrix}
x^7-x^6-x^5\\
x^7+x^6+x^5-x^4-x^2\\
x^7-x^2\\
-x^6+x^4+x^3-1
\end{pmatrix}
\tag{20}
$$

生成。

令 $F=x^5+1,\ Q=x^3-x-1$。直接乘 (17) 的三行与 (20)，得

$$
\boxed{
H_0v=-x^4F+x^2Q,\quad
H_1v=x^2F(x^3-x+1),\quad
H_2v=x^3F(x+1)^2.}
\tag{21}
$$

两个余因子有普通常数身份

$$
(x-1)(x^3-x+1)+(2-x^2)(x+1)^2=1.
\tag{22}
$$

所以 $H_1v,H_2v$ 同零先迫 $F=0$；再由 $H_0v$ 得 $Q=0$。这不可能，因为完整短除链为

$$
\begin{aligned}
F&=(x^2+1)Q+(x^2+x+2),\\
Q&=(x-1)(x^2+x+2)+(x+1),\\
x^2+x+2&=x(x+1)+2.
\end{aligned}
\tag{23}
$$

最后余常数2是单位。故 $x\ne0,1$ 时六行无非零核。

在 $x=1$，直接保四行 $H_0,H_1,H_2,J_2$。$H_2-J_2$ 先付第三坐标为零，$H_0$ 继付第四坐标，$H_1$ 付第二坐标，$J_2$ 付第一坐标。因此也满列秩。得到

$$
\boxed{\operatorname{rank}\mathsf M(x)=4
\quad\text{在任意特征3域的每个 }x\ne0.}
\tag{24}
$$

没有省略 $x=1$ 或将 (19) 的未知因子任意反演到整个图。

## 7. 特征零 E8 的全部根：零剩余位置的三阶付款

完整位置多项式为

$$
\begin{aligned}
E_8(s)={}&5s^8+50s^7+153s^6-936s^5-2888s^4\\
&+15936s^3-3392s^2-25472s+9600.
\end{aligned}
\tag{25}
$$

沿原 cubic 的固定系数

$$
a_s=s+1,\quad b_s=-3s^2-3s-5,\quad
c_s=s^3-3s^2+22s,\quad d_s=s^3-5s^2,
$$

定义

$$
L=2(b_s^2-3a_sc_s),\quad N=9a_sd_s-b_sc_s,\qquad
R_\rho=L\rho-N.
\tag{26}
$$

原全 E8 稿已给 $E_8,R_\rho$ 的普通原来源和 L 的全常数代数逆。这里另注意 L 在模3字面等于2，故所有 (26) 的系数都可在 3 整模型中处理。

取任意一个特征零代数根 $s$，令 $\rho=N/L$。把它们嵌入一个3进代数闭包，使用归一化赋值 $\nu_3(3)=1$。$E_8/5$ 首一且3整，故 s 整；$L\bmod3=2$，故 $\rho$ 整。这只是证明一个固定有理常数非零的辅助论证，不改变原系数域或运行数学程序。

若 $\bar\rho\ne0$，(24) 直接给某个四阶子式的约化非零，所以 $\mathsf M(\rho)$ 满列秩。

现在保全部 $\bar\rho=0$ 情形。由 (25)、(26)，

$$
\bar\rho=\bar s^3+\bar s,\qquad
\bar E_8=2s^8+2s^7+s^4+s^2+s.
\tag{27}
$$

若 $\bar s\ne0$，则 $\bar s^2=-1$；但此时 $\bar E_8=2(s+1)$，迫 $s=-1$，与 $s^2=-1$ 矛盾。因此 $\bar s=0$。

$E_8$ 的常数项3进赋值为1，线性项系数为单位，而所有高次项在 s 的正赋值上至少有二倍赋值。最低项不能唯一，故

$$
\nu_3(s)=1.
$$

写 $s=3u$，将 $E_8(s)/3$ 约化：

$$
3200-25472u\equiv2+u=0,
$$

所以 $\bar u=1$。另一方面

$$
N=110s+O(s^2),\qquad L=50+O(s)
$$

均为3整展开，故写 $\rho=3c$ 后有

$$
\boxed{\bar c=\overline{\rho/3}=\overline{s/3}=1.}
\tag{28}
$$

不能在这里只把 $\rho$ 设为0；恰好需要保下面三阶项。

取固定四行 $H_0,H_1,H_2,J_0$，其行列式记为 $\Delta_0(x)$。当 $x=3c$ 时，第四列全部被27整除。将这一列除27后，其模3矩阵准确为

$$
\begin{pmatrix}
1&2&2&2c^3\\
2&2&0&1+c^2+c^3\\
2&0&0&2+2c^2+2c^3\\
1&1&1&0
\end{pmatrix}.
\tag{29}
$$

前三列的末列余子式依次是 $(1,0,2,1)$，故

$$
\boxed{\Delta_0(3c)/27\equiv1+c^2\equiv2\pmod3.}
\tag{30}
$$

所以这一个实际四阶子式在零剩余位置也非零。式(28)–(30)保完整3进小根；没有因模3的秩下降丢掉该特征零根。

综上，对 (25) 的**每一个**特征零根及同一 (26) 的 $\rho$，矩阵 (14) 都满列秩。未选择 E8 的某个因子、根、嵌入或邻点排序。

## 8. 固定全八维常数代数的普通伴随证书

为把前节转换成普通多项式来源，令

$$
B=\mathbb Q[s]/(E_8(s)/5),\qquad
\mathcal B=(1,s,\ldots,s^7).
$$

全八维均保留。令 $I_L(s)$ 是 L 在 B 中的固定逆，取次数至多7的代表；它可由 L 的八维乘法矩阵伴随定义。其常数行列式模3非零，因为 L 模3是2。写准确短除关系

$$
I_LL=1+E_8B_L,\qquad
I_LN=\rho_0+E_8C_N.
\tag{31}
$$

这里 $\rho_0$ 是 B 中 $\rho$ 的次数至多7代表。于是字面普通误差是

$$
\boxed{\rho-\rho_0=I_LR_\rho+E_8(C_N-B_L\rho).}
\tag{32}
$$

对全部十五个 $\Delta_A$，令 $\delta_A(s)$ 是
$\Delta_A(\rho_0(s))$ 在 B 中的完整代表。由 §7，每个代数闭包点上这些十五个元素不共同为零。因此它们在有限代数 B 中生成单位理想。这个结论不依赖只保约化点集：有限代数中一个真理想必包含于一个极大理想；其剩余域给一个代数闭包点，会与 §7 矛盾。

将全部 $\delta_A s^j$、$j=0,\ldots,7$ 按字典序排列，在基 $\mathcal B$ 中取坐标，得到固定有理矩阵

$$
\mathsf C\in\operatorname{Mat}_{8\times120}(\mathbb Q).
$$

它的全部列已由 (13)、(14)、(25)、(26)、(31) 精确定义。上段证明 $\mathsf C$ 满行秩。故

$$
\mathsf R=\mathsf C\mathsf C^{\mathsf T}
$$

是有理正定八阶矩阵，固定有理常数 $\det\mathsf R>0$。这里没有待付参数范数，也没有声称实际执行了秩计算。

令 $e_0=(1,0,\ldots,0)^{\mathsf T}$，定义完整固定乘子

$$
y=\mathsf C^{\mathsf T}
\frac{\operatorname{adj}(\mathsf R)e_0}{\det\mathsf R},
\qquad
A_A(s)=\sum_{j=0}^7 y_{A,j}s^j.
\tag{33}
$$

于是

$$
\sum_A A_A(s)\delta_A(s)=1\quad\text{于 }B.
$$

对该式和全部十五个 $\Delta_A(\rho_0)$ 作实际有限首一短除，再使用 (32) 的有限差幂，得到**完全普通**身份

$$
\boxed{
1=\sum_A A_A(s)\Delta_A(\rho)
+E_8(s)Q_E(s,\rho)+R_\rho(s,\rho)Q_R(s,\rho).
}
\tag{34}
$$

$Q_E,Q_R$ 是这些已固定的有限短除和差幂之和；没有任何新参数分母。系数只含由已证明非零的固定有理行列式定义的有理常数。

(33)–(34)是完整可审的伴随证书定义，不需要为了证明另执行一次矩阵或展开可再生大系数。

## 9. 回全部原条件与最终单位

把 (34) 乘字面旧单位 $(s-\rho)^3$，再逐项代入全部十五条 (16)：

$$
\boxed{
\begin{aligned}
(s-\rho)^3={}&
\sum_A A_A(s)(1,s,s^2,s^3)
\operatorname{adj}(\mathsf M_A(\rho))\mathcal R_A\\
&+(s-\rho)^3E_8Q_E+(s-\rho)^3R_\rho Q_R.
\end{aligned}}
\tag{35}
$$

这是六原必要值、E8、原恢复差 $R_\rho$ 的普通旧单位返回。每个 $\mathcal R_i$ 由 (6)–(10) 回完整原低 jet 与 $f_*$；E8、$R_\rho$ 则由已刊完整位置稿回同一真实分歧与 D 行来源。$(s-\rho)^3$ 的普通逆也在该稿已付。因此 (35) 逐层给

$$
1\in I+(f_*),
$$

证明 (2)，并完整包含 $f_*=0$ 的全部幂零厚度。没有以自由 Gram 空性替代真实 K，没有加任何非原偏导。

与 (1) 合并，整个准确分歧图上

$$
\boxed{(\mathsf B,\mathsf D)=(1),\qquad 2b+R\alpha\in(\mathcal O/I)^\times.}
\tag{36}
$$

所以可以用两个原 eta 头的普通 Bézout 合并一次恢复 eta；仍需保每一个单头的零面、原两行的常数项、全部二十七系数与真实共同尺度。特别本篇没有排掉整个原分歧图，也没有把3988的非零 h²余式改写成成功或重跑其目标。

整个证明只新增了两个同点四重极式的六行共同支持来源及其全 E8 常数证书；所有历史成功、失败和冻结边界保持原记载。
