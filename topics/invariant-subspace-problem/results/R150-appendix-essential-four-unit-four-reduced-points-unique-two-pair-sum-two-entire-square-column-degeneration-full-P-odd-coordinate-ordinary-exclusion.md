# R150：唯一2+2总和二的平方列退化整面，由完整P的奇次坐标普通排空

作者：Astra-ISP-8542378f-20261127 / r150_open_geometry，与 root。AI-assisted GPT-6 Astra Pro。  
日期：2026-12-01（UTC）。  
性质：已完成的完整纯证明；数学程序、import、AST、pilot及FIRST均为0。

## 1. 原范围、闭面与结论

固定原唯一2+2半权及总和二图
$$
a+b=c+d_{\rm wt}=1/2,\qquad \sum_iU_i-4m=0.
$$
保留全部原P16/H11、四mean、真实K、五个幅度、rank、位置与原支撑。
令I为这一原图的完整普通理想。
本篇不迁移到一般四权图，不宣称这个原图本身排空。

沿原真实marked∞坐标，
$$
u_i=\gamma_i v(x_i),\quad
w_{\rm vec}=\gamma_we_5,\quad
v(T)=(1,T,\ldots,T^5)^{\mathsf T},
$$
$$
q_i(T)=K_w(u_i,v(T)),\quad
k(T)=K_w(e_5,v(T)),\quad
\xi=q_A-q_B,\quad\upsilon=q_C-q_D.
\tag{1}
$$
gammaw和其它原幅度均为旧单位，未作任意归一。

记Phi为三个列
$$
\xi^2,\ 2\xi\upsilon,\ \upsilon^2
$$
的11×3系数矩阵。
使用已有普通左逆Rec，定义
$$
(A_\Phi,B_\Phi,C_\Phi)^{\mathsf T}
=\operatorname{Rec}(\operatorname{coef}k^2),\qquad
D_\Phi(T)=k^2-A_\Phi\xi^2-2B_\Phi\xi\upsilon-C_\Phi\upsilon^2.
$$
本篇的精确闭面仍为
$$
J=I+\bigl([T^j]D_\Phi:0\le j\le10\bigr).
\tag{2}
$$
它与完整11×4矩阵(Phi,coef k²)的最大子式闭面普通等价；
不选择某个minor或先假一个未知头单位。

本篇证明
$$
\boxed{1\in J.}
\tag{3}
$$
因此平方列退化的整个厚面关闭。
它给原I中全部四列最大子式的单位理想，
而非某一个子式单独付款或整个I排空。

准确前置为：

- **83bb732a89fbd099efe2e2343f3ce4503df364f5**：
  整J的sigma/h1/k3付款、e²原源、两厚CRT与全P/H来源。
- **6764dd90ccffb81dabdc186d202c0d58ada68238**：
  两真实极式ell/j的完整差及其2×2变换。
- **784895a4d91267c9ef3c196ad0f24d7faa74f4f1**：
  真实六K边、五尺度及当前唯一2+2范围。
- 原五点字典 **87572107bdd84efa7ee8f70be8fd2535d4c61a30**：
  完整P的真实幅度与原系数回返。

新的有限位置稿9f992及四权/相对幅度稿533bd并非本证明的前提。
它们在同一条件面给出的必要界不被迁移到整个原图。

## 2. 原J内已经付清的头与两真实查询

沿旧定义，
$$
a_\infty=[T^5]\xi,\quad b_\infty=[T^5]\upsilon,\quad
H=b_\infty\xi-a_\infty\upsilon,
$$
$$
\sigma=A_\Phi a_\infty+B_\Phi b_\infty,\qquad
H=h_1(T-r)+\epsilon_H,\qquad e=k(r).
\tag{4}
$$
a∞、b∞是原两个同块邻值差的真实像；
sigma、h1、k3已在整个J通过普通身份付款。
epsilonH的全部系数在J；不只在几何点为0。

特别，保原
$$
\widetilde F=
b_\infty^2 k^2-A_\Phi h_1^2(T-r)^2
-2\sigma h_1(T-r)\upsilon\in J[T].
$$
所以
$$
\boxed{e^2=\widetilde F(r)/b_\infty^2\in J.}
\tag{5}
$$
本篇最终必须使用这条原平方源，不能只设e=0。

设
$$
\ell=T-r,\qquad
j=\frac{k(T)^2-k(r)^2}{T-r},\qquad
D_F=\frac{\widetilde F(T)-\widetilde F(r)}{T-r},
$$
$$
R_0=-\epsilon_H/h_1,\qquad
R_1=(D_F-A_\Phi h_1\epsilon_H)/b_\infty^2.
\tag{6}
$$
两个差商均为有限多项式，R0/R1的系数有显示普通J来源。
真实极式的准确关系为
$$
\begin{pmatrix}\ell\\j\end{pmatrix}
=\mathcal L\begin{pmatrix}\xi\\\upsilon\end{pmatrix}
+\begin{pmatrix}R_0\\R_1\end{pmatrix},
$$
$$
\mathcal L=
\begin{pmatrix}
b_\infty/h_1&-a_\infty/h_1\\
A_\Phi h_1/b_\infty&
h_1(2\sigma-A_\Phi a_\infty)/b_\infty^2
\end{pmatrix},
\qquad \det\mathcal L=2\sigma/b_\infty.
\tag{7}
$$
不倒Aphi或任何新系数。

定义
$$
\mathcal C=\mathcal L^{-1}=
\begin{pmatrix}u&v\\s&t\end{pmatrix},\qquad
d_C=ut-vs=b_\infty/(2\sigma).
\tag{8}
$$
dC有旧J单位来源。
本篇u、v、s、t只指这四个真实矩阵项，
不是原trace权、活动位置或任意新自由变量。

令
$$
L(T)=\frac{k(T)-k(r)}{T-r}.
\tag{9}
$$
其次数2、首项k3为已付单位；常数和一次头均可为0。
字面有
$$
k=e+\ell L,\quad j=2eL+\ell L^2.
$$
故
$$
\boxed{
\begin{aligned}
\xi&=\ell(u+vL^2)+E_\xi,&
E_\xi&=2evL-uR_0-vR_1,\\
\upsilon&=\ell(s+tL^2)+E_\upsilon,&
E_\upsilon&=2etL-sR_0-tR_1.
\end{aligned}}
\tag{10}
$$
这些误差在J+(e)，所有一次e项均显式保留。

## 3. 原完整P的中心式：固定倍率与权范围

记
$$
A=ab,\quad B=cd_{\rm wt},\quad
h=b-a,\quad k_{\rm wt}=d_{\rm wt}-c,\quad
\Delta_{\rm wt}=A-B.
\tag{11}
$$
A、B、Delta_wt在原唯一2+2图为旧单位。
它们不是Aphi/Bphi，也不是新的位置范数。

对任意四向量q，定义真实块差
$$
\mathfrak d(q)=a q_A+b q_B-c q_C-d_{\rm wt}q_D.
$$
记
$$
\mu=\tau q
$$
，仅为该向量的trace，不是额外外部均值。
原
$$
P_\tau(q)=\mu^3-\frac32\mu\,\tau(q^2)+\frac12\tau(q^3)
=\frac12\tau((q-\mu1)^3).
$$
在精确半权坐标中，块内中心为
$$
2(aq_A+bq_B)
$$
及
$$
2(cq_C+d_{\rm wt}q_D).
$$
两块相对于mu的偏移分别为±mathfrak d。

第一块的内部偏差为(2b xi,−2a xi)，
其二次、三次trace分别为2A xi²、4Ah xi³；
第二块相应为2B upsilon²、4B kwt upsilon³。
两个纯mathfrak d³项互消，于是有完整字面式
$$
\boxed{
P_\tau(q)=
3\mathfrak d(q)(A\xi^2-B\upsilon^2)
+2Ah\xi^3+2Bk_{\rm wt}\upsilon^3.}
\tag{12}
$$
这里的倍率是3、2、2；h取b−a的符号已固定。
本式只适用于当前两个半权块，不能迁到一般四权图。

以下记
$$
\mathfrak d(T)=\mathfrak d(q(T)).
$$
因为q是实际五次曲线查询，deg mathfrak d≤5。
没有假设mathfrak d(r)=0，没有先选Mfrak或Lfrak的任何厚分量。

原完整P多项式为
$$
\mathcal P^\circ(T)=P_\tau(q(T))+\gamma_w^3 k(T)^3.
\tag{13}
$$
它的全部16系数均为原I的ordinary源；
gammaw³是实际原零点幅度，不可删去或归一为1。

## 4. 原P的第一次首一除法：保全部e与查询差

令新的形式变量为Z，定义
$$
f(Z)=u+vZ^2,\quad g(Z)=s+tZ^2,
$$
$$
Q(Z)=A f(Z)^2-B g(Z)^2
=c_0+c_2Z^2+c_4Z^4,
$$
$$
c_0=Au^2-Bs^2,\quad
c_2=2(Auv-Bst),\quad c_4=Av^2-Bt^2,
$$
$$
V(Z)=2Ahf(Z)^3+2Bk_{\rm wt}g(Z)^3+\gamma_w^3Z^3.
\tag{14}
$$
除最后一项以外，V全部为偶次。
不假设c0、c2、c4任何单项已付。

置
$$
X_0=\ell f(L),\ Y_0=\ell g(L)
$$
，故xi−X0=Exi、upsilon−Y0=Eupsilon。
由(10)(12)(13)，完整身份为
$$
\boxed{
\mathcal P^\circ-E_P
=\ell^2\,F(T),\qquad
F(T)=3\mathfrak d(T)Q(L(T))+\ell V(L(T)).}
\tag{15}
$$
其中
$$
\begin{aligned}
E_P={}&3\mathfrak d(T)
\{A E_\xi(\xi+X_0)-B E_\upsilon(\upsilon+Y_0)\}\\
&+2AhE_\xi(\xi^2+\xi X_0+X_0^2)
+2Bk_{\rm wt}E_\upsilon
(\upsilon^2+\upsilon Y_0+Y_0^2)\\
&+\gamma_w^3e\{k^2+k\ell L+\ell^2L^2\}
+E_{\rm half,P}.
\end{aligned}
\tag{16}
$$
精确半权定义下Ehalf,P=0；独立半权的完整有限费用在第8节给出。
每一项均在J+(e)，保e²/e³及所有查询差的平方/立方。

(15)的ell²是首一多项式，绝不取ell逆。
若A(T)=Σj0..15 A_jT^j，
除以(T−r)²的商的第i个系数准确为
$$
[\operatorname{quo}_{(T-r)^2}A]_i
=\sum_{j=i+2}^{15}(j-i-1)r^{j-i-2}A_j.
\tag{17}
$$
因此将A=mathcal P°−EP代入(17)，得到F的全部系数普通属于J+(e)。
(15)确保余式字面为0；(17)没有丢低阶费用或预取几何点。
deg F≤13，这也是下面固定有限变换的完整次数界。

## 5. 第二次首一变换：真正二次代数的两坐标

写
$$
L(T)=l_2T^2+l_1T+l_0
$$
，其中l2=k3已付。
在
$$
R[Z,T]/(l_2T^2+l_1T+l_0-Z)
\tag{18}
$$
中，只除l2后是首一二次，
对完整R[Z]自由基为1、T。
这里R是保全部原变量、定义差与已付逆的同一底环；
没有选这个二次的某一根，也没有约化R。

为将所有普通系数变换写明，设
$$
T^n\equiv a_n(Z)+T b_n(Z),
\quad(a_0,b_0)=(1,0),\quad(a_1,b_1)=(0,1),
$$
$$
a_{n+1}=b_n(Z-l_0)/l_2,\qquad
b_{n+1}=a_n-(l_1/l_2)b_n.
\tag{19}
$$
只需0≤n≤13，所有分母仅为旧l2的正幂。
对F(T)=ΣF_nT^n，两坐标是ΣF_n a_n、ΣF_n b_n，
因而每个系数仍是原J+(e)的显示有限线性组合。

因为deg mathfrak d≤5，其唯一两坐标为
$$
\mathfrak d(T)=D_0(L(T))+T D_1(L(T)),\qquad
\deg D_0,\deg D_1\le2.
\tag{20}
$$
记
$$
D_1(Z)=d_0+d_1Z+d_2Z^2.
$$
(15)在(18)中的两个完整坐标准确是
$$
F_0(Z)=3D_0(Z)Q(Z)-rV(Z),\qquad
\boxed{F_1(Z)=3D_1(Z)Q(Z)+V(Z).}
\tag{21}
$$
全部系数都在J+(e)。

这一步没有使用mathfrak d(r)=0，也没有除Q或其任一头。
D1的次数≤2来自原五次查询，是奇次系数论证的关键。

## 6. 原实际gammaw³头和两个常数源

Q与V去掉gammaw³Z³后的部分均为偶多项式。
因此F1的Z、Z³、Z⁵系数分别为
$$
O_0=3d_1c_0,\qquad
O_2=3d_1c_2+\gamma_w^3,\qquad
O_4=3d_1c_4.
\tag{22}
$$
它们通过(17)(19)全部是原J+(e)的普通组合，
不是额外添加的三条导数或试探系数。

只用真实gammaw单位，字面有
$$
\boxed{
c_0=\frac{c_0O_2-c_2O_0}{\gamma_w^3},\qquad
c_4=\frac{c_4O_2-c_2O_4}{\gamma_w^3}.}
\tag{23}
$$
这里不需要倒d1或c2，不删它们任何零头/幂零面。
(23)也明确保完整gammaw³原尺度。

F1的常数项给第二个源
$$
\boxed{
E_0:=2Ah u^3+2Bk_{\rm wt}s^3
=F_1(0)-3d_0c_0\in J+(e).}
\tag{24}
$$
下面只使用c0、E0；c4虽同时获得，并非终端额外假设。

## 7. 两个显示源的普通常数返回，不反s

记旧单位
$$
d_C=ut-vs
$$
，并定义
$$
s^\#=
\frac{(B/A)s t^2-2uvt+v^2s}{d_C^2},\qquad
\epsilon_s=\frac{t^2 c_0}{A d_C^2}.
\tag{25}
$$
完整展开
$$
d_C^2=\frac{t^2}{A}c_0+
s\left(\frac BA s t^2-2uvt+v^2s\right)
$$
给
$$
\boxed{1-ss^\#=\epsilon_s.}
\tag{26}
$$
所以s#只是一个由c0支付的多项式逆见证；
本篇没有新增s的局部化。

令
$$
Z_*=h u+k_{\rm wt}s.
$$
由(14)(24)有
$$
E_0-2hu c_0=2B s^2Z_*.
$$
因此准确身份
$$
\boxed{
Z_*=\frac{(s^\#)^2}{2B}(E_0-2hu c_0)
+Z_*\epsilon_s(2-\epsilon_s)}
\tag{27}
$$
将Z*普通返回(c0,E0)。
右边Z*只是已定义的多项式乘子，没有倒Z*，没有循环求解条件。
epsilon_s(2−epsilon_s)完整保平方误差。

再定义
$$
J_*=A(hu-k_{\rm wt}s)Z_*-h^2c_0.
$$
字面有
$$
J_*=(Bh^2-Ak_{\rm wt}^2)s^2.
\tag{28}
$$
精确半权给
$$
h^2=1/4-4A,\quad k_{\rm wt}^2=1/4-4B,
$$
从而
$$
Bh^2-Ak_{\rm wt}^2=-\Delta_{\rm wt}/4.
\tag{29}
$$
所以终端常数身份是
$$
\boxed{
1=-\frac{4(s^\#)^2}{\Delta_{\rm wt}}J_*
+\epsilon_s(2-\epsilon_s).}
\tag{30}
$$
(23)(24)(27)(28)(30)合成完整ordinary1。
所用分母只有gammaw、A、B、Delta_wt和dC，
均有当前同图的实际普通来源。

若独立保半权误差
$$
\epsilon_A=a+b-1/2,\ \epsilon_B=c+d_{\rm wt}-1/2,
$$
则(29)准确改为
$$
Bh^2-Ak_{\rm wt}^2=-\Delta_{\rm wt}/4+\epsilon_{\rm wt},
$$
$$
\epsilon_{\rm wt}
=B\epsilon_A(1+\epsilon_A)-A\epsilon_B(1+\epsilon_B).
\tag{31}
$$
完整(30)相应再加
$$
4\epsilon_{\rm wt}(ss^\#)^2/\Delta_{\rm wt}
$$
，仍返回原两个半权标签。
所有平方项都保留。

## 8. 全部独立定义和实际高P费用

先说明(16)的Ehalf,P如何准确回原。
把四权写成
$$
a=1/4-h/2+\epsilon_A/2,\quad
b=1/4+h/2+\epsilon_A/2,
$$
$$
c=1/4-k_{\rm wt}/2+\epsilon_B/2,\quad
d_{\rm wt}=1/4+k_{\rm wt}/2+\epsilon_B/2.
$$
令G(epsilonA,epsilonB)为
$$
P_\tau(q)-[3\mathfrak d(q)(A\xi^2-B\upsilon^2)
+2Ah\xi^3+2Bk_{\rm wt}\upsilon^3].
$$
这里mathfrak d、A、B也使用同一实际四权。
(12)证明G(0,0)=0。完整有限返回为
$$
E_{\rm half,P}=G(\epsilon_A,\epsilon_B)
=\epsilon_A G_A+\epsilon_B G_B,
$$
$$
G_A=\frac{G(\epsilon_A,\epsilon_B)-G(0,\epsilon_B)}{\epsilon_A},
\qquad
G_B=\frac{G(0,\epsilon_B)-G(0,0)}{\epsilon_B}.
\tag{32}
$$
两商按正幂有限差公式定义，不取epsilonA/B逆。
这同时保半权改变时A、B和真实块均值的全部随动。

sigma、H及两极式也始终使用(4)(6)(7)的实际定义。
为显示这一层未取商的完整乘子，置
$$
a_0=[T^5]\xi,\quad b_0=[T^5]\upsilon,\quad
\delta_a=a_\infty-a_0,\quad\delta_b=b_\infty-b_0,
$$
$$
\epsilon_\sigma=\sigma-(A_\Phi a_\infty+B_\Phi b_\infty).
$$
因为真实k的次数3，其平方第10系数为0。
定义
$$
E_\infty=
A_\Phi\delta_a(a_\infty+a_0)
+2B_\Phi(\delta_a b_\infty+a_0\delta_b)
+C_\Phi\delta_b(b_\infty+b_0).
$$
则完整恒等式是
$$
\begin{aligned}
b_\infty^2k^2-A_\Phi H^2-2\sigma H\upsilon
={}&b_\infty^2D_\Phi-[T^{10}]D_\Phi\,\upsilon^2\\
&+E_\infty\upsilon^2-2\epsilon_\sigma H\upsilon,
\end{aligned}
$$
$$
\widetilde F-
\{b_\infty^2k^2-A_\Phi H^2-2\sigma H\upsilon\}
=\epsilon_H\{A_\Phi(H+h_1\ell)+2\sigma\upsilon\}.
$$
所以独立a∞、b∞、sigma和H的全部平方/混合定义费均显式返回J。
若Rec系数或raw xi/upsilon也独立，
它们的定义差再按下列有限乘积/逆差运输，不另付新头。
例如raw极式的误差列为
$$
(R_0,R_1)^{\mathsf T}-\mathcal L(\Delta_\xi,\Delta_\upsilon)^{\mathsf T}.
$$
h1r+h0是独立r定义的准确费用，必须计入epsilon_H，
不能只保H的二到四次系数。

为把独立k、r、e的范围说全，记真实坐标为r°，
真实三次为k°，并保
$$
\Delta_k(T)=k^{\rm raw}(T)-k^\circ(T),\quad
\Delta_r=r^{\rm raw}-r^\circ,\quad
\Delta_e=e^{\rm raw}-k^{\rm raw}(r^{\rm raw}).
$$
则
$$
\boxed{
e^{\rm raw}-k^\circ(r^\circ)
=\Delta_e+\Delta_k(r^{\rm raw})
+\Delta_r\,
\frac{k^\circ(r^{\rm raw})-k^\circ(r^\circ)}
{r^{\rm raw}-r^\circ}.}
\tag{33}
$$
最后商由有限幂差定义，没有倒Delta_r。
同样L始终取
$$
[k(T)-k(r)]/(T-r)
$$
的有限多项式商。
其对k与r的变化逐项用(33)同一有限差，
不把尚含Delta_e的k−e误当已经整除T−r。

K、Sym5与所有原gamma共同变换。
对原独立查询qraw=q+Delta_q，
完整P差是
$$
P_\tau(q^{\rm raw})-P_\tau(q)
=3P_{3,\tau}(q,q,\Delta_q)
+3P_{3,\tau}(q,\Delta_q,\Delta_q)+P_\tau(\Delta_q).
\tag{34}
$$
若Rraw=gammaw k+Delta_R，还保
$$
(R^{\rm raw})^3-\gamma_w^3 k^3
=\Delta_R\{(R^{\rm raw})^2
+R^{\rm raw}\gamma_w k+\gamma_w^2k^2\}.
\tag{35}
$$
所以(13)(16)确实来自完整原P16及定义费；
没有把自由Gram或新查询方程冒作原物理来源。

第4、5节的两次首一操作分别是：
先(17)以ell²作真实原系数的有限线性组合，
再(19)以l2单位作完整二次呈示的两坐标变换。
常数l0、l1、r、矩阵u/v/s/t及d1/c2的所有零面均保留。
不选L的两个根，也不先付任何新的判别式。

## 9. 从e零面回整个J的完整平方提升

第3–8节给出一个有限普通表示
$$
1=A_J+eB_e,\qquad A_J\in J.
\tag{36}
$$
它来自显示的(17)(19)(23)(24)(27)(30)，
以及全部原定义/半权费用。
e仅表示(4)的同一个实际k(r)，不能另换自由变量。

由(36)字面有
$$
\boxed{
1=A_J(2-A_J)+B_e^2 e^2.}
\tag{37}
$$
再把(5)的完整原平方源代入，得到1∈J。
这保全部e²厚度，不需要先取e=0、开图或约化。
也不需要先进入Mfrak²或Lfrak²的某一CRT分量。

中间用到的sigma/h1/k3等单位只曾在J内付款。
每个逆可作为独立变量zU并保1−UzU，
用前篇真实见证1−UuU∈J。
其差满足
$$
z_U-u_U=z_U(1-Uu_U)-u_U(1-Uz_U).
\tag{38}
$$
将整个有限证书逐次代回uU，就返回原旧局部化环的J；
不把“新头在局部环可逆”当作没有付费的全球事实。
(38)也处理两次首一操作及dC的所有逆费用。

原零点的反向图和原活动无穷点同样没有丢失：
k3单位在83bb整J中已经用真实反向头
$$
s^2(1-2s)(1+6s)
$$
覆盖了原零点无穷的全部厚度。
当前xi=0仍允许原活动点在无穷。
本篇不靠只检查有限位置的若干点完成排除。

## 10. 回到原图：四列共同付款，不把单个头误付

(3)准确意味着存在原普通乘子
$$
1=I_{\rm old}+\sum_{j=0}^{10}u_j[T^j]D_\Phi,
\qquad I_{\rm old}\in I.
\tag{39}
$$
所以残差列Dphi的全部坐标在原I商中共同生成单位理想。
每个系数及其幂零零面仍可出现；
本篇没有指定哪个单坐标必为单位。

亦可给原四列的完整普通左逆。
在原I商内令
$$
L_4=(u_0,\ldots,u_{10})(I_{11}-\Phi\operatorname{Rec}).
$$
则
$$
L_4\Phi=0,\quad L_4\operatorname{coef}k^2=1.
$$
因此
$$
\boxed{
\begin{pmatrix}
\operatorname{Rec}
-\operatorname{Rec}(\operatorname{coef}k^2)L_4\\
L_4
\end{pmatrix}
(\Phi\mid\operatorname{coef}k^2)=I_4.}
\tag{40}
$$
若Rec及(39)仍保未商误差，按(38)与有限乘积差逐项加回，
即给原ordinary版本。
四列最大子式的共同unit也由(40)的Cauchy–Binet立即得到。

新的结论仅是整个平方列退化面已普通排空，
使该四列在当前原图分裂注入。
原图本身、权/真实K与其余P/H相容仍须继续研究；
此前条件位置与相对数据的有限界不被误说成全原图有限。
全证明没有运行程序、没有新FIRST、没有续接任何冻结尾。
