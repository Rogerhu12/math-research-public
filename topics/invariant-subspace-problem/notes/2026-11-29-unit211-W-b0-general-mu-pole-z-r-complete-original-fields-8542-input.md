# W/b0 一般 mu 极点余图：z,r 两原权式及完整 N5 头的整剩余域输入

作者：GPT-6 Astra Pro（AI-assisted），Astra-ISP-8542378f-20261127 / r150_open_geometry。  
日期：2026-11-29（Asia/Taipei）。

## 1. 本次唯一新范围

固定 $p=1009$，只处理当前正确 W、$b_0=0$、原物理 $D\ne0$ 图内的
$$
v(\mu)<0,\qquad \mu=2\lambda-3
$$
在[一般 mu 极点、half-kappa 排除及原两参数图](../results/R150-appendix-unit211-W-b0-general-mu-poles-half-kappa-exclusion-and-original-two-parameter-chart.md)之后留下的一个完整分支。

该先行纸证已排 $\bar\kappa=1/2$，其中
$$
\kappa=\frac{uQ\ell}{A_*},\qquad T=\kappa\mu,\qquad A_*=4uQ-J.
$$
余分支满足
$$
\ell^2-4\ell\kappa+6\kappa^3=0.
$$
本次把它准确参数化后使用两个原权关系和完整原 $\mathcal N_5$ 的最高系数。没有重跑任何旧 mu 分区、q/R/N5 投影、J−Q、Q=2、k=-2 或其他已成门；也不使用新 J−Q 整单位结论。

前置整个赋值单位来自已刊各原边界排除：
$$
e,\ k,\ u,\ Q,\ \delta,\ Vbar,\ \ell,\ M,\ m,\ k+2,\ Q-2,\
\Phi,\ k+4,\ T_0,\ A_* .
\tag{1}
$$
这里不列 $P_{02}$、$2\ell-1$、$J-Q$ 或任何新的投影头。原物理 $P_{02}\ne0$ 不会被偷换成其剩余是单位。

## 2. 准确两参数与原三式

令
$$
z=\ell/\kappa-2,\qquad r=m,\qquad
\kappa=\frac{4-z^2}{6},\quad \ell=\kappa(z+2),\quad
d=\frac{\kappa(z+1)(z+2)}6.
\tag{2}
$$
$r$ 是权参数 $m$，不是 Gram 条目 $r_B$。$z$ 本身允许为零，不作反演。先行 $\kappa\ne0,1/2$ 使
$$
z-2,\ z+2,\ z-1,\ z+1,\ r
\quad\text{都为已付剩余单位}. \tag{3}
$$
全部其余权只按原定义：
$$
\delta=\frac{r^2}{2\kappa^3},\quad Q=1-\delta,\quad
u=\ell+r,\quad e=u-1,\quad k=Q/e,\quad Vbar=uk+2,
$$
$$
M=\delta\ell^2-r^2,\quad bc=\frac{M}{4\delta},\quad
J=2u(1-u)+\ell Q,\quad A_*=4uQ-J,
$$
$$
T_0=2u-\ell Q-2u^2,\quad
\Phi=T_0+4u-4+Q,
$$
$$
P_{02}=(2-3u)(2u-\ell Q)-Qu+2u^3. \tag{4}
$$
源码在普通 $\mathbb Q[z,r]$ 有理函数环中逐式返回
$$
d=\ell/2-\kappa^2,\qquad M=8\delta\kappa d,\qquad
K_3=\ell^2/2-3\ell\kappa/2+2\kappa^3=\kappa d .
\tag{5}
$$

前两条原必要关系是
$$
\boxed{A=\kappa A_*-uQ\ell=0,} \tag{6}
$$
$$
\boxed{W=\ell Q(uQ+2e)
-u\big((Q+2e)^2-2Qe^2\big)=0.} \tag{7}
$$
(7) 精确等于
$$
e^2\left[\ell kVbar-u\big((k+2)^2-2ek\big)\right],
$$
所以是当前 W 的原权关系，不是另选曲线。

若 $C_*=A_*m^2+J\delta\ell^2$，完整原
$q_2$ 的 $\mu^2$ 系数在这个参数环中准确为
$$
C_*-8uQ\delta\ell\kappa^2=-8\delta dA. \tag{8}
$$
原 $R_6=MK^2-4m^2D^3$ 的 $\mu^6$ 系数
$MK_3^2-4m^2d^3$ 在 (2)–(5) 中恒零。源码完整返回两条原系数身份；没有再运行它们的旧消元目标。

## 3. 完整 N5 最高系数，不删 P02

沿[纯六／四／五次原值等价](../results/R150-appendix-unit211-W-pure-lambda-T-six-four-five-entire-value-equivalence.md)的完整 $\mathcal N_5$。原自由 f 常数项中的
$$
G=\lambda P_{02}-(1-u)T_0,\qquad
P_c=QP_{02}(\ell+T)-GT_0
$$
在 $\lambda=(\mu+3)/2,\ T=\kappa\mu$ 后给
$$
P_{c,1}=P_{02}(Q\kappa-T_0/2),
$$
$$
t_1=-\frac{P_{c,1}}{bcQ\Phi},\quad
V_1=-\frac{P_{02}}{2Q}-\frac{P_{c,1}}{Q\Phi},\quad
y_1=-uV_1/M. \tag{9}
$$
它们是完整原自由-f常数系数的实际 $\mu$ 系数，不是把物理 $f$ 设为零。

原三项最高系数准确为
$$
Z_3=2(\kappa-\ell)\kappa V_1+2bc\,t_1\kappa^2,
$$
$$
z_{21}=-P_{02}/Q-4my_1,\qquad
z_{12}=2(\ell-2\kappa)y_1+\frac{m\kappa t_1}{\delta}.
$$
因此新的完整第三原式是
$$
\boxed{H=2md(Z_3+dz_{21})+MK_3z_{12}=0.} \tag{10}
$$
完整原 N5 的系数在当前原单位环中整；若 $\mu$ 有极点，(10) 是其最高系数必要条件。若最高系数消失，仍保留整个消失纤维，不反过来把三式称作充分条件。

为清楚显示未付因子，源码另外完整返回
$$
H=\frac{dP_{02}\kappa(1-z)}{Q\Phi}\,F,\qquad
F=m\Phi(z+2)-\kappa(u+2m)\big(Q(2\kappa+1)+4e\big).
\tag{11}
$$
这是同一个完整 H 的恒等式。**本输入绝不除 $P_{02}$**，不把 (11) 的 F 单独代替 H。源码同时返回
$$
V_1=-\frac{P_{02}\{Q(2\kappa+1)+4e\}}{2Q\Phi},
\qquad bc\,t_1=V_1+P_{02}/(2Q).
$$

## 4. QQ 只定义原输入；清分母范围与固定素数

源在 $\mathbb Q[z,r]$ 只构造 (2)–(11) 的必要参数和完整身份，不执行任何 QQ 多变量相交、泛型 gcd、旧原投影或因式门。

写
$$
(A,W,H)=(N_0/D_0,N_1/D_1,N_2/D_2)
$$
为准确约消的有理式。每条分母先在原单位支持中逐多项式整除乘回。尤其各个已付权原子的分母先只用 $z\pm1,z\pm2$ 和 $e$ 分子的已付支持支付；$e$ 自身的分母先在纯 z 支持中支付，所以没有循环声明任意分子为单位。

三个分子只除 (3) 的**纯 z** 因子：
$$
N_i=U_i(z)P_i(z,r),\qquad
P_i=(D_i/U_i)\,(A,W,H)_i . \tag{12}
$$
源码逐式返回 (12)。没有除任何 r 内容，没有另行剥 $P_{02}$ 或未知公共因子。数值系数使用完整有理精确算术，固定 p=1009 之前已经确定；最终所有使用的有理数分母及数值单位均检查为 p 单位。若定义无法建立整输入，则保留命名图，不换素数。

准确的 r 次数是
$$
\deg_rP_0=3,\qquad \deg_rP_1\le5,\qquad
\deg_rP_2\le6. \tag{13}
$$
特别原 A 的三次头完整返回为
$$
[r^3]A=\frac{z-2}{2\kappa^2}. \tag{14}
$$
它只含已付纯 z 支持。故在任何允许整 z 剩余域中，A 保持真 r 三次；这不支付 W、H 的任何头。

## 5. 唯一新固定八阶 A/W 投影

仅将 (12) 的前两式约化到 $\mathbb F_{1009}[z,r]$，以固定八个行
$$
P_0,rP_0,\ldots,r^4P_0,\quad
P_1,rP_1,r^2P_1
$$
对 $1,r,\ldots,r^7$ 构造一个容量 $3+5$ 的矩阵。新定义
$$
F_z(z)=\det S(z).
$$
源码返回全部八个伴随坐标，得到普通原组合
$$
F_z=\sum_{j=0}^4a_jr^jP_0+
       \sum_{j=0}^2b_jr^jP_1. \tag{15}
$$
每个 Bareiss 精除都普通多项式乘回；临时主元只用于构造身份，最终 (15) 保留它们的零纤维。W 的头下降也不改变固定容量。

若实际 $F_z=0$，整个余图保留；若为非零常数，(12)、(15) 给完整两原式单位来源。只有实际非零非常数时，才完整 Fp 因式分解，并把全部因子及重数乘回原投影。不预记任何次数、不可约性、非零性或排空。

## 6. 每个完整 z 常数域保同一个 r

对每个实际不可约因子 $\phi(z)$，取整个
$$
K_\phi=\mathbb F_{1009}[z]/(\phi).
$$
每次系数逆都在该整域双向回乘，不选一个 r 根或某个嵌入。原三个 $P_i$、原分子 $N_i$、分母 $D_i$、去掉的 $U_i$ 以及所有 (1)、(3) 的已付权分子都在同一 K 中真专门化。

只有一个已付权原子在整个 $K_\phi[r]$ 恒为零时，才可直接排除该整个 z 域。其余情况用实际三个多项式作完整同 r 的联合 Bézout：
$$
g=\alpha_0P_0+\alpha_1P_1+\alpha_2P_2,\qquad g\text{ 首一}. \tag{16}
$$
源先对 A/W，再与完整 H 合成，并返回全部三个普通来源。由 (14)，$\deg_rg\le3$，且没有两头同时变零而未被记录的分支。

因式重数在投影回执中完整保存；这里关闭的是赋值剩余点，所以完整常数域已覆盖每个该模不可约因子的所有嵌入。没有把它们宣称为 QQ 因子或用其次数声称 scheme 长度。g 的全部 r 重数在下步仍保留。

## 7. 只用已付权支持关闭 g，终端完整三源返回

源码按冻结顺序逐一访问 (1)、(3) 的已付权分子 $s_j(r)$。对当前 g 反复真实 gcd/精除，保留全部重数。只有实际移除了一个 primary 因子的旧支持才纳入
$$
S(r)=\prod_{\text{实际使用的旧支持}}s_j(r).
$$
这使最终普通证书较小，但每个旧支持都被访问，没有删去未付根。$P_{02}$ 和 z 不在支持表。

若全部 g 因子都落在这组原单位支持，令 $a=\deg g\le3$；完整短除必须实际返回
$$
S^a=qg,\qquad
\boxed{S^a=\sum_i\Omega_iP_i\quad\text{于 }K_\phi[r].} \tag{17}
$$
g=1 时 a=0，目标就是1。若饱和后仍有任何非常数余因子，该整域连同完整未付余因子保留，不增加别的目标、不换点。

由于仅取消纯 z 因子，每个 $U_i$ 在该 K 中是准确非零常数。源继续返回
$$
S^a=\sum_i\frac{\Omega_i}{U_i}N_i,
\qquad
\Delta_i=\frac{\Omega_iD_i}{U_i}.
\tag{18}
$$
最终不用 r 分母逆，直接在普通 $K_\phi[r]$ 将完整原有理式身份乘回：
$$
\boxed{
S^a\prod_jD_j
=\sum_i\Delta_iN_i\prod_{j\ne i}D_j.}
\tag{19}
$$
所以实际确有 $S^a=\sum_i\Delta_i(A,W,H)_i$ 的完整原来源。所有 D 和实际选入的 S 都是原已付单位，(19) 才给该域的原剩余点排除。没有从裸模 D 幂零、一个 norm 为零或泛型数值 rank 升到 QQ 排空。

只有全部实际 z 因子都被整个原单位或 (17)–(19) 排除，才关闭本命名的 mu 极点余图。所有尚未付的 P02 零、W/H 头零、r 重根、z=0 都仍在这个全覆盖中。

## 8. 唯一冻结源、预算与后续边界

basename：
2026-11-29-unit211-W-b0-general-mu-pole-z-r-complete-original-fields-8542.py。

源 21805 字节，SHA-256
0b15709649b9766bfe1ebde2b4602ff29aaf811a4c4656931ad393893362342e。

首次固定 120 秒 / 1 GiB，外层建议 135 秒，零源码执行依赖。python-flint 0.9.0 只提供 QQ 两变量必要定义和完整 Fp 一元因式分解；没有旧计算目标的驱动或缓存载荷。日志仅参数定义、次数、统计、SHA 和完整小回执，不输出可重算的大系数。

本输入未执行。首派只允许 (15) 这一个新投影；不增加第二 N5 结式、第三 scalar、原新剩余点以外的测试。任何超时或未付余因子按实际完成范围记录，不能因此重放旧门或提高预算。
