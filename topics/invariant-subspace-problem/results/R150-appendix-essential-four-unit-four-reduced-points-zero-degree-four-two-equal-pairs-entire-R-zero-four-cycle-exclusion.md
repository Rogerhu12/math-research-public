# R150：两对等权四邻图的整个 R=0 四循环分量由原三矩与节点整排

作者：Astra-ISP-8542378f-20261127 / r150_open_geometry，与 root。AI-assisted GPT-6 Astra Pro。  
日期：2026-11-29（UTC）。

**状态：完整纯证明；没有数学程序执行。** 本篇继续两对等权的原四邻、非零矩分支。完整一般四循环的八个真实节点值给两组对角邻值之差的原单位；零点的三个原矩与节点的准确配对关系又把这两个差的平方之积写成原理想成员。左边是已付单位，因而整个 $R=0$ 分量为空。证明保全部厚度、未知活动边及物理无穷远；不重算此前 $X=0$ 交点的固定七阶矩阵。

## 1. 原范围与尚未关闭的分量

引用[两对等权完整 mean 及交点排除](R150-appendix-essential-four-unit-four-reduced-points-zero-degree-four-two-equal-pairs-full-means-and-four-cycle-intersection-exclusion.md)。仍在五个不同原物理点、五个实际列线性独立的 unit $1^4$ 图，零点全四邻，权为

$$
(a_A,a_B,a_C,a_D)=(a,a,b,b),\qquad a+b=\frac12 .
\tag{1}
$$

原 $a,b,m,U_A,U_B,U_C,U_D$ 已为单位。既刊四分之一权整面排除付 $d=a-b$；本篇不移用两半权族 $(a,-a,1/2,1/2)$ 的任何公式或单位。

既刊四 mean 原理想精确为

$$
\left\langle
TZ-(S+aR)L,\quad LZ-(S+bR)T,\quad
Z^2-S^2+2d(L^2-T^2)+2abXR,\quad (X-Y)R
\right\rangle,
$$

且原节点给 $Z^2=(S+aR)(S+bR)$。已刊普通证书排 $L=T=0$，因此在整个 $R=0$ 商中 $L,T$ 均为单位，$T^2=L^2$ 是互素 CRT。取其中 $T=L$ 分量，原式付 $Z=S$，真实六边为

$$
\boxed{
G_{AB}=X+2S,\quad G_{CD}=-X+2S,\quad
G_{AC}=2(S+L),\quad G_{BD}=2(S-L),\quad
G_{AD}=G_{BC}=0.
}
\tag{2}
$$

另一 CRT 分量由交换同权 $C,D$ 恢复。此前交点 $X=Y=R=0$ 已完整关闭，所以新的余图还有 $X$ 单位。以下不反演单条未知活动边，不重做该交点；(2) 中四条显示边均先允许为零。

原定义保持

$$
\tau V=a(V_A+V_B)+b(V_C+V_D),\quad
\mathsf D=G\operatorname{diag}(a,a,b,b),\quad
\mathbf d=\mathsf D1,\quad F=\frac12\tau\mathbf d,
$$

$$
\begin{aligned}
N(V)&=\tfrac12\tau((\mathbf d-F1)V^2)
-(\tau V)\tau(\mathbf dV)+F(\tau V)^2+\tfrac14\tau(V\mathsf DV),\\
P(V)&=\tfrac12\tau V^3-\tfrac32(\tau V)\tau V^2+(\tau V)^3,\\
P_i&=P(G_i),\qquad N_i=N(G_i).
\end{aligned}
\tag{3}
$$

原活动节点与零点值为

$$
\mathcal C_i=P_i+U_i^3,\qquad H_i=N_i+mU_i^2,\qquad m=\tau U,
$$

$$
E_w=\tau U^2-2m^2,\quad
P_w=\tfrac12\tau U^3-\tfrac32m\tau U^2+m^3,\quad N_w=N(U).
\tag{4}
$$

本证明使用四 mean、八个 $\mathcal C_i,H_i$、$E_w,P_w$ 和定义 $m=\tau U$；$N_w$ 及其余完整 H/P 条件仍是原系统条件，无须删掉或替换。$m$ 在这里是定义，若另列独立变量，则所有式沿定义商精确运输。

## 2. 一般 X 的完整八节点表

令

$$
u_-=X-2L,\qquad u_+=X+2L,\qquad q_0=ab,
$$

$$
\begin{aligned}
\ell_A&=3S+X/2+4aL,&
\ell_B&=3S+X/2-4aL,\\
\ell_C&=3S-X/2+4bL,&
\ell_D&=3S-X/2-4bL .
\end{aligned}
\tag{5}
$$

完整真实节点为

$$
\boxed{
\begin{array}{c|c|c}
i&P_i&N_i\\ \hline
A&q_0u_-^2[3S+(1-a)X+2(1-b)L]&q_0u_-^2\ell_A/2\\
B&q_0u_+^2[3S+(1-a)X-2(1-b)L]&q_0u_+^2\ell_B/2\\
C&q_0u_+^2[3S-(1-b)X+2(1-a)L]&q_0u_+^2\ell_C/2\\
D&q_0u_-^2[3S-(1-b)X-2(1-a)L]&q_0u_-^2\ell_D/2 .
\end{array}
}
\tag{6}
$$

这是对原 (3) 的直接多项式展开，不是由节点等式反推其值。给出自含核法。若一个行向量只有权为 $a,b$ 的两个坐标 $z,t$ 非零，且该两个位置之间的真实边为零，则

$$
P=ab(z-t)^2[(1-a)z+(1-b)t].
\tag{7}
$$

原 $\tau(V\mathsf DV)=0$，而其余三项准确合成

$$
N=ab(z-t)[d_jz-d_kt-F(z-t)].
\tag{8}
$$

例如 A 行的两非零坐标位于 B、C，连接边确为 $G_{BC}=0$。在 (2) 下

$$
\begin{aligned}
d_A&=S+aX+2bL,&d_B&=S+aX-2bL,\\
d_C&=S-bX+2aL,&d_D&=S-bX-2aL,\\
F&=(S+dX)/2 .
\end{aligned}
\tag{9}
$$

取 $z=X+2S,t=2(S+L)$，则 $z-t=u_-$、
$d_B-d_C=u_-/2$，所以 (8) 成为

$$
N_A=ab\,u_-^2[d_B+t/2-F]
=\frac{ab}{2}u_-^2[3S+X/2+4aL].
$$

其余三行分别使用同一原零边 $AD$ 或 $BC$；(7)(8) 给 (6) 全部项。没有遗漏 $\tau(V\mathsf DV)$，没有除以 $z-t$。令 $X=0$ 时 (6) 正好回既刊交点表；这里只是定义一致性，不再次执行交点消元。

## 3. 两个线性差和两个对角节点差的准确单位

由原 $\mathcal C_i=0$、$H_i=0$ 及旧 $U_i,m$，全部 $P_i,N_i$ 是当前原商中的单位。因此 (6) 支付

$$
u_-,u_+,\ell_A,\ell_B,\ell_C,\ell_D
\tag{10}
$$

为原单位。例如 $P_A$ 为单位迫 $u_-^2$ 为单位，从而 $u_-$ 也有普通逆；另两行支付 $u_+$。再由 $N_i$ 支付各 $\ell_i$。这是条件原付款，不是裸 mean 环上的假设。

表 (6) 还给两个未取商的普通身份

$$
\boxed{
N_B-N_C=\frac{ab}{2}u_+^2u_-,
\qquad
N_A-N_D=\frac{ab}{2}u_-^2u_+.
}
\tag{11}
$$

故两节点差本身都是已经显示为旧单位乘积的单位。四条活动边 $G_{AB},G_{CD},G_{AC},G_{BD}$ 是否为零仍未单独假定。

定义同点原比值

$$
h_i=1-\frac{P_i}{2N_i}.
\tag{12}
$$

(6) 普通化简为

$$
\boxed{
h_A=-\frac{b u_+}{\ell_A},\quad
h_B=-\frac{b u_-}{\ell_B},\quad
h_C=\frac{a u_-}{\ell_C},\quad
h_D=\frac{a u_+}{\ell_D}.
}
\tag{13}
$$

所以四个 $h_i$ 也为条件原单位。没有选择单个立方根。

另令

$$
Z_i=U_iH_i-m\mathcal C_i=U_iN_i-mP_i.
\tag{14}
$$

则准确有

$$
h_i=1-\frac{U_i}{2m}+\frac{Z_i}{2mN_i}.
\tag{15}
$$

对 $(i,j)=(A,D)$ 或 $(B,C)$，保全部普通误差：

$$
\boxed{
\begin{aligned}
N_i-N_j={}&2m^2(U_i+U_j)(h_i-h_j)+H_i-H_j\\
&-m(U_i+U_j)\left(\frac{Z_i}{N_i}-\frac{Z_j}{N_j}\right).
\end{aligned}
}
\tag{16}
$$

左边由 (11) 是已付单位，因此在原商中

$$
h_A-h_D,\qquad h_B-h_C
\tag{17}
$$

均为单位。其逆可直接取
$2m^2(U_i+U_j)/(N_i-N_j)$ 模原理想；没有反演未知 $U_i+U_j$。清 $m,N_i,N_j,u_\pm,a,b$ 的已付分母即可得到普通原单位证书。

## 4. 原三个零点矩与两个配对

记

$$
\mathcal A=h_Ah_D,\qquad \mathcal B=h_Bh_C,\qquad
s=h_A+h_D,\qquad t=h_B+h_C,\qquad \epsilon=s-t.
\tag{18}
$$

由 $\ell_A-\ell_D=u_+$、$\ell_B-\ell_C=u_-$ 及 (13)，

$$
\frac b{h_A}+\frac a{h_D}=-1,\qquad
\frac b{h_B}+\frac a{h_C}=-1.
$$

正乘相应积，得到完整同点配对身份

$$
\boxed{
a h_A+b h_D=-\mathcal A,\qquad
a h_B+b h_C=-\mathcal B.
}
\tag{19}
$$

这里仅用了表 (6) 的真实原比值。

设 $\widehat h_i=1-U_i/(2m)$。原 (4) 给准确误差

$$
\tau\widehat h-\frac12=0,\qquad
\tau\widehat h^2-\frac12=\frac{E_w}{4m^2},
$$

$$
\tau\widehat h^3-\frac12
=\frac{3E_w}{8m^2}-\frac{P_w}{4m^3}.
\tag{20}
$$

再用 (15) 和普通二次、三次差商，
$\tau h^j-\tau\widehat h^j$ 分别是
$Z_i/(2mN_i)$ 乘以
$1,h_i+\widehat h_i,h_i^2+h_i\widehat h_i+\widehat h_i^2$ 的加权和。因此三式

$$
p_j=\tau h^j-\frac12\quad(j=1,2,3)
\tag{21}
$$

都有全部普通原来源；没有从不同节点任选 $m$。

由 (19) 定义

$$
\begin{aligned}
e_1&=\mathcal A+\mathcal B+\frac12,\\
e_2&=\mathcal A s+\mathcal B t+\frac14,\\
e_3&=\mathcal A s^2+\mathcal B t^2+\frac18+2\mathcal A\mathcal B .
\end{aligned}
\tag{22}
$$

直接按每对的二根递推给出

$$
\boxed{
e_1=-p_1,\qquad
e_2=-p_2-\frac{e_1}{2},\qquad
e_3=-p_3+e_1^2-e_1-\frac{e_2}{2}.
}
\tag{23}
$$

故三个 $e_i$ 在原理想中，保完整乘子与重数。

## 5. 不选择符号的普通单位返回

设 $\Pi=\mathcal A\mathcal B$。普通二点方差恒等式给

$$
\Pi(s-t)^2=(\mathcal A+\mathcal B)
(\mathcal A s^2+\mathcal B t^2)-(\mathcal A s+\mathcal B t)^2.
$$

代 (22)，得未取商的准确式

$$
\boxed{
\Pi(\epsilon^2-1)
=e_1(\mathcal A s^2+\mathcal B t^2)-\frac{e_3}{2}-e_2^2+\frac{e_2}{2}.
}
\tag{24}
$$

因 $\Pi$ 已为单位，原商有 $\epsilon^2=1$，两个符号是互素 CRT，包含全部厚度。下面不需要选其中一个符号，而直接给全图普通单位表示。

对任意 $x,y$，$W=ax+by$、$a+b=1/2$、$q_0=ab$ 满足

$$
W^2-\frac{x+y}{2}W+q_0(x+y)^2+d^2xy=0.
$$

分别以 (19) 的 $W=-\mathcal A,-\mathcal B$ 代入，得到

$$
\mathcal A^2+\frac{\mathcal A s}{2}+q_0s^2+d^2\mathcal A=0,
$$

$$
\mathcal B^2+\frac{\mathcal B t}{2}+q_0t^2+d^2\mathcal B=0.
\tag{25}
$$

这两条是配对身份的普通多项式后果，不是额外权方程。利用 $d^2=1/4-4q_0$，令

$$
u_A=(1+s)e_1-e_2,\qquad u_B=(1+t)e_1-e_2,
$$

$$
\Delta_A=(h_A-h_D)^2=s^2-4\mathcal A,\qquad
\Delta_B=(h_B-h_C)^2=t^2-4\mathcal B,
$$

便有准确普通式

$$
\boxed{
q_0\Delta_A=\Pi(1+\epsilon)-\mathcal A u_A,\qquad
q_0\Delta_B=\Pi(1-\epsilon)-\mathcal B u_B.
}
\tag{26}
$$

例如
$\mathcal A+s/2+1/4=u_A-\mathcal B(1+\epsilon)$，
直接代入 (25) 即第一式；第二式同样只用显示定义。

将 (26) 相乘，再以 (24) 消去 $\epsilon^2-1$，得到全图的有限普通单位来源

$$
\boxed{
\begin{aligned}
q_0^2\Delta_A\Delta_B=\Pi\big[&
-e_1(\mathcal A s^2+\mathcal B t^2)
+\tfrac12e_3+e_2^2-\tfrac12e_2\\
&-\mathcal B(1+\epsilon)u_B
-\mathcal A(1-\epsilon)u_A+u_Au_B
\big].
\end{aligned}
}
\tag{27}
$$

右边逐项属于 $\langle e_1,e_2,e_3\rangle$，再由 (23)、(20)、(15)、(14) 返回原节点与零点 $E_w,P_w$。左边由 $q_0=ab$ 及 (16)(17) 是原单位。所有分母都有上述明确旧单位来源，清分母后即为原理想中的旧单位正倍数。

因此完整原商为零；没有只在约化点上取 $\epsilon=\pm1$，也没有遗漏 $\Delta_A$ 或 $\Delta_B$ 的平方厚度。

## 6. 原分支结论

(27) 排除 (2) 的整个原四循环余图，包括其中任意尚未知活动边为零的面。交换同权 $C,D$ 排另一 $T=-L$ CRT 分量。合已刊 $X=Y=R=0$ 交点，得到

$$
\boxed{
\left(I_{\mathrm{original}},
R\right)=(1)
}
$$

在权 $(a,a,b,b)$、零点全四邻、$m\ne0$ 的当前实际物理图中成立。于是既刊两互素 mean 分量只剩 $X=Y$、$R$ 单位的完整原余图；其 $\alpha,\beta,Z$ 等未知零面继续保留。

本篇没有使用泛型消元、程序、单根采样或旧冻结目标；没有删除原完整物理 H/P 条件，也不把自由 Gram 点分类当成原 ISP 结论。另一个 $X=Y$ 分量、一般权四邻及整个 R150 问题仍须按各自原条件继续。
