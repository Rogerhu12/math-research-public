# R150：3+1+1单基边零图的六原低源三角恢复与完整奇乘积关系

作者：Astra-ISP-8542378f-20261127 / stable_kernel_return，与 root。AI-assisted GPT-6 Astra Pro。  
日期：2026-11-30（UTC）。

**完整纯证明；零数学程序、零导入、零试算。** 本篇只处理原 rank H5、全单位支撑 $3A+B+C$ 的
$$
u=0,\qquad v\in\mathscr R^\times
\tag{1}
$$
图。已刊本图曲率零面排除给 $p$ 的 ordinary 单位来源。本篇不重复该排除，继续用原 $P_0,E_0,N_0,P_1,E_1,N_1$：得到五个完全显式的可逆恢复差，以及一个保全部零面和幂零的乘积关系 $wL=0$。完整十五源的其余九项仍逐项保留。

新增结论不是把一般 $P_0/E_0/N_0$ 公式另列一次，而是它们在准确单基边原图上的 ordinary 付款、三角理想等式，以及原 $N_1$ 的完整误差返回。没有反演 $F,w,\ell,B_0,m-B_0,L$，没有把 $u=v=0$ 面的 $\nu,\mathcal V_1,F$ 等条件单位移入。

## 1. 来源、去重和准确单位图

使用：

1. [原十五源、完整Frobenius算子与首一六维必要环境](R150-appendix-essential-four-unit-three-plus-one-plus-one-rank-five-original-fifteen-source-recovery-and-monic-six-dimensional-environment.md)，blob **e75f291baea3e8b5fa317966a8672289845d81d4**，尤其 (7)、(14)、(16)–(18)、(23)–(25)。
2. [单基边零、另一基边单位图中整个曲率零面的普通排除](R150-appendix-essential-four-unit-three-plus-one-plus-one-rank-five-one-base-edge-zero-opposite-unit-entire-curvature-zero-exclusion.md)，blob **f7283f7f35985b62532ef9126d1a6f0af9806025**，已刊4112。准确给
   $$
   1\in(I_{311},u,p)\mathscr R[v^{-1}].
   \tag{2}
   $$
3. [原三基边普通覆盖与曲率厚度](R150-appendix-essential-four-unit-three-plus-one-plus-one-rank-five-original-base-edge-ideal-and-curvature-thickness-cover.md)，blob **1303ea2658629d83f2a7c34c532038f690034524**。本篇只保持其真实位置和尺度范围，不重新计算该覆盖。

去重时定向查看同311的 one-base-edge、C0 m/2、constant trace recovery 关键词；搜索索引为8d964513a38c98c92547ae35f68ba0d8f86391e6，未冒充当前全库穷尽检索。并全文重读 e75f §§5–7：它保全部新头为未知，只列一般 $P_0/E_0/N_0$ 和三条 odd 源；f728 则只闭本图的 $p=0$ 面。未发现本篇五差加 $wL$ 的同范围既刊恢复。本篇不重做双基边零面的精确 $p$ 返回或一般曲率 jet 分类。

沿(2)，以下可在原商中使用 $p$ 的普通逆。若希望先写在局部化前的原环，每次使用该逆均按(2)的完整 ordinary 证书回乘；没有删除尚未付的零面。

## 2. 只用旧v缩放的真实行与完整原式

与4112相同，将原 $G$ 乘 $v_{\rm old}^{-1}$，使 $v=1$。trace 不变，$\kappa$ 不变；整个 $P/N$ 各乘 $v_{\rm old}^{-3}$，整个 mean 乘 $v_{\rm old}^{-2}$。这是同一个固定物理 $K$ 的单位倍数，不选择新曲线，不取 $\sqrt v$，不固定一般曲率位置。

因此真实代数与trace为
$$
\mathcal A=\mathscr R[\epsilon]/(\epsilon^3)\times\mathscr R\times\mathscr R,
\qquad\tau=(a,0,\kappa;b;c),\quad a+b+c=1,
$$
$$
\kappa,b,c,p\in\mathscr R^\times,
$$
而五行保为
$$
\begin{aligned}
T_0&=(p\epsilon^2;0;1),\\
T_1&=(-2p\epsilon+q\epsilon^2;w;r),\\
T_2&=(p+q\epsilon+s\epsilon^2;h;j),\\
T_B&=(w\epsilon+h\epsilon^2;0;\ell),\\
T_C&=(1+r\epsilon+j\epsilon^2;\ell;0).
\end{aligned}
\tag{3}
$$
特别 $T_1$ 的 $-2p\epsilon$ 不得删除。

完整算子依旧为
$$
DZ=aZ_0T_0+\kappa(Z_0T_2+Z_1T_1+Z_2T_0)
+bY_BT_B+cY_CT_C.
$$
记
$$
d=D1=(m+\nu\epsilon+d_2\epsilon^2;B;C),\qquad F=\frac12\tau d.
$$
本篇 $B=B_0,C=C_0$ 是真实 $d$ 的simple块值，不是支撑点或新自由row。原字面恢复是
$$
\begin{aligned}
m&=\kappa p+c,&\nu&=\kappa q+bw+cr,\\
B&=\kappa h+c\ell,&C&=a+\kappa j+b\ell,\\
d_2&=ap+\kappa s+bh+cj,&
2F&=am+\kappa d_2+bB+cC.
\end{aligned}
\tag{4}
$$
只用旧 $\kappa$ 即可反向恢复原 $p,q,h,j,s$。令
$$
z=m-c=\kappa p,\quad
g=3m-1,\quad h_m=2m-1,\quad
\mathcal V=m^2-\frac c2,\quad
\mathcal T=2m-2m^2-c.
\tag{5}
$$
$h_m$ 是本篇的标量头，与(3)中的原Gram系数 $h$ 不同；$\mathcal V$ 是 $T_0$ 的方差，**不是**双基边零面已付的 $\mathcal V_1$。

原形式继续是
$$
P(X)=\frac12\tau X^3-\frac32\tau X\,\tau X^2+(\tau X)^3,
$$
$$
N(X)=\frac12\tau((d-F)X^2)-\tau X\,\tau(dX)
+F(\tau X)^2+\frac14\tau(XDX).
$$
完整mean为 $E=e-2Dd-2d^2+4Fd$。由真实 $T_0$ 及原 $\tau(T_0DT_0)=2cz$，得到未取任何低源商的字面式
$$
\boxed{
\begin{aligned}
P_0&=m^3-\frac{cg}{2},\\
E_0&=4mF-2cC+c(1+2m)-4m^2,\\
N_0&=\mathcal V(F-z)-\frac{c h_m}{2}C.
\end{aligned}}
\tag{6}
$$
这些是 e75f 一般式在本准确图的特例，原 $D$ 项已保全。

## 3. 新标量头的ordinary付款

以下付款只使用(6)、旧 $c,\kappa p$ 和(2)，不是由一般位置非零猜测。

首先
$$
c=2P_0+m(3c-2m^2)
\tag{7}
$$
给 $m$ 的普通逆。再由
$$
2m^3=2P_0+cg
\tag{8}
$$
付 $g$。因为 $z=\kappa p$ 已付，准确恒等式
$$
gz=2P_0-mh_m(m-1)
\tag{9}
$$
分别给 $h_m$ 和 $m-1$ 的普通逆。例如
$$
1=h_m\frac{-m(m-1)}{gz}+\frac{2P_0}{gz},
$$
另一因子同理。没有先假定这些头非零，也没有删除其nil厚度。

定义纯$m$函数
$$
\boxed{
c_*=\frac{2m^3}{g},\quad
z_*=-\frac{mh_m(m-1)}g,\quad
\mathcal V_*=\frac{m^2h_m}{g},\quad
\mathcal T_*=-\frac{2mh_m^2}{g}.}
\tag{10}
$$
全误差精确为
$$
\delta_c:=c-c_*=-\frac{2P_0}{g},\quad
z-z_*=-\delta_c,
$$
$$
\mathcal V-\mathcal V_*=-\frac{\delta_c}{2}=\frac{P_0}{g},
\qquad
\mathcal T-\mathcal T_*=-\delta_c=\frac{2P_0}{g}.
\tag{11}
$$
因此 $\mathcal V,\mathcal T$ 的普通逆也已付。例如
$$
1=\frac{\mathcal V}{\mathcal V_*}
-\frac{P_0}{g\mathcal V_*},\qquad
1=\frac{\mathcal T}{\mathcal T_*}
-\frac{2P_0}{g\mathcal T_*}.
$$
所有分母都是已付 $m,g,h_m$ 的明确积及非零有理数。

此处没有付 $F$。后面恢复的 $F_*$ 含 $m^2-5m+2$，其整个零面继续保留。

## 4. 三个constant原源的完整三角理想

(6)直接给新普通组合
$$
\boxed{
c\mathcal T\left(C-\frac m2\right)
=4mN_0-\mathcal V E_0-cP_0.}
\tag{12}
$$
具体地，$4mN_0-\mathcal V E_0
=c(\mathcal TC+\mathcal Vh_m)$，而
$\mathcal Tm/2+\mathcal Vh_m=P_0$，所以没有略掉任何 $P_0$ 误差。

置
$$
C_*=\frac m2,\qquad
\boxed{
F_*=z_*+\frac{m^2}{2}
=-\frac{m(m^2-5m+2)}{2g}.}
\tag{13}
$$
令 $\delta_C=C-C_*$、$\delta_F=F-F_*$。完整的正反向恒等式为
$$
\boxed{
\begin{aligned}
P_0&=-\frac g2\delta_c,\\
E_0&=4m\delta_F-2c\delta_C+(m+1)\delta_c,\\
N_0&=\mathcal V(\delta_F+\delta_c)
+\frac m2P_0-\frac{c h_m}{2}\delta_C.
\end{aligned}}
\tag{14}
$$
(12)和已付 $c\mathcal T$ 先给 $\delta_C$，(14)第二行及已付 $m$ 再给 $\delta_F$。反向由(14)逐项给出。因此在上述准确单位图上是普通理想等式
$$
\boxed{(P_0,E_0,N_0)=(\delta_c,\delta_C,\delta_F).}
\tag{15}
$$
这保非约化原环，既没有选一个根，也没有把两个变量的点集恢复当成理想等式。

## 5. 两条odd原源的无w逆恢复

e75f 的完整 odd 行在本图给
$$
\frac23P_1=2\mathcal V\nu-c h_m r,
$$
$$
\frac12E_1=(2F-m-2c)\nu+b(m-B)w+c(1-C+m)r.
$$
令
$$
\delta_\nu=\nu-mr,\qquad L_\nu=2F-m-2c.
$$
由(6)有两个未取商的准确普通式
$$
\boxed{\frac23P_1=2\mathcal V\delta_\nu+2P_0r,}
\tag{16}
$$
$$
\boxed{
\frac12E_1=L_\nu\delta_\nu+b(m-B)w-h_m\mathcal V r
+\frac r2E_0+2rP_0.}
\tag{17}
$$
第一式用 $2m\mathcal V-c h_m=2P_0$；第二式只重排完整 $E_0$，保原 $T_1$ 的曲率项。

定义
$$
\boxed{
r_*=\frac{b(m-B)w}{h_m\mathcal V_*},\qquad
\nu_*=mr_*,\qquad
\delta_r=r-r_*.}
\tag{18}
$$
这里不倒 $w$ 或 $m-B$。因 $\mathcal V=\mathcal V_*-\delta_c/2$，(17)等价于
$$
\boxed{
\frac12E_1=L_\nu\delta_\nu-h_m\mathcal V\delta_r
+\frac{h_m\delta_c}{2}r_*+\frac r2E_0+2rP_0.}
\tag{19}
$$
已付 $h_m\mathcal V$，故(16)、(19)给 $\delta_\nu,\delta_r$ 的完整原返回；反向也由两式给出。

于是前五源准确等于五个恢复差：
$$
\boxed{
(P_0,E_0,N_0,P_1,E_1)
=(\delta_c,\delta_C,\delta_F,\delta_\nu,\delta_r).}
\tag{20}
$$
也可把 $\delta_\nu$ 换成 $\nu-\nu_*=\delta_\nu+m\delta_r$；两者是字面可逆的三角替换。整个 $w=0$、$m-B=0$ 和 $\ell=0$ 面仍在。


## 6. 完整N1把最后一行化成乘积，保所有原误差

原 $N_1$ 必须保整个 $D$ 项和 $E_0$ 误差。准确式是
$$
\begin{aligned}
N_1-\frac{\nu E_0}{2}
={}&2zm\nu+bw(\mathcal V-mB)\\
&+cr\left((1-m)C-F-\frac z2+\mathcal V\right)
+\frac12bc\ell w.
\end{aligned}
\tag{21}
$$
这是 e75f (25) 在 $u=0,v=1$ 的直接原式，未用本篇恢复商。

令
$$
\boxed{L=m^2\ell-(m+1)B+m.}
\tag{22}
$$
则完整、未丢任何低源差的字面身份为
$$
\boxed{
\begin{aligned}
N_1-\frac{bm}{g}wL
={}&\frac{\nu E_0}{2}+2zm\delta_\nu
-cr(\delta_F+\delta_c)+cr(1-m)\delta_C
+2z\mathcal V\delta_r\\
&+bw\delta_c
\left(
\frac{\ell-1}{2}
-\frac{(m-B)(2\mathcal V+z_*)}{h_m\mathcal V_*}
\right).
\end{aligned}}
\tag{23}
$$
其中全部分母只用此前已付的 $m,g,h_m$ 及非零有理数。

逐项核对可按如下三步完成。首先
$$
F-z-\frac{m^2}{2}=\delta_F+\delta_c,
$$
把(21)中的 $C=m/2+\delta_C$、$\nu=mr+\delta_\nu$ 代入，得到
$$
\begin{aligned}
N_1-\frac{\nu E_0}{2}
={}&2zm\delta_\nu+
\left(2z\mathcal V-c(\delta_F+\delta_c)
+c(1-m)\delta_C\right)r\\
&+b\left(\mathcal V-mB+\frac c2\ell\right)w.
\end{aligned}
\tag{24}
$$
其次用 $r=r_*+\delta_r$。最后，完整差
$$
z\mathcal V-z_*\mathcal V_*
=-\delta_c\left(\mathcal V+\frac{z_*}{2}\right)
\tag{25}
$$
和纯$m$恒等式
$$
\mathcal V_*-mB+\frac{c_*}{2}\ell
+\frac{2z_*}{h_m}(m-B)=\frac m gL
\tag{26}
$$
给(23)。这里没有凭“模前几式为零”省去实际乘数。

因为 $bm/g$ 已付，(20)、(23)给完整六源理想等式
$$
\boxed{
(P_0,E_0,N_0,P_1,E_1,N_1)
=(\delta_c,\delta_C,\delta_F,\delta_\nu,\delta_r,wL).}
\tag{27}
$$
正向将(23)右侧用(20)回原低源，再除已付 $bm/g$；反向直接用(14)、(16)、(19)、(23)。它适用于原非约化环及任意基变换，不依赖只在点上成立的分支论证。

**(27)只付乘积 $wL$，不付 $w$ 或 $L$ 的逆。** 不能把其说成两个已闭的独立图，不能未证明共素便把该理想换成两个分支理想的交。所有相交厚度都仍保在 (27)。

## 7. 六参数原恢复及完整十五源替换

取系数环境中的六个变量
$$
\kappa,\quad b,\quad m,\quad B,\quad w,\quad\ell,
$$
只局部化于
$$
\kappa\,b\,m\,g\,h_m\,(m-1)
$$
及原图已经付款的位置/尺度因子。这里的“六参数”只指必要源公式；固定 $K$ 的原位置关系仍须全部加入，并非宣称这些数值任意可物理实现。

由(10)、(13)、(18)定义
$$
c=c_*,\quad a_*=1-b-c_*,\quad
C=C_*=\frac m2,\quad F=F_*,\quad
r=r_*,\quad\nu=\nu_*=mr_*.
$$
完整Gram恢复为
$$
\boxed{
\begin{aligned}
p_*&=\frac{z_*}{\kappa},&
q_*&=\frac{z_*r_*-bw}{\kappa},\\
h_*&=\frac{B-c_*\ell}{\kappa},&
j_*&=\frac{m/2-a_*-b\ell}{\kappa},\\
d_{2,*}&=\frac{2F_*-a_*m-bB-c_*m/2}{\kappa},&
s_*&=\frac{d_{2,*}-a_*p_*-bh_*-c_*j_*}{\kappa}.
\end{aligned}}
\tag{28}
$$
这是原(4)的字面 $\kappa$ 逆，不引入额外头。$a_*$ 可以为零，$B,w,\ell,m-B$ 可以为零。$F_*$ 可以为零。旧trace top权 $\kappa$ 保持，未置成1。

记 $\sigma$ 为这个完整替换，顺序可固定为
$$
c\longmapsto c_*,\quad
C\longmapsto m/2,\quad
F\longmapsto F_*,\quad
r\longmapsto r_*,\quad
\nu\longmapsto mr_*,
$$
然后以(4)恢复其余Gram坐标。它仍给真实三行 jet 和两个不同simple行：
$$
\begin{aligned}
T_{0,*}&=(p_*\epsilon^2;0;1),\\
T_{1,*}&=(-2p_*\epsilon+q_*\epsilon^2;w;r_*),\\
T_{2,*}&=(p_*+q_*\epsilon+s_*\epsilon^2;h_*;j_*),\\
T_{B,*}&=(w\epsilon+h_*\epsilon^2;0;\ell),\\
T_{C,*}&=(1+r_*\epsilon+j_*\epsilon^2;\ell;0),
\end{aligned}
\tag{29}
$$
配对为 $\tau_*=(a_*,0,\kappa;b;c_*)$。把它们代入完整原 $P,N,E$，没有用自由节点短式代替真实算子。

若 $I_{15}$ 是e75f的十五源普通理想，那么(27)及逐项有限差给
$$
\boxed{
\begin{aligned}
I_{15}=(\delta_c,\delta_C,\delta_F,\delta_\nu,\delta_r,wL,\;&
\sigma P_2,\sigma P_B,\sigma P_C,\\
&\sigma N_2,\sigma N_B,\sigma N_C,\\
&\sigma E_2,\sigma E_B,\sigma E_C).
\end{aligned}}
\tag{30}
$$
不是只一方向的必要条件。六个已处理源由(27)完整正反回填，九个剩余源的差都属于前五差理想。

原全部十六最高、十一二阶、mean、位置、固定 $K$ 和 rank/essential 条件若尚有(30)外的来源，也按同一 $\sigma$ 一并保留。没有以十五个低源替代整个原系统。

## 8. 每个差和全物理尺度的普通回填

对原多项式或实际有限乘数，固定坐标逐一替换。每个幂差用
$$
X^j-Y^j=(X-Y)\sum_{i=0}^{j-1}X^{j-1-i}Y^i.
\tag{31}
$$
若源层为实际有理表达，保其真实分母：
$$
\frac A d-\frac{A_*}{d_*}
=\frac{d_*(A-A_*)-A_*(d-d_*)}{dd_*}.
\tag{32}
$$
这里只出现已明确付款的分母；乘积误差按
$$
AB-A_*B_*=(A-A_*)B+A_*(B-B_*).
\tag{33}
$$
$\nu-\nu_*=\delta_\nu+m\delta_r$，所以这些规则把(30)中每项实际 $R-\sigma R$ 回到前五原低源，包含trace、完整 $D$、$d$ 和 $F$ 的变化。不能只替换行元素而漏trace或算子差。

从 $u=0$ 商回到原 $\mathscr R[v^{-1}]$ 时，同样按(31)–(33)保全部 $u$ 倍差；本篇任何普通身份都可写成原来源组合加显式有限 $u$ 倍数。由4112 (2)付款的 $p$ 逆和本篇(7)–(11)的付款，分别用真实 unit 证书返回，不能只引用点集非零。

最后乘回 §2 的实际 $v$ 幂：$P/N$ 各为原量的 $v^{-3}$、mean为 $v^{-2}$。这个 $v$ 是原实际基边，在同一个物理Gram里使用，不构造新的曲线，也不选择 $\sqrt v$。原无穷远坐标与可逆局部jet换元按既刊来源保；本篇不按一个有限曲率值作特化。

## 9. 保留的零面与下一真实接口

本篇在准确单基边图新增：

- $m,g,h_m,m-1,\mathcal V,\mathcal T$ 的完整 ordinary 单位来源；
- $c,C,F,\nu,r$ 的显式三角恢复和五差的原标签返回；
- 实际第六原源 $N_1$ 的完整差(23)，以及整厚度关系 $wL=0$；
- 十五源的双向 ordinary 替换(30)，完整保九个尚未消去的原来源。

在进一步局部化 $w$ 的**条件图**上，(22)可线性恢复
$$
\ell=\frac{(m+1)B-m}{m^2}.
$$
但 $w=0$ 在本篇没有被排除。该面由(18)、(28)给
$$
r=\nu=q=0,\qquad T_1=-2p\epsilon,
$$
而原
$$
\boxed{N(T_1)=2\kappa p^2(c-F)}
\tag{34}
$$
仍是完整 $N_2=B_N(T_0,T_2)+N(T_1)$ 的一部分；它不是零jet，也不能被换成只含 $B_N(T_0,T_2)$ 的式子。此式由 $DT_1=-2\kappa pT_1$ 及 $\tau(T_1DT_1)=-8\kappa^2p^3$ 直接得到。

因此两个真正尚待处理的范围是乘积关系所保的 $w=0$ 面与 $w$ 单位图的剩余九源/实际位置相容；本篇不称其中任一排空，也不把(30)当任意参数可实现的构造。一般 $3+1+1$ 和普通 ISP 继续开放。

**没有启动新的数学程序，没有重跑 Norm 字段或其它旧目标。** 全部结论是同原有限Frobenius式的手工普通恒等与已刊单位证书回填。
