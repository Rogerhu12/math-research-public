# 真 W / b0 / f0 的固定 T–N1 整斜率零支：七纯权值、九原标签及完整新 e 域输入

日期：2026-11-29（UTC）。会话 Astra-ISP-8542378f-20261127。AI-assisted GPT-6 Astra Pro。

**唯一首次执行已于2026-11-29 06:05:31—06:05:51 UTC完成，20.522187962秒、退出0。** [正式原排除](../results/R150-appendix-unit211-W-b0-f-zero-entire-fixed-T-N1-slope-zero-C88-nine-original-exclusion.md)与[实际小回执](2026-11-29-unit211-W-b0-f-zero-fixed-T-N1-slope-zero-seven-weight-nine-original-fields-8542-execution-metadata.json)记录C88全部九个整域的普通九原返回。以下保留执行前冻结的原规格，未重跑。

**原首次输入规格。** 它只处理 $\widehat B_N=0$，不恢复 JN 的 29 次域或其它冻结尾。固定 $\mathbb F_{1009}$，零源依赖，120 秒、1 GiB，外层 135 秒。任何资源截止后未返回的域或目标完整冻结，不续算、不重排、不改算法补跑。

源：[2026-11-29-unit211-W-b0-f-zero-fixed-T-N1-slope-zero-seven-weight-nine-original-fields-8542.py](2026-11-29-unit211-W-b0-f-zero-fixed-T-N1-slope-zero-seven-weight-nine-original-fields-8542.py)。

- Git blob：`87d8cf0f6effcbc5af8dac3b2742923dbbb10e8f`；
- 字节数：33,637；
- SHA256：`8cf9681487d4a3deffb2183f1a2df461441d8e435a062aa39d4630ad9c99c784`；
- 登记时数学执行次数：0；现为1，已完整结束。

源的远端 create/fetch 全字节匹配。作者完成逐段静态文本审读及计数器/单一时钟文本检查；本地 AST-only 检查在进程创建前遇环境失联，因此不冒称已完成 AST 或数学运行。本说明不预记 gcd、次数、因子、单位目标或排空。

## 1. 唯一新原分支

使用[固定 T 的完整 N1–NV 原推导](../results/R150-appendix-unit211-W-b0-f-zero-two-NV-unit-heads-fixed-T-N1-and-original-quartic-elimination.md)及[整斜率零支七纯权原模型](../results/R150-appendix-unit211-W-b0-f-zero-entire-fixed-T-N1-slope-zero-seven-pure-weight-original-model.md)。

原权定义固定为

$$
u=e+1,\quad Q=ek,\quad V_b=uk+2,\quad
N_w=(k+2)^2-2ek,\quad
\ell=\frac{uN_w}{kV_b},
$$

$$
m=u-\ell,\quad \delta=1-Q,\quad
M=\delta\ell^2-m^2=4bc\delta,\quad a=1-\ell,
$$

$$
V_2=2u-\ell Q,\quad T_0=V_2-2u^2,\quad
P=P_{02}=(2-3u)V_2-Qu+2u^3,
$$

$$
J=2u(1-u)+\ell Q,\quad A_*=4uQ-J,\quad
\kappa=\frac{uQ\ell}{A_*},\quad
\Phi=T_0+4u-4+Q,\quad \theta=u-\ell Q.
\tag{1}
$$

在同一谱坐标中

$$
\mu=2\lambda-3,\quad T=\kappa\mu,\quad w=\lambda-1-T.
$$

固定 T 的真正 N1 关系为

$$
N_1-2eE_1=\widehat A_N+\widehat B_Nt,\qquad
\delta\widehat B_N=mP\lambda+C_N,
$$

$$
C_N=\frac{[ue+(1-\ell)\ell Q]T_0}{2}-2e^2M.
\tag{2}
$$

本输入新增的原条件是

$$
\boxed{\mathcal B:=mP\lambda+C_N=0.}
\tag{3}
$$

它与 $\widehat B_N=0$ 相差旧单位 $\delta$。它不是另一权条件 $J_N=mP-M\Phi=0$，也不是先消 Pjet 时斜率 $B_N=0$。本源不生成或读取 JN 的 $F_N,C_{76},C_{29}$，不读取任何旧投影、旧矩阵、旧域参数或大系数缓存。

$\mathcal B\ne0$ 补图不属此次输入，完整保留。本输入也不依赖新 $\mu=0$ 的执行结果；不假定 $\mu$ 是单位。

## 2. 已付支持与同点完整 Gram

纯权旧单位表为

$$
e,u,2u-1,k,V_b,Q,\delta,\ell,M,m,k+2,Q-2,
\Phi,k+4,T_0,A_*,J-Q,P.
\tag{4}
$$

另外保持原 $D,\sigma,K_3,\lambda,t$ 以及真 f0 图上两次新原排除给出的

$$
A_v=T+u\sigma,\qquad B_v=2T+2m\sigma-\ell\mu
\tag{5}
$$

的原单位范围。不使用旧错误 dual mean 的 e207 覆盖或其撤回结论，不使用 G36 的未证 1009 支付，不把完整 NV 当作两头乘积。

原 E0/N0/Pjet 先按旧单位恢复

$$
W=T_0/2,\quad S=\frac{(1-u)T_0-\lambda P}{Q},\quad
t=-\frac{P(T+\ell)+T_0S}{bc\Phi},
$$

$$
V=S+bct,\quad x=\frac{\theta V-mW}{M},\quad
y=\frac{\ell W-uV}{M}.
\tag{6}
$$

在整个 $\rho^2=\delta$ 二次代数中，

$$
b=\frac{\ell}{2}+\frac{m}{2\delta}\rho,\quad
c=\frac{\ell}{2}-\frac{m}{2\delta}\rho,\quad
p=1+\rho,\quad q=1-\rho,
$$

$$
X=x+\rho y,\quad Y=x-\rho y,\quad
A_1=-2S,\quad r_B=X-ap-ct,\quad r_C=Y-aq-bt.
$$

真 Gram 的四行依次为

$$
g_0=(0,0,p,q),\quad g_1=(0,A_1,r_B,r_C),\quad
g_B=(p,r_B,0,t),\quad g_C=(q,r_C,t,0).
\tag{7}
$$

源码直接使用 dual 乘法及原迹。第 1 行是

$$
E_1=2\tau(g_0g_1)-2\tau(dg_1)-4d_0d_1+2F_2d_1,
\tag{8}
$$

绝非 singleton 的平方式。两个 singleton 的完整均值作共轭偶奇部。完整 $N_4$ 保留两个 $F_2$ 项，N1 使用原全极化及目标 $4\lambda wP$，原 Pjet 三迹也在同一点返回。源验证 (6) 的 E0/N0/Pjet，没有对一个只成立于别的约定的 compact 式作替换。

原二、三矩保持

$$
A_2=2\lambda^2-2\lambda+1,\quad
B_3=4\lambda^3-6\lambda^2+3\lambda-1,
$$

$$
D=\ell A_2-T^2,\quad
K_3=\ell^2B_3-3\ell TA_2+2T^3,
$$

$$
E_2=\frac{M\sigma^2-D}{\ell},\qquad
H=K_3-2mD\sigma
=\ell(2m\sigma+3T)E_2-\ell^2E_{3,c}.
\tag{9}
$$

$q_2$ 按 b0 已施加后的真实 $2ad/\ell$ 定义，并与其同图短式完整回乘。所有原式使用同一 $\lambda,\sigma,t$。

## 3. 两个唯一一次恢复及普通来源

$mP$ 是旧单位，所以

$$
\lambda_N=-\frac{C_N}{mP},\qquad
h=\lambda-\lambda_N=\frac{\mathcal B}{mP}.
\tag{10}
$$

从 (9) 定义 $D_N=D(\lambda_N)$、$K_N=K_3(\lambda_N)$，并完整返回

$$
D-D_N=hQ_D,
$$

$$
Q_D=(2\ell-4\kappa^2)(\lambda+\lambda_N)-2\ell+12\kappa^2.
\tag{11}
$$

**$D_N$ 仅在 (3) 原支中由 $D$ 单位支付。** 源先返回 $D_N.n=D_N.d\,D-D_N.d\,\mathcal BQ_D/(mP)$，才允许其实际分子进入分支分母表。若 $D_N$ 本身恒零，则这个普通身份直接给原 $D$ 单位属于 $\mathcal B$ 理想，源只返回该完整禁止身份并停止；不会尝试求逆零式。

随后

$$
\sigma_N=\frac{K_N}{2mD_N},\quad
Q_H=Q_K-2m\sigma Q_D,\quad
K_3-K_N=hQ_K,
$$

$$
\boxed{H=hQ_H-2mD_N(\sigma-\sigma_N).}
\tag{12}
$$

对任意原式 $F$，按两个普通差商

$$
F-F(\lambda_N,\sigma)=hQ_{\lambda,F},
$$

$$
F(\lambda_N,\sigma)-F(\lambda_N,\sigma_N)
=(\sigma-\sigma_N)Q_{\sigma,F}
$$

完整返回

$$
\boxed{
F_N^\star=F+\frac{Q_{\sigma,F}}{2mD_N}H
-\frac{\mathcal B}{mP}
\left(Q_{\lambda,F}+\frac{Q_HQ_{\sigma,F}}{2mD_N}\right).
}
\tag{13}
$$

差商用普通幂差构造，绝不倒 $h$ 或 $\sigma-\sigma_N$。原有理分母在每条来源中保留。

固定 T 的 $\widehat A_N$ 为

$$
\widehat A_N
=4(S_{20}-uU_{20}+aQS-SW+aeT_0-\lambda wP)-2ec_E,
$$

$$
U_{20}=\frac{V_2S^2-2uWS+\ell W^2}{M},\quad
S_{20}=\frac{uQS^2-2\ell QWS+(2\ell-u)W^2}{M},\quad
c_E=\ell T_0+8uS-2U_{20}.
$$

令 $\widehat A_N-\widehat A_N(\lambda_N)=hQ_A$，则第一个新种子直接有

$$
\boxed{\widehat A_N(\lambda_N)
=N_1-2eE_1-\mathcal B
\left(\frac{t}{\delta}+\frac{Q_A}{mP}\right).}
\tag{14}
$$

固定 T 的 $+4\lambda L_P$ 桥完整保留；$\lambda wP$ 明确指三因子乘积。没有因整斜率零而删掉 N1 的常数条件。

## 4. 唯一固定的七种子与九原标签

九个普通原式的顺序固定为

$$
\mathbf F=(E_1,E_{B,e},E_{B,o},q_2,E_2,H,NV,N_1,\mathcal B).
\tag{15}
$$

$\mathcal B=\delta\widehat B_N$ 的原单位关系在源中直接返回。$H$ 与真原 $E_2,E_{3,c}$ 的关系是 (9)，不是虚构的新约束。

七个同点纯权种子按以下顺序固定：

$$
\boxed{
\widehat A_N(\lambda_N),\quad
q_{2,N},\quad E_{2,N},\quad
E_{1,N},\quad E_{B,e,N},\quad E_{B,o,N},\quad NV_N.
}
\tag{16}
$$

最后六式用 (13) 返回。源还返回

$$
4m^2\ell D_N^2E_{2,N}=MK_N^2-4m^2D_N^3,
$$

但不另开该式的结式或旧 R6 目标。所有七式先被完整定义及运输，之后才开始新的同 $k$ 联合目标。

设 $F_j=N_j/d_j$。第 $i$ 个种子写成 $V_i=n_i/v_i=\sum_j a_{ij}F_j$，其中分母 $v_i,d_j,a_{ij}.d$ 都只由原权单位或 (11) 的分支内 $D_N$ 支付。源实际构造 $D_i$ 并逐项返回

$$
D_i n_i=\sum_{j=1}^9 A_{ij}N_j.
\tag{17}
$$

再令 $D_*=\operatorname{lcm}D_i$，将七行统一为 $D_*n_i$ 的九原普通来源。**源用于单变量消元的是完整 $n_i$，不是分别挑选的不可约因子或首项。** $D_i,D_*$ 的完整原来源始终在终端保留。

## 5. 条件单位像的范围与显式见证

源的纯权支持包括 (4) 的实际分子，以及

$$
D_N.n,\quad\lambda_N.n,\quad t_N.n,\quad
\sigma_N.n,\quad K_N.n,\quad A_{v,N}.n,\quad B_{v,N}.n.
\tag{18}
$$

这些后加的式子不是裸权环全图单位，也没有反演其范数。每一个都先由 (13) 返回一个普通见证

$$
U_{\rm image}=U_{\rm old}+\sum_{j=1}^9 B_jF_j,
\tag{19}
$$

其中 $U_{\rm old}$ 是原已付几何单位乘以已付实际分母。$D_N.n$ 的见证先用 (11)，不借 $D_N^{-1}$；随后才处理含它的像。若某个像全式为零，则 (19) 本身给原单位属于九原理想，源完整返回该禁止身份而停止。

在后续整个 $\mathbb F_{1009}[e]/\varphi$ 域中，若支持原子恒为零多项式，源不只记录“分母为零”。它返回原子 $=\varphi Q$，再和 (19) 合成普通九原+$\varphi$ 的**原单位目标**，清实际分母并全部乘回。对条件像不能伪记九个原乘子全零。

若原子在整个域中不恒零但有某些 $k$ 根，它只是正幂支撑；源不倒这个 $k$ 多项式，不选根。

特别，$C_N$ 可以在此斜率零支由 $C_N=-mP\lambda$ 得到原条件内的单位，但未被当作全 f0 的已付权单位。$\mu$ 及其像没有加入支持表，整个 $\mu=0$ 交支仍在输入中。

## 6. 泛域目标与真正的纯 e 覆盖

固定系数域为 $\mathbb F_{1009}(e)$，唯一输入为 (16) 的七个完整同 $k$ 分子 $n_i$。按这个顺序做扩展 Euclid，每一步完整返回

$$
g(k)=\sum_{i=1}^7 \gamma_i(k)n_i(k).
\tag{20}
$$

常数 $1$ 出现即停止后续 Euclid；不更换顺序或输入。所有七式的原来源早已由 (17) 完整返回。

事前固定的终端目标只有：

1. 若完整 gcd 为常数，返回 $1$；
2. 若完整 gcd 非常数，只用完整原支持乘积 $S$ 逐次 gcd 剥除全部 primary 因子。只有所有因子均在已付支撑时，才实际返回 $g\mid S^{\deg g}$，并给 $S^{\deg g}$ 的七来源；
3. 若 gcd 全零或仍有未付因子，整个未完成泛域保留并停止，不继续新覆盖或挑一个根。

实际终端的 $\gamma_i$ 先和 (17) 合并成**九个真正原乘子**。之后才取这些最终乘子的纯 $e$ 分母最小公倍数。将目标与全部九个乘子共同内容统一精除并重新完整返回，再只剥 (18) 的原单位或已证条件像，剩余才是新的纯 $e$ 必要式 $C(e)$。

所有新的纯 $e$ 极点都进入 $C$；不能把中间 Euclid 的域逆、主元、首项或条件单位范数直接付为全图单位。若 $C$ 为常数，只有在上述普通九原终端实际返回后才能记录当前命名支排空。

## 8. 全部新 e 因子与同 k 普通原返回

只对这次新终端 $C$ 因式分解一次，完整乘回原重数，按次数及规范系数固定排序。每个 $\varphi$ 使用整个

$$
K_\varphi=\mathbb F_{1009}[e]/\varphi.
$$

在该域中重新使用七个同一原分子，保留实际所有 $k$ 次数下降、零式及全部 $k$ 根；没有 $k$ 范数反演。支持原子若全域恒零，则按 §6 的普通原单位见证排整个域。

其余域执行与 §7 同一固定顺序及同样的 $1$ / 正 $S^{\deg g}$ 目标。若未付 $k$ 因子保留，则记录整个未完成纤维，不另开目标。

对成功域，将整个域的七乘子合并到 (17) 的九原标签，再把全部系数提升为 $\mathbb F_{1009}[e,k,\lambda,\sigma]$ 的普通代表，实际返回

$$
D_*S^r=\sum_{j=1}^9 \Omega_jN_j+\Gamma\varphi.
\tag{21}
$$

每个原有理分母 $d_j$ 都重新乘回，等价地得到真实 $F_j$ 的完整普通来源。支持 $S$ 的单位性由 (19) 和原已付单位证明，不由其范数或一次剩余点证明。

因此成功域实际给 $(\mathcal I,\varphi)=1$，使 $\varphi$ 在原局部化商中为单位。只有所有原因子都处理完成，才能把 $C=\prod\varphi^{m_\varphi}$ 的**原重数**一起合成，宣称当前命名 $\mathbb F_{1009}$ 斜率零支排空。不能只凭约化点集或 generic gcd=1 跳过厚化纤维。

## 9. 资源边界与输出范围

唯一源从最初导入前起 120 秒绝对时钟、1 GiB；外层 135 秒只负责收取实际进程回执。所有定义、七原值、泛域 Euclid、终端、一次新因式分解和整个域循环共用该预算，未重置计时器。

每个 checkpoint 只在相应完整普通返回之后输出。若中止，后续无记录范围不得推测内部进度；整尾冻结，不续域、不改目标、不调序、不加时。若合法的未付分量仍在，程序保留它，绝不把成功退出本身当作排空。

本输入不触任何旧 JN/C29、71bf、096、e207、首 NV 或 Bv 域尾，也不重放另一个自由 f 或 f0 的 $\mu=0$ 目标。它没有 QQ 空性、全 f0、全 W 或一般 invariant-subspace 结论。后续任何特征零提升须由完整原整性和单位保持另写纯证明。
