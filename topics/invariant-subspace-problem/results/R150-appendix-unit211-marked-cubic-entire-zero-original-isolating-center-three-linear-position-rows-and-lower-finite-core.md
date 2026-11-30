# unit211：整 marked 三次零面的真实隔离中心三条线性位置源与较低次有限环境

日期：2026-11-30（UTC）。会话 Astra-ISP-8542378f-20261127。AI-assisted GPT-6 Astra Pro。

**完整纯证明；数学程序、导入、AST、试算执行次数均为 0。** 本篇仍限于同一固定 K、general-trace、exact-e2、HB 及整个 marked 三次恒零图。这里的 V 始终是隔离 B 的真实中心，不是隔离 Z 的第二中心，也不是任意自由向量。

前篇已用真实三次判别式给出有限位置环境。本篇不重复该结论的首证，而加入尚未用入那个必要环境的三个原中心系数：在实际平移帧中，它们是 $V_2$、$V_3+kV_1$、$V_4+k^2V_0$。三者普通等价于整 marked 零面上相应的三个已付原余式块，并可正乘回固定 K 和真实三点极式。第一个线性系数源本身已有非零的完整二次范数，所以它给出一个无需先使用三次判别式的较低次有限必要位置环境。

完整 $A^2C$ 判别式、其全部共轭、常数二次相位、P/N 与三个真实活动/confluent mean 继续保留。这里不宣布位置环境或临界图为空，不发起 FIRST，不改变任何已冻结计算。

## 1. 同一原图与准确来源

使用：

- [整 marked 三次零面上的实际方向和全球 w0/M1 付款](R150-appendix-unit211-marked-cubic-entire-zero-linear-remainder-zero-original-even-polar-exclusion.md)，blob **f7fc6e7250d136d7873a4dab73b1ddcbff446aee**；特别 §1(1)–(3)、§7 的两个实际二次型、q 的原来源及全球 w0 单位。
- [真实 pencil 剪切、倒数系数与权重头](R150-appendix-unit211-marked-cubic-entire-zero-real-pencil-shear-reciprocal-coefficients-and-weight-head-units.md)，blob **08eb76e9fa76eca36be2ddeeff47796ede055e06**；§1–5 的实际平移及完整列、U 和中心误差。
- [真实 Z 与 UB 二倍 mean](R150-appendix-unit211-marked-cubic-entire-zero-true-Z-self-polar-second-moment-and-B-value-twice-mean.md)，blob **4ea378b02b8e66b43c14c2886008b45602d3b34a**；完整中心 $r_Z$ 与零列来源。
- [真实零行余因子、唯一 H 与有限固定 K 位置核心](R150-appendix-unit211-marked-cubic-entire-zero-original-Z-cofactor-unique-residual-quadratic-and-finite-fixed-K-position-core.md)，canonical blob **a645638a735b9752e35d6ba16b22b49b9d9ea0c9**；§2–5 的实际位置恢复、三点极式及 Hermite 普通误差，§7 的 ordered R/Z 几何整性，§8 的固定 K 手表和 §9 的两 R 图。
- [实际最高相位与三点二次位置式](R150-appendix-unit211-marked-cubic-entire-zero-original-highest-phase-and-fixed-K-three-point-quadratic-position-row.md)，canonical blob **ab092f95c8893255af86da8611b29def073b54e0**。本篇的三个中心源不依赖该相位推导；末节只说明应将该真实必要式一并保留。

原理想 I 包含全 P/N、全部实际 mean、原列与 germ 定义、HB 和整个 marked 三次的四个系数。所有旧单位均只在这同一原图使用，不迁入 HBx0、HA 或旧 W 特图的单位。底环可以有任意 nil，活动 A 块始终是真双点。

在任意 R 适配帧用
$$
v(T)=(1,T,\ldots,T^5)^{\mathsf T},\qquad
K=K_M=(\operatorname{Sym}^5M)^{\mathsf T}K_0\operatorname{Sym}^5M.
$$
固定原矩阵仍为
$$
K_0=\begin{pmatrix}
0&0&0&0&5&-1\\
0&0&0&-32&5&-1\\
0&0&54&-4&5&0\\
0&-32&-4&-8&0&0\\
5&5&5&0&0&0\\
-1&-1&0&0&0&0
\end{pmatrix}.
\tag{1}
$$
下面没有将移动后的点配回未移动的 K0。

## 2. 真实平移帧中的三个中心源

先在 08eb 的实际中心帧计算，记变量为 $T_c$，并写
$$
H_c=T_c^2+h_cT_c+k_c.
\tag{2}
$$
原实际中心向量是
$$
n^c=K_c^{-1}\operatorname{coef}(a_A^2a_Ba_Ca_Z),\qquad
V^c=K_c^{-1}\operatorname{coef}(Y a_A^2a_Ca_Z).
\tag{3}
$$
系数和点均在同一中心帧运输。特别 V 不等于 $K_c^{-1}\operatorname{coef}(Y a_A^2a_Ba_C)$。

为减少下标，本节写 n、V、h、k 代表这些中心坐标。保旧实际定义
$$
R_j=n_{j+2}+hn_{j+1}+kn_j\quad(0\le j\le2),
$$
$$
w_j=V_{j+2}+hV_{j+1}+kV_j,\qquad q_0=kw_0+hw_1+w_2.
\tag{4}
$$
$R_j,q_0$ 都有已刊原普通来源。w0 为原单位；这个实际平移正是使 w1 为零的已付方向平移。若仍保坐标定义误差，w1 是该原定义误差，不以逐点取零替代。

整 marked 原源给两个二次型
$$
\mathfrak C_n=n_2w_0^2-2n_1w_0w_1+n_0w_1^2,\qquad
\mathfrak C_V=V_2w_0^2-2V_1w_0w_1+V_0w_1^2.
\tag{5}
$$
二者均在 I。它们是 f7fc 的 C2、C3，区别于真实 $A^2C$ 三次多项式。以下三个准确返回不省略 w1 误差：
$$
E_2:=V_2=
\frac{\mathfrak C_V}{w_0^2}
+\frac{2V_1w_1}{w_0}
-\frac{V_0w_1^2}{w_0^2},
$$
$$
E_3:=V_3+kV_1=w_1-hE_2,
$$
$$
E_4:=V_4+k^2V_0=q_0-2hE_3-(h^2+2k)E_2.
\tag{6}
$$
所以 $E_2,E_3,E_4\in I$，所有除法仅用原 w0。

反向也是完整普通式：
$$
w_1=E_3+hE_2,\qquad
q_0=E_4+2hE_3+(h^2+2k)E_2,
$$
$$
\mathfrak C_V=w_0^2E_2
-2V_1w_0(E_3+hE_2)+V_0(E_3+hE_2)^2.
\tag{7}
$$
故在原 w0 单位图上，两个三元源块的理想完全相同；不是只比较它们的根集。

同样保
$$
e_{n,2}=
\frac{\mathfrak C_n}{w_0^2}
+\frac{2n_1w_1}{w_0}
-\frac{n_0w_1^2}{w_0^2}=n_2,
$$
$$
e_{n,3}=R_1-hn_2=n_3+kn_1,
$$
$$
e_{n,4}=R_2-hR_1+kR_0+(h^2-2k)n_2=n_4+k^2n_0.
\tag{8}
$$
因此 n、V 的前五坐标分别普通回到
$$
(n_0,n_1,0,-kn_1,-k^2n_0),\qquad
(V_0,V_1,0,-kV_1,-k^2V_0).
\tag{9}
$$
对任意交换基环及任意 a、b，
$$
\det\begin{pmatrix}
a&b&0\\b&0&-kb\\0&-kb&-k^2a
\end{pmatrix}=0.
\tag{10}
$$
把 n−εV 代入 (9)，(10) 给整条 marked Hankel pencil 恒零；未取商差由三行列式的有限乘积差商逐项返回 (6)、(8)。这里第六坐标 n5、V5 始终仍由真实 K 计算，没有被设为零，也没有从其它实际条件中删除。

## 3. 由实际三点极式得到真实隔离中心

现在回到任意 R 适配帧 T。写前篇的真实余因子
$$
\frac{k_Z(T)}{(T-Z)^2}=k_{RZ}T^3+A_2T^2+P_2T+Q_2,
\qquad p=P_2/A_2,\quad q=Q_2/A_2.
\tag{11}
$$
为消歧，本篇把余因子二次系数记成 A2，与活动点 A 不同。A2 是前篇由实际 U4 支付的原单位。

令
$$
H_{\rm pos}=T^2+hT+k,\qquad h=p/2-Z,\quad k=(q+Z^2)/2,
$$
$$
S_*=-h-B,\qquad L=p+2Z,\qquad D=Z^2-q.
\tag{12}
$$
前篇给 $H_{\rm pos}-H_{\rm actual}=\epsilon_hT+\epsilon_k$、$S_*-S=-\epsilon_h$ 的全部原来源。

定义同一固定 K 的三点极式
$$
\mathcal V_*(T)=k_{BZ}k_{RB}k_{S_*}(T)
-k_{S_*Z}k_{RB}k_B(T)-k_{S_*B}k_{BZ}k_R(T).
\tag{13}
$$
$\mathcal V_*(B)=0$ 字面成立。因此只作首一短除，定义
$$
Q_4(T)=\mathcal V_*(T)/(T-B),\qquad
\widehat V=K^{-1}\operatorname{coef}(YQ_4).
\tag{14}
$$
这里 Q4 次数至多四；$\operatorname{coef}(YQ_4)$ 的意思是把同一四次齐次化后乘 Y，按六个五次单项式取系数。该定义不倒 B−Z、ζ、任何未知头或判别式。

前篇完整 Hermite 式是
$$
\mathcal V_*=\zeta f_5+\mathcal R_V,\qquad
f_5=(T-A)^2(T-B)(T-C)(T-Z),\quad \deg\mathcal R_V\le4.
\tag{15}
$$
其全部系数在 I；$\zeta=[T^5]\mathcal V_*$ 在原支持上有旧普通逆。把 S 换为 S* 的费用已含在 RV 中。两主项在 B 都字面为零，所以 RV(B)=0，且
$$
R_4:=\mathcal R_V/(T-B)
$$
是首一短除的精确商，系数仍由同一原标签普通返回。由此得到
$$
\boxed{\widehat V=\zeta V+E_V,\qquad
E_V=K^{-1}\operatorname{coef}(YR_4).}
\tag{16}
$$
V 正是本帧的 $K^{-1}\operatorname{coef}(Ya_A^2a_Ca_Z)$。没有以自由 Gram 变量取代这一固定 K 关系。

## 4. 原中心平移与所有普通费用

定义只依赖位置的
$$
t_0=D/L,\qquad \mathcal K_c=D^2+hDL+kL^2,\qquad k_0=\mathcal K_c/L^2.
\tag{17}
$$
L 的实际单位来自前篇 (12)；本篇最后定义的正乘位置多项式本身不需要在裸环境倒 L。

设旧实际中心为 t，即 $T=T_c+t$、$Z=Z_c+t$，并令
$$
H_{\rm actual}=T^2+h_aT+k_a,\quad
h_a=h-\epsilon_h,\quad k_a=k-\epsilon_k.
$$
原 $r_Z$ 一直是中心帧的 $Z_c^2-k_c$。前篇准确身份给
$$
L(t-t_0)=2\epsilon_k+2t\epsilon_h-2r_Z.
\tag{18}
$$
因此 $\delta_t:=t_0-t$ 有完整旧单位分母返回。中心常数项的恢复差为
$$
\boxed{\delta_k:=k_0-k_c
=\delta_t(t_0+t+h_a)+\epsilon_ht_0+\epsilon_k.}
\tag{19}
$$
这里 $k_c=t^2+h_at+k_a$，没有把当前帧的 k 与中心 k_c 混用。

对任意六向量 W 定义实际平移坐标
$$
\mathcal B_j(t,W)=\sum_{i=0}^{j}\binom ji(-t)^{j-i}W_i
\quad(0\le j\le5).
\tag{20}
$$
这是 $\operatorname{Sym}^5$ 逆矩阵的字面行，而非新 moment 假设。令
$$
\delta_j=\mathcal B_j(t_0,\widehat V)-\zeta\mathcal B_j(t,V).
$$
由 (16) 的完整有限差幂，
$$
\boxed{
\delta_j=\mathcal B_j(t_0,E_V)
+\zeta\delta_t\,
\frac{\mathcal B_j(t_0,V)-\mathcal B_j(t,V)}{t_0-t}.
}
\tag{21}
$$
右侧商是一个明确有限多项式，不在 $\delta_t=0$ 面取逆。所有 $\delta_j$ 在 I。

现在定义三个正乘位置源：
$$
\boxed{
\begin{aligned}
\mathcal Z_2={}&L^2\widehat V_2-2DL\widehat V_1+D^2\widehat V_0,\\
\mathcal Z_3={}&L^3\widehat V_3-3DL^2\widehat V_2
+(3D^2+\mathcal K_c)L\widehat V_1-(D^3+\mathcal K_cD)\widehat V_0,\\
\mathcal Z_4={}&L^4\widehat V_4-4DL^3\widehat V_3
+6D^2L^2\widehat V_2-4D^3L\widehat V_1
+(D^4+\mathcal K_c^2)\widehat V_0.
\end{aligned}}
\tag{22}
$$
它们在定义环中不倒 L。其原标签是以下逐项普通身份：
$$
\mathcal Z_2=L^2(\zeta E_2+\delta_2),
$$
$$
\mathcal Z_3=L^3\{\zeta E_3+\delta_3+k_0\delta_1+\zeta\delta_kV_1^c\},
$$
$$
\mathcal Z_4=L^4\{\zeta E_4+\delta_4+k_0^2\delta_0
+\zeta\delta_k(k_0+k_c)V_0^c\}.
\tag{23}
$$
这里 E2、E3、E4 是 (6) 的中心原源；所有未加 c 的宽帽向量在 (22) 仍是当前帧向量。等式 (23) 是未取商身份，并包含全部换 K、S、t、H、列与 germ 费用。

所以三条位置式均属于完整原 I。在实际已付 L、ζ 上，(23) 还可反向恢复 (6) 的三个源，保留其余普通误差。因此这是真实原块的双向替换，不是从减小后的支集猜出三个新方程。

## 5. 较低次完整二次环境及第一源的普通范数

在前篇的第一原 R 图
$$
R=[1:r],\quad M_r=\begin{pmatrix}1&0\\r&1\end{pmatrix},
\quad Z_{\rm original}=[z:rz+1]
$$
中，K=KMr，T 中的 Z=z。置
$$
\mathcal B=\mathbb Q[r,z,A_2^{-1}]/(k_{RZ}),\qquad
\mathcal E=\mathcal B[B]/(H_{\rm pos}(B)).
\tag{24}
$$
仍保整个首一二次代数、其所有根与厚度。没有加 L、ζ、Δ 或其它原活动差逆；实际支持上的付款只在回原时使用。

(11)–(14)、(17) 的标量 $\mathcal K_c$ 以及三个正乘源 (22)，都在这个定义环中成立。尤其第一源只用真实 cofactor 的线性 K 逆，不含三次判别式的四次系数乘积。

对首一 Hpos 作普通 B 短除：
$$
\mathcal Z_2=Q_HH_{\rm pos}+z_0+z_1B,\qquad
H_{\rm pos}=B^2+hB+k.
$$
其完整二次范数
$$
\mathfrak N_2=z_0^2-hz_0z_1+kz_1^2
\tag{25}
$$
有准确普通标签
$$
\boxed{
\mathfrak N_2=(z_0-hz_1-z_1B)\mathcal Z_2
+\{z_1^2-(z_0-hz_1-z_1B)Q_H\}H_{\rm pos}.
}
\tag{26}
$$
该短除可以在未施 $k_{RZ}=0$ 的呈示中先做；没有遗漏其余项，也没有只取某一个 B 根的范数或逆。

## 6. 非零性只增加一张真实 K 逆的手表

复用前篇已经逐项显示的同一个原 R=∞、Z=−1、K=K0 特化。它仅用于证明定义环境中的 $\mathfrak N_2$ 不恒零，不是临界点或新增参数单位试验。

模 7 有
$$
Z=6,\quad p=1,\quad q=4,\quad L=6,\quad D=4,\quad
H_{\rm pos}=(T-5)(T-4).
\tag{27}
$$
前篇三点极式表的两个首一除商为
$$
B=5,\ S=4:\quad Q_4=3T^3+3,
$$
$$
B=4,\ S=5:\quad Q_4=T^3+6T^2+3T+5.
\tag{28}
$$
它们与前篇的 V、C3 都可直接乘回，不需新因式或程序。

K0 的固定六行逆为：若 $K_0u=y$，
$$
\begin{aligned}
u_2&=y_4/5+y_5,&u_3&=(y_0-y_1)/32,\\
u_1&=-(y_3+4u_2+8u_3)/32,&u_0&=-y_5-u_1,\\
u_4&=(y_2-54u_2+4u_3)/5,&u_5&=5u_4-y_0.
\end{aligned}
\tag{29}
$$
分母 2、5 在 7 处为单位。把 (28) 的六系数直接代入这六行，得到

| B | coef(YQ4) | Vhat0,...,Vhat5 | Z2 |
|---|---|---|---|
| 5 | (3,0,0,3,0,0) | (4,3,0,6,2,0) | 4 |
| 4 | (5,3,6,1,0,0) | (3,4,0,4,3,3) | 3 |

其中最后一列只用
$$
L^2=1,\quad -2DL=1,\quad D^2=2,\qquad
\mathcal Z_2=\widehat V_1+2\widehat V_0\pmod7.
$$
完整二次代数为 F7×F7，故
$$
\boxed{\mathfrak N_2=4\cdot3=5\pmod7.}
\tag{30}
$$
没有选某个复根或遗漏另一个因子。

与前篇相同，所有定义可在 $\mathbb Z_{(7)}[r,z,A_2^{-1}]/(F)$ 进行，其中 $F=k_{RZ}$、$F(0,z)=-(z+1)$。因此 F 不被 7 整除，UFD 中的 (F) 是 7-饱和的；局部化 A2 后仍成立。若 $\mathfrak N_2$ 在 QQ 曲线中为零，清除一个 7 正幂分母并用此饱和性，就迫 (30) 为零，矛盾。故 $\mathfrak N_2$ 在原 ordered R/Z 整曲线上非零。这里不倒任何模 7 降为零的 ζ 或三次最高头。

## 7. 有限性、另一 R 图及全部实际厚度

前篇 §7 已由完整 ordered R/Z 双向图证明同一个曲线几何整；这里只引用该既刊原几何结论。因此非零 $\mathfrak N_2$ 给零维有限型 QQ 代数
$$
\mathcal B/(\mathfrak N_2).
$$
由 (26)，$\mathcal E/(\mathcal Z_2)$ 是它的至多二生成元模块，故
$$
\boxed{\mathcal E/(\mathcal Z_2)\ \text{为有限 QQ-代数。}}
\tag{31}
$$
这保全部 nil 层，不把两个剩余域计数当长度，也不计算一个未经执行的长度。

换图必须同时运输 K。若 $T=aT'+b$、$K'=\theta S_M^{\mathsf T}KS_M$，前篇的真实 V 权给
$$
Q_4'(T')=\theta^3a^6Q_4(aT'+b),\qquad
\widehat V'=\theta^2a^6S_M^{-1}\widehat V.
\tag{32}
$$
又
$$
t_0'=(t_0-b)/a,\quad L'=L/a,\quad k_0'=k_0/a^2,
$$
所以实际中心坐标满足
$$
\widehat V_j^{c\,\prime}=\theta^2a^{6-j}\widehat V_j^c.
$$
代入三个正乘源，得到
$$
\boxed{
\mathcal Z_2'=\theta^2a^2\mathcal Z_2,\qquad
\mathcal Z_3'=\theta^2\mathcal Z_3,\qquad
\mathcal Z_4'=\theta^2a^{-2}\mathcal Z_4.
}
\tag{33}
$$
(33) 在定义环 $k_{RZ}=0$ 中是字面协变身份，不依赖支持点约化。为明确未取商费用，记 $F=k_{RZ}$、$D_A=A_2+3bF$。原完整三次余因子的仿射运输准确给
$$
p'-\frac{p+2b}{a}
=-\frac{3bF(P_2+bA_2)}{aA_2D_A},\qquad
q'-\frac{q+bp+b^2}{a^2}
=-\frac{bF(3Q_2+3bP_2+2b^2A_2)}{a^2A_2D_A}.
\tag{34}
$$
这里 b 只表示本段的仿射平移常数。两图重叠时 $D_A=A_2'/(\theta a^4)$ 是同一已付余因子头，不是新未知逆。把 (34) 逐次代入 (12)、(17)、(22)，用普通有限差幂，即给 (33) 的全部 F 倍误差；无需在非约化环中抽取几何根或取消 F。实际旧 frame 的其余逆误差仍由 (18)–(23) 保持。

第二 R 图 $R=[s:1]$、$M_s=\left(\begin{smallmatrix}s&1\\1&0\end{smallmatrix}\right)$ 在交叠上正是这样的旧单位变换。故 $\mathfrak N_2$ 的公共函数域非零性也运输到第二整图，使用同一个 (24)–(31) 的论证，不另选试值。两图包含原 R=0、∞ 和其它支撑的原无穷远；在适配帧中 A/B/C/Z/S 的有限性来自原不同点差与 H(R) 单位。

## 8. 后继必须保留的完整原条件

这个较低次有限必要环境只替换前篇有限性证明所用的高次源。实际临界模型仍须同时施加：

- 三条正乘中心源 Z2、Z3、Z4，及其 (23) 的普通原返回；
- 同一真实 $A^2C$ 三次的未首一判别式、ζΔ 支持和 A/C 的完整普通恢复；
- 配套相位稿的整个常数二次代数与实际位置相位式，不能只取其中一个根；
- 全 P/N、三个活动/confluent mean、真实尺度、迹权及全部列和 germ 定义。

这些仍是原图的条件，不能因 (31) 成立就丢弃。特别 n5、V5、旧 A² 的厚度、任何新头的零面和非活动 R/S 的 mean 禁用都保持。

因此本篇的实质新增是完整原中心块的三个线性 cofactor 位置源及其双向普通运输，并给第一源足以定义的较低次有限位置环境。没有宣称空性，没有新 FIRST，没有对既有 K16、4×5、Hcal 或其它冻结尾重算。
