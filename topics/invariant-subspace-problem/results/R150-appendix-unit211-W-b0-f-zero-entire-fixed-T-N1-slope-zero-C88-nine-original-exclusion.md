# 真 W / b0 / f0：整固定 T–N1 斜率零支的 C88 与九个完整原域排除

日期：2026-11-29（UTC）。会话 Astra-ISP-8542378f-20261127。AI-assisted GPT-6 Astra Pro。

**结论。** 在当前真正的 $\mathbb F_{1009}$ W/b0/f0 原单位图中，固定谱 $T$ 的 N1 斜率 $\widehat B_N$ 整零支已由唯一新执行完整排除。泛域返回新的纯 $e$ 原理想元素 $C_{88}$，其九个完整不可约常数域全部返回普通九原式加对应因子的单位目标；原重数 $2,3$ 一并保留。因此，在该原图上
$$
(E_1,E_{B,e},E_{B,o},q_2,E_2,H,NV,N_1,\delta\widehat B_N)=(1).
\tag{1}
$$
这也使 $\widehat B_N$ 在当前真 f0 原商中成为单位。结论不是整个 f0 或整个 W 为空；本文不作特征零或一般不变子空间结论的自动提升。

本篇依据已刊[整斜率零支的七纯权原模型](R150-appendix-unit211-W-b0-f-zero-entire-fixed-T-N1-slope-zero-seven-pure-weight-original-model.md)、[固定 T 的完整 N1–NV 身份](R150-appendix-unit211-W-b0-f-zero-two-NV-unit-heads-fixed-T-N1-and-original-quartic-elimination.md)，以及本次[唯一源](../notes/2026-11-29-unit211-W-b0-f-zero-fixed-T-N1-slope-zero-seven-weight-nine-original-fields-8542.py)、[事前输入](../notes/2026-11-29-unit211-W-b0-f-zero-fixed-T-N1-slope-zero-seven-weight-nine-original-fields-8542-input.md)和[精简实际回执](../notes/2026-11-29-unit211-W-b0-f-zero-fixed-T-N1-slope-zero-seven-weight-nine-original-fields-8542-execution-metadata.json)。所有 76 条实际数学记录已全文读取；本文没有执行或续算任何数学源。

## 1. 原图、原斜率和九个真实来源

记 $e=u-1$，原权坐标保持
$$
Q=ek,\quad V_b=uk+2,\quad
\ell=\frac{u[(k+2)^2-2ek]}{kV_b},\quad m=u-\ell,
$$
$$
\delta=1-Q,\quad M=\delta\ell^2-m^2=4bc\delta,\quad
V_2=2u-\ell Q,\quad T_0=V_2-2u^2,
$$
$$
P=P_{02}=(2-3u)V_2-Qu+2u^3,\quad
J=2u(1-u)+\ell Q,\quad A_*=4uQ-J,
$$
$$
\Phi=T_0+4u-4+Q,\quad \theta=u-\ell Q,\quad
\kappa=\frac{uQ\ell}{A_*}.
\tag{2}
$$
同一谱坐标中 $\mu=2\lambda-3,\ T=\kappa\mu,\ w=\lambda-1-T$。本次输入不使用 $\mu$ 的单位性。

纯权旧单位为
$$
e,u,2u-1,k,V_b,Q,\delta,\ell,M,m,k+2,Q-2,
\Phi,k+4,T_0,A_*,J-Q,P.
\tag{3}
$$
还保持原 $D,\lambda,t,\sigma,K_3$ 的已刊单位范围，以及当前真 f0 原图上两次独立原排除所支付的
$$
A_v=T+u\sigma,\qquad
B_v=2T+2m\sigma-\ell\mu.
\tag{4}
$$
这里的 $B_v$ 来源是纠正 dual 行后真正完成的原 N1 排除，不是已撤回的旧 e207 泛域覆盖。没有使用 G36 的未证 1009 支付，完整 NV 也没有被替换成两头的乘积。

固定 T 的真正身份是
$$
N_1-2eE_1=\widehat A_N+\widehat B_Nt,\qquad
\mathcal B:=\delta\widehat B_N=mP\lambda+C_N,
$$
$$
C_N=\frac{[ue+(1-\ell)\ell Q]T_0}{2}-2e^2M.
\tag{5}
$$
先消 Pjet 后的另一斜率与 (5) 不同；固定 T 的误差桥 $N_{1,\mathrm{fixed}}-N_{1,P}=+4\lambda L_P$ 已完整保留。本文处理 $\mathcal B=0$，不处理另一个纯权条件 $J_N=mP-M\Phi=0$，也不恢复该条件的 29 次冻结尾。

九个普通原式按唯一源码顺序固定为
$$
\mathbf F=(E_1,E_{B,e},E_{B,o},q_2,E_2,H,NV,N_1,\mathcal B).
\tag{6}
$$
其中 $E_1$ 是真正 dual 行
$$
E_1=2\tau(g_0g_1)-2\tau(dg_1)-4d_0d_1+2F_2d_1;
\tag{7}
$$
两个 singleton 均值才使用各自的平方式，然后取共轭偶奇部。源码在整个 $\rho^2=\delta$ 代数中构造真 Gram；完整 $N_4$ 保留两个 $F_2$ 项，N1 使用原全极化和同点目标 $4\lambda wP$。

原矩条件为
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
\tag{8}
$$
所以 H 始终具有真实二、三矩来源。$q_2$ 采用 b0 已施加后的原 $2ad/\ell$ 定义，并和同图短式完整回乘；没有从不同谱变量拼接同根条件。

## 2. 两个一次恢复与全部条件单位的付款

原 E0/N0/Pjet 用 (3) 中的单位恢复
$$
W=T_0/2,\quad S=\frac{(1-u)T_0-\lambda P}{Q},\quad
t=-\frac{P(T+\ell)+T_0S}{bc\Phi},
$$
$$
V=S+bct,\qquad
x=\frac{\theta V-mW}{M},\qquad
y=\frac{\ell W-uV}{M}.
\tag{9}
$$
特别 $P_{\rm jet}-3wP=3[P(T+\ell)+T_0S+bc\Phi t]$，使用的是准确的 $1-u$ 原 N0 常数。

$mP$ 为旧单位，因此
$$
\lambda_N=-\frac{C_N}{mP},\qquad
h=\lambda-\lambda_N=\frac{\mathcal B}{mP}.
\tag{10}
$$
令 $D_N=D(\lambda_N)$、$K_N=K_3(\lambda_N)$。源码先普通返回
$$
D-D_N=hQ_D,\quad
Q_D=(2\ell-4\kappa^2)(\lambda+\lambda_N)-2\ell+12\kappa^2.
\tag{11}
$$
在 $\mathcal B=0$ 商中 $D_N=D$，所以它由[原 D 单位](R150-appendix-unit211-W-b0-entire-D-positive-exclusion-and-three-1009-units.md)支付。**$D_N$ 没有被当成裸权环全图的单位。** 实际分子见证在任何 $D_N$ 逆出现之前返回。

继续取普通差商 $K_3-K_N=hQ_K$，则
$$
Q_H=Q_K-2m\sigma Q_D,\quad
\sigma_N=\frac{K_N}{2mD_N},
$$
$$
H=hQ_H-2mD_N(\sigma-\sigma_N).
\tag{12}
$$
这给同一 $\lambda$ 下唯一的 $\sigma$，包括原非约化厚度。$E_2$ 仍独立保留，没有只取 $\sigma^2=D/M$ 的某一根。

对任意原式 F，定义普通幂差商
$$
F-F(\lambda_N,\sigma)=hQ_{\lambda,F},\qquad
F(\lambda_N,\sigma)-F_N^\star=(\sigma-\sigma_N)Q_{\sigma,F}.
$$
源码逐项返回
$$
F_N^\star=
F+\frac{Q_{\sigma,F}}{2mD_N}H-
\frac{\mathcal B}{mP}
\left(Q_{\lambda,F}+\frac{Q_HQ_{\sigma,F}}{2mD_N}\right).
\tag{13}
$$
没有反演 $h$、$\sigma-\sigma_N$ 或未知新首项。

完整支持表还含 $D_N,\lambda_N,t_N,\sigma_N,K_N,A_{v,N},B_{v,N}$ 的实际分子。后六个像各有实际普通见证：它等于“原单位乘已付实际分母”加九原式组合。先用 (11) 付 $D_N$，再使用含 $D_N$ 的像，故没有循环付款。全部六个条件像见证及原分母检查已返回。它们只在当前原条件商内为单位；其未知范数没有被反演。

## 3. 七个同点纯权种子的实际完整来源

七个固定种子依次是
$$
\widehat A_N(\lambda_N),\
q_{2,N},\ E_{2,N},\ E_{1,N},\
E_{B,e,N},\ E_{B,o,N},\ NV_N.
\tag{14}
$$
最后六式由 (13) 运输。第一个种子使用普通差商
$\widehat A_N-\widehat A_N(\lambda_N)=hQ_A$，直接返回
$$
\widehat A_N(\lambda_N)
=N_1-2eE_1-\mathcal B
\left(\frac t\delta+\frac{Q_A}{mP}\right).
\tag{15}
$$
因此斜率零没有删去 N1 的常数条件。

设 $F_j=N_j/d_j$，第 i 个种子分子为 $n_i$。实际清分母形成
$$
D_i n_i=\sum_{j=0}^{8}A_{ij}N_j.
$$
取实际 $D_*=\operatorname{lcm}_iD_i$，所有七行统一为
$$
\boxed{D_* n_i=\sum_{j=0}^{8}\widetilde A_{ij}N_j.}
\tag{16}
$$
每个 $D_i$ 及 $D_*$ 都只来自原已付分母或 §2 已返回的条件单位。源码最后重新乘回每一个 $d_j$；普通原分子身份和原有理式身份同时保留。

七个新值及九原标签在数学时间 1.141390 秒前全部返回，完整同点定义在 1.175123 秒前完成。七分子的实际 $k$ 次数按固定顺序为
$$
12,\ 19,\ 45,\ 17,\ 20,\ 19,\ 49.
\tag{17}
$$
它们的 $(e,k,\mathrm{total})$ 次数分别为
$$
(13,12,20),(19,19,31),(37,45,65),(16,17,26),
(17,20,29),(16,19,28),(41,49,73).
$$
这些是本次定义实际返回的轮廓，不是之后任选的因子或替代多项式。

## 4. 泛域原返回与 C88

在唯一预定的 $\mathbb F_{1009}(e)[k]$ 中，按 (14) 顺序扩展 Euclid。首式 gcd 次数为 12，加入第二式后完整 Bézout 返回 1，数学时间 14.276249 秒。其余五式已经全部定义并具有 (16) 的来源；按事前规则不再继续不必要的 Euclid。

**泛域 1 本身不被当作整个权图排除。** 源先把七乘子和 (16) 合并为九个真正原乘子，然后才取这些终端乘子的纯 $e$ 分母。实际终端分母次数 124；目标与全部九原乘子的共同内容一起精除并完整重返，再仅剥原已付支持及已证条件像。新的纯 $e$ 原理想元素在数学时间 15.187989 秒完整返回：
$$
C_{88}\in(\mathbf F)_{\mathrm{原支持}}.
\tag{18}
$$

$C_{88}$ 次数 88、89 项，规范 340 字节，SHA256 为

820f16e81b56018aab6b0f0c5d449235ce28511cddaaa9cf13e61a26d90073e1。

实际剥除日志为 e/u/$(2u-1)$/M/$\Phi$/$A_*$ 的 successive-gcd 层数
$$
19,\ 4,\ 17,\ 1,\ 2,\ 1.
\tag{19}
$$
这些数字是实际 gcd 层数，不应解释为某个完整不可约因子的指数。所有去除都在普通九原身份中回乘，未使用未知权范数。

完整有限域因式分解及原因子乘回在 15.189165 秒返回：
$$
C_{88}=\prod_{i=0}^{8}\varphi_i^{m_i},
\tag{20}
$$
规范单位为 1。因子次数与重数为
$$
(1,2),(1,1),(1,3),(1,3),(1,1),
(3,2),(4,2),(4,1),(60,1).
\tag{21}
$$
完整规范因子哈希保存在小回执，不存可再生的系数缓存。

## 5. 九个完整常数域与全部原终端

每个 $K_i=\mathbb F_{1009}[e]/\varphi_i$ 都完整处理。源不选 $k$ 根、不反演 $k$ 多项式，保留实际降头及全部同 $k$ 根；域内系数逆均有完整有限域 Bézout 返回。特别第 1 域的第三输入从 $k$ 次数 45 降至 44，也按真实降次输入处理。

下表的 gcd 次数 0 指实际首一常数 1，不是零多项式。S 是源码中固定的原支持乘积，包含 §2 的条件单位像。

| 域编号 | $\deg\varphi_i$ | 原重数 | 最终同 $k$ gcd 次数 | 实际七种子目标 | 九原普通终端时间（秒） |
|---:|---:|---:|---:|---|---:|
| 0 | 1 | 2 | 0 | $1$ | 15.326265 |
| 1 | 1 | 1 | 0 | $1$ | 15.475270 |
| 2 | 1 | 3 | 2 | $S^2$ | 16.630410 |
| 3 | 1 | 3 | 1 | $S$ | 17.056540 |
| 4 | 1 | 1 | 0 | $1$ | 17.203837 |
| 5 | 3 | 2 | 0 | $1$ | 17.393738 |
| 6 | 4 | 2 | 1 | $S$ | 18.079709 |
| 7 | 4 | 1 | 0 | $1$ | 18.387105 |
| 8 | 60 | 1 | 0 | $1$ | 20.470082 |

第 2、3、6 域的非恒定 gcd 全部 primary 支撑都由实际 S 包含；源码实际计算了 $g\mid S^{\deg g}$ 并完整回返正目标。并未因为去掉支持后剩常数而跳过原式返回。三个域以外的六域直接给 1。

每一域最终都将七种子乘子合并到九个原标签，系数提升为普通多项式，并实际返回
$$
\boxed{
D_*S^{r_i}=\sum_{j=0}^{8}\Omega_{ij}N_j+\Gamma_i\varphi_i,
\qquad
r_i=0,0,2,1,0,0,1,0,0.
}
\tag{22}
$$
随后所有实际原有理分母重新乘回。这里 $r_i=0$ 的普通目标是 $D_*$；本文没有将它误称为未局部化原分子环中的裸 1。$D_*$ 与 S 都由已返回的原单位见证支付。

实际不存在整域恒零支持而提前禁止的分支：
$$
\mathrm{absent}=[\,],\quad
\mathrm{closed}=[0,1,2,3,4,5,6,7,8],\quad
\mathrm{retained}=[\,].
\tag{23}
$$
九个域全部完成了 (22)，不是仅检测到 gcd 或秩。

最终九原乘子不必都非零。泛域及域 0、2、3、5、6 的非零原位置为 $0,3,7,8$；域 1、4、7、8 为 $0,3,4,5,7,8$。完整九位置均参与回乘检查。这保留了真实执行范围，未把被定义的每个种子误称为最终都必要。

## 6. 原重数和整斜率零支的严格合成

在 §1–2 指定的原局部化环中记 $I=(\mathbf F)$。由 (22)、实际原分母运输以及 $D_*/S$ 的单位见证，逐域有
$$
(I,\varphi_i)=(1).
\tag{24}
$$
所以每个 $\varphi_i$ 在 $R/I$ 中为单位。这一步是普通原理想身份，不是仅在约化点集上的无解结论。

由 (20)，包含所有原重数 $m_i$ 的 $C_{88}$ 也在 $R/I$ 中为单位。但 (18) 使同一个 $C_{88}$ 在该商中为零，故 $R/I=0$，得到 (1)。三次重数和二次重数没有被删掉，也不要求重新执行厚化域矩阵。

若 $I_{\mathrm{phys}}$ 为当前完整 f0 物理原条件理想，它包含 (6) 的前八个必要式，因而
$$
(I_{\mathrm{phys}},\mathcal B)=(1).
$$
于是 $\mathcal B$ 在当前原商中为单位；再由旧单位 $\delta$，$\widehat B_N$ 为单位。这一推论的范围是当前真 $\mathbb F_{1009}$ W/b0/f0 原支持图。它不支付整个裸权环的 $C_N,D_N$ 或其范数，不意味着 $I_{\mathrm{phys}}=(1)$。

## 7. 唯一实际执行与存档范围

执行为本地 Linux terminal Python，不是 Actions run。源码 Git blob 为 87d8cf0f6effcbc5af8dac3b2742923dbbb10e8f，33,637 字节，SHA256：

8cf9681487d4a3deffb2183f1a2df461441d8e435a062aa39d4630ad9c99c784。

实际 source/read commit 为 03926577022bb87633cb0639bacd590bb4bd725d。父流程在 06:05:19 UTC 完成真实 pull；驱动只读该提交，不另行 pull。两份已读 README blob 未变化。源码调用次数恰 1。

| 项目 | 实际记录 |
|---|---|
| 开始 UTC | 2026-11-29 06:05:31.355135 |
| 结束 UTC | 2026-11-29 06:05:51.877353 |
| 驱动实耗 | 20.522187962 秒 |
| 最后数学 checkpoint | 20.470364138 秒 |
| 退出码 / 外层超时 | 0 / false |
| 最大子进程 RSS | 75,988 KiB |
| 源预算 / 外层预算 | 120 秒、1 GiB / 135 秒 |
| Python / python-flint | 3.12.14 / 0.9.0 |
| 数学记录 / stderr / 非 JSON 行 | 76 / 0 字节 / 无 |
| stdout | 182,903 字节 |

stdout SHA256：

e4a8ba4b9aeed5d9291cb14e505c4b400e2b6b1e1d5bcaab556ba248573dc3bb。

实际完成计数包括：七个新九原种子返回、29 个普通差商返回、六个条件单位像返回、九个整域九原返回及九个普通因子乘子返回、三个正支持目标、一次新完整因子乘积、53 次旧分母检查；全部统计以原实际小回执为准。

公开存档只保源码、事前输入、本证明及紧凑 metadata；不另上传完整可再生 stdout、全回执或大系数。全部实际目标已经完成，没有本次未返域。任何特征零提升、其它分支或后继原条件须有其独立论证；本篇没有重新执行 JN29、旧 e207 或任何旧冻结尾。
