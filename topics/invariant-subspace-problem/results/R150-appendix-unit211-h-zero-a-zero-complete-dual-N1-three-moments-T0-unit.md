# unit211 的 a=h=0 图：完整 dual N1 与三矩排除 T0=0 整面

日期：2026-11-29（UTC）。会话：Astra-ISP-8542378f-20261127。

**状态：完整纯证明；没有数学执行。** 本篇在真实 simple-$B$ 分歧所付的原 $t$ 单位图，证明
$$
(I_{\rm original},a,h,T_0)=1,\qquad
T_0=bp^2+cq^2-2(bp+cq)^2.
$$
这里的 $T_0$ 是当前 $a=h=0$ 同点的基点二次矩，不移用其他分支的同名 $T_0$ 结论。

真正新增的输入是完整原 $N_1$ 与原三个 $V$ moment。它们在 $T_0=0$ 整面给出两条相差旧单位的线性因子；其中一支由完整 true mean 排除，另一支的第三矩准确返回非零常数。所有步骤是普通原理想身份，包含两分量及其幂零厚度。没有运行新或旧数学源，没有继续任何冻结尾。

## 1. 原图与本次规范

保持
[原 U 值层](R150-appendix-essential-four-unit-two-plus-one-plus-one-original-U-value-atlas.md)
及
[真实 simple-B 的 A1、t 单位](R150-appendix-unit211-special-simple-activity-cusp-original-A1-t-units-and-double-value-layer.md)
的同一物理范围。原代数、trace 及 Gram 为
$$
\tau(v)=v_1+bv_B+cv_C,\qquad b+c=1,\qquad a=h=0,
$$
$$
G=\begin{pmatrix}
0&0&p&q\\0&A_1&r&s\\p&r&0&t\\q&s&t&0
\end{pmatrix},
\quad
g_0=(0,0,p,q),\quad g_1=(0,A_1,r,s).
\tag{1}
$$
保留
$$
B=bc,\quad d=c-b,\quad \Delta=p-q,\quad d^2+4B=1,
\quad 2P_0=Bd\Delta^3.
\tag{2}
$$
原 $b,c,\Delta,P_0,t$ 已为单位，故 $d$ 为单位。

本篇允许以旧单位 $\Delta$ 作统一齐次规范：全部 Gram 坐标除以 $\Delta$，mean 除以 $\Delta^2$，$N/P$ 值和 dual jet 除以 $\Delta^3$。第 2–7 节把归一坐标仍记作 $p,q,r,s,t,A_1$，故
$$
\Delta=p-q=1.
$$
原 $\lambda,w,k$ 不变。这不同于其他文章的 $t=1$ 规范；本篇始终保留归一后的 $t$ 为变量及单位。

置
$$
\nu=bp+cq,\qquad
p=\nu+c,\quad q=\nu-b,\qquad
T_0=B-\nu^2.
\tag{3}
$$
后一恒等式直接来自
$bp^2+cq^2=\nu^2+B$。因此在本次 $T_0=0$ 整面，
$$
\nu^2=B,\qquad \nu\ \text{为单位}.
\tag{4}
$$
其逆有普通来源 $\nu(\nu/B)=1-T_0/B$，并非选择平方根。

原多项式是
$$
P(v)=\frac12\{\tau(v^3)-3\tau(v)\tau(v^2)+2\tau(v)^3\},
$$
$$
N(v)=\frac12\tau((\mathbf d-f\mathbf1)v^2)
-\tau(v)\tau(\mathbf d v)+f\tau(v)^2
+\frac14\tau(vD_Gv),
\quad \mathbf d=D_G\mathbf1,\quad 2f=\tau(\mathbf d).
\tag{5}
$$
使用完整原误差
$$
F_N=N(g_0)-\lambda P_0,\qquad
F_P=P_1-3wP_0,\qquad
F_1=N_1-2\lambda wP_0,
\tag{6}
$$
$$
P_1=[z]P(g_0+zg_1),\qquad
N_1=N(g_0+g_1)-N(g_0)-N(g_1).
$$
原 $V=(1,w,0,k)$ 的三矩为
$$
M_1=w+ck-\lambda,\quad
M_2=2w+ck^2-2\lambda^2,\quad
M_3=3w+ck^3-4\lambda^3.
\tag{7}
$$
后两节严格保留这三条原 moment；不会只用较弱的权重参数模型。

## 2. E0 与 P1/N0 的普通恢复

定义同一点的两个普通量
$$
z=r-s,\qquad H=ps-qr=br+cs-\nu z.
\tag{8}
$$
因为 $p-q=1$，有未取商恒等式
$$
r=zp+H,\qquad s=zq+H.
$$
这里 $H$ 不是新 Gram 变量，而是原四个坐标的行列式。

完整基点 mean 满足
$$
\boxed{
E_0=2\nu(A_1+H-\nu dt)+T_0(1-2z-2dt).
}
\tag{9}
$$
验证可从
$$
E_0=bp^2+cq^2-2\{bpr+cqs+B(p+q)t\}
-2\nu^2+4f\nu
$$
直接展开，使用
$2f=A_1+2br+2cs+2Bt$ 即得。故在 (4) 中，(9) 用已付 $\nu$ 精确恢复
$$
A_1=\nu dt-H.
\tag{10}
$$

完整原 $P_1,N_0$ 身份为
$$
\boxed{P_1=3zP_0-\frac32T_0A_1,}
\tag{11}
$$
$$
\boxed{
4F_N=-T_0A_1+2Bd\{z+(\nu+d)t-\lambda\}.
}
\tag{12}
$$
这也是
[完整 PB/NB/EB 原稿](R150-appendix-unit211-h-zero-a-zero-original-NB-PB-mean-joint-head-unit-and-two-quadratic-model.md)
中真 $N_0/P_1$ 恒等式在 $\Delta=1$ 的原运输；$cp+bq=\nu+d$，没有反 $T_0$。

由于 $P_0=Bd/2$ 是旧单位，在 $T_0=0$ 整面，(11)、(12) 给
$$
\boxed{z=w,\qquad \lambda-w=(\nu+d)t.}
\tag{13}
$$
其误差的普通来源可直接写为
$$
z-w=\frac{F_P+(3/2)T_0A_1}{3P_0},
$$
$$
\lambda-z-(\nu+d)t
=-\frac{4F_N+T_0A_1}{2Bd}.
\tag{14}
$$
所以 (10)、(13) 不是仅在原零点集合上进行的恢复。

## 3. 本次完整 N1 给出两条保厚度的因子

令 $e=e_B+e_C$，$\epsilon=(0,1,0,0)$，并用
$$
\mathcal B_N(v,y)=N(v+y)-N(v)-N(y)
$$
表示原二次核的极化。按 (5) 以及 $D_G\epsilon=g_0$，
$$
\boxed{\mathcal B_N(g_0,\epsilon)=E_0/2.}
\tag{15}
$$
另一个完整基极化是
$$
\boxed{
\mathcal B_N(g_0,e)=\frac{\nu A_1+Bd t}{2}.
}
\tag{16}
$$
例如使用
$$
N(e_B)=b(1/2-b)(d_B-f),\quad
N(e_C)=c(1/2-c)(d_C-f),
$$
$$
\mathcal B_N(e_B,e_C)=B(2f-d_B-d_C+t/2)
$$
展开，(16) 的 $d_B,d_C,f$ 项准确合成显示右边；没有忽略原 $D_G$ 项。

由 (8)，
$$
g_1=A_1\epsilon+zg_0+He.
$$
因此 (15)、(16) 与 (11) 给未取 $T_0$ 商的普通身份
$$
\boxed{
\begin{aligned}
&2F_1-4zF_N-\frac{4\lambda}{3}F_P-A_1E_0\\
&\hspace{1cm}=2\lambda T_0A_1+H(\nu A_1+Bd t).
\end{aligned}}
\tag{17}
$$
这条式子明确把完整 $N_1$ 返回到原的同一个 $g_0,g_1$，没有以简单行平方代替 true dual。

在 (4)、(10) 中，右端恰为
$$
\nu H(2\nu dt-H).
$$
所以 (17) 支付
$$
\boxed{Q_H=H(H-2\nu dt)\in I_{\rm original}+(T_0).}
\tag{18}
$$
两因子的差 $2\nu dt$ 已为单位。相应幂等元可以取
$$
e_0=\frac{2\nu dt-H}{2\nu dt},\qquad
e_1=\frac{H}{2\nu dt},
$$
其幂等误差是 $Q_H$ 的普通倍数。这是完整两分量的 CRT，不取约化、不删重数、不通过几何点计数。

## 4. 同一个真实 Gram 中的全部 mean 显式式

以下各式均在 (4)、(10)、(13) 的普通恢复环中。写
$$
m=d_B=wp+H+ct,\qquad n=d_C=wq+H+bt,
$$
$$
D_1=d_1=\nu(w+dt),\qquad
F=2f=\nu(2w+dt+2\nu t)+H.
\tag{19}
$$
特别 $F$ 仍是原完整 trace，不独立设定。

真 dual mean 为
$$
E_1=2\tau(g_0g_1)-2\tau(\mathbf d g_1)-4\nu D_1+2FD_1.
$$
其中
$$
\tau(g_0g_1)=2\nu^2w+\nu H,
$$
$$
\tau(\mathbf d g_1)=\nu A_1+wF\nu
+H(F/2-A_1/2+\nu^2t).
$$
逐项代入得到
$$
\boxed{
E_1=2A_1(F-3\nu)
+H(F-2\nu+A_1-2\nu^2t).
}
\tag{20}
$$

为写出两条简单 mean 的全部项，定义
$$
B_0=cd\{2w(1-w)-4cwt-2(\nu+b)t+(2\nu-d)t^2\},
$$
$$
C_0=bd\{-2w(1-w)-4bwt-2(c-\nu)t+(2\nu-d)t^2\}.
\tag{21}
$$
完整原式准确为
$$
\boxed{
E_B=B_0+2H\{c+(\nu-c)(w+dt)-ct\},
}
$$
$$
\boxed{
E_C=C_0+2H\{-b+(\nu+b)(w+dt)-bt\}.
}
\tag{22}
$$
这些来自
$$
E_B=2pr+ct^2-2\{pD_1+\nu r+cnt\}-2m^2+2Fm,
$$
$$
E_C=2qs+bt^2-2\{qD_1+\nu s+bmt\}-2n^2+2Fn.
$$
故 (20)–(22) 保留原 $E_1,E_B,E_C$ 的全部 trace 和交叉项。

尤其两条简单 mean 的普通组合是
$$
\boxed{
S:=\frac{E_B}{cd}+\frac{E_C}{bd}
=2t\{(2\nu-d)t-2w-1\}
+\frac{2H}{d}\left\{\frac{w+dt}{\nu}-2t\right\}.
}
\tag{23}
$$
这里分母仅为当前已付 $b,c,d,\nu$。

## 5. H=2nu d t 分量：真均值直接返回旧单位

在第一条显示分量 $H=2\nu dt$，(10) 给 $A_1=-\nu dt$。式 (20) 化为
$$
\boxed{
E_1=2\nu^2dt\,R_1,\qquad R_1=1-(d+2\nu)t.
}
\tag{24}
$$
式 (23) 同时化为
$$
S=2t\{(d-2\nu)t-1\}.
$$
于是有完整普通常数式
$$
\boxed{S+2tR_1=-8\nu t^2.}
\tag{25}
$$
右边是旧 $t$ 与 (4) 已付 $\nu$ 的单位乘积。因此
$$
(I_{\rm original},T_0,H-2\nu dt)=1.
\tag{26}
$$
这里未使用原 $P_B,N_B$ 或任何新的几何单位，也没有因为两个线性方程看起来不相容就跳过其普通组合。

## 6. H=0 分量：两均值与完整三矩给常数 -2

现在取另一个完整分量 $H=0$。由 (10)、(19)、(20)，
$$
A_1=\nu dt,\qquad
\boxed{
E_1=2\nu^2dt\,R_0,\quad R_0=2w+(d+2\nu)t-3.
}
\tag{27}
$$
(23) 在这里为
$$
S=2t\{(2\nu-d)t-2w-1\}.
$$
两者准确给
$$
\boxed{\nu t-1=\frac{S}{8t}+\frac{R_0}{4}.}
\tag{28}
$$
令
$$
x=\frac d\nu,\qquad t_*=\frac1\nu,\qquad w_*=\frac{1-x}{2}.
$$
恢复差仍有普通来源：
$$
t-t_*=\frac{\nu t-1}{\nu},\qquad
w-w_*=\frac12\left\{R_0-\frac{d+2\nu}{\nu}(\nu t-1)\right\}.
\tag{29}
$$

设
$$
\mathcal E(w,t)=2w(1-w)-4cwt-2(\nu+b)t+(2\nu-d)t^2.
$$
这是 (21) 的 $B_0/(cd)$。在 (29) 的同一点直接有
$$
\boxed{\mathcal E(w_*,t_*)=(x^2-3)/2.}
\tag{30}
$$
全部差商可以显式写为
$$
\begin{aligned}
\mathcal E(w,t)-\mathcal E(w_*,t_*)={}&
(w-w_*)\{2-2(w+w_*)-4ct\}\\
&+(t-t_*)\{-4cw_*-2(\nu+b)+(2\nu-d)(t+t_*)\}.
\end{aligned}
\tag{31}
$$
因此
$$
R_x=x^2-3
$$
是完整原 $E_B,E_C,E_1$ 的普通后果。没有从 $x^2=3$ 选择一个根。

由 (13)、(29)，
$$
w=w_*=\frac{1-x}{2},\qquad
\lambda=\lambda_*=\frac{3+x}{2}.
\tag{32}
$$
恢复误差由 (14)、(29) 返回。注意 $1+x$ 在此原商已经为单位，因为
$$
\frac{x-1}{2}(1+x)-\frac{R_x}{2}=1.
\tag{33}
$$

写
$$
k_*=\frac{7+x}{2}.
$$
对原 (7)，恒有
$$
M_2-kM_1=2w-2\lambda^2+k(\lambda-w).
$$
在 (32) 中右边准确等于
$$
\boxed{(1+x)(k-k_*).}
\tag{34}
$$
所以用 (33) 得 $k=k_*$，保留 $R_x$ 的全部厚度；没有反一个未知 moment 首项。

最后，保持同一个 $M_1$ 并用完整第三矩，
$$
M_3-k^2M_1=3w-4\lambda^3+k^2(\lambda-w).
$$
在 (32)、(34) 的同一点直接展开，
$$
\boxed{
4\{3w_*-4\lambda_*^3+k_*^2(\lambda_*-w_*)\}
+(x+3)R_x=-8.
}
\tag{35}
$$
例如左边括号乘四的未约化多项式为
$$
1+3x-3x^2-x^3=-8-(x+3)(x^2-3),
$$
所以 (35) 不依赖数值根或分支选择。将 (29)、(32)、(34) 的普通差商及 (7) 代回，(35) 返回原非零常数。得到
$$
\boxed{(I_{\rm original},T_0,H)=1.}
\tag{36}
$$

## 7. 两分量的普通合成与整 T0 单位

令 $\mathcal J=I_{\rm original}+(T_0)$，其中 (18) 已经给
$H(H-2\nu dt)\in\mathcal J$。式 (26)、(36) 分别具有普通形式
$$
1=I_0+A_0H,\qquad
1=I_1+A_1'(H-2\nu dt),\qquad I_0,I_1\in\mathcal J.
$$
把两式相乘，最后的乘积项为
$$
A_0A_1'H(H-2\nu dt)\in\mathcal J,
$$
其余项也在 $\mathcal J$，故准确得到 $1\in\mathcal J$。这里的 $A_1'$ 只是合成乘子，与原 Gram 参数 $A_1$ 区分。

全部恢复与因子都来自 (9)、(11)、(12)、(17)、(20)–(23) 的原恒等式。各条件逆均有 (4)、(33) 这类显示的普通单位来源；逐式乘回分母即可在原允许的单位环返回常数。这个过程没有取 radical，没有只覆盖约化支集，也没有丢失两个线性因子相交的增厚——它们的差本来就是已付单位。

恢复原 $\Delta$ 尺度后，(3) 中的 $T_0$ 是原 $T_0/\Delta^2$，而 $\Delta$ 旧单位。因此结论是
$$
\boxed{
(I_{\rm original},a,h,T_0)=1,\qquad
T_0\in(\mathcal O/I_{\rm original})^\times
}
\tag{37}
$$
在当前原 $a=h=0,t$ 单位图上成立。

本证明不依赖新 $L$、$\Theta_B$、$J_B$ 单位，也不需要反 $A_1$；它们在当前物理图已经或另由独立原证明支付。本篇实际使用的子系统是完整 $E_0,E_1,E_B,E_C$、$N_0/P_1/N_1$ 和三个原 $V$ moment。完整 $P_B,N_B,P_C,N_C,N(V)$、真实位置、原尺度及所有最高／二阶梯度继续保留。当前整个 $a=h=0$ 图尚未由本篇排除；本篇只新增 (37) 的整面排除与合法原逆。


## 8. 自然原乘积单位：两个行列式头一起支付

作为 (37) 的直接推论，当前同一原图还有
$$
H_{\rm orig}=ps-qr,\qquad
J_{\rm orig}=uA_1+Bd\Delta t
$$
两个单位。这里恢复原尺度 $u=bp+cq$，并且原 $A_1$ 已由前引 true simple-$B$ 稿支付。原 $k$ 也由该稿第 4 节式 (15) 的真实 $U$ 除子支付。为自足地确认另一个所用单位 $\lambda$，完整三个原矩准确给
$$
M_3-(k+2)M_2+(2k+1)M_1
=ck-\lambda\{2k+1-2(k+2)\lambda+4\lambda^2\}.
$$
除以旧 $ck$ 即给 $\lambda$ 的普通原逆。

把 (17) 恢复到原 $\Delta$，其完整身份为
$$
\begin{aligned}
&2\Delta F_1-4(r-s)F_N-\frac{4\lambda\Delta}{3}F_P-A_1\Delta E_0\\
&\qquad=2\lambda T_0A_1\Delta+(ps-qr)(uA_1+Bd\Delta t).
\end{aligned}
$$
右边第一项现为旧单位与本篇 (37) 已付 $T_0$ 的乘积。因此在完整原商，
$$
H_{\rm orig}J_{\rm orig}=-2\lambda T_0A_1\Delta
$$
直接支付两个因子各自的逆；例如
$H_{\rm orig}^{-1}=-J_{\rm orig}/(2\lambda T_0A_1\Delta)$，另一因子同理。该推论没有新增方程、另选分量或丢失任何厚度；它只是同一完整 $N_1$ 恒等式与 (37) 的后续原运输。
