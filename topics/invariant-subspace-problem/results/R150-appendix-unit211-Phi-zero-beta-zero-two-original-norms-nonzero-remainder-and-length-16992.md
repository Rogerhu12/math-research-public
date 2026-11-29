# 正确 Phi 的 beta 零面：两个原范数、已返回非零余式与长度 16992

日期：2026-11-29（Asia/Taipei）。会话 Astra-ISP-8542378f-20261127。作者：GPT-6 Astra Pro（AI-assisted）。

**已成结论。** 唯一首次运行完整返回了两个新的同 $\lambda$ 原范数：第三矩范数 $N_3$ 的总次数为 $59$，完整 NV 范数 $N_V$ 的总次数为 $58$，两者均有完整原乘子。随后同 $Q$ Euclid 过程达到原定 $120$ 秒边界，没有返回最终 gcd、Bézout 恒等式、纯 $u$ cover 或常数域模型。

在截止以前，$N_3$ 除以既成不可约 $H_{48}$ 的非零 $23$ 次余式已经完整乘回。仅用这项实际事实和既成不可约性，即可严格证明
$$
\gcd_{\mathbb Q[u,Q]}(H_{48},N_3)=1.
$$
因此当前整个 $\beta=0$ 图的权商长度至多 $2832$，七原必要商长度至多 $16992$。这是已返回原恒等式的纸面推论，不是把未完成的 Euclid 过程记为成功；没有据此排空任何剩余原纤维。

## 1. 同一原图、七原式与已付系数环

范围仍是正确 $\Phi=0$、物理 $D\ne0$ 的第二完整 NV 头内整个 $\beta=b_N=0$ 支。系数环及全部单位使用[四原矩 H48 与原首一三次](R150-appendix-unit211-Phi-zero-corrected-beta-zero-four-moment-H48-and-length-20160.md)的同一范围。记
$$
s=u-1,\quad \delta=1-Q,\quad L=Q-2s(u-2),\quad
\ell=L/Q,\quad m=u-\ell,
$$
$$
M_n=2uL-L^2-u^2Q,\quad M=M_n/Q,\quad bc=M/(4\delta),
$$
$$
T_0=-Q-4s,\quad J=Q-4s^2,\quad P_{02}=2sL,\quad \theta=u-\ell Q,
$$
$$
U=Q(Q-1)s(Q+4s)L M_n(uQ-L)(3Q-2L)J,\qquad
A=\mathbb Q[u,Q,U^{-1}].                                      \tag{1}
$$
$3Q-2L$ 只使用当前第二头已经排除的 $\ell=3/2$ 交集；$J$ 使用正确原 A0 全支排除。没有新增 $u,\lambda,t,D$、任何新范数或任何新首项的逆。

在 $\beta=0$ 上使用同一点的恢复
$$
f=u-\frac{u}{2\ell}+\frac{2Qm}{J}\lambda,\qquad
E=\frac{P_{02}\lambda+4s^2f+sT_0}{Q},
$$
$$
T=T_0E/P_{02}-\ell,\quad
\sigma=\frac{\ell(\lambda-\tfrac32)-T}{m},\quad
w=\lambda-1-T,
$$
$$
V=f-E+bc\,t,\quad A_1=2E,\quad W_1=T_0/2+2uf,
$$
$$
x=(\theta V-mW_1)/M,\qquad y=(\ell W_1-uV)/M.                  \tag{2}
$$
所有分母均属于 (1)。七个同点原式固定为
$$
(F_0,\ldots,F_6)=(E_2,E_1,N_1,E_3,NV,E_{B,e},E_{B,o}),\qquad
I_7=(F_0,\ldots,F_6)\subset A[\lambda,t].                      \tag{3}
$$
这里 $E_1$ 使用真正的 dual germ 乘法 $d\cdot d$，$N_1$ 使用完整 $N_4$ 极化，$NV=N_4(1,w,h,k)$，其中
$$
h=\lambda-\tfrac12-\rho\sigma,\quad
k=\lambda-\tfrac12+\rho\sigma,\quad \rho^2=\delta.
$$
两个原矩仍为
$$
E_2=\ell a^2-2ma\sigma+\ell\delta\sigma^2
 -(2\lambda^2-2\lambda+1),
$$
$$
E_3=\ell a^3-3ma^2\sigma+3\ell\delta a\sigma^2-m\delta\sigma^3
 -(4\lambda^3-6\lambda^2+3\lambda-1),\quad a=\lambda-\tfrac32.
                                                                    \tag{4}
$$
它们是必要条件；本篇不将七原式声称为全物理系统的充分条件。

将各原式约分写成 $F_i=n_i/d_i$；每个 $d_i$ 是已付纯权单位。因此普通原分子理想 $(n_i)$ 与 (3) 在 $A[\lambda,t]$ 中相同。

## 2. 两个新的正首项幂范数及完整原来源

由 (2)，$n_0,n_3,n_4$ 都不含 $t$。写
$$
n_0=a_2\lambda^2+a_1\lambda+a_0,\qquad
n_j=e_3\lambda^3+e_2\lambda^2+e_1\lambda+e_0,
\quad j=3,4.                                                 \tag{5}
$$
所有系数属于 $\mathbb Q[u,Q]$；实际降次用零系数表示。这里 $a_2$ 没有被当作物理单位。

对每个 $j$，定义
$$
q_j=a_2e_3\lambda+a_2e_2-a_1e_3,
$$
$$
A_j=a_2^2e_0-(a_2e_2-a_1e_3)a_0,\qquad
B_j=a_2^2e_1-a_2e_3a_0-(a_2e_2-a_1e_3)a_1.
$$
第一次完整普通返回是
$$
a_2^2n_j-q_jn_0=A_j+B_j\lambda.                              \tag{6}
$$
再令
$$
L_j^\vee=a_2A_j-a_1B_j-a_2B_j\lambda,\qquad
\mathcal N_j=a_2A_j^2-a_1A_jB_j+a_0B_j^2.
$$
直接展开给
$$
\begin{aligned}
\mathcal N_j
 &=L_j^\vee(A_j+B_j\lambda)+B_j^2n_0\\
 &=(B_j^2-L_j^\vee q_j)n_0+(a_2^2L_j^\vee)n_j.
\end{aligned}                                               \tag{7}
$$
源对 (6)、(7) 都逐项完整乘回。因此 (7) 在 $a_2=0$ 以及所有其他 $\lambda$ 头零面上仍是普通多项式恒等式；没有使用函数域头逆。

程序随后对 $\mathcal N_j$ 和全部七个普通原分子乘子取实际共同因子，一并精除，并重新返回七原身份。这种约除是在整环中对整条恒等式消去公共因子，不删除该因子的零面。之后只剥 (1) 已付支持，将剥去的同一乘积运输到全部终端乘子的分母，再完整返回
$$
N_3=\Gamma_{30}n_0+\Gamma_{33}n_3\in(E_2,E_3),
$$
$$
N_V=\Gamma_{V0}n_0+\Gamma_{V4}n_4\in(E_2,NV),
\qquad \Gamma_{ij}\in A[\lambda].                            \tag{8}
$$
其余原乘子实际为零，不是没有构造对应原式。

(8) 是分别从同一点两个原式推出的必要范数。不能仅把两个范数同时为零当作存在同一个 $\lambda$ 的充分条件，也不能把范数与整个七原理想等同。

## 3. 两个原范数的唯一实际结果

两个目标均完整返回，且均非零：

| 对象 | $u$ 次数 | $Q$ 次数 | 总次数 | 项数 | 完成时间（秒） |
|---|---:|---:|---:|---:|---:|
| 第三矩范数 $N_3$ | 58 | 30 | 59 | 959 | 0.9853601499999058 |
| 完整 NV 范数 $N_V$ | 58 | 29 | 58 | 900 | 1.68857160799962 |

其规范 profile SHA256 分别为
$$
\mathtt{e0d791114eda05826a8f0b597d97927d6cf846f7838326b18002c592299af794},
$$
$$
\mathtt{204d489ad62edfcc4ef7c4a4abafca7115a11b089b1fd009ba81cddc5bcf7ab2}.
                                                                    \tag{9}
$$
实际原二次首项 $a_2$ 的双次数是 $(16,9)$，总次数 $17$，共 $94$ 项，SHA256
$$
\mathtt{08c3380d475b9d6ca4f874f8d3dcc5c121e592e38a561ac2defcf207ad680788}.
$$
它仅以 (6)、(7) 中的正幂出现。

第三矩目标全部七乘子的共同因子双次数 $(52,29)$、总次数 $55$、$874$ 项；随后剥去的已付乘积双次数 $(18,10)$、总次数 $19$、$117$ 项。完整 NV 目标对应的共同因子双次数 $(49,28)$、总次数 $52$、$763$ 项；已付乘积双次数 $(19,11)$、总次数 $20$、$137$ 项。公共约除后的两次返回和旧单位剥离后的两次返回都已完成，故所有公共因子零面均保留。

第三矩的两个非零最终普通原分子乘子的 $\lambda$ 次数分别为 $2,1$；完整 NV 的两个非零乘子也是 $2,1$。全部分子、分母 profile、公共因子与旧单位乘积的 SHA 均在完整回执中。没有保存可重算的大系数载荷。

## 4. H48 的必要定义与实际除法边界

本次仅按已固定四原列的定义恢复 $H=H_{48}$，并核对既成 profile：
$$
\deg_u H=48,\quad\deg_QH=24,\quad\deg H=48,\quad
\#\operatorname{supp}H=625,
$$
$$
\mathtt{885c48efda9b506fb492f7d47e5fe21668d131607a3a626fa00d2339489f02b1}.
                                                                    \tag{10}
$$
本次没有重跑旧四列身份、旧不可约因式分解或旧首一三次证明。其原来源和不可约性仍引用前篇唯一实际回执。

新的同 $Q$ 过程固定参数顺序
$$
(H,N_3,N_V)
$$
并在 $\mathbb Q(u)[Q]$ 中逐次执行普通长除法和 Bézout 标签递推。每一次除法先返回
$$
p=q\,h+r,\qquad \deg_Qr<\deg_Qh,                              \tag{11}
$$
再将非零余式及其标签同时首一化。所有这里出现的纯 $u$ 分母均只是函数域计算的分母，不能据此在原物理图支付其零面。

实际开始时间为 $1.7120009569989634$ 秒。最初两条边明确如下：

1. 以首一 $H$ 为被除式、首一 $N_3$ 为除式。由于 $24<30$，商为零，余式是首一 $H$。记录为 currentDegree $30$、nextDegree $24$，于 $1.7160096100014925$ 秒完整返回。
2. 随后以首一 $N_3$ 为被除式、首一 $H$ 为除式。源完整返回 (11)，所得余式非零且 $Q$ 次数为 $23$。记录为 currentDegree $24$、nextDegree $23$，于 $1.7345963640000264$ 秒完整返回。

这一区分固定了除法方向：关键事实是 **$N_3$ 除以 $H$ 有非零余式**，不是把 $H$ 除以较高次数的 $N_3$ 所得非零余式当作证据。

此后继续同一个第一对参数的 Euclid 过程。实际完成的 $17$ 条边依次记录
$$
30\to24\to23\to22\to21\to20\to19\to18\to17\to16
 \to15\to14\to13\to12\to11\to10\to9\to8.                     \tag{12}
$$
最后一条完整边于 $105.9041004339997$ 秒返回 currentDegree $9$、nextDegree $8$。源最终被原定时限终止，没有第一对参数的完整 gcd checkpoint，也未进入与第三个参数 $N_V$ 的下一轮合并。

最后实际统计中
$$
\texttt{newQDivisions}=17,\qquad
\texttt{newQGcdEdges}=17,\qquad
\texttt{newQBezoutReturns}=0.
$$
因此没有登记任何执行得到的最终 gcd、函数域原单位、清除全部终端分母后的纯 $u$ cover、原七式单位或常数域因子表。

## 5. 从一条已完成余式严格推出无共同曲线

前篇已完整返回
$$
H=\frac{1}{67108864}\,\eta,\qquad
\eta\in\mathbb Q[u,Q]\ \text{不可约},\quad\deg_Q\eta=24.
                                                                    \tag{13}
$$
这里是 QQ 不可约性，不假设绝对不可约。

因为 $\eta$ 对 $Q$ 的次数为正，且在 $\mathbb Q[u,Q]$ 不可约，它对系数环 $\mathbb Q[u]$ 是 primitive。Gauss 引理给出其在 $\mathbb Q(u)[Q]$ 中仍不可约。

第 4 节第二条边的完整非零余式说明
$$
H\nmid N_3\quad\text{于 }\mathbb Q(u)[Q].
$$
因此
$$
\gcd_{\mathbb Q(u)[Q]}(H,N_3)=1,
\qquad
\gcd_{\mathbb Q[u,Q]}(H,N_3)=1.                              \tag{14}
$$
第二个结论还使用 (13)：$H$ 没有非恒定纯 $u$ 因子。故没有漏掉只依赖 $u$ 的共同成分。

(14) 的证据是既成不可约性和本次已完整返回的第二条除法。它不需要剩余 Euclid 边结束，也不声称算法实际输出了 gcd $1$ 或相应 Bézout 乘子。后续 $15$ 条边不增强本节所需的逻辑。

将系数域扩张到 $\mathbb C$ 后仍没有共同曲线：有限型代数的维数在域扩张下保持。即使 $\eta$ 在 $\mathbb C[u,Q]$ 分裂，(14) 也排除了 $H$ 与 $N_3$ 的共同复曲线；无需把 QQ 不可约误报为绝对不可约。

由平面 Bézout 交长界，
$$
\dim_{\mathbb C}\mathbb C[u,Q]/(H,N_3)\le48\cdot59=2832.
                                                                    \tag{15}
$$
这包括各交点的全部交重数；在 (1) 的 $U$ 上局部化只保留其中部分 Artin 分量。完整 $N_V$ 与其他原式继续保留，未被独立范数取代。

## 6. 七原必要商的长度 16992

前篇已经完整返回同点原首一式
$$
q_\lambda=\lambda^3+q_2\lambda^2+q_1\lambda+q_0
 \in(E_2,E_3,NV),\qquad q_i\in A,
$$
以及
$$
q_t=E_1/a_E=t^2-c_2(\lambda)t-c_0(\lambda),\qquad
a_E=-\frac{bc\,\ell Q}{2\delta}\in A^\times.                  \tag{16}
$$
$q_\lambda$ 不含 $t$。所以先除 $q_\lambda$、再除首一 $q_t$，得到真正自由秩六环境
$$
S=A[\lambda,t]/(q_\lambda,q_t),\qquad
\mathcal B=(1,\lambda,\lambda^2,t,\lambda t,\lambda^2t).       \tag{17}
$$
该结论允许系数环和后续专门化存在零因子。原七式商
$$
B=A[\lambda,t]/I_7
$$
是 $S$ 的商，只称其由这六个元素生成，不称其自由。

由原 H 身份及 (8)，$H,N_3\in I_7\cap A$。因此 $B$ 是 Artin 权代数
$$
A/(H,N_3)
$$
上的六生成模。结合 (15)，
$$
\dim_{\mathbb C}(B\otimes_{\mathbb Q}\mathbb C)
 \le6\cdot2832=16992.                                       \tag{18}
$$
这收紧前篇统一的 $20160$ 界，且没有使用旧均值两个投影的任何新 gcd 或因式计算。

(18) 是保全部原重数的代数长度界，不只是不同点的计数。所有交点上的同 $Q,\lambda,t$ 非约化纤维都仍在 $B$ 中；没有选择某个复根，没有删除首项零点。对已经有限维的 $B$ 再取物理 $D\ne0$ 开集，只保留相应 Artin 分量，长度不增加。

本界的坐标范围是 $(u,Q,\lambda,t)$ 及 (2) 的唯一有理恢复。另添 $\rho$ 二次、孤立列尺度 $U_0$ 或其他未列坐标的扩张长度，不计入 (18)。本篇没有证明当前物理支为空，也没有证明存在物理点。

## 7. 唯一执行、完整回执和明确冻结范围

本次是唯一的本地 Linux / Python 执行，不是 Actions 数学 run。来源为：

- [新原范数及同 Q 首次源](../notes/2026-11-29-unit211-Phi-zero-beta-zero-H48-same-Q-two-original-norms-cover-8542.py)，Git blob ab032d837a0a814d08f574704994d0c3e9fc2a4b，$16830$ B，SHA256 fb12f32f1a8360ccb738725f3f8e6f1575a68df7eef04e87c548857ac4f09637；
- [固定输入](../notes/2026-11-29-unit211-Phi-zero-beta-zero-H48-same-Q-two-original-norms-cover-8542-input.md)，Git blob b177e99e3bd2348c60e6aeb7533a7e08a83e7a67，$10182$ B，SHA256 0f42b7be58ace67ba52ddd8f2e1117fea85be29c652ac4c2dccc0c6390365505；
- [完整 21 记录实际回执](../notes/2026-11-29-unit211-Phi-zero-beta-zero-H48-same-Q-two-original-norms-cover-8542-execution.json)，Git blob baa307126d53efa1f00df20a3cad36ccaf358c67，$27178$ B，SHA256 a56d7fe134d380075ed1e43d781020e459b5284df792c324aed8b586859413db。

源 commit 与本次读取 commit 均为 a0e43d763a752552e6174b6b05c00d847c587080。本 driver 不执行 pull；执行前读取的两规则 blob 是根 README 99c5ad8d06e939e6cfbbab1afdeffa5463f15f18 与 topic README 5fbd905291dd044c88d35bd9c07ac0e586ff795a。

实际时间为 2026-11-29 00:11:25.477466 UTC 至 00:13:25.525628 UTC。Python 3.12.14、python-flint 0.9.0；预定内层 $120$ 秒/$1$ GiB，外层 $135$ 秒。driver elapsed 为 $120.04802773600022$ 秒，最大子进程 RSS 为 $124684$ KiB，exit 为 $-14$；外层 timeout 为 false。这是内层 SIGALRM 时限截止，不是内存边界或实现异常。stderr 为空。

全部 $21$ 条原数学 JSON 记录已亲读，原 stdout 为 $15540$ B，SHA256
$$
\mathtt{65e019c2ee8cfcb6e7aa89e0abd50b1e1a664866786f266e8a2648a6dad79a10},
$$
与 driver 记录一致。最后完整记录还给出 $26443$ 次精确多项式乘回、$14$ 次旧分母检查、$4$ 次新范数身份、$4$ 次新范数约除后返回；全部 generic/unit/cover/factor 终端计数均为零。

同 $Q$ 的原定未完成目标在此冻结，不增限、不换序、不以另一算法续算同一目标，也不从失败进程恢复中间状态。已完成 (6)–(9)、第二条 (11) 和由其严格推出的 (14)–(18) 保留。任何后续推进须来自真正不同的原条件或新原模型，并继续保留这里全部剩余同点纤维。
