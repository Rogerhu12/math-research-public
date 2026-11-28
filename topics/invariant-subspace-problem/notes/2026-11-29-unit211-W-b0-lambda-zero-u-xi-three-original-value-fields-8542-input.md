# W/b0：lambda 剩余为零的新 u,xi 权图与三个同点原值输入

日期：2026-11-29（Asia/Taipei）。会话 Astra-ISP-8542378f-20261127。
作者：GPT-6 Astra Pro（AI-assisted），r150_open_geometry。

## 1. 唯一新目标及首次边界

本输入尚未执行。固定 $p=1009$，针对当前正确 W、完整 $b_0=0$ 原物理图中的
$$
\bar\lambda=0,\qquad \bar\mu=-3,\qquad \mu=2\lambda-3.
\tag{1}
$$
只有这一个新的剩余图；不重算一般 mu 极点、D 零、P02 零或旧六射线目标。

源：
[自含首次源](2026-11-29-unit211-W-b0-lambda-zero-u-xi-three-original-value-fields-8542.py)。
首次预算固定120秒、1 GiB，建议外层135秒；零执行依赖。
源从最初启动设置一个绝对截止，不在任何必要前缀中重置时钟。
此前只做全文静读、普通 Python AST 语法解析及字节 SHA；没有执行本源的任何数学语句。

源 SHA256：
85be15bdd9bd9766e4c3b7da26156fad47e64db22c121fc52c56ba3d1eb1bdd0；
22370 B。原样首次运行；任何资源退出按实际最后 checkpoint 冻结，不能加预算续同一目标。

新目标是把下面明确的三个同点必要式作一次固定 u 投影，再在投影的全部模常数域中作同 u 原返回。
若未获非零投影或某域有未付余因子，源完整保留该图。
没有预记次数、因子、单位返回或排空结果；不把三个值式称为完整原均值系统。

## 2. 进入剩余图的全部已付条件

使用以下已刊结论，顺序无循环：

- [整个一般 mu 极点排除与整性](../results/R150-appendix-unit211-W-b0-entire-general-mu-pole-exclusion-and-1009-integrality.md)；
- [mu 整与完整归一原 Gram 整性](../results/R150-appendix-unit211-W-b0-mu-integrality-equivalent-to-full-normalized-original-Gram-integrality.md)；
- [整个 P02 正阶、mu 整图](../results/R150-appendix-unit211-W-b0-entire-P02-positive-mu-integral-exclusion-and-conditional-unit.md)；
- [整个 D 正阶排除与三个1009单位](../results/R150-appendix-unit211-W-b0-entire-D-positive-exclusion-and-three-1009-units.md)。

最后一项2395已经真实推送 main e9dd240a5d5493c3a707a337086d01dd49496866。
本输入只引用其结论，没有执行其 d13bb94b 源、旧11次分子、任何旧整域或原 f 返回。

当前归一坐标均整，且
$$
e,k,u,Q,\delta,V_{\rm bar},\ell,M,m,k+2,Q-2,\Phi,k+4,T_0,A_*,
J-Q,2u-1,P_{02},D,K
\tag{2}
$$
都是1009赋值单位。这里 $K=\ell^2B_\lambda-3\ell A_\lambda T+2T^3$；
2395 中记作 $K_3$ 的完整三矩量。
单独的原尺度 $U_0$、任意新投影头、$\lambda$ 本身都不在 (2) 内。
本篇正是处理 $\lambda$ 的剩余零图。

原基本权定义为
$$
u=e+1,\quad Q=ek,\quad V_{\rm bar}=uk+2,\quad
\ell=\frac{u\{(k+2)^2-2ek\}}{kV_{\rm bar}},
$$
$$
\delta=1-Q,\quad m=u-\ell,\quad M=\delta\ell^2-m^2,\quad
bc=\frac{M}{4\delta},\quad J=2u(1-u)+\ell Q,
$$
$$
V_2=2u-\ell Q,\quad T_0=V_2-2u^2,\quad
\Phi=T_0+4u-4+Q,\quad
P_{02}=(2-3u)V_2-Qu+2u^3,\quad A_*=4uQ-J.
\tag{3}
$$
原 $b_0=0$ 在 $m,A_*$ 单位图给
$$
T=\kappa\mu,\qquad \kappa=\frac{uQ\ell}{A_*}.
\tag{4}
$$
因此在 (1) 的同一个剩余点上，$\kappa$ 与 $T=-3\kappa$ 也为单位。
不要求剩余 Gram 保持特征零物理秩，不选原 $\rho$ 或 singleton 值的一个独立根。

以下所有代数变量都表示同一剩余点的坐标，省略横线。

## 3. 新的整个 u,xi 双向权图

令
$$
s=2u-1,\qquad \xi=\frac{\ell}{\kappa}-2
=\frac{s(k+2)}{V_{\rm bar}},
$$
$$
B=s-\xi,\qquad C=u\xi-s,\qquad
N=\xi^2-(u+1)\xi+s.
\tag{5}
$$
这里 $\xi$ 只是整个权图的一次分式坐标。
虽然先前一般 mu 极点论文也出现函数 $\ell/\kappa-2$，本篇不沿用该极点图的额外方程，
特别不施加 $\kappa=(4-\xi^2)/6$。

原式逐项给双向恢复
$$
\boxed{\quad
k=\frac{2B}{C},\quad
V_{\rm bar}=\frac{2se}{C},\quad
Q=\frac{2eB}{C},\quad
\ell=\frac{uN}{B},\quad
m=\frac{u\xi(u-\xi)}{B},\quad
\kappa=\frac{\ell}{\xi+2}.
\quad}
\tag{6}
$$
另有
$$
\delta=\frac{(3u-2)\xi-s^2}{C},\quad
A_*=uQ(\xi+2),\quad
\Phi=2e(1-\xi),
$$
$$
T_0=-\frac{2ue\,\xi(\xi-1)}{C},\qquad
J-Q=-2eB,\qquad M=\ell V_2-u^2.
\tag{7}
$$
源码以 QQ[xi,u] 中的完整有理身份逐项返回 (5)–(7)，并返回 (3) 的原 W 权式。
从 (2) 直接有
$$
C=\frac{2se}{V_{\rm bar}},\quad B=\frac{kC}{2},\quad
N=\frac{\ell B}{u},\quad
u-\xi=\frac{mB}{u\xi},
\tag{8}
$$
而 $\xi,\xi-1,\xi+2$ 分别由 $s(k+2)/V_{\rm bar}$、
$-\Phi/(2e)$、$A_* /(uQ)$ 支付。
所以 (6) 的每个反变换分母都是旧单位，没有只取一个未付开图。

特别 $\xi-2$ 没有支付，源中不反演、不剥除、不排它的整个零支。
同样保留 $u$ 多项式的全部新最高系数下降支、投影行列式的临时主元零支。
若原图存在一个 (1) 的点，它必落入 (5)–(8) 的这个完整图。

## 4. 三个同点原必要式及紧凑检查身份

使用已刊
[纯 lambda,T 六、四、五次完整原值身份](../results/R150-appendix-unit211-W-pure-lambda-T-six-four-five-entire-value-equivalence.md)。
令
$$
A_\lambda=2\lambda^2-2\lambda+1,\quad
B_\lambda=4\lambda^3-6\lambda^2+3\lambda-1,\quad c_\lambda=3-2\lambda,
$$
$$
D=\ell A_\lambda-T^2,\quad
K=\ell^2B_\lambda-3\ell A_\lambda T+2T^3,\quad
C_*=A_*m^2+J\delta\ell^2,
$$
$$
a_\Delta=M\ell^2Q(3-4\lambda)+MA_*T^2
 +2MuQ\,c_\lambda\ell T+DC_*,
$$
$$
b_0=2m(A_*T+uQ c_\lambda\ell).
\tag{9}
$$
代入 $\lambda=0,T=-3\kappa$，源先完整返回 $b_0=0$，再取
$$
q_2=2a_\Delta/\ell,\qquad R_6=MK^2-4m^2D^3.
\tag{10}
$$
$\ell$ 是 (2) 的单位；原 Delta、原二三矩及 $b_0=0$ 已给 (10) 为零。
这里不从一个没有原来源的行列式猜出 $q_2$。

新图中有便于独立核对的普通身份
$$
q_2=\frac{2\ell Q}{\kappa}
\{4u\kappa\delta D-M(u-3\kappa)\},
\tag{11}
$$
$$
g=(\xi+2)^2-9\ell,\qquad
h=(\xi+2)^2(7-\xi)-54\ell,
$$
$$
D=\frac{\ell g}{(\xi+2)^2},\quad
K=\frac{\ell^2h}{(\xi+2)^3},\quad
R_6=\frac{\ell^3}{(\xi+2)^6}
\{M\ell h^2-4m^2g^3\}.
\tag{12}
$$
实际输入始终是 (9)、(10) 的原定义；(11)、(12) 只是本次新权图的完整乘回，
不把 $g,h$ 或任何新头直接付成单位。若使用 $D,K$ 作为支持，其依据只有2395。

完整 N5 定义尤其保留原 G 的 $1-u$：
$$
G=\lambda P_{02}-(1-u)T_0,\qquad
P_c=QP_{02}(\ell+T)-GT_0,
$$
$$
t_*=-\frac{P_c}{bcQ\Phi},\quad
V_*=-\frac GQ-\frac{P_c}{Q\Phi},\quad
W_*=\frac{T_0}{2},\quad A_{1*}=\frac{2G}{Q},
$$
$$
x_*=\frac{(u-\ell Q)V_*-mW_*}{M},\qquad
y_*=\frac{\ell W_*-uV_*}{M},\qquad w=\lambda-1-T,
$$
$$
z_{1*}=-2(\ell c_\lambda+2T)y_*-2\ell w+\frac{mTt_*}{\delta},
\qquad
z_{2*}=2(\ell x_*-my_*-bc\,t_*),
$$
$$
Z_{0*}=\ell^2A_{1*}+2\ell uw(\ell c_\lambda+T)
 +2V_*(\ell^2+\ell c_\lambda T+T^2)
 +2bc\,t_*(T^2-\ell^2),
$$
$$
\boxed{N_5=2mD(Z_{0*}+Dz_{2*})+MKz_{1*}.}
\tag{13}
$$
星号是原自由 f 表达式的准确常数项，不要求物理 $f=0$。
已刊原 N4 身份保证 (13) 在完整原解上为零；
源码还完整返回
$$
C_4=2mDa_\Delta+MKb_0=mD\ell q_2
\tag{14}
$$
以锁定同一个 $b_0$ 原子系统。
本输入不把 $q_2,R_6,N_5$ 的零集合称为完整 I6 或 I11。

## 5. 原分母及只按旧单位归一

在 QQ[xi,u] 中，每个原有理式准确化为
$$
F_i=\frac{N_i}{D_i},\qquad (F_0,F_1,F_2)=(q_2,R_6,N_5).
\tag{15}
$$
所有实际 $D_i$ 逐个用 (2)、(8) 支持作 gcd 剥除；每次精除都有普通乘回。
剩余数值常数必须是1009单位，否则返回该整图未解决并停止。
所有 QQ 系数再逐个检查可模1009；不得以失败系数换素数。

每个 $N_i$ 只除上述旧单位分子的实际 gcd，得到
$$
N_i=U_iP_i,\qquad
P_i=\frac{D_i}{U_i}F_i.
\tag{16}
$$
全式 (16) 在 QQ 有理环实际返回；模化之后还在每个完整常数域的普通 K[u] 中返回。
$U_i$ 可以依赖 u，不能在普通 K[u] 中把它当一个数直接求逆。
源码只会把它作为已付单位的正乘积运输原标签。

没有剥任意新 u 头、投影内容或未知因子。原 $\xi-2=0$ 和所有新头零仍完整覆盖。

## 6. 唯一固定第一对投影

在任何模行列式或因子测试前，取本次明确 QQ 定义的
$$
d_q=\deg_u P_0,\qquad d_r=\deg_u P_1.
$$
若原输入恒零，保留整图并停止。
若其中一个 u 次数为零，唯一选它本身为纯 xi 必要式，不启动其他投影。
否则按固定容量 $(d_q,d_r)$ 构造
$$
P_0,uP_0,\ldots,u^{d_r-1}P_0,\quad
P_1,uP_1,\ldots,u^{d_q-1}P_1
\tag{17}
$$
的 Sylvester 方阵 C，坐标为 $1,u,\ldots,u^{d_q+d_r-1}$。
输入在模1009或后续专门化降次时，保持这些全部固定容量。

源对 $C^{\mathsf t}x=\det(C)e_0$ 使用增广 Bareiss：
每次普通多项式整除返回乘积，末反代也逐式返回，最后核
$$
x^{\mathsf t}C=\det(C)e_0
\tag{18}
$$
的所有原坐标。临时主元从不当作物理单位。
所以
$$
R(\xi)=\det C=a(\xi,u)P_0+b(\xi,u)P_1
\tag{19}
$$
是完整原必要式；(16) 给其原 $F_0,F_1$ 来源。
若 $R=0$，完整保留原图；不改配对、不做第二投影、不换点或素数。

若 $R\ne0$，只对这个新 R 作完整 Fp 因式分解，并把全部因子及重数逐项乘回。
本输入不把模不可约因子冒称 QQ 不可约因子，不由次数给 QQ 长度。

## 7. 每个完整 xi 常数域中的同 u 原返回

对投影的每个不可约因子 $\phi$，完整使用
$$
K_\phi=\mathbb F_{1009}[\xi]/(\phi)
$$
而不选择一个嵌入。每个 K 逆均乘回1。
若一个已付单位分子在整个 K[u] 中恒零，才可直接禁止该完整域。
否则，原三式与实际分母、归一乘子均完整专门化，返回 (16)。

固定顺序 $P_0,P_1,P_2$，跳过恒零式，在 K[u] 计算
$$
g=\beta_0P_0+\beta_1P_1+\beta_2P_2.
\tag{20}
$$
所有普通 Euclid 除法、每步 Bézout 及最后三原标签都实际乘回。
若三式全零，整个域保留；若 g 有未付因子，整个该剩余域也保留，不选一个 u 根。
u 的全部重数均保留在普通 gcd 和后续支持处理中。

仅当 g 的全部不可约支持都由旧单位分子支付时，
令 S 为本次实际使用的这些旧单位分子的乘积，取
$$
a=\deg_u g,\qquad S^a=q_g g.
\tag{21}
$$
(21) 的普通整除完整返回；若 $g=1$，取 $a=0$。
由 (20)、(21) 得 $S^a=\sum_i\gamma_iP_i$。

为回到原分子而不倒依赖 u 的 $U_i$，定义
$$
U=U_0U_1U_2,\quad
\Gamma_i=\gamma_i\prod_{j\ne i}U_j.
$$
完整核对
$$
\boxed{S^aU=\sum_{i=0}^2\Gamma_iN_i\quad\text{于 }K_\phi[u].}
\tag{22}
$$
再置 $\Omega_i=\Gamma_iD_i$，并乘上实际原分母积
$D_{\rm all}=\prod_jD_j$，逐项核对普通式
$$
S^aU D_{\rm all}
=\sum_{i=0}^2\Omega_iN_i\prod_{j\ne i}D_j.
\tag{23}
$$
所以 $\sum_i\Omega_iF_i=S^aU$ 确有完整原来源，
且目标只由已付单位的正幂／正乘积构成。
没有对目标正幂作非法约除，也没有裸模 D 幂零提升。

## 8. 可能结果与准确解释

若唯一投影非零且全部域由 (22)、(23) 或旧单位恒零禁止，则不存在任何满足 (1) 的原剩余点：
任意原剩余点都落入一个完整 $K_\phi$，把 (22) 送入同一剩余域并代其同一个 u，
左端是单位、右端全原零，矛盾。
此时结合 lambda 已整，可推当前 W/b0 中 lambda 是1009赋值单位。

这个推论针对原赋值的整个 lambda 剩余零图。
不声称模因子是特征零谱分量，不声称整个特征零 W 已空，也不把原三个必要式冒称充分系统。
若任何域尚有未付余因子，最终记录必须明确 retainedFields，后续只能接新的原输入。
所有实际输出仅小 profile、SHA、次数、乘回计数和范围，不保存可重算大系数载荷。

本次尚未运行，因此本文件没有预填任何数学结果或执行回执。

