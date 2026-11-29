# FIRST 输入：W/b0/f0 的新 CNP–C7 同 lambda 四标量与全部 e 常数域

日期：2026-11-29（UTC）。会话 Astra-ISP-8542378f-20261127。AI-assisted GPT-6 Astra Pro。

**执行前状态：未执行数学源。** 本输入已完成静态语法解析及源码字节保存；语法解析没有运行源文件的导入、顶层定义或任何算术目标。唯一数学启动由 root 在发布后负责。本输入不是旧 096、旧 36/47 投影或 peer 的 Gν 32 子式计算的续算。

## 1. 唯一源、固定环境和时间边界

源文件建议路径：
notes/2026-11-29-unit211-W-b0-f-zero-full-CNP-C7-four-same-lambda-scalars-and-e-fields-8542.py

源 Git blob：
fea78684c789476b64258cdbe2dd69425d8d4ed4

源长度 31507 bytes，794 lines，SHA256：
620b8d66d93682e8f14b9ed24f9401f2f13ec35d87b7d1ef54c5b6790a21a692

首次执行前的静态修正：原未执行 blob 04c1216ca60d8f8f17d6e7bcc942346a210955bf 组装时缺少标准库导入。现只在 defaultdict 导入前补入 import hashlib,json,resource,signal,time，全部数学代码、预算和顺序逐字不变。静态 AST/symbol-table 检查显示无未解析全局引用；没有执行该源的任何数学。旧草稿不登记为 actual failure。另在首次执行前将整域末正幂目标的普通代表改为字面旧 PAID 原子乘积，而不是有限域系数的任意提升；同一 field 目标、顺序、预算和普通 phi 差商保持不变，详见第6节。

零依赖、自含 Python 源。使用 Python 3.12.14 / python-flint 0.9.0 的固定 Fp1009 原算术。源码在首次导入 flint 前开始绝对 120 秒计时并设 1 GiB 地址空间上限；外驱动上限 135 秒。所有后续域和返回共用同一时钟，无重置、重试、换序或追加预算。

源只复用已经证明的三均值首一二次的必要系数定义。它没有读入旧输出、系数缓存、旧源前缀或旧投影数据，也不会生成旧 NS/Nlow 标量、旧 q2/R6 目标或 Gν 限制。

本次预定新目标只有四个标量，顺序固定为：

1. 新 CNP 的同 lambda 范数；
2. 新 CNP 与 C7 的同 lambda cross；
3. 新 CNP 与 C7 的 mixed minor；
4. 新 C7 的同 lambda 范数。

四个标量的完整普通原返回全部完成后，才按同一顺序进行 generic same-k 联合。若获得实际纯 e 覆盖，所有新 e 因子按次数、规范系数顺序处理；每域仍用这四个标量、这个顺序。未付的 good-k 因子完整保留，不临时追加投影、原四维矩阵或其它旧条件。

## 2. 当前原环与十个完整来源

在当前真 W/b0/f0 剩余图中
$$
e=u-1,\ Q=ek,\ \overline V=uk+2,\ \delta=1-Q,\qquad
\ell=\frac{u((k+2)^2-2ek)}{k\overline V},
$$
$$
m=u-\ell,\quad M=\delta\ell^2-m^2,\quad bc=M/(4\delta),
$$
$$
V_2=2u-\ell Q,\ T_0=V_2-2u^2,\ W=T_0/2,\ J=2u(1-u)+\ell Q,
$$
$$
A_*=4uQ-J,\ P=(2-3u)V_2-Qu+2u^3,\quad
\Phi=T_0+4u-4+Q,\quad \kappa=uQ\ell/A_*.
$$
全部坐标在同一个完整图上：
$$
\mu=2\lambda-3,\quad T=\kappa\mu,\quad w=\lambda-1-T,\quad
S=((1-u)T_0-\lambda P)/Q,
$$
$$
V=S+bct,\quad x=((u-\ell Q)V-mW)/M,\quad y=(\ell W-uV)/M.
$$
这里先保留自由的 $\lambda,\sigma,t$。$\rho^2=\delta$ 的两标签都保留，不选一个根。

源使用完整 germ 乘法、完整 N4 和中心三次 P2。尤其真 E1 为
$$
2\tau(g_0g_1)-2\tau(dg_1)-4d_0d_1+2F_2d_1.
$$
两 singleton 均值才使用各自的平方行。N4 中两个 F2 项都先按原定义保留；f0 上 F2 精确返回零。

固定普通原顺序为
$$
\mathbf F=(E_1,E_{B,e},E_{B,o},E_2,E_{3,c},
F_{Ne},F_{No},F_{Pe},F_{Po},P_{\rm err}).
\tag{1}
$$
其中
$$
E_2=(M\sigma^2-D)/\ell,\quad D=\ell A_2-T^2,\quad
E_{3,c}=(T^3+3TM\sigma^2+2mM\sigma^3)/\ell^2-B_3,
$$
$$
A_2=2\lambda^2-2\lambda+1,\qquad B_3=4\lambda^3-6\lambda^2+3\lambda-1.
$$
完整 N/P 误差取纯稿相同方向：
$$
\alpha=(T+\ell)/\ell+(m/\ell)\sigma,\quad h_B=\alpha-\rho\sigma,\ h_C=\alpha+\rho\sigma,
$$
$$
\begin{aligned}
F_{Ne}&=N_e-2\lambda P(\alpha^2+\delta\sigma^2),&
F_{No}&=N_o+4\lambda P\alpha\sigma,\\
F_{Pe}&=P_e-P(\alpha^3+3\alpha\delta\sigma^2),&
F_{Po}&=P_o+P(3\alpha^2\sigma+\delta\sigma^3).
\end{aligned}
\tag{2}
$$
裸值来自真实同点两 singleton 的完整 N4/P2，且不含 $\sigma$。每条共轭原误差都先与另一真实行核回。

源没有把 (1) 十式称为整个物理系统的充分条件。当前原系统已有 N1、NV、q2 等仍保留；排除 (1) 的必要子系统才足以排除原图。若本次未排除，不删除那些其它原式。

## 3. 真正新增的 CNP、C7 与普通 Pjet 返回

依据[五原四次纯稿](../results/R150-appendix-unit211-W-b0-f-zero-full-singleton-NP-five-original-sigma-elimination-and-quartic.md)，令
$$
a_0=(T+\ell)/\ell,\quad\gamma=m/\ell,\quad
U_T=(T+\ell)\gamma^2+\delta(T-3\ell).
$$
新 CNP 的完整五源为
$$
C_{NP}=6\lambda\ell MF_{Pe}+2\lambda mMF_{Po}+3mMa_0F_{No}
-6\lambda\ell PU_TE_2+8\lambda P\delta\ell^2E_{3,c}.
\tag{3}
$$
其完全不含 sigma 的表达式亦由源从裸 N/P 同时核回。

依据[新 C7 与十原模型纯稿](../results/R150-appendix-unit211-W-b0-f-zero-new-C7-CNP-same-lambda-four-scalars-and-ten-original-model.md)，令
$$
A_e=a_0N_e-2\lambda P_e,\ B_e=\gamma N_e-\delta N_o,\quad
A_o=a_0N_o-2\lambda P_o,\ B_o=\gamma N_o-N_e.
$$
源从四个完整 N/P 核回
$$
\mathcal R_e=A_e+B_e\sigma,\quad\mathcal R_o=A_o+B_o\sigma,
$$
$$
C_7=B_o\mathcal R_e-B_e\mathcal R_o
=a_0(\delta N_o^2-N_e^2)
+2\lambda[(\gamma N_e-\delta N_o)P_o-(\gamma N_o-N_e)P_e].
\tag{4}
$$
完整四原乘子是
$$
C_7=(B_o\alpha+B_e\sigma)F_{Ne}
+(-\delta B_o\sigma-B_e\alpha)F_{No}
-2\lambda B_oF_{Pe}+2\lambda B_eF_{Po}.
$$
不倒 $B_e,B_o$，二者共零和所有降头都保留。

正确 Pjet 为
$$
P_{\rm err}=3L_P,\quad L_P=P(T+\ell)+T_0S+bc\Phi t,
\quad t_P=-[P(T+\ell)+T_0S]/(bc\Phi).
$$
对两个 F 都用普通幂差商核回
$$
F-F(t_P)=(t-t_P)D_tF,\qquad
F(t_P)=F-\frac{D_tF}{3bc\Phi}P_{\rm err}.
\tag{5}
$$
没有把只在另一坐标中成立的式子直接替换。源的所有普通十原终端都在完整 $\lambda,\sigma,t$ 坐标中返回。

本次确实增加完整 N/P 来源。在裸四值环先施旧两加权关系
$N_e+\gamma N_o=n$、$P_e+\gamma P_o=p$ 后，C7 仍含
$-2\lambda M N_oP_o/\ell^2$；它不是旧加权和的重命名。没有重生旧 Nlow 作为新目标，也没有将上述裸值判断冒称真实 Gram 下已非零。

## 4. 必要旧均值定义与四个全新标量

旧真均值的必要首一关系只通过其纯权乘子定义：
$$
q_\lambda=\lambda^2+a\lambda+b
=\sum_{i=1}^3\gamma_iE_i(t_P).
$$
$\gamma_i$ 来自已刊 S 首一二次乘子经 $S=(1-u)T_0/Q-(P/Q)\lambda$ 的单位仿射运输。源未重跑旧头审计；完整普通来源为
$$
q_\lambda=\sum_i\gamma_iE_i
-\frac{\sum_i\gamma_iD_tE_i}{3bc\Phi}P_{\rm err}.
\tag{6}
$$
它的首项精确为1，三乘子只用旧纯权分母。

置 $C=C_{NP}(t_P)$、$Z=C_7(t_P)$，分别作普通首一短除：
$$
C=U_Cq_\lambda+A_C+B_C\lambda,\qquad
Z=U_Zq_\lambda+A_Z+B_Z\lambda.
$$
四条列 $R_C,\lambda R_C,R_Z,\lambda R_Z$ 的完整原标签均返回。
源固定四标量
$$
\begin{aligned}
N_C&=A_C^2-aA_CB_C+bB_C^2,\\
X&=A_CB_Z-A_ZB_C,\\
Y&=A_CA_Z-aA_CB_Z+bB_CB_Z,\\
N_Z&=A_Z^2-aA_ZB_Z+bB_Z^2 .
\end{aligned}
\tag{7}
$$
普通乘子分别用
$$
N_i=(A_i-aB_i-B_i\lambda)R_i+B_i^2q_\lambda,
$$
$$
X=B_ZR_C-B_CR_Z,\qquad
Y=A_CR_Z-B_Z(\lambda+a)R_C+B_CB_Zq_\lambda.
\tag{8}
$$
源逐条合回 (1) 的全十原，而不只检查 quotient 的两坐标。所有 sigma 和 t 项必须完整消掉。两 norm 单独零不表示同根，(7) 的 cross/mixed 也没有被省略。

每条原 rational expression 写成 $F_j=N_j/D_j$。先将 (8) 的实际乘子除以对应 $D_j$，清全部实际分母，得到
$$
T_i=\sum_jA_{ij}N_j.
$$
只对 $T_i$ 和**全部十个实际乘子**的公共多项式因子同时精除，并把等式重新完整乘回。这是普通多项式身份，不需要该公共因子为单位。再仅剥旧已付纯权支持：
$$
T_i=U_iS_i,\qquad U_i\text{ 为已付纯权单位}.
\tag{9}
$$
$S_i=0$ 的情况保留。源不会依据实际零式换成其它标量。

## 5. 固定 generic same-k、主分量和最终 pure-e 覆盖

四个 $S_i$ 在 $\mathbb F_{1009}(e)[k]$ 内按 (7) 的固定顺序联合。每次 Euclid 都保全四系数并核回
$$
g=\sum_i\beta_iS_i.
\tag{10}
$$
只在 $g=1$ 时可以提前停止联合；此前所有四条普通原标量已经完整返回。

若 $g$ 非常数，依次用同一事前列出的旧纯权原子做完整 gcd 主分量剥除。若最后仍有未付 good-k 因子，则源记录该整个必要曲线并停止 generic 后继；不新增投影，也不启动四维环境的临时矩阵。

若 g 的全部主分量都在旧支持中，令 $S_{\rm old}$ 为实际用到的旧原子乘积，固定指数 $d=\deg g$，核回
$$
S_{\rm old}^{d}=gq_g=\sum_i(q_g\beta_i)S_i.
\tag{11}
$$
使用 (9) 的 $U_i$ 时只乘其它活跃 $U_j$，不除含 k 的单位。由此合并成完整十原分子的普通身份
$$
U_{\rm old}=\sum_j\Omega_jN_j.
\tag{12}
$$
右边实际 $\Omega_j$ 的所有新分母必须仅依 e。先合并十个最终乘子，再取它们的实际分母 LCM $d(e)$。不能用中间枢轴分母代替最终分母，也不能把几何单位的 norm 当作新的 e 单位。

清分母后，若整个 target 和全部实际乘子又有共同因子 h，源精确同时约掉。把 h 分解为 $h_e=\gcd(h,d)$、$h_u=h/h_e$，则 $h_u$ 必须整除 $U_{\rm old}$ 并实际回乘：
$$
\frac d{h_e}\frac{U_{\rm old}}{h_u}
=\sum_j\widetilde\Omega_jN_j.
$$
最后只从 $d/h_e$ 剥旧纯权支持，得到
$$
C(e)\,U=\sum_j\widehat\Omega_jN_j,\qquad U\in A^\times.
\tag{13}
$$
源完整乘回实际 $D_j$ 到真正的 rational 原式，并保存小 profile；因此在原已定义局部化商中 $C(e)\in I$。没有由 generic $g=1$ 就直接宣布全图空。

若 C 是非零常数，(13) 已给原必要子系统的正单位目标。若 C 非常数，才进入下一节。所有尚未返回的阶段只能按真实 checkpoint 登记。

## 6. 全部新 e 常数域、同 k 和 ordinary phi 返回

源对实际 C 完整 Fp 因式分解并逐因子乘回：
$$
C=c\prod_\phi\phi^{a_\phi}.
$$
每个不可约因子使用完整域
$K_\phi=\mathbb F_{1009}[e]/(\phi)$，所有嵌入同时保留；不挑一个 e 根或 k 根。

只有旧已付权原子在整个 $K_\phi[k]$ 中恒为零时，才可排除该整个 e 域；源同时普通核回原子分子是 phi 的倍数。仅在某个 k 点为零不触发该整域排除。

其它整域把四个原 $S_i,T_i,U_i$ 原样专门化，按相同顺序做完整 same-k 联合。若有未付 good-k 因子，该域保留，含全部 k 根与重数。若所有 g 主分量都由实际旧支持支付，则用 (11) 的正幂目标。

将四个实际 scalar 乘子与十原标签合并后，系数仅在 $K_\phi$ 中做过约化。源回到普通
$\mathbb F_{1009}[e,k,\lambda,\sigma,t]$，直接短除差值并完整验证
$$
U_\phi=\sum_{j=1}^{10}\Omega_{\phi,j}N_j+B_\phi\phi.
\tag{14}
$$
这里明确选择普通代表
$$
U_\phi=\left(\prod_{\text{本域实际使用的旧原子 }s_j}s_j(e,k)\right)^{\deg g}
\prod_{\text{活跃标量 }i}U_i(e,k).
$$
源先核回该字面多项式在 $K_\phi[k]$ 中恰等于原 field 正幂目标乘 $\prod U_i$，再支付它的全部因子，随后才做 (14) 的普通 phi 差商。因此 $U_\phi$ 在全原局部化环中确是旧单位；没有把任意系数提升误称单位。所有真实 $D_j$ 又被乘回，源核回完整十个 rational 原式及 phi，而非只记有限域中的坐标秩。

本源没有把 original sigma 删除：sigma 在 (2)、(3)、(4) 和每一条 (14) 的普通原乘子中保持；最后的相消是整个多项式身份。四维环境在纯稿中只是后继接口，本次不运行该环境的新矩阵。

## 7. 原 e 因子的全部厚度与可宣称范围

若某域由 (14) 完成，则在完整原局部化环中
$(I,\phi)=(1)$，不是仅说该因子的约化点无解。
因此 phi 在 $R/I$ 中为单位，任意原重数 $a_\phi$ 都被保留并支付；不需要将单个 phi 在整个环中误称幂零。

若所有新因子都得到原单位禁止或 (14)，结合 (13) 的
$C\in I$ 可得 $I=(1)$：所有 phi 已为单位，而它们带原重数的乘积 C 同时为零。
若有任一未付域，源保持 retainedFields，并只保留实际已得必要覆盖与完成的普通身份。没有输出的域、矩阵或 gcd 不能根据后续时间推测。

整个结果范围始终只是当前定义的 Fp1009 W/b0/f0 必要原子系统。要把成功结果用于特征零，必须另行使用完整原坐标整性和全部单位在剩余域的保持；本源不作该自动提升。

## 8. 已付支持、未付零面和明确未运行的对象

固定支持来自原纯权单位：
$e,u,k,\overline V,Q,\delta,\ell,m,M,k+2,Q-2,\Phi,k+4,T_0,A_*,J-Q,2u-1,P_{02}$。
其全部 rational 分母先由基础 $e,u,k,\overline V$ 支付；原式与标签中的每个实际分母再按完整支持精确剥除并回乘。

没有把 $\mu,\lambda,t,\sigma$、两个 NV 头、N1 斜率、新 $B_e,B_o$ 或它们的 norm 添进支持。本输入虽然位于可使用更多已付原几何单位的当前图，仍不利用它们去删掉未付的 k 因子。那些原几何开集及其它物理条件继续保留在原系统外层。

所有零 scalar、同时降头、generic 非常数 good-k、整域非零 good-k 及原 cover 重数都保留。本源无新试点、无 Sylvester 投影、无第二算法、无续算排序，不执行任何旧 Nlow/NS/PS、q2/R6、36/47、Gν 子式目标。若达到原资源边界，未返回的全部尾保持冻结，实际稿只据该次真实返回书写。

本文是执行前输入说明，不包含任何实际成功预记。
