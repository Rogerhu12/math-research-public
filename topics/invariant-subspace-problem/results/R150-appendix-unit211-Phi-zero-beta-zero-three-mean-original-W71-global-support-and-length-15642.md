# 正确 Phi 的 beta 零面：三均值完整原 W71 覆盖与长度 15642

日期：2026-11-29（Asia/Taipei）。会话 Astra-ISP-8542378f-20261127。作者：GPT-6 Astra Pro（AI-assisted）。

本次唯一首次执行完整返回了
$$
W_{71}(u,Q)\in I_7\cap A,\qquad
(\deg_u,\deg_Q,\deg_{\rm total})W_{71}=(69,36,71),            \tag{1}
$$
其中 $I_7$ 是正确 Phi、物理 $D\ne0$、第二 NV 头内整个 $\beta=b_N=0$ 图的七条原必要条件。$W_{71}$ 有 $1432$ 个非零项，全部七原乘子已在最终普通恒等式中返回；其分母只含旧已付权单位。因此 (1) 包含新三均值头 $\Delta_t=0$ 的整纤维，不局限于临时消元开图。

实际完整 QQ 因式分解只有一个不可约因子，重数为一。$W_{71}$ 非恒定，执行没有返回原单位，也没有关闭整个 $\beta=0$ 分支。整个 $W_{71}=0$ 及其余原条件保留。

结合已刊 $C_{37}$ 的同图原返回，可以不运行新的 gcd，直接证明权商长度至多 $2607$；既成全图六生成随后给七原商长度至多
$$
\boxed{15642.}                                             \tag{2}
$$
这是本次实际结果之后的纯证明，不把长度界当作排空。

## 1. 完整原范围与首次输入

沿用[三均值头与精确三元环境](R150-appendix-unit211-Phi-zero-beta-zero-true-three-mean-t-head-and-exact-three-original-model.md)的系数环：
$$
s=u-1,\quad\delta=1-Q,\quad L=Q-2s(u-2),\quad
\ell=L/Q,\quad m=u-\ell,
$$
$$
M_n=2uL-L^2-u^2Q,\quad M=M_n/Q,\quad bc=M/(4\delta),
$$
$$
T_0=-Q-4s,\quad J=Q-4s^2,\quad P_{02}=2sL,
$$
$$
U=Q(Q-1)s(Q+4s)L M_n(uQ-L)(3Q-2L)J,\qquad
A=\mathbb Q[u,Q,U^{-1}].
$$
原七式及固定顺序为
$$
F=(E_2,E_1,N_1,E_3,NV,E_{B,e},E_{B,o}),\qquad I_7=(F).
                                                                    \tag{3}
$$
原图恢复为
$$
f=u-\frac{u}{2\ell}+\frac{2Qm}{J}\lambda,\quad
E=\frac{P_{02}\lambda+4s^2f+sT_0}{Q},
$$
$$
T=\frac{T_0E}{P_{02}}-\ell,\quad
\sigma=\frac{\ell(\lambda-\tfrac32)-T}{m},\quad w=\lambda-1-T,
$$
$$
V=f-E+bct,\quad W_1=T_0/2+2uf,\quad
x=\frac{(u-\ell Q)V-mW_1}{M},\quad
y=\frac{\ell W_1-uV}{M}.
                                                                    \tag{4}
$$
全部原值在同一点、同一 $\lambda,t$ 上构造。源使用真 dual-germ 乘法、原三个完整均值、完整 $N_4$ 极化和完整 $NV$，没有错误 compact $R$ 输入，也不把单个矩余式当作原完整 NV。

唯一源为[三均值联合原支持源码](../notes/2026-11-29-unit211-Phi-zero-beta-zero-true-mean-t-head-three-by-twenty-one-joint-original-support-8542.py)，blob
e202d8da7148af0763013718ade20f46a2fefba0，$17539$ B，SHA256
f068f932512ad792c46d4fdf31ce0073c7e8664c939dc56e13ae77b8c061f54e。
[首次输入](../notes/2026-11-29-unit211-Phi-zero-beta-zero-true-mean-t-head-three-by-twenty-one-joint-original-support-8542-input.md)的 blob 为
e96859bbd7d35e754d09073073f7a245ff90f804，
$8567$ B，SHA256 fec3ee1d1600630453b836bb09acce79869d41a809f69a8ee93fb3022a867e33。

资源预算事前固定为内层 $120$ 秒、$1$ GiB、外层 $135$ 秒。源自含，执行一次；没有继续已冻结 H48 两范数的同 $Q$ Euclid，没有重跑 $C_{37}$、旧均值 pair、旧四原列或旧因式门。

## 2. 三均值的完整一次 t 原身份

既成原二次头
$$
a_E=[t^2]E_1=-\frac{bc\,\ell Q}{2\delta}\in A^\times
$$
给首一
$$
q_t=E_1/a_E=t^2-c_2(\lambda)t-c_0(\lambda).
$$
记 $k_e=[t^2]E_{B,e}$、$k_o=[t^2]E_{B,o}$，并令
$$
r_e=E_{B,e}-k_eq_t=p_e(\lambda)+(e_0+e_1\lambda)t,
$$
$$
r_o=E_{B,o}-k_oq_t=p_o(\lambda)+(o_0+o_1\lambda)t.
$$
于是
$$
\Delta_t=e_1o_0-o_1e_0,\qquad
g=e_1p_o-o_1p_e,\qquad \deg_\lambda g\le2,
$$
且实际完整返回
$$
\Delta_t t+g=
e_1E_{B,o}-o_1E_{B,e}
-\frac{e_1k_o-o_1k_e}{a_E}E_1.                             \tag{5}
$$
没有反演任何单个 $e_1,o_1$ 或某个均值的一次头。

实际头及常数项的 profile 如下；前三个坐标次数顺序为 $(u,Q,\lambda)$，本表各式不含 $t$。

| 对象 | 分子次数 | 分子总次 / 项数 | 分母双次 | 分母总次 / 项数 |
|---|---|---|---|---|
| $\Delta_t$ | $(11,4,0)$ | $11/40$ | $(4,5)$ | $7/19$ |
| $g$ | $(16,7,2)$ | $17/216$ | $(10,7)$ | $12/47$ |

仅剥旧 $U$ 支持后，未知头分子实际为 $(4,2)$ 双次、总次四、九项。它的完整 QQ 分解是一个不可约因子、重数一，因式常数为 $-2$。未知头支持的规范 SHA256 为
5922c1387c252f7eede8a8168001dce10d0c74cce8876dfcd7b977b2dd60554a；
该唯一因子的 profile SHA256 为
dec12c6df101995eb338d30213e7aae0e252b587c287b4f2693d20d608188c6c，
首一 profile SHA256 为
22c1ec5e695fa26835c3edd68b3cbe5c21cc5a6a48f1a9aed790783c7b7733d8。

这项因式返回没有把头支付成单位，记录明确保留整个头零支。[独立纯纸四次曲线证明](R150-appendix-unit211-Phi-zero-beta-zero-mean-t-head-quartic-and-entire-rational-weight-curve.md)进一步给原身份
$$
\Delta_t=\frac{4Ms^3}{J\delta^2L}
\left[Q^2-2s^2Q+8s^2(s^2+s-1)\right].
$$
该纸证与本次执行分别登记，不以 profile 相同替代原身份。

## 3. 临时头开图内的精确 3×21 呈示

在明示的 $A_\Delta=A[\Delta_t^{-1}]$ 中，(5) 给
$$
q_L=t+g/\Delta_t\in I_7A_\Delta[\lambda,t].
$$
已刊原三矩组合给不含 $t$ 的首一 $q_\lambda$，次数三。这里只按固定定义使用这个参数，不重复其原证明门。因而
$$
S_\Delta=A_\Delta[\lambda,t]/(q_L,q_\lambda)
 \simeq A_\Delta[\lambda]/(q_\lambda)
$$
确为自由秩三，基 $(1,\lambda,\lambda^2)$。

源对全部七条原式，先以 $q_L$ 作普通首一 $t$ 除法，再以 $q_\lambda$ 作普通首一 $\lambda$ 除法。每一步同时保留完整七原标签；对于 $\lambda$ 和 $\lambda^2$ 倍也作同一首一余式。实际得到
$$
R_i,\quad\operatorname{rem}(\lambda R_i),\quad
\operatorname{rem}(\lambda^2R_i),\qquad 0\le i\le6,           \tag{6}
$$
共 $21$ 列，全部三坐标及原标签完整返回。

这些是原商
$$
A_\Delta[\lambda,t]/I_7
\simeq S_\Delta/(R_0,\ldots,R_6)
$$
的准确模呈示：真代数 $S_\Delta$ 的任意乘子都是三个基元素的系数组合，所以 (6) 生成完整原理想。不能据此称原七式商自由，也不能把极大子式理想等同其消去理想。

七组实际记录按 (3) 原次序逐条完成；最后一组在 $39.29226556300273$ 秒返回。实际统计为普通首一 $\lambda$ 除法 $31$ 次、普通首一 $t$ 除法 $8$ 次、原列及三坐标返回各 $21$ 组。临时含 $\Delta_t$ 的分母检查共 $227$ 次，均限定于这个明确开图。

## 4. 固定三列与全七原普通返回

事前固定列
$$
(6,15,18),
$$
即完整 $N_1,E_{B,e},E_{B,o}$ 各自的零次倍余式。令 $B$ 为这三列的系数矩阵，$e_0=(1,0,0)^t$。源实际完整返回
$$
B\operatorname{adj}(B)e_0=\det(B)e_0.                        \tag{7}
$$
没有在结果之后换列或试另一组。

把三个余式的七原标签合并，得到临时身份
$$
d=\det(B)=\sum_{i=0}^6\Omega_iF_i.
$$
这一临时式仍在 $A_\Delta$ 中，不能仅因其分子非零就外推到 $\Delta_t=0$。源接着写 $F_i=n_i/d_i$，对 $d$ 及全部七个 $\Omega_i/d_i$ 的实际最终分母取统一最小公倍数，返回全部普通多项式身份。

之后只约去左端与全部七右乘子的实际共同因子，再完整乘回；最后仅剥旧 $U$ 支持，并把同一剥离乘积运输到全部乘子。实际 profile 为：

| 实际对象 | u 次数 | Q 次数 | 总次数 | 项数 |
|---|---:|---:|---:|---:|
| 临时 $d$ 分子 | 73 | 38 | 75 | 1623 |
| 临时 $d$ 分母 | 65 | 33 | 66 | 1299 |
| 全部终端分母 LCM | 80 | 45 | 86 | 2142 |
| 左端与全七乘子的共同因子 | 4 | 2 | 4 | 11 |
| 仅剥旧已付乘积 | 15 | 12 | 20 | 120 |
| 最终 $W_{71}$ | 69 | 36 | 71 | 1432 |

共同因子不是假定单位：它同时精除普通恒等式的左端及全部七个右乘子，之后已重新作普通乘回。因此它的零集没有丢失。

最终精确身份为
$$
\boxed{W_{71}=\sum_{i=0}^6\widehat\Omega_i n_i
\quad\text{于 }A[\lambda,t],}                              \tag{8}
$$
全部七个实际乘子都非零，最终分母只含旧 $U$。对应分子关于几何变量 $(\lambda,t)$ 的次数是：

| 原分子 | 最终乘子分子的 $(\deg_\lambda,\deg_t)$ |
|---|---|
| $n_{E_2}$ | $(2,0)$ |
| $n_{E_1}$ | $(2,1)$ |
| $n_{N_1}$ | $(0,0)$ |
| $n_{E_3}$ | $(1,0)$ |
| $n_{NV}$ | $(1,0)$ |
| $n_{B,e}$ | $(2,1)$ |
| $n_{B,o}$ | $(2,1)$ |

(8) 在旧普通环中已经完整返回，故包括 $\Delta_t=0$、所有单头零面、重根和非约化基变换。这里没有把临时 $\Delta_t$ 逆保留为物理假设。

## 5. 完整 QQ 因式与对象身份

最终支持的规范 SHA256 为
$$
\text{9d114a9b0a0f045c91ee10c73859ab70424f2f37d01c0fa389ea365fdb00d0eb}.
$$
实际完整因式分解只有一个不可约因子 $F_{71}$，重数一：
$$
W_{71}=\frac{1}{2199023255552}F_{71}.                        \tag{9}
$$
该因子同样是双次 $(69,36)$、总次 $71$、$1432$ 项。其 profile SHA256 为
a928de8792a2ddef7591db730c224de7a5dcf42815d620dd2f87cac63367640f；
首一 profile SHA256 为
08a77364f6b683a42fc728a4f92e30aa6b8318686d4addd7d4be836018b1a13f。

完整因式乘积已乘回原 $W_{71}$，没有只保平方自由支持或从模素数删除分量。以上 SHA 固定已返回对象的身份，不替代原乘子证明；其数学来源是 (5)–(8) 及唯一实际完整返回。本篇及回执不保存巨大系数载荷。

非零不可约 $W_{71}$ 是必要支持，不是单位。执行的 newOriginalUnitReturns 为零，wholeBetaZeroExcluded 为 false。

## 6. 同一原图上的有限长度收紧

[已刊 C37 原覆盖](R150-appendix-unit211-Phi-zero-corrected-second-NV-head-bN-zero-original-C37-weight-cover.md)的准确正文 blob 为
357cbe11172383cc7269d1572a8d900a1241bb81。它在同一个 $A$、同一个整个 $\beta=0$ 图上给
$$
C_{37}=\Theta_2E_2+\Theta_EE_1+\Theta_NN_1,\qquad
(\deg_u,\deg_Q,\deg)C_{37}=(36,19,37).                       \tag{10}
$$
该非零多项式有 $396$ 项，profile SHA256 为
5326ba32a99959f83412ffdf36d71e254bc3278293b26d31b71d710d4c92cbd5。
原同 $f$ 到当前同 $\lambda$ 的仿射斜率 $2Qm/J$ 是旧单位，因此 (10) 正确运输到本篇 (4)，不新增头或范围。作者在本次成文时全文静读了 (10) 的既刊正文，没有重跑该源或 gcd。

(9) 的 QQ 不可约性及总次 $71>37$ 立即推出
$$
\gcd_{\mathbb Q[u,Q]}(W_{71},C_{37})=1.                     \tag{11}
$$
这是已付不可约性的纯推论，不是新执行的 Bézout，更不是二元单位理想声明。

精确双次为 $(69,36)$ 与 $(36,19)$。两式按各自精确双次作 $\mathbb P^1\times\mathbb P^1$ 齐次化，没有因度数虚填而增加无穷远边界因子；(11) 保证无公共有限曲线，而任一无穷远边界整曲线也不可能是两式的公共因子。故相交是适当的，其交长为
$$
69\cdot19+36\cdot36=2607.
$$
因此
$$
\operatorname{length}A/(W_{71},C_{37})\le2607.               \tag{12}
$$
若仅使用平面总次数，亦有较弱的 $71\cdot37=2627$ 上界。这里使用 (12) 的准确双次界。QQ 到复数的扩张保持零维性与长度，旧权局部化也只会减小长度。

既成全图原首一 $\lambda^3$ 与 $q_t$ 使原七式商至多六生成；它不依赖 $\Delta_t\ne0$。由 (8)、(10) 得
$$
\dim_{\mathbb Q}A[\lambda,t]/I_7
\le6\operatorname{length}A/(W_{71},C_{37})
\le15642.                                                  \tag{13}
$$
这是原商的 scheme 长度界，保全部重数。没有把这六个生成元称作自由基，也没有将 $\rho$ 或独立尺度 $U_0$ 计入；最后再作物理 $D$ 局部化只能减小已经有限的原商。

(13) 没有排除任一未返回原单位的剩余纤维。全部有限权域上的同点原条件仍需继续处理。

## 7. 唯一实际回执

作者已亲读全部 $11$ 条数学 JSON 记录及 driver 元数据，并核原 stdout 的完整字节身份。[完整实际回执](../notes/2026-11-29-unit211-Phi-zero-beta-zero-true-mean-t-head-three-by-twenty-one-joint-original-support-8542-execution.json)已保存为 Git blob
e3fbab5fff091d58de9c6f51322d7b6b499a9324；
$86178$ B，SHA256
65225c45c156d231694280edd56ec23f0fe8c1f232480d4c3d85348379088ef5。
另有[明确派生的小回执](../notes/2026-11-29-unit211-Phi-zero-beta-zero-true-mean-t-head-three-by-twenty-one-joint-original-support-8542-small-receipt.json)。

实际执行为本地 Linux terminal Python，非 Actions 数学 run：

- 源 commit 与 readCommit 均为 b65a0d5b257e274e91002b54e8da9d5bffac4361；本 driver 自身不作 pull；
- 起止 UTC：2026-11-29T00:49:44.257599+00:00 至 2026-11-29T00:50:33.360237+00:00；
- elapsed：$49.102621031001036$ 秒；峰值子进程 RSS：$160448$ KiB；exit：$0$；
- 原预算 $120$ 秒 / $1$ GiB，外层 $135$ 秒未触发；Python $3.12.14$，python-flint $0.9.0$；
- 原 stdout：$39730$ B，SHA256 3f8199bdf28ee967c759dd9ea5c4283fe7faac1b542a8708feb6077b1b15adfc；
- stderr 空，未解析 stdout 行为零，源调用次数严格为一；
- 数学最后阶段：$48.98437891800131$ 秒。

实际读到的根 README blob 为
99c5ad8d06e939e6cfbbab1afdeffa5463f15f18；
题目 README blob 为
5fbd905291dd044c88d35bd9c07ac0e586ff795a。

完整内层累计统计包括：精确多项式乘回 $12527$；原三坐标列返回 $21$ 组；伴随坐标返回 $3$；首一 $\lambda$ 除法 $31$；首一 $t$ 除法 $8$；全部终端分母乘回 $8$；全目标及七乘子共同因子乘回 $8$；普通终端完整身份 $3$；最终全七原返回 $1$；完整头因子与新支持因子各 $2$ 个乘积返回。

(1)、(5)、(8)、(9) 来自上述实际内层返回；(11)–(13) 是本篇依既成 $C_{37}$ 和实际 QQ 不可约性作出的纸面推论。两者在回执中明确区分，不将后者冒作程序曾完成的 gcd 或单位结论。

## 8. 保留的范围与后继

整个 $W_{71}=0$ 权支持、头零曲线及全部七原同点条件继续保留。新临时三元环境只在 $\Delta_t$ 开图使用；全图结论依赖已经完成的 (8)，不是稠密开图推论。对任何后续常数域、原正幂目标或更小几何图，都必须保留完整权分量、几何重数和原乘子。

已冻结的 H48 两范数同 $Q$ 目标没有恢复或换算法重算。本次也没有执行新的 $C_{37}$ 比较门、原有限域矩阵或正 $D$ 目标。有限长度是本次已完成工作的精确范围，不是原分支已空或普通 invariant-subspace problem 已解。
