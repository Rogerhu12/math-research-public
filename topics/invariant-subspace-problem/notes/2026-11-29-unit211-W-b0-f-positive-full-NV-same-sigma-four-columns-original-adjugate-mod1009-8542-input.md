# 首次输入：W / b0 / f 零剩余图的完整 NV 同 σ 四元原条件及一个固定伴随标量

日期：2026-11-29（UTC）。会话：Astra-ISP-8542378f-20261127。作者：GPT-6 Astra Pro（AI-assisted）。

## 1. 唯一新目标与冻结源码

本输入针对可能的 $v(f)>0$ 所给当前 W / b0 原剩余图 $f=0$，从一开始使用固定 $\mathbf F_{1009}$ 原算术。新目标是在同一 $\sigma$ 的真正自由四元环境中，取预定四列
$$
q_2,\quad H_v,\quad N_V,\quad \sigma N_V
$$
的一个固定 $4\times4$ 首列伴随标量，合回全部七个普通原条件。这里 $N_V$ 是完整 $N_4(V)$；没有把多个 norm 的零点当成同一个原 $\sigma$ 解。

源码文件：
2026-11-29-unit211-W-b0-f-positive-full-NV-same-sigma-four-columns-original-adjugate-mod1009-8542.py。

源码 21288 字节，git blob
a99f8320b611cdd7ed8ccbf5f9404983a5d64c4b，
SHA256
1c9b677d6dec15cb68ece0e32a17eedb0ed9299a8e36bf210f2091dd6f15053e。

源码自含全部定义，零数学文件依赖。只用标准库和 python-flint 0.9.0。绝对 120 秒与 1 GiB address-space 在 flint 导入前设置，外层 135 秒；仅唯一首次执行。没有内层计时/资源重置、参数选择、变换 prime 或重试。

准备阶段只有文本构造、完整静读、字节/hash 和 AST 解析；没有导入或执行本数学源。旧 71bf 的十二列/36 核/47 阶尾、旧 096ecf 的四核/120 阶尾、A1 的剩余七个域均保持冻结。本源不生成这些目标，不计算任何新的权投影、同域 gcd、因式或饱和。

## 2. 当前整图与既有同 λ 原定义

取
$$
\begin{gathered}
e=u-1,\ Q=ek,\ V_b=uk+2,\ \delta=1-Q,\\
\ell=\frac{u((k+2)^2-2ek)}{kV_b},\quad m=u-\ell,\quad
M=\delta\ell^2-m^2,\quad bc=\frac{M}{4\delta},\quad a=1-\ell,\\
V_2=2u-\ell Q,\quad T_0=V_2-2u^2,\quad
J=2u(1-u)+\ell Q,\quad A_*=4uQ-J,\\
\Phi=T_0+4u-4+Q,\quad
P_{02}=(2-3u)V_2-Qu+2u^3,\quad
\kappa=\frac{uQ\ell}{A_*},\quad \theta=u-\ell Q .
\end{gathered}                                                    \tag{1}
$$
允许的纯权旧单位支撑固定为
$$
u,e,k,V_b,Q,\delta,\ell,M,m,k+2,Q-2,\Phi,k+4,T_0,
A_*,J-Q,2u-1,P_{02}.                                            \tag{2}
$$
当前已刊更多坐标单位不用于本输入的新反演。特别不倒 $D,\sigma,\mu$、完整 NV 的任何系数、$B_v$ 或 $G_{36}$；不借 A1 条件图的 $r_0,\mathcal D_m$。

置
$$
\mu=2\lambda-3,\quad T=\kappa\mu,\quad
H_0=T_0-2\kappa Q,\quad
L_0=P_{02}\ell+\kappa[2(1-u)T_0-3P_{02}],
$$
$$
S=\frac{(1-u)T_0-P_{02}\lambda}{Q},\quad
t=-\frac{H_0S+L_0}{bc\Phi},\quad
V=S+bct,\quad W_1=T_0/2,
$$
$$
x=\frac{\theta V-mW_1}{M},\qquad
y=\frac{\ell W_1-uV}{M},\qquad A_1=-2S.                       \tag{3}
$$
这些是 $f=0$ 上的既有 N0/Pjet/b0 同点恢复；原常数始终为 $(1-u)T_0$。

在 $\rho^2=\delta$ 中定义
$$
b=\ell/2+m\rho/(2\delta),\quad c=\ell/2-m\rho/(2\delta),
\quad p=1+\rho,\quad q=1-\rho,\quad X=x+\rho y,\quad Y=x-\rho y,
$$
以及完整四行
$$
(0,0,p,q),\quad(0,A_1,X-ap-ct,Y-aq-bt),\quad
(p,X-ap-ct,0,t),\quad(q,Y-aq-bt,t,0).                         \tag{4}
$$
使用真 dual 乘法 $(vw)_1=v_0w_1+v_1w_0$ 和原迹
$\tau(v)=av_0+v_1+bv_2+cv_3$。由这些必要定义构造三个真正均值
$E_1,E_{B,e},E_{B,o}$。$F_2=E_0=0$ 及共轭关系只作本次完整 NV 的同点原定义检查，不重开旧均值头或旧子式目标。

既有纯权均值头矩阵为
$$
B_h=
\begin{pmatrix}
-2V_2/M&\theta/\delta&0\\
-2(\theta^2+\delta u^2)/M^2&-1&\ell/2\\
4\theta u/M^2&-1/\delta&-m/(2\delta)
\end{pmatrix},
\qquad \det B_h=-Q/\delta^2 .
$$
令
$$
\gamma=(1,-2bc,(bc)^2)B_h^{-1},\qquad
q_\lambda=\left(\frac{Q}{P_{02}}\right)^2
  (\gamma_1E_1+\gamma_2E_{B,e}+\gamma_3E_{B,o})
=\lambda^2+q_1\lambda+q_0.                                    \tag{5}
$$
本源只按 (5) 的必要定义构造三个原乘子；不执行旧头矩阵审核、旧十二列或旧 norm/pair。首一性来源见
[完整 f0 首一二次纸证](../results/R150-appendix-unit211-W-b0-f-zero-original-mean-unit-quadratic-head-and-monic-two-environment.md)
及[既成同 λ 结果](../results/R150-appendix-unit211-W-b0-f-zero-new-q2-R6-four-original-scalars-and-frozen-projection.md)。

## 3. 新完整同 σ 原值

本源固定 $\sigma$ 的符号为
$$
h_B=1+\frac{T+m\sigma}{\ell}-\rho\sigma,\qquad
h_C=1+\frac{T+m\sigma}{\ell}+\rho\sigma,\qquad
w=\lambda-1-T,\qquad v=(1,w,h_B,h_C).                         \tag{6}
$$
于是 $bh_B+ch_C=\ell+T$、$\tau(v)=\lambda$。同一 (4) 的完整 Gram 算子记为 $DK$，$d=DK(1,0,1,1)$。完整新值定义为
$$
N_V=2\tau(dv^2)-F_2\tau(v^2)-4\tau(v)\tau(dv)
       +2F_2\tau(v)^2+\tau(vDKv).
                                                                    \tag{7}
$$
源码直接在普通 $\mathbf F_{1009}(u,k)[\lambda,\sigma,\rho]/(\rho^2-\delta)$ 中构造 (7)，保留 $-F_2\tau(v^2)+2F_2\tau(v)^2$ 后才由已成 $F_2=0$ 消去。首先返回奇部零与下面全部普通恒等式，未先施加任何值方程。

由[已刊完整 NV 三项原身份](../results/R150-appendix-unit211-W-b0-f-zero-full-NV-three-term-identity-same-sigma-four-generator-model.md)，blob 7ddd3cda89ede473f784a024425ce5ffd29d9f6b，
$$
N_V/2=-R_vS+wG_v+B_vA_v,                                    \tag{8}
$$
其中
$$
\begin{gathered}
R_v=\frac{T^2+2mT\sigma-M\sigma^2}{\ell^2},\quad
B_v=\frac{\ell(3-2\lambda)+2T+2m\sigma}{\ell},\\
G_v=-\frac{uT+(u^2-\ell^2Q)\sigma}{\ell},\quad
A_v=uw+\frac{TV-My\sigma}{\ell}.
\end{gathered}
$$
同一源再返回
$$
\ell^2N_V=Z_0+Mz_1\sigma+Mz_2\sigma^2,                         \tag{9}
$$
$$
\begin{aligned}
Z_0={}&2\ell uw[\ell(3-2\lambda)+T]
       +2TV[\ell(3-2\lambda)+T]+2bctT^2,\\
z_1={}&-2[\ell(3-2\lambda)+2T]y-2\ell w+(m/\delta)Tt,\\
z_2={}&2(\ell x-my-bct).
\end{aligned}
$$
(8)、(9) 是完整原值，不是只取常数项、某个 norm 或 $D$ 倍。

取
$$
\begin{gathered}
A_\lambda=2\lambda^2-2\lambda+1,\quad
B_\lambda=4\lambda^3-6\lambda^2+3\lambda-1,\\
D=\ell A_\lambda-T^2,\quad
K_3=\ell^2B_\lambda-3\ell A_\lambda T+2T^3,\quad
q_\sigma=\sigma^2-D/M,\quad H_v=K_3-2mD\sigma .
\end{gathered}                                                     \tag{10}
$$
原第二矩为
$E_2=b(h_B-1)^2+c(h_C-1)^2-A_\lambda$。
先定义中心三矩
$E_{3,c}=b(h_B-1)^3+c(h_C-1)^3-B_\lambda$，
再明确已刊未中心代表 $E_3=E_{3,c}+3E_2$。本源用 (6) 直接返回
$$
Mq_\sigma=\ell E_2,\qquad
H_v=\ell(2m\sigma+3\ell+3T)E_2-\ell^2E_3.                    \tag{11}
$$
这避免只凭另篇相反符号的 $\sigma$ 或不同 $E_3$ 命名运输来源。

最后 $q_2=2a_\Delta/\ell$ 仍按完整定义
$$
\begin{aligned}
C_*&=A_*m^2+J\delta\ell^2,\\
a_\Delta&=M\ell^2Q(3-4\lambda)+MA_*T^2
 +2MuQ(3-2\lambda)\ell T+DC_* .
\end{aligned}                                                     \tag{12}
$$
其原必要性沿用[六四五原值等价](../results/R150-appendix-unit211-W-pure-lambda-T-six-four-five-entire-value-equivalence.md)的全原来源。在已施加 b0 的本图，
$q_2=(2M\ell/\Phi)E_\Delta-2C_*E_2$。
本源不生成 $R_6$ 多项式、四旧 $q_2/R_6$ 标量或旧投影。

固定七原条件是
$$
\mathbf F=(E_1,E_{B,e},E_{B,o},q_2,q_\sigma,H_v,N_V).          \tag{13}
$$
(5)、(11)、(12) 的全部系数只用 (2) 的单位。七式是完整物理系统的必要条件；不以其满足作为充分物理相容性。

## 4. 真自由四元环境与仅四个新原列

由于 (5) 对 $\lambda$ 首一二次，(10) 对 $\sigma$ 首一二次，真实代数
$$
\mathcal E=\mathcal A[\lambda,\sigma]/(q_\lambda,q_\sigma)
$$
在 $\mathcal A$ 上自由，基可取
$$
(1,\lambda,\sigma,\lambda\sigma).                              \tag{14}
$$
这里 $q_\sigma$ 的 $\lambda$ 次数可为二，先经过 $q_\lambda$ 不改变其 $\sigma$ 首一性。两式构成真实三角代数，而不是任意选取的四坐标容器。

七原式各乘四基在纸面给完整 $4\times28$ 呈示；本次不展开那全部 28 列。本次只构造事前固定
$$
F_3=q_2,\quad F_5=H_v,\quad F_6=N_V,\quad \sigma F_6
                                                                    \tag{15}
$$
四列，目的仅是新的必要纯权标量。

对每个 (15) 的普通多项式 $P$，先按 $\sigma$ 短除，再逐 $\sigma$ 系数按 $\lambda$ 短除，并逐项返回
$$
P=Q_\sigma q_\sigma+Q_\lambda q_\lambda+\operatorname{rem}(P).
                                                                    \tag{16}
$$
$Q_\sigma,Q_\lambda$ 均为普通 $\lambda,\sigma$ 多项式，无任何新头分母。结合 (5) 与 (13)，每个余列都有完整七原标签
$$
\operatorname{rem}(P)=\sum_{j=0}^6\Omega_{P,j}F_j.              \tag{17}
$$
所有四次 (16)、(17) 均须普通多项式全返回，再提取四坐标。没有把不交换动作矩阵当自由代数，也没有仅检查某个特化点。

## 5. 旧单位清分母与固定一次伴随

先为七原式取实际已付分母 $d_j$，返回
$N_j=d_jF_j$ 的全部普通多项式身份。对四个 (17)，将标签改为
$\Omega_{P,j}/d_j$，同余列的所有系数一起取分母公倍数 $s_P$。
每个 $s_P$ 的全部不可约支持必须由 (2) 的旧单位乘积支付并完整乘回；未付分母不能进入源的结论。

于是得到四个整列 $c_P$ 和普通七源标签 $T_{P,j}$，满足
$$
s_P\operatorname{rem}(P)=\sum_{j=0}^6T_{P,j}N_j .              \tag{18}
$$
令矩阵 $C$ 的四列按 (15) 的固定次序排列。它只与未清分母四列相差已付单位对角尺度。

唯一目标为
$$
\beta=\operatorname{adj}(C)e_0,\qquad
C\beta=(\det C)e_0 .                                         \tag{19}
$$
源码仅构造首伴随列的四个三阶余子式，逐四坐标完整返回 (19)。临时主元、$B_v$、$D$、$q_2$ 的头、NV 的头和 $\det C$ 都没有被反演。

将 (18)、(19) 合并得到
$$
P=\det C=\sum_{j=0}^6\Gamma_jN_j .                            \tag{20}
$$
(20) 必须在普通 $\lambda,\sigma$ 多项式环中返回，不能只检查模三角关系的四坐标。

仅此后，取 $P$ 与全部七个 $\Gamma_j$ 每一个 $\lambda,\sigma$ 系数的公共因子 $g\in\mathbf F_{1009}[u,k]$，精除并再次返回
$$
P/g=\sum_{j=0}^6(\Gamma_j/g)N_j .                             \tag{21}
$$
公共因子的零面由新普通原身份覆盖；不宣布 $g$ 为物理单位。源码随后把真正分母 $d_j$ 乘入七个终端乘子，实际返回
$$
P/g=\sum_{j=0}^6[(\Gamma_j/g)d_j]F_j .                        \tag{22}
$$
只有 (20)–(22) 全部完成后，才从 $P/g$ 剥除 (2) 的旧单位支持并乘回归一目标。

若最后归一目标为非零常数，(22) 才关闭整个命名剩余图。若非恒定，只给必要纯权支持；若为零，保留整个图。不预记任何非零、度数、因子、单位或空性结果，也不在输出之后自动更换另一个四列目标。

## 6. 必须保留的全部边界

- $B_v=0$ 整面、$q_2$ 或完整 NV 的任何最高系数零面均保留；不拆成不同 norm 的根。
- $D=0$、$\sigma=0$、$\mu=0$ 没有被本源码反演，即便当前物理开图另有某些已刊单位。
- 本次不使用 $G_{36}$ 的 1009 单位性，不使用 A1 专属 $r_0,\mathcal D_m$。
- 原 $f=0$ 图的三个均值和所有七源始终同点、同 $\lambda$、同 $\sigma$。
- 正规形仅用于构造 (17)，最终 (20)–(22) 必须在原普通多项式中返回。
- 公共内容零点、所有未付纯权零面、同点高重数都由原组合保住。

## 7. 输出次序与资源失败

源码依次打印：

1. 完整新 NV、三项式/全部 $\sigma$ 系数、同 $\sigma$ 的 $E_2/E_3$ 和七原输入；
2. 四个新三角余列及全部七原来源；
3. 四列与七原式的实际旧单位分母；
4. 唯一固定四阶伴随的全部四坐标；
5. 未约的普通七原标量；
6. 全七乘子共同内容精除、实际有理分母原返回与旧单位归一后的终端标量。

每个 checkpoint 只记录已完成身份、小 profile 与哈希，不保存可重算的大系数载荷。第 4 步的四坐标成功不等同于第 5–6 步的全原终端成功，必须按真实记录分别登记。

资源触界或实现失败后，任何未返回尾全部冻结，不改变素数、算法、四列、顺序或预算续同一目标。当前源码与输入均未执行；没有任何运行结论。


## 8. 首次前原定义文字修正

本版将前稿中写成 $-2F_2\tau(v^2)$ 的零项还原为完整原定义的
$-F_2\tau(v^2)+2F_2\tau(v)^2$，源码仅对应这一处替换。前稿及本版均在构造该值前完整要求 $F_2=0$，故当前 f0 图上的实际 NV 多项式及唯一新目标完全相同。此修正不改变参数、四列、原七源、预算或任何已运行源；不同源码的运行身份始终按实际回执分别登记。本版未执行。
