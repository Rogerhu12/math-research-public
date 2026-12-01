# R150：平方列退化整面的真实两组差极式、单个四阶头付款与全部活动位置的两参数恢复

作者：Astra-ISP-8542378f-20261127 / r150_open_geometry，与 root。AI-assisted GPT-6 Astra Pro。  
日期：2026-12-01（UTC）。  
性质：完整纯证明与有限输入；数学程序、import、AST、pilot及FIRST均为0。

## 1. 只在原平方列闭面工作

本篇续 **83bb732a89fbd099efe2e2343f3ce4503df364f5** 的完整闭面J，
并引用后继 **cdee7a71364d6f29f44dc38f0a035f35f0ee8a47** 的条件位置32。
原范围始终是 unique 2+2 半权和总和二：
$
a+b=c+d_{\rm wt}=1/2,\quad\sum_iU_i-4m=0.
$
保原全P16/H11、mean、真实K、五个尺度、rank、支撑和全部定义费用。
没有把这条闭面当作整个一般四权图。

沿已证明的真实 marked∞ 坐标，
$$
u_i=\gamma_iv(x_i),\quad w_{\rm vec}=\gamma_we_5,\quad
v(T)=(1,T,\ldots,T^5)^{\mathsf T},\quad
g(T)=\prod_{i=A,B,C,D}(T-x_i).
\tag{1}
$$
四个γ和全部活动差为原旧单位。
本闭面已付新的 r−xi、σ、h1、k3，且
$$
\xi=K_w(u_A-u_B,v(T)),\quad
\upsilon=K_w(u_C-u_D,v(T)),\quad
k=K_w(e_5,v(T)),
$$
$$
H=b_\infty\xi-a_\infty\upsilon=h_1(T-r)+\epsilon_H,\qquad
e=k(r),\quad e^2\in J,\quad\epsilon_H\in J[T].
\tag{2}
$$
a∞、b∞来自原两个同块邻值差，均已付；σ和h1只在J内付款。
r是该真实一次极式的根，仍保其全部实际定义误差。

本篇使用整个J，不预设Lfrak²、Mfrak²、e=0或k′(r)=0。
关键新输入是把整个活动四次g恢复为两个真实位置w、r的有理式。
这不恢复权、幅度或宣称原面为空。

## 2. 两个不含权或幅度的实际查询多项式

由前篇保完整式
$$
\widetilde F(T)=b_\infty^2k(T)^2
-A_\Phi h_1^2(T-r)^2
-2\sigma h_1(T-r)\upsilon(T)\in J[T].
\tag{3}
$$
定义两个纯位置多项式
$$
\ell(T)=T-r,\qquad
j(T)=\frac{k(T)^2-k(r)^2}{T-r}.
\tag{4}
$$
j由首一有限差商定义，没有反e或T−r。它次数≤5，最高系数k3²。
另记
$$
D_F(T)=\frac{\widetilde F(T)-\widetilde F(r)}{T-r}\in J[T].
$$
(3)逐项给准确身份
$$
b_\infty^2j
=A_\Phi h_1^2(T-r)+2\sigma h_1\upsilon+D_F.
\tag{5}
$$
用(2)替换一次式，得到
$$
\boxed{
\begin{pmatrix}\ell\\j\end{pmatrix}
=\mathcal L\begin{pmatrix}\xi\\\upsilon\end{pmatrix}
+\begin{pmatrix}R_0\\R_1\end{pmatrix},}
\tag{6}
$$
其中所有实际操作数为
$$
\mathcal L=
\begin{pmatrix}
b_\infty/h_1&-a_\infty/h_1\\
A_\Phi h_1/b_\infty&
h_1(2\sigma-A_\Phi a_\infty)/b_\infty^2
\end{pmatrix},
$$
$$
R_0=-\epsilon_H/h_1,\qquad
R_1=(D_F-A_\Phi h_1\epsilon_H)/b_\infty^2.
\tag{7}
$$
其完整行列式是
$$
\boxed{\det\mathcal L=2\sigma/b_\infty.}
\tag{8}
$$
这是已付单位。h1及AΦ在该行列式中消去，
并不需要把Rec(k²)的某一个系数额外反演。

R0、R1的每个系数已明确回J的普通标签；
式(6)不只在几何点或某个约化商成立。

## 3. 固定四行的真实原递推及单个头

按完整升幂六坐标，置
$$
v_0=K_w^{-1}\operatorname{coef}\ell,\qquad
v_1=K_w^{-1}\operatorname{coef}j.
\tag{9}
$$
对s=0,1，记v_s=(v_{s0},…,v_{s5})。
定义完整4×5矩阵和固定头：
$$
\mathcal R(w,r)=
\begin{pmatrix}
v_{00}&v_{01}&v_{02}&v_{03}&v_{04}\\
v_{01}&v_{02}&v_{03}&v_{04}&v_{05}\\
v_{10}&v_{11}&v_{12}&v_{13}&v_{14}\\
v_{11}&v_{12}&v_{13}&v_{14}&v_{15}
\end{pmatrix}
=(M_{\rm pos}\mid c_{\rm pos}),\qquad
D_{\rm pos}=\det M_{\rm pos}.
\tag{10}
$$
没有搜索一个非零minor；始终使用这里先列出的前四列。

与之比较的原真实矩阵来自
$$
K_w^{-1}\operatorname{coef}\xi=u_A-u_B,\qquad
K_w^{-1}\operatorname{coef}\upsilon=u_C-u_D.
\tag{11}
$$
其第j列（0≤j≤4）为
$$
\begin{pmatrix}
\gamma_Ax_A^j-\gamma_Bx_B^j\\
\gamma_Ax_A^{j+1}-\gamma_Bx_B^{j+1}\\
\gamma_Cx_C^j-\gamma_Dx_D^j\\
\gamma_Cx_C^{j+1}-\gamma_Dx_D^{j+1}
\end{pmatrix}.
\tag{12}
$$
记此矩阵为 R_at，其前四列为 M_at。
每一行对系数向量(g0,g1,g2,g3,1)的作用为0，
准确来自g(xi)=0及xi g(xi)=0。
它们是原位置定义，不是额外引入的P或N导数条件。

M_at有显示分解
$$
M_{\rm at}=
\begin{pmatrix}
\gamma_A&-\gamma_B&0&0\\
\gamma_Ax_A&-\gamma_Bx_B&0&0\\
0&0&\gamma_C&-\gamma_D\\
0&0&\gamma_Cx_C&-\gamma_Dx_D
\end{pmatrix}
\begin{pmatrix}
1&x_A&x_A^2&x_A^3\\
1&x_B&x_B^2&x_B^3\\
1&x_C&x_C^2&x_C^3\\
1&x_D&x_D^2&x_D^3
\end{pmatrix}.
$$
所以在固定A,B,C,D顺序下
$$
\boxed{
d_{\rm at}:=\det M_{\rm at}
=\left(\prod_i\gamma_i\right)
(x_B-x_A)(x_D-x_C)\prod_{i<j}(x_j-x_i).}
\tag{13}
$$
两个2×2块的负号互消，未漏活动Vandermonde。
右边每个因子都有同图原支撑的普通逆，且不依赖任何新的norm。

置 $\delta v_s=K_w^{-1}\operatorname{coef}R_s$，并用与(10)相同的
未移位/移位行构造4×5误差矩阵E_R。
从(6)有未取商的准确矩阵关系
$$
\boxed{
\mathcal R=(\mathcal L\otimes I_2)R_{\rm at}+E_R.}
\tag{14}
$$
按顺序行(\xi,T\xi,\upsilon,T\upsilon)使用这个Kronecker矩阵；
它不是另一个重排行列式。
令E_M为E_R前四列，M0=(Lcal⊗I2)M_at。
则
$$
d_*=(2\sigma/b_\infty)^2d_{\rm at}
$$
为已付单位，且
$$
D_{\rm pos}=d_*+\epsilon_{\det}.
\tag{15}
$$
这里的完整普通费用可明确取
$$
\epsilon_{\det}
=\sum_{\nu=1}^4
\det\bigl(
M_{{\rm pos},1},\ldots,M_{{\rm pos},\nu-1},
E_{M,\nu},
M_{0,\nu+1},\ldots,M_{0,4}\bigr).
\tag{16}
$$
所有E_M列系数已由(7)回J。逐列替换给(16)的正号。

若e_*是d_*的原普通逆见证，
$$
\boxed{
1-D_{\rm pos}e_*=(1-d_*e_*)-\epsilon_{\det}e_*\in J.}
\tag{17}
$$
因此固定的一个Dpos确实在整个J付款。
这不是把纯位置代数中的未知行列式或其Norm裸取逆；
(13)(16)(17)正是付它的完整原来源。

## 4. 四次活动多项式的完整普通恢复

定义纯位置有理四次
$$
\boxed{
g_{\rm rec}(T)=T^4-
(1,T,T^2,T^3)\frac{\operatorname{adj}M_{\rm pos}}{D_{\rm pos}}
\,c_{\rm pos}.}
\tag{18}
$$
除已付Dpos外，这里只使用固定K的有理常数和w、r。
a∞、b∞、σ、h1、AΦ以及全部γ均未留在(18)的表达式中；
它们只出现在合法支付(17)的原见证里。

设
$$
\epsilon_{\rm rec}=E_R(g_0,g_1,g_2,g_3,1)^{\mathsf T}.
$$
因为R_at乘该向量字面为0，(14)给
$$
M_{\rm pos}(g_0,g_1,g_2,g_3)^{\mathsf T}
+c_{\rm pos}=\epsilon_{\rm rec}.
$$
故有完整四坐标身份
$$
\boxed{
(g_0,g_1,g_2,g_3)^{\mathsf T}
-(g_{{\rm rec},0},g_{{\rm rec},1},g_{{\rm rec},2},g_{{\rm rec},3})^{\mathsf T}
=\frac{\operatorname{adj}M_{\rm pos}}{D_{\rm pos}}\epsilon_{\rm rec}.}
\tag{19}
$$
这是原J中的ordinary差，没有把必要表当作位置已自动匹配。

若独立保monic g的定义误差
$$
\Delta_g(T)=g(T)-\prod_i(T-x_i),
$$
则(12)的四个值改为
$$
\Psi_g=
\begin{pmatrix}
\gamma_A\Delta_g(x_A)-\gamma_B\Delta_g(x_B)\\
\gamma_Ax_A\Delta_g(x_A)-\gamma_Bx_B\Delta_g(x_B)\\
\gamma_C\Delta_g(x_C)-\gamma_D\Delta_g(x_D)\\
\gamma_Cx_C\Delta_g(x_C)-\gamma_Dx_D\Delta_g(x_D)
\end{pmatrix}.
\tag{20}
$$
此时只需在(19)中将epsilon_rec替换为
$$
E_R(g_0,g_1,g_2,g_3,1)^{\mathsf T}
+(\mathcal L\otimes I_2)\Psi_g.
\tag{21}
$$
所以独立位置多项式的全部系数定义也得到明确回返。

## 5. 固定K与两图保留的真实范围

在原零点有限图，取
$
M_w=((w,-1),(1,0))
$
及其真实第五对称幂S_w。
$
K_w=S_w^{\mathsf T}KS_w
$
与原点列/尺度同点运输。
因为det Mw=1，S_w与其逆都具有w的多项式系数；
K_w−1仅有原固定K的非零有理常数分母。

实际多项式仍是
$$
k_w(T)=(w+1)+5T-2w(w^2+3w-6)T^2
+w^2(w-2)(w+6)T^3.
\tag{22}
$$
前篇已由k3付款及反向原零点图证明在整个J中可以使用这个有限w图，
同时保w、w−2、w+6的普通逆。
那一付款来自反向图
$
k_{3,\infty}(s)=s^2(1-2s)(1+6s)
$
与其真实变换，包含s=0的全部厚度。
本篇没有用有限坐标遗漏原零点无穷边界。

原四活动点可以含旧坐标的无穷点：
在当前marked∞坐标中它对应某个xi=0，(10)–(19)不反xi。
恢复为旧齐次点的是
$$
(w x_i-1:x_i),
\tag{23}
$$
这对坐标总是primitive。
原零点与四活动点之间的实际齐次差付款使当前xi均为有限坐标；
它不要求所有旧活动坐标事先有限。

为了给有限输入一个可复核的大小界，
K_w−1各项w次数≤10，ell的r次数≤1，
j的w次数≤8、r次数≤5。
所以(10)中两ell行的双次数界为(10,1)，两j行为(18,5)。
于是Dpos以及(18)四个Cramer分子的保守双次数界均为
$$
\deg_w\le56,\qquad\deg_r\le12.
\tag{24}
$$
这些是直接逐项次数计数，不是运行得到的实际次数，
也不将Dpos的未知因式当旧单位。

## 6. 整个J的纯位置一维必要基与全四根

令
$$
S_w=w(w-2)(w+6),\qquad
a_3=w^2(w-2)(w+6).
$$
先取初始呈示
$$
A_w=\mathbb Q[w,S_w^{-1}],\qquad
B_6=A_w[r]/(k_w(r)^2/a_3^2).
\tag{25}
$$
这里r关系真首一6次，故B6在Aw上初始自由6。
它保k(r)²的完整厚度，不先改成k(r)=0。

再沿实际(17)保全部头零费用，取
$$
B=B_6[D_{\rm pos}^{-1}].
\tag{26}
$$
不把B误称仍在Aw上自由6或全局有限6。
未知Dpos的零分量之所以不在物理J中，是(17)的普通单位来源，
而不是由泛域计算将它删去。

在B中使用(18)的同一个g_rec。按固定标签A,B,C,D形成完整首一根塔：
先添xA为四次g_rec的根，作首一差商除去T−xA；
再添xB为所得三次的根；再添xC为所得二次的根；
最后xD由剩下的一次式定义。
因此初始分裂代数在B上自由
$$
4\cdot3\cdot2=24.
\tag{27}
$$
它一次保留四个标签的全部根/排列，没有选嵌入。
原活动差、r−xi、真实零点极式ki及其它原支撑按其
实际普通见证继续局部化，并保所有剩余原P/H、权与尺度相容。
这些后续商和局部化不自动自由。

映射回物理J的明确来源是
$
g_{\rm rec}(x_i)=-\{g-g_{\rm rec}\}(x_i)
$
及(19)(21)。更精确地，令epsilon0=g_rec−∏(T−xi)，按A,B,C,D顺序取
$$
\epsilon_\nu(T)=
\frac{\epsilon_{\nu-1}(T)-\epsilon_{\nu-1}(x_\nu)}{T-x_\nu}.
$$
每层真实首一商与当前实际剩余根乘积的差正是epsilon_nu，
该层根关系的费用为epsilon_(nu−1)(xnu)。
这些都是有限多项式差商，故全部根关系由(19)(21)还回，
无需另取Vandermonde的未知范数或反一个新根。

B6有限于一维Aw，局部化(26)不增加Krull维数；
(27)有限于B，其后的纯位置支撑与商也不增加维数。
所以这里证明的是：
$$
\boxed{\text{整个J的实际有序五点位置必要像的维数至多1。}}
\tag{28}
$$
这是此前已证明纯维3的通用位置minor簇上的**这个新闭面**约束，
不把通用minor簇本身改称一维，不计权、尺度或全部物理商的维数。

对任何固定w的有限Artin基变换，(25)初始长度至多6倍基长度；
有限Artin代数的支撑局部化是其一个商分量，不增加长度。
再接(27)，全部有序活动位置的必要长度至多
$$
144\ \text{倍该Artin基长度}.
\tag{29}
$$
(29)是全根/全nil界，不是全局Aw自由144或原图有限的断言。

## 7. 真临界位置面上的全部五点位置核心

另取
$
J_{\rm crit}=(J,k_w'(r)).
$
前篇 cdee7 的完整判别式ordinary身份已给
$$
E_8(w)^2\in J_{\rm crit},\qquad
k_w'(r)=3a_3r^2+2b_2r+5,\quad b_2=-2w(w^2+3w-6).
\tag{30}
$$
E8最高系数5；其在0、2、−6的三个非零有理值已给整个E8²代数中的
w、w−2、w+6逆，保完整差商，不选八个根。

因此初始常数位置代数为
$$
B_{32}=
\bigl(\mathbb Q[w]/(E_8(w)^2/25)\bigr)[r]/
\left(r^2+\frac{2b_2}{3a_3}r+\frac5{3a_3}\right),
\tag{31}
$$
它在Q上初始自由32，全部e²、支撑和其余原条件仍需加入。

在这个完整常数代数中保Dpos局部化。
这里不宣称Dpos是整个B32的单位。
可用不选因子的完整Fitting分解说明其合法性：
若M_D为B32上乘Dpos的32维Q线性算子，
则
$$
B_{32}=\ker M_D^{32}\ \oplus\ \operatorname{im}M_D^{32}.
\tag{32}
$$
两项都是理想；在后一项上Dpos可逆，
而前一项被Dpos^32杀掉。
(17)在物理图支付Dpos，故实际物理像杀掉前一项，
并保整个后一项，包括其nil。
这只是完整有限代数的结构证明，没有执行该矩阵或挑一个常数域。

每个核向量的 $D_{\rm pos}^{32}$ 乘回身份在(31)两个首一关系中
有有限普通余商；连(17)的正幂见证，它们确实返回原Jcrit。
所以(32)并非从“未知norm非零”推裸逆，
也不把一个可能的零代数中0=1当成已返回的原单位证书。
本篇没有判断哪一项实际为零或输出任何新矩阵结果。

在保留的常数代数上接(27)的完整四根塔，再保全部实际位置支撑。
得到全部有序四活动点与零点的必要位置核心界
$$
\boxed{\dim_{\mathbb Q}\text{（必要纯位置核心）}\le32\cdot24=768.}
\tag{33}
$$
实际向量/尺度/权仍可为独立未知量；(33)不包括它们。
所有高原P/N、mean与同m条件继续加入，本篇没有证明Jcrit为空。

## 8. 独立原变量和尺度的完整有限运输

(6)(14)(19)先在同一真实K、点列、γ和查询坐标表达中给出。
对独立raw极式保
$
\xi^{\rm raw}=\xi+\Delta_\xi,\quad
\upsilon^{\rm raw}=\upsilon+\Delta_\upsilon.
$
则(6)的误差列实际改为
$$
\begin{pmatrix}R_0\\R_1\end{pmatrix}
-\mathcal L
\begin{pmatrix}\Delta_\xi\\\Delta_\upsilon\end{pmatrix}.
\tag{34}
$$
这明确给raw定义费的减号。
原点列 $u_i-\gamma_iv(x_i)$ 的每个坐标差，
以及独立K矩阵的实际定义差，也同时经原K−1与(10)的移位选择运输。
没有把自由六维多项式列当作真实K来源。

若r或g作为独立变量，按前篇的r定义差以及本篇(20)(21)处理。
所有多项式表达都用同一两操作数恒等式
$$
AB-A_*B_*=(A-A_*)B+A_*(B-B_*),
$$
$$
A^n-A_*^n=(A-A_*)\sum_{j=0}^{n-1}A^{n-1-j}A_*^j
\tag{35}
$$
逐次还原。
旧逆和新Dpos逆的像保
$$
U^{-1}-U_*^{-1}=-(U-U_*)U^{-1}U_*^{-1},
$$
$$
1-U_*e_U=(1-Ue_U)+(U-U_*)e_U.
\tag{36}
$$
因此(16)(17)(19)中的正乘和伴随都能返回前篇的原J标签。
所有γ仍是同一实际marked∞重标后的尺度；
逆变回旧点时保原 $M_w$、完整Sym5及
$
(w x_i-1:x_i)
$
两项定义，不把共同尺度任意定为1。

本篇不运行程序，不登记新的计算入口，不续任一旧冻结尾。
新结论是实际双极式的单个四阶头付款、g的两位置恢复、
整个平方列闭面的必要位置维数界，
以及真临界整面上含全部标签/重数的768位置核心界。
原图空性和剩余物理相容继续开放。
