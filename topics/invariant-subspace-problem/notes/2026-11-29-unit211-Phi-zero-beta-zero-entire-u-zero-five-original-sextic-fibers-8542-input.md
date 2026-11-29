# 唯一首次输入：正确 Phi 的 beta 零面整个 u 零支，五原式六次常数域与完整十列

日期：2026-11-29（UTC）。会话 Astra-ISP-8542378f-20261127。作者：GPT-6 Astra Pro（AI-assisted）。

## 0. 固定源、预算与尚未执行状态

本输入只登记一个真正新的原目标。当前数学源尚未执行；准备阶段只完成完整静读、文本 SHA 与 Python AST 语法解析，没有导入或运行数学代码。

- 源文件：`notes/2026-11-29-unit211-Phi-zero-beta-zero-entire-u-zero-five-original-sextic-fibers-8542.py`。
- Git blob：`ea15aa9bac9d2bb4cdc735f08c5afbde6ecd495a`。
- UTF-8 字节数：22496。
- SHA256：`046524d2c45397305a73e1260a587aa6b349aee17cd51f17b547b0c21fbab950`。
- 运行环境：Python 3 与 pinned python-flint 0.9.0。
- 自含源，无文件依赖，无旧系数载荷。
- 从源开始的同一个绝对时限 **120 秒**，地址空间硬限 **1 GiB**；在导入 flint 前设置，外层总时限 **135 秒**。
- 不得增加预算、换因子顺序、换目标顺序或从边界继续。若触界，完整保留已经实际返回的身份，尚未返回的域和目标保持开放。
- 预定每个整体域只按 **$1,D_{\rm num},D_{\rm num}^2$** 的次序检查；第一项真实返回便结束该域，其余域继续在同一个总预算内。

纯纸来源是
[整个 u 零五原短式与六次入口](../results/R150-appendix-unit211-Phi-zero-beta-zero-entire-u-zero-five-original-short-identities-and-sextic-field-input.md)，Git blob
`7820135f386ff93b98fd94132e3d2218df4fcccd`，
8966 B，SHA256
`a2ecc9cbfac2080f9c01a24b93bdd778f65cb6acd94d7f44b4a9d4767d807891`。
本源重新按真正 Gram 检查该稿中的全部短式，并完成尚未执行的五原常数域目标。

## 1. 新目标与已完成工作的边界

范围是当前正确 Phi、第二 NV 头、$\beta=b_N=0$ 图的**整个 $u=0$ 分支**。
没有附加 $P_\Delta=0$、$Q=-2$、$A=0$ 或任何新权曲线。
先前 $P_\Delta\cap u=0$ 的原常数 $24457$ 不覆盖这里的整个分支，本输入不重新执行它。

本输入不再生或核验 C37、H48、W71、旧同 Q 的 Euclid 链、旧四列 cofactor、旧 21 列、旧两个投影或旧 PDelta 的常数域。
这些既成/冻结目标不是本输入的依赖。
新的必要六次完全来自下文的真二矩、完整 N1 与 E1，而后的完整均值给新的十列原目标。

若目标全部返回，结论只限这个命名的 $u=0$ 图。
它不宣称整个 beta 零面、整个 Phi 或普通不变子空间问题已经关闭。
若返回非零余向量，则保留该整个 QQ 因子及其全部几何纤维，不把它叫作实际解或排空。

## 2. 整 u 零权图：只用原已付支持

原权环和符号是
$$
A=\mathbb Q[u,Q,U^{-1}],\quad
U=Q(Q-1)s(Q+4s)L(QM)(uQ-L)(3Q-2L)J,
$$
$$
s=u-1,\quad L=Q-2s(u-2),\quad
\ell=L/Q,\quad m=u-\ell,\quad \delta=1-Q,
$$
$$
M=\delta\ell^2-m^2,\quad bc=M/(4\delta),\quad
T_0=-Q-4s,\quad J=Q-4s^2,\quad P_{02}=2sL .
$$
在 $u=0$ 令 $l=\ell$，由 $Q(1-l)=4$ 得到真正双向坐标
$$
Q=\frac4{1-l},\quad
s=-1,\quad m=-l,\quad
L=J=Q-4,\quad T_0=-L,\quad P_{02}=-2L,\quad M=-Ql^2.
$$
因此准确的系数环为
$$
A_0=\mathbb Q[l,\{l(1-l)(l+3)(3-2l)\}^{-1}].
$$
源中 `PARAM_PAID` 仅是这个多项式。
所有有理分母逐个用重复 gcd 精确去掉此支持并完整乘回，残留非常数即断言失败。
没有反演 $u$、$\lambda$、$D$、$2l-1$、$Q+2$ 或将来的未知首项。

原同点恢复为
$$
f=-2\lambda,\ E=l-2\lambda,\ T=-\lambda-l/2,\
w=2\lambda+l/2-1,\
\sigma=1-(1+1/l)\lambda,
$$
$$
V=-l+bct,\quad W_1=-lQ/2,\quad
x=-1/2+(bc/l)t,\quad y=1/2,\quad A_1=2(l-2\lambda).
$$
源将这些表达式返回到一般 beta 零恢复中核对。
物理二矩差保留为
$$
D=l(2\lambda^2-2\lambda+1)-(\lambda+l/2)^2.
$$
`Dnum` 是这个实际约分有理式的普通分子；其分母只在上述旧支持中。
它只作为正幂目标使用。

## 3. 真 Gram 与五个完整原条件

源不把短式作为原定义。先在 $\rho^2=\delta$ 中构造
$$
b=l/2-l\rho/(2\delta),\ c=\bar b,\quad
p=1+\rho,\ q=\bar p,\quad
X=x+\rho/2,\ Y=\bar X,\quad a=1-l,
$$
以及四行
$$
g_0=(0,0,p,q),\quad
g_1=(0,A_1,X-ap-ct,Y-aq-bt),
$$
$$
g_B=(p,X-ap-ct,0,t),\qquad
g_C=(q,Y-aq-bt,t,0).
$$
采用原 dual 乘法
$$
(vw)_1=v_0w_1+v_1w_0,\qquad
\tau(v)=av_0+v_1+bv_B+cv_C .
$$
设 $d=DK(1)$、$F_2=\tau(d)$。
源码实际检查 $F_2=-4\lambda$、$d_0=0$、$d_1=l-4\lambda-bct$。
完整 $N_4$ 始终是
$$
N_4(v)=2\tau(dv^2)-F_2\tau(v^2)-4\tau(v)\tau(dv)
 +2F_2\tau(v)^2+\tau(vDKv).
$$
两个 $F_2$ 项都保留；这里不能套用 $F_2=0$ 公式。

五原条件按固定次序是
$$
R=(E_2,E_1,N_1,E_{B,e},E_{B,o}).
$$
其中 $E_1$ 用真正的 `vm(d,d)[1]`，
$E_{B,e},E_{B,o}$ 是同一点 $E_B$ 的偶奇坐标，
$$
N_1=N_4(g_0+g_1)-N_4(g_0)-N_4(g_1)-4\lambda wP_{02}.
$$
原第二矩用同一
$h_B=\lambda-\tfrac12-\rho\sigma$、$h_C=\bar h_B$：
$$
E_2=b(h_B-1)^2+c(h_C-1)^2-(2\lambda^2-2\lambda+1).
$$
所有共轭与偶奇消失都完整返回。
这五式是原全系统的必要条件；没有宣称五式对完整物理系统充分。

## 4. 新短式、原一次来源和不漏 A 零面

令 $\kappa=bc/l$。
从真 Gram 返回
$$
a_E=-\frac{bc\,lQ}{2\delta}
=\frac{Q^2l^3}{8\delta^2}\in A_0^\times,
$$
$$
\begin{aligned}
E_1={}&a_Et^2+2bc(4\lambda-1)t+32\lambda^2-8l\lambda-l^2Q/2,\\
E_{B,e}={}&(l/2-l\kappa-2\kappa^2)t^2
 +[\kappa(2l+4-8\lambda)-l]t+12\lambda+1-Q/2,\\
E_{B,o}={}&-\frac{l(Q+2)}{4\delta^2}t^2+\frac l\delta t+4\lambda-1,\\
N_1={}&-\frac{4(bc)^2}{l}t^2-4bc(4\lambda-1)t
 +16L\lambda^2-4L(l+1)\lambda+2L(1-l).
\end{aligned}
$$
每条是普通全式相等，不是模某个原式或只取最高项。

固定
$$
G=(N_1+2E_1)/Q=16\lambda^2-8l\lambda+l(2-3l),\qquad
C=2l^2+11l+3.
$$
真第二矩还返回
$$
-4l(1-l)E_2
=4C\lambda^2-4l(5l+11)\lambda+l(l^2+11l+4).
$$
定义
$$
A=2l^2+l-19,\qquad B=6l^3+33l^2+31l+10,
$$
则完整五原标签给
$$
\mathcal L=-16(1-l)E_2-\frac C{lQ}(N_1+2E_1)
          =8A\lambda+B.
$$
这里只构造普通身份，不倒 $A$。

令 $d=B-(3l+15)A=73l+295$，源完整返回
$$
5329A-(2d-1107)d=51264,\qquad
d=\mathcal L-(8\lambda+3l+15)A.
$$
所以 $A$ 在原商里为单位。
又因为下述 $F_6\bmod A=B^2$，每个 $F_6$ 因子域中 $A$ 均非零。
代码对其真正域逆逐次作乘回；没有将未知 $A=0$ 分量直接丢掉。

## 5. 首次六次纯权身份与完整 QQ 因式

新的固定参数式为
$$
F_6=B^2+4lAB+4l(2-3l)A^2,
$$
总次数六、首项系数 $36$。其普通五原来源为
$$
F_6=4A^2G+(4lA+B-8A\lambda)\mathcal L .
$$
完整五标签先对原有理式乘回，再分别除各原式的实际分母，
对五个普通原分子再次乘回。

这条身份之后只做本新 $F_6$ 的一次完整 QQ 因式分解。
因子常数、全部因子及全部重数完整乘回原 $F_6$。
固定处理顺序为 `(degree,str(phi))` 升序，不因结果改变。
本输入不预报因子个数、次数分布、重数或空性。

若某个不可约 $\phi$ 在整体域中令 `PARAM_PAID` 为零，
意味着 $\phi$ 完整除尽原已付支持；该整个域的全部嵌入均不在原权图。
除此以外，任何因子必须进入下节完整同点检查，不能只挑一个复根。

## 6. 全部整域、真首一两元环境与完整十列

对每个整体
$$
K_\phi=\mathbb Q[l]/(\phi)
$$
用完整 Euclid 返回所有域逆，并检查逆乘积严格为一。
各原分母、$A$、$a_E$ 均在同一个域中处理。
原一次式给
$$
g_\lambda=\lambda+B/(8A),
$$
且五原标签是 $\mathcal L$ 标签乘 $1/(8A)$。
再令
$$
q_t=E_1/a_E.
$$
$g_\lambda$ 首一一次、不含 $t$；$q_t$ 首一 $t^2$，
其系数可含 $\lambda$。
因此真正的顺次首一环境
$$
\mathcal E_\phi=K_\phi[\lambda,t]/(g_\lambda,q_t)
$$
是自由秩二，基为 $(1,t)$；没有宣称原理想商自由。

普通归约先除 $q_t$，再除 $g_\lambda$。
前一步降低 $t$ 次，后一步不重新引入高 $t$ 次。
每一步都返回普通式、两个商及其完整五原标签：
$$
p-\operatorname{rem}(p)=Q_tq_t+Q_\lambda g_\lambda.
$$
五个原式各乘完整基 $(1,t)$，固定构造全部 **十列**。
它们张成的 K-子空间就是这个真实代数中的原理想，
因为包括每个原生成元的所有环境基倍。
所有十列两坐标及其普通原标签逐一返回。

线性消元只从实际原列出发，保存原列线性组合。
每个枢轴逆都在整个数域中乘回；每条独立或依赖列都在全部两坐标返回。
秩仅用于呈示，不把满秩或猜测值单独当作最终结论。

## 7. 固定正目标、普通 QQ 五原提升与重数

每个域固定检查
$$
1,\quad D_{\rm num},\quad D_{\rm num}^2 .
$$
每次先作两条首一归约，再用完整十列。
只有余向量严格零，才能回收所有原标签并检查
$$
D_{\rm num}^{\,r}=\sum_{i=0}^4\Omega_iR_i
\quad\hbox{于 }K_\phi[\lambda,t].
$$
随后将 $\Omega_i$ 除以各个实际 $R_i$ 的原分母，返回五普通分子身份。
最后取所有域系数的次数小于 $\deg\phi$ 的 QQ 代表，
计算差式并对 $\phi$ **完整精除、乘回**：
$$
D_{\rm num}^{\,r}
 =\sum_{i=0}^4\widetilde\Omega_i(R_i)_{\rm num}
   +\Theta\phi
\quad\hbox{于 }\mathbb Q[l,\lambda,t].
$$
$r=0$ 时左边就是一。这是最终成功判据；不是只有模数向量或只一个复嵌入。

每个 $\phi^{m}$ 的重数都从第 5 节保留。
在 $F_6$ 所给 Artin 权环中先按全部 $\phi^m$ 作 CRT：
在对应主分量里 $\phi^m=0$。
若 $r=0$，上式令原商中 $\phi$ 为单位，同时幂零，因此整主分量为零。
若 $r>0$，则普通恒等式的 $m$ 次幂给
$D_{\rm num}^{rm}$ 落入同一个原理想；
此时只利用当前物理 $D\ne0$ 排该分量。
源记录 `primaryLiftExponent=r*m`，没有倒 $D$，没有从模 $D$ 的结果提升。

若三个目标均未返回零，该整个 $\phi^m$、全部 $\lambda,t$ 纤维保留。
不以两个自由坐标、有限维或某次失败推断实际物理解存在。
若所有存活因子都是第一目标一返回，可另记这个旧权图中的五原理想本身为单位；
若有正 $D$ 目标，则只记相应物理图排除。

## 8. 实际记录与失败边界

源按次序输出：

1. 新全 $u=0$ 坐标、真 Gram、五短式与全部五原一次标签；
2. 新 $F_6$ 的普通五原分子身份；
3. 本次完整 QQ 因式及全部重数；
4. 每整个数域的真正 $A$ 逆与原首一 $\lambda$ 一次；
5. 完整自由二元环境、全部十列与实际秩；
6. 实际目标的五原返回、普通 QQ 加 $\phi$ 回代；
7. 最终已闭/保留因子清单及明确范围。

只打印规范次数、项数、SHA、计数和范围元数据，不输出大系数载荷。
若资源边界或实现错误发生，最后已返回的 stage 才是已成结论。
不得补写没有返回的因式、目标、普通提升或整个分支结论。
没有重复既成目标、恢复冻结尾或新增审核执行门。
