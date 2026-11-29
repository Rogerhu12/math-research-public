# W/b0/f=0：CNP 与 C7 的四个完整十原纯权标量，以及冻结的同 k 后尾

## 1. 已成结论

本篇登记唯一实际 run **46236065889**、attempt **1**、job **141262253830** 的完整已返回部分。底域固定为 $\mathbb F_{1009}$，范围是当前正确的 W、$b_0=0$、$f=0$ 原图及其既有权单位局部化。

已经得到四个非零纯权多项式
$$
S_{\rm CN},S_{\rm X},S_{\rm Y},S_{\rm ZN}\in\mathbb F_{1009}[e,k],
$$
总次数依次为 $111,134,145,146$，$k$ 次数依次为 $78,92,99,102$。每一个都已完成全部十个真实原分子的普通多项式返回，并核验 $\lambda,\sigma,t$ 全部坐标。因此四式属于本篇真实十原子系统的局部化理想，所有当前原解必须满足它们。

唯一执行在固定内层 120 秒边界由 SIGALRM 终止。最后一条完整记录只是把首个 $S_{\rm CN}$ 在 $\mathbb F_{1009}(e)[k]$ 中首一化，并返回四输入乘子；没有任何两输入联合 gcd 记录。全部未返回后尾冻结。本篇不声称纯 $e$ 覆盖、整域排除、空性、新权单位、有限长度或特征零提升。

## 2. 原环、真实十原与纸面来源

使用[五原 CNP 四次](R150-appendix-unit211-W-b0-f-zero-full-singleton-NP-five-original-sigma-elimination-and-quartic.md)与[C7、CNP 同 $\lambda$ 四标量及十原模型](R150-appendix-unit211-W-b0-f-zero-new-C7-CNP-same-lambda-four-scalars-and-ten-original-model.md)的定义。均值首一二次只重生[真均值二次头与二元环境](R150-appendix-unit211-W-b0-f-zero-original-mean-unit-quadratic-head-and-monic-two-environment.md)的必要定义及原标签，不执行旧列、旧投影或任何旧冻结后尾。

令 $A$ 为 $\mathbb F_{1009}[e,k]$ 在本次所列旧权支撑上的局部化，并记
$$
u=e+1,\quad Q=ek,\quad V_b=uk+2,\quad \delta=1-Q,
$$
$$
\ell=\frac{u[(k+2)^2-2ek]}{kV_b},\quad
m=u-\ell,\quad M=\delta\ell^2-m^2,\quad bc=\frac M{4\delta},
$$
$$
V_2=2u-\ell Q,\quad T_0=V_2-2u^2,\quad
J=2u(1-u)+\ell Q,\quad A_*=4uQ-J,
$$
$$
P=P_{02}=(2-3u)V_2-Qu+2u^3,\quad
\Phi=T_0+4u-4+Q,\quad \kappa=\frac{uQ\ell}{A_*}.
$$
旧支撑准确为
$$
e,u,k,V_b,Q,\delta,\ell,m,M,k+2,Q-2,\Phi,k+4,T_0,
A_*,J-Q,2u-1,P.
$$
有理权式的分母先回到基础支撑，其分子再作为原已付单位。源没有用未知几何头或其范数扩大单位集。

在 $A[\lambda,\sigma,t]$ 中保留同一 $\sigma$，设
$$
\mu=2\lambda-3,\quad T=\kappa\mu,\quad w=\lambda-1-T,\quad
S=\frac{(1-u)T_0-\lambda P}{Q},
$$
$$
V=S+bc\,t,\quad
L_P=P(T+\ell)+T_0S+bc\Phi t,\quad
t_P=-\frac{P(T+\ell)+T_0S}{bc\Phi}.
$$
这里使用已刊 $E_0,N_0,b_0$ 原恢复。本次实际返回的 jet 误差为
$$
P_{\rm err}=3L_P=3bc\Phi(t-t_P).
\tag{1}
$$

真实十原按实际固定顺序为
$$
\mathcal F=
(E_1,E_{B,e},E_{B,o},E_2,E_{3c},
F_{N,e},F_{N,o},F_{P,e},F_{P,o},P_{\rm err}).
\tag{2}
$$
其中 $E_1$ 是真实 dual 交叉：
$$
E_1=2\tau(g_0g_1)-2\tau(dg_1)-4d_0d_1+2F_2d_1.
\tag{3}
$$
本图 $F_2=0$；两个 singleton 平方均值分别独立构建，不能用第 1 行的平方均值替代式 (3)。源已实际核验此交叉式、共轭标签与完整原值。

设
$$
A_2=2\lambda^2-2\lambda+1,\quad
B_3=4\lambda^3-6\lambda^2+3\lambda-1,\quad D=\ell A_2-T^2.
$$
实际返回
$$
E_2=\frac{M\sigma^2-D}{\ell},\qquad
E_{3c}=\frac{T^3+3TM\sigma^2+2mM\sigma^3}{\ell^2}-B_3.
\tag{4}
$$
十原是完整原系统的必要子系统；下文不把它或四标量当作完整原相容性的充分条件。

## 3. 新 CNP、C7 与四标量的完整来源

令 $a_0=(T+\ell)/\ell$、$\gamma=m/\ell$、$\alpha=a_0+\gamma\sigma$。真实 bare singleton 值的偶、奇部分为 $N_e,N_o,P_e,P_o$，而完整误差为
$$
\begin{aligned}
F_{N,e}&=N_e-2\lambda P(\alpha^2+\delta\sigma^2),&
F_{N,o}&=N_o+4\lambda P\alpha\sigma,\\
F_{P,e}&=P_e-P(\alpha^3+3\alpha\delta\sigma^2),&
F_{P,o}&=P_o+P(3\alpha^2\sigma+\delta\sigma^3).
\end{aligned}
\tag{5}
$$
记 $U_T=(T+\ell)\gamma^2+\delta(T-3\ell)$。新 CNP 的普通五原身份为
$$
\begin{aligned}
C_{\rm NP}={}&6\lambda\ell M F_{P,e}
+2\lambda mM F_{P,o}+3mMa_0F_{N,o}\\
&-6\lambda\ell P U_TE_2+8\lambda P\delta\ell^2E_{3c}.
\end{aligned}
\tag{6}
$$
消去全部 $\sigma$ 坐标得到
$$
\begin{aligned}
C_{\rm NP}={}&6\lambda\ell M P_e+2\lambda mM P_o+3mMa_0N_o
-6\lambda\ell MPa_0^3\\
&+6\lambda P U_TD+8\lambda P\delta(T^3-\ell^2B_3).
\end{aligned}
\tag{7}
$$
另定义
$$
A_e=a_0N_e-2\lambda P_e,\quad B_e=\gamma N_e-\delta N_o,
\quad A_o=a_0N_o-2\lambda P_o,\quad B_o=\gamma N_o-N_e.
$$
同一 $\sigma$ 上的两个原组合为
$$
R_e=\alpha F_{N,e}-\delta\sigma F_{N,o}-2\lambda F_{P,e}=A_e+B_e\sigma,
$$
$$
R_o=\alpha F_{N,o}-\sigma F_{N,e}-2\lambda F_{P,o}=A_o+B_o\sigma.
$$
新 C7 为
$$
\begin{aligned}
C_7&=B_oR_e-B_eR_o=B_oA_e-B_eA_o\\
&=a_0(\delta N_o^2-N_e^2)
+2\lambda[(\gamma N_e-\delta N_o)P_o-(\gamma N_o-N_e)P_e].
\end{aligned}
\tag{8}
$$
四个真实原乘子依次为
$$
B_o\alpha+B_e\sigma,\quad
-\delta B_o\sigma-B_e\alpha,\quad
-2\lambda B_o,\quad 2\lambda B_e.
$$
没有反演 $B_e,B_o$ 或它们的组合头，两头全部零面保留。

对 $F=C_{\rm NP},C_7$，普通差商与式 (1) 给
$$
F(t_P)=F-\frac{\partial_{t,t_P}F}{3bc\Phi}P_{\rm err},
\qquad
F(t)-F(t_P)=(t-t_P)\partial_{t,t_P}F.
\tag{9}
$$
式 (6)–(9) 的原标签已实际全返；代入后的真实 $\lambda$ 次数恰为 4、7。

真三均值的单位二次头给必要定义
$$
q_\lambda=\lambda^2+a\lambda+b,
$$
系数在 $A$ 中，原标签来自 $(E_1,E_{B,e},E_{B,o},P_{\rm err})$。两次首一短除实际返回
$$
C_{\rm NP}(t_P)=U_Cq_\lambda+R_C,\quad R_C=A_C+B_C\lambda,
$$
$$
C_7(t_P)=U_Zq_\lambda+R_Z,\quad R_Z=A_Z+B_Z\lambda.
\tag{10}
$$
事前固定的四个新目标为
$$
\begin{aligned}
N_C&=A_C^2-aA_CB_C+bB_C^2,\\
X&=A_CB_Z-A_ZB_C,\\
Y&=A_CA_Z-aA_CB_Z+bB_CB_Z,\\
N_Z&=A_Z^2-aA_ZB_Z+bB_Z^2.
\end{aligned}
\tag{11}
$$
四个普通来源准确为
$$
N_C=(A_C-aB_C-B_C\lambda)R_C+B_C^2q_\lambda,
$$
$$
X=B_ZR_C-B_CR_Z,
$$
$$
Y=A_CR_Z-B_Z(\lambda+a)R_C+B_CB_Zq_\lambda,
$$
$$
N_Z=(A_Z-aB_Z-B_Z\lambda)R_Z+B_Z^2q_\lambda.
\tag{12}
$$
源已将式 (12) 复合到全部十原。它们保持同一个 $\lambda$，没有分别选择不同根；每个目标都有新 CNP 或 C7 的实质来源。

## 4. 四个已成普通权返回

写实际既约原式 $\mathcal F_j=n_j/d_j$。每个有理原组合 $r=\sum_jh_j\mathcal F_j$ 先真实返回，再将乘子改写为 $h_j/d_j$。从这些实际分母与 $r$ 的分母取公共倍数，逐一以旧权支撑付清，得到普通身份
$$
T=\sum_{j=1}^{10}H_jn_j.
\tag{13}
$$
只有目标与全部十个实际乘子的共同因子才被共同精除，随后重新检查整个多项式身份。因此共同因子零面没有丢失。最后只剥除已付权因子的实际 gcd 层：
$$
U_iS_i=\sum_{j=1}^{10}H_{ij}n_j,\qquad U_i\in A^\times.
\tag{14}
$$
这证明 $S_i$ 属于真实原局部化理想，不需要新的首项逆。

| 顺序 | 名称 | primitive 总次 | 归一化 $(\deg_e,\deg_k)$ | 归一化总次 | 项数 | 完成秒数 |
|---|---|---:|---:|---:|---:|---:|
| 0 | norm CNP | 146 | $(67,78)$ | 111 | 3858 | 27.381731114 |
| 1 | cross CNP/C7 | 174 | $(82,92)$ | 134 | 5631 | 30.653910664 |
| 2 | mixed CNP/C7 | 185 | $(89,99)$ | 145 | 6580 | 34.494647058 |
| 3 | norm C7 | 201 | $(90,102)$ | 146 | 6794 | 40.772375301 |

全部 $\lambda,\sigma,t$ 次数为 0。四个归一化 canonical SHA256 依次为：

- norm CNP：733fda5a5d977f9372922a127bee3ed58fd161d3c2465c25eee98405b571a461。
- cross：ddbef873561b3020ee872faaa9791fc8edeb7e233b7db58409e1741a47132944。
- mixed：ade26395dc9d9d93100316e32a0ca4258ae2129f6d689b0bc705a4c9954787fd。
- norm C7：d6c38b21740550aee2e7c22d4e2abd78f2a85fd23d664adf0c441b9e81f00036。

canonical 字节数为 75678、110777、129578、133924。这里只保存 profile，不提交可再生系数。

以下数字是实际 gcd 层数，不能误读为未约权因子的整幂分解。

| 顺序 | 已付标签及 gcd 层数 |
|---|---|
| 0 | $e:2,u:1,k:1,V_b:1,\delta:3,\ell:2,M:2,\Phi:3,A_*:3$ |
| 1 | $e:2,u:2,k:1,V_b:2,\delta:3,\ell:3,M:2,\Phi:3,A_*:3$ |
| 2 | 与顺序 1 相同 |
| 3 | $e:2,u:2,k:1,V_b:2,\delta:6,\ell:3,M:2,\Phi:6,A_*:6$ |

目标及全部十乘子共同内容的总次数依次为 5、2、2、2，次数仅在 $e$ 方向；不据次数猜其系数。四次普通十原返回均成功，全部 $\sigma,t$ 坐标保留。最后一个标量记录报告 18122 次普通精除、2492 次旧权分母精除；这些统计不代表联合 gcd 的进度。

## 5. 唯一实际及最后完整检查点

最终源为 notes/2026-11-29-unit211-W-b0-f-zero-full-CNP-C7-four-same-lambda-scalars-and-e-fields-8542.py：

- Git blob：fea78684c789476b64258cdbe2dd69425d8d4ed4，31507 字节。
- SHA256：620b8d66d93682e8f14b9ed24f9401f2f13ec35d87b7d1ef54c5b6790a21a692。

配套输入为同 stem 的 -input.md：

- Git blob：fc14c403bed64386138fe3cf8088dd097f3dd357，13825 字节。
- SHA256：68032cdeeea96d82549f7e76cb1048c08e792db25dc37a920b96787beec4799f。

[唯一 Actions run](https://github.com/Rogerhu12/math-research-public/actions/runs/46236065889)与[完整 job 日志](https://github.com/Rogerhu12/math-research-public/actions/runs/46236065889/job/141262253830)给出：

| 项目 | 实际值 |
|---|---|
| source commit | 412189dbf10ea544792d5676c6fa4ebd54a81b27 |
| 真正 pull 后提交 | d484b5b601dd9cb03afb2bf88908e934fe349ddf |
| 规则读取 UTC | 2026-11-29 07:01:28.915194 |
| Python / python-flint | 3.12.14 / 0.9.0 |
| 内层 / 外层预算 | 120 秒、1 GiB / 135 秒 |
| 实际耗时 | 120.05732356300001 秒 |
| 最大子进程 RSS | 367832 KiB |
| 源退出值 | −14，SIGALRM |
| 数学记录 | 6 条 |
| stdout 字节数 | 8182 |

stdout SHA256 为 d87b021a128f2b98ed128d581ff05805c403dc571aecd4cf1491ee816333ccf3。六条记录已从完整日志读取并按源输出格式重组，字节数与 SHA256 同 driver 回执完全一致。

两 README 的实际 blob 为 99c5ad8d06e939e6cfbbab1afdeffa5463f15f18 与 5fbd905291dd044c88d35bd9c07ac0e586ff795a，均报告未变化。回执未给独立的源进程 UTC 起止字段，本篇不由耗时倒造精确起止时间。

第一条数学记录在 **26.503380814** 秒完成真实定义、两次短除、四列及四个有理十原返回；中间四条为第 4 节的完整普通多项式返回。

第六条 stage 为 new_CNP_C7_same_k_step，scope 为 generic_Fp1009(e)，index=0，时刻 **40.990059264000024** 秒。它只返回
$$
g_0=\operatorname{lc}_k(S_{\rm CN})^{-1}S_{\rm CN}
=\sum_{i=0}^3\beta_iS_i,
$$
其中仅 $\beta_0\in\mathbb F_{1009}(e)$ 非零，另外三个乘子准确为零。$g_0$ 的 $k$ 次数为 78、非零 $k$ 系数数为 79，profile SHA256 为
6ed36eb5f2e1f0d9127510e1614ed157abf5d67951d7897adbabda39111be5de。

该记录字段名虽为 gcd，程序位置及四个乘子明确表明它只是首个输入的首一化。它不是两输入 gcd，也不支付这个 $k$ 首项的 $e$ 零面。其后的 index=1 或更高记录都未返回。

最后统计 FpPolynomialDivisions=1790 也包含系数分式运算，不能解释成已完成的联合 gcd 步数。未出现的统计键不给出内部部分计算已完成或未开始的证据。

## 6. 冻结边界与可用结论

实际源在内层固定预算以 SIGALRM 终止，没有 Python traceback 或源断言失败记录。Actions failure 与源退出 −14 如实保留；不能将其登记为已完成的覆盖或排除。

下列同一输入后尾全部没有实际返回并保持冻结：

1. 从第二个标量开始的同 $k$ 联合 gcd 及后续步骤。
2. 联合结果的旧权 primary 支撑检查或正幂目标返回。
3. 终端纯 $e$ 覆盖及其因式分解。
4. 所有完整常数域、原目标及普通十原加域因子的终端返回。

不得重排四式、分别补算其余三式、改变算法、扩大预算或接续常数域以延续此目标。本文仅据式 (14) 与六条真实检查点立论。

准确的必要几何范围是：原权投影包含在四个已成非零纯权式的共同零集中。共同曲线、互素性、纯 $e$ 覆盖、有限性与空性未由本次确定。全部未知头零面、原重数和未返回范围继续保留；一般不变子空间结论没有改变。

配套[执行小 metadata](../notes/2026-11-29-unit211-W-b0-f-zero-full-CNP-C7-four-same-lambda-scalars-and-e-fields-8542-execution-metadata.json)仅保存源、输入、唯一执行身份、必要 profile 与冻结边界，不保存全部可再生 stdout、大回执或系数缓存。本篇形成时仅读取既有日志、回执和不可变源文本，没有运行数学源或补做算术目标。

