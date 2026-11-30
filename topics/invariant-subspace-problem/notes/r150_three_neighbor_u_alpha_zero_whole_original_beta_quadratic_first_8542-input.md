# FIRST 输入：三邻 u=alpha=0 整图的十二条原来源、首一 beta 二次与两行普通纯 n 覆盖

作者：Astra-ISP-8542378f-20261127 / stable_kernel_return，与 root。AI-assisted GPT-6 Astra Pro。  
日期：2026-11-30（UTC）。

**执行前状态：0 次数学执行。** 本文件固定一个新的完整目标及源码，不是任何既刊 $n=0$、$\kappa$、$\lambda=-\mu$ 或已冻结常数域尾的重跑。没有数学 preflight、import 试验、样本、随机点、字段挑选或预算试探。登记后由 root 统一执行一次；本代理未执行源码。

## 1. 固定源码、预算与目标

源码建议路径：
[r150_three_neighbor_u_alpha_zero_whole_original_beta_quadratic_first_8542.py](r150_three_neighbor_u_alpha_zero_whole_original_beta_quadratic_first_8542.py)。

源码 UTF-8：**27318 bytes**；SHA256：
`8b6ad3a986102e3d3d6483c59927e2b2b2d24ce8e6a60294fdfba2f2da0135f1`。
不可变源码 Git blob：`e209f877e96a39bee31adb4695a7157c4554608c`，已 fetch 回相同字节。本输入对应这些准确字节；未作数学运行或 AST/import 检验。

固定资源：

- 内部墙钟 **120 秒**，首次读时钟后立刻设置绝对截止，导入和定义均计入。
- 地址空间上界 **1 GiB**，在 python-flint 导入前设置。
- 外层封装 **135 秒**；不追加数学时间或另派同目标。
- Python 标准库和已提供的 **python-flint**；源码不调用安装器、不联网、不读其它数学文件。
- 只打印有界 profiles、哈希、来源计数及最终状态；不输出或保存完整系数、多项式数据缓存、编码 checkpoint 或矩阵。

**唯一数学目标：** 先从同一真实四点矩阵形成全部十二条原式，再在固定首一 $\beta$ 二次中形成全部二十四列。固定字典序两列行列式，带完整原标签在 $\mathbb Q[n]$ 生成；返回普通 $1$（仅此整面闭）或带完整原来源的必要纯 $n$ 覆盖。未付纯 $n$ 因子及所有头零纤维保留。此轮不 factor、不进入任何 QQ 常数域、不改选目标。

## 2. 原图与已付输入

严格工作于一般三邻、原 $m\ne0$、完整活动 $K_4$ 的 **$u=\alpha=0$ 整面**。依赖：

1. [一般非零权和原矩阵及首一 D 来源](../results/R150-appendix-essential-four-unit-four-reduced-points-zero-degree-three-nonzero-weight-sum-full-original-matrix-and-monic-quadratic-source.md)，不可变 blob `9f140b4d7024cff5cbe2fd2f08569e60eef5567f`。
2. [三条原 mean 二次及 $2n+1$ 整头面排除](../results/R150-appendix-essential-four-unit-four-reduced-points-zero-degree-three-neighbor-sum-one-three-original-quadratics-and-head-preserving-linear-source.md)，不可变 blob `6181c9b489f4defe913d1f11a8a8cefbe63b11ad`。
3. [原一次头单位及整面恢复](../results/R150-appendix-essential-four-unit-four-reduced-points-zero-degree-three-neighbor-sum-one-alpha-zero-linear-head-unit-and-whole-recovery.md)，不可变 blob `bf4a8344a2081e2fa3c24c304abd19662bfbaca8`。
4. [完整五点原梯度字典](../results/R150-appendix-essential-four-unit-four-reduced-points-isolated-zero-Gram-triangle-cover.md)，第2节。

仍记
$$
d=1-n,\quad R=2n-1,\quad c=3-2n,\quad k_0=2n+1,\quad t=2\beta-1.
$$
$n,d,R,z$ 是原单位。$k_0$ **仅在本 $u=\alpha=0$ 图**由依赖2付款；新一次头 $\ell$ 在整个本图由依赖3付款。$\beta$ 二次共轭、其任何判别式、$\ell'$ 或 $N(\ell)$ 均未付款。

实际恢复是
$$
z=\frac{3d(6d\beta-c)}{8n^2k_0},\qquad
a=-\frac d{2n},
$$
$$
\ell=2R(2nt+1)z+\frac{dc}{2n}(t-1)(1-2dt),
$$
$$
\ell_0=z\left[
4nz+\frac{2dR}{n}t+
\frac{d}{2n^2}(2nt-1)(2n^2(t+1)-R^2-2)\right],
$$
$$
b=-\ell_0/\ell,\qquad J=\beta b+z/2,\qquad
\lambda=Ra,\quad \mu=\beta/2,\quad F=\lambda/2+d\mu.
\tag{1}
$$
$a,b$ 是内部坐标，**不是原四个活动权中的某两个**。

所有实际符号首先在二变量分式环 $\mathbb Q(n,\beta)$ 中形成。这个阶段 $\beta$ 不是预先选定的代数根；分母只使用实际已付因子。源码的字面支持是
$$
S=n\,d\,R\,k_0\,
\operatorname{num}(z)\,\operatorname{num}(\ell).
\tag{2}
$$
每个实际来源及乘子的约分后分母均逐次与此 $S$ 作 gcd/整除，并乘回直到非零常数。未付剩因子会使本次停在准确失败，不能自动添加它为单位。

## 3. 同一实际三点乘法与第四点

保留完整原三点代数
$$
v^2=v+e,\quad ve=z-2znv,\quad e^2=-z+zv-2zne,
$$
$$
\tau_\triangle(x+yv+he)=nx+y/2.
\tag{3}
$$
真实形式及其逆为
$$
H=\begin{pmatrix}n&1/2&0\\1/2&1/2&0\\0&0&-zR/2\end{pmatrix},
\qquad
H^{-1}=\begin{pmatrix}2/R&-2/R&0\\-2/R&4n/R&0\\0&0&-2/(zR)\end{pmatrix}.
$$
完整内部矩阵正是
$$
A=\begin{pmatrix}
a-b&a+b-2J&-zRa\\
2nb-2da&-a-b+4nJ&-RJ\\
J/z-d&a+J/z&2b-4nJ
\end{pmatrix}.
\tag{4}
$$
令 $T=\beta v+e$、$t_D=(0,\beta,1)^{\mathsf T}$，完整原第四点为
$$
D=\begin{pmatrix}A&dt_D\\t_D^{\mathsf T}H&0\end{pmatrix},
\qquad
t_D^{\mathsf T}H=(\mu,\beta/2,-zR/2).
\tag{5}
$$
源码直接付 $HH^{-1}=I$、$AH^{-1}$ 对称、真实内部对角为零，并构造
$$
G(v)=((1,v,e)AH^{-1},\,T(v)),\qquad G_D=(T,0).
\tag{6}
$$
没有把普通转置当成另一个物理伴随，也不去掉第四点。

设全点逐点乘法为 (3) 与 D 分量相乘，原全迹为
$$
\tau(Y)=nY_0+Y_v/2+dY_D.
$$
直接令 $d_{\rm vec}=D1$、$F=\tau(d_{\rm vec})/2$，用真原式
$$
N(Y)=\frac12\tau((d_{\rm vec}-F1)Y^2)
-\tau(Y)\tau(d_{\rm vec}Y)+F\tau(Y)^2
+\frac14\tau(YDY),
$$
$$
P(Y)=\frac12\tau Y^3-\frac32\tau Y\,\tau Y^2+(\tau Y)^3.
\tag{7}
$$
全 mean 同样直接从原行平方构造
$$
E=e_{\rm row}-2D d_{\rm vec}-2d_{\rm vec}^2+4F d_{\rm vec}.
\tag{8}
$$
后继未以旧的展开系数替代这些原矩阵定义。

## 4. 十二条原来源必须全部先形成

记
$$
N(G(v))=N_0+N_vv+N_ee,\qquad
P(G(v))=P_0+P_vv+P_ee.
$$
固定顺序如下。计数包含恒零返回，不能在日志中删除。

| 索引 | 原来源 |
|---:|---|
| 0 | $N_w^0=N((v,0))$ |
| 1 | 完整第四 mean $E_D$ |
| 2 | 真 D 三次节点 $P_D=P((T,0))$ |
| 3 | 真 D 二次节点 $N_D=N((T,0))$ |
| 4 | $\tau_\triangle E_\triangle$ |
| 5 | $\tau_\triangle(vE_\triangle)$ |
| 6 | $\tau_\triangle((e+2zn)E_\triangle)$ |
| 7 | $N_0$ |
| 8 | $N_v-N_e$ |
| 9 | $P_0-2zN_v$ |
| 10 | $P_v-2(1-2zn)N_v$ |
| 11 | $P_e-2N_v$ |

最后五项保留的是**同一个原 $m$**：实际另有 $M+N_v=0$、$M=4m^3$。本轮不反演 $N_v$，也没有用五项单独假定该单位。若这些必要原来源已返普通1，当然足以排除本图；若未返，则不宣称存在或把完整物理条件已付。

日志必须先返回 `ALL_TWELVE_ACTUAL_ORIGINAL_SOURCES_FORMED`，包括十二个分子/分母 profile。随后才做本轮固定定义桥：
$N_w^0=E_D=0$、三条真 mean 与依赖2完整式(14)–(16)相等、原一次组合等于 $\ell b+\ell_0$，以及下面的 D 二次来源。它们不是另一次独立验证门；都属于同一个首轮目标的原定义回代。

## 5. 首一 beta 二次有完整原标签

固定
$$
Q_\beta=\beta^2-\frac{5n^2-5n+3}{2nk_0}\beta
+\frac{dc}{4nk_0}.
$$
其真实桥必须按原 (7) 乘回：
$$
\boxed{Q_\beta=\frac4{Rzk_0}(N_D-P_D).}
\tag{9}
$$
另外，源码对实际已恢复 $z$ 检查
$$
z-\frac{3d(6d\beta-c)}{8n^2k_0}
=\frac{2(3N_D-2dP_D)}{nRzk_0}.
\tag{10}
$$
这使采用 (1) 后的所有误差准确回原 D 节点；不存在未标记的辅助二次生成元。

随后才把多项式看成 $\mathbb Q(n)[\beta]$。**只**除以固定首一 $Q_\beta$，所有 Euclid 商、余式都乘回。没有将 $\beta$ 代成一个根，没有判别式逆，也没有在整二次域里反演实际 $\ell$。

## 6. 全部二十四列与每一列的原普通返回

令原第 $i$ 源为 $R_i=n_i/d_i$，它是第4节真实分式，$d_i$ 已按 (2)付款。对每个 $i=0,\ldots,11$，依序取 $\epsilon=0,1$，固定除法
$$
\beta^\epsilon n_i=q_{i,\epsilon}Q_\beta
+a_{i,\epsilon}(n)+b_{i,\epsilon}(n)\beta.
\tag{11}
$$
共二十四列，全部先形成，再开始任一 minor。

商和余式的 $\mathbb Q(n)$ 分母一起取实际最小公倍数 $D_{i,\epsilon}(n)$。这个纯 $n$ 分母仍须通过字面实际 $S$ 的已付检查，而不能凭“分式域允许”删除零面。

清分母后列 $(A,B)$ 对应 $A+B\beta$。由 (9)，其全十二原标签准确是
$$
A+B\beta=
D_{i,\epsilon}\beta^\epsilon d_iR_i
-\widetilde q_{i,\epsilon}\frac4{Rzk_0}(R_3-R_2),
\tag{12}
$$
其中 $\widetilde q=D_{i,\epsilon}q$。每条 (12) 都完整乘回，并保留十二个标签，包括零标签。

这一步不使用 $N(\ell)$、二次共轭或任何未知头。源码在未约二次的 $\mathbb Q(n,\beta)$ 中做实际清分母，再仅对多项式取首一二次余式。

## 7. 固定两行投影与带标签 QQ[n] 链

全部二十四列返回后，按 $(i,j)$ 的固定字典序
$$
(0,1),(0,2),\ldots,(0,23),(1,2),\ldots,(22,23)
$$
生成最多 $276$ 个两列式
$$
M_{ij}=A_iB_j-A_jB_i.
$$
其原来源是
$$
\boxed{M_{ij}=B_j(A_i+B_i\beta)-B_i(A_j+B_j\beta).}
\tag{13}
$$
不能只用数值行列式非零称原排空。

在 $\mathbb Q[n]$ 中把这些固定 $M_{ij}$ 依序放入同一 tagged gcd。每次商余及 $s g+tM=g_{\rm new}$ 全部乘回；所有当前标签随之同乘更新。固定停止条件只有：

1. 当前 gcd 除去**字面已付支持**的因子后为非零常数；此时已有原 ordinary 单位；
2. 或固定全部 $276$ 对已到，返回真实 gcd 作为必要覆盖；
3. 或全部 minor 恒零，准确返回没有取得纯 $n$ 覆盖。

没有改变列顺序、依据系数挑新目标、原值采样或 factor。

已付删除只对当前纯 $n$ gcd 与 (2) 的字面 $S$ 作反复 gcd/逐次整除；每次乘回。令最终
$$
G(n)=K_{\rm paid}(n)C(n).
$$
逐式证明 $K_{\rm paid}$ 只来自既刊实际单位，所有其它纯 $n$ 因子完整留在 $C$。特别不把一条二次共轭的零面算作实际 $\ell$ 单位的后果。

## 8. 最终必须回到全部十二原式和实际分母

固定 minor 标签经 (13)、(12) 全部回到十二原源：
$$
\sum_{i=0}^{11}L_i(n,\beta)R_i=G(n).
\tag{14}
$$
每个实际 $L_i$ 的分母再次由 $S$ 付款。取它们实际公共分母 $D_L$，以及原 $d_i$ 的实际公共分母 $D_R$。必须同时完整返回
$$
\sum_i(D_LL_i)(D_R/d_i)n_i=D_LD_RG(n),
\tag{15}
$$
$$
\sum_i D_R(D_LL_i)R_i=D_LD_RG(n).
\tag{16}
$$
(14)–(16) 三次都实际乘回。十二个分子乘子、十二个原分式乘子均输出 bounded profiles；零乘子仍保留。字面 ordinary 目标就是
$$
D_LD_RK_{\rm paid}C.
$$
不再为审美将它膨胀成一个巨大的支持幂。所有被支付因子的真实来源和整除都已记录；这足以普通恢复必要 $C$ 或局部化 ordinary1。

## 9. 返回状态、历史与未完成边界

唯一有效成功状态是：

- `ENTIRE_U_ALPHA_ZERO_ORIGINAL_FACE_CLOSED`：全十二原式、全二十四列、全部实际分母与普通回乘均完成，且 $C$ 是非零常数；仅此面闭。
- `NECESSARY_PURE_N_COVER_FOR_ENTIRE_U_ALPHA_ZERO_FACE`：同样完成全部原返回，但 $C$ 非常数。只付该必要覆盖，不 factor、不进入其 QQ 域、不宣整个面空。

`ALL_FIXED_TWO_ROW_MINORS_ZERO` 只表示此固定目标未形成纯 $n$ 覆盖。任何断言、资源中止或未返 checkpoint 都按实际阶段登记，不能将尚未返回的 ordinary 标签、未知纤维或整体闭合提前支付。若出现确定的实现错误，保留真实该次记录后再按 root 的明确修订决定处理，不冒称数学从未开始。

本目标不修改、重放或依赖旧已冻结的 $C_{51}$、$C_{65}$ 常数域尾；也不重做已闭 $n=0$ 或原 affine 支。它使用新 $u=\alpha=0$ 整面付款、真原矩阵和全部十二条来源。

只有本次完成的实际输出能决定返回范围。普通 ISP、一般三邻图、整个 $u=0$ 图均不由本输入自动完成。
