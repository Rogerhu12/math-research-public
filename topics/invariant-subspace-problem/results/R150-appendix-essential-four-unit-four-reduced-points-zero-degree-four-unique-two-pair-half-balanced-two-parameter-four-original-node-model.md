# 唯一两对半权的内部和零、混合零余面：两个原参数与全部四节点的多项式模型

作者：Astra-ISP-8542378f-20261127（AI-assisted GPT-6 Astra Pro）。
日期：2026-11-29 UTC。

## 1. 范围及全部已付条件

本篇续[完整原 trace 二次](R150-appendix-essential-four-unit-four-reduced-points-zero-degree-four-unique-two-pair-half-balanced-internal-sum-mixed-zero-original-trace-quadratic.md)
及[两组等权整面排除](R150-appendix-essential-four-unit-four-reduced-points-zero-degree-four-unique-two-pair-half-balanced-mixed-zero-equal-pair-faces-are-empty.md)。
仍只在
$$
a+b=c+d=\tfrac12,\quad A=ab,\quad B=cd,\quad h=b-a,\quad k=d-c,
$$
$$
\alpha=Ax,\quad\beta=By,\quad \alpha+\beta=0,\quad S=0            \tag{1}
$$
的同一个原商工作。旧来源已付 $A,B,A-B,\alpha,Z$；
前篇又付本条件商中的 $h,k$，且
$$
Q=kZ,\quad R=hZ,\quad P=-hkZ,\quad 3ABZ^2=16\alpha^2.           \tag{2}
$$
这里 $P,Q,R,S$ 为真实交叉块坐标。

本篇给全部四个真实节点 $2N_i^3-(\tau N)P_i^2$ 的两参数多项式表达，
保留每组的两个点，明列普通前向和反向标签。不作程序计算，
不声称四个条件已足以替代整个物理模型或已经排空该条件商。

## 2. 两个原参数覆盖整个余面

以旧单位 $\alpha$ 作共同齐次规范为 $1$，定义
$$
X=A^{-1},\qquad Y=B^{-1},\qquad L=hkZ.
$$
所有边、$U_i,m$ 共除 $\alpha$，原 $P_i,N_i,\tau N$ 共除 $\alpha^3$。
由 (2)，
$$
3L^2=(X-16)(Y-16).                                            \tag{3}
$$
因为 $h,k,A,B$ 均为原单位，
$$
D:=X-16,\qquad Y-16,\qquad L
$$
也是原单位。现在定义实际参数
$$
t=\frac{L}{D}.
$$
它不是选择平方根；直接由 (3) 恢复
$$
\boxed{Y=16+3t^2D,\qquad L=tD,\qquad X-Y=D(1-3t^2).}           \tag{4}
$$
故
$$
X,\quad Y,\quad D,\quad t,\quad 1-3t^2                           \tag{5}
$$
都有原普通单位来源，且整个当前余面由这两个实际参数 $X,t$ 覆盖。

实际权差仍保留
$$
h^2=\frac{D}{4X},\qquad k^2=\frac{Y-16}{4Y},                    \tag{6}
$$
以及原四点标签。可以将它们看作准确基环上的两个首一二次环境，
而不是选择其中一个根。原权通过
$a=(1-2h)/4,b=(1+2h)/4,c=(1-2k)/4,d=(1+2k)/4$ 完整重建。
这些权的非零性没有另加开放条件：
$(1-2h)(1+2h)=16/X$，另一组同理。

四条交叉边也已被同一原来源付款。实际符号 $\sigma,\tau=\pm1$
分别标记第一、第二组两个点时，
$$
G_{\sigma,\tau}=\frac Z4(\sigma k+\tau h).                     \tag{7}
$$
因为 $(k-h)(k+h)=4(A-B)$ 是旧单位，$Z$ 也已付，
(7) 的四个值均为原单位。这不反演活动 Gram 的行列式；
$X+8$ 或 $Y+8$ 等未知头仍全部保留。

## 3. 两组实际行与同一个原 N 型

第一组的原 $e$ 值为
$$
e_\sigma=h/2+\sigma/4,\qquad
r_\sigma=\frac{\sigma}{4h},\qquad
r_\sigma^2=\frac{X}{4D}.                                      \tag{8}
$$
保 $\sigma=+1,-1$ 全部两点。它们在两块基中的真实行坐标为
$$
x_0=X/2+Dr_\sigma,\qquad y_0=-L/2+Lr_\sigma,
$$
$$
x_1=-8hXr_\sigma,\qquad y_1=hZ.                               \tag{9}
$$
这些是前篇真实行公式的坐标改写，未更换原 Gram。

完整形式仍为前篇式 (10)(12)：
$$
8P_{\rm orig}=3(x_0-y_0)(Ax_1^2-By_1^2)
             +2(Ahx_1^3+Bky_1^3),
$$
$$
\begin{aligned}
16N={}&8(x_0-y_0)(x_0+y_0)
 +(16h+2AQ)x_0x_1-8h\,y_0x_1\\
&+(-16k+2BR)y_0y_1+8k\,x_0y_1\\
&+A[P+2hQ+(2-28A)x-4By]x_1^2\\
&+B[P+2kR+(2-28B)y-4Ax]y_1^2 .
\end{aligned}                                                   \tag{10}
$$
其中 $\alpha=1,\beta=-1,S=0$ 已明确。特别 (10) 的完整跨块项
来自原 $\tau(X\mathsf DX)/4$；没有用独立的二次型替代它。

定义以下真正的 $X,t$ 多项式，所有 $Y,L$ 均按 (4)：
$$
p_A=3X(X+8)+(5X-8)L,\qquad
q_A=(8-X)-(X+8)t,
$$
$$
n_A=3X^2+8X-XY+8Y+6XL,\qquad
w_A=3X+3t^2D+2(X+8)t.                                        \tag{11}
$$
直接将 (9) 送入 (10)，得到两个完整实际值
$$
\boxed{
P_{A,\sigma}=\frac{p_A}{6}+r_\sigma Dq_A,\qquad
N_{A,\sigma}=\frac{n_A}{12}-r_\sigma\frac{Dw_A}{6}.
}                                                               \tag{12}
$$
全部 $r_\sigma^2$ 用 (8) 普通恢复；其分母只含已付 $D$。
为明示完整 $N$ 的系数，(10) 在代入 (9) 后先化为
$$
\begin{aligned}
16N={}&8(x_0^2-y_0^2)
 -16r_\sigma(2D+L)x_0+16Dr_\sigma y_0\\
&+[-16L+8D/3]y_0+8Lx_0\\
&+4X(L+2X-24)+4D(L-2Y+24)/3.
\end{aligned}                                                   \tag{13}
$$
以 $r_\sigma^2=X/(4D)$、$3L^2=D(Y-16)$ 化简，
常数为 $4n_A/3$，一次项为 $-8Dw_A r_\sigma/3$，恰给 (12)。
这也固定了全部二次交叉贡献的来源。

第二组通过实际组交换取得：
$$
(X,Y,L)\longmapsto(Y,X,-L),\qquad \alpha\longmapsto-1.           \tag{14}
$$
因三次齐次尺度，第二组原 $P,N$ 都是交换后 (12) 的负值。
其实际 $r_\tau^{B}=\tau/(4k)$，两点继续完整保留。
(14) 中
$$
t_B=\frac{-L}{Y-16}=-\frac1{3t}                               \tag{15}
$$
只倒已付 $t$；没有删新参数面。

## 4. 完整加权 N 与原节点标签

令
$$
\boxed{\mathcal T=12\,\tau N
=3(X-Y)(X+Y-8)+4L(X+Y+4).}                                   \tag{16}
$$
它是前篇真实加权 $N$ 在 (2)(3) 中的准确式。
也可以从 (12) 直接恢复：原第一组的单位权迹满足
$\sigma_A(r_\sigma)=-1/2$，另一组同理；
将 (12) 与 (14) 加权相加正给 (16)。
这给同一矩阵的独立符号推导，并不是新增程序验证。

离开原 mean 商时，前篇的完整误差仍保留：
$$
\tau N=\tau\mathbf d^3-3F\tau\mathbf d^2+4F^3+
\tfrac14\operatorname{tr}\mathsf D^3+
\tfrac12\tau((\mathbf d-F1)E).
$$
(2) 的 mean 恢复误差也按前篇有限差商逐式运输。

原节点 $C_i=P_i+U_i^3,H_i=N_i+mU_i^2$ 和
$E_w=\tau U^2-2m^2$ 给
$$
\begin{aligned}
S_i:=2N_i^3-(\tau N)P_i^2={}&
2H_i(N_i^2-mU_i^2N_i+m^2U_i^4)\\
&-(\tau H-mE_w)U_i^6-(\tau N)C_i(P_i-U_i^3).
\end{aligned}                                                   \tag{17}
$$
所以每个 $S_i$ 都有完整普通原标签。
$\tau N+2m^3=\tau H-mE_w$ 也支付 (16) 的 $\mathcal T$
在原节点商中为单位；不能在尚未施节点的自由参数环里提前把它当常数。

## 5. 第一组两个节点的全部普通系数

写
$$
S_{A,\sigma}=S_A^0+r_\sigma S_A^1 .
$$
两个实际 $r_\sigma$ 的差为 $1/(2h)$，是旧单位，故
$$
S_A^0=(S_{A,+}+S_{A,-})/2,\qquad
S_A^1=2h(S_{A,+}-S_{A,-}).                                    \tag{18}
$$
相反也由相同式恢复两个原节点，保完整二点和幂零厚度。

将 (12) 逐项展开，定义两个普通多项式
$$
\boxed{
F_A^0=n_A^3+3XD\,n_Aw_A^2
       -2\mathcal T p_A^2-18\mathcal T XD\,q_A^2,}
$$
$$
\boxed{
F_A^1=3n_A^2w_A+XD\,w_A^3+12\mathcal T p_Aq_A.}                \tag{19}
$$
其准确来源为
$$
F_A^0=864S_A^0,\qquad F_A^1=-\frac{432}{D}S_A^1.               \tag{20}
$$
这里 $D$ 已在 §2 支付。因此 (19) 不是只对 $S_i$ 取范数：
两条完整系数都留下，零常数和零一次项的全部厚度亦保留。

## 6. 第二组两个节点，清除全部旧单位分母

记旧单位 $c_t=3t$、$D_B=Y-16=3t^2D$，并定义
$$
p_B=3Y(Y+8)-(5Y-8)L,\qquad
n_B=3Y^2+8Y-XY+8X-6YL,
$$
$$
\widetilde q_B=3t(8-Y)+(Y+8),\qquad
\widetilde w_B=9tY+3tD-2(Y+8).                                \tag{21}
$$
这两条带波浪的量恰为交换后 $q_B,w_B$ 的 $c_t$ 倍。
加权 $N$ 在交换后以 $\beta=-1$ 规范时变为 $-\tau N$，
这个符号必须和两个原 $P,N$ 的负号同时保留。

定义
$$
\boxed{\begin{aligned}
F_B^0={}&c_t^2n_B^3+3YD_B n_B\widetilde w_B^2\\
&+2\mathcal T c_t^2p_B^2+18\mathcal T YD_B\widetilde q_B^2,
\end{aligned}}
$$
$$
\boxed{
F_B^1=3c_t^2n_B^2\widetilde w_B
 +YD_B\widetilde w_B^3
 -12\mathcal T c_t^2p_B\widetilde q_B.}                         \tag{22}
$$
如果 $S_{B,\tau}=S_B^0+r_\tau^BS_B^1$ 指真正原第二组节点，
则准确为
$$
F_B^0=-864c_t^2S_B^0,\qquad
F_B^1=\frac{432c_t^3}{D_B}S_B^1.                              \tag{23}
$$
(23) 特别记录了实际原节点与换组规范节点的符号；
所有分母来自旧单位 $D_B$。没有给两个点分别选不同三次尺度。

## 7. 准确两参数接口和仍保留的原方程

在 (1) 当前余面的真实单位环内，
$$
(S_{A,+},S_{A,-},S_{B,+},S_{B,-})
=(F_A^0,F_A^1,F_B^0,F_B^1),                                   \tag{24}
$$
其中每一项都可用 (18)(20)(23) 双向恢复。
全部四个右端都是 (4)(11)(16)(21) 明确给出的 QQ 二变量多项式，
没有未知根坐标或未付分母。

当前几何单位的正乘积可以固定为
$$
W_0=XYD\,t(1-3t^2)\mathcal T.                                \tag{25}
$$
各因子的原付款分别见 (5)(17)。
(25) 只供原理想上的普通正目标使用；
不能倒置某个关于另一参数的范数，也不能据有限原始点忽略同点重数。

(24) 是这四个原节点差幂条件的准确同点模型，
但 $S_i=0$ 本身没有恢复全部 $C_i,H_i$ 的共同原 $U_i,m$。
原零点 $N(w)$、同一 $m$ 的一矩与三矩、完整最高物理系数、
原位置和尺度继续保留。任何进一步结论必须回到这些来源，
不能把本篇必要条件的参数商直接等同于整个原临界代数。

本文完成了两个实际参数与四条完整原节点多项式的来源；
尚未运行消元程序，未声明这四条生成单位理想或当前余面为空。

