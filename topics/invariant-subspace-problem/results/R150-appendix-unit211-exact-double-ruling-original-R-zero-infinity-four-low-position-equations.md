# unit211 精确二重 ruling 的原 R=0,∞ 两端：固定 K、四个低次位置式与整个相位二次

日期：2026-11-30（UTC）。会话 Astra-ISP-8542378f-20261127。AI-assisted GPT-6 Astra Pro。

**完整纯推导；零数学程序执行。** 本篇处理原参数本来就是 $R=\infty$ 或 $R=0$ 的精确二重层。第 2–9 节保原 $R=\infty$ 的数值；第 10–13 节独立从原 $R=0$ 的实际齐次列恢复。这里不把一般 $R$ 通过坐标变换送到无穷远后仍沿用固定矩阵的数值。原 $K$ 的全部数值、真实活动四次、两个实际中心和完整 $P/N$ 来源同时保留。

新结果是：每一整面先由真实原源支付一个位置头，随后所有活动四次系数由两个参数普通恢复；每端余下保四个总次至多 $5,4,5,5$ 的必要位置多项式，系数在整个 $\eta^2-3\eta+3$ 二次代数中。没有计算这四式的共同零点、Gröbner 基或空性，也不把这个必要模型称作完整临界图。

## 1. 原范围与去重

使用已成：

- [完整同根三次与原 P/N 模型](R150-appendix-unit211-one-four-double-contact-same-root-cubic-and-complete-PN-quintic-model.md)，原 blob 3da43c8664ddb71b8362c3e689d868a55fec0ae6；
- [原 normal 极式消失与第三阶接触](R150-appendix-unit211-one-four-double-contact-original-normal-polar-vanishing-and-third-order-unit-section-contact.md)，原 blob b70bc071de2edb69b94e408d423223bdc54e8c37；
- [第二原中心、相位下降与固定位置式](R150-appendix-unit211-one-four-double-contact-second-original-center-phase-descent-and-third-contact-position-model.md)，原 blob c43abc1d8415df4ab1ca01ef0589f3000767de85；
- [固定 K 的实际活动四次矩阵](R150-appendix-unit211-smooth-one-four-fixed-K-activity-quartic-four-by-five-kernel-and-original-position-atlas.md)，原 blob b256b91764e2a064bd79e2461716dc59e194e218。

定向核对现有接触分类、旧 $A=0,\infty$ 与 $Z=0,\infty$ 论文后，本篇没有把其中任何一项当作当前 $R=\infty$ 的排除。$A$ 是双活动参数，$Z$ 是孤立零参数，而本篇 $R$ 是单位点在光滑 $(1,4)$ 曲线上的唯一外部原像；它们不能互换。

所有原活动点、$Z$ 均与 $R$ 不同。原 $Q(E)=0$、真实单位点在曲线上、精确二重 contact、原权重与尺度、整个余二次以及物理开放条件全部保留。特别，本文没有向外部 $R$ 施加任何 mean 条件。

## 2. 原 R=∞ 精确迫 Z=−1，而非选取残余根

固定原核的余 cubic 为
$$
h(Z,T)=-(Z+1)T^3+(3Z^2+3Z+5)T^2
-Z(Z^2-3Z+22)T-Z^2(Z-5).
$$
已成精确二重原返回给真正的 $h(Z,R)=0$，不是仅有平方为零。在原 $R=\infty$ 面，故
$$
\boxed{Z+1=0.}
\tag{1}
$$
这是整环中的一次普通代入，保全部厚度。对应 $R$ 导数是
$3Z^2+3Z+5$，代 $Z=-1$ 后为 $5$，所以原简单零并未降头。

取原零列的旧单位尺度为 $1$；对位置式这只是将实际 $\mathcal U=\gamma_Zk_Z$ 除以已付 $\gamma_Z$。固定矩阵直接给
$$
\boxed{
\mathcal U=k_{-1}
=6Y^5+38XY^4+63X^2Y^3+36X^3Y^2+5X^4Y.
}
\tag{2}
$$
因此
$$
V=\mathcal U/Y=(X+Y)^2(5X^2+26XY+6Y^2),
$$
$$
V=5X^4+36X^3Y+63X^2Y^2+38XY^3+6Y^4.
\tag{3}
$$
特别 $v_0=5,v_1=36$。这些是固定原核的字面展开，没有新增数学运行。

## 3. 实际 g、两个中心及余二次

因为 $R$ 不是活动点，实际
$$
g=a_A^2a_Ba_C
$$
在 $R$ 的值为单位。将这个旧单位归一后写
$$
g=g_0Y^4+g_1XY^3+g_2X^2Y^2+g_3X^3Y+X^4.
\tag{4}
$$
仍须保 (4) 的实际标记因子、支撑差和全部旧单位。后文恢复一个四次系数表，不会自动使一个任意四次成为该实际标记四次。

定义原中心
$$
u=K^{-1}\operatorname{coef}(Yg),\qquad
n=K^{-1}\operatorname{coef}((X+Y)g).
\tag{5}
$$
它们正是前篇的 $\nu,n$，本篇用 $u_i$ 表示第一中心的六个坐标，避免与局部参数重名。固定 $K$ 给
$$
u_0+u_1=0,\quad u_2=\frac15,\quad
u_3=\frac{g_0-g_1}{32},
$$
$$
n_0+n_1=-1,\quad n_2=\frac{g_3+6}{5},\quad n_3=-\frac{g_1}{32}.
\tag{6}
$$
并有
$$
u_0=\frac{g_3}{32}+\frac1{40}+\frac{g_0-g_1}{128},
$$
$$
n_0=\frac{g_2+g_3}{32}+\frac{g_3+1}{40}
-\frac78-\frac{g_1}{128}.
\tag{7}
$$

把同一个实际余二次以已付 $H(R)$ 归一：
$$
H=X^2+sXY+tY^2,\qquad d=t-s.
\tag{8}
$$
这里 $d$ 尚不预先取逆。真实 $G=Y^2H$ 位于 quartic 核；同根 cubic $C_n$ 为 $YH$ 的原单位倍。因此完整原来源给
$$
u_0t+u_1s+u_2=0,\qquad
u_1t+u_2s+u_3=0,
$$
$$
n_0t+n_1s+n_2=0,\quad
n_1t+n_2s+n_3=0,\quad
n_2t+n_3s+n_4=0.
\tag{9}
$$
前四式是同一真实 $R_gG=0$；第五式来自同根 $C_n$ 的完整 Hankel 核。不是另造一个自由的二次根。

## 4. 新头 d 的原普通付款与全部线性恢复

(6)、(9) 第一式立即给
$$
\boxed{d\,u_0=-\frac15,\qquad d^{-1}=-5u_0.}
\tag{10}
$$
因此现在才允许以下 $d$ 分母。这是该面新的真实普通单位来源，不是某个 norm 或 resultant。

令
$$
t=s+d,\qquad A=s(d+1)+d.
$$
前四式 (9) 与 (6)–(7) 顺次等价于
$$
\boxed{
u_0=-\frac1{5d},\quad u_1=\frac1{5d},\quad
u_2=\frac15,\quad u_3=-\frac{A}{5d},
}
\tag{11}
$$
$$
\boxed{
n_0=\frac{17(s-2)d-8(s-4)}{25d^2},\quad
n_1=-1-n_0,\quad n_2=s-dn_0,
}
$$
$$
\boxed{
n_3=t-s^2+A n_0.
}
\tag{12}
$$
恢复实际四次全部系数：
$$
\boxed{
g_3=5n_2-6,\quad
g_1=-32n_3,\quad
g_0=g_1+32u_3,
}
$$
$$
\boxed{
g_2=32n_0-\frac95g_3+\frac{136}5-8n_3.
}
\tag{13}
$$

为使普通来源可直接核对，关键中间式是
$$
25dn_2=34d+8s(d+1)-32,
\tag{14}
$$
它仅来自
$u_0=5n_2/32-13/80+u_3/4$。结合 $n_2=s-dn_0$ 得 (12)。
(13) 的末式是 (7) 对 $g_2$ 的一次解，首项为常数 $1/32$。

每步都是首一线性短除或 (10) 的旧单位代入；未取商差式依次返回 (6)–(9)，正乘 $25d^2$ 即成普通多项式身份。没有在这一步使用一个未付的参数、根差或多项式头。

其余中心坐标继续由固定 $K$ 定义，等价的短式为
$$
\boxed{
n_4=\frac{32n_0-36n_3-63n_2+38}{5},
\qquad
n_5=5n_4+32n_3-32u_3,
}
$$
$$
\boxed{
u_4=\frac{32n_0-9n_2-8n_3+4u_3}{5}+\frac{136}{25},
\qquad
u_5=5u_4+32n_3-32u_3.
}
\tag{15}
$$
例如 $n_5-u_5=5(n_4-u_4)$ 是固定 $K(K^{-1}Xg)=Xg$ 的常数项行；并非新的临界条件。

## 5. 整个 phase 与真正 Fcan

前篇的相位下降给
$$
\eta=\zeta+2,\qquad
\boxed{\eta^2-3\eta+3=0.}
\tag{16}
$$
这是整个二次代数；不选其中一个复嵌入。其判别式为 $-3$，故可以按整个有理二次域表示，但全部共轭根仍由同一表示保留。

本面 $h_2=1,h_1=s,v_0=5,v_1=36$，所以同一个原恢复四次为
$$
\boxed{
F_{\rm can}=V-\eta H[5X^2+(36-5s)XY].
}
\tag{17}
$$
升幂系数完全固定为
$$
\begin{array}{c|c}
Y^4&6\\
XY^3&38-\eta t(36-5s)\\
X^2Y^2&63-\eta(5t+36s-5s^2)\\
X^3Y&36(1-\eta)\\
X^4&5(1-\eta).
\end{array}
\tag{18}
$$
$(\eta-1)(\eta-2)=-1$，故最后一项是原单位；没有漏掉这一最高项。

(17) 不是额外选取的 quartic：前篇的完整 $P/N$、真实第三阶 jet 和两中心位置式已经给出
$$
W_q=\operatorname{span}\{XF_{\rm can},YF_{\rm can},XG,YG\},
\qquad G=Y^2H.
\tag{19}
$$
其物理尺度、实际可逆基变换和 pencil 无基点仍保留。这里不声称 (16)–(18) 单独保证 (19) 或全部原梯度。

## 6. 四个完整必要低式

用已恢复的两中心定义
$$
d_u=t u_2+s u_3+u_4,\qquad
e_u=t u_3+s u_4+u_5,
$$
$$
d_n=t n_3+s n_4+n_5,
$$
$$
s_u=6u_0+38u_1+63u_2+36u_3+5u_4,
$$
$$
t_u=6u_1+38u_2+63u_3+36u_4+5u_5,
$$
$$
t_n=6n_1+38n_2+63n_3+36n_4+5n_5.
\tag{20}
$$
这些仍是实际配对：
$d_u=u(X^2YH)$、$e_u=u(X^3H)$、
$d_n=n(X^3H)$、$s_u=u(\mathcal U)$、
$t_u=u(XV)$、$t_n=n(XV)$。

令
$$
\boxed{E_0=t n_2+s n_3+n_4,}
$$
$$
\boxed{E_1=s_u-5\eta d_u,}
$$
$$
\boxed{E_2=t_n-5\eta d_n,}
$$
$$
\boxed{E_3=t_u-\eta[5e_u+(36-5s)d_u].}
\tag{21}
$$
$E_i$ 只为本篇的位置误差编号，不与原活动 mean 的同名字母混同。

其全部普通配对关系是
$$
u(YF_{\rm can})=E_1,\qquad
n(YF_{\rm can})=-5\eta E_0,
$$
$$
u(XF_{\rm can})=E_3,\qquad
n(XF_{\rm can})=E_2-\eta(36-5s)E_0.
\tag{22}
$$
其中 $n(\mathcal U)=0$ 是 $(X+Y)g$ 在 $Z=-1$ 处的字面评价为零；前四个 $H$ 配对在 (9)–(13) 中已经保留。故 (22) 没有省略另一个原中心。

因此整个实际面必须满足
$$
\boxed{E_0=E_1=E_2=E_3=0.}
\tag{23}
$$
$E_0$ 来自真实同根 Hankel 核，其余三式是已成 $F_{\rm can}$ 的实际配对。通过前篇的 $E_s,E_t,E_c$、$\mathfrak Q_R,\mathfrak K_R,\mathfrak J_R$ 普通误差链，全部回到真实四列、完整原 $P/N$ 和第三阶原 jet；没有加入 $R$ 的 mean。

这里采用 $E_2$ 而不是字面 $n(XF_{\rm can})$，只相差显示的 $\eta(36-5s)E_0$。因此这个降次没有换掉条件或遗漏普通标签。

## 7. 两参数多项式来源与准确次数

把 (11)–(15) 代入 (21)。唯一非恒定分母是 $d$ 的正幂，且统一 $25d^2$ 已清所有非恒定分母。定义
$$
\boxed{\mathcal E_i=25d^2E_i\in
\mathbb Q[\eta,s,d]/(\eta^2-3\eta+3),\quad i=0,1,2,3.}
\tag{24}
$$
不执行展开也可由显示 DAG 逐项读出：
$$
\deg_{s,d}\mathcal E_0\le5,\quad
\deg_{s,d}\mathcal E_1\le4,\quad
\deg_{s,d}\mathcal E_2\le5,\quad
\deg_{s,d}\mathcal E_3\le5.
\tag{25}
$$
次数只是上界，没有预报某式非零或某个头为单位。

由于 (10)，原面上的 (23) 与 (24) 完全等价。即使将来有普通组合
$1=\sum A_i\mathcal E_i+B(\eta^2-3\eta+3)$，或
$d^N=\sum A_i\mathcal E_i+B(\eta^2-3\eta+3)$，
其回原方向也已经明确：先以 (24)、(22) 回实际两中心，再用前篇原 $P/N$ 与 jet 标签，最后只反已经由 (10) 支付的 $d$。没有纯参数分母的隐藏开图。

本篇没有构造或运行这样的组合。若四式有剩余共同零点，必须保留全部根；再由 (13) 回到实际活动四次，并检查原标记因子、支撑差、无基点及完整物理条件，不能把四式的抽象解直接认作临界点。

## 8. 原支撑与有限模型的边界

当前必要模型中须继续保留：

- 原活动四次 $g=a_A^2a_Ba_C$ 的真实标记和 $A,B,C,Z,R$ 支撑差；在本面 $Z=-1,R=\infty$，它们并未被一个裸 quartic discriminant 替代；
- 原 $g(-1)$ 单位。由 (5) 它等于 $s_u$，所以 (21) 在真实面同时支付 $d_u$，但不逆未知 $e_u,t_u$；
- 原 $F_{\rm can},G$ pencil 的无基点及实际四列秩四。某个左核 $2\times2$ determinant 非零不能代替这条条件；
- $H$ 的整个二次代数，包括其二重根。没有反演其 discriminant；
- 真权重、一般双点 trace、所有物理尺度、活动/confluent mean 及全部原 $P/N$。不把这些降为四个位置式。

这里没有由次数界断言两参数商有限，更没有断言其维数、长度或空性。它是四个新、完整原标签的低次位置输入，不是原 Hcal 或任何既冻目标的换序、改算法或补字段。

原 $R=0$ 另给 $Z=5$ 的位置面，但固定 $K$ 并不具备随意交换两个原端点的数值对称。下文第 10 节独立从其真实齐次列推导，不复制当前端点常数。

## 9. 第一端的已成内容

本篇完整给出原 $R=\infty$ 面的 $Z=-1$ 普通恢复、新位置头 $d$ 的原单位、全部 $g$ 与两中心的同点两参数恢复、整个 phase 二次，以及四个显示的低次原必要式和全部反向标签。所有其它权面和实际几何限制仍保持。

没有开始任何 mathematical preflight、消元、求幂测试或新首次运行；没有恢复 Hcal、旧同 $Q$、二十列或 K16 的任何目标。


## 10. 原 R=0：真实 Z=5、坐标运输与原列数值

现在另进入原 $R=0$ 的整面，使用新的本节参数；不与第 2–9 节的 $s,d,g_i,u_i,n_i$ 拼成同一个数值图。

原残余式给
$$
h(Z,0)=-Z^2(Z-5)=0.
$$
$R\ne Z$ 的原支撑差支付 $Z$，所以准确普通返回
$$
\boxed{Z=5.}
\tag{26}
$$
$h_R'(5,0)=-160$；原 polar 的实际一阶头因再乘 $(5-0)^2$ 为 $-4000$。

先在原坐标 $(X_{\rm old},Y_{\rm old})$ 中将 $g(0)$ 以旧单位归一：
$$
g_{\rm old}=Y_{\rm old}^4+
g_1X_{\rm old}Y_{\rm old}^3+
g_2X_{\rm old}^2Y_{\rm old}^2+
g_3X_{\rm old}^3Y_{\rm old}+
g_4X_{\rm old}^4.
\tag{27}
$$
原固定 $K$ 直接给
$$
k_5=-4000X_{\rm old}Y_{\rm old}^4
+3975X_{\rm old}^2Y_{\rm old}^3
-1260X_{\rm old}^3Y_{\rm old}^2
+155X_{\rm old}^4Y_{\rm old}
-6X_{\rm old}^5.
\tag{28}
$$

现在只为使用同一个接触公式，令
$$
X=Y_{\rm old},\qquad Y=X_{\rm old}.
$$
真实 $R$ 于是记为 $[1:0]$；固定矩阵同时运输为
$K^\sharp=P_{\rm rev}KP_{\rm rev}$，系数向量也同时反序。**不继续使用未反序的 $K$ 数值。**

归一原零尺度后，
$$
\mathcal U=YV,\quad
\boxed{
V=-4000X^4+3975X^3Y-1260X^2Y^2+155XY^3-6Y^4.
}
\tag{29}
$$
故本端的 $v_0=-4000,v_1=3975$。

定义本端的实际中心为
$$
u=P_{\rm rev}K^{-1}\operatorname{coef}(X_{\rm old}g_{\rm old}),
$$
$$
n=P_{\rm rev}K^{-1}
\operatorname{coef}((X_{\rm old}-5Y_{\rm old})g_{\rm old}).
\tag{30}
$$
其中 $X_{\rm old}-5Y_{\rm old}=Y-5X$。这个实际零点线性因子相对于适配坐标中 $X-Y/5$ 只差常数 $-5$，原配对按 (30) 保留，不省略该尺度。

## 11. 第二端的新头与全部系数恢复

仍写
$$
H=X^2+sXY+tY^2,\qquad D=s+5t.
\tag{31}
$$
本端 $D$ 与前端的 $d=t-s$ 不是同一个多项式。

从 (30) 的固定 inverse 行直接得到
$$
u_0=5u_1,\quad u_2=-\frac1{32},\quad
n_0=5n_1+5,
$$
$$
n_2=\frac{5g_1-6}{32},\qquad n_3=\frac{g_3}{5}.
\tag{32}
$$
同一真实 $G=Y^2H$ 与 $C_n\sim YH$ 给完全相同位置的五个核关系 (9)。第一式现在是
$$
\boxed{D u_1=\frac1{32},\qquad D^{-1}=32u_1.}
\tag{33}
$$
所以 $D$ 在这一原面为真单位。

令
$$
A=sD-t.
$$
前四个核关系与固定 inverse 的全部低行顺次给
$$
\boxed{
u_1=\frac1{32D},\quad u_0=5u_1,\quad
u_2=-\frac1{32},\quad u_3=\frac{A}{32D},
}
\tag{34}
$$
$$
\boxed{
n_1=\frac{(172-270s-5120t)D+270t-25}{1024D^2},
\quad n_0=5n_1+5,
}
$$
$$
\boxed{
n_2=-Dn_1-5t,\qquad n_3=A n_1+5st.
}
\tag{35}
$$
然后恢复全部实际系数：
$$
\boxed{
g_1=5u_1+54u_3+\frac18,\qquad
g_3=5n_3,\qquad g_4=u_3-n_3,
}
$$
$$
\boxed{
g_2=u_1+\frac{54}{5}g_4-\frac{1-g_1}{8}-n_1.
}
\tag{36}
$$

这些常数并非由第一端复制。例如固定 $K$ 的两行分别给
$$
u_1=\frac{g_1}{5}-\frac{54g_3}{25}
-\frac{54g_4}{5}-\frac1{40},\qquad
u_3=\frac{g_3}{5}+g_4,
$$
所以 (36) 第一式正是两行相消。再用 (32)，
$$
32n_2=25u_1+270u_3-\frac{43}{8},
$$
即
$$
\boxed{
1024D n_2=(270s-172)D-270t+25.
}
\tag{37}
$$
与 $n_2=-Dn_1-5t$ 合起来，恰为 (35)。这显示了所有高整数常数的普通源。

剩余四个中心坐标直接定义为
$$
\boxed{
u_4=-\frac{g_2}{32}-\frac{g_3}{40}
-\frac{g_4}{8}+\frac1{128},\qquad
u_5=-g_4-u_4,
}
$$
$$
\boxed{
n_4=\frac{5g_3-g_2}{32}-\frac{g_3}{40}
+\frac{6-5g_1}{128},\qquad
n_5=-g_4-n_4.
}
\tag{38}
$$
逐步相减 (32)–(38) 可回全部原固定 inverse 行和前四个核关系；只有 (33) 所付的 $D$ 出现在非恒定分母中。

## 12. 第二端的整 phase、实际四次与四个低式

相位仍为整个
$$
\eta^2-3\eta+3=0;
$$
它不是从第一端选取后搬来的一个复数。前篇对当前实际 $V,H$ 的恢复给
$$
\boxed{
F_{\rm can}
=V-\eta H[-4000X^2+(3975+4000s)XY].
}
\tag{39}
$$
其最高两项为
$-4000(1-\eta)X^4+3975(1-\eta)X^3Y$，
常数项为 $-6Y^4$；最高头仍是旧单位。

依本端 (34)–(38) 置
$$
d_u=tu_2+su_3+u_4,\quad e_u=tu_3+su_4+u_5,\quad
d_n=tn_3+sn_4+n_5,
$$
$$
s_u=-6u_0+155u_1-1260u_2+3975u_3-4000u_4,
$$
$$
t_u=-6u_1+155u_2-1260u_3+3975u_4-4000u_5,
$$
$$
t_n=-6n_1+155n_2-1260n_3+3975n_4-4000n_5.
\tag{40}
$$
它们仍是 (20) 同样的实际配对，但 $V$ 已换成 (29)，没有沿用第一端常数。

四个原位置误差为
$$
\boxed{
E_0=tn_2+sn_3+n_4,\quad
E_1=s_u+4000\eta d_u,\quad
E_2=t_n+4000\eta d_n,
}
$$
$$
\boxed{
E_3=t_u-\eta[-4000e_u+(3975+4000s)d_u].
}
\tag{41}
$$
直接对 (39) 配对给
$$
u(YF_{\rm can})=E_1,\qquad
n(YF_{\rm can})=4000\eta E_0,
$$
$$
u(XF_{\rm can})=E_3,\qquad
n(XF_{\rm can})=E_2-\eta(3975+4000s)E_0.
\tag{42}
$$
这里 $n(\mathcal U)=0$ 是原 $(X_{\rm old}-5Y_{\rm old})g_{\rm old}$ 在实际 $Z=5$ 的评价，而不是对未知位置作一次选根。

因此本端同样必要有 $E_0=E_1=E_2=E_3=0$，每个来源都通过同一真实 $F_{\rm can}$ 两中心模型回到完整原 $P/N$ 和第三阶 jet。统一定义
$$
\boxed{
\mathcal F_i=1024D^2E_i
\in\mathbb Q[\eta,s,t]/(\eta^2-3\eta+3),
}
\tag{43}
$$
清全部非恒定分母后，
$$
\deg\mathcal F_0\le5,\qquad
\deg\mathcal F_1\le4,\qquad
\deg\mathcal F_2\le5,\qquad
\deg\mathcal F_3\le5.
\tag{44}
$$
仍只断言上界，不预报非零、互素、有限或空。

## 13. 两端的共同边界与真正后继

两端都是原位置闭面上的必要低次模型，所用 $d$ 或 $D$ 都有显示的原普通 inverse。清分母后的四式可以作为将来的独立首次输入，但它们尚未进行任何数学运行。

第二端须继续保原 $g_{\rm old}$ 的真实 $A^2BC$ 标记、全部支撑单位及 $g_{\rm old}(5)$ 单位；此处 $s_u=5g_{\rm old}(5)$。还须保实际 $F_{\rm can},G$ 四产品秩四及其 pencil 无基点、整个 $H$ 二次根、原权重和一般双点 trace、所有物理尺度和活动/confluent mean。第 8 节的全部范围限制也原样适用。

两个模型分别有正确的原 $Z/R$ 列、导数和数值 $K$ 运输。它们不能作为一般 $R$ 的同一坐标模板，不把原 $R=0$ 与原 $R=\infty$ 两个闭面当作一般位置的开覆盖。

本篇新增的是两端各自全同点、全根、保厚度的四个低次位置输入。原 exact e2 整图、这两个端面是否为空，以及所有非端点位置仍未由本篇排除。没有使用外部 $R$ 的 mean，也没有恢复任何已冻结计算。
