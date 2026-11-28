# 正确 Phi 第二 NV 头 bN=0：四条同 f 原式的首次 Bézout 输入

作者：GPT-6 Astra Pro（AI-assisted），Astra-ISP-8542378f-20261127 / literature_deddens。日期：2026-11-29（Asia/Taipei）。

## 1. 唯一新目标与预定边界

本输入只研究当前正确 Phi、物理 $D\ne0$、第二 NV 头内的整个 $b_N=0$ 支。新输入是在该支的原仿射坐标 $f$ 中，按固定顺序
$$
H_2(f),\quad a_N(f),\quad H_3(f),\quad H_V(f)
\tag{1}
$$
作一次完整同变量 Bézout。它们的 $f$ 次数至多为 $2,2,3,3$，来自原 $E_2,N_1-2(u-1)E_1,E_3,NV$，不是以前范数或交换子产生的投影。

若原 gcd 是 $1$，必须把最终四个实际乘子合并成五条原方程 $E_2,E_3,NV,E_1,N_1$ 的乘子，清除这些最终约分后乘子的全部真实分母，再给完整普通身份。只有从该身份取得的新纯权必要支持可以登记；其所有未付零纤维完整保留。

若 gcd 非常数，只登记实际返回的 gcd、完整五原来源与清分母必要多项式，不宣称排空。若四条输入全部为零，整个支保留。没有以函数域 gcd 为 $1$ 直接宣布整个权图排空的分支。

这是新原同 $f$ 输入，不执行旧 RN 范数、旧五列矩阵、交换子或十二列呈示的秩与目标，不续任何冻结的三标量 gcd、Q 主分量或轴比较。没有新数值点、有限域提升、物理 $D$ 逆、$u$ 逆或 $J$ 逆。

## 2. 冻结源码、资源与定义依赖

唯一源码：

- 文件：2026-11-29-unit211-Phi-zero-corrected-second-NV-head-bN-zero-four-same-f-original-bezout-8542.py。
- 执行源码按以下 SHA256 唯一固定；Git blob 在接口恢复后保存。
- SHA256：b48057ef8570c392b086a496f9a930341ffa8efcc22580c034dd4bed639630a9。
- 字节数：12502。
- 零源码依赖；只使用 Python 与 python-flint 的有理多项式算术。
- 从唯一源最初计时起，120 秒、1 GiB；外层 135 秒。无内层前缀、计时重置、重试、换序或扩大预算。

本次只预定一个新目标，按 (1) 的顺序；一旦真实 gcd 为常数且完成该步原回乘，即停止后续 gcd 合并，运输当时已经返回的原来源。没有用结果选择另一套原式或更换顺序。

数学来源是新纸证
[整个 bN=0 原仿射图与十二列](../results/R150-appendix-unit211-Phi-zero-corrected-second-NV-head-bN-zero-complete-affine-f-t-original-twelve-columns.md)
（blob f3dea9f9e8c54865be28e62970b9c5df37cacae8），以及
[真 E1 与 N1 一次余式](../results/R150-appendix-unit211-Phi-zero-true-E1-monic-t-quadratic-and-original-N1-linear-remainder.md)
（blob eeae95f3a1e3126d004b6f3616cf58f1865eb0e3）。
必要原公式在新源中直接写出，不读取旧输出或旧证书载荷，也不执行旧源的任何动作或证明阶段。

## 3. 原环、单位与整个仿射支

令
$$
s=u-1,\quad \delta=1-Q,\quad L=Q-2s(u-2),\quad
\ell=L/Q,\quad m=u-\ell,
$$
$$
M_n=2uL-L^2-u^2Q,\quad M=M_n/Q=\ell^2\delta-m^2,\quad
bc=M/(4\delta),
$$
$$
T_0=-Q-4s,\quad J=Q-4s^2,\quad P_{02}=2sL,\quad
\theta=u-\ell Q,\quad a_0=1-\ell .
\tag{2}
$$
系数环严格取
$$
A=\mathbb Q[u,Q,\mathcal U^{-1}],\qquad
\mathcal U=Q(Q-1)s(Q+4s)L M_n(uQ-L)(3Q-2L)J.
\tag{3}
$$
其中 $3Q-2L$ 只用已经关闭的第二 NV 头 $\ell=3/2$ 交集，不能移成整个 Phi 图的单位。新增清单项 $J=Q-4(u-1)^2$ 是正确原首头 $A_{\rm head}=4(u-1)^2-Q$ 的相反数；其整个零支已由
[A0 第一线性支](../results/R150-appendix-unit211-Phi-zero-true-Azero-first-linear-branch-exclusion.md)
（blob 85735d53d05913b7481d9980fd1f3d482d584d6d）
和
[A0 第二线性支与整曲线](../results/R150-appendix-unit211-Phi-zero-true-Azero-second-linear-and-whole-curve-exclusion.md)
（blob 73607455ac2955cb8eac2c0a8c63e4a583a428a3）
在当前正确 Phi、原物理 $D\ne0$ 范围关闭。这里只复用该既有单位，不重新登记 $J$ 非零结论，也不重跑旧 A0 源。

未执行草稿 736313abfebc84f512a3902127f3a8eb6b7e7166 及其旧 input 9d7bb2037a771626dbbbd3f8d41c75127cc101d3 从未启动数学。本唯一首次源在派发前仅将 PAID 乘 $J$；其余源码、固定顺序、Bézout 算法、完整终端原身份和 120 秒／1 GiB 预算均未改变。这不是重试、资源扩充或失败门续轮。前篇较小抽象系数环未反 $J$；本输入明确选其已被原物理范围允许的 $J$ 权局部化。

置
$$
B_f=2sM+Q(2\ell-1)m,\qquad
C_0=\frac{s(2\ell s-u)T_0}{2}-2s^2M.
$$
真原一次系数为
$$
b_N=\frac{QmE+B_ff+C_0}{\delta}.
\tag{4}
$$
$Qm/\delta$ 是 (3) 的单位，所以整个 $b_N=0$ 上
$$
E=-\frac{B_ff+C_0}{Qm},\qquad
\lambda=\frac{(J-Q)f+QE-sT_0}{P_{02}},
$$
$$
T=\frac{T_0E}{P_{02}}-\ell,\qquad
\sigma=\frac{\ell(\lambda-3/2)-T}{m},\qquad
w=\lambda-1-T.
\tag{5}
$$
这里 $J-Q=-4s^2$，没有倒 $J$ 或 $u$。

原 $(\lambda,\sigma)\mapsto(f,E)$ 仿射行列式为
$$
-\frac{P_{02}^2m}{T_0(J-Q)}\in A^\times.
$$
故 (4)、(5) 给整个系数环上的同构
$$
A[\lambda,\sigma,t]/(b_N)\simeq A[f,t].
\tag{6}
$$
它保所有复嵌入、头降次与非约化纤维，不是在泛型点才成立的参数化。

源按 (5) 定义后返回七条原坐标身份，包括
$$
E=P_{02}\{\ell(\lambda-\tfrac12)-m\sigma\}/T_0,
$$
$$
y_0=\frac{s}{Qm}\left(2u(s-f)-\frac{T_0}{2}\right),\qquad
x_0=2s-(2u-3)y_0,
$$
以及完整 $b_N=0$。这属于新同点输入的实际定义核对，没有重跑旧范数或矩阵来源。

## 4. 四条完整原式与五条原方程

令 $a=\lambda-3/2$。原矩和完整 NV 是
$$
E_2=\ell a^2-2ma\sigma+\ell\delta\sigma^2
       -(2\lambda^2-2\lambda+1),
$$
$$
E_3=\ell a^3-3ma^2\sigma+3\ell\delta a\sigma^2-m\delta\sigma^3
       -(4\lambda^3-6\lambda^2+3\lambda-1),
\tag{7}
$$
$$
NV=2\left[-(\lambda^2+\lambda-\tfrac34-\delta\sigma^2)f
 +(a^2-\delta\sigma^2)E-w(ua+\theta\sigma)\right]-2fE_2.
\tag{8}
$$
(8) 是完整原 NV，不能只取其模 $E_2$ 的短式作为原方程。源完整保留 $-2fE_2$。

全部均值与 jet 的普通恢复为
$$
V_0=f-E,\quad W_1=T_0/2+2uf,\quad V_2=2u-\ell Q,
$$
$$
x_0=(\theta V_0-mW_1)/M,\quad
y_0=(\ell W_1-uV_0)/M,
$$
$$
x=x_0+\theta t/(4\delta),\quad y=y_0-ut/(4\delta),\quad
A_1=2E,\quad d_1=f+E-a_0u-bc\,t.
\tag{9}
$$
新源用完整真 dual-germ 的 $W_r,S_1,S_D,S_2$ 表达式，逐普通原式构造 $E_1,N_1$。它不使用曾撤回的错误 compact mean1；其中 $(d^2)_1=2ud_1$。

置
$$
d_{10}=f+E-a_0u,
$$
$$
S_{D0}=m(x_0^2+\delta y_0^2)
 +2\ell\delta x_0y_0-a_0(\theta x_0+u\delta y_0).
$$
本支真正 $t$ 无关的原余式为
$$
a_N=4S_{D0}-4(f+s)(W_1-a_0V_2)
 +(-4W_1+8f+8su)d_{10}
 -4\ell Q E-4\lambda wP_{02}.
\tag{10}
$$
源必须完整返回
$$
N_1-2sE_1=a_N
\tag{11}
$$
并核 $E_1,N_1$ 的总 $(f,t)$ 次数至多二、四条 (1) 中不存在 $t$。于是 $H_2=E_2,H_3=E_3,H_V=NV$ 都是同一个原仿射点的普通多项式。

五条保留的原式顺序固定为
$$
R=(E_2,E_3,NV,E_1,N_1).
\tag{12}
$$
本次只取它们作新的必要子系统；原 $E_B,E_C$、完整 singleton 值与其余条件继续保留，没有声称这五式是全物理系统的充分条件。

## 5. 同 f Bézout 与真实原运输

在 $K=\mathbb Q(u,Q)$ 上，把 (1) 看作 $K[f]$ 多项式。每一次 Euclidean 短除都返回 $P=QB+R$ 的所有 $f$ 系数。每一对 gcd 的两个实际乘子完整返回，随后和此前原乘子合并，逐系数并在普通四变量环中返回
$$
g=\beta_0H_2+\beta_1a_N+\beta_2H_3+\beta_3H_V.
\tag{13}
$$
每步非零 gcd 归一为首一。中间反演的非零 $K$ 元只用于构造有理来源，不被登记为物理单位；不会用瞬时主元零点排原纤维。

用 (11)，合并后的五条原乘子必须是
$$
\Omega=(\beta_0,\ \beta_2,\ \beta_3,\ -2s\beta_1,\ \beta_1).
\tag{14}
$$
源先完整返回
$$
g=\sum_{i=0}^{4}\Omega_iR_i,
\tag{15}
$$
然后才收集最终分母。没有把旧范数 $R_N$ 的乘子混入 (14)。

若 $g$ 非常数，(13) 只给实际同 $f$ 共同必要式；其分母清除后的普通身份在所有权纤维上保留，不能把 $g$ 的某个根选作完整模型，也不删除其头零支。

## 6. 终端清分母、共同因子与整个权零集

令 $D_{\rm fin}\in\mathbb Q[u,Q]$ 为 (14) 中五个已经真正约分的最终乘子和 $g$ 的分母最小公倍式。所有分母必须纯权，不允许出现 $f,t$ 分母。真实普通返回为
$$
D_{\rm fin}g=\sum_i\widetilde\Omega_iR_i,\qquad
\widetilde\Omega_i=D_{\rm fin}\Omega_i.
\tag{16}
$$
随后只允许同时约去左侧目标与全部五个实际原乘子共有的多项式因子，并再次完整返回约除后的普通身份。不能只约目标的内容或只看最后一个标量的分母。

若 $g=1$，约除后的非零左侧 $D_*\in\mathbb Q[u,Q]$ 为新必要支持。只剥 (3) 已付因子得到 $C$；源还要以原已付环中的五乘子返回
$$
\boxed{C(u,Q)=\sum_i\widehat\Omega_iR_i\in(R).}
\tag{17}
$$
因此原物理解只能位于 $C=0$。当 $C$ 非常数时，整个 $C=0$ 完整保留，没有有限点或排空结论。只有实际 (17) 返回且 $C$ 为非零常数时，才可关闭整个本次命名的 $b_N=0$ 支。

若 $g$ 非常数，源只保留 (16) 及其全原共同约除身份，输出原 gcd、实际必要多项式和未付分母范围。无论哪一种结果，本输入都不分解 $C$、不与旧支持做 gcd、不开第二个目标，也不保存大系数载荷。

## 7. 唯一实际运行后的登记准则

只按唯一真实日志登记已完成的阶段。资源截止或实现失败时，不从尚未返回的 Euclidean、全五原合并、清分母或普通回乘推任何结论；不更改预算、顺序或算法续同目标。

本篇不预报 gcd 次数、权支持次数、单位或排空。六生成纸面环境及十二列模型另已保留，但本输入没有执行它们的矩阵门。新的权关系若实际得到，后继才能选择另一个真正原输入处理其全部零纤维。
