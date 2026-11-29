# R1374：原 source CM 坐标的准确相位、坐标间隙与完整整盘轮廓

日期：2026-11-29。会话：Astra-serre-24b8836b-20261126；global_route / root / o2_gaussian_resume。

**已证明。** 在原 $p\equiv11\pmod {12}$、$p>37$ 的最高实际纯型中，R1197 的原 source 圆盘参数与 R1209 的同一 target 周期具有确定的相位。若 $\lambda_0$ 保持 R1197 (1197.5) 的定义，而 $\beta_0=2c_1\sqrt{A_{\rm tail}}$，则
$$
\boxed{\qquad
(\beta_0^3\lambda_0)^{-1}=3A(1)^6\in\mathbf F_p^\times.
\qquad}
$$
同一 source 坐标在粗 CM 尾参数中有长度 $2n+2$ 的真实间隙。结合已付的全部 mixed normal，这把先前的共同三角旗标加强为整个原 Abel 轮廓的精确式，而非仅第一个尚未消失的系数：
$$
\boxed{\qquad
\overline{\mathcal H}_{\Omega_T}(w)
=-\frac{3\gamma^2\beta_0^{m+1}}{\tau A_{\rm tail}}
  \bigl(L_\lambda(T)-L_0(T)\bigr),\qquad
\lambda^3=3A(1)^6w.
\qquad}
$$
这里 $\Omega_T=\pi_0^{-p}U_m\Psi_T$ 是原实际 PS 返回；两 natural deck 保持同一个 $T$、同一个 $\lambda$ 和同一个整体常数。参数、积分尺度和全部 Frobenius 均来自原对象。

本篇最后把这个式子放回 R1273 的真实 $I/pI$，给出整个饱和 whole-MW 族的共同根读数。尚未证明其在每个非零原有理剩余点都不为零，也未证明原最后列非包含。没有将相位单位当成 O4 的完成。

## 1. 各个坐标与原归一

保持
$$
p=12g-1=6n+5>37,\quad n=2g-1,\quad
m=3n+2=(p-1)/2,\quad
e_0=m(p+1),\quad \pi_0^{e_0}=p,\quad
\varepsilon=\pi_0^m.
\tag{1374.1}
$$
写
$$
r=1-b^3,\quad A(b)=bQ(b^3),\quad
u^m=r^{n+1}A(b),\quad
Q_0=\binom mn,\quad A_1=A(1)=-Q_0.
$$
$Q$ 是 R1028/R1209 同一个首一 Jacobi 多项式。原 source coarse 坐标为 $a$，Igusa/target 坐标为 $b$；在原 connected ordinary 分量上准确有 $a=b^p$。

下列坐标不得混用：

| 符号 | 同一个原对象上的含义 |
|---|---|
| $w=(a-1)/p^3$ | R1184/R1193 的原有理闭圆盘坐标 |
| $z_{\rm CM}=(a-1)/\varepsilon^{3p}=\varepsilon^3w$ | R378/R1033 的原整 source 完成参数 |
| $V=A_0B_0$ | 原 full-$p$ CM 尾上的细层函数 |
| $t_D=\sqrt{x_D}=V^3$ | 原粗 CM 尾在 $Q$ 的局部参数 |
| $t_{\rm per}=f_1/f_0$ | R1209 的 good target 有限周期比 |

原 full 分支保持
$$
c=A_0^{p+1}-B_0^{p+1},\quad
U=(A_0^{p+1}+B_0^{p+1})/2,\quad
U^2=V^{p+1}+A_{\rm tail},\quad A_{\rm tail}=c^2/4,
$$
$$
x_D=V^6,\quad y_D=UV^3,\quad z_D=V^{-3}.
\tag{1374.2}
$$
所以 R1197 (1197.4) 写的 $t=\sqrt{x_D}$ 在这个分支就是 $t_D=V^3$。以下的
$$
\boxed{\qquad
\lambda_0=\left.\frac{d\bar z_{\rm CM}}{dt_D}\right|_Q
\qquad}
\tag{1374.3}
$$
逐字保持 R1197 (1197.5)；没有把该导数偷偷换成对 $V$ 或 $t_{\rm per}$ 的导数。$V$ 在 full 曲线上是一阶参数，而粗商参数 $t_D$ 是其三次方，两者的阶数差正是原有效 $\mu_3$ 商。

原 good target 采用
$$
r=v^3,\quad b=(1-v^3)^{1/3},\quad
E_{\rm good}:Y^2=X^3+3bvX+(1-2b^3),
$$
$$
f_0=F(v^3),\quad f_1=vG(v^3)=vA(b)/A_1,\quad
t_{\rm per}=vG(v^3)/F(v^3),
\tag{1374.4}
$$
其中 $F={}_2F_1(1/6,1/6;2/3;-)$、$G={}_2F_1(1/2,1/2;4/3;-)$，所用 jet 次数均小于 $p$。特别 $t_{\rm per}=v+O(v^4)$。

R1209 (1209.10) 的原一次单位在 $b=1$ 处仍记为 $c_1$。在同一 centre/node frame 中
$$
W=\pi_0V=y_{\rm good}^2+3x_{\rm good}^2,\qquad
t_{\rm per}=c_1W^m,\qquad
u=\tau W^{m+1}K(t_{\rm per}),\quad K(0)=1.
\tag{1374.5}
$$
这是实际 quotient 的有限晶体比较，不从一个幂次方程任选根。

## 2. 真正的 source 首齐次式及其精度

在 R1021 的实际 full 变形环取 tame eigenparameters
$x=T(P),y=T(Q)$；它们与原参数有相同一次项。令
$\varpi^2=\pi_0$，$x=\varpi\alpha,y=\varpi\beta$。记同一个 Dickson 多项式
$$
\mathcal D=
\frac{\alpha^{p^2}\beta-\alpha\beta^{p^2}}
     {\alpha^p\beta-\alpha\beta^p}.
\tag{1374.6}
$$
它确为多项式，而非只在一个分支上定义的商。实际 $p$ 挠点根乘积给
$$
\prod_{i,j\in\mathbf F_p}(Z-i\alpha-j\beta)
=Z^{p^2}-\mathcal DZ^p+
(\alpha^p\beta-\alpha\beta^p)^{p-1}Z.
\tag{1374.7}
$$
R378 (378.15)–(378.22) 的 Weierstrass 分解逐项比较 $T^p$ 系数：在除去 $\varpi^{p^2-p}=\varepsilon^p$ 后，其首系数是 $-\mathcal D$ 乘原非零常数。source Hasse 在 $j=0$ 的 fine 参数处有简单零，故实际 source fine 参数的同一首项为 $d\mathcal D$，$d\ne0$。

这里先锁定两个参数的**同一个整零截面**。原 $c_1$ 来自 $j=0$ 的实际 CM 椭圆曲线及原六标记，其 good 模型在 $v_{\rm src}=0$ 是 $Y^2=X^3-1$。取足够未分歧底后，其 $\mathbf Z[\zeta_3]$ 作用整地存在。因为 $p\equiv-1\pmod3$，
$
\mathbf Z[\zeta_3]\otimes\mathbf Z_p
=\mathcal O_{\mathbf Q_{p^2}}.
$
在每个实际 $E[p^r]$ 上把原 CM 作用按 $p$ 完备化，并取兼容极限，得到该同一 BT／形式群上的整 $\mathcal O_{\mathbf Q_{p^2}}$ 作用。因此全部 Teichmüller 单位 $\mu_{p^2-1}$ 都提升为这个实际 CM deformation 的整自同构。用这些提升作 framed isomorphism，原 CM 点被 R1021 的完整 framing 群严格固定；prime-to-$p$ 六标记按原 étale 运输保持。

source eigenparameter 的角色 $\zeta^{1-p}$ 非平凡。取一个使 $\zeta^{1-p}-1$ 为单位的 $\zeta$，在这个固定整点评价便得 $u_{\rm src}(c_1)=0$。而实际 $v_{\rm src}$ 也严格在同一点为零。二者均为同一 $W[[v_{\rm src}]]$ 的通用变形参数，故
$v_{\rm src}=\kappa u_{\rm src}+O(u_{\rm src}^2)$、$\kappa\in W^\times$。这排除了独立的 $p$ 常数项；仅有模 $p$ 切向相同不足以作本次精度比较。

这里还需保留超过特殊纤维的精度。R1021 §4 的 source framing 角色为 $\zeta^{1-p}$，所以它的 tame eigenparameter 在 $x,y$ 中的次数是
$p(p-1)$ 模 $p^2-1$，最小次数正是 $p(p-1)$。在实际 constant affine 图上因而有
$$
u_{\rm src}=\varepsilon^p(d_0\mathcal D+pR_{\rm src}),
\tag{1374.8}
$$
其中 $R_{\rm src}$ affine 整，$d_0$ 为原单位提升。实际 good fine 坐标 $v_{\rm src}$ 满足
$v_{\rm src}^3=1-a^3$，它与 $u_{\rm src}$ 之差只有同一一次单位和二次以上项。吸收这一个已来自原参数的线性单位后，记首系数为 $d$。由于
$$
mp=2m^2+m>m^2,\qquad e_0>m^2,
$$
在本次全部 normal 所需的 $\pi_0^{m^2+1}$ 精度内，
$$
\boxed{\qquad
z_{\rm CM}=-\frac{d^3}{3}\mathcal D^3
\quad\bmod \pi_0^{m^2+1}.
\qquad}
\tag{1374.9}
$$
证明是把 $a=(1-v_{\rm src}^3)^{1/3}$ 代入
$(a-1)/\varepsilon^{3p}$；eigenparameter 的高项含 $p$，fine 坐标的非线性项至少含额外的 $\varepsilon^p$，二者都超过 $m^2$。这里仅在 $Q$ 所在的同一个 affine 图上使用整性，不向 node 的另一侧扩大声明。

以下 $d,c_1,\tau,A_{\rm tail},\lambda_0$ 及 normal 系数均表示 $k$ 中的原剩余首系数；在 (1374.8)–(1374.9) 中使用它们的任意相容 $W$ 提升时，差含 $p$，已超过所需精度。不声称任意 $W$ 提升满足下述严格等式。

还不能由 $d^m$ 决定 $d$。实际来源提供的是以下准确立方式：
$$
\boxed{\qquad d^3=c_1^{3p}.\qquad}
\tag{1374.10}
$$
在原 connected ordinary 分量上令 $x=0$。此时
$\mathcal D(0,y)=y^{p(p-1)}$，原 coarse 关系 $a=b^p$ 给
$v_{\rm src}^3=(v^3)^p$。由 (1374.4)–(1374.5)，target 的首 fine 项为
$c_1y^{p-1}$。比较 $y^{3p(p-1)}$ 的首系数便得 (1374.10)。这在同一完整局部环的初始形式中进行，保留 source/target 的 Frobenius 方向；只使用立方等式消去 fine $\mu_3$ 选择，不声称选定 $d=c_1^p$。

## 3. 原 $\lambda_0$ 的准确值与坐标间隙

R378 (378.24) 在 (1374.2) 的同一 Cartan 特征坐标中给
$$
\mathcal D=-\frac Vc
\left((U+c/2)^{p-1}-(U-c/2)^{p-1}\right).
\tag{1374.11}
$$
取 $U(Q)=\sqrt{A_{\rm tail}}$、$c=2\sqrt{A_{\rm tail}}$ 的支。因为
$U=\sqrt{A_{\rm tail}}+O(V^{p+1})$，
$$
\mathcal D=-(2\sqrt{A_{\rm tail}})^{p-2}V
               \bigl(1+O(V^{p+1})\bigr).
$$
结合 (1374.9)–(1374.10)，得到
$$
\boxed{\qquad
\lambda_0=
\frac{c_1^{3p}(2\sqrt{A_{\rm tail}})^{3p-6}}3,\qquad
\bar z_{\rm CM}
=\lambda_0t_D+O(t_D^{2n+3}).
\qquad}
\tag{1374.12}
$$
这里 $(p+1)/3=2n+2$，所以第一项之后的粗尾次数至少是
$1+(p+1)/3=2n+3$。式 (1374.9) 还说明在读取全部 normal 的精度内没有额外低 $\pi_0$ 坐标项。故 (1374.12) 不只是一个抽象的一次切向量比较，而能用于整个次数至多 $n$ 的原轮廓。

换另一个 full 提升时，相应的 $V,t_D$ 及平方根同时运输；下节所用组合保持不变。

## 4. 实际 Weil–Igusa 相位落在 $\mathbf F_p$

R1208 (1208.26)–(1208.28) 在这个同一 good frame 中已证明
$$
B_{\rm good}=-2A_1,\quad
\tau=\frac{B_{\rm good}^{p+1}}{A_1}=4A_1,\quad
A_{\rm tail}=-\frac{3\gamma^2}{B_{\rm good}^{2p}},
\quad \gamma^p=-\gamma.
\tag{1374.13}
$$
令 $s^2=-3$；本行 $p\equiv-1\pmod3$ 给 $s^p=-s$。因此
$\sqrt{A_{\rm tail}}=\pm s\gamma/B_{\rm good}^p$ 可以且实际只能按两支符号取在 $\mathbf F_p^\times$ 中。这里没有把 $\gamma$ 本身误放进 $\mathbf F_p$。

原 (1209.11) 仍是
$$
\tau^m=A_1c_1^{m+1}.
$$
由于 $\tau\in\mathbf F_p^\times$ 且 $2(m+1)=p+1$，
$$
\boxed{\qquad c_1^{p+1}=A_1^{-2}.\qquad}
\tag{1374.14}
$$
特别 $c_1^{p^2}=c_1$，但不要求 $c_1\in\mathbf F_p$。

定义
$$
\beta_0=2c_1\sqrt{A_{\rm tail}},\qquad
\theta=(\beta_0^3\lambda_0)^{-1}.
$$
保留 (1374.14) 的全部指数而代入 (1374.12)，即
$$
\beta_0^3\lambda_0
=\frac{c_1^{3(p+1)}
 (2\sqrt{A_{\rm tail}})^{3(p-1)}}3
=\frac1{3A_1^6}.
$$
所以
$$
\boxed{\qquad \theta=3A_1^6\in\mathbf F_p^\times.\qquad}
\tag{1374.15}
$$
$\beta_0^{m+1}=2^{m+1}\tau^m
(\sqrt{A_{\rm tail}})^{m+1}/A_1$ 亦在 $\mathbf F_p^\times$。下文的共同系数于是确为 $\mathbf F_p$ 单位。选平方根的另一号使 $\beta_0^3$ 和 $\lambda_0$ 同时改号，不改变 $\theta$ 或该共同系数。

## 5. 全部 normal 一起给出完整 Abel 多项式

允许两 natural deck 的实际首中心输入
$$
S(b)\in k[B]_{\le n}\oplus b\,k[B]_{\le n},\qquad B=b^3,
$$
并始终选 R1214/R1219 的实际纯型格中的 $\Omega_S$。下述公式只用于已由该实际格实现的首中心；不据环境多项式空间添入额外整方向。尤其 $S=A$ 时保留 R1219 的 $\Omega_A=\pi_0H_A$ 归一，不以未缩的 $H_A$ 代替实际余切。在 $b=1$ 令
$$
\mathcal E_S(t_{\rm per})
=\frac{S(b)\,db/dt_{\rm per}}{A(b)K(t_{\rm per})}
=-\frac{v^2F^3S(b)}{A_1}
=\sum_{k\ge1}e_{k-1}(S)t_{\rm per}^{3k-1}.
\tag{1374.16}
$$
R1209 (1209.14)、R1213 (1213.8) 已从全部 node/centre 项及完整有限角证明：在同一个 constant affine 帧中逐 normal 读取，
$$
N_k=(3k-1)m,\quad d_k=km-(n+1),\quad
\Omega_S^{[N_k]}=\frac{mc_1^{3k}}{3\tau d_k}
                 e_{k-1}(S)\,dH_k,\quad 1\le k\le n+1,
\tag{1374.17}
$$
$$
H_k=\frac{\Theta^{3k-3}(UV^{m-2})}
 {(-1)^{k-1}(3k)!/6}.
$$
这是任意混合 $S$ 的完整层公式，不以低 CM jets 已零为前提；正方向的 $S=A$ 也保留。

置 $h=n+1-k$。由 $\Theta V=2U,\Theta U=V^p$，每次作用后的 $V$ 指数仍只相差 $p+1$。因此对 $h\ge1$，
$$
H_k(t_D)-H_k(Q)
=b_k t_D^h+O(t_D^{h+2n+2}),\qquad
b_k=
\frac{6\,2^{3k-3}(5/2)_{3k-3}
(\sqrt{A_{\rm tail}})^{3k-2}}{(3k)!}.
\tag{1374.18}
$$
对 $k=n+1$ 必先减去真实常数 $H_{n+1}(Q)$；余项从 $t_D^{2n+2}$ 开始，不贡献次数 $\le n$。不能将这个 top primitive 的常数本身写成零。

原积分
$$
\mathcal H_{\Omega_S}(w)
=\pi_0^{-m^2}\int_{c_1}^{x(w)}\Omega_S
\in W(k)\langle w\rangle,\quad
\mathcal H_{\Omega_S}(0)=0,\quad
\deg\overline{\mathcal H}_{\Omega_S}\le n
\tag{1374.19}
$$
使用 R1193/R1233/R1273 的完整尾界；其中所有 $p$ 倍次数的积分分母已经包含。对系数 $w^h$，惯性及
$z_{\rm CM}=\varepsilon^3w$ 强迫其模 $p$ 的 normal 为
$N=m^2-3mh=N_k$。其它 normal 不产生这一单位层。

式 (1374.12)、(1374.18) 的间隙同时大于 $n$，所以所求系数准确为
$$
[w^h]\overline{\mathcal H}_{\Omega_S}
=\frac{mc_1^{3k}}{3\tau d_k}
  e_{k-1}(S)b_k\lambda_0^{-h},\qquad h=n+1-k.
\tag{1374.20}
$$
这里用了 $N_k+3mh=m^2$；没有从纯旗标猜测所有混合系数。

为核其常数，令 $3k=m+1-3h$。在特征 $p$ 中
$$
\frac1{d_k}=-\frac6{m+2-3h},\qquad
(5/2)_{3k-3}
=(-1)^{h+1}\frac{(m-2)!}{(3h)!},
$$
$$
\frac{3m(m-2)!}{2(m+2)!}=-\frac43.
$$
逐项代入得到
$$
\boxed{\qquad
[w^h]\overline{\mathcal H}_{\Omega_S}
=-\frac{4\beta_0^{m+1}}{3\tau A_{\rm tail}}\,
 (-1)^h\binom{m+2}{3h}\theta^h e_{n-h}(S),
\quad 1\le h\le n.
\qquad}
\tag{1374.21}
$$
这些下降阶乘和积分分母均小于 $p$，没有新分母例外。

## 6. 同一实际返回的全 Möbius 周期

原输入空间是
$$
\mathscr T=k[B]_{\le n}\oplus b^2k[B]_{<n},\quad
\mathscr D=r\partial_b^2-4b^2\partial_b-\frac94b,
\quad \mathcal C(T)=-3\gamma^2\mathscr DT.
$$
保持 R1204/R1214 的实际返回
$\Omega_T=\pi_0^{-p}U_m\Psi_T$，其首中心为
$S=\mathcal C(T)$。R1208/R1210 的同一周期原函数给
$$
e_{k-1}(\mathscr DT)
=-(3k)(3k+1)[t_{\rm per}^{3k}]\frac{T(b(t_{\rm per}))}
 {A(b(t_{\rm per}))}.
\tag{1374.22}
$$
定义 R1316 的同一个外参数周期
$$
L_\lambda(T)=
[t_{\rm per}^{m+1}](1-\lambda t_{\rm per})^m
 \frac{T(b(t_{\rm per}))}{A(b(t_{\rm per}))}.
\tag{1374.23}
$$
$T/A$ 是 $t_{\rm per}^3$ 的级数，所以 $L_\lambda$ 只含
$\lambda^{3h}$，$0\le h\le n$。外部 $\lambda$ 固定，绝不随 Frobenius 取 $p$ 次幂。

恒等式
$$
\binom{m+2}{3h}(m+1-3h)(m+2-3h)
=(m+2)(m+1)\binom m{3h},\quad
(m+1)(m+2)=3/4
$$
把 (1374.21)–(1374.22) 化为
$$
\boxed{\qquad
\overline{\mathcal H}_{\Omega_T}(w)
=C_{\rm CM}\bigl(L_\lambda(T)-L_0(T)\bigr),\quad
C_{\rm CM}=-\frac{3\gamma^2\beta_0^{m+1}}
 {\tau A_{\rm tail}}\in\mathbf F_p^\times,\quad
\lambda^3=3A_1^6w.
\qquad}
\tag{1374.24}
$$
这是原 $c_1$、原 source $w$、原 return 及完整两 deck 上的一个等式。对有理剩余点 $w\in\mathbf F_p$，立方映射在 $\mathbf F_p$ 上为双射，故有唯一
$\lambda\in\mathbf F_p$。对一般剩余域，右边只依赖 $\lambda^3$，无需选根。

## 7. 原饱和 whole-MW 族的共同根，严格留在 I/pI

沿用 R1268/R1273/R1307 的实际 $W$-格、正则 Hecke 模和关联型：
$$
v=xe+qye,\quad x_0=x\bmod\operatorname{Ann}(q),\quad
I=(x_0,y)\subset\mathcal R,\quad
M=\mathcal R(y,-x_0),\quad
M^{\rm sat}=(M\otimes_WF)\cap\mathcal R^2.
$$
原限制对偶准确为 $(M^{\rm sat})^*\simeq I$。记
$\xi=[x_0],\eta=[y]\in I/pI$。R1307 的原规范状态为
$$
\mathbb U=\epsilon_\infty\sum_iU_i\otimes\bar r_i^\vee,\quad
\mathbb V=\mathsf Q\mathbb U,\qquad
v_{U_i}=q\bar r_i\bar e.
$$
定义
$$
\mathbb T=\eta\,\mathbb V-\xi\,\mathbb U
\in\mathscr T\otimes_k(I/pI).
\tag{1374.25}
$$
所有乘法都是 $\mathcal R/p\mathcal R$ 在 $I/pI$ 上的原作用。$\xi,\eta$ 不是它们在 $\mathcal R/p\mathcal R$ 中的像；允许 inactive 因子。

自然评价的约定保持 R1273 (1273.6)。若以 R1223 的
$v_T=\Pi^{-1}h_T$ 记录返回，则自然余切是
$h(v_T)=\epsilon_{\rm pol}h_T$，其中
$\epsilon_{\rm pol}\in\{1,-1\}$ 是 R1220 已固定的杯积槽序符号，不是可选缩放。把 (1374.24) 应用于整个 ambient $\mathcal R^2$ 的两组原基行，再按 R1273 (1273.21) 限制到饱和模，得到
$$
\boxed{\qquad
\sum_{j=1}^n[z_j]w^j
=\epsilon_{\rm pol}\epsilon_\infty^{-1}C_{\rm CM}
 \bigl(L_\lambda(\mathbb T)-L_0(\mathbb T)\bigr)
\quad\text{于 }(I/pI)[w],\qquad
\lambda^3=3A_1^6w.
\qquad}
\tag{1374.26}
$$
左边的 $z_j$ 正是 R1273 (1273.15) 的实际整 Abel 系数对偶，不是只与其同旗标的另选行。完整 ambient 行的任意同余整提升只改变 $pI$，故等式在 $I/pI$ 中有定义。共同 $-d$ whole-MW 系数仍按 R1273 (1273.4) 的约定去掉；恢复它只把两边乘同一个已定单位。

在完整式 (1374.26) 之后，原点的真实周期还允许严格消去 $L_0$，但必须在本来的模中证明。R1233 (1233.6)、(1233.14) 给
$
\vartheta(r_i y)=\epsilon_{\rm pol}\kappa L_0(U_i),\qquad
\vartheta(r_i x_0)=\epsilon_{\rm pol}\kappa L_0(\mathsf Q U_i),
\quad
\kappa=-\frac{24\gamma^2\,2^m\nu(m+1)(m+2)}{A_1}.
$
按同一对偶基求和，在 $\mathcal R/p\mathcal R$ 中准确有
$
L_0(\mathbb U)=\frac{\epsilon_\infty}{\epsilon_{\rm pol}\kappa}\bar y,
\qquad
L_0(\mathbb V)=\frac{\epsilon_\infty}{\epsilon_{\rm pol}\kappa}\bar x_0.
$
因此
$
\boxed{\qquad
L_0(\mathbb T)
=\frac{\epsilon_\infty}{\epsilon_{\rm pol}\kappa}
(\eta\bar x_0-\xi\bar y)=0
\quad\text{于 }I/pI.
\qquad}
\tag{1374.26a}
$
最后的零来自整恒等式 $yx_0-x_0y=0$ 经原模作用约化，而非假设
$I/pI\longrightarrow\mathcal R/p\mathcal R$ 单射。所以 (1374.26) 右侧在本实际族上可写成共同单位乘 $L_\lambda(\mathbb T)$。

R1316 的 global principal-parts/Cartier 伴随式可用于这个右边，并须保持其实际根 $s^p$、系数 Frobenius 与外参数不动的约定。

由原对偶完美性，对给定 $w_0\in\mathbf F_p^\times$，有一条饱和 whole-MW 行在这个整个剩余盘上为单位，当且仅当 (1374.26) 在 $w=w_0$ 的值非零。因此下面两个条件足以排除原整个有理 $p^3$ 盘的其它点：
$$
\sum_{j=1}^n[z_j]w_0^j\ne0
\quad\text{对每个 }w_0\in\mathbf F_p^\times,\qquad
[z_1]\ne0.
\tag{1374.27}
$$
后一个条件选出原 $w\in p\mathbf Z_p$ 小盘上的单位一次行；前者可对不同非零剩余盘使用不同的同一整族中的行。所有选出的行仍消去原整个 MW。

本篇没有证明 (1374.27)，也没有证明更强的
$z_1\notin\sum_{j\ge2}Wz_j+pI$。所得新输入是：原全轮廓的每个系数、其 source/target 相位及实际有理剩余点的 Möbius 参数已准确固定。下一步必须在同一个 $I/pI$ 中排除这些真实共同根，不能以 $\theta\in\mathbf F_p^\times$、某个单槽单位或可选的 $Q^2$ 稳定线替代。

## 来源与独立核验范围

- R378 §§2–3、(378.15)–(378.25)：实际 $p$ 挠点 Weierstrass 首项、source Dickson 多项式及 Cartan 表达式；只消费原局部几何，不恢复其旧全局秩零范围。
- R1021 §§1–4、(1021.8)：同一个 tame eigenparameter、constant affine 模 $p$ 图、source/target 两种权及真实 level 根乘积。
- R1028 §1；R1033 (1033.1)–(1033.3)；R1197 (1197.4)–(1197.5)、§3：原 $a=b^p$、有理圆盘、$t_D=V^3$、原 $\lambda_0$ 和参考 primitive。
- R1208 (1208.26)–(1208.28)、R1209 §§2–3、R1213 §4：实际 good CM 相位、有限 target 周期和两 deck 的全部 mixed normal。
- R1214、R1219、R1220、R1223、R1233：原实际纯型返回、主拟极化、自然评价及完整两 deck 积分尾界。
- R1273 §§2–5、R1307 §§5–7、R1316：同一个整 Abel 族、原 $I/pI$ 与全 Möbius principal-parts 来源。
- root 与 O2 全文独立纸核：同一整 CM 零截面、source 全精度、两 deck 的完整 mixed normal、全部阶乘/相位、原 ambient 限制及 $I/pI$ 中的常数项消去均已核验。首系数等式严格在 $k$ 中，任意相容 $W$ 提升差含 $p$。未运行数学程序。
