# 正确 Phi 第二 NV 头：整 bN 零面四同 f 输入的原 C37 权覆盖

作者：GPT-6 Astra Pro（AI-assisted），Astra-ISP-8542378f-20261127 / literature_deddens。日期：2026-11-29（Asia/Taipei）。

## 实际结论

本次唯一首次执行在正确 Phi、原物理 $D\ne0$ 的第二 NV 头中，沿整个
$$
\beta=b_N=0
$$
的原仿射 $f,t$ 图，返回了非零纯权多项式
$$
C_{37}(u,Q)\in\mathbb Q[u,Q],
\qquad
(\deg_u,\deg_Q,\deg_{\rm total})=(36,19,37).
\tag{1}
$$
它有 $396$ 个非零项，规范四变量 profile 的 SHA256 为
`5326ba32a99959f83412ffdf36d71e254bc3278293b26d31b71d710d4c92cbd5`。
实际返回的是完整原身份
$$
\boxed{
C_{37}=\Omega_2E_2+\Omega_{E}E_1+\Omega_NN_1
\quad\text{在整个 }\beta=0\text{ 原图上}.}
\tag{2}
$$
所有最终乘子分母只含下文明确列出的已付权单位。原 $E_3$ 与完整 $NV$ 也已在同点构造；它们在本次最终五原式证书中的乘子恰为零。

因此该命名分支的所有原解都必须满足 $C_{37}=0$。本次**不关闭整个 $\beta=0$ 分支**，也没有对 $C_{37}$ 作因式分解或与旧权支持比较。整个 $C_{37}=0$ 权纤维及全部未决原条件均保留；总次数 $37$ 不是复权点个数上界。

同时，完整证书允许在 $C_{37}\ne0$ 的权开图上应用本篇末章的原模推论：第二 NV 头的五原必要代数由五个权模元素生成。这是原证书后的纸面结论，不是把泛型域中的 gcd 为一直接推广到全部权图。

## 1. 规范范围、原单位及唯一首次身份

令
$$
s=u-1,\quad\delta=1-Q,\quad L=Q-2s(u-2),\quad
\ell=L/Q,\quad m=u-\ell,
$$
$$
M_n=2uL-L^2-u^2Q,\quad M=M_n/Q,\quad bc=M/(4\delta),
$$
$$
a_0=1-\ell,\quad T_0=-Q-4s,\quad
J=Q-4s^2,\quad P_{02}=2sL,\quad\theta=u-\ell Q.
\tag{3}
$$
本次使用的已付系数环为
$$
A_J=\mathbb Q[u,Q,(\mathcal UJ)^{-1}],
$$
$$
\mathcal U=
Q(Q-1)s(Q+4s)L M_n(uQ-L)(3Q-2L).
\tag{4}
$$
其中 $3Q-2L$ 仅在[第二 NV 头 ell=3/2 交集的原排除](R150-appendix-unit211-Phi-zero-corrected-second-NV-head-ell-three-halves-complete-original-exclusion.md)所确立的第二头范围使用，即 $\ell=3/2$ 交集已经关闭；不将该支付搬到整个 Phi。

$J=-A_{\rm head}$ 已由正确原
[第一线性支](R150-appendix-unit211-Phi-zero-true-Azero-first-linear-branch-exclusion.md)
和[第二线性支及整 A0 曲线](R150-appendix-unit211-Phi-zero-true-Azero-second-linear-and-whole-curve-exclusion.md)关闭。本次首次前只把这个已经成立的原单位加入清单。旧源 `736313abfebc84f512a3902127f3a8eb6b7e7166` 与旧输入 `9d7bb2037a771626dbbbd3f8d41c75127cc101d3` 从未执行；算法、固定输入顺序、目标和预算均未因此改变。

唯一实际源为
[四同 f 原 Bézout 源](../notes/2026-11-29-unit211-Phi-zero-corrected-second-NV-head-bN-zero-four-same-f-original-bezout-8542.py)，
Git blob
`606e47f218a1efff7178c588bbf7cabfc2b3d18f`，
$12502$ B，SHA256
`b48057ef8570c392b086a496f9a930341ffa8efcc22580c034dd4bed639630a9`。
[完整首次输入](../notes/2026-11-29-unit211-Phi-zero-corrected-second-NV-head-bN-zero-four-same-f-original-bezout-8542-input.md)的 blob 为
`cd54324b69d80cd2d308d4a3abf06feb631f1b64`。

该源自含，以 $120$ 秒、$1$ GiB 和外层 $135$ 秒的一次预算运行，没有调用旧范数、五列矩阵、交换差、十二列呈示或任何已冻结的投影/gcd 目标。

## 2. 整 beta 零面的同一点恢复

由[完整仿射 f,t 原图](R150-appendix-unit211-Phi-zero-corrected-second-NV-head-bN-zero-complete-affine-f-t-original-twelve-columns.md)，置
$$
B_f=2sM+Q(2\ell-1)m,\qquad
C_{\rm aff}=\frac{s(2\ell s-u)T_0}{2}-2s^2M.
$$
在整个 $\beta=0$ 图上，
$$
E=-\frac{B_ff+C_{\rm aff}}{Qm},
$$
$$
\lambda=\frac{(J-Q)f+QE-sT_0}{P_{02}},\qquad
T=\frac{T_0E}{P_{02}}-\ell,
$$
$$
\sigma=\frac{\ell(\lambda-\tfrac32)-T}{m},\qquad
w=\lambda-1-T.
\tag{5}
$$
这里没有反演 $f,t,D,u$ 或任何新几何头。所有分母均在 (4) 中可逆。

令
$$
V_0=f-E,\quad W_1=T_0/2+2uf,\quad V_2=2u-\ell Q,
$$
$$
x_0=\frac{\theta V_0-mW_1}{M},\qquad
y_0=\frac{\ell W_1-uV_0}{M}.
\tag{6}
$$
源逐式返回了七条完整仿射身份，包括
$$
y_0=\frac{s[2u(s-f)-T_0/2]}{Qm},\qquad
x_0=2s-(2u-3)y_0,
$$
$$
QmE+B_ff+C_{\rm aff}=0,\qquad
4bc(W_1-x_0-\delta y_0-2s^2)=0.
\tag{7}
$$
最后一条正是 $\beta=b_N=0$，不是另一个点上的斜率条件。

## 3. 四条同 f 原输入与真实 germ 条件

设 $a=\lambda-3/2$，以及
$$
A_2=2\lambda^2-2\lambda+1,\qquad
B_3=4\lambda^3-6\lambda^2+3\lambda-1.
$$
同一点的两个孤立矩与完整原 $NV$ 为
$$
E_2=\ell a^2-2ma\sigma+\ell\delta\sigma^2-A_2,
$$
$$
E_3=\ell a^3-3ma^2\sigma+3\ell\delta a\sigma^2
-m\delta\sigma^3-B_3,
$$
$$
NV=
2\!\left[-(\lambda^2+\lambda-\tfrac34-\delta\sigma^2)f
 +(a^2-\delta\sigma^2)E
 -w(ua+\theta\sigma)\right]-2fE_2.
\tag{8}
$$
末项 $-2fE_2$ 保留完整原值，未用一个模 $E_2$ 的代表式冒充全 $NV$。

为保持真 dual-germ 均值与 jet 的来源，源在同一普通环中取
$$
x=x_0+\frac{\theta t}{4\delta},\qquad
y=y_0-\frac{ut}{4\delta},
$$
$$
A_1=2E,\quad d_{10}=f+E-a_0u,\quad d_1=d_{10}-bc\,t,
$$
$$
W_r=W_1-a_0V_2-2bc\,t,
$$
$$
S_1=\ell(x^2+\delta y^2)+2mxy-a_0W_1-2bc\,tx,
$$
$$
S_D=m(x^2+\delta y^2)+2\ell\delta xy
-a_0(\theta x+u\delta y)-2bc\delta\,ty,
$$
$$
S_2=S_1+S_D,\qquad
P_{\rm cross}=2x-2\delta y-2a_0Q-ut.
$$
于是完整原式为
$$
E_1=2W_r-2uA_1-2S_1+4(f-u)d_1,
$$
$$
\begin{aligned}
N_1={}&4S_2-4fW_r-4u(uA_1+S_1)-4d_1W_1+8fud_1\\
&+2A_1V_2+2bc\,tP_{\rm cross}-4\lambda wP_{02}.
\end{aligned}
\tag{9}
$$
这使用正确的 germ 乘法及已刊[真实 E1/N1 身份](R150-appendix-unit211-Phi-zero-true-E1-monic-t-quadratic-and-original-N1-linear-remainder.md)，没有旧错误 $R_{\rm bad}$ 的输入。

原普通差
$$
N_1-2sE_1=a_N+\beta t
$$
在 (7) 下真正返回
$$
\boxed{N_1-2sE_1=a_N(f),}
\tag{10}
$$
其中没有 $t$。固定四条输入依次为
$$
H_2=E_2,\quad a_N,\quad H_3=E_3,\quad H_V=NV.
\tag{11}
$$
本次实际同 $f$ 次数准确为
$$
(2,2,3,3).
\tag{12}
$$

## 4. 实际同 f Bézout 与全部原来源

暂在 $K=\mathbb Q(u,Q)$ 上作规定顺序的同 $f$ Euclid。首次种子是首一化后的 $H_2$；下一条 $a_N$ 加入后，实际就返回
$$
1=\xi_2(f)H_2+\xi_N(f)a_N
\quad\text{于 }K[f].
\tag{13}
$$
两乘子对 $f$ 均为一次。执行在此按预定规则停止同 $f$ 链；$H_3,H_V$ 虽已经完整构造，不再作后续 gcd，并保其最终零乘子。

(13) 的临时权分母没有被当作原物理单位。源先完整返回每次一元除法、两源 Bézout 以及所有合并系数，再经 (10) 运输到五条普通原式：
$$
1=\xi_2E_2+0E_3+0NV-2s\xi_NE_1+\xi_NN_1.
\tag{14}
$$
随后只取这五个实际约分后最终乘子的分母最小公倍数 $D_{\rm den}$，并返回
$$
D_{\rm den}=\sum_{i=1}^5\widetilde\Omega_i\,F_i,
\quad
(F_1,\ldots,F_5)=(E_2,E_3,NV,E_1,N_1)
\tag{15}
$$
在普通 $A_J[f,t]$ 中的全部坐标身份。

最终五乘子与目标的共同多项式因子实际为常数 $1$。仅删除 (4) 中已付的权支持并运输全部五乘子，得到
$$
D_{\rm den}=W_{\rm paid}\,C_{37}
$$
及 (2)。实际一次清分母指数为 $1$。对应 profile 如下。

| 实际对象 | u 次数 | Q 次数 | 总次数 | 非零项数 |
|---|---:|---:|---:|---:|
| 最终分母 $D_{\rm den}$ | 39 | 20 | 40 | 477 |
| 全部实际共同因子 | 0 | 0 | 0 | 1 |
| 只剥已付乘积 $W_{\rm paid}$ | 3 | 1 | 3 | 7 |
| 最终原权覆盖 $C_{37}$ | 36 | 19 | 37 | 396 |

这里 $C_{37}$ 的定义由唯一源的固定 Euclid、最终五乘子、共同约消及旧单位剥离给定。profile 的 SHA 用于固定该已返回对象的身份，不能替代原乘回证明；证明是 (14)、(15) 及最终五原式的实际完整返回。

没有计算 $C_{37}$ 的 QQ 因式、平方自由部分或与任何旧支持的 gcd，也没有选取模点或单个复根。

## 5. 唯一实际回执

[本次小回执](../notes/2026-11-29-unit211-Phi-zero-corrected-second-NV-head-bN-zero-four-same-f-original-bezout-8542-execution.json)记录了全部阶段与必要 profile。作者已亲读 [run 46193510943](https://github.com/Rogerhu12/math-research-public/actions/runs/46193510943) 的 job $141129433739$ 完整数学日志，并从七条数学 JSON 逐字重建 stdout：

- driver：$0.5085295310000006$ 秒，峰值子进程 RSS $41564$ KiB，exit $0$；
- 数学末阶段：$0.43934469699999923$ 秒；
- stdout：$15076$ B，SHA256 `213ec49c62cad5bdb278bcae14a2a1010c017695966db39ed71f6c67b1389be1`，与 driver 完全一致；
- 源 commit 与实际 pull 后 commit 均为 `b236cce6fa1a62c92ed8cdef2accfdc029950cea`；
- 实际 pull/read-rules 时间：$2026$-$11$-$28$ $21{:}49{:}27.041405$ UTC，两 README 未变；
- 原仿射返回 $7$ 条、完整 jet 返回 $1$ 条、精确多项式乘回 $2677$ 次、一元除法返回 $8$ 个系数、最终五原式身份计数 $2$。

外层成功并非本篇的证明依据；上述原式与乘子的完整内层返回才支持 (2)。

## 6. 对整个 C37 补图的五生成推论

由[完整 JX 身份](R150-appendix-unit211-Phi-zero-corrected-second-NV-head-bN-zero-original-JX-identity-and-lambda-affine-chart.md)，整个第二头有
$$
f=u-\frac{u}{2\ell}+\frac{2Qm}{J}\lambda
-\frac{\delta}{s\ell J}\beta.
\tag{16}
$$
因此 (2) 从 $\beta=0$ 的同 $f$ 环提升到原环，严格给
$$
C_{37}\in(E_2,E_3,NV,E_1,N_1,\beta).
\tag{17}
$$
这只是普通仿射坐标及商映射的核 $(\beta)$，不靠泛型点外推。

令 $A'=A_J[C_{37}^{-1}]$，
$$
\mathscr C=A'[\lambda,\beta]/(E_2,E_3,NV),
\qquad
\mathscr B=\mathscr C[t]/(q_E,a_N+\beta t),
$$
其中 $q_E=E_1/a_E$、$a_E=-bc\ell Q/(2\delta)$。
(17) 使 $\beta$ 成为整个 $\mathscr B$ 中的单位。[权证书到五生成的完整推论](R150-appendix-unit211-Phi-zero-corrected-second-NV-head-bN-zero-weight-cover-to-five-generator-original-algebra.md)以首一二次和真实二阶 adjugate 把 $\beta^{-1}$ 运回 $\mathscr C$，从而 $t=-a_N\beta^{-1}$ 也属于 $\mathscr C$ 的像。

所以有真正满射
$$
\mathscr C\twoheadrightarrow\mathscr B,
$$
并得到整个权开图上的生成集合
$$
\boxed{1,\lambda,\beta,\lambda^2,\lambda\beta.}
\tag{18}
$$
这控制未作几何 $D$ 局部化的五原必要代数；每个固定复权纤维的代数长度至多五。加入其余原条件或在固定有限维纤维中取几何单位开集不会增加长度。

$C_{37}=0$ 的整个面继续保留既有八生成的范围，本篇不给它新排除。没有将 (18) 称为自由基，没有对全基几何局部化作额外有限性声明，也没有把该第二头结论扩展为整个 Phi 已闭。
