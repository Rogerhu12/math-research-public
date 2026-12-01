# R150：平方列退化整面的真实成对极式、Hankel普通相容与全部有序位置的有限必要核心

作者：Astra-ISP-8542378f-20261127 / r150_open_geometry，与 root。AI-assisted GPT-6 Astra Pro。  
日期：2026-12-01（UTC）。  
性质：完整纯证明；数学程序、import、AST、pilot及FIRST均为0。

## 1. 原命名面与本篇新结论

本篇使用平方列整面
**83bb732a89fbd099efe2e2343f3ce4503df364f5** 的J，
以及真实两组差极式和活动四次恢复稿
**6764dd90ccffb81dabdc186d202c0d58ada68238**。
后者的四行递推、Dpos付款、全根塔及全部原定义误差均沿用；
本篇增加一条此前没有使用的真实配对相容。

范围仍严格限于 unique 2+2 半权及总和二：
$$
a+b=c+d_{\rm wt}=1/2,\quad\sum_iU_i-4m=0.
$$
保留原全P16/H11、四mean、真实K、全部五个尺度、同点定义和旧单位。
J是原理想加平方列退化的全部系数，
没有把该条件面误称一般四约化权图或整个当前原图。

在真实marked∞坐标中，
$$
u_i=\gamma_i v(x_i),\qquad
w_{\rm vec}=\gamma_we_5,\qquad
v(T)=(1,T,\ldots,T^5)^{\mathsf T},\qquad
g(T)=\prod_{i=A,B,C,D}(T-x_i).
\tag{1}
$$
每个gamma及四活动点之间的全部差为原旧单位。
沿J的已证明付款，a∞、b∞、σ、h1、k3及r−xi均有普通逆见证。
这里的符号仍为
$$
\xi=K_w(u_A-u_B,v(T)),\quad
\upsilon=K_w(u_C-u_D,v(T)),\quad
k=K_w(e_5,v(T)),
$$
$$
H=b_\infty\xi-a_\infty\upsilon
=h_1(T-r)+\epsilon_H,\qquad
e=k(r),\qquad e^2\in J,\qquad\epsilon_H\in J[T].
\tag{2}
$$
完整J保留e的平方厚度；本篇不取e=0、不取k′(r)=0，
也不先进入两厚CRT中的任一个因子。

以下将证明存在一个**明确定义而非试算获得**的非零多项式
$$
\mathcal R_w(w)\in\mathbb Q[w]
$$
满足
$$
\mathcal R_w(w)^2\in J,\qquad \deg\mathcal R_w\le2080.
\tag{3}
$$
随后得到全部有序四活动点和零点的必要纯位置核心长度至多599040。
不包含权、gamma或整个物理商的维数，不据此宣称J为空。
本篇不计算该多项式的系数、因子或实际次数。

## 2. 两个真实极式与两组带标签的矩

定义纯位置查询多项式
$$
\ell(T)=T-r,\qquad
j(T)=\frac{k(T)^2-k(r)^2}{T-r}.
\tag{4}
$$
j由首一有限差商定义，次数至多5；不反T−r或e。

前篇的未取商关系是
$$
\begin{pmatrix}\ell\\j\end{pmatrix}
=\mathcal L\begin{pmatrix}\xi\\\upsilon\end{pmatrix}
+\begin{pmatrix}R_0\\R_1\end{pmatrix},
\tag{5}
$$
$$
\mathcal L=
\begin{pmatrix}
b_\infty/h_1&-a_\infty/h_1\\
A_\Phi h_1/b_\infty&
h_1(2\sigma-A_\Phi a_\infty)/b_\infty^2
\end{pmatrix},
\qquad \det\mathcal L=2\sigma/b_\infty.
$$
为明确所有来源，再列出实际两个误差：
$$
\widetilde F=b_\infty^2k^2-A_\Phi h_1^2(T-r)^2
-2\sigma h_1(T-r)\upsilon\in J[T],
$$
$$
D_F=\frac{\widetilde F(T)-\widetilde F(r)}{T-r},\qquad
R_0=-\epsilon_H/h_1,\qquad
R_1=(D_F-A_\Phi h_1\epsilon_H)/b_\infty^2.
\tag{6}
$$
故R0、R1每个系数均有原J的普通表示，不只是几何点上的零式。

令
$$
(\mu_0,\ldots,\mu_5)^{\mathsf T}
=K_w^{-1}\operatorname{coef}\ell,\qquad
(\nu_0,\ldots,\nu_5)^{\mathsf T}
=K_w^{-1}\operatorname{coef}j.
\tag{7}
$$
这两组“矩”指实际点列的有限加权和，
**不是**原trace权a、b、c、dwt的幂矩，也不引入新的独立权。

按A、B、C、D顺序定义
$$
(c_i^{(0)})=
\frac1{h_1}
(b_\infty\gamma_A,-b_\infty\gamma_B,
-a_\infty\gamma_C,a_\infty\gamma_D),
\tag{8}
$$
$$
(c_i^{(1)})=
\left(
\frac{A_\Phi h_1\gamma_A}{b_\infty},
-\frac{A_\Phi h_1\gamma_B}{b_\infty},
\frac{h_1(2\sigma-A_\Phi a_\infty)\gamma_C}{b_\infty^2},
-\frac{h_1(2\sigma-A_\Phi a_\infty)\gamma_D}{b_\infty^2}
\right).
\tag{9}
$$
所有ci^(0)均为已付单位；不支付任何ci^(1)。

置
$$
\epsilon_{sj}=(K_w^{-1}\operatorname{coef}R_s)_j
$$
（s=0,1；0≤j≤5）。
由(5)和真实K极式，完整身份是
$$
\mu_j=\sum_i c_i^{(0)}x_i^j+\epsilon_{0j},\qquad
\nu_j=\sum_i c_i^{(1)}x_i^j+\epsilon_{1j}.
\tag{10}
$$
若原K、点列或极式作为独立raw变量，其定义误差按第9节一并加入epsilon。
没有把自由的六坐标向量当作真实原点列。

## 3. 固定四阶递推与第六矩的完整费用

沿前篇固定的四行，不作minor选择：
$$
(M\mid c)=
\begin{pmatrix}
\mu_0&\mu_1&\mu_2&\mu_3&\mu_4\\
\mu_1&\mu_2&\mu_3&\mu_4&\mu_5\\
\nu_0&\nu_1&\nu_2&\nu_3&\nu_4\\
\nu_1&\nu_2&\nu_3&\nu_4&\nu_5
\end{pmatrix},\qquad
D=\det M,\qquad
\Gamma=-\operatorname{adj}(M)c.
\tag{11}
$$
D即前篇Dpos，其真实普通付款来自
$$
(2\sigma/b_\infty)^2
(\prod_i\gamma_i)(x_B-x_A)(x_D-x_C)\prod_{i<j}(x_j-x_i)
$$
与完整逐列行列式误差。
前篇已明确保留D的物理单位来源，未在裸位置环反未知Norm。

定义同一个恢复四次
$$
g_{\rm rec}(T)=T^4+\sum_{j=0}^3\frac{\Gamma_j}{D}T^j.
\tag{12}
$$
有
$$
g-g_{\rm rec}\in J[T]
$$
及前篇显示的四坐标伴随误差。
独立monic g的定义差
$$
\Delta_g=g-\prod_i(T-x_i)
$$
也已通过四行实际评价和同一个伴随矩阵回返。
因此g_rec(xi)全部是原J的普通源。

只为构造两个4×4 Hankel矩阵，定义第六矩
$$
\mu_6=-\sum_{j=0}^3g_{{\rm rec},j}\mu_{j+2},\qquad
\nu_6=-\sum_{j=0}^3g_{{\rm rec},j}\nu_{j+2}.
\tag{13}
$$
这不是额外物理导数、节点或第六坐标条件。
它的实际原费用明确为
$$
\boxed{
\epsilon_{s6}=
-\sum_{j=0}^3g_{{\rm rec},j}\epsilon_{s,j+2}
-\sum_i c_i^{(s)}x_i^2g_{\rm rec}(x_i),}
\tag{14}
$$
于是
$$
\mu_6=\sum_i c_i^{(0)}x_i^6+\epsilon_{06}
$$
及nu的同式字面成立。
第二项特别保留了四次恢复误差，不先把第六矩视为裸原矩。

设
$$
H_0=(\mu_{i+j})_{0\le i,j\le3},\qquad
H_1=(\nu_{i+j})_{0\le i,j\le3}.
\tag{15}
$$
它们只有(3,3)项可能含D的一个分母。
以下直接使用纯多项式矩阵
$$
A_0=DH_0,\qquad A_1=DH_1.
\tag{16}
$$
也可不经过任何有理式定义它们：
i+j≤5时(A_s)ij=D times对应矩，
而
$$
(A_0)_{33}=-\sum_j\Gamma_j\mu_{j+2}
$$
及A1的nu同式。
所以A0、A1在纯位置多项式环中已经形成，
并未把规范分母误认实际原分母。

## 4. 同块比值、Hankel头付款和新普通位置源

令V的第i行为(1,xi,xi²,xi³)，并记
$$
H_s^{\rm at}=V^{\mathsf T}\operatorname{diag}(c_i^{(s)})V,\qquad
E_s=(\epsilon_{s,i+j})_{0\le i,j\le3}.
$$
由(10)(14)，有完整关系
$$
H_s=H_s^{\rm at}+E_s.
\tag{17}
$$

(8)(9)给两个真实、带标签的比值：
$$
\varrho_A=\frac{c_A^{(1)}}{c_A^{(0)}}
=\frac{c_B^{(1)}}{c_B^{(0)}}
=\frac{A_\Phi h_1^2}{b_\infty^2},
$$
$$
\varrho_C=\frac{c_C^{(1)}}{c_C^{(0)}}
=\frac{c_D^{(1)}}{c_D^{(0)}}
=-\frac{h_1^2(2\sigma-A_\Phi a_\infty)}
{a_\infty b_\infty^2},
$$
$$
\varrho_A-\varrho_C=\frac{2\sigma h_1^2}
{a_\infty b_\infty^2}.
\tag{18}
$$
最后一式为已付单位，但下面的多项式恒等式不需要再反它。
允许其中某个比值为0；不选择两根中的一个。

置
$$
R_{\rm at}=V^{-1}
\operatorname{diag}(\varrho_A,\varrho_A,\varrho_C,\varrho_C)V.
\tag{19}
$$
V的逆只用原活动差的普通单位。
准确有
$$
H_1^{\rm at}=H_0^{\rm at}R_{\rm at}
$$
以及
$$
U=4R_{\rm at}-\operatorname{tr}(R_{\rm at})I_4,
\qquad
U^2=4(\varrho_A-\varrho_C)^2I_4.
\tag{20}
$$
这是任意交换底环中的实际相似变换恒等式，
不要求约化、半单性或从几何特征值反推矩阵关系。

Hankel的实际头也有普通付款。
$$
d_H=\det H_0^{\rm at}=(\prod_i c_i^{(0)})(\det V)^2
$$
为原已付单位。若
$$
\mathfrak h=\det A_0
$$
，则
$$
\mathfrak h=D^4d_H+\epsilon_{\mathfrak h},
\tag{21}
$$
epsilon由A0=DH0at+DE0作四列逐列替换给出：
$$
\epsilon_{\mathfrak h}=
\sum_{\nu=1}^4\det\bigl(
A_{0,1},\ldots,A_{0,\nu-1},
DE_{0,\nu},DH^{\rm at}_{0,\nu+1},\ldots,DH^{\rm at}_{0,4}
\bigr).
$$
每项含DE0的一列，正号由从左到右逐列替换确定。
若uH是D⁴dH的普通逆见证，
$$
1-\mathfrak h u_H=(1-D^4d_Hu_H)-\epsilon_{\mathfrak h}u_H\in J.
$$
故这个头也只由真实四个矩权和Vandermonde支付。

现在定义完全纯位置的矩阵和一个固定系数：
$$
B=\operatorname{adj}(A_0)A_1,\qquad
T=4B-\operatorname{tr}(B)I_4,\qquad
\boxed{\Omega(w,r)=e_3^{\mathsf T}T^2e_0.}
\tag{22}
$$
这里e0、e3是四维坐标列，编号0到3；
本篇始终取这一非对角元，没有搜索成功的minor或系数。

完整ordinary返回无需反mathfrak h。确切地，
$$
A_1-A_0R_{\rm at}=D(E_1-E_0R_{\rm at}),
$$
$$
E_B=\operatorname{adj}(A_0)D(E_1-E_0R_{\rm at}),\qquad
B=\mathfrak h R_{\rm at}+E_B,
$$
$$
E_T=4E_B-\operatorname{tr}(E_B)I_4,\qquad
T=\mathfrak h U+E_T.
\tag{23}
$$
代入(20)，得到新源的完整原乘回：
$$
\boxed{
\Omega=
e_3^{\mathsf T}
\{\mathfrak h(UE_T+E_TU)+E_T^2\}e_0\in J.}
\tag{24}
$$
ET²保留全部二阶误差和nil。
因此(24)不是只在moment零商中写出的标量特征关系。

## 5. 纯位置多项式环、次数与固定K

原固定K采用升幂六坐标：
$$
K=
\begin{pmatrix}
0&0&0&0&5&-1\\
0&0&0&-32&5&-1\\
0&0&54&-4&5&0\\
0&-32&-4&-8&0&0\\
5&5&5&0&0&0\\
-1&-1&0&0&0&0
\end{pmatrix}.
\tag{25}
$$
$$
M_w=((w,-1),(1,0)),\ S_w=\operatorname{Sym}^5M_w,\ 
K_w=S_w^{\mathsf T}KS_w
$$
是与所有实际点列和幅度同步的真实变换。

det Mw=1，故S_w及其逆均为w的整数多项式矩阵。
固定K的逆只需2、5的有理幂分母。
因此(7)(11)(16)(22)给
$$
D,\ \Gamma_j,\ A_0,\ A_1,\ \Omega\in
\mathbb Z[1/10][w,r].
\tag{26}
$$
特别，模13见证没有隐藏的13分母，也没有先反D或mathfrak h。

实际三次为
$$
\boxed{
k_w(r)=(w+1)+5r-2w(w^2+3w-6)r^2
+w^2(w-2)(w+6)r^3.}
\tag{27}
$$
前篇已经在整个J中用反向零点图保厚付款w、w−2、w+6，
故本篇用有限w图覆盖整个J。
反向图中头为s²(1−2s)(1+6s)，s=0整厚面已由真实头单位排除；
不因本篇有限计算而遗漏该图。

直接次数计数为：
两个mu行的双次数≤(10,1)，两个nu行≤(18,5)，
因而
$$
D,\Gamma_j
$$
的(w,r)双次数≤(56,12)。
从(16)的显式多项式定义继续计数，
$$
\deg A_0\le(66,13),\quad
\deg A_1\le(74,17),\quad
\deg B\le(272,56),\quad
\boxed{\deg\Omega\le(544,112).}
\tag{28}
$$
均为保守上界，不冒称已运行得到实际次数。

## 6. k的有理不可约性：完整Gauss论证

(27)在Q[w]上对r的content为1，
因为r的一次系数是非零常数5。
若k在Q[w,r]有非平凡因子，两因子的r次数均为正；
r次数0的因子必须整除常数5，因而只能是单位。

k本身在Z[w,r] primitive，可将假定因子取为整数primitive因子。
它们的r首项乘积是
$$
w^2(w-2)(w+6).
$$
在w=1并模5时该值为3，所以两个因子的r次数均不下降。
但
$$
\overline{k_1}(r)=3r^3+4r^2+2
$$
在r=0,1,2,3,4的值依次是
$$
2,4,2,4,3.
$$
它是F5上的不可约三次，矛盾。
故
$$
\boxed{k\text{ 在 }\mathbb Q[w,r]\text{ 及 }\mathbb Q(w)[r]\text{ 不可约}.}
\tag{29}
$$
这里只证明有理不可约，不借“绝对不可约”或光滑性。

## 7. 新Ω确不含k：原K的完整模13手算见证

本节全部是显示有限表的纯手算，没有执行数学程序。
取F13上的
$$
w=-2,\ r=-1
$$
，并作z=T+1。
实际总帧是
$$
M'=M_{-2}
\begin{pmatrix}1&-1\\0&1\end{pmatrix}
=\begin{pmatrix}-2&1\\1&-1\end{pmatrix},
\qquad
(M')^{-1}=\begin{pmatrix}-1&-1\\-1&-2\end{pmatrix}.
\tag{30}
$$
在这个平移坐标，
$$
k=z(7+4z+z^2),\qquad
\ell=z,\qquad
j=10z+4z^2+4z^3+8z^4+z^5.
\tag{31}
$$
这是k(r)=0的模13点，用作纯多项式见证；
它不是原物理解，也没有声称是Q上的k=0点。

为使K与Sym5的来源可逐项复核，
两个查询多项式经(M′)−1回原固定K坐标t，分别是
$$
\ell_{\rm old}=-(t+1)(t+2)^4,
$$
$$
j_{\rm old}=-(t+1)
[7(t+2)^2+4(t+1)(t+2)+(t+1)^2]^2.
$$
括号在F13等于12t²+3t+11=−(t−1)(t−2)。
两升幂系数向量及原K逆像是
$$
\begin{array}{c|c|c}
&\operatorname{coef}f&K^{-1}\operatorname{coef}f\\ \hline
\ell_{\rm old}&(10,4,9,7,4,12)&(9,5,5,1,11,6)\\
j_{\rm old}&(9,8,12,6,5,12)&(8,6,0,11,6,8)
\end{array}.
\tag{32}
$$
可直接用(25)乘回。也可使用以下准确固定逆公式：
若K u=f，则
$$
u_3=(f_0-f_1)/32,\quad
u_2=f_4/5+f_5,\quad
u_4=(f_2+4u_3-54u_2)/5,
$$
$$
u_5=5u_4-f_0,\quad
u_1=-(f_3+4u_2+8u_3)/32,\quad
u_0=-f_5-u_1.
\tag{33}
$$

Sym5(M′)−1的第j行是
$$
-\operatorname{coef}((t+1)^j(t+2)^{5-j}).
$$
去掉这个共同负号后的六行依次为
$$
\begin{pmatrix}
6&2&2&1&10&1\\
3&9&4&6&9&1\\
8&2&12&12&8&1\\
4&3&12&6&7&1\\
2&9&3&1&6&1\\
1&5&10&10&5&1
\end{pmatrix}.
\tag{34}
$$
于是两组真实查询矩在z坐标为
$$
(\mu_0,\ldots,\mu_5)=(4,5,12,8,5,1),\qquad
(\nu_0,\ldots,\nu_5)=(4,2,9,3,5,9).
\tag{35}
$$

固定的M、D和恢复四次为
$$
M=
\begin{pmatrix}
4&5&12&8\\
5&12&8&5\\
4&2&9&3\\
2&9&3&5
\end{pmatrix},\qquad
c=(5,1,5,9)^{\mathsf T},\qquad D=11,
$$
$$
g_{\rm rec}(z)=z^4+3z^3+z^2+7z+7.
\tag{36}
$$
例如M(7,7,1,3)ᵗ=(8,12,8,4)ᵗ=−c。
第一行除4并消去第一列后，剩下的三阶行列式为6，
故D=4·6=11。这里及下面的等式均在F13。

(13)给mu6=8、nu6=1，所以
$$
H_0=
\begin{pmatrix}
4&5&12&8\\
5&12&8&5\\
12&8&5&1\\
8&5&1&8
\end{pmatrix},
\qquad
H_1=
\begin{pmatrix}
4&2&9&3\\
2&9&3&5\\
9&3&5&9\\
3&5&9&1
\end{pmatrix},
\qquad \det H_0=7.
\tag{37}
$$
对H0用前两个主元4、9后，余二阶行列式为2；
故det H0=4·9·2=7。

在完整F13[z]/(g_rec)中，H0−1H1正是乘下列元素的算子：
$$
\rho(z)=6+5z+7z^2+5z^3.
\tag{38}
$$
验证只需H0(6,5,7,5)ᵗ=(4,2,9,3)ᵗ，
再用(11)两条递推和(13)。
它们确保两个Hankel矩阵都是同一四次商中两个线性泛函的乘法配对；
故上述四个值确定完整算子，而不是仅验证一列后猜整个矩阵。

由g_rec的Newton恒等，
$$
\operatorname{tr}z=10,\ \operatorname{tr}z^2=7,\
\operatorname{tr}z^3=0.
$$
所以tr rho=6、tr rho/4=8。
直接短除给
$$
\boxed{(\rho-8)^2
=5+3z+2z^2+3z^3\quad\bmod g_{\rm rec}.}
\tag{39}
$$
完整可复核的余式表是
$$
z^4=6+6z+12z^2+10z^3,\quad
z^5=8+z+9z^2+8z^3,\quad
z^6=9+4z+6z^2+11z^3.
$$
平方在约化前的0到6次系数是(4,6,10,11,8,5,12)，
代此三行即得(39)。

因此
$$
[(4H_0^{-1}H_1-\operatorname{tr}(H_0^{-1}H_1)I)^2]_{3,0}
=16\cdot3=9.
$$
又
$$
\mathfrak h=D^4\det H_0=11^4\cdot7=8.
$$
(22)的**字面纯多项式**值为
$$
\boxed{\Omega(-2,-1)=8^2\cdot9=4\ne0\pmod {13}.}
\tag{40}
$$

这里并未偷偷改变Ω所取的原T坐标。
单项式的平移矩阵P（列为(z−1)^j，0≤j≤3）首一三角且det P=1。
四行M的移位行再作两个det1的行变换，故D不变；
两个Hankel矩阵同时按P作配对基变换。
其比值矩阵及B按同一P共轭，1的坐标列不变，
次数≤3多项式的最高三次系数也不变。
所以固定(3,0)项在本次平移前后相同，(40)正是原定义Ω的值。

最后补全从模13到Q的逻辑。
k在Z_(13)[w,r]的content为单位，因为其r系数5为13单位。
Ω的所有系数由(26)为13整。
若Ω在Q[w,r]是k的倍数，primitive Gauss内容公式迫该商也13整。
在模13的(−2,−1)上，k=0而(40)为4，矛盾。
故
$$
k\nmid\Omega\text{ 在 }\mathbb Q[w,r]\text{ 中}.
\tag{41}
$$
结合(29)及k对r的primitive性，
k与Ω在Q(w)[r]互素。
没有用“模13某一点不为0”直接代替完整Gauss或有理不可约性。

## 8. 固定115阶伴随与保平方厚度的纯w源

取以下预先固定的普通系数矩阵：
$$
\mathscr S:
\mathbb Q[w][r]_{<112}\oplus\mathbb Q[w][r]_{<3}
\longrightarrow\mathbb Q[w][r]_{<115},
\qquad
(A,B)\longmapsto A k+B\Omega.
\tag{42}
$$
即112列r^j k（0≤j<112）和3列r^j Ω（0≤j<3），
升幂系数顺序固定0到114。
由(28)，所有列确在所示空间中。
定义
$$
\mathcal R_w=\det\mathscr S\in\mathbb Q[w].
\tag{43}
$$

(41)保证它非零。严格地说，在Q(w)上若A k+B Ω=0，
则互素性给k整除B；而deg B<3=deg k，故B=0、A=0。
因此这个115阶方阵可逆。
此证明允许Ω的实际r次数低于112，
不把固定次数上界的降头误认为行列式自动为0。

以普通伴随作用于常数坐标e0，
得到唯一指定的有限系数列(A_R,B_R)，满足
$$
\boxed{\mathcal R_w=A_R k+B_R\Omega.}
\tag{44}
$$
不反任何w函数、位置首项或Norm。
每个乘子就是固定伴随的一组系数，故可读而无需执行矩阵。

整列次数界给
$$
\deg_w\mathcal R_w
\le112\cdot4+3\cdot544=2080.
\tag{45}
$$
为了保原k(r)²而非k(r)的厚度，使用准确平方身份
$$
\boxed{
\mathcal R_w^2
=A_R^2 k^2+\Omega(2A_RB_Rk+B_R^2\Omega).}
\tag{46}
$$
k²的原J源来自(2)，Ω的完整原表示是(24)。
因此(46)证明(3)的ordinary成员，包括两厚CRT和它们相交前的全部nil。
未将(44)本身当作原J成员，也未先取k=0。

## 9. 独立raw定义、原尺度与普通回返

本篇的全部新差已在(6)(10)(14)(17)(23)(24)显示；
以下说明它们如何接回原物理而不丢定义误差。

若xi、gamma、K、极式或r为独立raw变量，
先使用前篇完整点列、Sym5、K及r的定义差。
例如r独立时
$$
H-h_1(T-r)
$$
还含h0+h1r，须并入epsilon_H，
不能只保原H的二到四次系数。
独立raw极式的(5)误差列增加
$$
-\mathcal L(\Delta_\xi,\Delta_\upsilon)^{\mathsf T}
$$
；K逆和点列定义差随后按(7)的六坐标全部运输。
独立g的全部四个系数费用先经前篇四行/伴随，再进入(14)。

每个ci^(s)都保(8)(9)中的真实gamma，
没有在有限表或正式模型里把它们归一成1。
(18)的同块比值是这两个真实差列给出的字面比例，
不来自对任意两个自由极式的假设。
V的逆只含原活动差，D、h1、sigma和mathfrak h逆的付款均有显示普通见证；
(24)(46)本身不需要mathfrak h的逆。

对任意乘积或正幂，原差使用
$$
AB-A_*B_*=(A-A_*)B+A_*(B-B_*),
$$
$$
A^n-A_*^n=(A-A_*)\sum_{j=0}^{n-1}A^{n-1-j}A_*^j.
\tag{47}
$$
对已经支付的逆，保
$$
U^{-1}-U_*^{-1}=-(U-U_*)U^{-1}U_*^{-1},
\qquad
1-U_*e_U=(1-Ue_U)+(U-U_*)e_U.
\tag{48}
$$
矩阵行列式使用前篇相同的逐列有限差，
伴随逐项是3阶行列式，也逐列还费。
所以(14)包含的g_rec费用、ET²和(46)的Ω²费用
全部是有限ordinary运输，不依赖radical或只在几何点的等式。

## 10. 全部有序五点位置的有限核心

令d=deg mathcal Rw。
若d=0，则(46)已经给出原J中的非零有理常数，
从而给ordinary1；这不是先进入零代数再把0=1充作原证书。
本篇没有判断实际d是否为0。

若d>0，取初始Q代数
$$
A_0^{\rm pos}
=\mathbb Q[w]/\left(\mathcal R_w(w)^2/
\operatorname{lc}(\mathcal R_w)^2\right).
\tag{49}
$$
这是首一2d次关系，保mathcal Rw的全部原重数及新增平方。
其长度为2d≤4160。
只将非零有理常数lc当作Q的单位，不倒未知参数头。

再沿前篇已付的
$$
S_w=w(w-2)(w+6)
$$
保实际支撑。
有限Artin代数的这种局部化是一个完整商分量，长度不增加。
具体地，在长度N的有限代数中，对乘S的算子取
$$
A=\ker M_S^N\oplus\operatorname{im}M_S^N.
$$
两项都是理想，前一项被S的N次幂杀掉，后一项上S可逆。
这里首次可取N=2d；完整首一呈示使每个S^N核关系有有限普通余商。
连(46)与Sw的原单位正幂见证，核分量在实际物理像中普通消失。
后面的D、mathfrak h及活动支撑也用同一论证，
不选常数根、不反未知Norm、不删nil。

令a3=w²(w−2)(w+6)。
在上述支撑上继续初始首一6次关系
$$
k_w(r)^2/a_3^2=0.
\tag{50}
$$
它保e²而非e。
然后保实际D、mathfrak h及其它必要位置头的普通单位像，
使用同一g_rec按A、B、C、D次序形成完整首一4、3、2、1根塔。
该塔初始秩4·3·2=24；
每层的有限差商误差已由前篇的g_rec−∏(T−xi)明确给出。

因此必要纯位置代数的长度满足
$$
\boxed{
\dim_{\mathbb Q}B_{\rm pos}
\le(2d)\cdot6\cdot24
=288d\le599040.}
\tag{51}
$$
支撑局部化、其余实际位置关系和原相容进一步取商，
只会减小该有限长度；没有声称这些后继仍为自由模块。

原坐标的恢复仍是
$$
(w x_i-1:x_i)
$$
和零点(w:1)。
xi=0对应某个原活动点在无穷，始终保留；
r=0也未取逆。
原零点无穷图已经在(27)所引真实反向头付款中完整处理。
所以(51)并不只覆盖所有点恰好有限的一个稠密图。

该有限呈示还保留辅助位置r；遗忘r后的实际五点坐标像同样有限，
且长度不超过(51)。这给整个平方列闭面J的
**全部有序五点必要位置**一个有限、保nil的核心。
权和五个真实幅度仍要满足全P/N、四mean、同m和全部K匹配；
本篇没有证明这些剩余物理相容可解，也没有宣称J排空。
旧χ=0条件位置768仍是该更小条件面上的另一个较紧上界，
无需重算其E8或任何旧FIRST。
