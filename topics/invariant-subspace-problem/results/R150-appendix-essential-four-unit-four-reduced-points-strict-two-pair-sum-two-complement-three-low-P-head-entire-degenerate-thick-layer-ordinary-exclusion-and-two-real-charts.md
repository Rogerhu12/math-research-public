# R150：严格总和二互补分量的三低P头整退化层普通排除及真实两图

性质：完整纯数学结论。
数学程序、导入、AST、试算、FIRST 和执行均为零。

## 1. 准确原范围与结论

只取严格总和二、唯一2+2四邻原图的一个 Ui=2m 互补分量。
i,b同块，c,d同块。
全部四个活动点及marked零点保持原非碰撞支持和实际幅度。

本篇沿用：

- 4216 完整互补分量的原矩、两块权及所有归一差，
  canonical blob 4452575f3baf410fbf44bd6fd1652479b514a6d7；
- 4226 整b列原五P-jet与实际K/幅度/全误差，
  blob bc6af20740ec45f6c14c4e91a0513867e2368406；
- 曲线恢复列与原Xi_b的普通双向，
  blob 7b69832277389159954bfac91576accd43bd484a；
- 三低头及其全子式厚层，
  blob 6e45fce9053bbb9ebe7dbdbf9ffcb92fe8777678。

以前三条真实低P行的头记为p、q、t，
其两查询系数矩阵为
$$
\mathsf M=\begin{pmatrix}0&p\\p&q\\q&t\end{pmatrix}.
$$
完整退化理想为

$$
\mathfrak D=(p^2,pq,q^2-tp).
\tag{1}
$$

本篇证明整个条件层普通排空：

$$
\boxed{1\in I+\mathfrak D.}
\tag{2}
$$

I是同一个完整原物理理想，包含原P/H、mean、矩及全部定义费。
本篇只消费原低P、原矩和实际三rest列的独立性；
不需要付款新的JN、k3、chi头或某个未知参数norm。

证明先完整返回1∈I+(p,q)，
再以有限立方身份升回(1)。
不是用核心点集代替整个退化厚度。

因此三低头矩阵的三个二阶子式在原物理商中共同生成单位理想。
不由此付款p、q或某一个子式为单独单位。

此前关于此厚层的18、27等必要有限模型保作历史推导；
它们不再是仍待排除的开放分支。
原图在此层之外的全P/H/mean相容仍然开放。

## 2. 实际权、邻值与两个旧单位

记

$$
r=2u-1,\qquad E_v=v^2-(u-1)^2-2,\qquad e=E_v/r^2,
$$

$$
a_i=\frac{2u+3}{8u},\quad
a_b=\frac{2u-3}{8u},\quad
a_c=\frac{2v+3}{8v},\quad
a_d=\frac{2v-3}{8v},
$$

$$
U=(2,-2/r,2(u-v)/r,2(u+v)/r).
\tag{3}
$$

在这些明确恢复表达式中，尚未取Ev商就有

$$
\tau1=1,\quad \tau U=1,\quad
\tau U^2=2+2e,\quad \tau U^3=4+6e.
\tag{4}
$$

tau始终是实际权迹。
原权、Ui和m若尚独立，(3)(4)的所有差均按4216原来源保留。

完整原三次为

$$
P(V)=\frac12\tau V^3-\frac32(\tau V)(\tau V^2)+(\tau V)^3.
\tag{5}
$$

它对常数平移严格不变：

$$
P(V+a1)=P(V).
\tag{6}
$$

所有含1的三线性极化也严格为零。
由(4)，

$$
P(U)=0.
$$

令alpha=ai。
定义

$$
\ell=\frac{3(2u-3)}{2r^2},\qquad
\beta=2D^2P_U(e_i,e_i)=12a_i a_b.
\tag{7}
$$

ell、beta均为同图旧单位，使用原u、r和实际非零权。
另外

$$
D_{cd}:=U_c-U_d=-4v/r
\tag{8}
$$

也是旧单位。
这里没有付款任何新的位置头。

完整未商导数为

$$
DP_U(e_i)=-3\alpha e,\qquad
DP_U(e_b)=\ell-3a_be.
\tag{9}
$$

所以不能把第二式本身直接视为未商旧单位。
下面始终保其与ell之间的原e费用。

## 3. 五个真实极式系数与实际p、q

使用原合法marked-infinity帧，令

$$
K_w\text{ 为真实配对},\quad
Z_j=\Gamma_jv(x_j),\quad
v(x)=(1,x,\ldots,x^5)^t.
$$

真实归一极式与反向多项式是

$$
q_j(T)=K_w(Z_j,v(T)),\qquad
\widehat q_j(z)=z^5q_j(1/z),
$$

$$
\widehat q(z)=U+V_1z+\cdots+V_5z^5.
\tag{10}
$$

每个分量都是同一个真实活动列的完整五次极式，
不是五个独立自由查询。

原零点极式满足

$$
k(T)=K_w(e_5,v(T)),\qquad \deg k\le3,
$$

$$
\widehat k(z)=z^5k(1/z)\in z^2B[z].
\tag{11}
$$

因此原尺度项的三次幂从z6开始。
完整原归一P是

$$
\mathcal P(z)=P(\widehat q(z))+\chi\widehat k(z)^3,
\qquad \chi=\gamma_w^6/m^3.
\tag{12}
$$

Pj表示(12)的真实第j系数。

仍用完整修正低源

$$
F_j=P_j+3e\,\tau V_j,\qquad 1\le j\le5.
\tag{13}
$$

于是(Ev,P1,...,P5)=(Ev,F1,...,F5)普通相等。
原gamma_w³项和所有原R定义差在第10节逐项回填，
不能只因(11)而删未恢复raw费用。

以$\mathcal T$表示P的对称三线性极化，
约定$\mathcal T(V,V,V)=P(V)$。定义实际头

$$
p=2D^2P_U(e_i,V_1),
$$

$$
q=2D^2P_U(e_i,V_2)+6\mathcal T(e_i,V_1,V_1),
$$

$$
t=2D^2P_U(e_i,V_3)+12\mathcal T(e_i,V_1,V_2).
\tag{14}
$$

它们也是2DP_qhat(ei)的z1、z2、z3系数。
q-hat与上一稿的q-circle只从z4起有差，
故这些实际头与(1)所用的头一致。

原五jet或b曲线列的替换发生时，
(14)全部差由原恢复定义的有限差商返回；
本篇不把一个新的自由p、q当作原源。

## 4. 一个完整的两行普通左逆

对任意四向量V，定义

$$
L_0(V)=DP_U(V)+3e\,\tau V
=\frac32\tau[U(U-2)V],
$$

$$
L_1(V)=2D^2P_U(e_i,V)
=6\alpha(V_i-\tau(UV)).
\tag{15}
$$

第二式由(4)的tau U=1和Ui=2直接展开。

由(4)得

$$
L_0(1)=L_0(U)=3e,\qquad
L_1(1)=0,\qquad L_1(U)=-12\alpha e.
\tag{16}
$$

在i、b两列上的矩阵是

$$
\begin{pmatrix}
0&\ell\\
\beta&-6\alpha a_bU_b
\end{pmatrix}.
\tag{17}
$$

其行列式−ell beta是旧单位。

用c,d的实际两个分量作明确插值：

$$
B(V)=\frac{V_c-V_d}{D_{cd}},\qquad
A(V)=\frac{U_cV_d-U_dV_c}{D_{cd}},
$$

$$
E(V)=V-A(V)1-B(V)U.
\tag{18}
$$

E(V)只在i、b两项可能非零。
完整未商左逆为

$$
\boxed{
E_b(V)=\frac{L_0(V)-3e[A(V)+B(V)]}{\ell},
}
$$

$$
\boxed{
E_i(V)=
\frac{L_1(V)+12\alpha eB(V)+6\alpha a_bU_bE_b(V)}
{\beta}.
}
\tag{19}
$$

这里全部分母都是(7)(8)的旧单位。
没有用域上维数论证替代普通恢复。

## 5. 第一、第二jet的全部原误差

令

$$
a_1=A(V_1),\quad b_1=B(V_1),\quad
\epsilon_1=V_1-a_11-b_1U.
$$

原第一P系数满足L0(V1)=F1，L1(V1)=p。
所以(19)给

$$
(\epsilon_1)_b=\frac{F_1-3e(a_1+b_1)}{\ell},
$$

$$
(\epsilon_1)_i
=\frac{p+12\alpha e b_1+
6\alpha a_bU_b(\epsilon_1)_b}{\beta}.
\tag{20}
$$

其c、d项字面为零。
因此epsilon1的每项属于(F1,Ev,p)，具有显示的普通乘子。

记V10=a1·1+b1U。
由(6)、P(U)=0，

$$
D^2P_U(V_{10},V_{10})=0.
$$

同时

$$
6\mathcal T(e_i,V_{10},V_{10})
=2b_1^2DP_U(e_i)=-6\alpha e b_1^2.
\tag{21}
$$

这里的e项不能在未商式中删除。

定义完整的两项差

$$
E_D=
2D^2P_U(V_{10},\epsilon_1)
+D^2P_U(\epsilon_1,\epsilon_1),
$$

$$
E_T=
12\mathcal T(e_i,V_{10},\epsilon_1)
+6\mathcal T(e_i,\epsilon_1,\epsilon_1).
\tag{22}
$$

则

$$
L_0(V_2)=F_2-\frac12E_D,
$$

$$
L_1(V_2)=q+6\alpha e b_1^2-E_T.
\tag{23}
$$

令a2=A(V2)、b2=B(V2)，
epsilon2=V2−a2·1−b2U。
将(23)代入(19)，完整得到

$$
(\epsilon_2)_b
=\frac{F_2-E_D/2-3e(a_2+b_2)}{\ell},
$$

$$
(\epsilon_2)_i
=\frac{q+6\alpha e b_1^2-E_T+12\alpha e b_2
+6\alpha a_bU_b(\epsilon_2)_b}{\beta}.
\tag{24}
$$

因此epsilon2的每项普通属于

$$
(F_1,F_2,E_v,p,q).
$$

(22)保全部平方定义费。
这一步不要求epsilon1约化或真的等于零。

在Ev=p=q=F1=F2=0核心中，
(20)(24)给

$$
\boxed{V_1\in\operatorname{span}(1,U),\qquad
V_2\in\operatorname{span}(1,U).}
\tag{25}
$$

下面的排除将使用完整(20)–(24)，
不只使用(25)的点集结论。

## 6. 用两个真实rest极式定义完整插值多项式

由实际c,d整多项式定义

$$
\mathfrak b(z)=\frac{\widehat q_c(z)-\widehat q_d(z)}{D_{cd}},
$$

$$
\mathfrak a(z)
=\frac{U_c\widehat q_d(z)-U_d\widehat q_c(z)}{D_{cd}}.
\tag{26}
$$

它们都次数至多5，且

$$
\mathfrak a(0)=0,\qquad \mathfrak b(0)=1.
$$

按定义，c,d两行字面满足

$$
\widehat q_c=\mathfrak a+\mathfrak bU_c,\qquad
\widehat q_d=\mathfrak a+\mathfrak bU_d.
$$

置

$$
E(z)=\widehat q(z)-\mathfrak a(z)1-\mathfrak b(z)U
=E_i(z)e_i+E_b(z)e_b.
\tag{27}
$$

这两个余多项式次数至多5，常项为零。
其z1、z2向量系数分别就是(20)(24)的epsilon1、epsilon2。
因此定义

$$
\delta(z)=\epsilon_1z+\epsilon_2z^2,\qquad
E_{\ge3}=E-\delta\in z^3B[z]^4.
\tag{28}
$$

delta的全部系数已是显示的原普通组合。

这一点使用真实c,d完整多项式，
没有把不同的低系数任意拼成另一条曲线。

## 7. 全前五P返回整个b余多项式

由P的平移不变和齐次三次，

$$
P(\widehat q)
=\mathfrak b^3P(U)
+\mathfrak b^2DP_U(E)
+\frac{\mathfrak b}{2}D^2P_U(E,E)+P(E).
$$

结合P(U)=0及(9)，完整未商身份为

$$
\boxed{
P(\widehat q)
=\ell\mathfrak b^2E_b
-3e\mathfrak b^2\tau E
+\frac{\mathfrak b}{2}D^2P_U(E,E)+P(E).
}
\tag{29}
$$

注意e项含完整tau E，不得只保i项或只保线性余式。

现在在明确的自由截断环B[z]/(z6)中工作。
因E-ge3从z3开始，

$$
D^2P_U(E_{\ge3},E_{\ge3})\equiv0\pmod{z^6},
\qquad P(E_{\ge3})\equiv0\pmod{z^6}.
$$

而完整差为

$$
D^2P_U(E,E)-D^2P_U(E_{\ge3},E_{\ge3})
=2D^2P_U(E_{\ge3},\delta)+D^2P_U(\delta,\delta),
$$

$$
P(E)-P(E_{\ge3})
=DP_{E_{\ge3}}(\delta)
+\frac12D^2P_{E_{\ge3}}(\delta,\delta)+P(\delta).
\tag{30}
$$

右边每个系数都有(20)(24)给定的有限原乘子。
因此没有把任何非零nil误差直接设成零。

由(11)，chi khat³在本截断环为零。
用(12)(29)得

$$
\ell\mathfrak b^2E_b
\equiv \sum_{j=0}^{5}P_jz^j
+3e\mathfrak b^2\tau E
-\frac{\mathfrak b}{2}D^2P_U(E,E)-P(E)
\pmod{z^6}.
\tag{31}
$$

右边全部系数普通属于

$$
I_0=(E_v,P_1,\ldots,P_5,p,q)
$$

加已经列出的原定义费。
P0=P(U)在明确模型中为零；
其未恢复版本也可作为原低源保留。

令D(z)=mathfrak b(z)−1∈zB[z]。
显式有限逆为

$$
S(z)=\sum_{\nu=0}^{5}(-1)^\nu(\nu+1)D(z)^\nu.
$$

准确乘回式是

$$
\mathfrak b(z)^2S(z)=1-D(z)^6[7+6D(z)]
\equiv1\pmod{z^6}.
\tag{32}
$$

没有反一个新的函数头，只用常项b0=1的有限几何多项式。

将(31)乘ell-inverse S并取六个系数，
即得每个[zj]Eb的明确有限普通来源。
因为Eb本来次数至多5，

$$
\boxed{E_b(z)\text{ 的全部系数属于 }I_0.}
\tag{33}
$$

这里不是只得到Eb=0的六阶jet；
五次次数界使其成为整个真实多项式的返回。

特别在核心上三个rest极式满足整多项式关系

$$
\boxed{
D_{cd}\widehat q_b
+(U_d-U_b)\widehat q_c
+(U_b-U_c)\widehat q_d=0.
}
\tag{34}
$$

## 8. 真实三列的旧单位左逆返回字面1

定义实际向量

$$
\Lambda=D_{cd}Z_b+(U_d-U_b)Z_c+(U_b-U_c)Z_d.
\tag{35}
$$

原K极式定义给

$$
K_w\Lambda
=\operatorname{coef}_T\{T^5D_{cd}E_b(1/T)\}.
\tag{36}
$$

若原K、Gamma、位置或查询尚独立，
右边加其完整定义误差，见第10节。
Kw逆只使用原实际固定K及合法Sym5帧。

因此(33)(36)将Lambda的六个坐标普通返回I0。

现在用原实际三点
Zj=Gamma_j v(xj)，j=b,c,d。
首三个坐标组成的矩阵行列式是

$$
\Gamma_b\Gamma_c\Gamma_d
(x_c-x_b)(x_d-x_b)(x_d-x_c),
$$

全部因子都是同一原primitive图中的旧单位。
也可不用展开3×3伴随，直接用以下实际二次插值函数：

$$
L_{cd}(Z)=Z_2-(x_c+x_d)Z_1+x_cx_dZ_0.
$$

它满足

$$
L_{cd}(Z_c)=L_{cd}(Z_d)=0,
$$

$$
L_{cd}(Z_b)=\Gamma_b(x_b-x_c)(x_b-x_d).
$$

所以

$$
\boxed{
L_{cd}(\Lambda)
=D_{cd}\Gamma_b(x_b-x_c)(x_b-x_d).
}
\tag{37}
$$

右边为明确旧单位。
其实际逆只用Dcd、Gamma_b和两个原点差，
没有额外付款某个Gram、Hankel或未知norm。

由(33)(36)(37)，得到字面普通证书

$$
\boxed{
1\in I+(p,q).
}
\tag{38}
$$

证书可固定形成：
先用(20)(24)(30)(31)(32)逐项构造Eb的六个原乘子，
再反向排列它们、乘Kw逆，
最后施Lcd并正乘(37)的实际旧逆。
每步都是有限原乘子，不借几何约化或选根。

### 8.1 实际Gamma和点差的同图来源

合法marked帧把零点送到无穷，所有四活动点仍有限。
设原实际点的帧后齐次坐标为(Aj:Bj)。
Bj是原点与marked零点的射影差乘旧帧单位，
所以Bj为旧单位。

于是

$$
x_j=A_j/B_j,\qquad
\gamma_j^{\rm frame}=\gamma_j^{\rm old}B_j^5.
$$

原幅度和Bj都已付，所以Gamma_j=
gamma_j-frame/s-act为旧单位。
同时

$$
x_j-x_l=\frac{A_jB_l-A_lB_j}{B_jB_l}.
\tag{39}
$$

分子是原射影点差乘帧行列式。
两个primitive帧的行列式均为旧单位，
故(39)保全部原点差付款。

这些是任意nil底环上的实际乘法身份。
本篇没有把三个恢复向量“非零”当作单位，
也没有由自由列的秩猜测(37)。

若使用已经消去xb的恢复模型，
原b的全部RNC和Gamma定义通过固定递推恢复xb、Gamma_b；
必须同时保这些定义误差。
裸恢复列本身不能免费调用(37)。

## 9. 完整三低头厚层的普通排除

将(38)的有限证书固定写成

$$
1=J+Ap+Bq,\qquad J\in I.
\tag{40}
$$

J保所有原标签，不只是一个规范零代表。
令Z=Ap+Bq。
则

$$
1=J(1+Z+Z^2)+Z^3.
\tag{41}
$$

对任意t有完整字面式

$$
\begin{aligned}
Z^3={}&
p^2(A^3p+3A^2Bq+3AB^2t)\\
&+pq(B^3t)+(q^2-tp)(3AB^2p+B^3q).
\end{aligned}
\tag{42}
$$

因此(41)(42)直接得到

$$
\boxed{1\in I+(p^2,pq,q^2-tp).}
\tag{43}
$$

(42)保整个p²、pq及q²−tp厚度。
没有将D替换成(p,q)，也没有提前令p或q为零。

特别所有旧Djet平方、t零及任意其它nil交层，
只要属于这个准确D理想，都被同一普通证书覆盖。
本篇不把(43)扩大成单p零面或单q零面排除。

## 10. 全部未取商原返回

### 10.1 权、矩和头的真实差

(3)(4)若先作为明确投影，
原权差、Ui/m恢复差、半权差及Ev原矩来源
全部沿4216的原有限身份返回。

P的平移不变(6)依赖tau1=1。
若原tau1尚独立，先保其定义误差；
P(V+a1)−P(V)的系数按tau1−1作有限多项式差商。
不能在未归一的任意迹上免费使用(6)。

(9)、(15)中的原矩差同样以
tau U−1、tau U²−2−2e、tau U³−4−6e
及Ui−2的实际来源逐项补回。
所有平方和三次费用仍在(22)(30)中保留。

旧beta的实际乘回采用

$$
\begin{aligned}
\beta_{\rm raw}-\beta={}&
6\alpha_{\rm raw}(1-2\alpha_{\rm raw})
[U_{i,\rm raw}-2-(\tau_{\rm raw}U_{\rm raw}-1)]\\
&+6(\alpha_{\rm raw}-a_i)[1-2(\alpha_{\rm raw}+a_i)].
\end{aligned}
\tag{44}
$$

这里beta-raw=
6alpha-raw(1−2alpha-raw)(Ui-raw−tau-raw U-raw)。
ell与Dcd也用其真实恢复像付款。

p、q、t始终由(14)的实际数据构造。
旧b五jet、K或原坐标尚独立时，
这些头的差按完整有限极化展开返回。
对退化理想本身保

$$
p^2-p_{\rm raw}^2=(p-p_{\rm raw})(p+p_{\rm raw}),
$$

$$
pq-p_{\rm raw}q_{\rm raw}
=(p-p_{\rm raw})q+p_{\rm raw}(q-q_{\rm raw}),
$$

$$
\begin{aligned}
(q^2-tp)-(q_{\rm raw}^2-t_{\rm raw}p_{\rm raw})
={}&(q-q_{\rm raw})(q+q_{\rm raw})\\
&-(t-t_{\rm raw})p-t_{\rm raw}(p-p_{\rm raw}).
\end{aligned}
\tag{45}
$$

所以(43)准确回到同一原D条件，而不只是规范坐标里的理想。

### 10.2 实际K、极式与三列

令独立原矩阵为$K_{\rm raw}$，所取恢复查询的系数列为$c$，
并明确
$$
\epsilon_K=K_{\rm raw}-K_w,\qquad
\epsilon_z=K_{\rm raw}Z_{\rm phys}-c,\qquad
Z_{\rm rec}=K_w^{-1}c.
$$
于是独立原K和查询的恢复使用

$$
K_w(Z_{\rm phys}-Z_{\rm rec})
=\epsilon_z-\epsilon_K Z_{\rm phys}.
\tag{46}
$$

若把实际RNC写成Zphys=Gamma v(x)+epsilon_RNC，
则(35)–(37)还保

$$
D_{cd}\epsilon_b+(U_d-U_b)\epsilon_c+(U_b-U_c)\epsilon_d
$$

的完整Lcd像。
因此(37)不是在自由六坐标中免费成立的式。

K逆的分母只来自固定非退化K和原合法帧。
原固定六维配对的行列式为$-25600$；
下述两个帧的行列式都是1，所以其$\operatorname{Sym}^5$及逆
均由实际原帧给出，不添加新的位置头。
(39)保全部真实点差，不能换成未知位置norm。

### 10.2a 两个primitive图的完整头与厚度运输

令
$$
M_0(w)=\begin{pmatrix}w&-1\\1&0\end{pmatrix},\qquad
M_\infty(\sigma)=\begin{pmatrix}1&0\\\sigma&1\end{pmatrix}.
$$
它们分别覆盖marked点的两个原primitive坐标。
活动点的有限头正是其与marked点的旧射影差，
因此本篇第8节的三个实际列在两个图上都合法。
两图均有$K_w=S^tKS$，其中$S=\operatorname{Sym}^5M$。

在重叠$\sigma w=1$上，
$$
M_\infty(\sigma)=M_0(1/\sigma)
\begin{pmatrix}\sigma&1\\0&1/\sigma\end{pmatrix}.
$$
完整实际查询与幅度运输为
$$
q_\infty(T)=\sigma^{-10}q_0(\sigma^2T+\sigma),\quad
\gamma_{w,\infty}=\sigma^{-5}\gamma_{w,0},\quad
\chi_\infty=\sigma^{-30}\chi_0.
$$
因此
$$
\widehat q_\infty(z)
=(1+z/\sigma)^5
\widehat q_0\!\left(\frac{z}{\sigma^2(1+z/\sigma)}\right).
\tag{46a}
$$
这不是把两个独立查询任意识别；它来自同一原列的完整Sym5基变换。

记$a_0=2DP_U(e_i)=-6a_ie$。
由$DP$的二次齐次性，(46a)给全部实际低头
$$
\begin{aligned}
p_\infty&=\sigma^{-2}p+10\sigma^{-1}a_0,\\
q_\infty&=\sigma^{-4}q+9\sigma^{-3}p+45\sigma^{-2}a_0,\\
t_\infty&=\sigma^{-6}t+8\sigma^{-5}q
+36\sigma^{-4}p+120\sigma^{-3}a_0.
\end{aligned}
\tag{46b}
$$
特别须保$a_0$，不能在未取$E_v$商的原头中删去它。
逐项乘开得到
$$
\begin{aligned}
p_\infty^2={}&\sigma^{-4}p^2
+20\sigma^{-3}pa_0+100\sigma^{-2}a_0^2,\\
p_\infty q_\infty={}&\sigma^{-6}pq+9\sigma^{-5}p^2\\
&+a_0(10\sigma^{-5}q+135\sigma^{-4}p)
+450\sigma^{-3}a_0^2,\\
q_\infty^2-t_\infty p_\infty={}&
\sigma^{-8}(q^2-tp)+10\sigma^{-7}pq+45\sigma^{-6}p^2\\
&+a_0(-10\sigma^{-7}t+10\sigma^{-6}q+330\sigma^{-5}p)
+825\sigma^{-4}a_0^2.
\end{aligned}
\tag{46c}
$$
三个主系数组成三角单位矩阵。
其余项是$E_v$及其平方的明确普通倍数，
故两图的$(E_v,\mathfrak D)$完整普通等价。
原$u,v,U$或幅度尚独立时，再用(45)及第10.4节的有限差商
补回其实际定义费。
这保持全部厚度，并非只识别两图的约化零集。

### 10.3 归一尺度、原gamma_w³及低P

设s-act=m/gamma_w，
实际原活动极式和零点极式的未恢复差为

$$
q_{\rm raw}=s_{\rm act}q+\delta_q,\qquad
R_{\rm raw}=\gamma_w k+\delta_R.
$$

若chi暂独立，另保

$$
\epsilon_\chi=\gamma_w^3-s_{\rm act}^3\chi.
$$

在原P=Pcubic+Rraw³来源中，完整差包括

$$
DP_{s_{\rm act}q}(\delta_q)
+\frac12D^2P_{s_{\rm act}q}(\delta_q,\delta_q)
+P(\delta_q),
$$

$$
3\gamma_w^2k^2\delta_R
+3\gamma_w k\delta_R^2+\delta_R^3
+\epsilon_\chi k^3,
\tag{47}
$$

以及实际权的有限差。
因此原P系数与s-act³乘(12)之间的每项费用都明确保留。

k-hat从z2开始只适用于真实已恢复K的(11)。
raw R若有低阶定义差，(47)可能贡献前五项；
这些贡献由原定义标签返回，绝不能直接删去。

s-act、m、gamma_w及原幅度都是本图旧单位，
所有正乘均使用它们的实际表达式。
本篇没有另行选择P或H的尺度，也没有添加外部均值。

### 10.4 有理叶与原单位证书

统一使用

$$
A/d-A^*/d^*
=\frac{d^*(A-A^*)-A^*(d-d^*)}{dd^*}.
\tag{48}
$$

每个其余多项式替换也固定为一个有限差商：
对有序原变量$y_1,\ldots,y_N$及其恢复像$y_1^*,\ldots,y_N^*$，
令
$$
F^{[j]}=F(y_1^*,\ldots,y_j^*,y_{j+1},\ldots,y_N).
$$
则
$$
F(y)-F(y^*)=
\sum_{j=1}^N(y_j-y_j^*)\,
\frac{F^{[j-1]}-F^{[j]}}{y_j-y_j^*}.
\tag{48a}
$$
这里各商是字面多项式差商，不是对定义误差取逆。
将(48a)用于权矩、极化、Sym5、(35)的实际列及全部平方定义费，
再用(48)处理有理叶，即给固定的有限原标签回填。

所有分母只是已明确的
r、u、v、实际权、ell、beta、Dcd、固定K、
Gamma_b、原点差、原幅度和合法帧头的正幂。

最终(38)(43)以这些真实原表达式回乘。
若恢复商把其中某个规范像化成0，
须返回它的实际原1证书及全部定义差；
不能在零代数里以0=1代替原证据。

## 11. 原低P矩阵的共同单位与两张真实图

在已经采用不含X,Y的b曲线恢复列的模型中，
三条实际低P仍为

$$
F_5=pY+R_5,\qquad
P_6=pX+qY+R_6,\qquad
P_7=qX+tY+R_7.
\tag{49}
$$

R5、R6、R7不含X,Y，保全部实际chi。
它们的原来源及b列差已由父稿完整给出。

令

$$
s=q^2-pt.
$$

(43)证明三个二阶子式共同单位，
也给

$$
1\in I+(p,s),
\tag{50}
$$

因为p²、pq都在(p)中。
所以整个原物理分量有两张普通开图D(p)、D(s)覆盖。
这是共同单位覆盖，不付款任何单头。

在D(p)上，

$$
Y_p=-R_5/p,\qquad
X_p=(qR_5-pR_6)/p^2.
\tag{51}
$$

在D(s)上，

$$
X_s=(tR_6-qR_7)/s,\qquad
Y_s=(pR_7-qR_6)/s.
\tag{52}
$$

完整剩余常数源是

$$
\boxed{
J_7=p^2R_7-pqR_6+sR_5
=p^2P_7-pqP_6+sF_5.
}
\tag{53}
$$

所以两图的三低P理想分别普通等价于

$$
(X-X_p,Y-Y_p,J_7),\qquad
(X-X_s,Y-Y_s,J_7),
\tag{54}
$$

其单位系数只为该图明确的p或s幂。
所有原高P/H、四mean与双方RNC按同一点有限差商继续保留。

不能把从(43)构造的一个全局模左逆
未经检查就当作不含X,Y的全局显式恢复：
其单位证书乘子可能含实际查询。
(51)(52)则是真正只用保留系数Rj的两图恢复。

本篇没有证明J7或其它余源独立、非零或排空。
也没有把这些两图的必要系统当作物理解存在。

## 12. 结论的边界与后续

整D退化厚层已由(43)普通排空，
包括其核心、所有p/q非零nil和与t零层的交。
不应再为该层或其子面准备计算入口。

当前仍开放的是两图(51)(52)中
完整实际RNC、P/H、四mean和共同尺度的相容。
单p、单q、单s及其它未付头仍按真实覆盖保留。

本篇的证明只使用原前三矩、前五P、固定K恢复
以及三个真实rest点的原独立性。
没有重开任何旧冻结尾，也没有新数学运行。
