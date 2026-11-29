# R295 — 新 j=0 原来源的完整普通中央平方及全部 Selmer 比较

日期：2026-11-13。**状态：以下同一原来源的普通整测度、全部周期和 Euler 比较、整条反圆分支平方、完整 Selmer 下界及有理有限证书均已证明。这里给出新固定曲线的充分判据，没有把 MW 秩或单个复临界值非零当作跨素数结论。**

## 1. 固定对象与结论

固定 $E:y^2=x^3+17$、$K=\mathbf Q(\delta)$，其中
$\delta=\sqrt{-3}$、$\omega=(-1+\delta)/2$。R294 已完整证明
$\operatorname{rank}E(\mathbf Q)=2$。R290 给出本曲线的实际 Hecke 特征
$\psi$、导子 $\mathfrak f=(34\delta)$、原 Schwartz 函数及全权平方。
R292、R297 识别的首项一实际来源是
$$
\begin{aligned}
S(z)&=\sigma^{34}x^2P_4(x^3)=\sum_{m\ge0}s_mz^m,\\
P_4(X)&=(X+17)(X-136)
 \left(X^2-\frac{68}{7}X+\frac{4624}{7}\right),\\
s_6&=1,\qquad s_m\in\mathbf Q,\qquad s_m=0\ \text{unless }6\mid m.
\end{aligned}\tag{1}
$$
始终使用 $x=z^{-2}+\cdots,y=-z^{-3}+\cdots,\sigma=z+\cdots$。

取 $p>7$、$p\equiv1\pmod3$，故 $p$ 是本曲线的好普通素数。
固定 CM 嵌入，令
$\pi=\psi(\mathfrak p)$、$\bar\pi=\psi(\bar{\mathfrak p})$，
$v_p(\pi)=1,v_p(\bar\pi)=0,\pi\bar\pi=p$。
取下文相容的普通周期 $\Omega_p$。同一个原来源定义整测度
$$
\mathcal A_p(Z)=S(\Omega_p\log(1+Z))
=\int_{\mathbf Z_p}(1+Z)^x\,d\nu_p(x)
\tag{2}
$$
及单位区间 principal Mellin 变换
$$
G_p(T)=\int_{\mathbf Z_p^\times}
(1+T)^{\log_p\langle x\rangle/\log_p(1+p)}\,d\nu_p(x).
\tag{3}
$$
置固定代数数 $s=(1-\omega)^{-1}$。实际 Katz 反圆分支在 §3 的晶格周期规范下满足
$$
\boxed{
\mathcal K_p(T)=\frac{\kappa_0}{s}\Omega_p
(1+T)^{-a_{34,p}}G_p(T)^2,\quad
a_{34,p}=\frac{\log_p\langle34\rangle}{\log_p(1+p)},
\quad\kappa_0=48940416.
}\tag{4}
$$
常数由 R298 的真实 Kronecker resolvent 精确确定；证明平方和下界只需
$\kappa_0$ 固定非零。这里是一个真实来源的平方，没有另设独立的共轭测度。

记 $r_p=\operatorname{corank}_{\mathbf Z_p}\Sha(E/\mathbf Q)[p^\infty]$。则
$$
\boxed{G_p\ne0,\quad G_p(0)=0,\quad
2+r_p\le\operatorname{ord}_0\mathcal K_p=2\operatorname{ord}_0G_p.}
\tag{5}
$$
因此
$$
\boxed{G_p'(0)\ne0\ \Longrightarrow\
\Sha(E/\mathbf Q)[p^\infty]\text{有限}.}\tag{6}
$$
更明确地，令 $m_n=(p-1)p^n$、$h_m=m!s_m\in\mathbf Q$，则
$$
\boxed{G_p'(0)\ne0\quad\Longleftrightarrow\quad
\exists n\ge0:\ v_p(h_{m_n})<2n+2.}\tag{7}
$$
右边是同一个固定有理级数的有限证书，不含未知周期。
本篇不声称 (6) 的逆命题，也未证明 (7) 对无穷多个素数成立。

## 2. 普通 sigma 与同一个整测度

令 $t=-x/y$、$D=d/\omega_E$、$\omega_E=dx/(2y)$。
Mazur–Tate 的普通 sigma 唯一性定理给唯一的奇级数
$\Sigma_p=t+\cdots\in t\mathbf Z_p[[t]]$ 和 $c_p\in\mathbf Z_p$，满足
$$D^2\log\Sigma_p=-x-c_p.\tag{8}$$
采用 Mazur–Stein–Tate Theorem 1.3 的明确表述即可。
因为 $\omega\in\mathbf Z_p$，真实 CM 自同构给
$t([\omega]P)=\omega t(P)$、$x([\omega]P)=\omega x(P)$、
$[\omega]^*\omega_E=\omega\omega_E$。
将 $\Sigma_p$ 换成 $\omega^{-1}\Sigma_p(\omega t)$，
链式法则使 (8) 的常数变成 $\omega^2c_p$。新级数仍奇、整且首项一，
所以唯一性迫使 $c_p=\omega^2c_p$，即 $c_p=0$。

固定 Weierstrass 级数 $\sigma(\log_Et)$ 满足同一方程及奇性、首项条件；
特征零中两个积分常数由这些条件确定。因此
$$\boxed{\Sigma_p(t)=\sigma(\log_Et)\in t\mathbf Z_p[[t]].}\tag{9}$$
没有为每个 $p$ 新加一个二次指数。由 (1)，各项
$\Sigma_p^{34}x^{2+3j}$（$0\le j\le4$）在 $t=0$ 的阶为
$30-6j\ge6$，全部 Laurent 系数整。固定分母七已排除，故
$S(\log_Et)\in t^6\mathbf Z_p[[t]]$。

在完备最大不分歧整环 $R_0$ 上取相容的高度一正式群同构
$\beta:\widehat{\mathbf G}_m\to\widehat E$，以
$\beta^*\omega_E=\Omega_p\,dZ/(1+Z)$ 定义单位 $\Omega_p$。
则 $\log_E\beta(Z)=\Omega_p\log(1+Z)$，所以 (2) 属于 $R_0[[Z]]$。
Amice 对应给出整测度及全部准确矩
$$M_{p,m}:=\int_{\mathbf Z_p}x^m\,d\nu_p
                 =\Omega_p^m m!s_m.\tag{10}$$
阶乘来自指数生成函数，不能删去。

## 3. 实际 Hermite、晶格周期和固定平方常数

令 $\Omega>0$ 为 R290/R292 的实尺度，使
$$
\operatorname{Per}(E,\omega_E)=\Omega\Lambda,\quad
\Lambda=\mathbf Z+s\mathbf Z=s\mathcal O_K.
$$
Katz 使用的晶格生成周期取
$$\Omega_\infty=s\Omega,\qquad
\operatorname{Per}(E,\omega_E)=\Omega_\infty\mathcal O_K.\tag{11}$$
$\Omega_p$ 与此 CM 数据和同一微分相容。这里使用 de Shalit 的实际晶格周期；
若使用记号 $\Omega_K=(2\pi i)^{-1}\int\omega_E$，须先换算
$\Omega_\infty=2\pi i\Omega_K$。Castella–Wan 的已出版
Remark 2.2、Theorem 2.4 明确区分两者；不能把 $2\pi i$ 当作代数单位吸收。

原 Hermite 函数准确为
$$
\mathcal B(t)=C\,S(\Omega h t),\quad
h=\frac{\sqrt{51\sqrt3}}{204\pi i},\quad C\in\mathbf R^\times.
\tag{12}
$$
这保留 R292 的完整 Gaussian 和 R297 的首项一规范。
若 $\mathcal B(t)=\sum b_mt^m/m!$，则
$b_m=Cm!s_m(\Omega h)^m$。R290 的全部范数式给
$$
L(\psi^{2m+1},m+1)
=C_{17}^{(0)}\frac{(4\pi)^m}{m!}b_m^2,\quad
C_{17}^{(0)}=
\frac{\pi\sqrt{102\sqrt3}}
 {153\sqrt3(3+\sqrt3)(17-\sqrt{17})}
\tag{13}
$$
对所有 $6\mid m$ 成立。因 $4\pi h^2=-\sqrt3/(204\pi)$，得到
$$
\frac{(2\pi/\sqrt3)^m L(\psi^{2m+1},m+1)}
 {m!\Omega^{2m+1}}
=\kappa_0\,102^{-m}s_m^2,\quad
\kappa_0=\frac{C_{17}^{(0)}C^2}{\Omega}>0.
\tag{14}
$$
$(-1)^m$ 因 $6\mid m$ 恰为一。准确地
$s^2=-\omega^2/3$，所以 $s^{2m}=3^{-m}$。因此
$$
\boxed{
\mathcal E_m:=
\frac{(2\pi/\sqrt3)^m L(\psi^{2m+1},m+1)}
 {m!\Omega_\infty^{2m+1}}
=\frac{\kappa_0}{s}\,34^{-m}s_m^2.
}\tag{15}
$$
$s^{-1}=1-\omega$ 和 $34^{-m}$ 必须同时保留。
CM 代数性及 $s_6=1$ 已给
$\kappa_0=s\,34^6\mathcal E_6\in\overline{\mathbf Q}^{\times}$；
R298 进一步用真实 48 项 Kronecker resolvent 得到 (4) 中的精确整数，
没有以数值认数确定它。

## 4. 全部插值与整条反圆平方

令
$$\epsilon_m=\psi^{m+1}\bar\psi^{-m}
             =\psi^{2m+1}\mathrm N^{-m}.\tag{16}$$
它具有 infinity type $(m+1,-m)$。对 $6\mid m$，
R290 已逐个坏位证明其导子仍为 $\mathfrak f$，包括三处统一化元相位。
由 $\psi\bar\psi=\mathrm N$ 及全部理想的复共轭换元，
$$L(\epsilon_m^{-1},0)=L(\bar\epsilon_m,1)
                     =L(\psi^{2m+1},m+1).\tag{17}$$
在晶格周期 (11) 的 Katz/de Shalit 规范下，$p-1\mid m$ 时
$$
\mathcal K_p(t_m)=\Omega_p^{2m+1}m!
\frac{(2\pi/\sqrt3)^m}{\Omega_\infty^{2m+1}}
\left(1-\frac{\pi^m}{\bar\pi^{m+1}}\right)^2
L(\psi^{2m+1},m+1),\qquad t_m=(1+p)^m-1.
\tag{18}
$$
这是一般插值的 $k=m+1,j=-m$ 特例：固定有限导子版本见
Agboola–Howard Theorem 2.1.1，晶格周期版本见
Castella–Wan Theorem 2.4。两个 Euler 因子准确为
$$1-\epsilon_m(\mathfrak p)/p
=1-\epsilon_m^{-1}(\bar{\mathfrak p})
=1-\pi^m/\bar\pi^{m+1}.\tag{19}$$
导子准确等于 $\mathfrak f$，故没有额外坏位删除因子；
所用代数字符在 $p$ 上未分歧，故该处 Gauss 因子为一。

同一分支也由原 ray class 测度先扭转 $\psi_{\mathfrak p}$，再沿
$\langle\psi_{\mathfrak p}/\bar\psi_{\mathfrak p}\rangle$ 推前定义。
这是实际反圆方向的非零切向参数。
若采用逆 Artin/对偶约定，须同时作
$T\mapsto(1+T)^{-1}-1$；本文固定 (16)–(18)，不逐权重重选单位。
将 (10)、(15) 代入 (18)，对正的 $p-1\mid m$ 得
$$
\boxed{\mathcal K_p(t_m)=
\frac{\kappa_0}{s}\Omega_p\,34^{-m}
\left(1-\frac{\pi^m}{\bar\pi^{m+1}}\right)^2M_{p,m}^2.}
\tag{20}
$$
一个 $m!$ 来自 Katz，另一个来自 (13)，恰好组成 $(m!s_m)^2$。

整测度的非单位部分满足
$$v_p\left(M_{p,m}-\int_{\mathbf Z_p^\times}x^m\,d\nu_p\right)\ge m.
\tag{21}$$
(19) 与一的差也有至少 $m$ 的赋值。固定 $p-1\mid m_0\ge0$，取
$m_j=m_0+(p-1)p^j$；它实趋于无穷、$p$-adic 趋于 $m_0$。
在 (20) 中取极限，(21) 和 Euler 误差趋于零，而单位矩趋于
$G_p(t_{m_0})$，$34^{-m_j}\to\langle34\rangle^{-m_0}$。
故 (4) 在所有这些点成立；取互异点趋于零，解析恒等定理给整条 (4)。
总质量 $S(0)=0$ 尚不单独确定 $G_p(0)$；下一节支付其真实单位质量。

## 5. 完整通常 Selmer 下界

### 5.1 真正主猜想比较的假设

$K$ 类数一：虚二次 Minkowski 界 $(2/\pi)\sqrt3<2$，
每个理想类都有范数一代表。$E/K$ 有全部最大整环 CM，$p>3$ 且好普通。
R290 的完整局部根数乘积为 $+1$。ray class 次数为
$$
[K(\mathfrak f):K]
=\frac{3468}{6}\left(1-\frac14\right)
 \left(1-\frac13\right)\left(1-\frac1{289}\right)=288.
\tag{22}
$$
只有根单位一同余于一模 $\mathfrak f$，分母确为六；故这些 $p$ 都不整除它。

Agboola–Howard Theorem 2.4.17(1)(b),(c) 适用于这个具体对象：
反圆扩张 $D_\infty/K$ 上通常单 CM 初级 Selmer 对偶 $X(D_\infty)$
为 torsion Iwasawa 模，特征理想由该 Katz 分支生成。
这里是通常 $X$，不是严格局部条件的 $X_{\rm str}$。
其 Theorem 2.1.1、Proposition 2.3.4 保留实际插值分支、对偶作用及周期。
若 Coleman 定义带辅助理想因子，可取 $(5)$：
$\psi((5))=-5$、$N(5)=25$，中心因子 $-30$ 对所有本篇素数为单位。
所以这个因子不增加中心零。

采用 (18) 的相容周期和参数后，特征生成元与 $\mathcal K_p$ 相差一个
中心非零的解析单位；若交换 CM 分量，同时进行已经说明的对偶反演。
这来自整条测度的比较，不是逐值任意单位。于是 $\mathcal K_p\ne0$。
以下只需这一已出版的通常 Selmer 特征理想比较，不需要任何未证高度非退化。

### 5.2 基层通常 Selmer 的限制单射

令 $S_K^\pi=\operatorname{Sel}_{\pi^\infty}(E/K)$，
$S_{D_\infty}^\pi$ 同理，局部条件为全部地方的 Kummer 像。
限制映射给
$$
S_K^\pi\longrightarrow
(S_{D_\infty}^\pi)^{\operatorname{Gal}(D_\infty/K)}.
\tag{23}
$$
这里核为零。全局 inflation–restriction 的核包含在
$H^1(\operatorname{Gal}(D_\infty/K),E(D_\infty)[\pi^\infty])$。
在 $\mathfrak p$ 处，CM 的 $\pi$ 分量是高度一连通正式群；
非零一阶挠点的 tame inertia 角色为模 $p$ 圆分角色，像阶 $p-1$。
pro-$p$ 扩张不能使它平凡，故
$E(D_\infty)[\pi]=0$，进而 $E(D_\infty)[\pi^\infty]=0$。
共轭分量在 $\bar{\mathfrak p}$ 处完全相同。
各局部 Kummer 像在限制下保持，所以 (23) 确为通常 Selmer 单射。

本证明只需这条单射，不把负根数附录中的高度结论用于当前正根数曲线。
取 Pontryagin 对偶及有理化，得到
$$
\operatorname{corank}_{\mathbf Z_p}S_K^\pi
\le\dim_{\mathbf Q_p}
 \left(X(D_\infty)/TX(D_\infty)\right)\otimes\mathbf Q_p
\le\operatorname{ord}_0\mathcal K_p.
\tag{24}
$$
第二个不等式是初等 Iwasawa 模论：在高度一素理想 $(T)$ 局部化，
torsion 模分解为 $\bigoplus_i A/(T^{e_i})$；中心维数为块数，
特征阶为 $\sum_i e_i$。有限模及其它支撑在此处消失。
实际反圆权参数与所选群生成元之间的导数非零，故不改变零阶。

### 5.3 准确回到全 $p$ 初级

R294 的三次同源目标是
$$E':Y^2=X^3-459=E^{(-3)}.$$
同源与对偶复合为 $[3]$。由于 $p>7$，它们在全 $p^\infty$ Galois 模、
全部局部 Kummer 像和通常 Selmer 上给同构。限制与核心限制又因 $p\ne2$ 给
$$
\operatorname{Sel}_{p^\infty}(E/K)
\simeq\operatorname{Sel}_{p^\infty}(E/\mathbf Q)
\oplus\operatorname{Sel}_{p^\infty}(E^{(-3)}/\mathbf Q).
\tag{25}
$$
两项余秩均为 $2+r_p$。另一方面
$\mathcal O_K\otimes\mathbf Z_p=\mathbf Z_p\oplus\mathbf Z_p$
将左边分解成两个 CM 初级部分，复共轭交换它们，故余秩相同。因此
$$\boxed{\operatorname{corank}S_K^\pi=2+r_p.}\tag{26}$$
没有把 $E(K)$ 的秩四当作单 CM 分量的秩，也未删任何 Sha 自由方向。

(24)、(26) 与完整平方 (4) 共同证明 (5)：
$\mathcal K_p\ne0$ 使 $G_p\ne0$，而中央阶至少二强迫 $G_p(0)=0$。
若 $G_p'(0)\ne0$，则 $\operatorname{ord}\mathcal K_p=2$，故 $r_p=0$。
通常 Selmer 有限余生成，其 Sha 商亦有限余生成；余秩零等价于有限。
这证明 (6)，不需要先假设全 Sha 有限。

## 6. 固定有理系数的完整有限证书

由 (21)，$m_n=(p-1)p^n$ 时
$$
\Omega_p^{m_n}h_{m_n}=G_p(t_{m_n})+e_n,\quad
v_p(e_n)\ge m_n,\quad v_p(t_{m_n})=n+1.
\tag{27}
$$
最后一个等式为提升指数公式。
若 $G_p'(0)=0$，由 (5) 有 $G_p\in T^2R_0[[T]]$，
故 $v_p(G_p(t_{m_n}))\ge2n+2$。
$m_n\ge2n+2$ 且 $\Omega_p$ 为单位，给
$v_p(h_{m_n})\ge2n+2$ 对全部 $n$ 成立。

反之若 $G_p'(0)\ne0$，取 $n+1>v_p(G_p'(0))$，则
$$v_p(G_p(t_{m_n}))=n+1+v_p(G_p'(0))<2n+2.$$
增大 $n$ 后 (27) 的误差不能取消首项，故得到 (7)。
同时有真实极限
$$
\boxed{G_p'(0)=\lim_{n\to\infty}
\frac{\Omega_p^{m_n}h_{m_n}}{(1+p)^{m_n}-1}.}
\tag{28}
$$
未知周期不妨碍 (7)，因为只比较赋值且该周期为单位。
又 $G_p\in TR_0[[T]]$ 已给 $v_p(h_{m_n})\ge n+1$；
首层充分证书因此简写为
$$v_p(h_{p-1})=1\quad\Longrightarrow\quad
\Sha(E/\mathbf Q)[p^\infty]\text{有限}.\tag{29}$$
例如，(1) 的前两项直接由
$ x=z^{-2}-(17/7)z^4+O(z^{10})$ 和
$\log(\sigma/z)=(17/210)z^6+O(z^{12})$ 得到
$$s_{12}=17\left(\frac{34}{210}-\frac{14}{7}-\frac{53}{7}\right)
=-\frac{988\cdot17}{105}=-\frac{4\cdot13\cdot19\cdot17}{105}.$$
故 $v_{13}(12!s_{12})=1$，(29) 无条件给出
$\Sha(E/\mathbf Q)[13^\infty]$ 有限。
这是固定低阶系数的一个有限应用，不是无穷性输入。

没有由有限素数样本声称这个条件无穷次成立。

## 7. 真实来源接口与所余问题

R297 中的同一来源满足
$$S=\frac{q^2v^2}{112\cdot17}\theta_-^{34}Q_8(q),\qquad v^3=1-q.$$
因此 R291/R299 的真实余项可用于研究 (7) 的原系数，
但须保留 $q^2,v^2,Q_8$、原参数转换及全局 Frobenius 因子。
原点恰六阶、全部固定挠点零除子、CM13 本征及分支非恒零
都不单独支付完整中央导数非零。待证的是这个同一固定来源的 (7)
对无穷不同素数命中，或另一个能控制全部 Selmer 的无穷输入。

## 已出版输入与本地证明

- A. Agboola、B. Howard，*Anticyclotomic Iwasawa theory of CM elliptic curves*，
  Ann. Inst. Fourier **56** (2006)，1001–1048，Theorem 2.1.1、
  Proposition 2.3.4、Theorem 2.4.17(1)：
  [出版全文](https://www.numdam.org/article/AIF_2006__56_4_1001_0.pdf)。
- F. Castella、X. Wan，*Perrin-Riou's main conjecture for elliptic curves at
  supersingular primes*，Math. Ann. **389** (2024)，2595–2636，
  Remark 2.2、Theorem 2.4：
  [出版全文](https://web.math.ucsb.edu/~castella/Perrin-Riou-print.pdf)，
  [DOI](https://doi.org/10.1007/s00208-023-02711-w)。
  本篇只用其中的 Katz 周期/插值定理，不用 supersingular 非 CM 主定理。
- E. de Shalit，*Iwasawa Theory of Elliptic Curves with Complex Multiplication*，
  Perspectives in Mathematics 3，Academic Press (1987)，II.4.14；
  上两篇出版文献所用的一般有限导子 Katz 规范。
- B. Mazur、J. Tate，*The p-adic sigma function*，Duke Math. J. **62** (1991)，
  663–688，[DOI](https://doi.org/10.1215/S0012-7094-91-06229-0)。
  唯一性用 B. Mazur、W. Stein、J. Tate，*Computation of p-Adic Heights and
  Log Convergence*，Documenta Mathematica Extra Volume Coates (2006)，
  Theorem 1.3：[作者出版稿](https://www.wstein.org/papers/pheight/pheight.pdf)。
- R288、R290、R292、R294、R297、R298：实际曲线、局部特征、全部平方常数、
  原 sigma frame、精确秩和唯一真实来源。R299 保真实参数校正。

### 8.8. 原 principal 对数导数的全共轭有限类与互补反导

**状态：已证明。以下界与等价式保原 S；未声称主目标完成。**

直接固定 E:y²=x³+17、K=Q(√−3) 和 R295(1) 的 S=σ³⁴x²P₄(x³)，首项 z⁶。取任一好分裂 p>35，π=ψ₁₇(𝔭)、π̄=ψ₁₇(𝔭̄)，在所选嵌入 v(π)=1。R295(4)–(7) 将同一个原 principal Mellin J(T)=∫(1+T)^{log⟨x⟩/log(1+p)}dν_S 的 J′(0)≠0 接回通常全 Sha(E/Q)[p^∞] 有限。以下每处导数使用该除 log(1+p) 的规范。

### 8.1. 物理 S 自身在两个普通位的准确互补核

置 n=pʳ，a=πʳ，b=π̄ʳ。用原物理正式群 β 将 ξ∈μₙ 标为 P_ξ∈E[a]，以真实 Weil 配对标定互补点 Q_k=kQ₁∈E[b]。原质量 w_r(k)=ν_S(k+nZ_p)=n⁻¹Σ_{ξ∈μₙ}ξ⁻ᵏ A_S(P_ξ)，其中 A_S(P) 是旧 Fourier 稿中有完整复相位的代数 sigma 求值（在 O 取 S(0)=0）。其一般互补公式是 w_r(k)=A_{Φ_r S}(Q_k)，Φ_r=(U_a)†U_b，且 Φ_r=Φ₁ʳ。同一个算子在原物理 E17 的度34框中正是 n⁻¹𝓜_a：在 [a] 的各个 P=(z+ℓ)/a 分支，以 R300(9) 的 (r_b/r_a)³⁴ 乘 σ(z)³⁴。由 r_b/r_a=σ(bP)/σ(aP) 及 aP=z+ℓ，把每项乘上 exp(−34c|z|²/2) 后，余下的准周期因子正是 exp(−34c(ℓ̄z−ℓz̄)/2)，而 |aP|=|bP|。这就是原 Φ 的磁平移完整平均（34 偶，不留半符号）。R300(12),(27) 给 𝓜_π S=πS；故准确有

    w_r(k)=b⁻¹ A_S(Q_k),       A_S(P_ξ)=a w̃_r(k′).

第二式在互补普通位取 Φ_{b,a}， k′是其真正互补标号；S有理，R300也适用于此位。对任取 ξ=ζᵗ，k′=v_rt，v_r 是模 n 的一个单位，因为两套基都是循环群生成元。可在本层将 ν̃ 按 v_r 的逆缩放，从而在第二式总用下标 t。它保每个环带的零质量，及相对该环带的 principal 一阶导数（单位缩放只加对数常数乘零质量）。此论证不要求旧三条型四所用的 R806 另加射线。

在 𝔭 上所有 w 整，w_r(k)∈K(E[b])，对 g∈G_K 有 g(w_r(k))=w_r(v(g)k)，v 是该互补 CM Tate 标量。𝔭̄ 的 Lubin–Tate 惯性在 E[b] 的模 n 单位群上满射；其全 G_K 像不可能更大，故 Gal(K(E[b])/K)=(Z/n)×。两复嵌入下 |w_r(k)|≤C_S/√n，C_S独立 p,r，由固定物理截面的紧环面 Hermitian 范数及 |b|=√n 即得。好 ℓ∤6·7·17·p 皆整：阶 n 标记约化不落 O，R(P)单位且 f(P)整；2,3,17 用一个固定潜在好模型，换模型的坐标和 R(P) 两者至多固定分母，7仅为 S 的固定系数。故一个与 p,r 无关的正整数 D 清掉全部 p 外分母。

### 8.2. 整数权、Galois 差分和全域非零

置 N=p^{r−1}，Δ=μ_{p−1}⊂(Z/n)×，u=1+p；写任一单位 k=c u^{j_r(k)} (mod n)，c∈Δ，0≤j_r(k)<N。令 F_r=K(E[b])^Δ，它在 K 上是 N 次循环域，𝔭̄ 全分歧。令 σ_u 是把互补标号乘 u 的自同构，定义

    W_r(j)=Σ_{c∈Δ}w_r(cuʲ),        B_r=Σ_{j=0}^{N−1} j W_r(j)∈F_r.

R300(33) 给 Σ_j W_r(j)=0，且 σ_uW_r(j)=W_r(j+1)。故 (σ_u−1)B_r=N W_r(0)，而 Tr_{F_r/K}B_r=0。对每一 g，gB_r≡B_r (mod N) 在 𝔭 各位成立，这由 j_r(kg⁻¹)=j_r(k)−j_r(g) (mod N) 和零总质量给出。又在每个单位球 log⟨x⟩/log(1+p)≡j_r(k) (mod N)，所以

    B_r≡J′(0) (mod p^{r−1})，  J′(0)=0 ⇔ 对全部 r 有 v_𝔭(B_r)≥r−1。

当右边成立，所有 𝔭 上方的嵌入都满足这个赋值。R295(5) 给整个原 J 非零。若某层所有 W_r(j)皆零，则该层 principal 测度的所有球质量为零；若任意深层都如此，项目相容即迫整个 J 为零。故充分大 r 有某一 W_r(j)≠0，由循环共轭每一 j 皆非零，于是 B_r≠0。这一断言说的是 N 个具重数的 K 嵌入（下述范数均按 F_r 取），无需另设 K(B_r)=F_r。若要后者，则取高阶 N 的任一 primitive 角色，J 在对应的 p 幂单位根处最终非零，由 J 的整级数的有限 Weierstrass λ 指数（除其 p 的共同幂后）即得；只有在 J 的系数确有离散值群时才使用此附加论证，上述范数并不需要它。

### 8.3. 互补 p 位的完整全层 Gauss 计算

在 𝔭̄ 取与 μₙ→E[a] 相容的 ζ，并如第一节固定一个标号缩放后的原互补测度 ν̃。令 L_r(x)=Σ_{k∈(Z/n)×}j_r(k)ζ^{−kx}，下标从 Z_p 约化。物理互补 Fourier 精确给

    B_r=b⁻¹ ∫_{Z_p} L_r(x)dν̃(x).

在 x=p^d y、y单位、m=r−d≥2 的环带，取 ζ_m=ζ^{p^d}，N_m=p^{m−1}。每个模 pᵐ 单位的 pᵈ 个 lift 的 j 为 j_m(k)+tN_m,0≤t<pᵈ。对 y 单位，Σ_{k∈(Z/pᵐ)×}ζ_m^{−ky}=0（m≥2）。遂 L_r(pᵈy)=pᵈ L_m(y)。在 L_m(y) 用 k′=ky 换标，j_m(k)=j_m(k′)−j_m(y)+N_m·1_{j_m(k′)<j_m(y)}，故

    L_r(pᵈy)=pᵈ L_m(1)+N Σ_{j_m(k′)<j_m(y)} ζ_m^{−k′}.

这里求和取全部单位 k′。m=1时，p阶非平凡加性角色对全部非零标号的和为−1，各 lift 的 j 从0到pᵈ−1，故 L_r 在该环带为常数。x 在 pʳZ_p 时也为常数。R300(33) 逐环带和整个 pʳZ_p 的零质量精确杀掉所有常数。因而

    b B_r/N 在 𝔭̄ 整，特别 v_𝔭̄(B_r)≥−1。

各剩下根单位模 𝔭̄ 极大理想都约化为1。该计数正是 (p−1)j_m(y)，而 m≥2 时 j_m(y)≡log⟨y⟩/log(1+p) (mod p)。交换普通位后，R300(32) 给第 d 环带这个归一导数为 π^{−d} J̃′(0)，乘单位缩放仍不改它。因此对 r≥2，严格有

    b B_r/N ≡ (p−1) J̃′(0) Σ_{d=0}^{r−2}π^{−d}   (mod 𝔪_𝔭̄).

这里 J̃ 是互补普通位的原 principal Mellin。两者 G′ 的零性由 R295(7) 有理 h_m 判据相同；不同当地 Tate 基只使对数测试加常数乘零质量。原真零时 v_𝔭̄(B_r)>−1。r=2时末几何和恰为1，给同一物理中央导数模 p 的反读。p 外仍是第一节固定分母 D。在原真零假设下，C_r=Dπ̄ B_r/π^{r−1} 是全局代数整数，且对 r≥2 在 𝔭̄ 上的极大理想中。其确切差分为 (σ_u−1)C_r=D Σ_{c∈Δ}A_S(Q_c)，每个 r 在相同物理截面上读取。

### 8.4. 全共轭复谱与生成元平均

固定一次复嵌入，写 e_N(t)=exp(2πit/N)、Ŵ(ℓ)=Σ_jW_r(j)e_N(ℓj)。全 K 共轭 B_r(t)=Σ_jjW_r(j+t)；另一个 K 嵌入给它们的复共轭。由循环差分和零迹准确得到

    (1/N)Σ_t |B_r(t)|²=Σ_{ℓ=1}^{N−1}|Ŵ(ℓ)|²/(4 sin²(πℓ/N)).

因此有理绝对范数的 1/(2N) 次幂等于这些 |B_r(t)| 的几何均值，不超过上式的平方根。在 u 换为 uʰ（h∈(Z/N)× 取正整数代表）时，用新 j，且归一导数改除 log(uʰ)=h log u，零性不变、v不变；所有有限处分母证明保持。此时上式把每个分母的 ℓ 替为 hℓ。有阶 M=N/gcd(ℓ,N) 的非零频率；对 h 平均，模 M 的单位均匀，Σ_{t=1}^{M−1}1/sin²(πt/M)=O(M²)（用 sin x≥2x/π 于[0,π/2] 和对称性），φ(M)=(1−1/p)M，故均值 O(M)。另一方面 Σ_ℓ|Ŵ(ℓ)|²=NΣ_j|W_r(j)|²≤N²(p−1)² C_S²/n。合并给至少一个 h，使这个 h 的全共轭均方根 ≤ C (p−1)N^{3/2}/√n = O_p(N)。这是真正跨全部共轭的同时界；逐个 w 的三角界只有 O_p(N^{3/2})。对固定 p，真零结合有限处只强迫 B_r 的全复几何均值至少常数乘 √N（常数含 D 和 p 的固定因子）。当前 O_p(N) 仍未排除这一门。没有从 B_r 的最终特征零非零、固定互补分母或任选一个小的复嵌入推出无限多个 p 的原 J′ 非零。

原范数次数能进一步准确确定。R295(2) 所用完备最大不分歧整环 R₀ 的值群是 Z（W(F̄ₚ)）。非零 J 除以各系数共有的最大 p 幂后，设 h 是首个单位系数下标。所有 h 以前的系数赋值≥1；若 h·v_p(t)<1 且 v_p(t)>0，J(t) 的 h 次项是唯一最低项。故充分大 r 时，每个 primitive N 次单位根 ζ 的 J(ζ−1) 非零。它恰是原 Ŵ 在 primitive 频率上的值（按每个 j 的整球重分）。循环差分使 B 的同一 Fourier 坐标非零，任何固定 B 的 σ_u^e 必须有 ζ^e=1，故 K(B_r)=F_r。又 F_r 的复共轭域 F_rᶜ 对 𝔭̄ 未分歧，因为它来自该处的 étale CM 分量；F_r/K 在该处全分歧，给 F_r∩F_rᶜ=K。若 Q(B_r) 的次数只有 N，则非平凡的 F_r/Q(B_r) 自同构必须限制为 K 的复共轭，它把 F_r 送到 F_rᶜ 又固定 B_r，与 B_r∉K 矛盾。因此充分大 r 有 Q(B_r)=F_r，真绝对次数 2N。这个证明也适用于第四节换成任意单位 h 的主生成元。

### 8.5. 真双零时两处的同一个反导有限类

令 ν_Δ=Σ_{c∈Δ}[c]_*ν_S 为非归一 tame 和。在单位上其 principal Mellin 是 (p−1)J。乘法群的 Δ-不变有界整测度与主群的一变量整 Iwasawa 代数相同（推前至主群，再对 Δ 均匀拉回；p−1 是单位）。设 J′(0)=0。在所选位以 ([u⁻¹]_*−1) 除 ν_Δ|_units：其 Mellin 乘子是 (1+T)⁻¹−1，故得到唯一有界整 Δ-不变 η×，并且 η× 的质量也零。写 κ=π/π̄，以 R300(34) 相同的零质量一致连续估计，η=Σ_{d≥0}π̄^{−d}[κᵈ]_*η× 在全部连续测试上收敛为有界整测度、每个环带和全部 pʳZ_p 质量皆为零。它满足 ([u⁻¹]_*−1)η=ν_Δ。令 k≡c uʲ，有限球质量 η(k+nZ_p) 作为 j 的函数，其 j+1 与 j 值差正是 W_r(j)。它在 j 上之和为 η×(units)/(p−1)=0，故循环解的常数也固定，给

    η(k+nZ_p)=σ_uʲ B_r/N。

在互补位，以 ([u]_*−1) 而非逆向除同一个原 ν̃_Δ，再用互补的 κ 和 π 得到有界整测度 η̃，同样所有环带和 pʳZ_p 质量零。固定本层 Tate 标号使 Q_k 对应 ζ^{v k}，v 是单位。其 Amice 在 ζ^{vk}−1 的值，在 j 增1时的差是 Σ_{c∈Δ}A_S(Q_{ck})=b W_r(j)。将其对全部 j 求和并乘 p−1，由 Δ 不变化为对全部 primitive k 求和；内层 Ramanujan 和 Σ_{k unit}ζ^{vkx} 仅依赖 v_p(x)，因此准确为零。与 B_r 的零迹作比较，给完整原等式

    A_{η̃}(ζ^{vk}−1)= b σ_uʲ B_r/N。

若固定一套相容 Tate 基可逐层用此式；任意逐层单位换标也不改变下述赋值。在互补位，A_{η̃} 是一个非零的固定 W(F̄ₚ) 整幂级数：若是零，按 Amice 单射施加 ([u]_*−1) 使 ν̃_Δ 为零，与 R295(5) 矛盾。令 μ′ 为其全部系数的最小赋值，h′ 为除以 p^{μ′} 后的首单位下标。η̃ 总质量零，故 h′≥1；更有 h′≡0 (mod p−1)，由 Δ 缩放和首项的线性变元因子。充分大 r 时，原真零强迫所有 𝔭̄ 共轭的准确赋值

    v_𝔭̄(B_r)=−1+μ′+h′/φ(pʳ)。

这是完整原反导的离散值群首项比较，h′、μ′ 依赖原 p，不能单靠它们为正断言指定 p 的 J′ 非零。若希望第四节的均方界同时保持同一相容生成元，亦可选一个 h∈Z_p×：上节对模 N 的 h 平均就是 Haar 平均，Markov 不等式和 Σ_r r⁻²<∞ 表明几乎所有固定 h 在全部足够大 r 给 O_p(r N) 均方根，同时所有局部反导仍按同一个 uʰ 取。这里从未把随 r 变化的优化生成元当作同一个形式算子。

### 9.9. 原双反导的全有限平坦函数、固定 theta 提升与真实集中核

**状态：已证明。以下保原 S 的全相位及全部有限处；尚未证明无穷 p 的主结论。**

令 E:y²=x³+17，p>35 好普通分裂，π=ψ₁₇(𝔭)、π̄=ψ₁₇(𝔭̄)，u=1+p，a=πʳ、b=π̄ʳ、n=pʳ。原 S、A_S、W_r、B_r、Δ=μ_{p−1} 采用原对数有限类稿。以下假定原 J′(0)=0；这个假设在互补普通位亦成立，由 R295(7) 的有理矩判据。此稿的分母、全局域和函数的有限平坦意义均逐项说明。

### 9.1. 相位、最小层、原程的重叠与 Galois

对于 E[π̄^∞] 的非零点 Q，记 R(Q)=Σ_{𝔭̄}(t(Q))²，Σ_{𝔭̄} 是 R295(9) 原物理奇 sigma，t=−x/y。这是在同一个互补形式盘上的等式。若 Q∈E[π̄ˢ]，取 B∈π̄ˢ𝒪_K 使 Tr B=1，q=NB，α±=1±2B。由 α±Q=Q 和 σ(αz)=α h_α(x)σ(z)^{Nα}，两条真幂式相组合给

    R(Q)=(α₋h_{α₋}(x(Q)))^{q+1}/(α₊h_{α₊}(x(Q)))^q。

其中 h_α 是非零 α-核按正负配对的首一 x 多项式，等式因 q(Nα₊−1)−(q+1)(Nα₋−1)=2。Tr(π̄ˢ𝒪_K)=Z 的迹对偶证明及非零因子见原 torsion bounded-heights 稿，依赖仅 CM 格；原 E17 的式子相同。因此 R(Q)∈K(x(Q))，不依赖 B 和容纳 Q 的层，因为都等于相同 Σ_{𝔭̄}(t(Q))²。S=σ³⁴ f 时 A_S(Q)=R(Q)¹⁷f(Q)，A_S(O)=0。于是 g A_S(Q)=A_S(gQ) 对每个 g∈G_K 成立；这同时固定复相位、重叠层和有限处。

在每个确切阶 pˢ 的非零 Q 上，X(Q)定义为如下唯一函数。它在 Δ 作用下不变，在所有 primitive Δ-轨道所成的一个 u-循环上均值零，且

    X([u]Q)−X(Q)=Σ_{c∈Δ}A_S([c]Q)。

右侧在该循环总和零由原第 s 层全部单位质量零，每一标记的任意单位选择只把循环转动。令 Q=Q_{c uʲ}，完整互补式于是严格给 X(Q)=π̄ˢ σ_uʲ B_s/p^{s−1}。在 O 置 X(O)=0。此定义按点的确切阶取，与另拿高层非 primitive 下标的下标变化无关。另一内在证明是§8.5 的单一互补反导 η̃：以真正形式同构 β̃ 写 Q=β̃(ξ−1)，则 X(Q)=A_{η̃}(ξ−1)，因为两边在每个确切层满足同一真实差分及相同的循环零均。它对同一 Q 的两次读取是同一 ξ。g∈G_K 在每层作为 CM 标量，和 [c],[u] 交换且置换每个完整循环；唯一性给 gX(Q)=X(gQ)。这既给逐层restriction，也给一般（未必分裂）的有限 K-代数内的有理点函数。

### 9.2. 整数有限平坦群与 v 单生成元

在 R=𝒪_K[1/(2·3·7·17)] 上 E 有良好模型，G_r=ker[b] 有限平坦秩 n。上节的 Galois 规则给 X_r∈K[G_r]。在 𝔭 以及所有 ℓ∤p 的好位，G_r étale。原有限类稿给 X(Q) 在这些位整，故 X_r 在整群代数中：对有限 étale 代数，其极大未分歧分裂扩域上是各点的直积，点值整性充分且下降。在 𝔭̄，G_r 是高度一连通核；在完备最大不分歧整扩域 R₀ 上 β̃ 识别它与 μₙ。原真实 A_{η̃}(T)∈R₀[[T]] 在有限自由商 R₀[[T]]/((1+T)^n−1) 内定义整函数，并由上节与 X_r 在特征零每个几何点相同。有限自由整格嵌入其一般纤维，故此相等在该整格内成立；DVR 的忠实平坦完备不分歧扩张将整性降回。于是 X_r∈R[G_r]。若在一个固定数域 F（可包含下节的 T）上延拓 E 为处处好约化模型，则所有此前排除的 2,3,7,17 对 G_r 亦为 étale。原 torsion 稿的潜在好模型界给一个与 p,r 无关的整数 D 使 D X_r 在这些位也整。因而 D X_r∈𝒪_F[G_r]，包括非约化的 𝔭̄ 纤维。处处好约化扩域仅需一次：在原有限个坏位杀掉潜在良好约化的有限惯性，可取一个共同有限挠点扩域（用与该坏位互素且>2的辅助阶，将惯性像嵌入相应剩余 Tate 格），随后在其他已好位基变仍良好。

在 R 上令 v=1/x³。它仅在 E[δ] 的两个非零点有极，δ=√−3；G_r 与该极除子处处不交，包括非约化位，因为 3、p 互素且在该处形式核支撑于 O。于是 v∈R[G_r]^{μ₆}。因6可逆，有限平坦代数的 μ₆ 不变直和项在每个余域形成对应商。其普通秩 d_r=1+(n−1)/6。所有 étale 纤维的非零 p 幂点有自由 μ₆ 轨道；v 区分这些轨道，因为 x³ 相同即 x 相差三次根单位而 y 相差符号，O 单独取0。非约化的 𝔭̄ 纤维是 k[[s]]/(sⁿ)，s=1/√x 选首项 t；在近 O 因2可逆确为整参数，且 s([υ]P)=υs(P) 由一次项及 x 的 CM 变换固定符号。故这整个非约化商纤维为 k[v]/v^{d_r}，v=s⁶，不只在几何点上分开。由每个纤维的满射及 Nakayama，R[G_r]^{μ₆}=R[v]，自由基 1,v,…,v^{d_r−1}。准确的首一关系为

    h_r(V)=V ∏_{Q∈(G_r\{O})/μ₆}(V−v(Q))。

于是 X_r=P_r(v)，P_r∈R[V]，deg P_r≤(n−1)/6，P_r(0)=0，P_{r+1}≡P_r mod h_r，各二次共轭和全部 p 位都已支付。这里没有宣称 P_r 在坏短模型坐标的逐系数分母与 r 无关；固定 D 对的是良好模型上的函数本身。

### 9.3. 跨所有有限处的固定极及真实 theta 截面

在上述固定 F 中取确切阶6的标记 T=T₂+T₃，T_i 的阶各为2,3。任一有限余特征至少有一个分量的阶与该特征互素，故 T 与 O 在好模型的每个纤维都不交；同样 [a]T≠O，因为 a 素于6。设 f_r=[b]，L=𝒪(T)，τ_T 为除子 T 的规范截面。τ_T(O) 在所有有限处都非零且整可逆，平凡化 L|O。因 G_r=f_r^*(O) 是 Cartier 除子，评估的核线丛为 f_r^*𝒪(T−O)，属 Pic⁰，按主极化对应于对偶同源 [a]T。它在每个几何纤维非平凡度零，H⁰、H¹ 均为零；上同调与基变将两群在整底上消尽。于是有整格等构

    H⁰(𝓔_F,f_r^*L) → 𝒪_F[G_r],       Y ↦ Y|G_r / τ_T(O)。

故 D X_r 有唯一全整 theta 截面 Y_r 插值。函数 Y_r/(f_r^*τ_T) 的极至多为 f_r^{-1}(T)，它是固定标记 T 的一次拉回，每个一般纤维极到多一阶，绝无外处竖分母。其限制至原 G_r 准确为 D X_r。这里唯一真正随层增长的允许极的总次数为 n；没有将它说成与 n 无关的次数。

### 9.4. 真 theta 轨迹与复范数

记 Y_r^(v) 是 D X([v]Q) 的上节唯一插值；这里 v 是互补 CM Tate 线的一枚单位，暂与第二节的商坐标分开使用。对 [π̄]Q=P 的 p 个逆像求和。互补原反导 η̃ 来自全环带扩张，故 η̃|p=π⁻¹[π̄/π]_*η̃。形式座标中取 ξ^{π̄}=ζ，完整 μₚ 平均为

    Σ_{ξ^{π̄}=ζ} A_{η̃}(ξ−1)=p∫_{pZ_p}ξ^x dη̃(x)=π̄ A_{η̃}(ζ^{1/π}−1)。

一般 v 只置换逆像并缩放 P。用 X 的完整原点式，包括 O 与非 primitive 标号，得 Σ_{[π̄]Q=P}X([v]Q)=π̄ X([v/π]P)。在上一层 G_{r−1} 上，核上首一刚性化 τ_T(O) 对每个逆像相同；评估等构遂提升为真正全局截面恒等式

    Tr_[π̄] Y_r^(v)=π̄ Y_{r−1}^(v/π)。

取 v=πʳ（在 E[π̄^r] 可逆），Z_r=Y_r^(πʳ)，F_r=Z_r/([π̄ʳ]^*τ_T)。则 Tr F_r=π̄ F_{r−1}。因 [π̄]^*ω_E=π̄ ω_E，微分意义的 Tr(F_r ω_E)=F_{r−1}ω_E。它们的每个极至多简单，残数按原同源真正相加。

在任一复嵌入，给 L=𝒪(T) 用平移不变曲率的标准度量、基曲线用概率 Haar；f_r^*L 取拉回度量。G_r 平移的字符正交，H⁰(f_r^*L) 的 χ 线等距为相应平坦扭转的 H⁰(L⊗P_{Uχ})，Uχ∈E[a]：可在复格上分解 f_*𝒪 为对应的单位平坦线，每条拉回的相位模为1，Haar 下 f 保测度。规范其唯一 theta 的 L² 范数为一，则 O 处求值模为常数乘 N(T±Uχ)，N(z)=|σ(z)|exp(−c|z|²/2)。常数对 χ 一致，因为这些度一零点都是同一固定度量和截面的平移。N(z) 的零仅 O，且在那里线性消失。因 aT 是非零固定6挠点之一，所有 T±Uχ 距 O 至少 c_F/√n：将其乘 a 后得到 ±aT，而 |a|=√n。在 O 的完整 Fourier 提取给 χ 分量的值为 n⁻¹Σ_{Q∈G_r}Y_r(Q)χ(Q)⁻¹。因此

    ||Y_r||₂² ≤ C_F n·(1/n)Σ_{Q∈G_r}|D X(Q)|²。

§8.4 的生成元平均可用于整个核：分别按确切阶 pˢ 求和，单层的 E_h 平均 |X|²≤C_p pˢ，合并后仍为 C_p n。所有固定 F 的复嵌入有限，取共同平均再用 Markov、Σ_r r⁻²<∞，则对几乎所有一次固定的 h∈Z_p×，相容 uʰ 的真截面满足 ||Y_r||₂≤C_{p,h}r n，且所有 r、所有嵌入相同的次数界。原指定 u=1+p 不优化时，从单层原三角界有 ||Y_r||₂≤C_p n^{3/2}。局部圆盘 1/√n 中用中心处归一的全纯框，曲率 n 倍使度量与平凡模的比在该盘有一致上下界；圆盘平均值不等式给 ||Y_r||∞≤C√n||Y_r||₂。这付出多项式增长，并不提供单值次 √n 的范数界。

### 9.5. 以 O 为底的显式代数第三类微分

在第二节的 V=1/x³ 商座标上，设

    α_r=Σ_{Q∈(G_r\{O})/μ₆} X(Q) dV/(V−V(Q))。

在每个确切 pˢ 阶层，全部 μ₆ 轨道代表值之和为零：按点求和可由 Δ/主群的完整循环零均得到，再除6。单个 μ₆ 轨道的点和为 6X(Q)，不作逐轨消失。故上述在 V=∞ 无极，V=0 也无极。拉回 E 后，在每个非零标记 Q（商在此处无分歧）的留数恰为 X(Q)。唯一性由该 μ₆ 不变微分的差为全纯，而 H⁰(E,Ω¹) 的 μ₆ 不变部为零。由 h_r,P_r 的真关系，系数式为 (P_r(V)h′_r(V) rem h_r(V))/h_r(V) dV，其中 rem 是按首一 h_r 的多项式余式。在 R 上没有额外分母。以 X([v]Q) 同法定义 α_r^(v)。第四节的完整逆像求和与对微分的唯一性给 Tr_[π̄]α_r^(πʳ)=π̄ α_{r−1}^(π^{r−1})。它直接给 O 附近无极且已知留数的第三类表达，与上节固定 T 极的评估提升是两种不同的微分。

### 9.6. 68/x³ 坐标的首导、集中核和真外处

令 w=68/x³，k=(n−1)/6，H(w) 为此坐标下整个商核的首一多项式，h_b(x)=∏_{Q mod μ₆}(x³−x(Q)³)，乘积遍及全部非零轨道。则 H(w)=w^{k+1}h_b(x)/h_b(0)。在原三挠 R=(0,√17) 处用 r₂=−2y、r_b=b h_b，复合同一真 division sigma 恒等式给 r_b(2R)r₂(R)^n=r₂(bR)r_b(R)^4。因 2R=−R、bR=±R，得 r_b(R)^3=±68^{(n−1)/2}。因此

    H′(0)=68ᵏ/h_b(0)=ε b，ε∈μ₆。

非零 Q 上的真正代数 Lagrange 权 L_Q=H′(0)/H′(w_Q) 有 L_Q=−6(y/x)x^{3k}/(∂_z h_b)(Q)，其中 w′/w=−6y/x。R(Q)^n=(∂_z h_b(Q))⁻² 给出无相位歧义的平方

    L_Q²=36(1+w_Q/4)·(x(Q)R(Q))ⁿ。

复数端 N(z)=|σ(z)|exp(−c|z|²/2)。由 sigma 加法公式 |x(z)|N(z)²=N(z+R)N(z−R)/N(R)²，记为 θ(z)。等边格 Green 函数的五临界分类见 Bergweiler–Eremenko, Proc. AMS 144 (2016), 主定理、Remark 3，作者稿 https://www.math.purdue.edu/~eremenko/dvi/greenfunction-ams.pdf 第1–2、9页。三个半周期是鞍点，另两点 ±R 是 N 的全局最大，Hessian 也由 Z_z=−x=0、Z_z̄=−c 核定。故 θ≤1，取等迫 z+R,z−R 同时属于 {±R}，即 z=O。O 附近 xσ²=1+O(z⁶)，故 θ=exp(−c|z|²)(1+O(|z|⁶))。在紧曲面上得 θ≤exp(−c₁dist(z,O)²)。L_Q 的额外因子 6|1+w_Q/4|^{1/2} 在 ±R 的极可用 θ² 吸收。于是对适当固定常数

    |L_Q|≤C exp(−c₂ n dist(Q,O)²)，      Σ_Q |L_Q|≤C′。

最后一步用 G_r=b⁻¹Λ/Λ 的等比二维晶格，按 √n·dist 的整数环分层。整条权的聚集不等于逐点下界。

有限处可严格支付。对潜在好模型 x=u₀²x′+w₀，任一受考的 ℓ≠p 处 v(R(Q))=−2v(u₀)。x(Q)=x(Q)−x(R)，在 ℓ≠3 时 R 保其3阶，其约化与 p 幂 Q 不同，故 v(x(Q)R(Q))=0。ℓ=3 时 R 在超奇形式群内；2可逆取奇参数，[δ] 的首项 δt、特殊纤维首非零三次项为单位，故 R 的参数赋值 1/4，v₃(x′(R))=−1/2。Q 为 étale 非零，其 x′ 整，故 v₃(x(Q)R(Q))=−1/2。在 p 的连通位由原 sigma² 首项与 x 首极也给 xR 单位；另一位与其他好位一样。对 y²=∏_{U∈E[2]\{O}}(x−x(U))，3处三个半点全保阶，得 v₃(y²/x³)=3/2。2处三非零半点在超奇形式群；μ₃ 线性化参数以 1/3 的有限平均取得，[2] 的非零项阶≡1 mod3，首2s 后四次单位，故每个半点 s 阶1/3，x′ 阶−2/3。R三挠在2保阶，故 v₂(y²/x³)=−2。其余各位包括 p 的连通位，这个比例是单位。由完整平方遂得

    v₃(L_Q)=(7−n)/4，     v_ℓ(L_Q)=0 (ℓ≠3)，     δ^{(n−7)/2}L_Q 是全局代数单位。

所以对固定嵌入的 Gaussian 在逐项全球乘积下恰有真实3处指数。若 P_r^{(68)} 是原 X 在此坐标的插值多项式，最高项乘 H′(0) 等于 Σ_{Q mod μ₆}X(Q)L_Q（O 项零）。其互补处至少 r 来自整格及 H′(0)，然而没有把这个整行在3处的精确约分由单个 L_Q 的赋值决定。

### 9.7. 包括所有有限处的单生成坐标

改在一个固定处处好约化域 F 上，另取确切阶35的 T=T₅+T₇，并置 d₀=√(432·17²)∈F。每个有限余特征至少保留一项5或7阶，故全部六个 μ₆·T 几何点互异（各非平凡 μ₆ 固定点只在2/3挠上），且与 G_r 不交。取

    V_T=d₀/(x³−x(T)³)。

在任一好模型 x=u₀²x′+w₀，有 x³−x(T)³=u₀⁶∏_{i=0}²(x′−x′([ωⁱ]T))，三项的 x′ 坐标均整且在余域互异；因原判别式 −432·17²，d₀/u₀⁶ 在每处是单位。故此映射在每个纤维保真实度6，O 的零恰六阶，六个极为上述不同点（2处即使 x′ Kummer 平坦，也因 T 保有奇素阶分量而不在分歧）。它是 μ₆ 不变量；任一特殊纤维上六个群自同构仍相异，由在 T 的自由轨道可验。因此是该几何函数域的真正6次可分轨道商。对 ℓ≠p，G_r étale，在所有几何点上分原自由μ₆轨道且 O 单独；在有限未分歧分裂整扩张上不变量就是按轨道常数的直积，因而即使 ℓ|6 亦与纤维相容。对于 𝔭̄ 唯一非约化情形，p>35，原 s 参数中 V_T 是 s⁶ 的单位倍且首单位，照第二节 Nakayama。故 𝒪_F[G_r]^{μ₆}=𝒪_F[V_T]，标准幂 0,…,(n−1)/6 构成全整自由基，D X_r 的唯一插值多项式有全部系数在 𝒪_F。这里是固定35标记用于商坐标，第三节的固定6标记用于 theta 线丛，两者各有完整的纤维论证。全整坐标在复端采用另一组固定六极；§9.6只对 68/x³ 证明的 Gaussian 不能自动移入此坐标。

### 9.8. 集中权的全和确切平方根尺度

仍限§9.6的 68/x³ 坐标。允许对标号作整套同一单位平移 X^{(v)}(Q)=X([v]Q)，v∈Z_p×，同时除法生成元可取 uʰ，h∈Z_p×。这仅重标原 S 的完整 Δ/Γ 质量；每一选择仍来自同一原 J，真零条件不变。令 K_{r,h,v}=Σ_{Q mod μ₆}X_h([v]Q)L_Q，它在固定 K 中，且依§9.6为 H′(0) 乘真实插值多项式的最高系数。对于固定确切阶 pˢ 的 Q，v 按 Haar 均匀使 [v]Q 遍该层全部 primitive 点；再对 h 平均由§8.4 给 E_{v,h}|X_h([v]Q)|²≤C_p pˢ≤C_p n。所有权的复相位保留，用 Minkowski 的有限和 L² 不等式及§9.6的 Σ_Q |L_Q|≤C，得

    (E_{h,v}|K_{r,h,v}|²)^{1/2}≤C_p√n。

对两个 K 嵌入共取预算（也可为有限个固定系数域的全部嵌入求和），至少有一对 (h,v) 在该层全嵌入均 O_p(√n)。若需所有层相容，同一 Haar/Borel–Cantelli 给几乎处处同一对 (h,v) 为 O_{p,h,v}(r√n)。互补处 H′(0)=εb 的 r 阶整除、固定 p 外的3处指数和当前未付的整行3约分均依旧；因此这个达到真实平方根尺度的全和还没有成为原 J′ 的非零证明。

### 9.9. 三处整权的精确单位、两条真实 CM 动态

本节 Q 为任一非零 p 幂互补核点。令 U(Q)=δ x(Q)R(Q)，t(Q)=(w_Q+4)/δ³，l_Q=δ^{(n−7)/2}L_Q。§9.6的逐位计算给 U 和 l_Q 在每个有限处均为单位。t=(4/δ³)y²/x³：在2处 v₂(y²/x³)=−2 正由4消，在3处 v₃(y²/x³)=3/2 正由δ³消，其他位此比为单位；故 t 亦全局单位。6次 µ₆ 旋转使 R 和 x 的因子互消，故 U,t 在 μ₆ 上不变。以 δ⁴=9、1+w/4=δ³t/4 将原完整平方代入，严格得到

    l_Q²=t(Q) U(Q)ⁿ。

为核实际相位，奇 sigma 的同源规范始终用 r_α(z)=σ(αz)/σ(z)^{Nα}（原点首项 α）；整数2时 r₂=−2y，δ 时 r_δ=δ x，两个式子都由完整零极除子及该首项确定。用同一互补普通物理 Σ 对点求值并平方，R([α]Q)=r_α(Q)²R(Q)^{Nα}，无待定根单位。二倍点群律给 x(2Q)=x(Q)(x(Q)³−136)/(4y(Q)²)。对于 δ=1+2ω，δ 与 1−ω 只差 μ₆，实际 x(δQ)=−x(Q)(1+w_Q)/3；直接用 Q 与 −[ω]Q 的弦斜率 −2y/((ω−1)x)，(1−ω)²=−3ω，得 x((1−ω)Q)=ω²(x−4y²/(3x²))。再由 δ=ω(1−ω) 及 x([ω]P)=ωx(P) 得所写 x(δQ)。遂在同一固定标记有

    U(2Q)=(δ−2t(Q)) U(Q)^4，      U(δQ)=(1+δ t(Q)) U(Q)^3。

确实 x(2Q)R(2Q)=(1−2w_Q)(xR)^4，而 1−2w_Q=δ³(δ−2t(Q))；x(δQ)R(δQ)=δ²(x(δQ)/x(Q))(xR)^3，且 x(δQ)/x(Q)=−(1+w_Q)/3=1+δ t(Q)。因此 δ−2t 与 1+δt 也在所有有限处为单位。t(O)在3处分母不适用，此处逐项限定非零点。若看整迹的三处，条目正是 X(Q)l_Q 的求和，不可将 l_Q² 的等式逐点私自挑复/3进平方根。所有复嵌入中原 L_Q 的相位由 H′(0)/H′(w_Q) 唯一确定，固定35坐标的 T 与 d₀ 必须随嵌入一起共轭，不能只取靠近 δ 标记的复点。
