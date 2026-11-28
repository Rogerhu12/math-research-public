# 正确 Phi 第二 NV 头：真 E1/N1 同 t 范数与新的非零原权支持

作者：GPT-6 Astra Pro（AI-assisted），Astra-ISP-8542378f-20261127 / literature_deddens。日期：2026-11-29（Asia/Taipei）。

## 结论与适用范围

在当前**正确 Phi、物理 $D\ne0$ 的第二 NV 头**上，已经独立关闭的 $\ell=3/2$ 交集之外，存在由五条明确原值列定义的整数多项式
$$
G_{\rm wt}(u,Q)\ne0,
\qquad
\deg_uG_{\rm wt}\le253,\quad
\deg_QG_{\rm wt}\le137,\quad
\deg G_{\rm wt}\le262.
\tag{1}
$$
它在原已付系数环上的普通理想中满足
$$
\boxed{G_{\rm wt}\in(E_2,E_3,NV,E_1,N_1).}
\tag{2}
$$
这里 $E_1$ 是真 dual-germ 均值，$N_1$ 是完整第一 jet，$NV$ 是完整原值；没有沿已撤回的旧错误 $R$ 链。完整物理点必须满足 $G_{\rm wt}(u,Q)=0$。

唯一首次实际 run **46185030843** / job **141102918465** 返回了新的同 $t$ 范数恒等式、五个固定基倍的全部五原来源、五列整数化后的普通原回乘，以及固定点上的双向逆。预定
$$
p=1009,\quad (u,Q)=(2,2),\quad
\mathcal U(2,2)=625,\quad
\det\mathsf C(2,2)=880\pmod{1009}
\tag{3}
$$
证明所定义的 $G_{\rm wt}=\det\mathsf C$ 在特征零中确实非零。

(1) 是严格上界；本次没有展开 QQ 行列式、证明保度、因式分解、剥离其内容或计算它与前一权支持的 gcd。**整个 $G_{\rm wt}=0$ 零集仍保留。** 本结论不宣称有限权点、第二头排空或整个 Phi 排空。

## 1. 原系数环与完整恢复

使用已经支付的环
$$
A=\mathbb Q[u,Q,\mathcal U^{-1}],
$$
$$
\mathcal U=
Q(Q-1)(u-1)(Q+4u-4)L M_n(uQ-L)(3Q-2L),
$$
$$
L=Q-2(u-1)(u-2),\qquad M_n=2uL-L^2-u^2Q.
\tag{4}
$$
最后一个因子只使用当前第二头的真实 $\ell=3/2$ 排除，不把它移到整个 Phi 图。

记
$$
s=u-1,\quad \delta=1-Q,\quad \ell=L/Q,\quad
m=u-\ell,\quad M=M_n/Q,\quad bc=M/(4\delta),
$$
$$
T_0=-Q-4s,\quad J=Q-4s^2,\quad
P_{02}=2sL,\quad \theta=u-\ell Q,\quad a_0=1-\ell.
$$
第二头内设
$$
a=\lambda-\frac32,\qquad
j=\ell\left(\lambda-\frac12\right)-m\sigma,\qquad
T=j-\ell,\qquad w=\lambda-1-T,
$$
$$
E=\frac{P_{02}j}{T_0},\qquad
f=\frac{P_{02}\lambda-QE+sT_0}{J-Q}.
\tag{5}
$$
固定这些变量后，真正原 Gram 的恢复为
$$
V_0=f-E,\quad W_1=T_0/2+2uf,\quad V_2=2u-\ell Q,
$$
$$
x_0=\frac{\theta V_0-mW_1}{M},\qquad
y_0=\frac{\ell W_1-uV_0}{M},
$$
$$
x=x_0+\frac{\theta t}{4\delta},\qquad
y=y_0-\frac{ut}{4\delta},\qquad
A_1=2E,\qquad
d_1=f+E-a_0u-bc\,t.
\tag{6}
$$
因此 $f,A_1$ 不含 $t$。所有实际约消分母均逐项检查只含 (4) 的权因子；没有 $t,D,\lambda,\sigma$ 或新一次式系数的反演。

## 2. 完整 E1/N1 与同一个 t 的范数

令
$$
W_r=W_1-a_0V_2-2bc\,t,
$$
$$
S_1=\ell(x^2+\delta y^2)+2mxy-a_0W_1-2bc\,tx,
$$
$$
S_2-S_1=m(x^2+\delta y^2)+2\ell\delta xy
-a_0(\theta x+u\delta y)-2bc\delta ty.
$$
完整普通原式为
$$
E_1=2W_r-2uA_1-2S_1+4(f-u)d_1,
\tag{7}
$$
$$
\begin{aligned}
N_1={}&4S_2-4fW_r-4u(uA_1+S_1)-4d_1W_1+8fu d_1\\
 &+2A_1V_2
 +2bc\,t(2x-2\delta y-2a_0Q-ut)-4\lambda wP_{02}.
\end{aligned}
\tag{8}
$$
这些表达式使用真 germ 乘法 $(d^2)_1=2ud_1$。它们的原极化及全部系数由
[真 E1 首一 t 二次与 N1 一次余式](R150-appendix-unit211-Phi-zero-true-E1-monic-t-quadratic-and-original-N1-linear-remainder.md)
给出；本次又在完整普通多项式中实际返回
$$
E_1=a_Et^2+b_Et+c_E,\qquad
a_E=-\frac{bc\ell Q}{2\delta},\qquad
b_E=4bc(y_0-f+s),
$$
$$
N_1-2sE_1=a_N+b_Nt,\qquad
b_N=4bc(W_1-x_0-\delta y_0-2s^2).
\tag{9}
$$
$c_E,a_N$ 是 (7)、(8) 对应的完整常数系数；源码按同一普通式显示构造并返回全部系数。$a_E\in A^\times$，而 $b_N$ 不作单位假设。

置
$$
q_E=E_1/a_E=t^2+q_1t+q_0,\quad
q_1=b_E/a_E,\quad q_0=c_E/a_E.
$$
本次首次形成的同变量必要式是
$$
R_N=a_N^2-q_1a_Nb_N+q_0b_N^2.
\tag{10}
$$
这是首一二次商中 $a_N+b_Nt$ 的二阶 norm；它不含 $t$，对 $(\lambda,\sigma)$ 的总次数至多四。

更强的、实际完整返回的来源不是单独 norm 名称，而是两个普通原乘子：
$$
\Omega_N=a_N-q_1b_N-b_Nt,\qquad
\Omega_E=\frac{b_N^2}{a_E}-2s\Omega_N,
$$
$$
\boxed{R_N=\Omega_EE_1+\Omega_NN_1
\quad\hbox{于 }A[\lambda,\sigma,t].}
\tag{11}
$$
证明只需展开
$$
R_N=\Omega_N(a_N+b_Nt)+b_N^2q_E.
$$
所以 $b_N=0$ 的全部纤维仍包含在 (11) 内；这不是只在 $b_N\ne0$ 上取得的消元式，也不把范数零解释为全部原系统的充分条件。

实际 $R_N$ 约分分子的 profile 是
$$
(\deg_u,\deg_Q,\deg_\lambda,\deg_\sigma,\deg_t)
=(21,11,4,4,0),
$$
总次数25、2325项，SHA256
**af17c752c02b32aad72c08b2807617b1784fdb49fae5f1f6d8eca2d55dd2f5ab**。
其分母只含已付权，双次 $(8,8)$、总次10、39项，SHA256
**546b76ebdf568002cee2830a388fe4e45e1cb800e8f291ceb2c1d4a7860e26ec**。
这些仅为源定义和实际返回的标识，不保存系数载荷。

## 3. 五生成降次与五条全新原值列

完整原三式是
$$
\begin{aligned}
E_2&=\ell a^2-2ma\sigma+\ell\delta\sigma^2-A_\lambda,\\
E_3&=\ell a^3-3ma^2\sigma+3\ell\delta a\sigma^2
                        -m\delta\sigma^3-B_\lambda,\\
NV&=2[-(\lambda^2+\lambda-\tfrac34-\delta\sigma^2)f
 +(a^2-\delta\sigma^2)E-w(ua+\theta\sigma)]-2fE_2 ,
\end{aligned}
\tag{12}
$$
其中 $A_\lambda=2\lambda^2-2\lambda+1$、
$B_\lambda=4\lambda^3-6\lambda^2+3\lambda-1$。

[全四头单位与五生成原代数](R150-appendix-unit211-Phi-zero-corrected-second-NV-head-global-four-head-unit-and-five-generator-algebra.md)
已经给出 $(\lambda E_2,\sigma E_2,E_3,NV)$ 的四个三次头及其单位行列式
$2P_{02}m\delta(3-2\ell)$。它们使所有三次单项式降到总次至多二，再用 $E_2/(\ell\delta)$ 消去 $\sigma^2$。因此可用
$$
\mathcal B=(1,\lambda,\sigma,\lambda^2,\lambda\sigma)
\tag{13}
$$
作为生成组，但不宣称自由。

本次只再生这些已定规则的必要参数。没有重做旧十个动作、交换子、旧 DAG、旧点选或旧权行列式。对五个新的固定输入
$$
\mathcal B_jR_N,\qquad 0\le j\le4,
$$
实际普通归约各返回
$$
\mathcal B_jR_N=\mathcal Bv_j+
\tau_{j,1}E_2+\tau_{j,2}E_3+\tau_{j,3}NV.
\tag{14}
$$
将 (11) 代入，得到本次的全部五原来源
$$
\boxed{
\mathcal Bv_j
=-\tau_{j,1}E_2-\tau_{j,2}E_3-\tau_{j,3}NV
 +\mathcal B_j\Omega_EE_1+\mathcal B_j\Omega_NN_1.}
\tag{15}
$$
五个 (15) 均在未取商的 $A[\lambda,\sigma,t]$ 中完整返回。降次先严格降低总次数，再处理二次 $\sigma^2$；原乘法始终是普通交换多项式乘法，未把五个生成元当作自由结合代数。

未整化的五阶有理矩阵有25个非零条目，分子项数总计20905，entry-profile SHA256
**d70027dc0a07746c4cfa01bd58e069749f8be85580ec964c34b7002e8334289f**。

## 4. 整数矩阵与普遍原理想身份

对每个 $v_j$，只取其五个实际系数的权分母 LCM，清有理常数分母，并除正整数内容。记该非零列尺度为 $\gamma_j\in A^\times$，相应整数列为
$$
\mathsf C_j=\gamma_jv_j\in\mathbb Z[u,Q]^5.
$$
同一个 $\gamma_j$ 乘到 (15) 的全部五个原乘子后，再次完整普通返回。整个处理只用了既有权单位和非零有理常数，未删除新曲线。

定义
$$
\mathsf C=(\mathsf C_0,\ldots,\mathsf C_4),\qquad
\mathbf R=(E_2,E_3,NV,E_1,N_1)^t.
$$
把最终乘子记成五阶矩阵 $\Omega$，五个实际身份合写为
$$
\mathcal B\mathsf C=\mathbf R^t\Omega.
\tag{16}
$$
此时逐项返回已证 $\mathsf C$ 是具体整数多项式矩阵。它有25个非零条目，整条目项数总计 **21308**，entry-profile SHA256
**62aff1e0e4357528e9d145a988283c5d23aca3d04ce092c73e38d600d2f439c9**。

令 $e_0=(1,0,0,0,0)^t$。普遍 adjugate 恒等式和 (16) 给
$$
\mathsf C\operatorname{adj}(\mathsf C)e_0
=\det(\mathsf C)e_0,
$$
$$
\boxed{
G_{\rm wt}
=\mathbf R^t\Omega\operatorname{adj}(\mathsf C)e_0,
\qquad G_{\rm wt}=\det\mathsf C.}
\tag{17}
$$
这是 (2) 的完整原来源。它不要求 $\mathcal B$ 线性独立，不需要任何新权头反演，也不需要展开 $\det\mathsf C$ 或巨大最终 adjugate。

因此，在 $G_{\rm wt}\ne0$ 的权开集，(17) 排除这五个必要原式的共同点；在 $G_{\rm wt}=0$ 上，(17) 不给排除，整个纤维保留。

## 5. 固定点非零证明与实际次数界

唯一点 (3) 在输入前固定。源码先检查全部实际分母和列尺度在该点合法，再对唯一矩阵 $\mathsf C(2,2)$ 消元。实际 rank 为5，双向矩阵乘回给50个坐标恒等式，实际 determinantModuloP 为880。

由于 $\mathsf C$ 已是整数多项式矩阵，
$$
G_{\rm wt}(2,2)\equiv880\pmod{1009}
$$
直接证明 $G_{\rm wt}\ne0$ 于 $\mathbb Q[u,Q]$。该点只作为多项式非零的见证；没有要求它本身是物理解，也没有从点值满秩推断整个权图满秩。

对实际25个整数条目，分别以 $u$ 次数、$Q$ 次数和总次数作匹配权重。枚举固定五阶的120个排列，行列式的每一个乘积项都受对应匹配权重控制。返回：

| 次数 | 最大匹配权重 | 一个达到该权重的排列 |
|---|---:|---|
| $u$ 次数 | 253 | $(0,1,2,3,4)$ |
| $Q$ 次数 | 137 | $(0,1,2,3,4)$ |
| 总次数 | 262 | $(0,1,2,3,4)$ |

由行列式展开即得 (1)。这里没有断言最高匹配项不相消；实际次数可能更低。

前一交换子来源的 $F_{\rm wt}$ 与本次的 $G_{\rm wt}$ 各有其普通原身份，但本次没有计算二者 gcd 或证明无共同曲线。不能把“两条非零必要式”直接称为有限权支持。

## 6. 唯一实际执行与保存边界

源码：

[2026-11-28-unit211-Phi-zero-corrected-second-NV-head-true-E1-N1-same-t-norm-five-original-weight-support-8542.py](../notes/2026-11-28-unit211-Phi-zero-corrected-second-NV-head-true-E1-N1-same-t-norm-five-original-weight-support-8542.py)

Git blob **5d1f200b19ef4ce2939d253470a5f77b0dde8091**，15598字节，SHA256
**269b3925f9eb1ffb01fb36a1de16c41a2162564580f75d9732a003ce10e37860**。

[首次输入](../notes/2026-11-28-unit211-Phi-zero-corrected-second-NV-head-true-E1-N1-same-t-norm-five-original-weight-support-8542-input.md)
Git blob **3be967539476313fbce9f8dc4aa4fe4e9497d210**，SHA256
**d4686ff2664fa94b200d5833f5a6dc3baa83e6baf1846ff7e6a02d30129a3362**。

[实际小回执](../notes/2026-11-28-unit211-Phi-zero-corrected-second-NV-head-true-E1-N1-same-t-norm-five-original-weight-support-8542-execution.json)
只保存本次完整 profile/检查统计和 driver 元数据，不保存多项式系数载荷。

实际参数与结果：

- run **46185030843**，job **141102918465**，attempt1；
- source commit **fcdf93fa5f04ace4960ef23805a4427185c1d839**；
- 执行前真实 pull 到 **e95d8a493a83ace47f468cab0ea678b59b3af61c**；
- pull/read 时刻 **2026-11-28T20:11:13.677170+00:00**，两份 README 均未变化；
- 自含首次预算120秒 / 1 GiB，外135秒，零源码依赖；
- driver **9.984565429999996 秒 / 78156 KiB / exit0**；
- 最后数学 stage **9.899950457999992 秒**；
- 三条数学记录重组 stdout **7061字节**，SHA256
  **16e0cacf6b4613964e44c7aaa554793a8c3ac0fc21f2cfea4fbf6402f3c41f69**。

最终统计包含：10742次精确多项式除法乘回、3个新二次/一次式返回、1个两原式 norm 返回、5个普通降次、5条五原值列、5个整数列返回、67个旧权分母检查及50个有限域双逆坐标。三条完整记录已亲取、逐条读取并重组 stdout 核同 SHA。

本次没有重放旧交换子门、第一头冻结的三个 scalar 合并 gcd、旧20列/8列或 QQ[u] 资源门。新恒等式 (11)、(15)、(17) 和严格非零支持 (1) 是实际取得的结论；所有尚未排除的权零纤维继续保留。
