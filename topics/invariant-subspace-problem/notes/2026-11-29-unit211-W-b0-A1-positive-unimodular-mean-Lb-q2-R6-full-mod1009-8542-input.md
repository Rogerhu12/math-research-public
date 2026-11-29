# 首次输入：W / b0 / A1 整图的幺模线性均值、Lb 与一般 T 原值

日期：2026-11-29（UTC）。会话：Astra-ISP-8542378f-20261127。作者：GPT-6 Astra Pro（AI-assisted）。

## 1. 固定源码与首次资源边界

源名为
`2026-11-29-unit211-W-b0-A1-positive-unimodular-mean-Lb-q2-R6-full-mod1009-8542.py`。

源为 31831 字节，git blob
0d5718d6dd197768bd39d2b9c9a9b31eb0535d13，SHA256
e40e3159a3514b51edd600b2114656def2de52704d75bd47141e892ebc6a0675。

这是整个 $A_1=0$ 图的第一份原计算输入，固定 $\mathbf F_{1009}$。源码自含全部数学定义；只依赖标准库与 python-flint 0.9.0，不读取旧系数载荷。绝对 120 秒和 1 GiB address-space 在 flint 导入之前设置，外层 135 秒；只执行一次，没有内层重置、续轮、提高预算或改变目标。准备阶段只做文本构造、AST 语法解析和字节/hash 核对，没有导入或执行数学源。

本次首次输入一开始即选定原生 nmod_poly 的一元乘除，并逐次乘回。它仅用于此不同的 $A_1=0$ 原图；没有运行或恢复已冻结的 $f=0$ 71bf 旧十二列/36 核/47 阶目标，也没有运行或恢复 096ecf 的四核/120 阶投影。它们的整个未返回尾仍各自冻结。

原两均值头、全图单位与幺模结构已经完整纸证，本源只按那些原定义构造本次不同的五原系统，不将这些旧纸证另设重复运行门。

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

## 4. 首一二次与幺模线性补式

设
$$
A_h=Z^2+H^2/\delta,\quad B_h=2ZH,\qquad
K_m=-\frac{r_0^2}{2\delta^2Q^2\mathcal D_m^3}.
$$
既成原恒等式给
$$
q_\eta=K_m(A_hE_{B,e}-B_hE_{B,o})
       =\eta^2+q_1\eta+q_0,                                \tag{7}
$$
$$
r_m=B_hE_{B,e}-\delta A_hE_{B,o},\qquad\deg_\eta r_m\le1.
                                                                    \tag{8}
$$
本次返回 (7)、(8) 的实际原标签，并返回两个反向原身份
$$
E_{B,e}=\frac{-\delta A_hq_\eta+K_mB_hr_m}{U_m},\quad
E_{B,o}=\frac{-B_hq_\eta+K_mA_hr_m}{U_m},\qquad
U_m=\frac{r_0^2M^2}{2\delta\mathcal D_m}.                    \tag{9}
$$
$U_m$ 已是上述本图单位，因此两均值与 $(q_\eta,r_m)$ 精确等理想，包含非约化结构。不能把单独的 $A_h$ 或 $B_h$ 付成单位。$r_m$ 和 $L_b$ 的一次头同时为零、甚至原式整体为零的全部面都保留。

完整纸证见[首一环境](../results/R150-appendix-unit211-W-b0-A1-zero-global-monic-eta-quadratic-and-six-original-environment.md)和[幺模补式及一般 T 原值](../results/R150-appendix-unit211-W-b0-A1-zero-unimodular-linear-mean-and-general-T-value-tags.md)，blob 分别为 ebc3cd8ef141667eb5f31b39857d9aa5ff6dea16 与 8e2792f3e2645f9d01add870eadcc1c2d0f1b748。

## 5. 保留一般 T 的完整原 q2 / R6

定义
$$
A_\lambda=2\lambda^2-2\lambda+1,\quad
B_\lambda=4\lambda^3-6\lambda^2+3\lambda-1,
$$
$$
D=\ell A_\lambda-T^2,\quad
K_3=\ell^2B_\lambda-3\ell A_\lambda T+2T^3,\quad
C_*=A_*m^2+J\delta\ell^2,
$$
$$
a_\Delta=M\ell^2Q(3-4\lambda)+MA_*T^2
       +2MuQ(3-2\lambda)\ell T+DC_*,
$$
$$
q_2=2a_\Delta/\ell,\qquad R_6=MK_3^2-4m^2D^3.              \tag{10}
$$
本源实际返回完整一般 T 式
$$
q_2=2C_*A_\lambda+2M\ell Q(3-4\lambda)-8uQ\delta\ell T^2
       +\frac{4MA_*}{\ell}T L_b.                           \tag{11}
$$
不能省略最后一项后再声称有原五式标签。

其原理想来源是
$$
q_v=M\sigma^2-D=\ell E_2,\quad
H_v=K_3-2mD\sigma
=\ell(2m\sigma+3\ell+3T)E_2-\ell^2E_3,
$$
$$
q_2=\frac{2M\ell}{\Phi}E_\Delta-2C_*E_2
        -\frac{4MmA_*}{\ell}\sigma L_b,\qquad
R_6=MH_v(K_3+2mD\sigma)+4m^2D^2q_v.                        \tag{12}
$$
$D,\sigma$ 只正乘，全部分母均为已付纯权单位。本次五原源固定为
$$
\mathbf F=(E_{B,e},E_{B,o},L_b,q_2,R_6),                   \tag{13}
$$
次数至多 $(2,2,1,2,6)$。这些是整个原物理系统的必要子系统，不单独称为充分物理模型。任何末五原单位返回可按 (5)、(12) 复合到真正原条件。

## 6. 真二元环境、八列和十六个固定原标量

在真实自由二元代数 $A[\eta]/(q_\eta)$ 中，四种子
$$
r_m,\quad L_b,\quad q_2,\quad R_6
$$
各取 $1,\eta$ 倍，按这个次序形成八列 $c_0,\ldots,c_7$。每个首一短除同步保留商乘 (7) 的原标签；所有余式必须逐 $\eta$ 坐标返回到 (13) 的全部五原式。

乘 $\eta$ 的矩阵为
$$
M_\eta=\begin{pmatrix}0&-q_0\\1&-q_1\end{pmatrix}.
$$
返回 $c_{2i+1}=M_\eta c_{2i}$。全部 28 个最大子式由下列预定 16 个代表生成；此生成关系只用
$\det(Mx,My)=q_0\det(x,y)$ 与
$\det(Mx,y)+\det(x,My)=-q_1\det(x,y)$，没有 $q_0$ 逆。

| 指标 | 代表 | 列 |
|---:|---|---|
| 0 | $r_m,L_b$ cross | $(0,2)$ |
| 1 | $L_b$ norm | $(2,3)$ |
| 2 | $r_m$ norm | $(0,1)$ |
| 3 | $q_2$ norm | $(4,5)$ |
| 4 | $R_6$ norm | $(6,7)$ |
| 5 | $r_m,q_2$ cross | $(0,4)$ |
| 6 | $r_m,R_6$ cross | $(0,6)$ |
| 7 | $L_b,q_2$ cross | $(2,4)$ |
| 8 | $L_b,R_6$ cross | $(2,6)$ |
| 9 | $q_2,R_6$ cross | $(4,6)$ |
| 10 | $r_m,\eta L_b$ mixed | $(0,3)$ |
| 11 | $r_m,\eta q_2$ mixed | $(0,5)$ |
| 12 | $r_m,\eta R_6$ mixed | $(0,7)$ |
| 13 | $L_b,\eta q_2$ mixed | $(2,5)$ |
| 14 | $L_b,\eta R_6$ mixed | $(2,7)$ |
| 15 | $q_2,\eta R_6$ mixed | $(4,7)$ |

对列 $(a_i,b_i)$ 及原标签 $\Omega_i$，子式
$a_ib_j-a_jb_i$ 的原标签固定为 $b_j\Omega_i-b_i\Omega_j$。先返回有理原身份，再清全部五原式实际分母，得到普通身份
$$
\mathcal C_i=\sum_{j=0}^4 B_{ij}N_j,\qquad N_j=D_jF_j.
                                                                    \tag{14}
$$
仅可取消左端与全部五个 $B_{ij}$ 每个 $\eta$ 系数的共同多项式 gcd，并重新完整乘回。随后只剥 (2) 与本图 $r_0,\mathcal D_m$ 的旧单位支撑，保留
$\mathcal C_i=U_iP_i$ 的精确身份。

共同内容的零纤维由约除后的普通恒等式保留；不能称其为物理单位。取消后的必要式不冒称与未取消的 Fitting 理想精确相等。任何零子式照实保留。

## 7. 唯一投影与全剩余域返回

唯一投影 pair 固定为指标 $0,1$，即线性均值与 Lb 的 cross、Lb 的 norm；没有点值选列或按输出换 pair。两者的实际 $k$ 次数在完成后才可得知，随后只建一次固定容量 Sylvester 系统。所有原坐标须完整返回。若任一固定输入为零，保留整个图，不换目标；若投影为零，亦保留整个图。

源码在进入矩阵以前输出已知容量参数。容量记录不是行列式返回。若截止发生在矩阵中，没有相应 checkpoint 就不能推测行列式、因子、内部消元进度或零性。

若非零纯 $u$ 投影完整返回，仅在固定 $\mathbf F_{1009}[u]$ 作全部因式分解，并乘回常数、因子及全部重数。每个不可约因子建立整个域
$K=\mathbf F_{1009}[u]/(\varphi)$；不会只选某个嵌入或样点。所有 $k$ 依赖式都在同一个 $K[k]$ 内作完整 gcd / Bézout，保留其重数。

域中一个已付单位若作为整个 $K[k]$ 多项式为零，该整域才被已付支撑排除。否则从全部本次原必要标量作同 $k$ 联合原组合，再只饱和旧纯权支撑。没有倒未知 $k$ 头、联合 gcd、共同根或已剥的 $k$ 依赖单位。

关闭一个域前，必须同时完成：

1. 同 $k$ 的全部标量 Bézout 原乘回；
2. 清所有 $U_i$ 的正乘，保留共同的原支持幂；
3. 全部五个普通原多项式的逐 $\eta$ 坐标返回；
4. 实际五原分母的正乘返回。

仅获 gcd=1 的打印、去掉幂零的数值点或中途余式不能代替这四项。剩余域未闭时完整保留。本输入不将模素数结果直接升级为 QQ 长度、特征零空性或普通 ISP 完成。

## 8. 输出与失败边界

源码依次输出完整五原输入/首一与双向均值、各 primitive 原标量、16 核汇总、固定 pair 容量、唯一投影、全因子及各整域末返回。只记录实际完成的 checkpoint、可复现哈希、来源与小 profile，不保存大系数载荷或拆块缓存。

实现错误、资源边界或固定零目标出现时，当前原目标的未返回尾整体冻结，不改算法、素数、顺序、pair 或预算续跑。其他真正不同的原条件可成为下一输入，但不能以更换名称的方式续本目标。本次执行前没有数学结果，所有非零性、因子和新单位均以唯一实际完整返回为准。
