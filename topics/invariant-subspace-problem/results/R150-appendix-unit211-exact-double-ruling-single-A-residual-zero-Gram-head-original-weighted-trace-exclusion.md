# unit211 单活动余根 H(A)=0 的真实双点 Gram 头零面：四原 mean 与完整加权 P−2N 迹的普通排除

日期：2026-11-30（UTC）。会话 Astra-ISP-8542378f-20261127。AI-assisted GPT-6 Astra Pro。

**完整纯证明；数学程序执行 0 次。** 本篇仍在固定原 $K$、真实活动代数 $2A+B+C$、光滑 $(1,4)$、单位点原像 $R$、精确二重 ruling 的同一原图。令 $H$ 为该图的整个余二次，$\mathfrak r=G_{11}$ 为真实双点一次向量的自配对。本篇证明
$$
\boxed{I_{\rm phys}+(H(A),\mathfrak r)=(1).}
\tag{1}
$$
这里 $I_{\rm phys}$ 包含全部原最高、二阶、均值梯度及所有实际定义。证明保留所有权重边界、全部幂零厚度和原尺度，不在外部 $R$ 或 $H$ 的另一根使用 mean。

核心是原 $H(A)=0$ 先付 $J_A=DN(1)[g_A]=0$。在 $\mathfrak r=0$ 上，实际 ruling 的一阶楔积付 $pt-qs$；四个真实 mean 随后恢复一个单参数 Gram 模型。最后完整加权原迹 $\tau(P-2N)$ 等于一个显示的已付单位，从而普通返回 $1$。不需要求取任何有限位置根，也不需要执行先前的九十六维必要位置模型。

## 1. 原来源、完整式与当前范围

使用以下已刊原证明：

- [一般 R 完整十六最高系数、nilpolar 恢复及六几何式](R150-appendix-unit211-general-R-complete-sixteen-highest-original-nilpolar-trace-recovery-and-six-geometric-equations.md)，发表 blob b67633c1e975b6513a2d65d672b9f12d56ea3158；
- [一般 R 完整 N、六 Gram 逆及十三线性相容式](R150-appendix-unit211-general-R-complete-original-N-mean-six-Gram-inverse-and-thirteen-linear-compatibilities.md)，发表 blob a5be88d5ad766175a70d02ef6157b602a98308e7；
- [精确二重 ruling 的 A、B / A、C 活动余根普通排除](R150-appendix-unit211-exact-double-ruling-active-residual-A-B-A-C-original-collision-exclusion.md)，blob 8b0328b6863636c22d7c389dbd661994699b132d，尤其其真实 $J_i$ 来源与 $u,p,q,p-q$ 付款；
- [第二原中心及 canonical quartic pencil](R150-appendix-unit211-one-four-double-contact-second-original-center-phase-descent-and-third-contact-position-model.md)，blob c43abc1d8415df4ab1ca01ef0589f3000767de85；
- 完整最高、二阶梯度原稿 e0aecf8e987eebcf2de25d7df242d0685a0ce2c7 与完整 mean 原稿 e335e14741b31331dc08085f895b28ba92943d6b。

原活动迹为
$$
\tau(h)=a h_0+d h_1+b h_B+c h_C,\qquad a+b+c=1,
\tag{2}
$$
其中 $d,b,c$ 是旧单位，$a$ 不预先取逆。实际 Gram 为
$$
G=
\begin{pmatrix}
0&0&p&q\\
0&\mathfrak r&s&t\\
p&s&0&l\\
q&t&l&0
\end{pmatrix}.
\tag{3}
$$
其四行是同一个固定 $K$ 的真实 value、true dual、B、C 配对，不能改成自由 Gram。定义
$$
D h=\tau_T(G(\,\cdot\,,T)h(T)),\qquad
\mathbf d=D1,\qquad f=\tau(\mathbf d)/2.
$$
完整原三次、二次型为
$$
P(h)=\frac12\tau(h^3)-\frac32\tau(h)\tau(h^2)+\tau(h)^3,
$$
$$
N(h)=\frac12\tau((\mathbf d-f)h^2)
-\tau(h)\tau(\mathbf dh)+f\tau(h)^2+\frac14\tau(hDh).
\tag{4}
$$
最后的 $D$ 项始终保留。

记 $g_i$ 为 (3) 的真实活动行，$U$ 为真实零列在活动代数中的值，$m=\tau U$，$\rho$ 为旧零尺度参数。完整原源包括
$$
F_{P,i}=P(g_i)+\rho U_i^3,\qquad
F_{N,i}=N(g_i)+\rho mU_i^2,
\tag{5}
$$
这里双点包括真实一次系数，连同原值加项与活动 $L'$；它们由全部最高、二阶系数通过实际 Hermite 求值取得。另有
$$
P(U)=0,\qquad E_Z:=\tau(U^2)-2m^2=0.
\tag{6}
$$
第一式是完整最高恒等在原 $Z$ 的值，因为原 $U(Z)=K(Z,Z)=0$。没有在外部单位点新增条件。

四个真实 mean 是
$$
E_i=e_i-2(D\mathbf d)_i-2\mathbf d_i^2+4f\mathbf d_i,\qquad
e_i=\tau_T(G(i,T)^2).
\tag{7}
$$
$E_1$ 是 (7) 在双点的真一次项。已刊真实五列左逆将 $E_0,E_1,E_B,E_C,E_Z$ 与全部原 mean 梯度双向普通联系。

## 2. H(A)=0 的原 J_A 来源及旧支持付款

在适配 $R=[1:0]$ 的实际四基中
$$
q=(XF,YF,XY^2H,Y^3H),\qquad
\mathcal U=YV,\qquad q(R)=\kappa1.
\tag{8}
$$
$F(R),H(R),\kappa$ 与实际无基点 resultant 均为旧单位。所有四列与真实 germ 同步运输同一个 $K$。

写真实活动行
$$
g_i=f_i(S_i,1,0,0)+h_i(0,0,S_i,1),\qquad
h_i=\gamma_iH(S_i).
$$
若 $n_{02},n_{03}$ 是实际二次型 $N$ 的两个相应混合系数，完整未取商身份为
$$
\boxed{
J_i:=DN(1)[g_i]
=\frac{f_i}{\kappa F_0}[Y]\mathscr N(1,Y)
+\frac{F_0}{\kappa}h_i(S_i n_{02}+n_{03}),
}
\tag{9}
$$
$F_0=F(R)$，$\mathscr N=N(q)+\rho m\mathcal U^2$。这是最高一次 $R$-jet 的原来源，不是外部 mean。于是本面 $H(A)=0$ 上 $J_A=0$ 普通成立。

原 $H(A)=0$ 与无基点身份支付 $F(A)$；故 $U_A$ 也是单位。设
$$
u=bp+cq,\qquad g_A=(0,0,p,q).
$$
完整恒等式为
$$
\boxed{
u(2u-p)(2u-q)
=-2P(g_A)+(p+q-3u)(E_0+4J_A).
}
\tag{10}
$$
由 (5)、$\rho U_A^3$ 旧单位，右边在原商上是单位。因此 $u,2u-p,2u-q$ 各为单位。再用
$$
bp(p-q)=E_0+4J_A+u(2u-q),\qquad
cq(q-p)=E_0+4J_A+u(2u-p)
\tag{11}
$$
支付 $p,q,p-q$，不先选任何原根。

本面还由原 ruling 支付 $H'(A)$。实际 $A$ 值极式在 (8) 中为
$F(c_0T+c_1)+H(c_2T+c_3)$，$c_0$ 因其在 $R$ 的值是 $\kappa$ 而为单位。其在 $A$ 的真实值、一次导数均为零。模 $H(A)$，先得 $c_1=-Ac_0$，再得
$$
H'(A)(c_2A+c_3)=-c_0F(A).
\tag{12}
$$
故 $H'(A)$ 为单位；全部误差只来自这两个真实原自极值和 $H(A)$。

现在施 $\mathfrak r=0$。在物理四坐标中
$$
g_A=(0,0,p,q),\qquad g_1=(0,0,s,t).
$$
实际 ruling 四基的值与导数具有一个楔积坐标 $F(A)H'(A)$，由 (12) 是单位。原 GL4 frame、真实双点导数尺度及其 value 加项给两套楔积的可逆普通运输；value 加项不改变楔积。物理楔积只有一个可能非零坐标，因此
$$
\boxed{\delta_G:=pt-qs\text{ 在本面是原条件单位}.}
\tag{13}
$$
这是同一实际四列的普通二阶 compound-matrix 付款，不借逐几何点的浸入判断，不把 $\mathfrak r$ 非零面也一并删除。

## 3. 只除已付单位的规范与两条线性恢复

为便于显示全部有限乘法，作以下有逆规范：
$$
p\leftarrow p/u,\quad q\leftarrow q/u,\quad
s\leftarrow ds/u,\quad t\leftarrow dt/u,\quad
l\leftarrow l/u,\quad \mathfrak r\leftarrow d^2\mathfrak r/u.
\tag{14}
$$
双点幂零基同时换成 $n/d$。于是迹导数权为 $1$，且 $bp+cq=1$。这里是对实际 Gram 数的有逆代换，不更换固定 $K$ 或另造自由矩阵。

所有 mean 除以 $u^2$，双点一次项另乘 $d$；所有节点三次及下文加权三次迹除以 $u^3$。$J_A$ 除以 $u^2$。完整零数据同除 $u$，$\rho$ 不改。故恢复 (14) 后，每个身份只多旧 $d,u$ 的正幂。

以下重复使用小写字母表示规范量，令
$$
\delta_p=p-q,\qquad \Sigma=p+q,\qquad \Pi=pq,\qquad \Delta=\Sigma-2,
$$
$$
v=bs+ct,\quad x=ap+s+cl,\quad y=aq+t+bl.
$$
由真实定义，在 $\mathfrak r=0$ 上准确有
$$
\mathbf d=(1,v,x,y),\qquad f=a+v+bcl.
\tag{15}
$$
$E_0=J_A=0$ 给
$$
bp+cq=1,\qquad bp^2+cq^2=2.
$$
因此只用旧 $p,q,\delta_p$ 逆，
$$
\boxed{
b=\frac{2-q}{p\delta_p},\qquad
c=\frac{p-2}{q\delta_p},\qquad
b+c=\frac{\Delta}{\Pi}=1-a,\qquad
bc\delta_p^2=1-2a.
}
\tag{16}
$$
前两条的未取商误差正由 (11) 给出。

$J_A=0$ 再给
$$
bps+cqt=2v-bcl\Delta.
$$
连同 $bs+ct=v$，普通二行逆恢复
$$
\boxed{
s=pv-\frac{cl\Delta}{\delta_p},\qquad
t=qv+\frac{bl\Delta}{\delta_p}.
}
\tag{17}
$$
其行列式是旧 $bc\delta_p$。由此
$$
\boxed{
pt-qs=\frac{l\Delta}{\delta_p}.
}
\tag{18}
$$
(13) 因而支付 $l$ 与 $\Delta$ 各自为单位。

令
$$
\zeta=\frac{l}{\delta_p^2};
\tag{19}
$$
$\zeta$ 是本面已付单位，不是旧位置相位。利用 (15)–(17)，还得到
$$
\boxed{x=pf-\frac{cq\,l}{\delta_p},\qquad
y=qf+\frac{bp\,l}{\delta_p}.}
\tag{20}
$$

## 4. 真双点 mean 与两个简单 mean 的完整恢复

真一次 mean 不能换成 $g_1$ 的平方。由 (7) 的实际交叉式，
$$
E_1=2(bps+cqt)-2(bsx+cty)-4v+4fv.
$$
按 (16)–(20) 直接展开，
$$
bsx+cty=2fv-bcfl\Delta+\frac{bcl^2\Delta}{\delta_p^2},
$$
故
$$
\boxed{
E_1=2bcl\Delta(f-1-\zeta).
}
\tag{21}
$$
全部因子已付，得到 $f=1+\zeta$。此时
$$
\boxed{
x=p+2\zeta,\quad y=q+2\zeta,\quad
v=1-a+2a\zeta.
}
\tag{22}
$$

下面列出两简单 mean 的原展开，保全部 $D\mathbf d$ 项：
$$
\begin{aligned}
e_B&=2px-ap^2-2pcl+cl^2,&
(D\mathbf d)_B&=x+pv+cl(y-1),\\
e_C&=2qy-aq^2-2qbl+bl^2,&
(D\mathbf d)_C&=y+qv+bl(x-1).
\end{aligned}
\tag{23}
$$
将 (22) 代入 (7)，令
$$
T=\delta_p^2\zeta\{(\delta_p^2-4)\zeta-2(\Sigma-1)\}.
$$
得到准确两式
$$
\boxed{
E_B=ap(2-p)+4\zeta(1-ap)+cT,\qquad
E_C=aq(2-q)+4\zeta(1-aq)+bT.
}
\tag{24}
$$
两条有用的普通组合为
$$
\boxed{
bE_B-cE_C=-2bc\delta_p\{a\Pi+2\Delta\zeta\},
}
$$
$$
\boxed{
bE_B+cE_C=
2\zeta(1-2a)\{(\delta_p^2-4)\zeta-2\Delta\}.
}
\tag{25}
$$
这里 $1-2a=bc\delta_p^2$ 已由 (16) 是单位，未跳过该头零面。

由 $\Delta=(1-a)\Pi$，第一式给
$$
a(2\zeta-1)=2\zeta.
\tag{26}
$$
因 $\zeta$ 已付，(26) 同时支付 $a$、$2\zeta-1$。进而
$$
a=\frac{2\zeta}{2\zeta-1},\quad
1-a=-\frac1{2\zeta-1},\quad
1-2a=-\frac{2\zeta+1}{2\zeta-1}.
$$
所以 $2\zeta+1$ 也是单位。

记 $w=2\zeta-1$。从 $\Pi=-w\Delta$、
$\delta_p^2=\Sigma^2-4\Pi$，有
$\delta_p^2-4=\Delta(\Delta+8\zeta)$。第二式 (25) 只约已付 $\Delta$，给
$\zeta\Delta+8\zeta^2-2=0$。最终整个 mean 模型恢复为
$$
\boxed{
\begin{aligned}
a&=\frac{2\zeta}{2\zeta-1},&
f&=1+\zeta,& v&=2\zeta+1,\\
\Delta&=\frac2\zeta-8\zeta,&
\Sigma&=2+\frac2\zeta-8\zeta,&
\Pi&=\frac{2(2\zeta-1)^2(2\zeta+1)}{\zeta},\\
\delta_p^2&=\frac4{\zeta^2}-12,&
l&=\delta_p^2\zeta,&
x&=p+2\zeta,\quad y=q+2\zeta.
\end{aligned}}
\tag{27}
$$
保留整个 $p,q$ 二次及 $\delta_p$；没有选择平方根。证明只需
$\zeta,2\zeta-1,2\zeta+1$ 为单位，不反演 $f=1+\zeta$。

## 5. 完整加权迹的原 source：包括双点一次项

定义
$$
\mathcal T=\tau_i\bigl(P(g_i)-2N(g_i)\bigr),\qquad
\mathcal S_3=\tau_i\tau_jG(i,j)^3.
\tag{28}
$$
迹 $\tau_i$ 包括 $a$ 倍 A 值和真实 A 一次系数，不是四个简单点的求和。

(4) 的完整三次、二次式给未取 mean 商的恒等式
$$
\begin{aligned}
\mathcal T={}&\frac{\mathcal S_3}{2}
-\frac52\tau(\mathbf d e)+\tau(\mathbf d^3)
+f\operatorname{tr}D^2
+2\tau(\mathbf dD\mathbf d)-2f\tau(\mathbf d^2)
-\frac12\operatorname{tr}D^3.
\end{aligned}
\tag{29}
$$
这里 $\operatorname{tr}D^2=\tau e$，而循环三核收缩正是 $\operatorname{tr}D^3$。双点 Frobenius 配对也包含在该真实算子迹中。

设
$$
\mathcal T_0=
\frac{\mathcal S_3}{2}
-3\tau(\mathbf dD\mathbf d)-4\tau(\mathbf d^3)
+12f\tau(\mathbf d^2)-8f^3-\frac12\operatorname{tr}D^3.
$$
由 (7)，全程不先设 $E=0$，有
$$
\boxed{
\mathcal T=\mathcal T_0+
\tau\bigl((f-\tfrac52\mathbf d)E\bigr).
}
\tag{30}
$$
例如本规范的后一项准确为
$$
\left[a(f-\tfrac52)-\tfrac52v\right]E_0
+(f-\tfrac52)E_1
+b(f-\tfrac52x)E_B+c(f-\tfrac52y)E_C.
$$
这明确保真双点的一次乘积项。

再用 (5)–(6)，另有完整普通身份
$$
\boxed{
\mathcal T=
\tau(F_P)-2\tau(F_N)-2\rho P(U)-\rho m E_Z.
}
\tag{31}
$$
因为
$2P(U)+mE_Z=\tau U^3-2m\tau U^2$，(31) 逐项成立。$P(U)$ 是原 $Z$ 值，不是外部残余点；$\tau(F_P),\tau(F_N)$ 的双点部分按真正 Hermite 一次系数返回原全系数。由 (30)–(31)，$\mathcal T_0$ 有完整原最高、二阶、五 mean 的普通 source。

## 6. 同一真实 Gram 的五个有限迹

为可独立逐项核查，列出本规范真实算子，而不调用数值计算：
$$
D=
\begin{pmatrix}
0&0&bp&cq\\
0&0&bs&ct\\
ap+s&p&0&cl\\
aq+t&q&bl&0
\end{pmatrix}.
\tag{32}
$$
原 $\mathbf d=(1,v,x,y)$，$x=p+2\zeta,y=q+2\zeta$。所需五个量完整为
$$
\boxed{
\begin{aligned}
\tau(\mathbf d^2)&=4+6\zeta,\\
\tau(\mathbf d^3)&=11+8\zeta-8\zeta^2+2/\zeta,\\
\tau(\mathbf dD\mathbf d)&=8+16\zeta-8\zeta^3,\\
\operatorname{tr}D^3&=0,\\
\mathcal S_3/2&=-48\zeta^3-112\zeta^2-16\zeta+36+10/\zeta.
\end{aligned}}
\tag{33}
$$

给出每个值在取 (27) 前的有限展开，避免把 (33) 当作未经展示的迹表。首先
$$
T_2:=bx^2+cy^2=2+4\zeta+4(1-a)\zeta^2,
$$
$$
\tau(\mathbf d^2)=a+2v+T_2,
$$
$$
\tau(\mathbf d^3)=
a+3v+(2\Sigma-\Pi)+12\zeta+12\zeta^2+8(1-a)\zeta^3.
\tag{34}
$$
这里 $2v,3v$ 来自真实局部单位 $1+v\varepsilon$ 的平方、立方。

由 (32)，
$$
(D\mathbf d)_A=2f,\quad
(D\mathbf d)_1=2fv-bcl\Delta,
$$
且 B/C 值是 (23)。因此
$$
\boxed{
\tau(\mathbf dD\mathbf d)
=2af+6fv+T_2+
bcl\{2a\Pi-2+4\zeta(\Sigma-1)+8\zeta^2\}.
}
\tag{35}
$$
该式包含 A 的两个交叉项，不能把它们改成一个简单点项。

算子 (32) 只有经过 B、C 的三步循环；逐循环计数给
$$
\operatorname{tr}D^3=6bcl(a\Pi+pt+qs).
$$
而 (17) 给
$$
pt+qs=2\Pi v+\zeta\Delta(4-\Sigma).
\tag{36}
$$
利用 $\Pi=-(2\zeta-1)\Delta$、
$a\Pi=-2\zeta\Delta$、
$\zeta\Delta=-2(2\zeta-1)(2\zeta+1)$，(36) 的括号正好为零。

最后直接在两个活动变量中展开 $G(i,j)^3$：
$$
\mathcal S_3/2
=a(bp^3+cq^3)+3(bp^2s+cq^2t)+bcl^3.
$$
$\tau$ 的导数权准确给系数 $3$。由 (16)–(17)，
$$
bp^3+cq^3=2\Sigma-\Pi,\qquad
bp^2s+cq^2t=v(2\Sigma-\Pi)-bcl\Delta\Sigma,
$$
所以
$$
\boxed{
\mathcal S_3/2
=(a+3v)(2\Sigma-\Pi)-3bcl\Delta\Sigma+bcl^3.
}
\tag{37}
$$
(34)–(37) 只代入 (27) 即给 (33)，只用已付 $\zeta,2\zeta-1$。这些是同一个真实 G 的有限乘法，没有引入自由谱矩或平方范数。

## 7. 普通常数矛盾与所有厚度

将 (33) 和 $f=1+\zeta$ 代入 (30) 的 $\mathcal T_0$：
$$
\begin{aligned}
\mathcal T_0
={}&-48\zeta^3-112\zeta^2-16\zeta+36+10/\zeta\\
&-3(8+16\zeta-8\zeta^3)
-4(11+8\zeta-8\zeta^2+2/\zeta)\\
&+12(1+\zeta)(4+6\zeta)-8(1+\zeta)^3\\
={}&-32\zeta^3-32\zeta^2+8+2/\zeta\\
={}&\boxed{-\frac{2(2\zeta-1)(2\zeta+1)^3}{\zeta}.}
\end{aligned}
\tag{38}
$$
$\zeta,2\zeta-1,2\zeta+1$ 已分别由 (18)–(19)、(26)、(16) 支付。因此 (38) 是单位。另一方面 (30)–(31) 给它在完整原理想中。乘其已付逆即得普通 $1$，证明 (1)。

每个恢复在任意原系数环的商中进行，没有取分式域、选根或先取 reduced 支集。恢复误差的普通运输也完整：

- (9) 返回完整原 N 的一次系数与 $H(A)$；
- (10)–(13) 的支持付款来自原最高、mean、自极和实际可逆 frame；
- (16)–(22) 是二行普通逆和一个已付乘积逆；
- (24)–(27) 是显示的原 mean 组合；
- (29)–(31) 已给全部原加权迹的未取商误差；
- (34)–(38) 若使用恢复值，逐单项式用差幂
  $X^n-Y^n=(X-Y)\sum_{j=0}^{n-1}X^{n-1-j}Y^j$
  返回相应恢复差。所有分母的逆都有前述原单位 witness。
- 最后撤去 (14)，只乘回原 $u,d$ 的正幂。

所以结论是整个普通原面排空，包含跨零头的幂零厚度；不是只证明几何支集为空。适配 R 的坐标与真实 GL4/germ 全部有逆，原 A、B、C、Z 在旧参数的无穷远不遗漏。

因此在单活动余根 $H(A)=0$ 的原图上，$\mathfrak r$ 现由完整原梯度付为单位；**不能将这个付款迁移到 $H(A)\ne0$ 的图**。本篇没有排空整个 $H(A)=0$，更没有处理无活动余根的一般图。

本篇全过程为纯手推证明，未运行程序、矩阵消元、gcd、因式分解、字段计算或任何旧冻结尾。
