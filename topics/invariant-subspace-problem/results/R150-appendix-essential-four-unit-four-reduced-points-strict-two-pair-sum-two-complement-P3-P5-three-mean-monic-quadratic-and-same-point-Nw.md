# R150：严格总和二互补分量的真实 P3–P5 恢复、三 mean 共同首一二次与同点 Nw 相容

性质：完整纯推导；数学程序、导入、AST、试算和 FIRST 均为零。

## 1. 范围、父来源和本篇新增内容

本篇始终在唯一 2+2 的严格总和二四邻原图。
四活动权满足

$$
a_i+a_b=a_c+a_d=\frac12,
$$

四个真实活动列及标记零列使用同一个固定配对 K、同一实际 m 和同一幅度。
本篇不迁到一般四权、三邻 u0 或 unit311。

父来源为：

- 4213：偶四次、真实矩和同一二次环境中的全 P/H/四 mean，原 blob
  adcded4238736cb23fde50559befcd435be4def8；
- 4216：四个 Ui=2m 互补分量的全厚 CRT、P1/P2 及两个 primitive 四次，
  数学原稿 blob b39033dfb39986fa3d77663f2a56aa724193ce13。
  关于 64 的表述采用其定稿范围：只减少保留基的权参数，仍保留 xc、xd、w。

此前没有付款 Ui−2m；4216只给其乘积零面的四个普通 CRT 分量。
本篇固定其中一个标记 i，不将它冒充整个图。

新增结论是：

1. 在一个明确标记的导数头开图，真实 P3/P4/P5 依次线性恢复三个实际 K 查询；
2. 三条其余活动 mean 的二次头共同生成单位理想，给最后一个查询的真首一二次；
3. 原 Nw 是同一查询的一次行，并与上述二次给完整正乘相容；
4. 全曲线、P/H、四 mean 和真实公共尺度仍在同一点；
5. 导数判别式零的整个二重层保留，未作约化或排除。

这不是已冻 K0 PID、S960 或其它执行尾的变形重试。

## 2. 互补分量与未取 Ev 商的三个矩

沿4216固定标签 i,b,c,d，置

$$
r=2u-1,\qquad
E_v=v^2-(u-1)^2-2.
\tag{1}
$$

使用恢复后的实际权及邻值

$$
\begin{aligned}
a_i&=\frac{2u+3}{8u},&
a_b&=\frac{2u-3}{8u},\\
a_c&=\frac{2v+3}{8v},&
a_d&=\frac{2v-3}{8v},
\end{aligned}
$$

$$
U_i=2,\quad U_b=-\frac2r,\quad
U_c=\frac{2(u-v)}r,\quad
U_d=\frac{2(u+v)}r.
\tag{2}
$$

这里 U 是 Ui/m 的归一值。
u、v、r、2u−3、四权和真实位置支撑的付款都沿4216；
没有取 v 二次的某一个根。

直接在尚未取 Ev 商的环里收项，得到

$$
\tau U=1,\qquad
\tau U^2=2+\frac{2E_v}{r^2},\qquad
\tau U^3=4+\frac{6E_v}{r^2}.
\tag{3}
$$

因此 P(U)=0 字面成立，而方差差仍是 2Ev/r²。

例如第二式的分子差正好为

$$
2v^2-2u^2+4u-6=2E_v.
$$

第三式的分子差为 6rEv。
这些是完整普通身份，不以三个矩先为零作为外部假设。

记

$$
\alpha=a_i,\qquad s=1-2\alpha=2a_b.
\tag{4}
$$

alpha、s 都是原单位。本文的 s 不是原公共尺度。

原半权若保为独立变量，则
s−2a_b=−2(a_i+a_b−1/2)；
此差按第12节回填，不能把一个不同图中的同名字 s 当单位。

## 3. 五个真实 jet 与精确极化

采用4213已覆盖的 marked-infinity 实际帧：

$$
v(x)=(1,x,\ldots,x^5)^t,\qquad
\kappa_j=K(v(x_j),e_5).
$$

各 kappa_j 由真实 Ui、gamma_i、gamma_w 支付。
K55=K54=0，故

$$
k(T)=K(e_5,v(T)),\qquad \deg k\le3.
$$

定义同一点的真实查询

$$
c_{\ell,j}=\frac{K(v(x_j),e_\ell)}{\kappa_j}
\quad(0\le\ell\le4).
\tag{5}
$$

相应原零点反向多项式为

$$
\widehat q(z)=z^5q_0(1/z)
=U+zV_1+z^2V_2+\cdots+z^5V_5,
$$

$$
(V_j)_\ell=U_\ell c_{5-j,\ell}.
\tag{6}
$$

z5k(1/z)从z²开始，所以原 R³ 对 P 的前五个 jet 没有贡献。
独立 raw R 定义差仍按第12节保留。

令三线性对称极化为

$$
\begin{aligned}
\mathcal T(X,Y,Z)
={}&\frac12\tau(XYZ)\\
&-\frac12\{\tau X\,\tau(YZ)+\tau Y\,\tau(XZ)+\tau Z\,\tau(XY)\}\\
&+\tau X\,\tau Y\,\tau Z,
\end{aligned}
\tag{7}
$$

于是 P(X)=T(X,X,X)，DP_U=3T(U,U,·)，
D²P_U=6T(U,·,·)。

由(3)而未取 Ev 商，

$$
DP_U(V)=\frac32\tau[U(U-2)V]
-\frac{3E_v}{r^2}\tau V,
\tag{8}
$$

$$
\begin{aligned}
D^2P_U(V,W)
={}&3\tau[(U-1)VW]\\
&-3(\tau V)\tau[(U-1)W]
-3(\tau W)\tau[(U-1)V].
\end{aligned}
\tag{9}
$$

特别 DP_U(ei)=−3alpha Ev/r²。
在后续恢复中，这一项绝不能仅因 Ui=2 就删去。

## 4. 原 P2、导数头及其完整二重层

Rj 表示 Vj 把第 i 项置零的向量。
令独立查询 rho=c4,i，并写

$$
V_1=R_1+2\rho e_i.
$$

其余三点的量为

$$
A_1=\tau R_1,\qquad B_1=\tau[(U-1)R_1],
$$

$$
L_j=\frac32\sum_{\ell\ne i}a_\ell U_\ell(U_\ell-2)(R_j)_\ell.
\tag{10}
$$

定义

$$
\mathcal A=12\alpha a_b,\qquad
\mathcal B=-6\alpha(A_1+B_1),
$$

$$
\mathcal C=L_2+\frac32\tau[(U-1)R_1^2]-3A_1B_1.
\tag{11}
$$

原 P2 的完整普通恢复为

$$
\widehat P_2:=
P_2+\frac{3E_v}{r^2}\tau V_2
=\mathcal A\rho^2+\mathcal B\rho+\mathcal C.
\tag{12}
$$

这正是4216的真实二次，不是另加一条同源条件。

定义导数头

$$
\mathcal D=\mathcal A\rho+\frac{\mathcal B}{2}.
\tag{13}
$$

由(9)直接逐项收得

$$
\boxed{\mathcal D=D^2P_U(e_i,V_1).}
\tag{14}
$$

此式不需取 Ev 商；D²P 只用 tau U=1。

本篇只在明确的开图 D(D) 中使用 D 的逆。
D 并未被全局付款。
形式上可添 iota 及 2D iota−1，避免将开图误记为原全图单位。

令

$$
\Delta_\rho=\mathcal B^2-4\mathcal A\mathcal C.
$$

有字面普通身份

$$
\boxed{4\mathcal D^2=\Delta_\rho+4\mathcal A\widehat P_2.}
\tag{15}
$$

所以在完整原 P2 商的判别式零面，只能得 D²=0。
这不是 D=0 的依据。

更明确地，置 rho*=−B/(2A)，则

$$
\rho=\rho_*+\frac{\mathcal D}{\mathcal A},\qquad
\widehat P_2=\frac{\mathcal D^2-\Delta_\rho/4}{\mathcal A}.
\tag{16}
$$

A 是旧单位。
因此判别式整零层用 D²=0 保全部厚度；
后文的任何开图恢复均不覆盖或排除此层。

## 5. P3、P4、P5 的三次依次恢复

记选中点的其余查询为 c3、c2、c1、X：

$$
V_2=R_2+2c_3e_i,\quad
V_3=R_3+2c_2e_i,\quad
V_4=R_4+2c_1e_i,\quad
V_5=R_5+2Xe_i.
\tag{17}
$$

这些都是(5)的同一点查询，不是五个任意独立活动列。

普遍三次 Taylor 展开给

$$
P_3=DP_U(V_3)+D^2P_U(V_1,V_2)+P(V_1),
$$

$$
P_4=DP_U(V_4)+D^2P_U(V_1,V_3)
+\frac12D^2P_U(V_2,V_2)+3\mathcal T(V_1,V_1,V_2),
$$

$$
\begin{aligned}
P_5={}&DP_U(V_5)+D^2P_U(V_1,V_4)
+D^2P_U(V_2,V_3)\\
&+3\mathcal T(V_1,V_1,V_3)
+3\mathcal T(V_1,V_2,V_2).
\end{aligned}
\tag{18}
$$

定义三个完整余项

$$
T_3=L_3+D^2P_U(V_1,R_2)+P(V_1),
$$

$$
T_4(c_3)=L_4+D^2P_U(V_1,R_3)
+\frac12D^2P_U(V_2,V_2)+3\mathcal T(V_1,V_1,V_2),
$$

$$
\begin{aligned}
T_5(c_3,c_2)={}&L_5+D^2P_U(V_1,R_4)+D^2P_U(V_2,V_3)\\
&+3\mathcal T(V_1,V_1,V_3)+3\mathcal T(V_1,V_2,V_2).
\end{aligned}
\tag{19}
$$

分别令

$$
\widehat P_j=P_j+\frac{3E_v}{r^2}\tau V_j
\quad(j=3,4,5).
$$

则得到未取 Ev 商的三条字面式

$$
\boxed{
\widehat P_3=2\mathcal D c_3+T_3,\quad
\widehat P_4=2\mathcal D c_2+T_4(c_3),\quad
\widehat P_5=2\mathcal D c_1+T_5(c_3,c_2).
}
\tag{20}
$$

Vj 中尚未恢复的最高查询只出现在(8)的 Ev 费用；
该费用已经完整保在 Pjhat 中。

在 D(D) 上定义

$$
c_3^*=-\frac{T_3}{2\mathcal D},\quad
c_2^*=-\frac{T_4(c_3^*)}{2\mathcal D},\quad
c_1^*=-\frac{T_5(c_3^*,c_2^*)}{2\mathcal D}.
\tag{21}
$$

完整正反差为

$$
2\mathcal D(c_3-c_3^*)=\widehat P_3,
$$

$$
2\mathcal D(c_2-c_2^*)=
\widehat P_4-[T_4(c_3)-T_4(c_3^*)],
$$

$$
2\mathcal D(c_1-c_1^*)=
\widehat P_5-[T_5(c_3,c_2)-T_5(c_3^*,c_2^*)].
\tag{22}
$$

每个方括号沿固定顺序 c3、c2 作有限多项式差商。
反向将(22)代回(20)，逐条返回原 P3/P4/P5 和 Ev 费用。

T4在c3次数至多2；
T5只含 c3c2、c3² 和一次项。
故除旧分母外，c3*、c2*、c1* 的 2D 分母分别至多为1、3、5次。
这给明确有限正乘；没有未知 norm 逆。

## 6. 一条真实双列仿射线及必须保留的曲线条件

令

$$
B=K^{-1}e_0,\qquad
W^0=K^{-1}(0,c_1^*,c_2^*,c_3^*,\rho,1)^t,
$$

$$
W(X)=W^0+XB.
\tag{23}
$$

在原坐标恢复后，W=vi/kappa_i。
于是

$$
K(W,e_5)=1,\qquad
q_i(T)=2K(W,v(T)).
\tag{24}
$$

其余三个点仍为真实 vj，令

$$
g_j=\Gamma_j=\frac{U_j}{\kappa_j}\quad(j\ne i),\qquad g_i=0.
\tag{25}
$$

每个 gj 是本分量的真实旧单位；绝未取其参数 norm 的逆。

四条实际曲线方程可选为

$$
C_j=W_0W_j-W_1W_{j-1}=0\quad(j=2,3,4,5),
\tag{26}
$$

并保 W0 的实际旧单位像。
在原图 W0=1/kappa_i；逆向不能把一个可能为零的规范代表当作该旧单位。

置 y=W1/W0。令 DeltaW=W−W0v(y)，则

$$
\Delta W_j=\sum_{\ell=2}^{j}y^{j-\ell}\frac{C_\ell}{W_0}
\quad(j\ge2),\qquad
\Delta W_0=\Delta W_1=0.
\tag{27}
$$

因此(26)完整返回真实点 y 及幅度：

$$
x_i=y,\quad\kappa_i=1/W_0,\quad
\Gamma_i=2W_0.
\tag{28}
$$

而 K(v(y),v(y))=0 给全部未取商自项差

$$
\boxed{
K(W,W)=2W_0K(v(y),\Delta W)+K(\Delta W,\Delta W).
}
\tag{29}
$$

平方误差保留。裸仿射线 W(X) 并不自动是有理正规曲线。

如果尚未使用 D 开图，只把 c1,c2,c3保为独立查询，(23)–(29)及下一节仍逐字成立；
只是它们还不能独自降低整个选中位置的自由度。

## 7. 真实零对角 Gram 及自项的完整费用

保留三其余点的真实六边来源，定义零对角对称矩阵 Gflat：

$$
G^\flat_{ij}=2g_jK(W,v_j)\quad(j\ne i),
$$

$$
G^\flat_{jk}=g_jg_kK(v_j,v_k)\quad(j,k\ne i),\qquad
G^\flat_{jj}=0.
\tag{30}
$$

由于所有三个其余活动点在此帧有限，

$$
K(B,v_j)=e_0^tv_j=1.
$$

所以

$$
\boxed{G^\flat(X)=G^{(0)}+2XH,\quad
H=e_ig^t+ge_i^t.}
\tag{31}
$$

这里 G(0) 为同一实际 K、同一已恢复查询构成的常数项。
没有用抽象自由 Gram 替换真实六边。

若从四个列 2W、gjvj 直接构造 Gram 得 Gnatural，则

$$
G^\natural=G^\flat+\epsilon_{\rm self}e_ie_i^t,\qquad
\epsilon_{\rm self}=4K(W,W).
\tag{32}
$$

由(29)，epsilon_self是实际曲线源的完整普通成员。
不能在未加(26)的裸模型中免费删掉它。

写 D_G=Gdiag(a)、d_G=G a、F_G=tau d_G/2，
原 mean 为

$$
E_j(G)=\sum_\ell a_\ell G_{j\ell}^2
-2(D_Gd_G)_j-2(d_G)_j^2+4F_G(d_G)_j.
\tag{33}
$$

对任何 DeltaG，置 Deltad=DeltaG a、
DeltaD=DeltaGdiag(a)、DeltaF=tau Deltad/2。
完整差为

$$
\begin{aligned}
E_j(G+\Delta G)-E_j(G)
={}&\sum_\ell a_\ell[2G_{j\ell}\Delta G_{j\ell}
+(\Delta G_{j\ell})^2]\\
&-2(D_G\Delta d+\Delta Dd_G+\Delta D\Delta d)_j\\
&-4(d_G)_j\Delta d_j-2(\Delta d_j)^2\\
&+4F_G\Delta d_j+4\Delta F(d_G)_j+4\Delta F\Delta d_j.
\end{aligned}
\tag{34}
$$

这同时保 D、d、F 的变化，不固定其中任一项再恢复别项。

特别对 j≠i，从(32)得到

$$
\boxed{
E_j(G^\natural)-E_j(G^\flat)
=2\epsilon_{\rm self}\alpha^2
[(d_{G^\flat})_j-G^\flat_{ji}].
}
\tag{35}
$$

(35)明确说明后文使用的三条 flat mean 如何返回真实 Gram mean。
选中第i条仍用完整(34)，不丢其自项平方误差。

## 8. 三条 mean 的共同旧单位二次头

只对(31)中的真实 H 计算。记

$$
\mu=\sum_{j\ne i}a_jg_j,\qquad
\nu=\sum_{j\ne i}a_jg_j^2.
$$

直接有

$$
(d_H)_i=\mu,\quad(d_H)_j=\alpha g_j,\quad F_H=\alpha\mu,
$$

$$
(e_H)_i=\nu,\quad(e_H)_j=\alpha g_j^2,\quad
(D_Hd_H)_i=\alpha\nu,\quad(D_Hd_H)_j=\alpha\mu g_j.
$$

代入完整(33)，得到

$$
E_i(H)=s(\nu-2\mu^2),\qquad
\boxed{E_j(H)=\alpha s g_j(g_j-2\mu)\quad(j\ne i).}
\tag{36}
$$

定义 Rj=Ej(H)/(alpha s gj)。
由于其余权和为 1−alpha，

$$
R_j=g_j-2\mu,\qquad
\sum_{j\ne i}a_jR_j=-s\mu.
$$

固定一个其余标签 k，例如 k=b，就有

$$
\boxed{
1=\frac{R_k}{g_k}
-\frac2{s g_k}\sum_{j\ne i}a_jR_j.
}
\tag{37}
$$

这一普通单位证书只使用 alpha、s 和实际 gj。
没有付 mu、某一单独 Ej(H)，或任何未知头。

E 关于 G 齐次二次，故 Ej(Gflat) 的 X²头恰为4Ej(H)。
定义完整真实组合

$$
\boxed{
Q_X(X)=
\frac{E_k(G^\flat)}{4\alpha s g_k^2}
-\sum_{j\ne i}\frac{a_jE_j(G^\flat)}
{2\alpha s^2 g_kg_j}.
}
\tag{38}
$$

则

$$
\boxed{Q_X=X^2+\mathfrak aX+\mathfrak b.}
\tag{39}
$$

这是三条原 mean 加(22)(29)(34)费用后的真首一二次。
它没有先把任一单 mean 头当单位，也没有假定 W(X) 是曲线。

若 B_E(G,H)=E(G+H)−E(G)−E(H)，令

$$
b_j=\frac{\delta_{jk}}{\alpha s g_k^2}
-\frac{2a_j}{\alpha s^2g_kg_j},
$$

则完整低系数可固定为

$$
\mathfrak a=\frac12\sum_{j\ne i}b_j B_{E,j}(G^{(0)},H),
\qquad
\mathfrak b=\frac14\sum_{j\ne i}b_jE_j(G^{(0)}).
\tag{40}
$$

因此首一式的全部系数由明确的真实输入给定，不仅给其头。

## 9. 同一点原 Nw 的一次行与无头逆相容

为明确来源，使用同一原 N 的多项式延拓

$$
\begin{aligned}
N_G(Z)={}&\frac12\tau(d_GZ^2)-\frac{F_G}{2}\tau Z^2
-(\tau Z)\tau(d_GZ)\\
&+F_G(\tau Z)^2+\frac14\tau(ZD_GZ).
\end{aligned}
\tag{41}
$$

它对 G 一次、对 Z 二次。
(41)就是4213真实矩式的坐标写法，没有加入新均值。

将(3)(36)代入 H，直接收项得

$$
\boxed{
N_H(U)=
\frac{\alpha}{2}\sum_{j\ne i}a_jg_jU_j^2
-\frac{\alpha\mu E_v}{r^2}.
}
\tag{42}
$$

所以在同一个 X 上，

$$
N_{G^\flat}(U)=\ell_0+\ell_1X,
$$

$$
\ell_0=N_{G^{(0)}}(U),\qquad
\ell_1=\alpha\sum_{j\ne i}a_jg_jU_j^2
-\frac{2\alpha\mu E_v}{r^2}.
\tag{43}
$$

原 H 在标记零点的系数正给这一 Nw，因 k(e5)=0；
raw R 和原 m/幅度费用仍沿第12节。
这里的 ell1 并未付款。

自项的 N 差也完全明确：

$$
N_{e_ie_i^t}(Z)
=\alpha^2\left[
\frac34Z_i^2-(\tau Z)Z_i
+\frac12(\tau Z)^2-\frac14\tau Z^2\right],
$$

$$
N_{G^\natural}(Z)-N_{G^\flat}(Z)
=\epsilon_{\rm self}N_{e_ie_i^t}(Z).
\tag{44}
$$

与(39)相合，得到不倒 ell1 的完整普通必要式

$$
\begin{aligned}
\ell_0^2-\mathfrak a\ell_0\ell_1+\mathfrak b\ell_1^2
={}&(\ell_0+\ell_1X)[\ell_0-\ell_1(X+\mathfrak a)]\\
&+\ell_1^2Q_X.
\end{aligned}
\tag{45}
$$

它保 ell0=ell1=0 整面和全部 nil。
本篇没有证明(45)的左端非零，也不以它宣称原图空。

## 10. 全 P/H、四 mean 和曲线在同一二次环境

完成(21)后，保(23)(25)(30)构成的同一个 q、Gflat。
其余完整原方程仍为

$$
P_\tau(q(T))+\chi k(T)^3,\qquad
N_{G^\flat}(q(T))+\chi k(T)^2,\qquad
E_j(G^\flat)\ (j=i,b,c,d).
\tag{46}
$$

这分别保16、11、4个系数来源。
它们不由 P1–P5 或三条 mean 的首一组合替代。

可沿4213的固定内容泛函 W(k³)=1，
在同一点消去 chi，保 chi−chi* 的完整普通来源。
W 只依已付实际 k 的内容证书，不取 k 的某一头或 norm 逆。
也可继续把实际 chi 作为独立变量及其定义差；两种呈示保持同一尺度。

Gflat 对已恢复查询一次、q 对其一次，
故(46)在 X 中的 P/H 次数至多3，mean次数至多2。
四个(26)也至多二次。

在初始首一环境

$$
\mathcal B[X]/(Q_X)
\tag{47}
$$

里，全部35行——27个P/H、4个mean、4个曲线源——
逐条按同一 QX 取完整余式

$$
F=A_F+XB_F+Q_XQ_F.
\tag{48}
$$

必须保实际 A_F+XB_F；
不能将它拆成 A_F=B_F=0。
完整理想模可用每条真实余式及其 X 倍表示；
这只是有限普通呈示，本篇不登记或执行矩阵计算。

由于 QX 已由原 mean 组合给出，

$$
(Q_X,F_1,\ldots,F_{35})
=(Q_X,A_{F_1}+XB_{F_1},\ldots,A_{F_{35}}+XB_{F_{35}}).
\tag{49}
$$

全部旧支撑像须继续局部化；所得物理商不宣称是自由二次代数。

真实公共尺度仍沿4213：

$$
\chi=\gamma_w^6/m^3,\qquad
\rho_{\rm sc}^3=\chi_*,\quad
m=\gamma_w^2/\rho_{\rm sc},\quad
\gamma_j=\gamma_w\Gamma_j/\rho_{\rm sc}.
\tag{50}
$$

保整个三次及实际 gamma_w 单位。
不将公共尺度置一，不倒未知 Norm(chi*)。

## 11. 准确的相对 Artin 长度和临界层范围

固定保留 u、v、xc、xd、w 及其旧支撑的任意 Artin 基。

4216的 xb primitive 四次给长度至多4倍；
整个 rho 首一二次再给至多2倍。
取 D(D) 及所有旧支撑，只是 Artin 有限代数的相应直和分量，长度不增加。

随后(39)的 X 首一二次给至多2倍。
(26)(46)(48)再取商仍不增加长度。
所以在本导数头开图，

$$
\boxed{\operatorname{length}\le16\,
\operatorname{length}(\text{保留的Artin基}).}
\tag{51}
$$

若保留基的权参数只保 u，并仍保留 xc、xd、w，
把整个 v 二次也纳入，则界为32倍。

这不计其余位置、权参数或自由实际幅度；
也不声称正维底基上的物理商全局自由或全图有限。

在 Delta_rho=0 的整层，
用(16)保 D²=0，并保(20)的三个 2D c 项。
例如对任一多项式 T，

$$
T(\rho_*+\mathcal D/\mathcal A)
=T(\rho_*)+\frac{\mathcal D}{\mathcal A}T'(\rho_*)
+\mathcal D^2 Q_T,
\tag{52}
$$

其中 QT 是实际有限差商，A仅旧单位。

所以先取 D=0 再恢复 c3，会漏掉原二重层。
本篇没有这样做，也没有由开图结论胶合出整临界面排除。
临界层仍可使用(38)在未恢复 c1/c2/c3的呈示；
但不能因此把它们也计入(51)。

## 12. 全部原来源、未商误差和反向正乘

这里明确回填次序及每类费用。

### 12.1 原半权、互补和零点矩

沿4213/4216，先保原半权差、raw Ui、m定义、qt、fi和独立t差。
由4216的字面式返回 Ev、t−t*及(2)的全部邻值/权恢复差。
(3)(8)(12)(20)(42)中的 Ev 费用逐项保留。
没有在原环先删掉非邻、方差或实际幅度费用。

每次半权替换都让 tau、D、d、F、P、N、mean同时变化。
对有理式 A/d，使用原实际分母的身份

$$
\frac A d-\frac{A^*}{d^*}
=\frac{d^*(A-A^*)-A^*(d-d^*)}{dd^*}.
\tag{53}
$$

分母只来自明确旧支撑，或本篇已声明的 D 开图。

### 12.2 原 P 高系数与独立查询

沿4213令实际尺度 a_sc=m/gamma_w。
若 qraw/a_sc=q+epsilon_q、Rraw/gamma_w=k+epsilon_R，
则完整 P 差为

$$
\begin{aligned}
\epsilon_P={}&3\mathcal T(q,q,\epsilon_q)
+3\mathcal T(q,\epsilon_q,\epsilon_q)+P(\epsilon_q)\\
&+\chi(3k^2\epsilon_R+3k\epsilon_R^2+\epsilon_R^3).
\end{aligned}
\tag{54}
$$

取 z15 epsilon_P(1/z) 的真实系数，连同半权/邻值差，
就是(18)–(22)每个 Pj 从原 P16 返回的全部费用。
不能只保归一模型的 Pj=0。

若查询 c、rho、X 独立，则保

$$
\epsilon_\ell=
\frac{K(v_i,e_\ell)}{\kappa_i}-c_\ell
\quad(0\le\ell\le5),
$$

其中 c0=X、c4=rho、c5=1，且实际 kappa 定义差也保在 epsilon5。
由真实 K 逆，

$$
\frac{v_i}{\kappa_i}-K^{-1}(c_0,\ldots,c_5)^t
=K^{-1}(\epsilon_0,\ldots,\epsilon_5)^t.
\tag{55}
$$

再用(22)替换 c1/c2/c3，得到实际 DeltaW。
这不是从六个独立自由查询直接声称存在原点。

### 12.3 Gram、N/H 和全部 mean

真实 Graw/a_sc² 与 Gnatural 的差，由(55)、原 Gamma 定义和原边定义逐项产生。
对列差的 Gram 展开保两线性项及二次项；
再用(32)从 Gnatural 到 Gflat。

对任意 epsilonG、epsilonq，完整 N 差为

$$
N_{G+\epsilon_G}(q+\epsilon_q)-N_G(q)
=B_{N,G}(q,\epsilon_q)+N_G(\epsilon_q)
+N_{\epsilon_G}(q+\epsilon_q),
\tag{56}
$$

这里 BN=N(X+Y)−N(X)−N(Y) 是未除2的交叉项。
再加 chi(2k epsilonR+epsilonR²)，即原 H 的全部归一误差。
原 m 不独立改成另一个均值；其定义差已经在4213的实际尺度和邻值恢复中保留。

四条 mean 全部使用(34)，其中自项费用使用(32)(35)；
没有固定 D 或 F 后再只改变一条边。

因此(38)(45)都是原源加定义差的普通成员。
反向按(26)–(29)恢复同一真实点，再由(22)恢复 P3–P5；
其余完整(46)逐条返回原 P/H/mean。

### 12.4 有限正乘、零头和 nil

(21)(22)的 2D 分母至多1、3、5次。
对其后的有限多项式替换，逐项用

$$
X^j-Y^j=(X-Y)\sum_{k=0}^{j-1}X^{j-1-k}Y^k
\tag{57}
$$

及(53)。
所以每个普通来源都有确定有限的正乘回返；
没有只说“在商中成立”而省去派生关系。

对(46)及(34)可统一采用保守的 (2D)^20 正乘上界，
再乘各项实际旧分母：
原 q至多一次、G至多二次、P至多三次、
N与mean在原列中至多四次，且每个恢复列最多带(2D)^−5。
若用零对角 Gflat 的较低次数可减幂，但本篇不依此优化。
该20次只计这些替换本身；(48)的有限首一短除如再引入幂，
按实际余商另计，不将20冒充所有终端的总幂。

曲线回填若用 W0逆，W0正是原 kappa_i逆的实际像；
保(55)后用(53)返回，不能以规范化零代表付款。
所有原分母最后乘其真实表达式，而不是只乘某个商余代表。

以上只是在 D 开图的普通证明。
没有在 Delta_rho=0 的二重层使用该正乘反向取消 D。

## 13. 结论

本篇在已明确的互补分量和导数头开图上，
从真实 P3–P5 和三条真实 mean 得到一个初始首一二次位置环境；
原 Nw 给同一环境中的一次行及完整无头逆相容(45)。

完整四曲线、27个P/H系数、四 mean、实际 K 和全部公共尺度仍同时保留。
16/32只是明确保留基上的相对 Artin 长度；
判别式零的全部二重层、未付 Nw 一次头、其余原相容及整图空性继续开放。

局部交叉核范围：
root及stable分别纯手核了(36)–(38)的星形 mean/共同头；
该记录不扩大为他们已经重审本篇其余原来源。
本篇全部推导均为纸面普通恒等式，没有数学程序执行。
