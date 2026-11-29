# W/b0 的整个 f 正赋值剩余图：新纯权二次头、十二原列与固定投影输入

日期：2026-11-29（Asia/Taipei）。会话 Astra-ISP-8542378f-20261127。作者：GPT-6 Astra Pro（AI-assisted）。

## 1. 这是尚未执行的新输入

源为[自含 Python 文件](2026-11-29-unit211-W-b0-f-positive-pure-weight-head-twelve-columns-original-minors-8542.py)，
31196 B，Git blob
$\texttt{71bf27293687620c049511c90e489a18d3ae0240}$，
SHA256：
$$
\texttt{7d6f2947fceea6fbedaa512d9fedb2133938bbb83173c6b22d6308fc95eeba31}.
$$
它只作了文本构造、静态阅读及 Git 字节核对，未导入或执行。

本次独占当前 W/b0 上 $v_{1009}(f)>0$ 的完整剩余图。先行完整 Gram 整性把它送到 $f=0$，但尚未排空。新的数学输入是：完整真均值的纯权二次头、由其给出的首一 $S^2$ 原关系、原六式的十二列、完整二阶 minor 的三十六类代表及一个事前固定的 $k$ 投影。没有调用旧特征零 $f=0$ 消元、$G_{36}$、失败的 $\mu=0$ 输入、旧 fu 投影或其它已成/冻结数学目标。

唯一预算：Python 3.12 / python-flint 0.9.0；$120$ 秒绝对源时限、$1$ GiB RLIMIT_AS，外层 $135$ 秒，零执行依赖。从源最初的 START 固定 deadline，导入 flint 前即设定时限和内存。没有阶段重置、换素数、换 pair、失败重试或增加预算。若触界，准确保留已返回阶段，不补成未返回结论。

## 2. 完整原 f=0 仿射图与权单位

依据已刊[原均值单位头与首一 S 二次纸证](../results/R150-appendix-unit211-W-b0-f-zero-original-mean-unit-quadratic-head-and-monic-two-environment.md)，沿当前 W 使用
$$
e=u-1,\quad Q=ek,\quad \delta=1-Q,\quad\overline V=uk+2,
$$
$$
\ell=\frac{u((k+2)^2-2ek)}{k\overline V},\quad
m=u-\ell,\quad M=\delta\ell^2-m^2,\quad bc=M/(4\delta),
$$
$$
T_0=2u-\ell Q-2u^2,\quad J=2u(1-u)+\ell Q,\quad
A_*=4uQ-J,\quad \Phi=T_0+4u-4+Q,
$$
$$
P_{02}=(2-3u)(2u-\ell Q)-Qu+2u^3,\quad
\kappa=uQ\ell/A_*,\quad\theta=u-\ell Q .
$$
只使用当前已经付清的纯权支持
$$
u,e,k,\overline V,Q,\delta,\ell,M,m,k+2,Q-2,\Phi,k+4,
T_0,A_*,J-Q,2u-1,P_{02}.                                   \tag{1}
$$
原各分母的有理常数也须实际是 $1009$ 单位。没有反演 $\mu$、$G_{36}$、$\theta$、$1-\ell$ 或任何新头。已有 $t,\lambda$ 的几何单位性也不被冒作一个纯权分母。

$f=0$ 上令 $S=V-bct$。原 $E_0,N_0,P_{\rm jet},b_0$ 的单位仿射双向消元为
$$
\lambda=\frac{(1-u)T_0-QS}{P_{02}},\qquad
\mu=2\lambda-3,\qquad T=\kappa\mu,\qquad w=\lambda-1-T,
$$
$$
H=T_0-2\kappa Q,\qquad
L_0=P_{02}\ell+\kappa[2(1-u)T_0-3P_{02}],
$$
$$
t=-\frac{HS+L_0}{bc\Phi},\quad
V=S+bct,\quad W_1=T_0/2,\quad A_1=-2S,
$$
$$
x=\frac{\theta V-mW_1}{M},\qquad
y=\frac{\ell W_1-uV}{M}.                                   \tag{2}
$$
$S,H,L_0$ 的零点均保留。特别 (2) 的原 N0 常数是 $(1-u)T_0$。

源在完整 $\rho^2=\delta$ 代数中定义
$$
b=\ell/2+m\rho/(2\delta),\quad c=\bar b,\quad
p=1+\rho,\quad q_{\rm s}=1-\rho,\quad X=x+\rho y,\quad Y=\bar X,
$$
和完整四行
$$
g_0=(0,0,p,q_{\rm s}),\quad
g_1=(0,A_1,X-(1-\ell)p-ct,Y-(1-\ell)q_{\rm s}-bt),
$$
$$
g_B=(p,r_B,0,t),\qquad g_C=(q_{\rm s},r_C,t,0).
$$
germ 乘法的第二坐标是 $z_0z'_1+z_1z'_0$。真实 $E_1$ 使用
$2\tau(g_0g_1)$ 和 $(d^2)_1=2d_0d_1$。源完整返回
$F_2=0,E_0=0,N_4(g_0)=2\lambda P_{02}$、
$P_{\rm jet}=3wP_{02}$、$P_2(g_0)=P_{02}$ 以及原 $b_0=0$。
这不是从旧输出再生参数的输入；全部同点原式首次直接构造。

## 3. 新纯权头与其完整首一二次来源

在只使用 $E_0$、尚未代 $t=t(S)$ 时，
$$
X_V=(\theta-u\rho)/M,\qquad Y_V=(\theta+u\rho)/M.
$$
完整均值的二次项为
$$
[E_1]_{2}=-2bX^2-2cY^2+2bc\,t(X+Y),
$$
$$
[E_B]_{2}=-2X^2-2ctY+ct^2,\qquad
[E_C]_{2}=-2Y^2-2btX+bt^2.
$$
因此 $(E_1,E_{B,e},E_{B,o})$ 对 $(V^2,Vt,t^2)$ 的真正纯权头为
$$
B=
\begin{pmatrix}
-2(2u-\ell Q)/M&\theta/\delta&0\\
-2(\theta^2+\delta u^2)/M^2&-1&\ell/2\\
4\theta u/M^2&-1/\delta&-m/(2\delta)
\end{pmatrix},
\qquad \det B=-Q/\delta^2.                                 \tag{3}
$$
也可从已刊的 $(X^2,Xt,t^2)$ 头通过 even/odd 行变换与
$X=(V-V_0)/r$ 得到此行列式。源逐个返回九个真二次头坐标、完整九个伴随坐标以及 (3) 的行列式身份。

记
$$
\gamma=(1,-2bc,(bc)^2)B^{-1}.
$$
源回乘 $\gamma B=(1,-2bc,(bc)^2)$，并直接在 (2) 的普通 $S$ 多项式中形成
$$
q_S=\gamma_1E_1+\gamma_2E_{B,e}+\gamma_3E_{B,o}
=S^2+q_1S+q_0.                                             \tag{4}
$$
因为所取二次部分是 $(V-bct)^2=S^2$，低次部分在仿射代入后仍至多一次。
源也实际检查二次系数为 $1$ 及无更高次；不只引用头论证而省原乘回。

(3) 的唯一逆分母是已经付清的 $Q/\delta^2$。
本次不需要在实现中选择 $\rho$ 根或重建共轭平均。整个 $S=0$ 即 $A_1=0$ 面仍保留，未使用 root 另行研究该面的任何新结论。

## 4. 六原式、十二列和全部二阶 minor 的三十六类代表

原六式固定为
$$
F=(E_1,E_{B,e},E_{B,o},N_1,NS,PS).                          \tag{5}
$$
$N_1$ 使用完整 N4 极化，$NS,PS$ 使用同点两 singleton 完整原值和原目标。
其 $S$ 次数至多 $(2,2,2,2,3,3)$。完整奇部必须逐条为零。

令 $q_S=\Gamma F$，其中 $\Gamma=(\gamma_1,\gamma_2,\gamma_3,0,0,0)$。
对每条 $F_i$ 及 $SF_i$ 作普通首一短除，得到
$$
S^\epsilon F_i=Q_{i,\epsilon}q_S+
 a_{i,\epsilon}+b_{i,\epsilon}S,\qquad \epsilon=0,1.
$$
每个余行的完整六原标签是
$$
S^\epsilon e_i-Q_{i,\epsilon}\Gamma.                        \tag{6}
$$
十二条普通多项式身份都完整返回；同时原反向
$F_i=Q_{i,0}q_S+a_i+b_iS$ 全部返回。因此该十二列精确呈示原六式在真自由环境 $A[S]/(q_S)$ 中的理想像，不假定其商自由。

记 $c_i=(a_i,b_i)^t$，原列顺序固定为
$$
c_0,M_Sc_0,c_1,M_Sc_1,\ldots,c_5,M_Sc_5,\qquad
M_S=\begin{pmatrix}0&-q_0\\1&-q_1\end{pmatrix}.
$$
不用重复展开全部 $66$ 个 minor。固定取 $36$ 类：
$$
C_{ij}=\det(c_i,c_j)\ (i<j),\quad
N_i=\det(c_i,M_Sc_i),\quad
B_{ij}=\det(c_i,M_Sc_j)\ (i<j).                             \tag{7}
$$
这里分别有 $15,6,15$ 个。因为
$$
\det(M_Sc_i,M_Sc_j)=q_0C_{ij},\qquad
B_{ji}=B_{ij}+q_1C_{ij},
$$
而 $\det(M_Sc_i,c_j)=-B_{ji}$，(7) 生成所有 $66$ 个二阶 minor 的理想。
没有反演 $q_0,q_1$ 或一个余行的系数。

每个 (7) 的实际返回直接取两原列的标签：
若列 $(a_i,b_i)^t$ 的标签为 $\Omega_i$，则
$$
\det(c_i,c_j)=(b_j\Omega_i-b_i\Omega_j)F.                    \tag{8}
$$
带 $M_S$ 的列亦使用已经返回的 (6)，所以 (8) 仍是完整普通 $S$ 原身份。
先实际合并全部六个乘子，才清分母与已付支持；没有只在抽象两坐标容器内断言目标为零。

## 5. 事前固定的唯一 k 投影

三十六类代表的前两项固定为
$$
P_{\rm first}\ \text{来自 }C_{1,2}
      =\det(c_{E_{B,e}},c_{E_{B,o}}),
$$
$$
P_{\rm second}\ \text{来自 }C_{0,3}
      =\det(c_{E_1},c_{N_1}).                               \tag{9}
$$
在十二列中的准确索引分别是 $(2,4)$ 与 $(0,6)$。源在任何数学计算开始前即固定此顺序；不根据非零性、factor、次数或模值选择 pair。

各 (7) 先清全部实际六乘子和六原有理分母，返回
$$
T_i=\sum_{j=1}^6\Omega_{ij}N_j=U_iP_i
\quad\text{in }\mathbb Q[u,k,S],
$$
其中 $F_j=N_j/d_j$，$U_i$ 只来自 (1) 的原支持。所有清分母常数必须为 $1009$ 单位。未知权因子全部保留。

仅以 (9) 这两个已付归一 $P_i$ 的完整 QQ 定义确定一次 $k$ 容量 $(d,e)$；随后降模时即使头下降也保持容量。唯一 $(d+e)$ 阶原 Sylvester 完整返回
$$
A(u,k)P_{\rm first}+B(u,k)P_{\rm second}=R(u) .              \tag{10}
$$
Bareiss 每次精除与回代、全部伴随坐标都乘回。
临时主元从不作为原权单位。不会重建旧 f0 结果、旧 G36 或另一个投影。

若其中一个输入恒零或 $R=0$，整个未决图保留，不换 pair 或矩阵。
若某个输入 $k$ 次数为零，就用该原纯 $u$ 标量；若 $R$ 为非零常数，
(10) 与已经返回的原标签即可给当前图的单位身份。

## 6. 全部原域、同 k 联合 gcd 与六原分母返回

若 $R$ 非零且非常数，完整因式分解 $R\in\mathbb F_{1009}[u]$ 并乘回全部重数。对每个原因子 $\phi$ 使用整个
$$
K_\phi=\mathbb F_{1009}[u]/(\phi),
$$
逐个系数逆返回 $1$。不选一个 $u$ 嵌入，也不选 $k$ 根。

仅当一个先行已付纯权原子在整个 $K_\phi[k]$ 恒零时，才把整个域标作不存在。否则把三十六个原标量和其完整六原乘子全部运输到同一个 $K_\phi[k,S]$，逐项返回实际 $U_iP_i=T_i$ 与六原身份。

按固定次序取全部 $P_i$ 的同 $k$ 联合 gcd，保完整 Bézout 标签。
若 gcd 为常数，它在整个域的全部 $k$ 上成立。
若 gcd 非常数，只按已付支持作完整 gcd/普通精除；
只有余因子为常数且实际返回 $S_{\rm paid}^{\deg g}=gq$，才关闭该域。
这里 $S_{\rm paid}$ 只表示一元支持乘积，不是几何变量 $S$。
任何未付因子、全零输入或未知分支完整保留。

最后对实际活跃的 $P_i$ 乘回所有 $U_i$，不得反演未知 $k$ 首项。
源必须返回
$$
Z(k)=\sum_{j=1}^6\Omega_j(k,S)N_j(k,S)
\quad\text{in }K_\phi[k,S],
$$
其中 $Z$ 是已经支付的纯权原子正乘积。然后重新乘回每条原有理式的实际 $d_j$，完整检查普通多项式身份，才把该域登记为 closed。
没有从有限域 rank 或模幂零外推 QQ 原空性。

投影的所有 $\phi$ 重数如实保存。当前目标是排允许赋值的零剩余点；
若完成，所有原剩余点已被整个域的普通身份排除。
不据一个约化域返回擅称整个 QQ scheme 的幂零长度或普通全局 Bézout 系数已经计算。

## 7. 首次返回前不预报的边界

当前尚无任何实际数学输出：不预记 (9) 非零、投影次数、因子数、
同 $k$ gcd、原单位返回、全 f 正阶排除或整体 W 空性。

原 $\mu=0$、$S=0$、$t=0$、$\lambda=0$ 与 $H=0$ 在新多项式模型内都保留。
即使这些点的某些部分已有独立原图排除，本源也没有把它们除成纯权单位。
新完整值六源的原来源始终保留，不能把不同二次根的 norm 为零合成一个未经证实的同根解。

若本次最终所有原因子关闭，才可结合先行整性得到当前 W/b0 的 $f$ 为 $1009$ 单位；若保留域或触及资源界，就只登记准确已成部分，后继必须有真正新的原输入。
