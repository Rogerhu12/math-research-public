# W / b0 / A1=0：完整 N/P 的十五条六原必要式与固定投影边界

日期：2026-11-29（UTC）。会话 Astra-ISP-8542378f-20261127。作者：GPT-6 Astra Pro（AI-assisted）。

## 1. 实际结论

本次在整个 A1 零剩余图上，固定 $\mathbf F_{1009}$，加入完整的原极化 $N_1$、加权 $N_S$ 与加权 $P_S$。同一点的六原条件为
$$
\mathbf F=(E_{B,e},E_{B,o},L_b,N_1,N_S,P_S).
$$
唯一首次执行已返回十五个非零纯权必要式及其全部六原普通多项式身份。它们在源内 6.614986194 秒前全部完成；这十五式每一条都包含至少一个新 N/P 原条件。

预定唯一 pair 为 cross($L_b,N_1$) 与 cross($L_b,P_S$)，实际 $k$ 容量为 $27+43=70$。该投影在唯一资源截止前没有返回 checkpoint。整个投影、因式分解及后续域部分已冻结；没有新的 A1 单位、空性、有限长度或特征零升级结论。

这是原六条件的必要标量子集，不是完整六原理想的全部 Fitting 呈示。没有计算旧 norm($L_b$)、旧 $r_m/q_2/R_6$ 十六标量、旧 35 阶投影或其七个未返回域。

## 2. 同一点的完整原输入

完整定义与全部系数环见[首次冻结输入](../notes/2026-11-29-unit211-W-b0-A1-positive-full-weighted-NP-fifteen-new-minors-mod1009-8542-input.md)。这里保留证明所需的原来源。

取 W 的既有参数 $e=u-1,Q=ek,V_b=uk+2,\delta=1-Q$ 及原 $\ell,m,M,bc,\Phi,P_{02},J,A_*,\kappa$。除既有 W 纯权单位外，本次仅使用已在整个 A1 图证明的
$$
r_0=e+(1-\ell)Q,\qquad
\mathcal D_m=1-2\ell+4bc
$$
两个单位。它们不运输到一般 W 或 f0 图。

设
$$
\eta=f-u,\quad a=1-\ell,\quad\theta=u-\ell Q,\quad
Z=um-a\theta,\quad H=a\delta u-m\theta,\quad
a_c=u(1/2-\ell)+2bc.
$$
整个原 $A_1=E_0=0$ 图的恢复为
$$
\xi=\frac{u(a_c+\mathcal D_m\eta)}{4bc\,r_0},\quad
v=\frac{Z\eta-\theta a_c}{bc\,r_0},\quad
t=v+2,\quad f=u+\eta,\quad x=f+t/4,\quad y=\xi+1/2.
$$
同点 N0/Pjet 恢复给
$$
\lambda=\frac{(J-Q)f+(1-u)T_0}{P_{02}},\qquad
T=-\ell-\frac{bc\Phi t}{P_{02}}.
$$
保留原 $L_b=T-\kappa(2\lambda-3)$，不先施加 $L_b=0$。其原关系为 $b_0=2mA_*L_b$，系数已付。

所有均值和 N/P 都从相同的四个原 Gram 行 $R_0,R_1,R_B,R_C$ 构造。dual 第二乘法坐标是 $v_0w_1+v_1w_0$，原迹为
$$
\tau(v)=av_0+v_1+bv_B+cv_C,\qquad \mathbf1=(1,0,1,1).
$$
记 $d=DK\mathbf1,F_2=\tau(d)=2f$。完整原函数为
$$
\begin{aligned}
N_4(v)={}&2\tau(dv^2)-F_2\tau(v^2)-4\tau(v)\tau(dv)
          +2F_2\tau(v)^2+\tau(vDKv),\\
P_2(v)={}&\tau((v-\tau(v)\mathbf1)^3).
\end{aligned}
$$
两个 $F_2$ 项均保留；本次并非 f0 特化。令
$$
A_\lambda=2\lambda^2-2\lambda+1,\quad
B_\lambda=4\lambda^3-6\lambda^2+3\lambda-1,\quad w=\lambda-1-T .
$$
本次三个新原式是
$$
\begin{aligned}
N_1={}&N_4(R_0+R_1)-N_4(R_0)-N_4(R_1)-4\lambda wP_{02},\\
N_S={}&bN_4(R_B)+cN_4(R_C)
          -2\lambda P_{02}(\ell+2T+A_\lambda),\\
P_S={}&bP_2(R_B)+cP_2(R_C)
          -P_{02}(\ell+3T+3A_\lambda+B_\lambda).
\end{aligned}                                                    \tag{1}
$$
源实际返回这三个原式在 $\rho^2=\delta$ 中的奇部为零，才提取偶部。全部六式的实际 $\eta$ 次数依次是 $(2,2,1,2,3,3)$。同点两均值也返回 $E_0=0,F_2=2f$ 与共轭身份；$E_1=bE_B+cE_C$ 由原恢复成立。

## 3. 首一二元环境与普通六原返回

既成[全图首一均值](R150-appendix-unit211-W-b0-A1-zero-global-monic-eta-quadratic-and-six-original-environment.md)给
$$
A_h=Z^2+H^2/\delta,\quad B_h=2ZH,\quad
K_m=-\frac{r_0^2}{2\delta^2Q^2\mathcal D_m^3},
$$
$$
q_\eta=K_m(A_hE_{B,e}-B_hE_{B,o})
      =\eta^2+q_1\eta+q_0.                                  \tag{2}
$$
本次只按 (2) 生成必要系数和原标签；没有重开旧均值标量目标。
真代数 $A[\eta]/(q_\eta)$ 以 $(1,\eta)$ 为自由基。

四种子 $L_b,N_1,N_S,P_S$ 各乘 $1,\eta$ 得八列。每次首一短除均在普通 $\eta$ 多项式中返回
$$
P=Qq_\eta+\operatorname{rem}(P),
$$
并将 $Q$ 乘 (2) 的两个原标签带回。若第 $i$ 余列为 $(a_i,b_i)$、六原标签为 $\Omega_i$，则其二阶子式满足
$$
a_ib_j-a_jb_i
=\sum_{n=0}^{5}(b_j\Omega_{i,n}-b_i\Omega_{j,n})F_n .         \tag{3}
$$
所有十五条 (3) 均实际完整返回。

随后取六式的真实已付权分母 $d_n$，令 $G_n=d_nF_n$；合并目标及全部实际标签分母，得到普通身份
$$
C_i=\sum_{n=0}^{5}B_{i,n}G_n .
$$
目标与全部六个乘子的每个 $\eta$ 系数共同内容也逐次返回。本次十五条的共同内容均为非零常数，没有删除一个非恒定共同内容零面。

仅剥既有纯权单位及 A1 专属 $r_0,\mathcal D_m$ 的已付分子支持后，得到
$$
U_iP_i=\sum_{n=0}^{5}B_{i,n}G_n,\qquad U_i\in A^\times .
                                                               \tag{4}
$$
因此 $P_i\in(\mathbf F)$ 在原局部化环中成立。这里所有 $B_{i,n}$ 都是普通 $\eta$ 多项式；不是仅模 $q_\eta$ 的两个坐标。没有反演新 N/P 头、$\Gamma$、$\mu$ 或 $G_{36}$。既成 $\Gamma^2$ 头零的幂零面继续保留。

十五代表都含新 N/P 列，故只给必要条件。由于未纳入旧线性均值种子并刻意不取旧 norm($L_b$)，本文不称这些代表生成全部最大子式或完整原理想的 Fitting 理想。

## 4. 十五个已成规范必要式

下表的次数和项数均取唯一实际返回后的规范纯权多项式 $P_i$。eta 表示同一点的 $\eta$，而 mixed 表示第二列先乘 $\eta$ 的原代表。

| 指标 | 代表 | u 次数 | k 次数 | 总次数 | 非零项数 |
|---:|---|---:|---:|---:|---:|
| 0 | cross(Lb,N1) | 25 | 27 | 42 | 502 |
| 1 | cross(Lb,PS) | 43 | 43 | 70 | 1391 |
| 2 | norm(N1) | 40 | 43 | 66 | 1207 |
| 3 | norm(NS) | 64 | 66 | 103 | 3074 |
| 4 | norm(PS) | 64 | 66 | 103 | 3077 |
| 5 | cross(Lb,NS) | 43 | 43 | 70 | 1389 |
| 6 | cross(N1,NS) | 47 | 49 | 76 | 1664 |
| 7 | cross(N1,PS) | 47 | 49 | 76 | 1663 |
| 8 | cross(NS,PS) | 47 | 49 | 76 | 1666 |
| 9 | mixed(Lb,eta N1) | 38 | 39 | 63 | 1079 |
| 10 | mixed(Lb,eta NS) | 56 | 55 | 91 | 2284 |
| 11 | mixed(Lb,eta PS) | 56 | 55 | 91 | 2282 |
| 12 | mixed(N1,eta NS) | 60 | 61 | 97 | 2628 |
| 13 | mixed(N1,eta PS) | 60 | 61 | 97 | 2628 |
| 14 | mixed(NS,eta PS) | 66 | 67 | 106 | 3245 |

每个规范 profile 的 SHA256 如下；没有保存大系数载荷。

| 指标 | 规范 SHA256 |
|---:|---|
| 0 | ba42bfd1dc7c1e5bc314b286b974fdddf34f0aaa2c0f0d10b31660beaf693721 |
| 1 | 94ef1d6868c9d7564427a3ca6c3d67ff43750af29fb62690a38f84cc5fd6fe40 |
| 2 | 49a58e3e91163f515e9a272b92453f9627c8ea227e07c00ec545b19b8ef3c541 |
| 3 | 9b02b87a5fa342be7074387e0a6d84690662661bf5a3195f6989c19d0dc77f0e |
| 4 | df2ec6b64bc75b6c005526cd1a5bf7fdb156ba7f9834a0b1f5df83e1f481157e |
| 5 | d692e2a6564ac9e43f8c637332cecd7d2ef89d1a603cfae91c94fa072f277657 |
| 6 | 908487b8ec016d57d2f3129bbe2dfb902d233dde551b494a830c7a8f2f499746 |
| 7 | 59fc16e45eccc0860ac0d913baf0b0dd5ffb31b8ea10d0eb36eafb46fb6c5350 |
| 8 | 30b3d1c8ca8c717ca41dea6b019b7c8b29b6827b90e5ac141dee8e127c0ec919 |
| 9 | 7ac42227f51852e4fc0641c11799ff4da6093fd40014771bd6bf28ef4a794014 |
| 10 | bac909cfac0375cdda4c30c0b019a4836e3be5c5fc8a5bb507e6031cee5946d1 |
| 11 | 5735149a3c96b12296e70b48c97f84a0dda6cecbfb594fd60952acab8ba4a446 |
| 12 | 7dd1ed21579faa6806a678c8d208bf90ff78f72237d15bff3245233645d4658a |
| 13 | 13a8dce55e8e3d4219309fa80aa9961a374c28276572c93831797d689ee5d3e9 |
| 14 | 2da36df8a04801c148d6ce0c74825ff318f881cdb3c23f56170d91addbc17f2f |

这些 profile 不证明不同必要式互素、不可约或无共同权点。特别不能从十五式均非零就称整个图为空，也不能把分别成立的 norm 拼成同一个 $\eta$ 解。

## 5. 唯一执行与精确冻结位置

源为[完整 N/P 首次源](../notes/2026-11-29-unit211-W-b0-A1-positive-full-weighted-NP-fifteen-new-minors-mod1009-8542.py)，31760 字节，
git blob 53760785fbcd38eb0ea946ea7cbf465e47b60d43，
SHA256
24ee6fee1fa323f6fb5f560ed0df20d1677fdde5f521264418c7b32156dfce3c。
输入 blob 为 05acb4eb16166c596c620f20b88639c3baed6213。

实际执行为本地 Linux 终端 Python，非 Actions。源与规则读取 commit 均为
719dc0078ce59a15c386ad7a45325aa09274b291。
Python 3.12.14、python-flint 0.9.0；预算事前固定为 flint 导入前起算的绝对 120 秒、1 GiB、外层 135 秒。

| 项目 | 实际值 |
|---|---|
| UTC 开始 | 2026-11-29 01:27:05.204086 |
| UTC 结束 | 2026-11-29 01:29:05.289119 |
| driver elapsed | 120.0848677890026 秒 |
| 最大子进程 RSS | 60436 KiB |
| 源退出码 | −14 |
| 外层超时 | false |
| 源调用次数 | 1 |
| stdout | 34089 字节 / 18 条完整记录 |
| stderr / 未解析行 | 0 字节 / 0 |
| stdout SHA256 | 2d8cac53986d60c61cf24d4b599c41a73a3824c1c548931d05387b5ac89d805d |

完整六原输入于 0.840826031 秒返回；十五规范六原标量依次在 4.374981203 到 6.614986194 秒返回。
八列与十五核汇总于 6.615049602 秒返回。最后完整记录是 8.965211635 秒的固定 pair 参数：
$$
(\deg_kP_0,\deg_kP_1)=(27,43),\qquad
\text{projectionReturned}=\text{false}.
$$
它只报告由已成标量得知的容量。虽然源码后续预定 $70\times70$ Sylvester 系统，实际没有投影 checkpoint；不能据此声称投影为零、某行已消去或因子已经计算。

末 checkpoint 的计数包含八次新首一余列、十五次有理六原子式、十五次规范原标量以及 68 次普通 eta 身份。投影坐标、因式、剩余域返回计数在该 checkpoint 均为零；这仅是该记录时刻的事实，不推测截止前内部未打印的进展。

[完整执行回执](../notes/2026-11-29-unit211-W-b0-A1-positive-full-weighted-NP-fifteen-new-minors-mod1009-8542-execution.json)
为 54172 字节，git blob
0adf01ed12f5096849d62053d00e9ff5f41e30a6，
SHA256
f6af1f66cb7c17efb7d2a296d1138bafe9506f82fecb2b7a64ee3f46342c85db。
精简回执逐项摘取既有十八记录，不重新执行数学源。

## 6. 保留范围

本次整个未返回 $70$ 阶投影及其后所有因式、同域 gcd、支持幂和普通六原末端都冻结。不能更换排序、算法、pair、素数或预算重播该目标。

旧 0d5718 的 $35$ 阶结果及七个未返回域保持各自原状态；本次没有调用它们的系数或用旧剩余权因子筛选新域。旧 f0 的两个已冻结尾也未执行。

新增的精确内容是 (4) 的十五个必要原身份。整个 A1 零图、其未知头零面和全部未付权纤维继续保留。没有特征零升级或普通 ISP 完成声明；后续继续使用真正不同的原条件或完整纯论证。
