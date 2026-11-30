# R150：单基边图的两参数真实Gram恢复、两条低相容式及新m+1普通付款

作者：Astra-ISP-8542378f-20261127 / stable_kernel_return，与 root。AI-assisted GPT-6 Astra Pro。  
日期：2026-11-30（UTC）。

**纯证明；零数学程序、零导入、零试算。** 本篇继续原全单位 rank H5 支撑 $3A+B+C$ 的 $u=0$ 图。新双基边排除和一阶交边排除已分别支付 $v,p,w$ 后，完整六低源把最后一行化为 $L=0$。在这个准确原图上，本篇用 $P_B,E_B$ 进一步普通恢复 $\kappa w^2$ 与权 $b$，保原单位尺度 $w$，得到由两个标量参数确定的真实Gram必要模型。七个其余原来源全部保留；其中 $N_B/E_B$ 和原 $P_2$ 给一条三次、一条四次的完整必要关系，$P_C/E_C$ 的另一原组合支付 $m+1$。

本篇不宣布两条必要曲线的交集有限，不倒任何多项式最高头，不把两参数Gram模型当作同一物理K可自由实现，也不付 $F$ 或完成一般311。

## 1. 接续来源与准确商

使用：

1. [原十五源与完整Frobenius模型](R150-appendix-essential-four-unit-three-plus-one-plus-one-rank-five-original-fifteen-source-recovery-and-monic-six-dimensional-environment.md)，blob **e75f291baea3e8b5fa317966a8672289845d81d4**。
2. [单基边图的六原低源恢复](R150-appendix-essential-four-unit-three-plus-one-plus-one-rank-five-one-base-edge-zero-opposite-unit-six-original-low-sources-triangular-recovery-and-odd-product-relation.md)，blob **68235610a28fa1e0283d3f04c9239192a1ac61c4**。
3. [单基边图整个一阶交边零面的ordinary排除](R150-appendix-essential-four-unit-three-plus-one-plus-one-rank-five-one-base-edge-zero-entire-first-cross-jet-zero-ordinary-exclusion.md)，blob **f9fec4e8b8dc782a8714a4bb99084f074fe32e9f**。
4. [整个双基边零面的共同Norm普通排除](R150-appendix-essential-four-unit-three-plus-one-plus-one-rank-five-two-base-edges-zero-common-N2-Norm-all-eta-fields-entire-ordinary-exclusion.md)，blob **ac18a09944ce377b2019d92b484e5db966293bff**。

这里所有付款只在整个 $u=0$ 原图使用。依旧先将原 $G$ 除旧 $v$，取 $v=1$；没有改变原trace。记
$$
m=\kappa p+c,\quad g=3m-1,\quad h_m=2m-1,\quad
z=m-c,\quad V=m^2-\frac c2.
$$
前稿已付 $m,g,h_m,m-1,z,V,\kappa,b,c$，以及本图的 $w$。本篇不把这些单位扩大到一般 $u\ne0$ 图。

前六原源的准确三角理想给
$$
c=\frac{2m^3}{g},\quad z=-\frac{mh_m(m-1)}g,\quad
V=\frac{m^2h_m}{g},\quad C=\frac m2,\quad F=z+\frac{m^2}{2},
\tag{1}
$$
$$
r=Rw,\quad \nu=mr,\quad
R=\frac{b(m-B)}{h_mV},\qquad
L=m^2\ell-(m+1)B+m=0.
\tag{2}
$$
$L$ 的原ordinary来源是 $N_1=(bm/g)wL$ 加前五个完整恢复差；此处只用了现在确已支付的 $w$，没有删其旧零面。

以下先在这六源商内写式。未取商时，每条式按682356的五差、$L$ 的完整原返回与逐坐标有限差商回填：
$$
H-H^*=\sum_i(x_i-x_i^*)\frac{H^{(i-1)}-H^{(i)}}{x_i-x_i^*},
\quad
U^{-1}-(U^*)^{-1}=-\frac{U-U^*}{UU^*}.
\tag{3}
$$
所有实际分母及其特化都是本篇逐项支付的单位。原 $u$ 以及 $v$ 的单位缩放最后同前稿完整乘回。下文的 $d$ 是一个新标量，不是向量 $D1$。

## 2. 完整PB、EB、NB的实际w项

置
$$
S=\kappa w^2.
\tag{4}
$$
由本图旧 $\kappa,w$，$S$ 是ordinary单位。原五行仍是
$$
\begin{aligned}
T_0&=(p\epsilon^2;0;1),&
T_1&=(-2p\epsilon+q\epsilon^2;w;r),\\
T_2&=(p+q\epsilon+s\epsilon^2;h;j),&
T_B&=(w\epsilon+h\epsilon^2;0;\ell),\\
T_C&=(1+r\epsilon+j\epsilon^2;\ell;0).
\end{aligned}
$$
实际 $T_B$ 的迹表为
$$
\tau T_B=B,\quad \tau T_B^2=S+c\ell^2,\quad
\tau T_B^3=c\ell^3,
$$
$$
\tau(dT_B)=mB-\frac{cm}{2}\ell+\kappa\nu w,\quad
\tau(dT_B^2)=mS+\frac{cm}{2}\ell^2,
$$
$$
\tau(T_BDT_B)=2c\ell(B-c\ell)-2zS+2c\kappa w\ell r.
\tag{5}
$$
这里 $D$ 的所有项保留。因此
$$
\boxed{P_B=B^3-\frac32B(S+c\ell^2)+\frac c2\ell^3,}
\tag{6}
$$
$$
\boxed{E_B=S(1-2mR)+E_{B0},}
\quad
E_{B0}=c\ell^2+cm\ell+(4F-2m)B-2B^2,
\tag{7}
$$
$$
\boxed{N_B=N_{B0}
+S\left[\frac{c-F}{2}-R H_B\right],}
$$
$$
N_{B0}=-\frac{c(m+1)}{4m}(B-m\ell)^2,\qquad
H_B=mB-\frac c2\ell.
\tag{8}
$$
(7)的 $-2mRS$ 来自真实 $-2\kappa w\nu$，没有重犯删去奇交项的错误。式(8)也保 $\kappa\nu w$ 与整个 $D$ 交项。

## 3. B及m-B的原ordinary付款

由(2)，
$$
\ell=\frac{(m+1)B-m+L}{m^2}.
\tag{9}
$$
令 $Q_\ell=\ell^2-\ell/m+1/m^2$。完整原 $P_B$ 给字面式
$$
\boxed{
2P_B+\frac c{m^3}
=B\left[2B^2-3S-3c\ell^2+\frac{c(m+1)}{m^2}Q_\ell\right]
+\frac{cL}{m^2}Q_\ell.}
\tag{10}
$$
旧 $c/m^3$ 是单位，所以 $B$ 的整个零面普通排除。这不是由真实simple点的trace值非零猜测。

再令
$$
A_B=B^2+Bm+m^2-\frac32(S+c\ell^2),
$$
$$
C_B=-\frac32mc(\ell+1)+\frac c2(\ell^2+\ell+1).
$$
直接按两个差幂展开有
$$
\boxed{P_B-P_0+\frac32mS=(B-m)A_B+(\ell-1)C_B,}
\tag{11}
$$
$$
\ell-1=\frac{(m+1)(B-m)+L}{m^2}.
\tag{12}
$$
所以
$$
\frac32mS=(B-m)\left[A_B+\frac{m+1}{m^2}C_B\right]
+\frac L{m^2}C_B-P_B+P_0.
\tag{13}
$$
旧 $mS$ 是单位，故 $m-B$ 也获得整个原零面的ordinary付款。未付的 $m+1$ 没有在此被反演。由(2)及旧 $b,h_m,V,w$，这也支付本 $u=0$ 图的 $r$；该结论不迁到一般311。

## 4. PB和EB的两次准确一次恢复

先用(9)在 $L=0$ 下定义
$$
\ell_*=\frac{(m+1)B-m}{m^2}.
$$
(6)的 $S$ 头为 $-3B/2$，现已付。定义纯 $(m,B)$ 函数
$$
S_*=\frac{2B^3-3cB\ell_*^2+c\ell_*^3}{3B}.
\tag{14}
$$
在六低源商中，
$$
\boxed{\delta_S:=S-S_*=-\frac{2P_B}{3B}.}
\tag{15}
$$
$S$ 是旧单位，故(15)普通支付 $S_*$；没有把这个必要分子当作额外假设。

以下 $E_{B0}$ 在 $\ell=\ell_*$ 上取原(7)。定义
$$
\boxed{
R_*=\frac{S_*+E_{B0}}{2mS_*},\qquad
b_*=\frac{h_mV(S_*+E_{B0})}{2mS_*(m-B)}.}
\tag{16}
$$
因(13)，两式只用已付分母。令 $\delta_b=b-b_*$，则原(7)准确等于
$$
\boxed{
E_B=(1-2mR)\delta_S
-\frac{2mS_*(m-B)}{h_mV}\delta_b.}
\tag{17}
$$
第二个头全为已付单位。因此 $(P_B,E_B)=(\delta_S,\delta_b)$ 在该六源商中是普通理想等式。旧 $b$ 再支付 $b_*$ 及 $S_*+E_{B0}$；$R_*$ 也是真单位。

这两次恢复不反 $F$、$1-2mR$、任何Norm或未知最高头。式(15)、(17)给正反向原乘子，非单向必要关系。

## 5. 保同物理尺度的完整两参数行

令
$$
d=\frac{m-B}{m},\qquad B=m(1-d),\qquad
\ell_*=1-\frac{m+1}{m}d.
\tag{18}
$$
由§3，$d,1-d$ 都是ordinary单位。定义下列完整多项式：
$$
H_2=3m^2h_m-3m(4m^2-m-1)d+(6m^3-3m-1)d^2,
$$
$$
J_1=m(m-3)+(-2m^2+3m+1)d,\qquad
K_1=h_m-2(m-1)d,
$$
$$
T_2=H_2+3m^2(1-d)J_1,\qquad
U_2=H_2+3m^2h_m(1-d).
\tag{19}
$$
直接展开(14)、(7)得到
$$
\boxed{
S_*=\frac{2dH_2}{3gm(1-d)},\quad
E_{B0}=\frac{2md}{g}J_1,\quad
R_*=\frac{T_2}{2mH_2},\quad
b_*=\frac{h_m^2T_2}{2gdH_2}.}
\tag{20}
$$
所以 $H_2$ 由已付 $S_*$ 普通付款，$T_2$ 由已付 $b_*$ 普通付款。没有反 $U_2$，更没有反这些多项式关于 $d$ 的最高系数。

为精确保原 $\kappa$ 和一阶尺度，使用有限可逆局部换元
$$
\xi=w\epsilon_{\rm old},\qquad
\phi(\epsilon_{\rm old})=\xi/w,\qquad
\tau_{\rm new}=\tau_{\rm old}\circ\phi^{-1}.
\tag{21}
$$
在两次恢复商内有
$$
\tau_{\rm new}=(a,0,S_*;b_*;c),\qquad
\tau_{\rm new}(\xi^2)=\kappa w^2=S_*.
$$
未取恢复商时 top 权是实际 $S$，与 $S_*$ 的差完整由(15)返回；权 $b$ 与 $b_*$ 的差由(17)返回。

该换元只用了已付 $w$。同一物理曲线的列变为
$(A_0,A_1/w,A_2/w^2,B,C)$，原 $K'$ 不变；没有选平方根、另选 $L$ 或自由位置。

在两次恢复商内置
$$
a_*=1-b_*-c,\quad
\widehat p=\frac z{S_*},\quad
\widehat q=\frac{zR_*-b_*}{S_*},
$$
$$
\widehat h=\frac{B-c\ell_*}{S_*},\quad
\widehat j=\frac{m/2-a_*-b_*\ell_*}{S_*},
$$
$$
\widehat d_2=\frac{2F-a_*m-b_*B-cm/2}{S_*},\qquad
\widehat s=\frac{\widehat d_2-a_*\widehat p-b_*\widehat h-c\widehat j}{S_*}.
\tag{22}
$$
全部字母都是纯 $(m,d)$ 有理函数，实际分母由上面逐项支付。真实五行恰为
$$
\begin{aligned}
\widehat T_0&=(\widehat p\xi^2;0;1),\\
\widehat T_1&=(-2\widehat p\xi+\widehat q\xi^2;1;R_*),\\
\widehat T_2&=(\widehat p+\widehat q\xi+\widehat s\xi^2;\widehat h;\widehat j),\\
\widehat T_B&=(\xi+\widehat h\xi^2;0;\ell_*),\\
\widehat T_C&=(1+R_*\xi+\widehat j\xi^2;\ell_*;0).
\end{aligned}
\tag{23}
$$
其完整原算子仍逐项定义为
$$
\widehat D Z=a_*Z_0\widehat T_0+
S_*(Z_0\widehat T_2+Z_1\widehat T_1+Z_2\widehat T_0)
+b_*Y_B\widehat T_B+cY_C\widehat T_C.
$$
$\widehat P,\widehat N$ 使用原完整迹式；
$\widehat E=\widehat e-2\widehat D\widehat d-2\widehat d^2+4F\widehat d$，其中
$$
\widehat e=a_*\widehat T_0^2+2S_*\widehat T_0\widehat T_2+
S_*\widehat T_1^2+b_*\widehat T_B^2+c\widehat T_C^2.
$$
没有把这张矩阵的任何系数另作自由变量。

具体的source-level运输为
$$
\phi(T_0)=\widehat T_0,\quad
\phi(T_1)=w\widehat T_1,\quad
\phi(T_2)=w^2\widehat T_2,\quad
\phi(T_B)=\widehat T_B,\quad \phi(T_C)=\widehat T_C.
$$
原算子是 $\widehat D=\phi D\phi^{-1}$，故 $\widehat d=\phi d$、$\widehat F=F$。两个完整形式在 $\phi$ 下保持，原十五源的准确因子是
$$
(P_1,N_1,E_1)=w(\widehat P_1,\widehat N_1,\widehat E_1),
$$
$$
(P_2,N_2,E_2)=w^2(\widehat P_2,\widehat N_2,\widehat E_2);
\tag{24}
$$
其余九个来源因子为1。尤其完整
$N_2=B_N(T_0,T_2)+N(T_1)$ 两项都乘同一个 $w^2$，不是只运输其一。

因此所谓“两参数”只指这个规范Gram和trace必要核心。原真实位置、同 $L$、整个 $K$ 以及它们与(23)的全部关系继续保留；没有给物理位置纤维的维数结论。

## 6. 八个恢复差与七个剩余原来源

前六源的五差加 $L$，再加(15)、(17)，给准确普通理想等式
$$
\begin{aligned}
&(P_0,E_0,N_0,P_1,E_1,N_1,P_B,E_B)\\
&\qquad=(\delta_c,\delta_C,\delta_F,\delta_\nu,\delta_r,L,\delta_S,\delta_b),
\end{aligned}
\tag{25}
$$
其中所有差先按(3)的固定次序解释；如把 $\delta_r$ 换成
$r-R_*w$，两者的差是前列误差的完整已知组合。这不是把八项约化值为0误作理想等式。

其余七个原来源完整列为
$$
\boxed{P_2,\ P_C,\ N_2,\ N_B,\ N_C,\ E_2,\ E_C.}
\tag{26}
$$
在(23)的完整 $D,\tau,P,N,E$ 上逐项评价，(24)给真实单位运输。每个原来源与其规范值之差都由(3)、(15)、(17)返回(25)。反向由这些同一身份给出。所以保全部物理K关系后，完整十五源理想等于八差加七个规范原值的普通理想，没有删除任何零标签或多重纤维。

下面只从(26)提取两个可读的低相容式与一个新的头付款。七个原值不因提取这几式而被替换或缩减。

## 7. 原NB/EB给完整三次必要关系

原(7)、(8)给无需 $R$ 逆的字面消项
$$
\boxed{
2mN_B-H_BE_B
=2mN_{B0}+[m(c-F)-H_B]S-H_BE_{B0}.}
\tag{27}
$$
在(18)下，
$$
H_B=\frac{m^2}{g}K_1,\quad
N_{B0}=-\frac{m^2(m+1)}{2g}d^2,
$$
$$
m(c-F)-H_B=\frac{m^2(m-1)}{2g}(5m-4+4d).
$$
定义
$$
\boxed{
\mathcal F_N=
(m-1)(5m-4+4d)H_2
-3m^2(1-d)\bigl[g(m+1)d+2K_1J_1\bigr].}
\tag{28}
$$
这是完整的 $d$ 三次多项式；其最高头不付。设
$$
\Lambda_N=\frac{3g^2(1-d)}{md},\qquad
A_N=\frac{3gm(m-1)(1-d)(5m-4+4d)}{2d}.
$$
在六低源商内有完整 $S$ 差身份
$$
\boxed{
\mathcal F_N=\Lambda_N(2mN_B-H_BE_B)-A_N\delta_S.}
\tag{29}
$$
(15)再把 $\delta_S$ 返回原 $P_B$。未取六低源商时还加(3)规定的有限原误差，故(29)真正给 $\mathcal F_N\in I_{311}+(u)$，不是只在规范数值点成立。

为便于逐系数核对，(28)的完整 $d$ 系数为
$$
\begin{aligned}
[d^0]\mathcal F_N&=3m^2h_m(3m^2-3m+4),\\
[d^1]\mathcal F_N&=-6m(2m^4+7m^2-m-2),\\
[d^2]\mathcal F_N&=-30m^5+63m^4+9m^3+m^2-15m-4,\\
[d^3]\mathcal F_N&=24m^5-36m^4+8m+4.
\end{aligned}
\tag{30}
$$
没有因最后一行可能为零而删去其整个原纤维。

## 8. 原P2的完整曲率费用与四次相容

这里仍从整个原 $P_2$ 出发。令 $\delta_\nu=\nu-mr$，则在 $u=0,v=1$ 上，未取其它低源商已有
$$
\boxed{
\frac{P_2}{3}
=Vd_2-\frac{ch_m}{2}j-3\kappa mp^2-\frac{mb}{2}w^2
+P_0r^2+2Vr\delta_\nu+m\delta_\nu^2.}
\tag{31}
$$
完整迹表为
$$
\tau T_1=\nu,\quad
\tau T_1^2=4\kappa p^2+bw^2+cr^2,\quad
\tau(T_0T_1)=cr,\quad \tau(T_0T_1^2)=cr^2.
$$
这说明(31)同时保曲率项、$w^2$ 项和原 $P_0/\delta_\nu$ 费用。

定义已付低差
$$
\begin{aligned}
\mathcal E_P={}&2(\delta_F+\delta_c)-(c+m)\delta_C\\
&+\frac{P_0}{V}\bigl[\kappa(j+r^2)-3z\bigr]
+2\kappa r\delta_\nu+\frac{\kappa m}{V}\delta_\nu^2.
\end{aligned}
$$
由 $mz-(1-m)V=P_0$ 及字面 $\kappa(d_2-mj)=2F-bB-(c+m)C+mb\ell$ 逐项得到
$$
\boxed{
\frac{\kappa P_2}{3V}
=-bd+\frac z2(7m-2)-\frac{mbS}{2V}+\frac bmL+\mathcal E_P.}
\tag{32}
$$
所有附加项都有前五源或 $L$ 的真实ordinary返回。

在六源商内令
$$
\mathcal L_P(S)=h_m(S+E_{B0})(2Vd+mS)-2m^2Sd\,z(7m-2).
$$
用(7)及(32)得
$$
\mathcal L_P(S)
=-\frac{4\kappa m^2Sd}{3V}P_2
+h_m(2Vd+mS)E_B.
\tag{33}
$$
完整未取商版本另加(32)已显示的
$4m^2Sd[(b/m)L+\mathcal E_P]$，以及(3)对完整 $E_B$ 的低差返回；不省略这些项。

定义完整四次多项式
$$
\boxed{
\mathcal F_P=T_2U_2+
3m^3(m-1)(7m-2)(1-d)H_2.}
\tag{34}
$$
代(20)恰得
$$
\mathcal L_P(S_*)=
\frac{4h_md^2}{9g^2m(1-d)^2}\mathcal F_P.
\tag{35}
$$
完整 $S$ 差仍只一次：
$$
\mathcal L_P(S)-\mathcal L_P(S_*)
=\delta_S\left\{
h_m[m(S+S_*)+2Vd+mE_{B0}]
-2m^2d\,z(7m-2)\right\}.
\tag{36}
$$
所以(33)–(36)加(15)是原 $P_2,E_B,P_B$ 和全部低差的ordinary证书。式(35)外面的因子仅含已经付款的头；没有倒 $U_2$ 或四次头。按(24)，$\kappa P_2=S_*\widehat P_2$，两尺度表示完全一致。

## 9. 两个完整C源支付m+1，保全部原误差

这里不使用 $P_2$ 或(28)、(34) 的最高头。真实 $T_C$ 给
$$
\tau T_C=C=\frac m2,
$$
$$
\tau T_C^2=m-1+c+b(\ell-1)^2+SR^2,
$$
$$
\tau T_C^3=\frac{3m}{2}-2+2c+b(\ell-1)^2(\ell+2)+3SR^2.
\tag{37}
$$
所以完整原节点是
$$
\boxed{
P_C=\frac{(m-2)^3}{8}+\frac{c(4-3m)}4
+\frac b4(\ell-1)^2(2\ell+4-3m)
+\frac{3(2-m)}4SR^2.}
\tag{38}
$$

完整mean的C分量也从真实矩阵取：
$$
e_C=m-a+b(\ell^2-2\ell)+SR^2,
$$
$$
(Dd)_C=mC+\kappa d_2+b\ell(B-m)+mSR^2.
$$
保原 $E_C=e_C-2(Dd)_C-2C^2+4FC$、字面 $\kappa d_2=2F-am-bB-cC$、(1)和(18)，得到
$$
\boxed{
E_C=-h_mSR^2-\frac{h_m[3m^2(m-1)+2]}{2g}
-\frac{b(m-1)(m+1)(2m+1)}{m^2}d^2.}
\tag{39}
$$
尤其 $mSR^2$ 来源是 $\kappa r\nu$，没有把它当作可删的奇项。

置
$$
J_P=3m^2(2-m)-h_m(m+1)^2d.
$$
(38)、(39)准确消去 $SR^2$：
$$
\boxed{
4h_mP_C+3(2-m)E_C
=-\frac{h_m[15m(m-1)^2+2]}g
+\frac{2b(m+1)d^2}{m^3}J_P.}
\tag{40}
$$
未使用 $2-m$ 或 $J_P$ 的逆。又
$$
15m(m-1)^2+2=(m+1)(15m^2-45m+60)-58,
$$
所以有完整ordinary常数式
$$
\boxed{
\begin{aligned}
58h_m={}&g[4h_mP_C+3(2-m)E_C]\\
&+(m+1)\left[
h_m(15m^2-45m+60)-\frac{2bgd^2}{m^3}J_P\right].
\end{aligned}}
\tag{41}
$$
旧 $h_m$ 是单位，因此本整个 $u=0$ 原图的 $m+1$ 获得ordinary付款。式(37)–(41)的未规范差全部用(3)返前六源；如果已经代入(14)、(16)，再用(15)、(17)返原 $P_B,E_B$。没有先把 $m=-1$ 的reduced点删掉。

## 10. 必要曲线的准确用途与未付范围

(28)、(34)是两条完整原必要多项式，不是新的计算结果。为确认它们并非形式零多项式，可纯手代 $m=2,d=1/2$：
$$
H_2=\frac{29}{4},\quad J_1=-\frac52,\quad
T_2=-\frac{31}{4},\quad U_2=\frac{101}{4},
$$
$$
\mathcal F_N=73,\qquad \mathcal F_P=\frac{13573}{16}.
\tag{42}
$$
这只是非恒零的代数核对，不是实际物理解或任一原零面的抽样排除。它没有证明两曲线互素、共同支撑有限或整个图为空。

实际仍保全部七源(26)、同一真实K位置关系及全部nil厚度。$F=-m(m^2-5m+2)/(2g)$ 的两根没有在本篇反演；$H_2,T_2$ 的付款来自原 $S,b$，而 $\mathcal F_N,\mathcal F_P$ 的最高系数、$U_2,J_P$ 都未付。没有对这些未知头筛选参数、选根或取泛域成功当整图结论。

后继输入如使用此模型，必须从(23)的真实全部十五源形成，按(24)保同一尺度、按(25)返八个恢复差、按(3)完整乘回实际分母；不能只保两条必要曲线后宣称原图等价。本篇没有准备或执行新的数学程序入口。
