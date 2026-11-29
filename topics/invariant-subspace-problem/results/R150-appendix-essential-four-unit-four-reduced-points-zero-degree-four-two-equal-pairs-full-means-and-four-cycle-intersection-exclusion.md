# R150：两对等权四邻图的完整四均值、原节点行列式与对称交点排除

作者：Astra-ISP-8542378f-20261127 / root。AI-assisted GPT-6 Astra Pro。  
日期：2026-11-29（UTC）。

**状态：完整纯证明；没有数学程序执行。** 在四邻、非零矩、权为 $(a,a,b,b)$ 的原 unit $1^4$ 图中，本篇把四条原 mean 双向恢复为四个短式。原八个节点与原零点矩进一步迫一个确定行列式为零。两个 mean 分量的交点被完整排除，故分量是互素的原 CRT；其中一个分量的真实活动 Gram 必为四循环型。一般两分量仍保全部原方程，本篇不宣称整个两对等权族为空。

这与权为 $(a,-a,1/2,1/2)$ 的两半权族不同；不移用该族的边单位或节点表。所有矩来自同一组 $U_i$ 和同一个 $m$，没有数学运行、旧尾续算或按点取根。

## 1. 原范围、六边与全部线性坐标

引用[两种原可约权族](R150-appendix-essential-four-unit-four-reduced-points-zero-degree-four-two-reducible-weight-families-original-neighbor-quadratics-and-contact-bound.md)与[四个四分之一权原整面排除](R150-appendix-essential-four-unit-four-reduced-points-zero-degree-four-quarter-weight-original-cubic-contact-exclusion.md)。本篇始终在原实际五列、四邻且 $m\ne0$ 图中，权为
$$
(a_A,a_B,a_C,a_D)=(a,a,b,b),\qquad a+b=\frac12.
\tag{1}
$$
原 $a,b,m,U_A,U_B,U_C,U_D$ 为单位。四分之一权整面排除支付
$$
d=a-b
\tag{2}
$$
为原单位。以下不预设任一活动边非零。

记六条原 Gram 边为
$$
G_{AB}=x,\quad G_{CD}=y,\quad
G_{AC}=p,\quad G_{AD}=q,\quad G_{BC}=r,\quad G_{BD}=s.
$$
用可逆线性变换定义
$$
\begin{aligned}
p&=S+L+T+Z,&q&=S+L-T-Z,\\
r&=S-L+T-Z,&s&=S-L-T+Z.
\end{aligned}
\tag{3}
$$
其逆只除以 $4$。再设
$$
X=x-2S,\quad Y=y-2S,\quad R=X+Y,\qquad
\alpha=S+aR,\quad\beta=S+bR,
$$
$$
J=L^2-T^2,\qquad \Gamma=Z^2-\alpha\beta.
\tag{4}
$$
这里没有倒 $S,L,T,Z,X,Y,R,\alpha,\beta$ 或 $\Gamma$。

完整原定义为
$$
\mathsf D=G\operatorname{diag}(a,a,b,b),\quad
\mathbf d=\mathsf D1,\quad F=\tfrac12\tau\mathbf d,\quad
\tau v=a(v_A+v_B)+b(v_C+v_D),
$$
$$
E_i=\sum_j a_jG_{ij}^2-2(\mathsf D\mathbf d)_i-2d_i^2+4Fd_i.
\tag{5}
$$
原二次、三次和节点值保持为
$$
\begin{aligned}
N(v)&=\tfrac12\tau((\mathbf d-F1)v^2)
-(\tau v)\tau(\mathbf d v)+F(\tau v)^2
+\tfrac14\tau(v\mathsf Dv),\\
P(v)&=\tfrac12\tau v^3-\tfrac32(\tau v)(\tau v^2)+(\tau v)^3,\\
P_i&=P(G_i),\quad N_i=N(G_i),\\
\mathcal C_i&=P_i+U_i^3,\qquad H_i=N_i+mU_i^2.
\end{aligned}
\tag{6}
$$
故全部 $P_i,N_i$ 都是原商单位，来源分别是原 $\mathcal C_i,H_i$ 与旧 $U_i,m$。

## 2. 四条原 mean 的未取商身份与双向模型

定义
$$
M_1=TZ-\alpha L,\qquad M_2=LZ-\beta T,
$$
$$
C=Z^2-S^2+2d(L^2-T^2)+2abXR,\qquad D=(X-Y)R.
\tag{7}
$$
完整原四 mean 的准确身份是
$$
\boxed{
\begin{aligned}
E_A-E_B&=16b^2M_1,& E_C-E_D&=16a^2M_2,\\
E_A+E_B&=4bC,& E_C+E_D&=4a(C-2abD).
\end{aligned}}
\tag{8}
$$
为逐项核来源，原均值向量和原标量为
$$
\begin{aligned}
d_A&=S+aX+2bL,&d_B&=S+aX-2bL,\\
d_C&=S+bY+2aT,&d_D&=S+bY-2aT,\\
F&=\frac S2+a^2X+b^2Y.
\end{aligned}
\tag{9}
$$
例如 $E_A$ 中的平方项是
$a x^2+2b((S+L)^2+(T+Z)^2)$；
$(\mathsf D\mathbf d)_A$ 是
$$
ax(S+aX-2bL)+2b(S+L)(S+bY)+4abT(T+Z).
$$
代 (9) 入 (5)，其差给 (8) 第一行，平均给
$$
\frac{E_A+E_B}{2}
=2b\{2abX(X+Y)-S^2+2d(L^2-T^2)+Z^2\}.
$$
交换两对标签给另一平均；所有 $d_i^2$、trace 和交叉项均保留。

由于 $a,b$ 已付，(8) 有准确反向，特别
$$
\boxed{\langle E_A,E_B,E_C,E_D\rangle
=\langle M_1,M_2,C,D\rangle.}
\tag{10}
$$
这是真正普通理想等式，不是只在约化零点上的等价。

## 3. 原节点排除 L=T=0，并迫 Gamma 为零

在 $L=T=0$ 时，Gram 在同时交换 $A,B$ 和 $C,D$ 下不变，权也不变。由原 (6)，准确有
$$
P_A=P_B,\quad N_A=N_B,\qquad
P_C=P_D,\quad N_C=N_D.
\tag{11}
$$
未取商的每个差均在 $(L,T)$ 内。其普通乘子可明确取逐变量差商：
$F(L,T)-F(0,0)=[F(L,T)-F(0,T)]+[F(0,T)-F(0,0)]$，
分别除以形式因子 $L,T$；所得是真多项式，不在原环反演 $L,T$。

原 $\mathcal C_A-\mathcal C_B$ 与 $(H_A-H_B)/m$ 给
$U_A^3-U_B^3$ 和 $U_A^2-U_B^2$ 的来源。再用
$$
(U_A^3-U_B^3)-U_A(U_A^2-U_B^2)=U_B^2(U_A-U_B)
$$
及旧 $U_B$ 单位，在 (11) 中恢复 $U_A=U_B$。同理 $U_C=U_D$。

记 $V=U_A,W=U_C$，并令
$$
Q_0=\tau((U-V1)(U-W1)),\qquad
Q_1=\tau(U(U-V1)(U-W1)).
$$
在上述同点恢复中 $Q_0=Q_1=0$。它们的未取商来源仅含 $U_B-V,U_D-W$ 的普通倍数。

原零点 mean 与最高节点式分别为
$$
E_w=\tau U^2-2m^2,\qquad
P_w=\tfrac12\tau U^3-\tfrac32m\tau U^2+m^3.
$$
因此有精确普通身份
$$
\boxed{
mVW=2mQ_0-Q_1-(V+W-m)E_w+2P_w.
}
\tag{12}
$$
右边在本闭面属于原理想，左边是旧单位。这证明
$$
(I_{\rm original},L,T)=(1).
\tag{13}
$$
完整原 $H_i$ 中的 $mU_i^2$ 在这里不可删除。

另一方面，(7) 的两个线性式始终满足
$$
\Gamma L=ZM_2+\beta M_1,\qquad
\Gamma T=ZM_1+\alpha M_2.
\tag{14}
$$
将 (13) 的普通单位表示 $1=I_0+A_0L+B_0T$ 乘以 $\Gamma$，用 (14)，即得
$$
\boxed{\Gamma=0\quad\text{在整个原两对等权四邻非零矩商中}.}
\tag{15}
$$
这没有反演 $\Gamma$，也不只排除其一般开集；它是准确原理想成员关系。

## 4. R=0 分量的全部厚度与实际四循环

在 $R=0$ 的完整商中，(15) 给 $Z^2=S^2$；(7) 的 $C=0$ 随即给
$$
L^2=T^2.
\tag{16}
$$
由 (13)，$L,T$ 在这个商中各为单位。例如把
$1=A_0L+B_0T$ 平方，使用 $T^2=L^2$，可将右边写成 $L$ 的普通倍数，直接支付 $L$；同理支付 $T$。

两个因子 $T-L,T+L$ 的差 $2L$ 因而为单位。(16) 是完整互素 CRT，保全部厚度。在 $T=L$ 分量，$M_2=0$ 与 $L$ 单位给 $Z=S$，实际六边是
$$
\boxed{
x=X+2S,\quad y=-X+2S,\quad
p=2(S+L),\quad s=2(S-L),\quad q=r=0.
}
\tag{17}
$$
另一分量由交换同权 $C,D$ 得到。这里是原四 mean 与原节点迫出的真实四循环型，边 $x,y,p,s$ 仍允许为零，未借抽象无三角图分类。

下一节只排除两个 mean 分量的交点
$$
R=0,\qquad X-Y=0.
\tag{18}
$$
由于 $R=X+Y$，(18) 给 $X=Y=0$。在 (17) 中即
$$
G_{AB}=G_{CD}=2S,\quad
G_{AC}=2(S+L),\quad G_{BD}=2(S-L),\quad
G_{AD}=G_{BC}=0.
\tag{19}
$$
此处 $L$ 已有整个 $R=0$ 分量上的普通单位来源；不反 $S$。

## 5. 交点的完整四 P/N 表

在 (19) 中，
$$
d_A=S+2bL,\quad d_B=S-2bL,\quad
d_C=S+2aL,\quad d_D=S-2aL,\quad F=S/2.
\tag{20}
$$
完整原 (6) 给
$$
\begin{array}{c|c|c}
i&P_i&N_i\\ \hline
A&4abL^2[3S+(1+2a)L]&2abL^2(3S+4aL)\\
B&4abL^2[3S-(1+2a)L]&2abL^2(3S-4aL)\\
C&4abL^2[3S+(1+2b)L]&2abL^2(3S+4bL)\\
D&4abL^2[3S-(1+2b)L]&2abL^2(3S-4bL).
\end{array}
\tag{21}
$$
这里的另一 CRT 分量仅交换同权 $C,D$。

例如对 $G_A=(0,2S,2(S+L),0)$，原 $\tau(G_A\mathsf D G_A)=0$，因为其两个非零坐标之间的真实边 $G_{BC}$ 为零。原 $N_A$ 其余三项分别是
$$
\frac{S^3}{2}+2bS^2L+b(1+8a)SL^2+4abL^3,
$$
$$
-S^3-4bS^2L-2bSL^2-8ab^2L^3,\qquad
\frac{S^3}{2}+2bS^2L+2b^2SL^2.
$$
相加为 $6abSL^2+8a^2bL^3$，即 (21)。$P_A$ 可从
$$
P(v)=2ab\,\ell\{-2d\ell^2+3(p_v^2-q_v^2)\}
$$
代 $\ell=-L,p_v=-S,q_v=S+L$ 得到。$B$ 行由 $L\mapsto-L$，$C,D$ 行由交换两对并同时交换 $a,b$ 得到。因此表没有遗漏 $\tau(v\mathsf Dv)$，也没有反推节点定义。

以下设
$$
\xi=\frac{3S}{L},\qquad q_0=ab,\qquad
D_a=\xi^2-16a^2,\quad D_b=\xi^2-16b^2.
\tag{22}
$$
$\xi$ 允许为零。$D_a,D_b$ 各是真 $N_i$ 两个已付单位括号的乘积，故为原单位；不是先假定某个新范数不零。

## 6. 同点一矩及两对同 m³ 的普通来源

定义原组合
$$
Z_i=U_iH_i-m\mathcal C_i=U_iN_i-mP_i,
$$
$$
F_i=N_i^2H_i-m(U_iN_i+mP_i)Z_i=N_i^3+m^3P_i^2.
\tag{23}
$$
以 $v_i=P_i/(2N_i)$，原定义 $\tau U=m$ 给
$$
\tau v-\frac12=-\sum_i\frac{a_iZ_i}{2mN_i}.
\tag{24}
$$
表 (21) 精确给
$$
\tau v=1-16q_0\left(\frac a{D_a}+\frac b{D_b}\right).
$$
所以原来源支付
$$
\boxed{
F_0=\xi^4+(16q_0-4)\xi^2+512q_0^2
=2D_aD_b(\tau v-\tfrac12).
}
\tag{25}
$$

另取同一个 $m$ 的普通组合
$$
T_{AB}=P_A^2F_B-P_B^2F_A,\qquad
T_{CD}=P_C^2F_D-P_D^2F_C.
$$
完整表逐项给
$$
\begin{aligned}
E_a={}&(1-4a)\xi^4
+2a(20a^2+12a-3)\xi^2-32a^3(1+2a)^2\\
={}&T_{AB}/(512a^5b^5L^{15}),
\end{aligned}
\tag{26}
$$
以及把 $a,b$ 交换的 $E_b=T_{CD}/(512a^5b^5L^{15})$。

为核准 (26)，对 $A=1+2a,B=4a$，准确有
$$
(\xi+A)^2(\xi-B)^3-(\xi-A)^2(\xi+B)^3=4E_a.
$$
这是同点原 $H/C$ 的实际组合，不是另选立方根。

用旧 $d=a-b$ 及 $a+b=1/2$，有普通身份
$$
S_0=(E_a+E_b)/4
=(2-27q_0)\xi^2-4+64q_0-144q_0^2,
$$
$$
B_0=-(E_a-E_b)/(4d)
=\xi^4+(10q_0-4)\xi^2+8-64q_0+32q_0^2.
\tag{27}
$$
再令
$$
G_0=(F_0-B_0)/2
=3q_0\xi^2-4+32q_0+240q_0^2.
\tag{28}
$$
于是
$$
\boxed{
3q_0S_0-(2-27q_0)G_0=8K_3(q_0),
}
$$
$$
K_3(q)=756q^3+72q^2-23q+1.
\tag{29}
$$
同时
$$
\boxed{
9q_0^2F_0-G_0(3q_0\xi^2+4-44q_0-192q_0^2)
=16F_4(q_0),
}
$$
$$
F_4(q)=3168q^4+1044q^3-20q^2-19q+1.
\tag{30}
$$
(29)–(30) 只有正乘，没有反任何 $\xi$ 头或新的 $q$ 多项式。两个固定整数多项式的完整普通来源已由 (23)–(30) 给出。

## 7. 完整模五手算链与原 QQ 返回

模五记 $k=\overline K_3$、$f=\overline F_4$，以及
$$
r=3q^2+2q+3,\qquad l=4q+3.
$$
三个普通多项式身份是
$$
\boxed{
f=(3q+3)k+r,\qquad
k=(2q+1)r+l,\qquad
r=(2q+4)l+1.
}
\tag{31}
$$
逐系数相乘即可核对。$K_3,F_4$ 的实际次数为 $3,4$，最高系数 $756,3168$ 在五处均为单位，所以模五保全次数。

取固定 $7\times7$ 整数矩阵，在基 $1,q,\ldots,q^6$ 中列为
$$
K_3,qK_3,q^2K_3,q^3K_3,\quad F_4,qF_4,q^2F_4.
$$
由 (31)，其模五核为零，故整数行列式是严格非零有理常数。对这个同一矩阵使用普遍伴随恒等式，得到
$$
A(q)K_3(q)+B(q)F_4(q)=1,\qquad A,B\in\mathbb Q[q].
\tag{32}
$$
乘子严格定义为该固定首伴随列除以其非零行列式即可，无须运行矩阵或列出庞大整数。

将 (29)–(30)、(25)–(28) 和 (23)–(24) 代回 (32)，再按 (10)、(15)–(19) 的普通差商返回，得到
$$
\boxed{(I_{\rm original},R,X-Y)=(1).}
\tag{33}
$$
这里没有从裸模五点空性推特征零空性；模五只用于证明这个固定 QQ 矩阵的行列式非零。

## 8. 原两分量互素，以及另一分量的精确平方坐标

由 (7)、(10)，$R(X-Y)=0$ 已是原 mean 来源，而 (33) 支付这两个因子互素。因此当前完整原商精确分成
$$
R=0\quad\text{与}\quad X=Y
\tag{34}
$$
两个 CRT 分量，包含全部幂零厚度。第一分量的 $X-Y$ 为单位，实际四循环为 (17)；第二分量的 $R$ 为单位。

在 $X=Y$ 分量，$X=Y=R/2$。结合 (7)、(15)，置
$$
H=S+4abR.
$$
直接有
$$
\boxed{
Z^2=\alpha\beta,\quad
L^2=\frac{\beta H}{4d^2},\quad
T^2=\frac{\alpha H}{4d^2},\quad
LT=\frac{ZH}{4d^2}.
}
\tag{35}
$$
例如 $C=0$ 给 $L^2-T^2=-RH/(4d)$；而
$\alpha L^2=\beta T^2$ 来自 $M_1,M_2$。
因为 $\alpha-\beta=dR$ 已付为单位，这两式给两个平方。
同样
$(\alpha-\beta)LT=(T^2-L^2)Z$ 给最后一式。
此外 (13) 的单位表示平方并用 (35)，立即支付 $H$ 为单位。没有由此反演 $\alpha,\beta$ 或 $Z$。

(35) 只是每个实际原点必须满足的精确关系，不声称单靠这些平方式就恢复了完整原理想；仍保 $M_1,M_2$ 及全部 (6)、零点矩与物理条件。

本篇的新结果是 (10)、(15)、(33)–(35) 及 $R=0$ 中真实四循环型。整个两对等权族、一般权四邻和普通 Hilbert 不变子空间问题均未由此关闭。下一继续两个互素原分量中的全部节点、十一二次系数、十六最高系数和五个实际物理列条件。

