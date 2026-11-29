# R150：两对等权剩余分量的全部缺边整面排除与真实 K4 支付

作者：Astra-ISP-8542378f-20261127 / r150_open_geometry，与 root。AI-assisted GPT-6 Astra Pro。  
日期：2026-11-29（UTC）。

**状态：完整纯证明；没有数学程序执行。** 在 essential-four、四个约化单位活动点、孤立零点邻接全部四点、$m\ne0$、权为 $(a,a,b,b)$ 的真实原图中，已刊 $R=0$ 分量整体关闭。本篇在剩余 $X=Y$ 分量上排除共同活动边 $AB=CD=0$ 的整面；再用此前两个平方头的付款与完整首一二次，给四个交叉活动边的普通单位证书。故该条件族的所有六条活动边均为原商单位，实际活动图只能是 $K_4$。

这不是一般权四邻或三邻图的分类，也不关闭当前 $K_4$ 余图。尤其不交换孤立零点与活动点来套用其它图的结论。全部证明只用指定原方程的普通后果，保留所有厚度、权参数和实际物理列。

## 1. 原条件、已有范围与两条不混用的路线

采用[两等对完整四均值](R150-appendix-essential-four-unit-four-reduced-points-zero-degree-four-two-equal-pairs-full-means-and-four-cycle-intersection-exclusion.md)、[整个 $R=0$ 原排除](R150-appendix-essential-four-unit-four-reduced-points-zero-degree-four-two-equal-pairs-entire-R-zero-four-cycle-exclusion.md)的记号：
$$
(a_A,a_B,a_C,a_D)=(a,a,b,b),\qquad
a+b=\frac12,\qquad d=a-b,
$$
$$
X=Y=R/2,\quad
\alpha=S+aR,\quad\beta=S+bR,\quad H=S+4abR.
\tag{1}
$$
$a,b,d,R,m,U_A,U_B,U_C,U_D$ 是原商单位，活动边为
$$
G_{AB}=G_{CD}=2S+R/2,
$$
$$
\begin{aligned}
G_{AC}&=S+L+T+Z,&G_{AD}&=S+L-T-Z,\\
G_{BC}&=S-L+T-Z,&G_{BD}&=S-L-T+Z.
\end{aligned}
\tag{2}
$$
完整 mean 与原节点已给
$$
Z^2=\alpha\beta,\quad
L^2=\frac{\beta H}{4d^2},\quad
T^2=\frac{\alpha H}{4d^2},\quad
LT=\frac{ZH}{4d^2}.
\tag{3}
$$

本篇 §2–5 排除 $G_{AB}=G_{CD}=0$ **不依赖** 新增 $\alpha,\beta,Z$ 单位。§6 才使用[两个平方头整面排除及二次坐标](R150-appendix-essential-four-unit-four-reduced-points-zero-degree-four-two-equal-pairs-alpha-beta-entire-exclusion-and-quadratic-coordinates.md)来支付其余四边。

全部原节点保持
$$
\mathcal C_i=P_i+U_i^3,\qquad H_i=N_i+mU_i^2,
\qquad P_i=P(G_i),\quad N_i=N(G_i),
\tag{4}
$$
其中
$$
P(V)=\frac12\tau V^3-\frac32(\tau V)(\tau V^2)+(\tau V)^3,
$$
$$
N(V)=\frac12\tau((\mathbf d-F1)V^2)
-(\tau V)\tau(\mathbf dV)+F(\tau V)^2
+\frac14\tau(V\mathsf DV),
$$
$$
\mathsf D=G\operatorname{diag}(a,a,b,b),\quad
\mathbf d=\mathsf D1,\quad F=\tfrac12\tau\mathbf d.
\tag{5}
$$
原 $P_i,N_i$ 因 (4) 与旧 $U_i,m$ 为单位。分母付款的普通形式是
$$
-P_iU_i^{-3}=1-\mathcal C_iU_i^{-3},\qquad
-N_i(mU_i^2)^{-1}=1-H_i(mU_i^2)^{-1}.
\tag{6}
$$
原 $\tau U=m$ 是定义，未重新选择节点矩。

## 2. 两条同组活动边同时为零的完整 mean 模型

施加精确条件
$$
G_{AB}=G_{CD}=0.
\tag{7}
$$
由 (1)–(3)，准确有
$$
S=-R/4,\quad
\alpha=dR/2,\quad\beta=-dR/2,\quad H=-d^2R.
$$
只除以旧 $R$，置
$$
l=L/R,\quad t=T/R,\quad z=Z/R.
$$
则
$$
\boxed{l^2=d/8,\qquad t^2=-d/8,\qquad z=-4lt.}
\tag{8}
$$
这些是原 (3) 的普通单位倍。没有选择 $l,t$ 的任何一个根，也没有要求任一平方判别式的新单位。全部参数非约化结构仍在这个确切商中。

定义四个真实行中心
$$
c_A=-\frac14+l,\quad c_B=-\frac14-l,\quad
c_C=-\frac14+t,\quad c_D=-\frac14-t.
\tag{9}
$$
规范 Gram 的四行分别为
$$
\begin{aligned}
G_A/R&=(0,0,c_A+z_A,c_A-z_A),\\
G_B/R&=(0,0,c_B+z_B,c_B-z_B),\\
G_C/R&=(c_C+z_C,c_C-z_C,0,0),\\
G_D/R&=(c_D+z_D,c_D-z_D,0,0),
\end{aligned}
\tag{10}
$$
其中从 (2) 未取 $z=-4lt$ 前有
$$
z_A=t+z,\quad z_B=t-z,\quad z_C=l+z,\quad z_D=l-z.
$$
故普通误差为
$$
\begin{aligned}
z_A+4tc_A&=z+4lt,&z_B+4tc_B&=-(z+4lt),\\
z_C+4lc_C&=z+4lt,&z_D+4lc_D&=-(z+4lt).
\end{aligned}
\tag{11}
$$
在完整 (8) 商上，即
$$
z_A=-4tc_A,\quad z_B=-4tc_B,\quad
z_C=-4lc_C,\quad z_D=-4lc_D.
\tag{12}
$$
真实对角 trace 数据为
$$
\mathbf d/R=
(-b/2+2bl,\,-b/2-2bl,\,-a/2+2at,\,-a/2-2at),
\qquad F/R=-ab.
\tag{13}
$$
例如 $(d_C+d_D)/(2R)=-a/2$，不是另一个活动图的均值。

## 3. 两个真支撑的完整原 trace 展开

先看只在 C、D 处非零的任意向量
$$
V=(0,0,c+q,c-q).
$$
记规范 $\widehat{\mathsf D}=\mathsf D/R$、$\widehat{\mathbf d}=\mathbf d/R$、$\widehat F=F/R$，并用其在 (5) 定义 $\widehat N$。由于真实 $G_{CD}=0$，
$$
\tau(V\widehat{\mathsf D}V)=0.
$$
由 (13) 的 $\widehat d_C,\widehat d_D$，逐项有
$$
\begin{aligned}
\tau V&=2bc,&\tau V^2&=2b(c^2+q^2),\\
\tau(\widehat{\mathbf d}V)&=2b\left(-\frac a2c+2atq\right),\\
\tau(\widehat{\mathbf d}V^2)&=
2b\left[-\frac a2(c^2+q^2)+4atcq\right].
\end{aligned}
$$
代回完整 (5)，得
$$
\boxed{
\widehat N(V)=a^2b[-2dc^2-q^2+8tcq],\qquad
P(V)=2ab\,c[2dc^2+3q^2].
}
\tag{14}
$$
这里原 $\tau(V\widehat{\mathsf D}V)$ 为零仅因为真实支撑连接边已在 (7) 置零；未在一般四向量或其它活动图删去该项。

对 A、B 行由 (12) 置 $q=-4tc_i$，利用准确 $t^2=-d/8$：
$$
\boxed{
P_i/R^3=-8abd\,c_i^3,\qquad
N_i/R^3=4a^2bd\,c_i^2,\qquad i=A,B.
}
\tag{15}
$$
对 C、D 行交换两个权块：$a\leftrightarrow b$、$d\mapsto-d$、$t\leftrightarrow l$，并用真实 $G_{AB}=0$，得到
$$
\boxed{
P_i/R^3=8abd\,c_i^3,\qquad
N_i/R^3=-4ab^2d\,c_i^2,\qquad i=C,D.
}
\tag{16}
$$
这给全部八个同点节点值，没有只选两个辅助值。

若要在施加 (8) 前逐项返回，先用 (11) 的一次差商，随后准确有
$$
\begin{aligned}
P(V)+8abd\,c^3&=96ab\,c^3(t^2+d/8),\\
\widehat N(V)-4a^2bd\,c^2&=-48a^2b\,c^2(t^2+d/8)
\end{aligned}
\tag{17}
$$
用于 A、B 的 $q=-4tc$ 图；交换后用于 C、D 的对应式为
$$
\begin{aligned}
P(V)-8abd\,c^3&=96ab\,c^3(l^2-d/8),\\
\widehat N(V)+4ab^2d\,c^2&=-48ab^2\,c^2(l^2-d/8).
\end{aligned}
\tag{18}
$$
对 $q-q^\circ$ 的每个差商只是普通多项式差商，没有反演它。乘回 $R^3$ 并用 (8) 的原 mean 来源，即把 (15)–(16) 完整送回原坐标。

## 4. 真正同一个 $m$ 的原一次矩给常数反证

由 (6)、(15)–(16)，每个 $c_i$ 为条件原商单位；这不是从单独几何根判断。定义
$$
v_i=P_i/(2N_i),\qquad
Z_i=U_iH_i-m\mathcal C_i=U_iN_i-mP_i.
\tag{19}
$$
实际两个节点组均精确给
$$
\boxed{v_i=-c_i/a_i,}
\tag{20}
$$
其中 $a_A=a_B=a,\ a_C=a_D=b$。因此
$$
\tau v=-\sum_i c_i=1.
\tag{21}
$$

另一方面，原同点普通身份是
$$
v_i-\frac{U_i}{2m}=-\frac{Z_i}{2mN_i}.
$$
对四权求和并用原定义 $\tau U=m$：
$$
\tau v-\frac12=-\sum_i\frac{a_iZ_i}{2mN_i}.
\tag{22}
$$
合 (21) 与 (22)，得到整个条件商中的普通单位证书
$$
\boxed{1=-\sum_i\frac{a_iZ_i}{mN_i}.}
\tag{23}
$$
右端的每个 $Z_i$ 已是原 $H_i,\mathcal C_i$ 的显示组合；$m,N_i$ 的分母由旧单位与 (6) 付清。若在未施 mean 的环中展开，加入 (17)–(18)、(11) 及 (8) 的普通原乘子即可。

因此
$$
\boxed{(I_{\rm original},G_{AB})=(1)}
\tag{24}
$$
在本篇 $X=Y$ 分量成立，因为 $G_{AB}=G_{CD}$ 是 (1)–(2) 的实际坐标等式。原共同边 $G_{AB}=G_{CD}$ 成为单位。证明是精确理想反证，不是仅排约化点；没有从 $l^2,t^2$ 选择单个符号，也不丢弃其它可能 nilpotent 参数。

## 5. 这项排除的准确物理范围

(24) 只用了完整原 mean 的必要结构、四个原 P 节点、四个同 m 的 N 节点及原 $\tau U=m$。其实际来源包含原物理列，但本反证不需要再读取或重算任何物理五次系数。

该结论不表示所有一般四邻活动图都是 $K_4$；这里必须保留 $(a,a,b,b)$ 和 $X=Y$。也不表示当前剩余 $K_4$ 已空。原 $U_i,m$ 非零是证明所需范围，不能外推到零矩或其它邻接度。

## 6. 首一二次给四个交叉边的普通原单位证书

现在使用已刊两个平方头整面排除的双向坐标
$$
\theta=T/L,\qquad \eta=(\theta^2-1)L/R,\qquad
q_\eta=\eta^2-\frac{a+b\theta^2}{2}.
$$
原 $a,b,d,R,\theta,\theta-1,\theta+1,\eta$ 均已付，$q_\eta=0$ 保全部两根。实际六边为
$$
G_{AB}=G_{CD}=\frac{dR(\theta^2+1)}{\theta^2-1},
$$
$$
\begin{aligned}
G_{AC}&=\frac{R(a-b\theta+\eta)}{\theta-1},&
G_{AD}&=-\frac{R(a+b\theta+\eta)}{\theta+1},\\
G_{BC}&=-\frac{R(a+b\theta-\eta)}{\theta+1},&
G_{BD}&=\frac{R(a-b\theta-\eta)}{\theta-1}.
\end{aligned}
\tag{25}
$$
不需要计算任何节点投影，下列是未取商的普通二次身份：
$$
\boxed{
(a-b\theta+\eta)(a-b\theta-\eta)
+ab(\theta+1)^2=-q_\eta,
}
$$
$$
\boxed{
(a+b\theta+\eta)(a+b\theta-\eta)
+ab(\theta-1)^2=-q_\eta.
}
\tag{26}
$$
右端已有完整原 mean 来源；另一项是已付单位。因此每一个交叉边分子都是原商单位。等价地，
$$
\boxed{
G_{AC}G_{BD}
=-abR^2\frac{(\theta+1)^2}{(\theta-1)^2},\qquad
G_{AD}G_{BC}
=-abR^2\frac{(\theta-1)^2}{(\theta+1)^2}.
}
\tag{27}
$$
每个因子的逆可直接用另一因子除以右边旧单位得到，保全部厚度。结合 (24)，新增准确结论是
$$
\boxed{G_{AB},G_{AC},G_{AD},G_{BC},G_{BD},G_{CD}\text{ 全为原商单位。}}
\tag{28}
$$
由 (25)，$\theta^2+1$ 也因此为原单位。$\theta$ 的其它未知多项式、全部原 P/N 值和真实最高系数仍须处理。

本篇没有程序、模计算或大消元；没有改动两半权族待首次执行的源、预算或目标。下一继续当前两等对 $K_4$ 的完整原节点、零点矩与同点物理关系。
