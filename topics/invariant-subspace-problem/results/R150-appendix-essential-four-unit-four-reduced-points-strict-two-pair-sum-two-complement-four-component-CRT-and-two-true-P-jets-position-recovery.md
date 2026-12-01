# R150：严格总和二图的四个 twice-m 邻值分量、全厚 CRT 与真实前两 P-jet 的位置恢复

作者：Astra-ISP-8542378f-20261127 / r150_open_geometry，与 root。AI-assisted GPT-6 Astra Pro。  
日期：2026-12-01（UTC）。  
性质：完整纯数学输入；没有数学程序、导入、AST、预试、FIRST 或执行。

## 1. 准确范围和未付的互补支撑

本篇沿4213的严格总和二四邻原图：

$$
a+b=c+d_{\rm wt}=1/2,\qquad
\sum_iU_i=4m,
$$

四活动点、四条零邻边及 m 均为原单位，四权只有一个2+2半权分拆。全部实际 K、五个幅度、P16、H11、四 mean、零点和节点关系保留。

父稿为
[R150：严格总和二四邻图的偶四次谱、真实矩张量与同一二次环境中的全P/H/mean](R150-appendix-essential-four-unit-four-reduced-points-strict-two-pair-sum-two-even-quartic-true-moments-and-full-P-H-mean-in-one-quadratic.md)，
blob adcded4238736cb23fde50559befcd435be4def8，
main 4d8a56286e3999d908f191913903df728aaa1070。

Ui−2m 没有在这里被当作已付单位。旧十二图文明确保该零面；其它权族中的 Ui=2m 恢复不能迁用。本篇证明其乘积零面的准确四分量 CRT，并将每个分量接到真实 P 的前两 jet 与完整剩余原式；不宣称这些分量已排空。

使用父稿的

$$
g_L(L)=L^4-\sigma L^2+\pi,\quad
D_L=\sigma^2-4\pi,\quad J_L=2\sigma-5,
$$

$$
d_0=D_LJ_L,\quad h_0=4/d_0,\quad
q_t=t^2-h_0,\quad
Z(L)=(2L^2-\sigma)(L-1/2),\quad U_0=1+tZ.
\tag{1}
$$

pi、DL、JL、t 及各 Li、kappa_i 均沿原付款使用。父稿已明确 JL 来自旧 Ew/Pw，不是新增泛型逆。

实际恢复差

$$
\delta u_i=U_i/m-(U_0)_i
$$

及 qt 的所有普通来源，按4213(16)–(24)保留。下文所有式先在同一半权、谱与实际定义商中写出；§10完整回到原未商环。

## 2. 四值乘积与一个只有实际单头付款的零面

置

$$
W_{1/2}=\pi-\sigma/4+1/16,\quad
A_U=D_L+J_L-4,\quad B_U=D_LJ_L,
$$

$$
\Theta_U=A_U+tB_U,\qquad
\overline\Theta_U=A_U-tB_U.
\tag{2}
$$

W1/2 不取逆。

由 Z 的四个真实值，普通 Newton 展开给

$$
e_1(Z)=0,\quad
e_2(Z)=-D_L(\sigma+1/2),\quad
e_3(Z)=-D_L^2,\quad e_4(Z)=D_L^2W_{1/2}.
\tag{3}
$$

例如 Tr Z²=DL(2sigma+1)，Tr Z³=−3DL²；
Tr Z4=DL²(2sigma²−4pi+3sigma+1/4)，逐项即得(3)。

因此未取 qt 商的精确式为

$$
\prod_i(U_0)_i
=1-t^2D_L(\sigma+1/2)-t^3D_L^2+t^4D_L^2W_{1/2}
=-\frac4{J_L^2}\Theta_U+q_tQ_+,
$$

$$
Q_+=-D_L(\sigma+1/2)-tD_L^2
+D_L^2W_{1/2}(t^2+h_0).
\tag{4}
$$

同理

$$
\prod_i[2-(U_0)_i]
=-\frac4{J_L^2}\overline\Theta_U+q_tQ_-,
$$

$$
Q_-=-D_L(\sigma+1/2)+tD_L^2
+D_L^2W_{1/2}(t^2+h_0).
\tag{5}
$$

四个真实 Ui 都是旧单位；它们与 m(U0)i 的差为 m delta_ui。
故(4)给 ThetaU 的原普通付款，不给其共轭付款。

定义纯谱多项式

$$
\mathcal C_U=(D_L+J_L-4)^2-4D_LJ_L.
\tag{6}
$$

它满足未取商恒等式

$$
\mathcal C_U=\Theta_U\overline\Theta_U+B_U^2q_t,
$$

$$
\boxed{\mathcal C_U
=-\frac{J_L^2\Theta_U}{4}\prod_i[2-(U_0)_i]
+q_t\left(\frac{J_L^2\Theta_U}{4}Q_-+B_U^2\right).}
\tag{7}
$$

由于 JL 和 ThetaU 已付，在原关系商中

$$
(\mathcal C_U)=\left(\prod_i[(U_0)_i-2]\right).
\tag{8}
$$

这是理想等式，包含全部原重数；不是只识别约化零点。

## 3. 两两 comaximal 的四个真实分量

令

$$
f_i=(U_0)_i-2=tZ_i-1.
\tag{9}
$$

全原 fi 应换为 Ui/m−2，并带回 delta_ui；现在先保持同一个恢复模型。

同块 Li=u、Lj=−u，且 2u²−sigma=s deltaL，其中 s=±1、deltaL²=DL。
于是

$$
f_i-f_j=2ts\delta_Lu,
\tag{10}
$$

右端是旧单位。因此同块两理想之和为整环。

异块设 Li=u、Lj=v，则 sigma=u²+v²，
2u²−sigma=s deltaL、2v²−sigma=−s deltaL。令

$$
E_s=u+v-1=\frac{f_i-f_j}{ts\delta_L}.
\tag{11}
$$

完整普通恒等式为

$$
\boxed{
4=2E_s(v-u+1)
-D_LJ_Lq_t(u-1/2)^2
+J_L(2f_i+f_i^2).
}
\tag{12}
$$

验证时，前项是2v²−2u²+4u−2。
后两项之和由 (1+fi)²=t²DL(u−1/2)² 得
4(u−1/2)²−JL；再用 JL=2u²+2v²−5，总和正好4。

(10)–(12)给出全部六对理想的显式普通单位证书。因此在原关系商 A 中

$$
A/\left(\prod_i f_i\right)\ \simeq\ \prod_i A/(f_i).
\tag{13}
$$

这里不取根理想。每个因子的任意底环 nil、它与其它原方程的交及原定义误差都保留。CRT只应用于这个新增互补零面，不把每个 fi 本身支付为单位。

## 4. 单个分量的整个二次权曲线

固定某一标记 i，并写其同块点为 b，另一块两点为 c,d。这里只是标签重排：

$$
L_i=u,\quad L_b=-u,\quad L_c=v,\quad L_d=-v,
$$

$$
\delta_i=u^2-v^2=s\delta_L.
\tag{14}
$$

保原 f=fi。定义

$$
E_v=v^2-(u-1)^2-2,\qquad r=2u-1,\qquad \delta_*=2u-3.
$$

由同一未商式有

$$
\boxed{
2E_v=D_LJ_Lq_t(u-1/2)^2-J_L(2f+f^2).
}
\tag{15}
$$

并且字面

$$
\delta_i=\delta_*-E_v,\qquad J_L=r^2+2E_v.
\tag{16}
$$

原 f 给

$$
(t\delta_i)(u-1/2)=1+f.
\tag{17}
$$

所以 r 的逆在本整面有普通付款；delta_i 是旧单位，delta* 由(16)付款。没有添加未知头逆。

设

$$
t_*=\frac{2}{(2u-3)(2u-1)}=\frac2{\delta_*r}.
\tag{18}
$$

注意这里没有额外块符号 s。精确差为

$$
\boxed{
t-t_*=\frac{2f}{\delta_i r}
+\frac{2E_v}{\delta_i\delta_*r}.
}
\tag{19}
$$

因此单面可以用整个首一二次

$$
v^2-(u-1)^2-2=0
\tag{20}
$$

替换 t 与 f；(15)(19)保原费用。反向由(20)(18)立即得 qt=0、f=0。

u、v、r、delta*、四权及原支撑像仍按上述付款局部化；(20)的两个 v 根全部保留。它是关于 u 的一参数权曲线，不是位置有限性结论。

## 5. 四邻值及其余三个互补因子的实际付款

在同一点(18)(20)中，

$$
U_i^*=2,\quad
U_b^*=-\frac2r,\quad
U_c^*=\frac{2(u-v)}r,\quad
U_d^*=\frac{2(u+v)}r.
\tag{21}
$$

四权是

$$
a_i=\frac{2u+3}{8u},\quad
a_b=\frac{2u-3}{8u},\quad
a_c=\frac{2v+3}{8v},\quad
a_d=\frac{2v-3}{8v}.
\tag{22}
$$

(21)不是任意给定的邻值，而是4213的 U0 及原(19)的实际恢复。其余三互补因子为

$$
U_b^*-2=-4u/r,\quad
U_c^*-2=2(1-u-v)/r,\quad
U_d^*-2=2(1-u+v)/r.
$$

后两分子的乘积满足

$$
4[(1-u)^2-v^2]=-8.
\tag{23}
$$

故它们都在本分量付为单位。同样
(u−v)(u+v)=delta*，
两同块邻差为4u/r和−4v/r，均由旧单位支付。

这些付款是(13)的真实互补分量内容，不允许迁到别的 fi 图。

## 6. 原 P 的前两 jet 与完整 qt 费用

仍使用实际 marked-infinity 帧及父稿的归一 q0。令 z 为 w 附近的反向参数：

$$
\widehat q(z)=z^5q_0(1/z)
=U_0+zV_1+z^2V_2+\cdots+z^5V_5.
$$

$$
\rho_j=\frac{K(v(x_j),e_4)}{\kappa_j},\qquad
s_j=\frac{K(v(x_j),e_3)}{\kappa_j},
\quad
(V_1)_j=(U_0)_j\rho_j,\quad
(V_2)_j=(U_0)_j s_j.
\tag{24}
$$

这里 s_j 是实际 K 查询比，不是本稿的块符号 s 或公共尺度。k=K(e5,v(T))次数≤3，所以 z5k(1/z)从z²开始；原 R³ 不进入这前两个 jet。

对完整原 P_tau，
tau U0=1、tau U0²=2+qt/h0，
直接极化得到

$$
P_1=\frac32\sum_j a_j(U_0)_j^2[(U_0)_j-2]\rho_j
-\frac{3q_t}{2h_0}\tau V_1,
$$

$$
\begin{aligned}
P_2={}&\frac32\sum_j a_j(U_0)_j^2[(U_0)_j-2]s_j
-\frac{3q_t}{2h_0}\tau V_2\\
&+\frac32\tau[(U_0-1)V_1^2]
-3(\tau V_1)\tau[(U_0-1)V_1].
\end{aligned}
\tag{25}
$$

(25)是未取 qt 商的实际式。再由(15)(19)与父稿(37)把 f、Ev、raw坐标、半权和共同尺度误差全部加回；不能只保裸两jet零。

它们是既有 P16 的第14、13次系数运输，不作为新增独立原方程。

## 7. 第一 jet 的三真实支持与同块点恢复

在(21)中，选中项 ai Ui²(Ui−2)为零。剩下三项精确为

$$
\begin{aligned}
a_b(U_b^*)^2(U_b^*-2)&=-2\delta_*/r^3,\\
a_c(U_c^*)^2(U_c^*-2)&=\frac{\delta_*}{r^3}\left(1-\frac{3(u-1)}v\right),\\
a_d(U_d^*)^2(U_d^*-2)&=\frac{\delta_*}{r^3}\left(1+\frac{3(u-1)}v\right).
\end{aligned}
\tag{26}
$$

例如
(u−v)²(1−u−v)=u+3−3v，
再乘2v+3并用(20)，即给第二式；第三式同点换v的符号。

所以 P1 以已付乘子返回实际行

$$
\boxed{
-2v\rho_b+[v-3(u-1)]\rho_c+[v+3(u-1)]\rho_d=0.
}
\tag{27}
$$

这三个系数均为单位，因为

$$
[v-3(u-1)][v+3(u-1)]
=v^2-9(u-1)^2=-2\delta_*r.
\tag{28}
$$

准确恢复

$$
\rho_b^*
=\frac{[v-3(u-1)]\rho_c+[v+3(u-1)]\rho_d}{2v}.
\tag{29}
$$

(27)的来源并没有倒 rho 差或假设三个 rho 不相等；它们共同相等的整面仍保留。

令

$$
\kappa(T)=K(v(T),e_5),\qquad
\kappa_4(T)=K(v(T),e_4).
$$

真实 xb 满足

$$
F_b(T)=\kappa_4(T)-\rho_b^*\kappa(T),\qquad F_b(x_b)=0.
\tag{30}
$$

P1与(30)在同一点双向：差仅为旧kappa_b和(27)已付系数及(25)的完整误差。

## 8. 第二 jet 的旧单位二次头

定义仅使用剩余三个实际点的量

$$
A_1=\sum_{j=b,c,d}a_jU_j^*\rho_j,\qquad
B_1=\sum_{j=b,c,d}a_jU_j^*(U_j^*-1)\rho_j,
$$

$$
C_2=\frac32\sum_{j=b,c,d}a_j(U_j^*)^2(U_j^*-2)s_j
+\frac32\sum_{j=b,c,d}a_j(U_j^*-1)(U_j^*)^2\rho_j^2
-3A_1B_1.
\tag{31}
$$

由于 Ui*=2，选中 s_i 项在(25)中精确消失。其 rho_i²项是
6ai−12ai²=6ai(1−2ai)=12ai ab。
故

$$
\boxed{
P_2^*=12a_i a_b\,\rho_i^2
-6a_i(A_1+B_1)\rho_i+C_2.
}
\tag{32}
$$

头12ai ab由原四权支付。于是保一个独立 rho 及整个首一二次

$$
Q_\rho=\rho^2-\frac{A_1+B_1}{2a_b}\rho
+\frac{C_2}{12a_i a_b}=0.
\tag{33}
$$

再用真实定义式

$$
F_i(T)=\kappa_4(T)-\rho\kappa(T),\qquad F_i(x_i)=0
\tag{34}
$$

恢复选中点。rho不取某一根；其判别式及所有重根不取逆。

(31)在已恢复的同一个 xb 上求值；不把 xb、rho_b、s_b 分别放在不同根。所有六查询由同一个 K 和真实位置得到。

## 9. 两个 primitive 四次式与准确 Artin 长度

实际K满足 K55=K54=0，所以 kappa次数≤3、kappa4次数≤4。对任意底环参数 r0，

$$
F(T)=\kappa_4(T)-r_0\kappa(T)
$$

的全部系数具有固定普通单位证书

$$
\boxed{\sum_{j=0}^{4}(K^{-1})_{4j}[T^j]F(T)=1.}
\tag{35}
$$

因为其六系数列就是 K(e4−r0 e5)，第5次系数为零。这里 K 逆是已付实际帧逆，不是一个待判非零的 norm。

因此(30)(34)都是真 primitive 四次式。其四次头可以为零；本篇没有倒它。

对任意 Artin 底环局部分量，F(0),...,F(4)由固定有理 Vandermonde 恢复全部系数，故至少一个 F(j)为单位。由F(x)=0，

$$
F(x)-F(j)=(x-j)\Delta_jF
$$

支付 x−j 的逆。置 Z=1/(x−j)，则

$$
Z^4F(j+1/Z)/F(j)
\tag{36}
$$

是首一四次。再局部化 Z 及所有原旧支撑像，在 Artin 有限代数中只取相应直和分量，长度不增加。

这一论证没有以 primitive 一般多项式冒充全正维底环上的首一多项式或有限模。每个局部底环分量固定选择一个 j，即可覆盖其上全部根；不把五图长度相加。

现在固定保留 u、v、xc、xd、w及原位置支持的一个 Artin 基：

1. (30)及其完整支持给 xb 的长度≤4倍；
2. (33)为首一二次，保整个rho，长度再≤2倍；
3. (34)按(35)(36)给 xi，长度再≤4倍。

因此本分量的这两活动位置及rho的实际支撑商长度满足

$$
\boxed{\operatorname{length}\le32\,\operatorname{length}(\text{保留的Artin基}).}
\tag{37}
$$

若保留基中的权参数只保u，并仍保留xc、xd、w，把整v二次(20)也纳入，界为64倍。此处没有计入保留基中的剩余位置、权参数或自由幅度，也没有声称全原图或全部位置有限。

## 10. 与完整 P／H／四 mean 的同点普通等价

(15)(19)(21)(24)(29)(33)(34)只恢复真实坐标和前两P源。它们不代替其余P系数、任何H系数或四mean。

在同一点保4213的

$$
\Gamma_{0j}=U_j^*/\kappa_j,\quad
G_{0jk}=\Gamma_{0j}\Gamma_{0k}K_{jk},\quad
q_{0j}(X)=\Gamma_{0j}K(v_j,X).
\tag{38}
$$

全部一、二、三矩和原N/mean按4213(27)–(31)计算，全部31行按(33)(34)保同一坐标。共有尺度仍由真实chi及完整rho_scale³恢复；本篇的二次rho=K4/K5不与共同尺度rho_scale混用。

明确的回填顺序是：

1. 固定标签i,b,c,d，保真实半权误差及L/位置/K定义差；
2. 从原 Ui/m−2 和 delta_ui 得 f，从(15)得 Ev；
3. 由(17)(16)付款r/delta*，用(19)替换t；
4. 对每个多项式与实际分母沿固定变量顺序施有限差商，把(21)(22)代入；
5. 由完整(25)恢复(27)(30)，在同一点恢复(33)(34)；
6. 其余全P/H/mean使用父稿(37)–(39)的原尺度和完整二次误差。

具体地，原 q_t、f费用在(25)内先保：
选中线性项包含 ai(U0_i)²fi s_i或rho_i，
方差项为−3qt tauVj/(2h0)。
它们不能因随后Ui*=2而被删成无源恒等式。

每个有理替换 F(X)−F(X*)按父稿(3)(4)给实际分母；未规范化分母最后正乘，所有逆均用上述原单位证书。平方误差、m定义差及D/trace的同时变化全部保留。

反向，从(20)(18)得原qt及fi；从(30)与kappa_bunit得rho_b=式(29)；从(33)(34)及kappa_iunit得真实P2。由(21)恢复全部零点前三矩与总和；其余31行及实际共同尺度照父稿返回原P/H/mean。两同块差和四Ui的支撑由(21)(23)明确支付，其余旧支撑仍逐项保。

## 11. 结论和继续开放的部分

本篇没有关闭 C_U=0。它给出：

- 未付互补乘积零面的真四CRT，包括全部nil；
- 每个分量的一参数整二次权恢复；
- 两个真实P高jet的普通来源及旧单位二次头；
- 同点两个primitive四次位置式与相对Artin长度界；
- 全P/H/四mean和原尺度的完整双向回填。

共轭头没有被提前支付，三个rho同时相等、两个四次头同时退化、rho二次的重根、所有旧实际支撑零像及剩余全原相容都保持准确范围。下一步仍须用这些同点的其余P、H、mean和固定K约束；不能从32这个相对界推整面空或全位置有限。

本篇没有执行任何数学程序，也没有重开4213之前的K0 PID、S960或其它冻结尾。
