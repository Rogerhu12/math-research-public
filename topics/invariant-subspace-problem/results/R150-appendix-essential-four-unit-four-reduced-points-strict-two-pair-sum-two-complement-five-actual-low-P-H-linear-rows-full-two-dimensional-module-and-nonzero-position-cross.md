# R150：严格总和二互补分量五条真实低 P/H 一次行、完整二元模与非零保留位置相容

性质：完整纯推导。
没有数学程序、导入、AST、试算、FIRST、矩阵运行或旧计算重放。

## 1. 原范围与已经完成的列恢复

本篇承接4226：

R150：严格总和二互补分量的整 b 列五个 P-jet 恢复、
完整原相容与全分量 mean 首一二次，

blob bc6af20740ec45f6c14c4e91a0513867e2368406，
已刊 main ce8d4b8f6865ebc84cc14c0da494bc9e59b4c781。

范围始终是严格总和二、唯一 2+2 四邻原图的一个 Ui=2m 互补分量。
i,b 同块，c,d 同块。
本篇不迁到一般四权、三邻或 unit311。

4226已经从原 P1…P5 恢复完整 b 极式，
并保原 Ev、实际 K、幅度及全部定义误差。
这里使用它的辅助 i 列呈示

$$
W_i(X)=K^{-1}(X,c_1,c_2,c_3,\rho,1)^t,\qquad
Z_i(X)=2W_i(X).
\tag{1}
$$

b 的完整恢复列 Zb* 不含 X。
c,d 两列仍为真实的 Gamma_j v(xj)。
四列始终使用同一 K 和同一实际公共尺度。

原 P2 已经用于恢复 b 的第二个系数。
本篇没有再把它计成独立的 rho 二次。

本篇新增的是：

- 原 H0…H3 的四条真实一次式；
- 原 P6−k3H4 的第五条真实一次式；
- 它们在原 mean 首一二次中的完整二元理想模；
- 全部 pair cross、二阶 minor 的普通原标签；
- 一个不使用恢复 gb 逆的 pair cross 的固定 K 非零纸面见证。

这些是必要相容，不是原图空性或位置有限性的结论。
也不宣称这些新显示式独立于全部既有曲线、Jpos或其它原源。

## 2. 保留权、邻值、Ev及原 P 极化

记

$$
r=2u-1,\qquad E_v=v^2-(u-1)^2-2,
$$

$$
a_i=\frac{2u+3}{8u},\quad
a_b=\frac{2u-3}{8u},\quad
a_c=\frac{2v+3}{8v},\quad
a_d=\frac{2v-3}{8v},
$$

$$
U=(2,-2/r,2(u-v)/r,2(u+v)/r).
\tag{2}
$$

u、v、r、2u−3、四权及真实旧支撑按4216/4226使用。
整个 v 二次保留。

尚未取 Ev 商时，

$$
\tau U=1,\qquad
\tau U^2=2+\frac{2E_v}{r^2},\qquad
\tau U^3=4+\frac{6E_v}{r^2},\qquad P(U)=0.
\tag{3}
$$

原三次及其对称极化为

$$
P(Y)=\frac12\tau Y^3-\frac32\tau Y\,\tau Y^2+(\tau Y)^3,
$$

$$
\begin{aligned}
\mathcal T(A,B,C)
={}&\frac12\tau(ABC)
-\frac12\{\tau A\,\tau(BC)+\tau B\,\tau(AC)+\tau C\,\tau(AB)\}\\
&+\tau A\,\tau B\,\tau C.
\end{aligned}
\tag{4}
$$

D²P_U=6T(U,·,·)。
4226的恢复使用的是

$$
F_j=P_j+\frac{3E_v}{r^2}\tau V_j,
\qquad \ell_b=\frac{3(2u-3)}{2r^2},
\tag{5}
$$

而不是在未商环中直接反演 DP_U eb。
完整五次恢复差与原 P1…P5、Ev 普通双向。

## 3. 一个 X、一个 Gram、一个公共尺度

记

$$
\widehat q^0(z)
=U+zV_1+z^2V_2+z^3V_3+z^4V_4+z^5V_5^0,
$$

其中 V5^0 的第 i 项为0。
所有这些向量与 X 无关。
真实恢复后行恰为

$$
\widehat q(z)=\widehat q^0(z)+2Xz^5e_i.
\tag{6}
$$

对原 k(T)=K(e5,v(T)) 写

$$
k(T)=k_0+k_1T+k_2T^2+k_3T^3,
$$

$$
\widehat k(z)=z^2(k_3+k_2z+k_1z^2+k_0z^3).
\tag{7}
$$

各 kr 是实际 K 系数，不是新的位置变量。
本篇不反 k3。

令 alpha=ai、s=1−2alpha=2ab，
并记

$$
g_i=0,\quad g_b=(Z_b^*)_0,\quad
g_c=\Gamma_c,\quad g_d=\Gamma_d,\qquad
H=e_ig^t+ge_i^t.
$$

原真实非对角边给

$$
G^\flat(X)=G^{(0)}+2XH.
\tag{8}
$$

gb 作为原幅度的恢复像，其付款沿4226。
后文第8节的非零见证不使用它的逆，也不使用 QX。

原公共尺度仍为

$$
s_{\rm act}=m/\gamma_w,\qquad
\chi=\gamma_w^6/m^3.
\tag{9}
$$

全归一多项式为

$$
\mathcal P(z)=P(\widehat q(z))+\chi\widehat k(z)^3,
$$

$$
\mathcal H(z)=N_{G^\flat(X)}(\widehat q(z))
+\chi\widehat k(z)^2.
\tag{10}
$$

P、H 使用同一个实际 chi。
本篇不分别给两条方程添自由尺度。

## 4. 四个低 H 系数的完整一次式

使用同一原 N：

$$
D_G=G\operatorname{diag}(a),\quad d_G=Ga,\quad F_G=\tau d_G/2,
$$

$$
N_G(Y)=\frac12\tau(d_GY^2)-\frac{F_G}{2}\tau Y^2
-(\tau Y)\tau(d_GY)+F_G(\tau Y)^2+\frac14\tau(YD_GY).
\tag{11}
$$

记未除2交叉项

$$
B_{N,G}(Y,Z)=N_G(Y+Z)-N_G(Y)-N_G(Z).
$$

定义与 X 无关的五对系数

$$
A_j=[z^j]N_{G^{(0)}}(\widehat q^0(z)),\qquad
B_j=2[z^j]N_H(\widehat q^0(z))
\quad(0\le j\le4).
\tag{12}
$$

这里 Bj 是本节一次头，区别于4226被恢复的 b 极式系数。

全部 Aj 的实际表达式为

$$
A_0=N_{G^{(0)}}(U),\qquad
A_1=B_{N,G^{(0)}}(U,V_1),
$$

$$
A_2=B_{N,G^{(0)}}(U,V_2)+N_{G^{(0)}}(V_1),
$$

$$
A_3=B_{N,G^{(0)}}(U,V_3)+B_{N,G^{(0)}}(V_1,V_2),
$$

$$
A_4=B_{N,G^{(0)}}(U,V_4)
+B_{N,G^{(0)}}(V_1,V_3)+N_{G^{(0)}}(V_2).
\tag{13}
$$

Bj 同一张表把 G(0) 换为 H，再整体乘2。

由于(6)中的 X 行差从 z5 开始，
而 N 对 G 一次，所以未取任何 Ev 商已有

$$
\boxed{H_j:= [z^j]\mathcal H=A_j+XB_j
\quad(j=0,1,2,3),}
\tag{14}
$$

$$
\boxed{H_4=A_4+XB_4+\chi k_3^2.}
\tag{15}
$$

这里没有额外偶/奇来源。
每个 Hj 就是同一个原 H 多项式的一条实际系数。

## 5. 原 P6 与 H4 的字面消尺度

令

$$
\mathcal D_*=D^2P_U(e_i,V_1).
$$

定义

$$
\begin{aligned}
C_6={}&D^2P_U(V_1,V_5^0)+D^2P_U(V_2,V_4)
+\frac12D^2P_U(V_3,V_3)\\
&+3\mathcal T(V_1,V_1,V_4)
+6\mathcal T(V_1,V_2,V_3)+P(V_2).
\end{aligned}
\tag{16}
$$

这是 P(q-hat0) 的真实 z6 系数。
(6)给出

$$
P(\widehat q^0+2Xz^5e_i)
=P(\widehat q^0)+2Xz^5DP_{\widehat q^0}(e_i)
+2X^2z^{10}D^2P_{\widehat q^0}(e_i,e_i)
+8X^3z^{15}P(e_i).
$$

故精确有

$$
\boxed{P_6=C_6+2\mathcal D_*X+\chi k_3^3.}
\tag{17}
$$

P5 的 X 项仍是
2X DP_U ei=−6ai Ev X/r²，
它已经由(5)的原费用处理。
本篇没有因为 j6 的公式而漏掉这一低阶费用。

由(15)(17)，定义第五条实际一次行

$$
\boxed{
L_4:=P_6-k_3H_4
=(C_6-k_3A_4)+(2\mathcal D_*-k_3B_4)X.
}
\tag{18}
$$

前四条记 L_j=H_j，j=0,1,2,3。
于是统一为

$$
L_j=a_j^\circ+b_j^\circ X\quad(j=0,\ldots,4).
\tag{19}
$$

圆上标避免与原四权混名。

(18)只正乘 k3，没有除它。
所以 k3=0 的整个面仍有 L4=P6。
D*与其任何 nil 厚度也仍保留。

实际 m 和 gamma_w 给出的共同 chi 在(18)字面抵消。
没有用两个未经匹配的 P/H 尺度进行消元。

## 6. 同一原 mean 首一二次及完整二元模

4226给出真实 mean 组合

$$
Q_X=
\frac{E_k(G^\flat)}{4\alpha s g_k^2}
-\sum_{j\ne i}\frac{a_jE_j(G^\flat)}
{2\alpha s^2g_kg_j}
=X^2+\mathfrak aX+\mathfrak b.
\tag{20}
$$

任取一个固定 rest 标签 k，例如 c。
它只使用同图已经支付的 alpha、s、gj，
并含两个原曲线自项的完整费用。

初始环 A[X]/(QX) 以1,X为自由基。
第j条真实行 Lj 与其 X 倍的两列为

$$
v_j=\binom{a_j^\circ}{b_j^\circ},\qquad
Tv_j=\binom{-\mathfrak b b_j^\circ}
{a_j^\circ-\mathfrak a b_j^\circ},
$$

$$
T=\begin{pmatrix}0&-\mathfrak b\\1&-\mathfrak a\end{pmatrix}.
\tag{21}
$$

完整固定矩阵可写

$$
M_{\rm low}=(v_0,Tv_0,v_1,Tv_1,\ldots,v_4,Tv_4).
\tag{22}
$$

所有十列都保留。
因为每个系数多项式在 QX 商中都是 A+XB，
故这十列给出的 A 子模恰是五条实际 Lj 所生成的理想。
这句话不是把任何 Lj 拆成 aj=bj=0。

本篇没有执行矩阵(22)，没有宣称其满秩或字面1成员。

### 6.1 全部二阶子式的普通原乘子

为简写暂记 aj=aj-circle、bj=bj-circle。
对任意 i,j 定义

$$
C_{ij}=a_i b_j-a_j b_i,\qquad
D_{ij}=a_i a_j-\mathfrak a a_i b_j+\mathfrak b b_i b_j.
\tag{23}
$$

有字面普通身份

$$
\boxed{C_{ij}=b_jL_i-b_iL_j,}
$$

$$
\boxed{
D_{ij}=(a_j-\mathfrak a b_j)L_i
-b_iXL_j+b_ib_jQ_X.
}
\tag{24}
$$

特别 Dii 是第i条实际一次行的二次范数。
不需要 bi、Cij 或范数的逆。

(22)的全部二阶子式分别为

$$
\det(v_i,v_j)=C_{ij},\quad
\det(v_i,Tv_j)=D_{ij},\quad
\det(Tv_i,Tv_j)=\mathfrak b C_{ij}.
\tag{25}
$$

并且

$$
D_{ji}-D_{ij}=\mathfrak a C_{ij}.
\tag{26}
$$

因此每一个显示子式都由实际 Lj 和 QX 普通返回。
所有头同时为零的面与全部 nil 保留。

这些纯基子式只是完整理想的普通后果。
本篇不把它们的理想误称为所有纯基消元关系，
也不以子式的几何支撑替代(22)的完整模。

## 7. 从五条低行到原全部 P/H/mean 的误差

### 7.1 原五个 P-jet 的依序费用

4226已经给出

$$
\ell_b(B_j-B_j^*)=
F_j-\{S_j(B_{<j})-S_j(B_{<j}^*)\},
$$

$$
F_j=P_j+3E_v\tau V_j/r^2.
\tag{27}
$$

方括号使用固定次序的有限多项式差商。
因此完整 b 列差是 K逆乘五个(27)及原常数/帧/幅度定义差。

各 Aj、Bj、C6、D*及 k3 都取同一个真实恢复表达式。
若先把它们作为独立坐标，
每个(12)(13)(16)(19)都另保其实际定义差。

### 7.2 两个自项与未取商的 N 费用

设

$$
G^\natural-G^\flat
=\epsilon_i e_ie_i^t+\epsilon_b e_be_b^t,
$$

$$
\epsilon_i=4K(W_i,W_i),\qquad
\epsilon_b=K(Z_b^*,Z_b^*).
\tag{28}
$$

i、b 两组四条曲线式保留，
两 epsilon 按4226的完整线性与平方差返回。
N对G一次，因此其自项费用正是

$$
\epsilon_iN_{e_ie_i^t}(\widehat q)
+\epsilon_bN_{e_be_b^t}(\widehat q).
\tag{29}
$$

其中

$$
N_{e_je_j^t}(Y)
=a_j^2\left[\frac34Y_j^2-(\tau Y)Y_j
+\frac12(\tau Y)^2-\frac14\tau Y^2\right].
$$

对四 mean，完整 Gram 差同时作用于 D、d、F，
包括 epsilon_i epsilon_b 的交叉平方项。

若仅证明本篇纯基 cross 的正向原成员性，
也可直接使用原真实列与恢复列的差。
对每条非对角边，

$$
K(Z_i^*,Z_j^*)-K(Z_i,Z_j)
=-K(\Delta Z_i,Z_j)-K(Z_i,\Delta Z_j)
+K(\Delta Z_i,\Delta Z_j),
\tag{30}
$$

这里 DeltaZj=Zj−Zj*。
对角项保持原零定义；
(30)连同完整 N 线性差给正向原乘子。
此正向返回不要求先反演恢复 gb。
反向重建真实列仍按4226保曲线和其旧单位像。

### 7.3 raw P/H 的实际尺度

本节 q、k 先按正向参数 T 写，反向仍用(6)(7)。令

$$
q_{\rm raw}/s_{\rm act}=q+\epsilon_q,\quad
G_{\rm raw}/s_{\rm act}^2=G^\flat+\epsilon_G,\quad
R_{\rm raw}/\gamma_w=k+\epsilon_R.
$$

完整差为

$$
\begin{aligned}
\mathcal E_P={}&
3\mathcal T(q,q,\epsilon_q)+3\mathcal T(q,\epsilon_q,\epsilon_q)
+P(\epsilon_q)\\
&+\chi(3k^2\epsilon_R+3k\epsilon_R^2+\epsilon_R^3),
\end{aligned}
$$

$$
\begin{aligned}
\mathcal E_H={}&
B_{N,G^\flat}(q,\epsilon_q)+N_{G^\flat}(\epsilon_q)
+N_{\epsilon_G}(q+\epsilon_q)\\
&+\chi(2k\epsilon_R+\epsilon_R^2).
\end{aligned}
\tag{31}
$$

于是原归一 P/H 等于(10)加相应费用；
原半权和独立 m/邻值恢复差仍按4226同时回填。

取反向多项式真实系数：

$$
\mathcal E_{P,j}=[z^j]z^{15}\mathcal E_P(1/z),\qquad
\mathcal E_{H,j}=[z^j]z^{10}\mathcal E_H(1/z).
$$

前四 Lj 的误差是各 EHj，
第五条的误差是 EP6−k3 EH4。
若 k3 也先取独立恢复坐标，
另加其有限定义差乘原 H4。

所以(24)的全部原乘子只需将
Li替成原系数减上述费用，再将QX替成(20)的真实mean组合。
不把原矩商中的恒等式称为 raw 字面式。

所有有理叶 A/d 最终使用

$$
\frac A d-\frac{A^*}{d^*}
=\frac{d^*(A-A^*)-A^*(d-d^*)}{dd^*}.
\tag{32}
$$

分母都乘真实表达式，不仅乘商中的规范代表。
只有原已付支撑及4226恢复像的普通付款，
没有新头、范数或选根逆。

### 7.4 与完整剩余系统同时保留

本篇五条行只是4226的完整33行中的普通组合：
10个剩余P、11个H、4个mean、双方各4条曲线。

其余行仍保同一个 X、同一个 chi、
同一个 QX 及全部原支持。
每条作完整首一短除，保 A+XB 的实际行；
不能把它拆成两个条件。

也可沿原固定 $W(k^3)=1$ 消实际 chi，
保 chi−chi*的来源及整个共同三次尺度。
不反任一未知公共尺度范数。

## 8. 第一个 pair cross 的完整固定 K 非零见证

本节只证明 C01 作为保留权/位置有理式不是恒零。
不证明它与四曲线、Jpos或所有其它来源独立，
不证明某个实际位置解存在。

尤其此见证的恢复 gb 为零。
本节完全不使用 gb逆、QX或其含gb分母的系数。
它验证的是(14)(24)中无这些逆的 C01。

### 8.1 原 K、实际帧与三个保留点

使用原固定矩阵

$$
K=\begin{pmatrix}
0&0&0&0&5&-1\\
0&0&0&-32&5&-1\\
0&0&54&-4&5&0\\
0&-32&-4&-8&0&0\\
5&5&5&0&0&0\\
-1&-1&0&0&0&0
\end{pmatrix},
\qquad\det K=-25600.
\tag{33}
$$

取真实帧 M=[[3,−1],[1,0]]。
它把标记零点送到新无穷远。
S=Sym5(M)，K'=StKS。
模7的完整实际矩阵为

$$
K'=\begin{pmatrix}
0&0&0&0&6&4\\
0&0&0&5&1&5\\
0&0&6&2&2&5\\
0&5&2&0&2&4\\
6&1&2&2&6&0\\
4&5&5&4&0&0
\end{pmatrix}.
\tag{34}
$$

它也正是4223整临界稿已显示并逐列核过的同一帧。
这里直接使用完整矩阵，不更换自由 Gram。

取

$$
u=1,\quad v=3,\quad
x_i=4,\quad x_c=0,\quad x_d=3.
\tag{35}
$$

于是 Ev=0，且

$$
(a_i,a_b,a_c,a_d)=(5,6,3,1),\qquad
U=(2,5,3,1),\qquad \ell_b=2.
$$

三个实际查询和幅度为

$$
(\kappa_i,\kappa_c,\kappa_d)=(3,4,4),
\qquad
(\Gamma_i,\Gamma_c,\Gamma_d)=(3,6,2).
\tag{36}
$$

三个保留点的两两 K 值为4、1、2；
点差、这些 kappa、四权、r、2u−3及原 K 行列式都模7非零。

从(34)直接得到三个真实反向极式，
以下向量按 z0到z5升幂排列：

$$
\widehat q_i=(2,1,1,5,1,5),\quad
\widehat q_c=(3,1,0,0,0,0),\quad
\widehat q_d=(1,0,3,2,6,4).
\tag{37}
$$

i 的查询为

$$
(\rho,c_3,c_2,c_1,X)=(4,4,6,4,6).
\tag{38}
$$

### 8.2 五条 P 的手工完整恢复

本节的六系数表和乘回均在 F7[z]/(z6) 中。
它们核的是完整五个低 P；未截断的高 P 仍保全在(10)。

为避免把恢复表当作未给来源，
这里在同一 F7 环逐项给出截断三次。

置

$$
\xi=\widehat q_i-\widehat q_b,\quad
\upsilon=\widehat q_c-\widehat q_d,\quad
J=\widehat q_i+\widehat q_c+5\widehat q_d.
$$

由实际半权中心三次(4)，字面

$$
P=3\xi^3+3J\xi^2+5\upsilon^2\xi
+6J\upsilon^2+2\upsilon^3.
\tag{39}
$$

本节 xi 是一个多项式差，不是位置 xi。

由(37)，

$$
J=(3,2,2,1,3,4),\qquad
\upsilon=(2,1,4,5,1,3).
$$

令 xi=4+y，y∈(z)/(z6)。
(39)展开成

$$
P=C+Ay+By^2+3y^3,
$$

$$
C=(0,5,1,3,5,6),\quad
A=(5,5,0,3,5,2),\quad
B=(3,6,6,3,2,5).
\tag{40}
$$

依已付常数头5顺次恢复

$$
y=(0,6,3,5,0,2).
\tag{41}
$$

完整乘回可用

$$
y^2=(0,0,1,1,6,2),\qquad
y^3=(0,0,0,6,2,2).
$$

Ay 的 z1…z5为(2,3,5,1,0)，
By² 为(0,3,2,2,2)，
3y³ 为(0,0,4,6,6)。
与 C 的相应五系数逐项相加全部为零。

因此同一五次恢复给

$$
\widehat q_b^*=(5,2,5,0,1,3).
\tag{42}
$$

用原 K'逆而不是任意选择列，

$$
K'Z_b^*=(3,1,0,5,2,5)^t,\qquad
Z_b^*=(0,2,6,0,5,2)^t.
\tag{43}
$$

(43)可直接乘(34)逐行验证。
特别 gb=0，曲线 C2=3，自项 K'(Zb*,Zb*)=1。
它不是真实 b 活动点；这正说明不能把该点当作物理解，
也不能在此评价带gb逆的QX。

本节 C01 的构造只用了(34)–(43)及原 N 的多项式运算，
没有用任何这些未成立的曲线/支撑关系。

### 8.3 两条实际低 H 行

由三个真实保留列及(43)的实际 K 边，
在 X=6 时，零对角矩阵正是

$$
G_6=
\begin{pmatrix}
0&6&2&6\\
6&0&4&5\\
2&4&0&3\\
6&5&3&0
\end{pmatrix}.
\tag{44}
$$

同时

$$
g=(0,0,6,2),\qquad
H=e_ig^t+ge_i^t,\qquad
G^\flat(X)=G_6+2(X-6)H,
$$

$$
V_1=(1,2,1,0).
\tag{45}
$$

对 G6，直接有

$$
d=(6,5,2,6),\quad F=1,\quad DU=(1,3,3,6),
$$

$$
\tau(dU^2)=6,\quad\tau(dU)=3,\quad\tau(U DU)=0.
$$

代(11)得到 N_G6(U)=0。

为核第一阶，因 tau U=1，

$$
DN_G(U)V=
\tau[(dU-FU-d+\tfrac12DU)V]
+(\tau V)[-\tau(dU)+2F].
\tag{46}
$$

G6 的该加权梯度向量为(0,5,5,1)，
故 DN_G6(U)V1=5。

同样对 H，

$$
d_H=(6,0,2,3),\quad F_H=2,\quad D_HU=(0,0,4,6),
$$

$$
N_H(U)=4,\qquad DN_H(U)V_1=2.
\tag{47}
$$

因此相对于 X，而不是 X−6 的两条实际行是

$$
\boxed{H_0=1+X,\qquad H_1=2+4X.}
\tag{48}
$$

于是

$$
\boxed{C_{01}=4H_0-H_1=2\ne0\pmod7.}
\tag{49}
$$

这一来源不需要 QX。
(49)仅说明相应纯基 ordinary cross 不是恒零，
不在该数值点反演2来宣称全原图单位理想。

### 8.4 非零的有理结论与明确支持范围

(12)中 A0、A1、B0、B1 在(35)先从真实 i 点形成，
再用(8)分离 X。
它们及 C01 的定义只含：

- 原 K逆及固定实际帧；
- u、v、r、2u−3和真实三个 kappa 的旧分母；
- 五次恢复中的 ell_b 逆；
- 原 P/N 的有限加、乘和有理常数。

没有 gb逆。
对这些固定表达式逐叶取实际分母，取其有限正乘积清除即可。
所有叶分母在(35)均为7单位。

在 Z_(7) 的原有理系数环中，
Ev 对 v 是首一二次。
先保该整商，再局部化上述实际分母，
所得环没有7扭子。
若 C01 在相应 QQ 保留位置环恒零，
其整代表也必须为零，
不可能有(49)的非零评价。

所以 C01 是一个真实、非零的保留位置必要式。
在进一步的原曲线或全 P/H/mean 商中，
它可能与其它来源相关；
本篇没有据此计算独立余维。

该见证 gb=0，所以没有评价物理旧幅度支撑开图。
正向 ordinary 来源用(27)(30)(31)仍完整成立。
反向恢复、整个物理支持和QX模继续采用4226，
不能由此点删掉任何零头层。

## 9. 后续完整输入与尚未证明的事项

本篇的五条低一次行来自同一整恢复模型，
其中 P6和H4的原公共尺度精确匹配。
整k3零面、Djet临界厚度、所有一次头零面都保留。

它们与QX的完整10列和(24)的有限原乘子，
给一个明确、较小的普通相容接口。
其余原高P/H、四mean、双方曲线及原支持仍一起保留。

本篇没有证明矩阵满秩，
没有证明全部子式共同为单位，
没有证明 C01 与旧Jpos或四曲线独立，
也没有重新运行任何被冻结的目标。

局部交叉核的准确范围：
stable仅独立手核了(44)–(49)中给定矩阵的完整 N/一阶收项，
没有因此声称审过前面的原K、五次恢复、曲线或全部普通来源。
其余本篇推导均为纸面完整恒等式。
