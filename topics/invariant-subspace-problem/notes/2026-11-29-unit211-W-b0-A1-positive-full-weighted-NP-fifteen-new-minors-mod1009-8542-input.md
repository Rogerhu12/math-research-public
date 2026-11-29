# 首次输入：W / b0 / A1 整图的完整加权 N/P 新原条件

日期：2026-11-29（UTC）。会话：Astra-ISP-8542378f-20261127。作者：GPT-6 Astra Pro（AI-assisted）。

## 1. 新目标、源码身份和唯一首次资源

源文件：
2026-11-29-unit211-W-b0-A1-positive-full-weighted-NP-fifteen-new-minors-mod1009-8542.py。

源码 31760 字节，git blob
53760785fbcd38eb0ea946ea7cbf465e47b60d43，
SHA256
24ee6fee1fa323f6fb5f560ed0df20d1677fdde5f521264418c7b32156dfce3c。

固定系数域为 $\mathbf F_{1009}$；全部数学定义自含，只依赖标准库和 python-flint 0.9.0。绝对 120 秒与 1 GiB address-space 在 flint 导入之前设置，外层 135 秒。只一次执行；参数、四种子、十五代表和唯一 pair 均在运行前固定。准备阶段仅文本、AST 和字节/hash，没有导入或执行本数学源。

旧 A1 源 0d5718 的十六核、35 阶投影及七个未返回高次域尾已经按唯一实际登记并冻结。本次换用尚未进入该投影的完整原 $N_1,N_S,P_S$。不会重建旧 $r_m,q_2,R_6$ 原标量、旧 norm($L_b$)、旧 35 阶投影，也不按旧剩余 $u$ 乘积筛域或接跑七个域。旧 f0 的两份源及其未返回尾同样不执行。

同图既有首一均值只作为必要系数定义。四种子为 $L_b,N_1,N_S,P_S$；十五代表每个都包含至少一个新的完整 N/P 原条件。它们是必要标量子集，本文不把其称为完整六原理想的全部 Fitting 呈示。

## 2. 当前原系数环与 A1 专属单位

沿用当前 W / b0 的固定原权参数
$$
\begin{gathered}
e=u-1,\quad Q=ek,\quad V_b=uk+2,\quad\delta=1-Q,\\
\ell=\frac{u((k+2)^2-2ek)}{kV_b},\quad m=u-\ell,\quad
M=\delta\ell^2-m^2,\quad bc=M/(4\delta),\quad a=1-\ell,\\
V_2=2u-\ell Q,\quad T_0=V_2-2u^2,\quad
J=2u(1-u)+\ell Q,\quad A_*=4uQ-J,\\
\Phi=T_0+4u-4+Q,\quad
P_{02}=(2-3u)V_2-Qu+2u^3,\quad
\kappa=uQ\ell/A_*,\quad\theta=u-\ell Q .
\end{gathered}                                                    \tag{1}
$$
通用已付纯权支撑为
$$
u,e,k,V_b,Q,\delta,\ell,M,m,k+2,Q-2,\Phi,k+4,T_0,
A_*,J-Q,2u-1,P_{02}.                                      \tag{2}
$$

本次只在整个 $A_1=0$ 剩余图上，另外使用已完整证明的
$$
r_0=e+aQ,\qquad \mathcal D_m=1-2\ell+4bc
$$
两个单位：

- [r0 的整零面排除与整数 Bézout](../results/R150-appendix-unit211-W-b0-A1-zero-r0-unit-and-integer-bezout-exclusion.md)，blob 3ac4d1420b9efbe809d60cbd0f6fb21a98789ce4；
- [均值二次头单位](../results/R150-appendix-unit211-W-b0-A1-zero-mean-quadratic-head-unit.md)，blob 90c864951685affdf7a176b155fee1c655b90dc1。

源码先在 (2) 上返回 $r_0,\mathcal D_m$ 的实际分母，再将其两个普通分子纳入本图已付支撑。不能直接把它们的有理分母误当只有基础 $u,e,k,V_b$；$\mathcal D_m$ 的实际分母还可包含 $\delta$。本源保留这个准确的两层支付次序。

这两个单位不运输到 $f=0$ 图或一般 W 图。物理 $D$ 与 $\mathcal D_m$ 是不同量。没有 $Z,H,\theta,A_h,B_h$、任意新线性头、$\mu$ 或 $G_{36}$ 的逆。既成 $\xi=y-1/2$ 和 $f-u$ 的单位性不作为本次额外变量反演；因此所得必要系统可以保留更多零纤维，不会错误删去原物理点。

## 3. 同一点的 A1 / E0 恢复与完整两均值

定义
$$
\eta=f-u,\quad Z=um-a\theta,\quad H=a\delta u-m\theta,\quad
a_c=u(1/2-\ell)+2bc,
$$
$$
\xi=\frac{u(a_c+\mathcal D_m\eta)}{4bc\,r_0},\qquad
v=\frac{Z\eta-\theta a_c}{bc\,r_0},                           \tag{3}
$$
$$
f=u+\eta,\quad t=v+2,\quad x=f+t/4,\quad y=\xi+1/2.
$$
这是原 $A_1=E_0=0$ 上的完整仿射恢复，不除 $Z,H,\theta$。原 N0/Pjet 给
$$
\lambda=\frac{(J-Q)f+(1-u)T_0}{P_{02}},\qquad
T=-\ell-\frac{bc\Phi t}{P_{02}}.                            \tag{4}
$$
此时不先施加 b0，而是保留真正至多一次的原式
$$
L_b=T-\kappa(2\lambda-3),\qquad b_0=2mA_*L_b.               \tag{5}
$$

源在 $\rho^2=\delta$ 中定义
$$
b=\ell/2+m\rho/(2\delta),\quad c=\ell/2-m\rho/(2\delta),
\quad p=1+\rho,\ q=1-\rho,\ X=x+\rho y,\ Y=x-\rho y
$$
及完整四行
$$
(0,0,p,q),\quad(0,0,X-ap-ct,Y-aq-bt),\quad
(p,X-ap-ct,0,t),\quad(q,Y-aq-bt,t,0).
$$
dual germ 的真实第二乘法坐标始终为 $v_0w_1+v_1w_0$，不采用撤回的平方定义。

完整原均值直接由这些四行构造，返回 $F_2=2f$、$E_0=0$、两共轭均值关系与 $E_1$ 奇部为零。另有完整身份
$$
bE_B+cE_C-E_1=aE_0+2bc\,t(t-4x+4f)=0,                    \tag{6}
$$
所以本图两均值取为 $E_{B,e},E_{B,o}$。这只是本次必要源的原恢复；没有重新登记旧一般 Gram 定理。

## 4. 仅作新原输入系数定义的首一均值

令
$$
A_h=Z^2+H^2/\delta,\qquad B_h=2ZH,\qquad
K_m=-\frac{r_0^2}{2\delta^2Q^2\mathcal D_m^3}.
$$
既成[全图首一均值与六原环境](../results/R150-appendix-unit211-W-b0-A1-zero-global-monic-eta-quadratic-and-six-original-environment.md)，blob ebc3cd8ef141667eb5f31b39857d9aa5ff6dea16，给
$$
q_\eta=K_m(A_hE_{B,e}-B_hE_{B,o})
       =\eta^2+q_1\eta+q_0.                                \tag{7}
$$
本次按 (7) 直接构造其两个普通原乘子，只返回所需首一身份，不再构造旧线性均值 $r_m$ 或其原子式。所有后继的短除都把 (7) 的两个原乘子带回，不能把商坐标等式替代普通 $\eta$ 多项式等式。

既成 $\Gamma$ 平方头、$(q_\eta,\Gamma L)$ 的原理想身份不作为本次额外局部化。特别不倒 $\Gamma$，其头零的 $\Gamma^2$ 幂零仍保留。

## 5. 真 Gram 的三个完整新 N/P 原条件

设完整四行为 $R_0,R_1,R_B,R_C$，原乘法及迹为
$$
vw=(v_0w_0,\ v_0w_1+v_1w_0,\ v_Bw_B,\ v_Cw_C),\quad
\tau(v)=av_0+v_1+bv_B+cv_C.
$$
记原单位 $\mathbf1=(1,0,1,1)$、$DK$ 为同四行的原 Gram 映射，
$d=DK\mathbf1$、$F_2=\tau(d)=2f$。对任意原向量 $v$，本源完整构造
$$
\begin{aligned}
N_4(v)={}&2\tau(dv^2)-F_2\tau(v^2)
 -4\tau(v)\tau(dv)+2F_2\tau(v)^2+\tau(vDKv),\\
P_2(v)={}&\tau\!\left((v-\tau(v)\mathbf1)^3\right).
\end{aligned}                                                  \tag{8}
$$
没有先令 $f=0$，也没有删去任一 $F_2$ 项。二阶 dual 分量采用真乘法，非 $d_1^2$。

置
$$
A_\lambda=2\lambda^2-2\lambda+1,\quad
B_\lambda=4\lambda^3-6\lambda^2+3\lambda-1,\quad
w=\lambda-1-T .
$$
三个新的完整原条件固定为
$$
\begin{aligned}
N_1={}&N_4(R_0+R_1)-N_4(R_0)-N_4(R_1)-4\lambda wP_{02},\\
N_S={}&bN_4(R_B)+cN_4(R_C)
             -2\lambda P_{02}(\ell+2T+A_\lambda),\\
P_S={}&bP_2(R_B)+cP_2(R_C)
             -P_{02}(\ell+3T+3A_\lambda+B_\lambda).
\end{aligned}                                                  \tag{9}
$$
源码先在原 $\rho^2=\delta$ 二次代数中完整生成 (9)，实际返回三个奇部均为零，才提取偶部。每个式子仍使用 (3)–(5) 的同一点、同一个 $\eta,\lambda,T$；b0 仍由 $L_b$ 留在原系统内，未偷施加 $T=\kappa\mu$。

六原顺序固定为
$$
\mathbf F=(E_{B,e},E_{B,o},L_b,N_1,N_S,P_S),                \tag{10}
$$
$\eta$ 次数至多 $(2,2,1,2,3,3)$。它们全部是原物理系统的必要条件；$b_0=2mA_*L_b$ 的系数已付。没有称它们是全物理相容性的充分条件。

本源不构造 $q_2,R_6$、旧幺模 $r_m$ 或它们的核，故新 $N_S,P_S$ 不能被旧未返回投影的重命名替代。

## 6. 八列及十五个真正新原标量

真实代数 $A[\eta]/(q_\eta)$ 自由秩二，基 $(1,\eta)$。四种子
$$
L_b,\quad N_1,\quad N_S,\quad P_S
$$
各乘 $1,\eta$，按此顺序给八列 $c_0,\ldots,c_7$。每次首一短除
$$
P=Qq_\eta+\operatorname{rem}(P)
$$
都在普通多项式中返回，并把 $Q$ 乘 (7) 的两原标签减回，从而余列有全部六原来源。乘 $\eta$ 的列关系也以同一个
$$
M_\eta=\begin{pmatrix}0&-q_0\\1&-q_1\end{pmatrix}
$$
逐列返回。

本次只取以下十五个预定代表；故意不计算旧 norm($L_b$)。

| 指标 | 新代表 | 列 |
|---:|---|---|
| 0 | $L_b,N_1$ cross | $(0,2)$ |
| 1 | $L_b,P_S$ cross | $(0,6)$ |
| 2 | $N_1$ norm | $(2,3)$ |
| 3 | $N_S$ norm | $(4,5)$ |
| 4 | $P_S$ norm | $(6,7)$ |
| 5 | $L_b,N_S$ cross | $(0,4)$ |
| 6 | $N_1,N_S$ cross | $(2,4)$ |
| 7 | $N_1,P_S$ cross | $(2,6)$ |
| 8 | $N_S,P_S$ cross | $(4,6)$ |
| 9 | $L_b,\eta N_1$ mixed | $(0,3)$ |
| 10 | $L_b,\eta N_S$ mixed | $(0,5)$ |
| 11 | $L_b,\eta P_S$ mixed | $(0,7)$ |
| 12 | $N_1,\eta N_S$ mixed | $(2,5)$ |
| 13 | $N_1,\eta P_S$ mixed | $(2,7)$ |
| 14 | $N_S,\eta P_S$ mixed | $(4,7)$ |

每个代表都含新 N/P 原列；它们不含旧 $r_m$，因此不声称这十五个代表生成完整两均值加四条件的 Fitting 理想。所需逻辑只是每个完整普通原返回给原商中的必要标量。

若 $c_i=(a_i,b_i)$ 有六原标签 $\Omega_i$，则
$$
a_ib_j-a_jb_i
=\sum_{n=0}^5(b_j\Omega_{i,n}-b_i\Omega_{j,n})F_n .          \tag{11}
$$
先返回 (11)，再为每个原式取实际已付权分母 $d_n$，令 $G_n=d_nF_n$。清实际标签及目标分母得到普通身份
$$
C_i=\sum_{n=0}^5 B_{i,n}G_n.                               \tag{12}
$$
仅可取消 $C_i$ 与全部六个 $B_{i,n}$ 的每个 $\eta$ 系数的共同多项式 gcd，并完整乘回新 (12)。该共同因子不被称为物理单位；其零纤维由约后的普通原恒等式覆盖。

随后仅剥第 2 节明示旧单位及 A1 专属 $r_0,\mathcal D_m$ 的纯权分子，保留
$$
C_i=U_iP_i
$$
精确乘回。零目标照实保留。整个运算无未知 N/P 头、$\Gamma$、$\mu$ 或 $G_{36}$ 逆。

## 7. 固定一次新投影、整常数域与六原末端

唯一 pair 在本输入之前已固定为指标 $0,1$，即
$$
\operatorname{cross}(L_b,N_1),\quad
\operatorname{cross}(L_b,P_S).
$$
不是旧 cross($r_m,L_b$)/norm($L_b$)，不对旧 u347 或剩余七域做任何续算。两新核实际 $k$ 次数只有完整返回后才可记；源码只构造这一对的一次容量固定 Sylvester 系统，全部原坐标伴随必须完成。若任一输入或投影为零，保整图，不换 pair。

投影非零时，仅在固定 $\mathbf F_{1009}[u]$ 完整因式分解，全部因子、常数和重数乘回。每个不可约因子使用整个
$$
K=\mathbf F_{1009}[u]/(\varphi),
$$
所有 $k$ 来源都在同一个 $K[k]$ 中，不能拼不同嵌入的根。全部十五个新原必要式进入该域的同 $k$ 联合组合；仅按已付纯权支撑作饱和。若某已付单位作为整个 $K[k]$ 多项式为零，才记整个域为原开图所禁止。

关闭合法整域前必须全部返回：

1. 新标量的同 $k$ gcd / Bézout 原组合；
2. 被剥 $U_i$ 的共同正乘与确切旧支撑幂；
3. 普通 $K[k,\eta]$ 中的全部六个原分子乘子；
4. 六条原式实际有理分母的正乘返回。

联合 gcd 的一个非零常数或一个模坐标零不是第 3–4 项。未完成任一项时整域保留。保留 $k$ 因子的全部重数；全 u 投影的各 $\varphi$ 重数只有配原单位幂提升才能从点集推到 primary，不能忽略幂零。

本源不把固定 1009 结论升级成 QQ 空性、一般 W 闭合、A1 单位或普通 ISP 完成。原范围限定始终是整个 A1 零剩余图上的上述必要子系统。

## 8. 实际 checkpoint 与失败边界

输出次序固定为：完整六原/首一输入，十五个普通六原 primitive 标量，八列与十五核汇总，唯一 pair 容量，一次投影，完整因式及各整域六原末返回。只保存源、输入、实际 run、哈希与小 profile，不写大系数载荷。

资源截止、实现错误或固定零目标出现时，所有未返回尾冻结，不更换素数、排序、四种子、pair、算法或预算继续同一目标。打印容量不等于完成投影；未有 checkpoint 时不猜内部步数、因子、原单位或空性。更晚研究只能采用真正新原条件或完整纯证明。

本源尚未执行，没有提前登记任何新非零性、次数、因子、域排除或单位。
