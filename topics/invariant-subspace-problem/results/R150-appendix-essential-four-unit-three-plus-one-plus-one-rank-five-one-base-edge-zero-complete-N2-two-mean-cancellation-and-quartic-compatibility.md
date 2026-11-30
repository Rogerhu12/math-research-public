# R150：单基边两参数图的完整N2迹、两mean消项与第三条真四次相容式

作者：Astra-ISP-8542378f-20261127 / stable_kernel_return，与 root。  
日期：2026-11-30（UTC）。

**纯证明；零数学程序、零导入、零AST、零pilot。**
本篇在整个原311的 $u=0$ 已付单位图上，使用此前尚未展开的完整
$N_2=B_N(T_0,T_2)+N(T_1)$。原 $P_2,E_C,E_B$ 的有限组合
先消去曲率二次和odd平方项；再与已刊原 $\mathcal F_P$ 作一个
没有未知首项逆的普通减法，得到完整 $d$ 次数至多4的新必要式。

成稿时，七个原来源的FIRST尚待首次执行；当前4128已完整成功返回，
本篇不替代其原来源、不重播该程序，也不新增计算目标。
不宣称三条必要式代数独立、其共同支撑为空，或一般311完成。

## 1. 原范围与不变来源

使用完整两参数稿：

[单基边两参数真实Gram恢复与原相容式](R150-appendix-essential-four-unit-three-plus-one-plus-one-rank-five-one-base-edge-zero-two-parameter-actual-Gram-recovery-and-original-compatibilities.md)，
canonical **e007d9a24923f6bd091dd51e45236dcc842f8c02**。

以及其完整六低源前置稿：

[六原低源三角恢复](R150-appendix-essential-four-unit-three-plus-one-plus-one-rank-five-one-base-edge-zero-opposite-unit-six-original-low-sources-triangular-recovery-and-odd-product-relation.md)，
**68235610a28fa1e0283d3f04c9239192a1ac61c4**。

本图的 $v,p,w$ 已由各自整个厚零面的原ordinary排除付款。
记
$$
g=3m-1,\quad h_m=2m-1,\quad d=(m-B)/m,\quad
S=\kappa w^2,\quad R=r/w.
\tag{1}
$$
这里 $h_m$ 是标量，$h_{\rm G}$ 才是原Gram的 $A_2B$ 系数。
$S$ 保旧top权和同一真实一阶尺度，不置旧 $\kappa$ 为1。

先在六低源加 $L=0$ 的准确恢复商内记
$$
c=\frac{2m^3}{g},\quad z=-\frac{mh_m(m-1)}g,\quad
V=\frac{m^2h_m}{g},\quad F=z+\frac{m^2}{2},\quad C=m/2,
$$
$$
B=m(1-d),\quad
\ell=1-\frac{m+1}{m}d,\quad
\nu=mr,\quad
R=\frac{bm d}{h_mV}.
\tag{2}
$$
因此
$$
b=\frac{m h_m^2}{gd}R.
\tag{3}
$$
这里只倒已付 $m,g,h_m,m-1,d$。
$\ell,F$ 和任何最高头均不反。

所有恢复商外的原费用在§7以固定有限差商完整回填。
没有把取商后相等误当未取商的字面式。

## 2. 真五行与N2的完整原迹

五行仍是
$$
\begin{aligned}
T_0&=(p\epsilon^2;0;1),\\
T_1&=(-2p\epsilon+q\epsilon^2;w;r),\\
T_2&=(p+q\epsilon+s\epsilon^2;h_{\rm G};j),\\
T_B&=(w\epsilon+h_{\rm G}\epsilon^2;0;\ell),\\
T_C&=(1+r\epsilon+j\epsilon^2;\ell;0),
\end{aligned}
$$
trace为 $\tau=(a,0,\kappa;b;c)$，$a=1-b-c$，
$$
\boldsymbol d=D1=(m+\nu\epsilon+d_2\epsilon^2;B;C).
$$
完整原算子为
$$
DX=aX_0T_0+\kappa(X_0T_2+X_1T_1+X_2T_0)
+bY_BT_B+cY_CT_C.
\tag{4}
$$

以下迹由(4)直接相乘，尚未丢弃 $N(T_1)$：
$$
\begin{aligned}
\tau((\boldsymbol d-F)T_0T_2)
 &=\kappa(m-F)p^2+c(C-F)j,\\
\frac12\tau((\boldsymbol d-F)T_1^2)
 &=2\kappa(m-F)p^2+\frac b2(B-F)w^2+\frac c2(C-F)r^2,\\
\tau(\boldsymbol dT_0)&=mz+cC,\\
\tau(\boldsymbol dT_2)
 &=(m+z)d_2+\kappa\nu q+b(B-m)h_{\rm G}+c(C-m)j,\\
\tau(\boldsymbol dT_1)
 &=(m-2z)\nu+b(B-m)w+c(C-m)r.
\end{aligned}
\tag{5}
$$
两个完整D交项是
$$
\begin{aligned}
\tau(T_0DT_2)
={}&cd_2+bc(\ell-1)h_{\rm G}+c(2z-c)j
+\kappa cqr+\kappa^2p^3,\\
\tau(T_1DT_1)
={}&2\kappa cqr-8\kappa^2p^3
-4zbw^2-4zcr^2+2bcwr\ell.
\end{aligned}
\tag{6}
$$
这些式只用原乘法及 $z=\kappa p$，不是新自由节点表。

原定义
$$
N(X)=\frac12\tau((\boldsymbol d-F)X^2)
-\tau X\,\tau(\boldsymbol dX)+F(\tau X)^2+\frac14\tau(XDX)
$$
给
$$
\begin{aligned}
N_2={}&
\tau((\boldsymbol d-F)T_0T_2)
-m\tau(\boldsymbol dT_2)-d_2\tau(\boldsymbol dT_0)
+2Fmd_2+\frac12\tau(T_0DT_2)\\
&+\frac12\tau((\boldsymbol d-F)T_1^2)
-\nu\tau(\boldsymbol dT_1)+F\nu^2+\frac14\tau(T_1DT_1).
\end{aligned}
\tag{7}
$$
因此两项 $B_N(T_0,T_2)$ 与 $N(T_1)$ 全部保留。

## 3. 与真实P2的曲率消项

令
$$
\mathcal J=\frac{m^3h_m^2(m-1)}{g^2}.
\tag{8}
$$
它只含已付因子，故在本图为ordinary单位。

在准确六低源及 $L=0$ 商中，已刊完整 $P_2$ 为
$$
\frac{P_2}{3}
=Vd_2-\frac{ch_m}{2}j-3\kappa mp^2-\frac{mb}{2}w^2.
\tag{9}
$$
未取商的 $P_0r^2,\delta_\nu,\delta_\nu^2$ 等项沿e007(31)完整保留，
不在本篇默删；见§7。

将(5)–(7)代入并用(2)，逐项相减得到
$$
\boxed{
\begin{aligned}
N_2-\frac{m-1}{3}P_2
={}&\mathcal J(j-r^2)
+\frac{2bm(m-1)(m-B)}g\,h_{\rm G}\\
&+\frac{3\kappa p^2}{2}(m^2-3z)
+\frac b2\left(\frac{m^2}{2}-m+B-3z\right)w^2\\
&+b\left(2m^2-mB-c+\frac c2\ell\right)wr .
\end{aligned}}
\tag{10}
$$

为看清两个关键系数：$N_2$ 的 $d_2$ 系数是 $(m-1)V$，
恰被(9)消去；相减后的 $j$ 系数为
$$
\frac c2\{z+(m-1)h_m\}
=\frac{m^3h_m^2(m-1)}{g^2}=\mathcal J.
$$
相减后的 $r^2$ 系数是
$$
VF+m^2z-m^3+\frac{cm^2}{2}+\frac{cm}{4}
=-\mathcal J.
$$
最后一个等号的完整清分母式为
$$
g^2(2m^4+4m^3-7cm^2-cm+2c^2)
=-4m^3h_m^2(m-1),
$$
在 $c=2m^3/g$ 下字面成立。
曲率项 $p^2$ 和两个实际odd交项仍显示在(10)中。

## 4. 与两条完整mean的无新头一次消项

置
$$
P_c=15m^2-19m+6,\quad
Z_c=3m^2(m-1)+2,
$$
$$
\begin{aligned}
\mathsf C&=\frac{31m^3-54m^2+32m-7}{2g},\\
\mathsf A&=h_m+\frac{2m(2m^2-m+1)}g\,d,\\
\mathsf B&=\frac{P_c-2gd}{4m(m-1)d},\\
\mathsf K&=1+\frac{h_m}{(m-1)d},\\
Z_0&=\frac{Z_c}{2g},\\
Z_1&=\frac{h_m(m-1)(m+1)(2m+1)}{gm}\,d.
\end{aligned}
\tag{11}
$$
所有分母仅旧 $g,m,m-1,d$。

由
$$
\kappa j=m/2-1+c+b(1-\ell),\quad
\kappa h_{\rm G}=B-c\ell,\quad
\kappa p=z,\quad
\kappa r^2=SR^2
$$
以及(3)，(10)准确化为
$$
\boxed{
\mathcal Q:=\frac{\kappa}{\mathcal J}
\left(N_2-\frac{m-1}{3}P_2\right)
=\mathsf C+(\mathsf A+S\mathsf B)R+\mathsf KSR^2.}
\tag{12}
$$
这里的 $\kappa N_2$ 在 $\xi=w\epsilon$ 下成为
$S\widehat N_2$，故没有遗失真实尺度。

已刊原 $E_C,E_B$ 的完整同商表达式为
$$
\frac{E_C}{h_m}=-SR^2-Z_0-Z_1R,\qquad
E_B=S(1-2mR)+E_{B0},
$$
$$
E_{B0}=\frac{2md}{g}J_1.
\tag{13}
$$
因此字面有
$$
\boxed{
\mathcal Q+\frac{\mathsf K}{h_m}E_C+
\frac{\mathsf B}{2m}E_B
=\mathsf C-\mathsf KZ_0+
(\mathsf A-\mathsf KZ_1)R+
\frac{\mathsf B}{2m}(S+E_{B0}).}
\tag{14}
$$
$SR^2$ 和 $SR$ 分别消去，没有除 $\mathsf A-\mathsf KZ_1$、
$\mathsf B$、$E_B$ 的头或 $F$。

## 5. 实际两次恢复与完整六次清算

继续使用e007原
$$
S_*=\frac{2dH_2}{3gm(1-d)},\qquad
R_*=\frac{T_2}{2mH_2},\qquad
b_*=\frac{h_m^2T_2}{2gdH_2},
\tag{15}
$$
其中 $H_2,J_1,T_2,U_2$ 都沿该文完整定义，
$T_2$ 在本节是标量多项式，不是原行。

令
$$
C_c=28m^3-51m^2+32m-9,
$$
$$
A_c=h_m(1-m^2-4m^3)+(-2m^3+7m^2-1)d.
\tag{16}
$$
直接有
$$
\mathsf C-Z_0=\frac{C_c}{2g},\qquad
\mathsf A-\mathsf KZ_1=\frac{A_c}{gm},
$$
$$
S_*+E_{B0}=\frac{2dT_2}{3gm(1-d)}.
\tag{17}
$$

取已付完整清算因子
$$
\mathscr D=12gm^3(m-1)d(1-d)H_2.
$$
定义整个多项式
$$
\boxed{
\begin{aligned}
\mathcal F_2={}&
6m^3(1-d)H_2\{(m-1)dC_c-h_mZ_c\}\\
&+6m(m-1)d(1-d)A_cT_2\\
&+dH_2(P_c-2gd)T_2 .
\end{aligned}}
\tag{18}
$$
由(14)–(17)有
$$
\mathcal F_2
=\mathscr D\left[
\mathsf C-\mathsf KZ_0+
(\mathsf A-\mathsf KZ_1)R_*+
\frac{\mathsf B}{2m}(S_*+E_{B0})\right].
\tag{19}
$$
没有约掉任何未知 $m$ 或 $d$ 因子。

两次恢复差精确保为
$$
\delta_S=S-S_*,\quad \delta_b=b-b_*,
\quad R-R_*=\frac{md}{h_mV}\delta_b.
$$
所以在六低源商内，
$$
\boxed{
\begin{aligned}
\mathcal F_2=\mathscr D\bigg[
&\frac{\kappa}{\mathcal J}\left(N_2-\frac{m-1}{3}P_2\right)
+\frac{\mathsf K}{h_m}E_C+\frac{\mathsf B}{2m}E_B\\
&-(\mathsf A-\mathsf KZ_1)\frac{md}{h_mV}\delta_b
-\frac{\mathsf B}{2m}\delta_S\bigg].
\end{aligned}}
\tag{20}
$$
$\delta_S,\delta_b$ 的完整原 $P_B,E_B$ 付款已刊，不是新的未知成员。

## 6. 借已付1-d降至真四次

e007的原相容式为
$$
\mathcal F_P=T_2U_2+
3m^3(m-1)(7m-2)(1-d)H_2,
\quad
U_2=H_2+3m^2h_m(1-d).
\tag{21}
$$
定义
$$
\boxed{
\begin{aligned}
\mathcal G_2={}&
m^2H_2\left[
(m-1)d\{2C_c-(7m-2)(P_c-2gd)\}
-2h_mZ_c\right]\\
&+dT_2\left[2(m-1)A_c-mh_m(P_c-2gd)\right].
\end{aligned}}
\tag{22}
$$
它是完整 $\mathbb Z[m,d]$ 多项式，$\deg_d\mathcal G_2\le4$。
不用展开最高系数即可逐因子核出字面身份
$$
\boxed{
\mathcal F_2-d(P_c-2gd)\mathcal F_P
=3m(1-d)\mathcal G_2.}
\tag{23}
$$
证明只需在(18)最后项使用
$$
H_2T_2=\mathcal F_P-
3m^2h_m(1-d)T_2
-3m^3(m-1)(7m-2)(1-d)H_2,
$$
其余项共同含 $(1-d)$，再收相同的 $H_2,T_2$ 项即可。

$3m(1-d)$ 已由原ordinary来源支付。因此(20)、(23)
及已刊 $\mathcal F_P$ 返回真正给
$$
\boxed{\mathcal G_2\in I_{311}+(u)}
\tag{24}
$$
在同一准确原单位环中成立。
没有把某个四次头或 $A_c$ 反演，也没有只看约化零点。

## 7. 未取恢复商的全部原费用

固定六源替换 $\sigma_6$ 与e007一致：
先 $c,C,F,r,\nu$，再 $\ell$，然后按完整trace及原Gram字面式恢复
$p,q,h_{\rm G},j,d_2,s$。保原 $\kappa,b,m,B,w$，不变物理K。

本节未取商回填时，所有恢复系数中的 $V$ 固定指
$$
V_*:=\frac{m^2h_m}{g},\qquad
R_6:=\sigma_6(r/w)=\frac{bmd}{h_mV_*}.
$$
特别是(20)的未取商版本使用 $V_*$，而不是未恢复的 $m^2-c/2$。
(15)的 $S_*,b_*$ 始终取同一 $\sigma_6$ 后固定的 $m,B,d$ 表达式；
因此 $\delta_S=\sigma_6S-S_*=S-S_*$、
$\delta_b=\sigma_6b-b_*=b-b_*$。这里 $R_6$ 与未恢复的 $r/w$ 明确区分。

对任何本篇实际有限表达式 $H$ 定义
$$
\mathcal E_{\sigma_6}(H)=H-\sigma_6H.
\tag{25}
$$
每个差按固定坐标的有限差幂、乘积差及实际逆差展开：
$$
X^n-Y^n=(X-Y)\sum_{i=0}^{n-1}X^{n-1-i}Y^i,
$$
$$
AB-A_*B_*=(A-A_*)B+A_*(B-B_*),
$$
$$
\frac A U-\frac{A_*}{U_*}
=\frac{U_*(A-A_*)-A_*(U-U_*)}{UU_*}.
\tag{26}
$$
全部 $U,U_*$ 都由同原已付支持控制。
这些是完整有限乘子定义，不只是一句“模低源为零”。

特别令未取商的实际原组合
$$
\mathscr R_{\rm raw}=
\frac{\kappa}{\mathcal J}\left(N_2-\frac{m-1}{3}P_2\right)
+\frac{\mathsf K}{h_m}E_C+\frac{\mathsf B}{2m}E_B.
$$
则(20)的未取商版本是：在其方括号中将前三原项换成
$$
\mathscr R_{\rm raw}-\mathcal E_{\sigma_6}(\mathscr R_{\rm raw}).
\tag{27}
$$
这显式包括真实 $N_2$ 的trace、D、F以及真 $T_1$ 平方的全部变化，
也包括e007原 $P_2$ 的 $P_0r^2,\delta_\nu,\delta_\nu^2$ 费用。

同时
$$
\delta_S=-\frac{2\,\sigma_6P_B}{3B},
$$
$$
\sigma_6E_B=(1-2mR_6)\delta_S
-\frac{2mS_*(m-B)}{h_mV_*}\delta_b,
\qquad R_6=\sigma_6R=\frac{bmd}{h_mV_*}.
\tag{28}
$$
每个 $\sigma_6P_B,\sigma_6E_B$ 以原值减(25)返回。
因此(20)、(23)中的每个误差都具有确定的原十五标签乘子。
$\mathcal F_P$ 的原回填则精确继承e007(31)–(36)，不重写成无曲率版本。

最后 $\xi=w\epsilon$ 给
$\kappa P_2=S\widehat P_2$、$\kappa N_2=S\widehat N_2$，
其余mean的真实因子依e007(24)；$v_{\rm old}$ 的统一三次/二次尺度、
原 $u$ 倍差及各已付款逆按同一有限幂差返回。
所有位置关系、同一原K和未规范尺度继续保留。

## 8. 结论的精确界限

本篇新内容是完整原 $N_2$ 进入一个只用已付分母的低相容式，
以及真六次式到四次式的字面普通降次。
它没有证明 $\mathcal G_2$ 与 $\mathcal F_N,\mathcal F_P$ 独立，
没有反某个行列式或把三条必要式直接宣布成单位理想。

成稿时，全十五/固定七源FIRST保持原冻结字节、原顺序、原单一目标。
当前4128唯一数学调用已完整成功返回必要 $C_{40}$，尚未排空整个 $u=0$ 图。
本篇不向该已完成程序增加公式、支持、目标或试运行，也不重播它；
原 $N_2$ 在其实际包中从完整Frobenius算子直接形成。

没有数学程序或新有限域计算。
