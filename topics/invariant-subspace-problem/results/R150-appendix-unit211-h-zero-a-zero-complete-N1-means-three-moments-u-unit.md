# unit211 的 a=h=0 图：完整均值、dual N1 与原三矩排除 u=0

日期：2026-11-29（UTC）。会话：Astra-ISP-8542378f-20261127。

**状态：完整纯证明；没有数学执行。** 本篇处理当前真实 simple-$B$ 分歧、$a=h=0$、原 $t$ 单位图中的
$$
u=bp+cq=0.
$$
这是当前同点的基点 trace，不移用过去 W、Phi 或其他同名 $u=0$ 分支的结果。证明从完整原 $N_1$、四条真实 mean 与原三矩，给两个固定 QQ 一元多项式的普通来源；短手算模五链只用来证明固定整数系数矩阵的行列式非零，最终用其普遍 adjugate 在 QQ 原理想返回 $1$。没有把模五空性直接提升成特征零空性。

新结论是当前整面排除与 $u$ 单位，不是整个 $a=h=0$ 图为空。所有非约化厚度、原 $P_C,N_C,N(V)$ 及真实位置继续保留。

## 1. 同一原图及尺度

使用
[原 U 值层](R150-appendix-essential-four-unit-two-plus-one-plus-one-original-U-value-atlas.md)、
[真实 simple-B 的 A1、t 单位](R150-appendix-unit211-special-simple-activity-cusp-original-A1-t-units-and-double-value-layer.md)
及
[完整 PB/NB/EB 原稿](R150-appendix-unit211-h-zero-a-zero-original-NB-PB-mean-joint-head-unit-and-two-quadratic-model.md)
的同一点。原 trace、Gram 与记号为
$$
\tau(v)=v_1+bv_B+cv_C,\quad b+c=1,\quad a=h=0,
$$
$$
G=\begin{pmatrix}
0&0&p&q\\0&A_1&r&s\\p&r&0&t\\q&s&t&0
\end{pmatrix},\quad
g_0=(0,0,p,q),\quad g_1=(0,A_1,r,s),
$$
$$
B=bc,\quad d=c-b,\quad \Delta=p-q,\quad
u=bp+cq,\quad T_0=B\Delta^2-u^2,\quad
2P_0=Bd\Delta^3.
\tag{1}
$$
原 $b,c,\Delta,P_0,t$ 单位支付 $d$ 单位。

本篇用旧 $\Delta$ 作统一齐次规范：全部 Gram 坐标除以 $\Delta$，mean 除以 $\Delta^2$，原 $N/P$ 值和 dual jet 除以 $\Delta^3$；$\lambda,w,k$ 不变。以下仍用原字母表示规范坐标，故
$$
\Delta=1,\qquad u=0,\qquad p=c,\quad q=-b,\quad T_0=B.
\tag{2}
$$
本篇不反 $u$，也不反 $A_1,L,\Theta_B,J_B$ 或未付多项式头。最后乘回旧 $\Delta$ 正幂即回原尺度。

完整原多项式为
$$
P(v)=\frac12\{\tau(v^3)-3\tau(v)\tau(v^2)+2\tau(v)^3\},
$$
$$
N(v)=\frac12\tau((\mathbf d-f\mathbf1)v^2)
-\tau(v)\tau(\mathbf d v)+f\tau(v)^2
+\frac14\tau(vD_Gv),\quad
\mathbf d=D_G\mathbf1,\quad 2f=\tau(\mathbf d).
\tag{3}
$$
写
$$
F_N=N(g_0)-\lambda P_0,\quad
F_P=P_1-3wP_0,\quad
F_1=N_1-2\lambda wP_0,
$$
$$
P_1=[z]P(g_0+zg_1),\quad
N_1=N(g_0+g_1)-N(g_0)-N(g_1).
\tag{4}
$$
三矩仍严格是
$$
M_1=w+ck-\lambda,\quad
M_2=2w+ck^2-2\lambda^2,\quad
M_3=3w+ck^3-4\lambda^3.
\tag{5}
$$

## 2. E0、N0、P1 的完整恢复

定义
$$
z=r-s,\qquad H=ps-qr=br+cs,\qquad
r=cz+H,\quad s=-bz+H.
\tag{6}
$$
$H$ 是原配对行列式，不是自由变量。令
$$
\ell=1-2\lambda,\qquad y=dt.
$$
$y$ 是旧 $d,t$ 的单位；本篇从不反 $\ell$。

在 (2) 内，完整基点 mean 为
$$
\boxed{E_0=B(1-2z-2dt).}
\tag{7}
$$
而真 $N_0,P_1$ 身份给
$$
4F_N=-BA_1+2Bd(z+dt-\lambda),
$$
$$
F_P=3(z-w)P_0-\frac32BA_1.
\tag{8}
$$
因此同一原商准确恢复
$$
\boxed{
z=\frac12-y,\qquad A_1=d\ell,\qquad
w=\frac12-y-\ell.
}
\tag{9}
$$
各差的原来源可逐一显示：
$$
z-\left(\frac12-y\right)=-\frac{E_0}{2B},
$$
$$
R_A:=A_1-d\ell=-\frac{4F_N+dE_0}{B},
$$
$$
w-\left(\frac12-y-\ell\right)
=-\frac{E_0}{2B}-\frac{R_A}{d}-\frac{F_P}{3P_0}.
\tag{10}
$$
全部分母是原旧单位，没有使用 $u^{-1}$。

## 3. 完整 dual N1 的新增普通条件

对原二次核记
$$
\mathcal B_N(v,v')=N(v+v')-N(v)-N(v').
$$
令 $\epsilon=(0,1,0,0)$、$e=e_B+e_C$。真代数直接给
$$
\mathcal B_N(g_0,\epsilon)=E_0/2,\qquad
\mathcal B_N(g_0,e)=(uA_1+Bd\Delta t)/2.
$$
由于
$$
g_1=A_1\epsilon+\frac{r-s}{\Delta}g_0+\frac{ps-qr}{\Delta}e,
$$
并且
$$
P_1=3\frac{r-s}{\Delta}P_0-\frac32T_0A_1,
$$
有完整未取 $u$ 商的普通身份
$$
\begin{aligned}
&2\Delta F_1-4(r-s)F_N
-\frac{4\lambda\Delta}{3}F_P-A_1\Delta E_0\\
&\hspace{1cm}
=2\lambda T_0A_1\Delta+(ps-qr)(uA_1+Bd\Delta t).
\end{aligned}
\tag{11}
$$
这只用完整 $N_1$，不是 $N(g_1)$ 的简单值条件。

在 (2) 中，记 (11) 左端为 $R_N$。式 (9) 给
$$
R_N=Bd\{Ht-\ell(\ell-1)\}+2\lambda B R_A.
$$
故
$$
\boxed{
R_H:=Ht-\ell(\ell-1)
=\frac{R_N-2\lambda B R_A}{Bd}.
}
\tag{12}
$$
这是本篇真正加入的原 $N_1$ 来源。使用 $y=dt$ 旧单位，可以精确恢复
$$
H=\frac{d\ell(\ell-1)}y,\qquad
H-\frac{d\ell(\ell-1)}y=\frac{dR_H}{y}.
\tag{13}
$$
没有反 $H,\ell$ 或 $\ell-1$。

## 4. 全部三条 true mean 的普通系数

先只在 (7) 的恢复 $z+dt=1/2$ 中计算，保持 $A_1,H$ 未消元。写
$$
m=d_B=H+c(z+t),\quad
n=d_C=H+b(t-z),\quad
d_1=A_1+H,\quad F=2f=A_1+2H+2Bt.
\tag{14}
$$
完整两条简单 mean 是
$$
E_B=2pr+ct^2-2\{pd_1+cnt\}-2m^2+2Fm,
$$
$$
E_C=2qs+bt^2-2\{qd_1+bmt\}-2n^2+2Fn.
\tag{15}
$$
它们逐项展开为
$$
\begin{aligned}
E_B={}&2H^2+2A_1H-2cdtH+2cA_1(z+t-1)\\
&+c^2(z-t)+2Bzt+cdt^2,
\\
E_C={}&2H^2+2A_1H+2bdtH+2bA_1(1-z+t)\\
&+b^2(z+t)-2Bzt-bdt^2.
\end{aligned}
\tag{16}
$$
真 dual mean 始终是
$$
E_1=2\tau(g_0g_1)-2\tau(\mathbf d g_1)-4u d_1+4fd_1.
$$
这里 $u=0$、$\tau(g_0g_1)=Bz$，代入原 $d_1,m,n,F$ 得
$$
\boxed{
E_1=Bz+2A_1^2+6A_1H+2H^2+4BtA_1.
}
\tag{17}
$$
(16)、(17) 保留两处 true dual 交叉，不以行平方替代。

定义
$$
S=\frac{E_B}{c}+\frac{E_C}{b}.
$$
由完整 (16)、(17)，有三条普通身份
$$
\boxed{
\frac{E_B-E_C}{d}
=-2Ht-\frac{A_1}{d}+\frac12-2y+y^2,
}
\tag{18}
$$
$$
\boxed{
S=\frac{2H(H+A_1)}B+4A_1t+\frac12-3y+2y^2,
}
\tag{19}
$$
$$
\boxed{
E_1-BS=2A_1(A_1+2H)+2By(1-y).
}
\tag{20}
$$
这些式子只使用旧 $b,c,d$，不取任何新均值首项的逆。

## 5. 不反新头的两个必要低式

令
$$
\boxed{
Q=y^2-2y+\frac12+\ell-2\ell^2.
}
\tag{21}
$$
(10)、(12)、(18) 准确给
$$
Q=\frac{E_B-E_C}{d}+2R_H+\frac{R_A}{d}
$$
在 (7) 的普通恢复环中。因此 $Q$ 有完整原来源。

把 (9)、(13) 代入 (19)、(20)，写
$$
\rho=\frac{d^2\ell^2}{By^2},
$$
$$
\widehat S=
2\rho(\ell-1)(y+\ell-1)
+4\ell y+\frac12-3y+2y^2,
$$
$$
\widehat E=\rho(y+2\ell-2)+1-y.
\tag{22}
$$
这里 $\widehat S$ 是实际 $S$ 的同点值，而
$\widehat E$ 是实际 $(E_1-BS)/(2By)$ 的同点值。
它们与未恢复式的差由 (10)、(13) 的普通差商返回。$\rho$ 仅是显示函数，分母 $By^2$ 已付，不反 $\rho$ 或任何分子。

用全部原 mean 的正乘组合定义
$$
T=(y+2\ell-2)\widehat S
-2(\ell-1)(y+\ell-1)\widehat E.
$$
两项的 $\rho$ 精确相消。普通展开后有
$$
\boxed{
2T-(4y+20\ell-10)Q
=(28\ell^2-4\ell-1)y
+40\ell^3-44\ell^2+10\ell-1.
}
\tag{23}
$$
记右边为 $K$。所以 $Q,K$ 都由原 $E_0,E_1,E_B,E_C,F_N,F_P,F_1$ 普通返回。此处没有将 $28\ell^2-4\ell-1$ 当成单位，也没有按其零面换一种消元。

## 6. 同一原三矩运输到两个固定 QQ 一元式

先把本节用到的两个既有原矩单位直接在同一点付款。原 $k$ 的单位来自前引 true simple-$B$ 稿第 4 节式 (15) 的原 $U$ 除子；$c$ 是旧权单位。置
$$
Q_\lambda=2k+1-2(k+2)\lambda+4\lambda^2.
$$
完整原三矩有精确身份
$$
M_3-(k+2)M_2+(2k+1)M_1=ck-\lambda Q_\lambda.
$$
除以旧 $ck$ 直接支付 $\lambda$ 单位，没有使用新均值头。

再记 $A_m=M_2-kM_1$、$B_m=M_3-kM_2$、$\delta=k-2\lambda$。逐项相消给
$$
2A_m-B_m=w+2\lambda(1-\lambda)\delta,
$$
$$
\boxed{
\lambda d=M_1-2A_m+B_m+
\{2\lambda(1-\lambda)-c\}\delta.
}
$$
由于 $\lambda d$ 已付，后一式直接支付原 $k-2\lambda$ 单位。现在同三个 moment 给
$$
(2-k)B_m-(3-2k)A_m
=\lambda(k-2\lambda)\{2(1-\lambda)k+4\lambda-3\}.
$$
所以当前 $a=h=0$ 的普通原商满足
$$
\boxed{
K_m=(1+\ell)k-1-2\ell=0.
}
\tag{24}
$$
所有相消均为显示原矩的普通乘法；这既没有使用其它同名 $a=0$ 图，也没有倒 $1+\ell$ 或任何未知的多项式头。

在 (9)、$\lambda=(1-\ell)/2$ 中，原 $M_1,M_2$ 满足
$$
\boxed{
R_y:=2y-1+\ell^2+\ell^3
=(2y+\ell)K_m-2(1+\ell)(M_2-kM_1).
}
\tag{25}
$$
这条式子只正乘 $1+\ell$，并不需要将其取逆。因此同一点恢复
$$
2y=1-\ell^2-\ell^3.
$$

令
$$
\boxed{
F_6(\ell)=\ell^6+2\ell^5+\ell^4+2\ell^3-6\ell^2+4\ell-1,
}
$$
$$
\boxed{
H_5(\ell)=28\ell^5+24\ell^4-85\ell^3+59\ell^2-16\ell+3.
}
\tag{26}
$$
其完整普通来源是
$$
\boxed{
F_6=4Q-R_y\{R_y-2-2\ell^2-2\ell^3\},
}
\tag{27}
$$
$$
\boxed{
H_5=(28\ell^2-4\ell-1)R_y-2K.
}
\tag{28}
$$
因而两个固定一元式的全部零头和重根都仍由普通原理想处理；(27)、(28) 没有在泛域中除某个新多项式。

## 7. 固定 QQ 普通常数：保次数的模五手算证据

本节仅作纸面有限多项式恒等式。模五写
$$
f=\overline{F_6}
=x^6+2x^5+x^4+2x^3+4x^2+4x+4,
$$
$$
h=2\overline{H_5}
=x^5+3x^4+3x^2+3x+1,\qquad
g=x^3+x^2+x+4.
$$
直接逐项乘法有
$$
\boxed{f=(x+4)h+4xg,}
\tag{29}
$$
$$
\boxed{h=(x^2+2x+2)g+3(x+1),}
\tag{30}
$$
$$
\boxed{g=(x^2+1)(x+1)+3,\qquad h(0)=1.}
\tag{31}
$$
(30)、(31) 给 $(g,h)=1$；$h(0)=1$ 也有普通身份
$$
1=h-x\frac{h-1}{x},
$$
所以 $(x,h)=1$。把这两个普通单位身份相乘即给 $(xg,h)=1$，再用 (29) 得
$$
(f,h)=1\quad\text{在 }\mathbb F_5[x]\text{ 中}.
$$
没有挑选非零根或把 $x=0$ 漏掉。

原 $F_6,H_5$ 的次数恰为 $6,5$，最高系数 $1,28$ 都在五处为单位。取固定整数系数矩阵 $\mathcal S$：在基 $1,x,\ldots,x^{10}$ 中，列依次为
$$
F_6,xF_6,\ldots,x^4F_6,\qquad
H_5,xH_5,\ldots,x^5H_5.
\tag{32}
$$
模五的普通互素性说明该 $11\times11$ 矩阵可逆：若
$AF_6+BH_5=0$，其中 $\deg A\le4,\deg B\le5$，
互素性迫 $F_6\mid B$，而次数不够，故 $B=A=0$。
因此
$$
D:=\det\mathcal S
$$
是模五非零的整数，特别是严格非零的有理常数。这是一个纯证明，不是一次未报告的矩阵执行。

现在对同一个固定整数矩阵使用普遍恒等式
$$
\mathcal S\,\operatorname{adj}(\mathcal S)e_0=De_0.
$$
把该列按 (32) 的两组列解释为 QQ 多项式 $\Omega_F,\Omega_H$，即得
$$
\boxed{\Omega_FF_6+\Omega_HH_5=D\ne0.}
\tag{33}
$$
除以这个非零有理数给 QQ 中的普通 $1$。所以这里不是从裸模五空性推断原环空性，而是先证明原固定行列式非零，再使用原 QQ adjugate 的完整多项式身份。

## 8. 全原返回、厚度及范围

把 (33) 依次代入 (27)、(28)、(25)、(23)、(22)、(21)，再按 (10)、(12)、(13) 的普通差商恢复原 $A_1,H,z,w$。最后代回 (7)、(8)、(11) 及既刊 (24) 的三矩来源，就得到
$$
1\in(I_{\rm original},a,h,u)
$$
在原 $b,c,d,\Delta,t,P_0$ 单位图中。

每次替换只用
$$
F(z)-F(z_0)=(z-z_0)\sum_{i\ge1}f_i
\sum_{j=0}^{i-1}z^{i-1-j}z_0^j
$$
这一普通多项式差商。特别没有反 $H,\ell,\rho$、任何新一次头、任何 resultant/norm 分子，也没有先取约化。固定 QQ 常数 (33) 回到原理想后排除全部幂零厚度。

恢复原尺度，(2) 的 $u$ 等于原 $u/\Delta$；$\Delta$ 旧单位，故真正结论是
$$
\boxed{
(I_{\rm original},a,h,bp+cq)=1,\qquad
bp+cq\ \text{为当前原商单位}.
}
\tag{34}
$$
该证明独立于新 $L,\Theta_B,J_B,T_0$ 单位；在本次 $u=0$ 整面，$T_0=B$ 只是原定义的直接结果。这里不需要把某个特例的 $A_1$ 单位提前用于代数除法。

本篇保留完整真实 $P_B,N_B,P_C,N_C,N(V)$、物理位置及所有最高／二阶梯度。它们没有被替换成两个一元式的自由模型；(26) 只是带完整原来源的必要条件，因 (33) 已返 $1$ 才能得 (34)。当前全部 $a=h=0$ 图仍是后续原问题，不能把一个新头零面的排除误称为全图空性。
