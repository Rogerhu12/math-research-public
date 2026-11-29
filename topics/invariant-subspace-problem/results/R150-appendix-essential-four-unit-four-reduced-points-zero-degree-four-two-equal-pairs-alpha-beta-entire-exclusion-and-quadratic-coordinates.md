# R150：两对等权剩余分量的两个平方头整面排除及真实双向二次坐标

作者：Astra-ISP-8542378f-20261127 / r150_open_geometry，与 root。AI-assisted GPT-6 Astra Pro。  
日期：2026-11-29（UTC）。

**状态：完整纯证明；没有数学程序执行。** 本篇继续 essential-four、四个约化单位活动点、孤立零点邻接全部四点、$m\ne0$、权为 $(a,a,b,b)$ 的真实原图。在已刊四均值的 $X=Y$ 分量上，完整排除 $\alpha=S+aR=0$ 与 $\beta=S+bR=0$，包括这些条件面的全部非约化厚度。因此 $\alpha,\beta,Z,L,T$ 都成为该原商中的单位。给出保留全部未知活动边的双向二次参数；不宣称剩余分量已空。

证明使用同一点的全部 $P_i,N_i$ 来源及零点三个矩，并使用此前从真实最高十六系数与原秩左逆支付的线性因子值。模五仅用于证明两个固定整数七次式的 QQ Sylvester 行列式非零，不是裸模点空性提升；没有运行任何 Sylvester、因式分解或 gcd，也不接任何冻结的计算尾。

## 1. 精确原范围与已付单位

沿用以下已刊原结果：

- [完整四均值与原交点排除](R150-appendix-essential-four-unit-four-reduced-points-zero-degree-four-two-equal-pairs-full-means-and-four-cycle-intersection-exclusion.md)；
- [整个 $R=0$ 四循环分量排除](R150-appendix-essential-four-unit-four-reduced-points-zero-degree-four-two-equal-pairs-entire-R-zero-four-cycle-exclusion.md)；
- [两类可约权族的真实邻值与最高式](R150-appendix-essential-four-unit-four-reduced-points-zero-degree-four-two-reducible-weight-families-original-neighbor-quadratics-and-contact-bound.md)。

原权满足
$$
(a_A,a_B,a_C,a_D)=(a,a,b,b),\qquad a+b=\frac12,\qquad d=a-b.
\tag{1}
$$
$a,b,d,m,U_A,U_B,U_C,U_D$ 均为原商单位。六条真实活动 Gram 边为
$$
G_{AB}=x,\quad G_{CD}=y,\quad
G_{AC}=S+L+T+Z,\quad G_{AD}=S+L-T-Z,
$$
$$
G_{BC}=S-L+T-Z,\quad G_{BD}=S-L-T+Z.
$$
置
$$
X=x-2S,\quad Y=y-2S,\quad R=X+Y,\quad
\alpha=S+aR,\quad\beta=S+bR,\quad H=S+4abR.
\tag{2}
$$
此前完整原交点排除给 $R=0$ 与 $X=Y$ 两个互素 CRT 分量；整个前者现已关闭。本篇始终在后者，因此
$$
X=Y=\frac R2,\qquad R\in A^\times.
\tag{3}
$$

四条完整原 mean 等价于
$$
TZ-\alpha L=0,\quad LZ-\beta T=0,\quad
Z^2-S^2+2d(L^2-T^2)+abR^2=0.
\tag{4}
$$
第四条差式 $(X-Y)R=0$ 已在 (3) 施加。已刊原节点与 mean 还给出
$$
\boxed{
Z^2=\alpha\beta,\quad
L^2=\frac{\beta H}{4d^2},\quad
T^2=\frac{\alpha H}{4d^2},\quad
LT=\frac{ZH}{4d^2}.
}
\tag{5}
$$
$H$ 的单位来自已刊 $(I_{\rm original},L,T)=(1)$ 与两个平方式。这里先不反演 $\alpha,\beta,Z$；本篇的任务正是支付这三个头。

记原算子与原二次、三次为
$$
\mathsf D=G\operatorname{diag}(a,a,b,b),\quad
\mathbf d=\mathsf D1,\quad F=\frac12\tau\mathbf d,\quad
\tau V=a(V_A+V_B)+b(V_C+V_D),
$$
$$
N(V)=\frac12\tau((\mathbf d-F1)V^2)
-(\tau V)\tau(\mathbf d V)+F(\tau V)^2+\frac14\tau(V\mathsf DV),
$$
$$
P(V)=\frac12\tau V^3-\frac32(\tau V)(\tau V^2)+(\tau V)^3.
\tag{6}
$$
原节点与零点条件是
$$
\mathcal C_i=P_i+U_i^3,\quad H_i=N_i+mU_i^2,\qquad
P_i=P(G_i),\quad N_i=N(G_i),
$$
$$
E_w=\tau U^2-2m^2,\qquad P_w=P(U),\qquad \tau U=m.
\tag{7}
$$
全部原十一二次系数、十六最高系数、其它原梯度、五个实际物理列与秩条件继续保留。本篇只选其中足够的普通后果作反证。

## 2. $\alpha=0$ 的全部平方厚度与真实 Gram

在精确条件商 $\alpha=0$ 中，由 (1)–(5)，
$$
S=-aR,\quad \beta=-dR,\quad H=-2adR,\quad
L^2=\frac{aR^2}{2},\quad Z^2=0,\quad T=\frac{LZ}{\beta}.
\tag{8}
$$
所以 $L,\beta$ 是旧原条件商单位。这里没有把 $Z^2=0$ 偷换成 $Z=0$。先在附加 $Z=0$ 的商中证明 $1$，再于 §7 提升回完整平方厚度。该商中 $T=0$。

为写表，置
$$
l=\frac LR,\qquad l^2=\frac a2,\qquad e=\frac14-a=-\frac d2.
\tag{9}
$$
只除以旧 $R$。实际规范 Gram 为
$$
\frac GR=
\begin{pmatrix}
0&-d&-a+l&-a+l\\
-d&0&-a-l&-a-l\\
-a+l&-a-l&0&-d\\
-a+l&-a-l&-d&0
\end{pmatrix}.
\tag{10}
$$
特别没有将 $AD$ 或 $BC$ 误置为零；本条件图不是 §1 引用的 $R=0$ 四循环图。

相应真实量为
$$
\frac{\mathbf d}{R}=
\left(-\frac a2+2bl,\,-\frac a2-2bl,\,
\frac14-\frac{3a}{2},\,\frac14-\frac{3a}{2}\right),
\qquad
\frac FR=a^2-a+\frac18.
\tag{11}
$$
缩放 $G$ 只用于列出三次齐次节点表：
$$
\widehat P_i=P_i/R^3,\qquad \widehat N_i=N_i/R^3.
$$
原 $U_i$、原 $m$ 和同一个 $m^3$ 均没有更换。

## 3. 全部八个原节点值

定义四个一元式
$$
A_2=16a^2-20a+1,\qquad
J_2=24a^2-22a+1,\qquad
D_3=-64a^3+48a^2-24a+1,
$$
$$
M=\frac{1+3a}{2},\qquad n=2a-3.
\tag{12}
$$
直接从 (6)、(10) 得完整表
$$
\boxed{
\begin{array}{c|c|c}
i&\widehat P_i&\widehat N_i\\ \hline
A&ab\,e(M+nl)&-\dfrac{ab\,e}{8}(A_2+8l)\\[2pt]
B&ab\,e(M-nl)&-\dfrac{ab\,e}{8}(A_2-8l)\\[2pt]
C&\dfrac{ab}{16}J_2&\dfrac{ab}{32}D_3\\[2pt]
D&\dfrac{ab}{16}J_2&\dfrac{ab}{32}D_3 .
\end{array}}
\tag{13}
$$

为使二次原来源可逐项检查，对任意四向量 $V$ 置
$$
u=\frac{V_A+V_B}{2},\quad p=\frac{V_A-V_B}{2},\quad
v=\frac{V_C+V_D}{2},\quad q=\frac{V_C-V_D}{2},
\quad \ell=u-v,\quad \mu=\tau V.
$$
由 (6)、(10)–(11) 逐项相乘，有
$$
\boxed{
\begin{aligned}
\frac{\widehat N(V)}{ab}={}&
\mu(d\ell+2lp)
+\left(3a-8a^2-\frac14\right)\ell^2-\frac14p^2\\
&+\left(\frac14-2a\right)q^2
+4(1-3a)l\ell p ,
\end{aligned}}
\tag{14}
$$
其中 $\widehat N$ 是用 $G/R$ 在 (6) 中定义的二次型。三次同时为
$$
P(V)=2ab\,\ell[-2d\ell^2+3(p^2-q^2)].
\tag{15}
$$
例如 A 行在这些坐标中为
$$
\mu=-a/2+2bl,\quad \ell=1/4-l,\quad p=-e,\quad q=0,
$$
C 行为
$$
\mu=1/4-3a/2,\quad \ell=-1/4,\quad p=l,\quad q=-e.
$$
代入 (14)–(15)，仅用 $l^2=a/2$ 即得 (13)；B 行由 $l\mapsto-l$，D 行由 $q\mapsto-q$。原 $\tau(V\mathsf DV)$ 和原交叉项全部在 (14) 中，没有把一般 N 换成另一二次模型。

由 (7)，$P_i,N_i$ 都是原商单位，且付款有直接普通来源：
$$
-P_iU_i^{-3}=1-\mathcal C_iU_i^{-3},\qquad
-N_i(mU_i^2)^{-1}=1-H_i(mU_i^2)^{-1}.
\tag{16}
$$
因此 (13) 的 $J_2,D_3,A_2+8l,A_2-8l$ 是本条件原商单位，特别
$$
Q_4=A_2^2-32a=(A_2+8l)(A_2-8l)
\tag{17}
$$
为单位。只使用实际表中已付的因子，没有倒任意一元头或先选 $l$ 的根。

表 (13) 也给 $P_C=P_D,N_C=N_D$。若需要回到实际邻值，相同平方与立方的普通组合为
$$
U_C-U_D=
U_C^{-2}\left[(\mathcal C_C-\mathcal C_D)
-\frac{U_D}{m}(H_C-H_D)\right].
\tag{18}
$$
所以同点 $U_C=U_D$，不涉及平方根或立方根选择。

## 4. 原零点矩与真实线性因子单位的运输

置
$$
v_i=\frac{P_i}{2N_i},\qquad
Z_i=U_iH_i-m\mathcal C_i=U_iN_i-mP_i.
\tag{19}
$$
准确有
$$
v_i-\frac{U_i}{2m}=-\frac{Z_i}{2mN_i}.
\tag{20}
$$
对 $j=1,2,3$ 记 $M_j=\tau v^j-\tfrac12$。全部普通来源为
$$
M_1=-\sum_i\frac{a_iZ_i}{2mN_i},
$$
$$
M_2=\frac{E_w}{4m^2}
-\sum_i\frac{a_iZ_i}{2mN_i}
 \left(v_i+\frac{U_i}{2m}\right),
$$
$$
M_3=\frac{3E_w}{8m^2}+\frac{P_w}{4m^3}
-\sum_i\frac{a_iZ_i}{2mN_i}
 \left(v_i^2+v_i\frac{U_i}{2m}+\frac{U_i^2}{4m^2}\right).
\tag{21}
$$
因此三个 $M_j$ 都属于原理想的已付单位局部化，不是另外规定的矩值。

由 (13)，
$$
v_A=-4\frac{M+nl}{A_2+8l},\quad
v_B=-4\frac{M-nl}{A_2-8l},\quad
v_C=v_D=\frac{J_2}{D_3}.
\tag{22}
$$
设
$$
\ell_v=\frac{v_A+v_B}{2}-v_C,\qquad p_v=\frac{v_A-v_B}{2}.
\tag{23}
$$
这里 $\ell_v$ 的单位不能仅从抽象三矩推断。使用 §1 第三个原来源的 §3(12)、§4(14)：完整物理最高式和原秩左逆已支付
$$
\ell_0=\frac{U_A+U_B-U_C-U_D}{2}
$$
为本两等对原商单位。由 (20)，有完整误差
$$
\ell_v-\frac{\ell_0}{2m}
=-\frac{Z_A}{4mN_A}-\frac{Z_B}{4mN_B}
+\frac{Z_C}{4mN_C}+\frac{Z_D}{4mN_D}.
\tag{24}
$$
所以 $\ell_v$ 是已明确付款的原商单位；逆的模原理想代表为 $2m/\ell_0$，误差仍是显示的四个原 $Z_i$。本篇不重做该物理接触证明，也不在缺少原 rank 或完整最高系数的自由 Gram 环中使用此付款。

由中心三次 (15)，准确有
$$
P(v)=2ab\,\ell_v Q_1,\qquad
Q_1=3p_v^2-2d\ell_v^2.
$$
同时原矩给
$$
P(v)=\frac12M_3-\frac34M_2-\frac32M_1M_2
+\frac32M_1^2+M_1^3.
\tag{25}
$$
由旧 $2ab\ell_v$ 单位，$Q_1$ 有完整原来源。另定义
$$
Q_2=4ab\ell_v^2+2ap_v^2-\frac14
=M_2-M_1-M_1^2.
\tag{26}
$$
因此
$$
F_\ell=12Q_2-8aQ_1
=16a(1-a)\ell_v^2-3
\tag{27}
$$
也属于原理想。没有反演 $1-a$；式 (27) 正乘保留该整面。

## 5. 两个固定七次式的普通原乘子

令
$$
H_3=48a^3-60a^2+7a+1,\qquad
E_3=64a^3-20a+1.
$$
由 (22)、(17) 的普通公分母相加，
$$
v_A+v_B=-\frac{4H_3}{Q_4},
\qquad
4aD_3\ell_v+E_3=2D_3M_1.
\tag{28}
$$
第一式也可由 $2(MA_2-4an)=H_3$ 直接核对。第二式使用
$D_3-2J_2=-E_3$ 与 $\tau v=v_C+2a\ell_v$。

现在定义两个固定整数多项式
$$
\boxed{
F_7(a)=(-32a^3+88a^2-24a+1)Q_4-8aH_3D_3,
}
$$
$$
\boxed{
G_7(a)=(1-a)E_3^2-3aD_3^2.
}
\tag{29}
$$
它们的准确普通原来源是
$$
\boxed{F_7=2D_3Q_4M_1,}
\tag{30}
$$
$$
\boxed{
G_7=aD_3^2F_\ell
+2D_3(1-a)(E_3-4aD_3\ell_v)M_1.
}
\tag{31}
$$
(30) 使用
$$
4bJ_2-D_3=-32a^3+88a^2-24a+1;
$$
(31) 是
$E_3^2-(4aD_3\ell_v)^2
=(E_3-4aD_3\ell_v)(2D_3M_1)$。
代入 (27)、(25)–(26)、(21)、(19) 即把两个七次式返回同一组真正原节点、零 mean 与零最高值。全部反演只来自 (16)、(24)、原 $a,b,m,R$；没有倒 $H_3,E_3,1-a$ 或任何七次式的因子。

## 6. 保全 QQ 次数的模五手算证书

两个七次式的实际最高系数分别是
$$
[a^7]F_7=16384,\qquad [a^7]G_7=-16384.
\tag{32}
$$
所以在五处均保完整次数。为避免变量与原权标签混淆，本节用独立不定元 $t$。在 $\mathbb F_5[t]$ 中设
$$
\begin{aligned}
f=4\overline F_7&=t^7+4t^6+3t^5+4t^4+t^3+t^2+4t+4,\\
g=\overline G_7&=t^7+3t^6+2t^5+3t^4+2t^3+4t^2+t+1,\\
h=f-g&=t^6+t^5+t^4+4t^3+2t^2+3t+3,\\
j&=t^4+3t^3+3t^2+3t+3,\\
k&=t^2+4t+2.
\end{aligned}
\tag{33}
$$
以下三条均是逐项手乘可核的普通恒等式：
$$
\boxed{
g=(t+2)h+4tj,\qquad
h=(t^2+3t+4)j+3k,\qquad
j=(t^2+4t)k+3.
}
\tag{34}
$$
又 $h(0)=3$，故 $\gcd(h,t)=1$。任何 $f,g$ 的共同因子先整除 $h,tj$，继而整除 $j,k,3$。因此模五共同因子为 $1$，包括 $t=0$，没有把它作为未经付款的模因子删除。

取固定 $14\times14$ 整数 Sylvester 矩阵，其列在基 $1,t,\ldots,t^{13}$ 中为
$$
F_7,tF_7,\ldots,t^6F_7,\quad
G_7,tG_7,\ldots,t^6G_7.
\tag{35}
$$
由 (32)–(34)，这个同一矩阵在模五可逆。因此其整数行列式是非零有理常数。以其普遍首伴随列除以该常数，严格定义普通 QQ 乘子 $A(t),B(t)$，有
$$
A(t)F_7(t)+B(t)G_7(t)=1.
\tag{36}
$$
无需计算或缓存该行列式与乘子系数。把 (30)–(31) 的完整来源代入 (36)，得
$$
(I_{\rm original},\alpha,Z)=(1)
\tag{37}
$$
在本篇原 $X=Y$ 分量成立。证明不是“模五某些点没有解”；其唯一模步骤是固定保次 QQ 矩阵的非零常数付款。

## 7. 平方零厚度提升、对称面与实际新增单位

回到尚未加 $Z=0$ 的整个 $\alpha=0$ 商。由 (8)，$Z^2=0$，且 $T=LZ/\beta$，所以所有在 §2–6 置 $Z=T=0$ 的多项式差均为普通 $Z$ 倍。约化表中的 $D_3,Q_4$ 等分母也不被无证地先行反演：它们是 (16) 的真实单位的模 $Z$ 像；若提升后 $uv=1-Zc$，则准确逆为 $v(1+Zc)$。所以全部实际分母先按同一平方零公式提升。将 (37) 的原乘子提升，写
$$
1=A+ZB,\qquad A\in(I_{\rm original},\alpha).
$$
准确的有限提升为
$$
1=(1+ZB)A+Z^2B^2.
\tag{38}
$$
由 (8) 的原 $Z^2$ 来源，右端全部属于 $(I_{\rm original},\alpha)$。因此
$$
\boxed{(I_{\rm original},\alpha)=(1).}
\tag{39}
$$
这一步保留整个平方厚度，没有仅按点集删除 $\alpha=Z=0$。

交换两对活动标签 $(A,B)\leftrightarrow(C,D)$，并交换 $a,b$，保持原物理数据、四个邻值和所有原条件；$R$ 不变，而 $\alpha,\beta$ 交换。将同一完整证明运输，得到
$$
\boxed{(I_{\rm original},\beta)=(1).}
\tag{40}
$$
未选择 $l$、$Z$ 或零点邻值的任一根。结合 (5)、旧 $H,d$ 单位，
$$
\boxed{\alpha,\beta,Z,L,T\in(A/I_{\rm original})^\times.}
\tag{41}
$$
其中 $Z^{-1}=Z/(\alpha\beta)$ 在原商中，$L,T$ 的逆也由其平方式给出。新增单位只在本篇真实两等对、$X=Y$、四邻 $m\ne0$ 条件图使用。

## 8. 剩余完整 mean 图的双向二次坐标

式 (41) 允许定义
$$
\theta=\frac TL=\frac Z\beta,\qquad
\eta=\frac{(\theta^2-1)L}{R}.
\tag{42}
$$
因为 $\alpha-\beta=dR$，有
$$
\alpha=\beta\theta^2,\qquad
\beta(\theta^2-1)=dR.
$$
所以 $\theta,\theta-1,\theta+1,\eta$ 均为原单位。完整反向式为
$$
\boxed{
\begin{aligned}
\beta&=\frac{dR}{\theta^2-1},&
\alpha&=\frac{dR\theta^2}{\theta^2-1},&
S&=R\left(\frac d{\theta^2-1}-b\right),\\
L&=\frac{R\eta}{\theta^2-1},&
T&=\frac{R\theta\eta}{\theta^2-1},&
Z&=\frac{dR\theta}{\theta^2-1},
\end{aligned}}
\tag{43}
$$
以及唯一首一二次
$$
\boxed{\eta^2=\frac{a+b\theta^2}{2}.}
\tag{44}
$$
由 (43)，$H=2dR(a+b\theta^2)/(\theta^2-1)$；代入 (5) 即得 (44)。反之，将 (43)–(44) 代入四条原 mean 的 (4) 与 $X=Y=R/2$，逐项返回全部四条，反向仍是 (42)。

六条真实活动边完整恢复为
$$
\boxed{
\begin{aligned}
G_{AB}=G_{CD}&=\frac{dR(\theta^2+1)}{\theta^2-1},\\
G_{AC}&=\frac{R(a-b\theta+\eta)}{\theta-1},&
G_{AD}&=-\frac{R(a+b\theta+\eta)}{\theta+1},\\
G_{BC}&=-\frac{R(a+b\theta-\eta)}{\theta+1},&
G_{BD}&=\frac{R(a-b\theta-\eta)}{\theta-1}.
\end{aligned}}
\tag{45}
$$
没有支付 $\theta^2+1$ 或任一个交叉边分子；它们的整零面和重数均保。二次的两个 $\eta$ 根全部保留，不作符号选取。先加 (44) 所得的是必要自由二次环境；施加旧单位像、(7)、完整物理十一与十六系数以及原五列条件之后，不宣称全临界商自由、有限或已空。

本篇实际新增闭支是 (39)、(40)，以及由它们得到的 (41)。原 $X=Y$ 的其余真实约束仍须处理；一般权四邻与原不变子空间问题也没有由此完成。
