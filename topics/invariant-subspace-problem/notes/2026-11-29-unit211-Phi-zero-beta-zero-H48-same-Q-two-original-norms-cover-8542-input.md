# 正确 Phi 整个 beta 零面：H48 上两个同 lambda 原范数与同 Q 终端 cover 的首次输入

日期：2026-11-29（Asia/Taipei）。会话 Astra-ISP-8542378f-20261127。作者：GPT-6 Astra Pro（AI-assisted）。

## 1. 新目标、既成参数和一次预算

这是未执行的新原目标。固定次序为：

1. 仅定义再生已经实际成立的 $H_{48}$ 及其三个原分子乘子，用既定 profile SHA 核定参数；
2. 从原 $E_2$ 与原 $E_3$、完整 $NV$ 分别构造两条新的正首项幂伪余范数，全部七原标签返回；
3. 在 $\mathbb Q(u)[Q]$ 中，固定按 $H_{48}$、第三矩范数、完整 NV 范数的次序作真正同 $Q$ Bézout；
4. 只有实际得到常数 gcd 才合并全部七原乘子，取这些最终约分乘子的分母，返回原纯 $u$ cover；全部 cover 零纤维保留；
5. 若 cover 是常数，返回原单位；否则仅作该新 cover 的完整 QQ 因子定义，交下一整常数域原纤维输入继续。

不把第三步的函数域单位称为整支排空。本次也不预报会得到常数 gcd、非零纯 $u$ cover 或可用的因子。

零依赖 Python 3.12 / python-flint 0.9.0。绝对预算从源码最初开始一次计时：$120$ 秒、RLIMIT_AS $1$ GiB、外层 $135$ 秒；没有子源、重置截止、重试、失败后换序或加时。任何边界只登记已完整返回的原阶段，未完成的同 $Q$ gcd 不延长或换算法重跑。

源建议叶：
2026-11-29-unit211-Phi-zero-beta-zero-H48-same-Q-two-original-norms-cover-8542.py

源字节 $16830$ B，SHA256：
fb12f32f1a8360ccb738725f3f8e6f1575a68df7eef04e87c548857ac4f09637

源 Git blob：
ab032d837a0a814d08f574704994d0c3e9fc2a4b。编写者仅进行了字符串构造、Python AST 解析、SHA 与 create/fetch 字节检查；未执行数学源。

## 2. 原图与七式

沿[实际 H48 与六元环境](../results/R150-appendix-unit211-Phi-zero-corrected-beta-zero-four-moment-H48-and-length-20160.md)，范围是正确 $\Phi=0$、物理 $D\ne0$ 的第二 NV 头中整个 $\beta=b_N=0$ 支。令
$$
s=u-1,\quad \delta=1-Q,\quad L=Q-2s(u-2),\quad
\ell=L/Q,\quad m=u-\ell,
$$
$$
M_n=2uL-L^2-u^2Q,\quad M=M_n/Q,\quad bc=M/(4\delta),
$$
$$
T_0=-Q-4s,\quad J=Q-4s^2,\quad P_{02}=2sL,\quad
\theta=u-\ell Q,
$$
$$
U=Q(Q-1)s(Q+4s)L M_n(uQ-L)(3Q-2L)J,\qquad
A=\mathbb Q[u,Q,U^{-1}].                                    \tag{1}
$$
全部单位来源与上述实际论文相同。没有新反演 $u,\lambda,t,D$、$H$、$C_{37}$ 或任何未知几何头。

完整同点恢复：
$$
f=u-\frac{u}{2\ell}+\frac{2Qm}{J}\lambda,\quad
E=\frac{P_{02}\lambda+4s^2f+sT_0}{Q},\quad
T=T_0E/P_{02}-\ell,
$$
$$
\sigma=\{\ell(\lambda-\tfrac32)-T\}/m,\quad
w=\lambda-1-T,\quad V=f-E+bc\,t,\quad A_1=2E,
$$
$$
W_1=T_0/2+2uf,\quad x=(\theta V-mW_1)/M,\quad
y=(\ell W_1-uV)/M.                                         \tag{2}
$$
源按 $\rho^2=\delta$ 和真正 dual germ 乘法重建
$$
F=(E_2,E_1,N_1,E_3,NV,E_{B,e},E_{B,o}),\qquad F_i=n_i/d_i,
\qquad I_7=(F_i)\subset A[\lambda,t].                         \tag{3}
$$
$E_1$ 的 $d\cdot d$、完整 $N_1$ 极化和完整 $NV=N_4(1,w,h,k)$ 均保留。$d_i$ 只含旧纯权单位。

## 3. H48 仅作必要定义再生，不重开旧门

唯一既成 run 是 46203163894 / job 141159741787，原源 blob
5d2a66bcf74b7ed877d30c51068e90c67265bc00，
其 SHA256 为
15a97cb05be8b33eef279a109eced686a7bd2d613c52958b90e1a8a1a53f52c9。

该次已完整成立
$$
H=\sum_i h_i n_i,\qquad h_i\in A[\lambda],\quad
h_i=0\quad(i\notin\{0,3,4\}),                               \tag{4}
$$
且 $H$ 是一个 QQ 不可约因子的非零有理常数倍，重数一，双次数 $(48,24)$、总次数 $48$、$625$ 项，原 profile SHA256
$$
\mathtt{885c48efda9b506fb492f7d47e5fe21668d131607a3a626fa00d2339489f02b1}.
                                                                    \tag{5}
$$

本次复制原源前 $8032$ B 的正确 Gram 定义区域；该原字节区域 SHA256 为
39f8a58f1b688353c7f786b246d40743d3f3c03c11b98a0a57474e7541963563。
新源只改说明和新统计键。随后只按原固定四列系数、四个三阶余子式、共同内容及旧单位剥离的**定义**再生 $H,h_i$；其中没有旧四列 $B\omega$ 返回、旧七原证明返回、旧因子分解、旧点值或旧三次参数门。唯一参数识别是 (5)。

再生 $h_i$ 是第六节新终端原乘子的必要数据；最终新的普通原恒等式会整体返回所有这些乘子。没有取回或保存旧系数 payload，没有把 profile SHA 当作系数。

## 4. 两个真正新的原范数：不反演 lambda 首项

写原普通分子
$$
n_0=a_2\lambda^2+a_1\lambda+a_0,\qquad
n_j=e_3\lambda^3+e_2\lambda^2+e_1\lambda+e_0,\quad j=3,4.
$$
对 $j=3$ 和 $j=4$ 各定义
$$
q_j=a_2e_3\lambda+a_2e_2-a_1e_3,
$$
$$
A_j=a_2^2e_0-(a_2e_2-a_1e_3)a_0,
$$
$$
B_j=a_2^2e_1-a_2e_3a_0-(a_2e_2-a_1e_3)a_1.
$$
完整普通多项式身份为
$$
a_2^2n_j-q_jn_0=A_j+B_j\lambda=:L_j.                         \tag{6}
$$
只正乘 $a_2$，故 $a_2=0$ 全部保留。

再令
$$
L_j^\vee=a_2A_j-a_1B_j-a_2B_j\lambda,\qquad
N_j=a_2A_j^2-a_1A_jB_j+a_0B_j^2.
$$
直接展开给
$$
N_j=L_j^\vee L_j+B_j^2n_0
=(B_j^2-L_j^\vee q_j)n_0+a_2^2L_j^\vee n_j.                  \tag{7}
$$
这是真正同一 $\lambda$ 的原二矩范数，不是把各式分别取根后拼接。固定容量是二次与三次，即使某权点降次也不删支。$B_j=0$、$a_2=0$、$L_j=0$ 都适用 (6)、(7)。

源先返回 (6)、(7) 的完整原多项式身份；再只约去 $N_j$ 与全部七个实际乘子的共同因子，并完整返回。最后只剥 (1) 的旧单位并运输全部乘子，得到
$$
\widetilde N_3=\sum_i n_{3,i}n_i,\qquad
\widetilde N_4=\sum_i n_{4,i}n_i,\qquad n_{j,i}\in A[\lambda].
                                                                    \tag{8}
$$
两个标量的次数、共同因子和是否为零仅由实际返回决定。若某标量恒零，只保留原零身份，不另换来源或点。

(7) 中只涉及 $E_2/E_3$ 或 $E_2/NV$。这是此前固定四列标量之外的两个新范数；不生成旧均值 $K,N_B$，不计算旧 $5/6$ 阶投影或 $C_{37}$。

## 5. 固定次序的同 Q 原 Bézout

令 $K=\mathbb Q(u)$。由于 $H$ 在 $\mathbb Q[u,Q]$ 中不可约且对 $Q$ 有正次数，Gauss 引理使 $H$ 在 $K[Q]$ 中仍不可约，次数为 $24$。本次可直接在 $K[Q]$ 作同 $Q$ 算法，无需选一个复 $Q$ 根或假设专门化后的 $Q$ 无重根。

参数顺序固定为
$$
P_0=H,\quad P_1=\widetilde N_3,\quad P_2=\widetilde N_4.
$$
从 $P_0$ 开始，先与 $P_1$ 做 Euclid；若已为常数便停止，否则再与 $P_2$ 做。每次普通 $Q$ 除法完整返回
$$
g=q h+r,
$$
余式取首一时同步运输全部三个参数标签。每个 completed checkpoint 全部返回
$$
g=\alpha_0P_0+\alpha_1P_1+\alpha_2P_2,\qquad\alpha_i\in K[Q]. \tag{9}
$$
每个系数在程序中明确检查：分子、分母仅含 $u$。所有 $u$ 分母只是构造 (9) 的临时函数域系数，绝不声明为物理单位。

若最后 gcd 非恒定，输出整个未解决的同 $Q$ 条件与准确次数，保留全部 $H=0$；没有 cover、单位或整支排空结论。若在资源边界之前仅完成若干除法，不能把尚未完成的 (9) 当作已经完成的 gcd。

## 6. 终端合并后的原纯 u cover

只有实际返回首一常数 $g=1$ 时，才将 (9) 与 (4)、(8) 合并：
$$
1=\sum_i\Omega_i n_i,\qquad
\Omega_i=\alpha_0h_i+\alpha_1n_{3,i}+\alpha_2n_{4,i}.          \tag{10}
$$
这一步先完整乘回全部七原分子；它仍是含未知纯 $u$ 分母的有理恒等式，不是原全图的单位证书。

只取已经合并并约分的 $\Omega_i$ 的实际分母 LCM $D_{\rm end}$，完整返回
$$
D_{\rm end}=\sum_i P_i n_i.                                  \tag{11}
$$
再同时约去左端和全部七个 $P_i$ 的共同因子，并完整返回。最后仅剥旧 $U$ 的因子，运输到全部乘子后返回
$$
C(u)=\sum_i\Theta_i n_i,\qquad\Theta_i\in A[\lambda,t].         \tag{12}
$$
程序实际检查 $C$ 不含 $Q,\lambda,t$。其理由是 (10) 的新分母只含 $u$，其余分母均为 (1) 的旧单位；统一清除后只剩纯 $u$ 支持。

未知纯 $u$ 分母、消元主元和 $H$ 的 $Q$ 首项零点没有被删除：它们全由最终原恒等式 (12) 的 $C=0$ 保留。公共约除仍是完整多项式恒等式约除，不是将未知共同因子变成单位。

若 $C$ 是非零常数，源另返回真正的
$$
1=\sum_i(\Theta_i/C)n_i
$$
才登记整个当前 $\beta=0$ 七原必要商为零。若 $C$ 非恒定，本次只给新纯 $u$ 支持，不称整支空。

## 7. 全常数域参数及下一原目标

非恒定 $C$ 作一次完整 QQ 因式分解
$$
C=c\prod_\nu\phi_\nu(u)^{e_\nu},
$$
保留每个重数并完整乘回。只输出次数、项数、profile，所有 $\phi_\nu=0$ 仍保留。本次不根据模计算、gcd 的非单位或未知分母删除任何特征零因子。

实际因子一旦返回，下一新输入将逐整个
$$
K_\nu=\mathbb Q[u]/(\phi_\nu)
$$
处理所有复嵌入，保同一个 $Q$ 的 $H$ 与完整原式。已成 $q_\lambda$ 首一三次、$q_t$ 首一二次可给 $K_\nu[Q]/g$ 上真实自由六元环境；$g$ 的全部 $Q$ 重数保留，所有系数逆必须在完整环中实际乘回。只有完整原单位或合法物理 $D$ 正幂目标能关闭对应原域。

这不是把“有限权支持”当成终点，也不预报后继结果。它把未知实际 $C$ 的系数和全部原来源变成可审计的下一常数域参数；没有重跑任何先前证明或失败目标。

## 8. 输出与停止边界

新的原记录包括：两个 (7)/(8) 完整返回；每个 $Q$ 除法完成记录；每个 (9) 完整 checkpoint；若存在则 (10) 有理原返回、(11)/(12) 普通原 cover 返回及新纯 $u$ 因子乘回。旧 $H$ 只有参数 SHA 记录，没有旧 target 重算的成功声明。

唯一 source deadline 从必要定义再生之前开始。若此次目标资源失败，其未完成部分冻结，不更换 Euclid 次序、改算法、加内存或延时续跑；已经完整返回的新范数或新 checkpoint 则按实际范围独立记录。
