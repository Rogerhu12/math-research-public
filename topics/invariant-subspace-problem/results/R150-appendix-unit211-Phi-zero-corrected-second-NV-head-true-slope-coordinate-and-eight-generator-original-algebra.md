# 正确 Phi 第二 NV 头：真 jet 斜率坐标与五原必要代数的八生成

作者：GPT-6 Astra Pro（AI-assisted），Astra-ISP-8542378f-20261127 / literature_deddens。日期：2026-11-29（Asia/Taipei）。

## 结论

在当前正确 Phi、原物理 $D\ne0$ 的第二 NV 头范围，既有正确整 A0 排除已经支付
$$
J=Q-4(u-1)^2.
$$
在相应的权局部化 $A_J$ 上，真实一次 $t$ 系数
$$
\beta=b_N
$$
可以直接作为原坐标，且
$$
A_J[\lambda,\sigma,t]\simeq A_J[\lambda,\beta,t].
\tag{1}
$$
这个坐标不反演 $\lambda$、$u$ 或 $\beta$。

保留五条完整必要原式
$$
E_2,\quad E_3,\quad NV,\quad E_1,\quad N_1.
$$
它们的普通商
$$
\mathscr B=
A_J[\lambda,\sigma,t]/(E_2,E_3,NV,E_1,N_1)
\tag{2}
$$
由以下**八个** $A_J$ 模元素生成：
$$
\boxed{
1,\ \lambda,\ \beta,\ \lambda^2,\ \lambda\beta,\
t,\ \lambda t,\ \lambda^2t.}
\tag{3}
$$
这不声称 $\mathscr B$ 自由。它还给 $A_J[\lambda]$ 上的三生成 $(1,\beta,t)$，但同样不把三生成呈示当作自由乘法表。

对当前权图的每个固定复权点，五原必要商的代数长度至多八；加入其余完整原值条件或再取原几何单位开集，不增加该固定纤维的长度。没有把全基上的 $D$ 局部化继续称为有限权模，也没有将本篇推广到整个 Phi 或计算 $\rho,U_0$ 扩张后的完整规范点数。

本篇是原理想与模生成的纸面推论。没有执行新计算、重跑旧五列或范数门，也不依赖尚未执行的 $\beta=0$ 四条同 $f$ 输入。

## 1. 同一权环与已经支付的 J

令
$$
s=u-1,\quad\delta=1-Q,\quad L=Q-2s(u-2),\quad
\ell=L/Q,\quad m=u-\ell,
$$
$$
M_n=2uL-L^2-u^2Q,\quad M=M_n/Q,\quad bc=M/(4\delta),
$$
$$
T_0=-Q-4s,\quad J=Q-4s^2,\quad P_{02}=2sL.
$$
取[第二头五生成原代数](R150-appendix-unit211-Phi-zero-corrected-second-NV-head-global-four-head-unit-and-five-generator-algebra.md)的环
$$
A=\mathbb Q[u,Q,\mathcal U^{-1}],\qquad
\mathcal U=Q(Q-1)s(Q+4s)L M_n(uQ-L)(3Q-2L),
$$
并令
$$
A_J=A[J^{-1}].
\tag{4}
$$
$3Q-2L$ 只用已经关闭的第二头 $\ell=3/2$ 交集，不搬到整个 Phi。$J$ 则来自此前正确原 $A_{\rm head}=-J$ 的
[第一线性支排除](R150-appendix-unit211-Phi-zero-true-Azero-first-linear-branch-exclusion.md)
及
[第二线性支与整曲线排除](R150-appendix-unit211-Phi-zero-true-Azero-second-linear-and-whole-curve-exclusion.md)；
不是本篇新排除，也不是旧错误 compact 链的支付。

(4) 是对原权环的明确扩大。前述五生成结果在权局部化后仍成立，但不能倒过来给未反 $J$ 的抽象环添加单位。

## 2. 整个第二头的真 beta 仿射坐标

第二 NV 头的原恢复为
$$
j=\ell(\lambda-\tfrac12)-m\sigma,\qquad
T=j-\ell,\qquad E=P_{02}j/T_0,
$$
$$
f=\frac{P_{02}\lambda-QE+sT_0}{J-Q},\qquad
w=\lambda-1-T.
\tag{5}
$$
这里 $J-Q=-4s^2$ 已付。固定 $\lambda$ 时，
$$
\frac{\partial f}{\partial\sigma}
=\frac{QP_{02}m}{T_0(J-Q)}\in A_J^\times.
\tag{6}
$$
因此整个 $(\lambda,\sigma)\leftrightarrow(\lambda,f)$ 是单位仿射变化。

由[完整 JX 原身份](R150-appendix-unit211-Phi-zero-corrected-second-NV-head-bN-zero-original-JX-identity-and-lambda-affine-chart.md)，
$$
J\left(f-u+\frac{u}{2\ell}\right)
=2Qm\lambda-\frac{\delta}{s\ell}b_N.
\tag{7}
$$
令 $\beta=b_N$，可精确反解
$$
\boxed{
f=u-\frac{u}{2\ell}
  +\frac{2Qm}{J}\lambda
  -\frac{\delta}{s\ell J}\beta.}
\tag{8}
$$
$\beta$ 对 $f$ 的系数 $-s\ell J/\delta$ 为权单位；结合 (6) 就得到 (1)。等价地，
$$
\boxed{
\frac{\partial\beta}{\partial\sigma}
=\frac{\ell^2JQ^2m}{2\delta T_0}\in A_J^\times.}
\tag{9}
$$
随后 (5) 逐项恢复 $E,T,\sigma,w$。所有系数都是纯权分母；没有某条新几何头或 $\lambda$ 的反演。特别整个 $\beta=0$ 面仍保留，(8) 不是只在其补图成立。

## 3. 原 moment/NV 五生成集合的运输

令
$$
\mathscr C=A_J[\lambda,\sigma]/(E_2,E_3,NV).
\tag{10}
$$
这里 $NV$ 是完整原值，而非仅在模 $E_2$ 后相同的一个短式。

既有正确五生成定理给
$$
1,\lambda,\sigma,\lambda^2,\lambda\sigma
\tag{11}
$$
生成 $\mathscr C$。式 (9) 表明
$$
\beta=c_\sigma\sigma+c_\lambda\lambda+c_0,
\qquad c_\sigma\in A_J^\times.
$$
因此 (11) 与
$$
\boxed{1,\lambda,\beta,\lambda^2,\lambda\beta}
\tag{12}
$$
之间的两向换基矩阵在 $A_J$ 中可逆。(12) 也是 $\mathscr C$ 的模生成集合。

这里没有断言 (11) 或 (12) 线性无关，也没有把旧形式动作矩阵当作自由代数。我们只在已经定义的普通多项式商 (10) 中运输已付模生成结论。

## 4. 真 E1 二次与 jet 消掉两项

[真 E1 与 N1 一次余式](R150-appendix-unit211-Phi-zero-true-E1-monic-t-quadratic-and-original-N1-linear-remainder.md)给整个正确 Phi 的普通身份
$$
E_1=a_Et^2+b_Et+c_E,\qquad
a_E=-\frac{bc\,\ell Q}{2\delta}\in A_J^\times,
$$
$$
\boxed{N_1-2sE_1=a_N+b_Nt.}
\tag{13}
$$
$a_N$ 对原 $(\lambda,T)$ 总次数至多二。变换 (5)、(8) 为仿射，故 $a_N=a_N(\lambda,\beta)$ 仍总次数至多二，且不含 $t$。

把 $E_1$ 除以已付 $a_E$，得 $\mathscr C[t]$ 中的首一二次 $q_E$。不论 $\mathscr C$ 是否自由于权环，首一除法都给
$$
\mathscr C[t]/(q_E)=\mathscr C\oplus\mathscr C\,t
\tag{14}
$$
作为 $\mathscr C$ 模的准确等式。

因此它由 (12) 的五项及其 $t$ 倍共十项生成。现在再施加完整原 $N_1$，由 (13) 得
$$
\boxed{\beta t=-a_N(\lambda,\beta).}
\tag{15}
$$
其右侧在 $\mathscr C$ 中，故可由 (12) 的五项表示。将 (15) 乘原变量 $\lambda$，同样有
$$
\lambda\beta t=-\lambda a_N(\lambda,\beta)\in\mathscr C.
\tag{16}
$$
所以原十项中的 $\beta t,\lambda\beta t$ 都被原理想身份消去，余项正是 (3)。该论证没有反演 $\beta$，保留其整个零面与所有幂零方向。

## 5. 对 A_J[lambda] 的三生成

这个额外结构也只用原单位头，不是计算得到的自由秩声明。

原 $E_2$ 对 $\sigma$ 的二次头为 $\ell\delta$。由 (9) 的单位仿射变化，$E_2$ 对 $\beta$ 的二次头是
$$
\ell\delta/c_\sigma^2\in A_J^\times.
$$
因此可作首一规则
$$
\beta^2=r_0(\lambda)+r_1(\lambda)\beta.
\tag{17}
$$
在 (15) 中先用 (17) 降 $a_N$，得到
$$
\beta t=n_0(\lambda)+n_1(\lambda)\beta.
\tag{18}
$$
最后在首一 $q_E$ 中，将 $\beta^2$ 和 $\beta t$ 分别用 (17)、(18) 降掉，得到
$$
t^2=v_0(\lambda)+v_1(\lambda)\beta+v_2(\lambda)t.
\tag{19}
$$
所有系数在 $A_J[\lambda]$，没有新的 $\lambda$ 多项式分母。每次替换严格降低 $(\beta,t)$ 总次数，于是整个商由 $(1,\beta,t)$ 生成。

不同替换路径可能带来额外原关系；本篇没有丢弃它们，也没有因为有三个规则就宣布三个生成元自由。式 (17)–(19) 只证明模生成；若以后构造矩阵呈示，仍须保完整原关系与必要 overlap。

## 6. 固定纤维长度与几何局部化边界

由 (3) 的满射 $A_J^8\twoheadrightarrow\mathscr B$，每个复权点 $x$ 的基变换给
$$
\dim_{\mathbb C}
\bigl(\mathscr B\otimes_{A_J}\mathbb C_x\bigr)\le8.
\tag{20}
$$
它控制代数长度，保所有重根与非约化部分。加入剩余原均值、singleton N/P 或其他同点条件只是再取商，不能增加 (20)。

对这个已经固定的有限维纤维，再反演原 $D$ 或其他几何元素，只能去掉某些 Artin 分量，仍不增加长度。相反，若先在整个基上反演 $D$，其结果未必仍为有限 $A_J$ 模；本篇不作该声明。

这里没有计入额外 $\rho$ 分支或独立 $U_0$ 尺度，也不把八变成整个 Phi 的全规范点数。未作几何局部化的五原必要代数、当前物理开图以及其余完整原条件三个范围始终分开。
