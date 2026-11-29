# W / b0 / f0 的整 $J_N=0$ 权三次：新真 N1–NV 四次、三角十二环境及完整原域返回输入

日期：2026-11-29（UTC）。会话 Astra-ISP-8542378f-20261127。AI-assisted GPT-6 Astra Pro。

**首次前输入已冻结；唯一执行已结束。实际 C76、七个完整整域和剩余 C29／核心长度≤174见[正式稿](../results/R150-appendix-unit211-W-b0-f-zero-JN-original-C76-cover-seven-fields-and-C29-length-174.md)。以下保留事前输入和原源身份；29次域及全部未返尾冻结，不再执行。** 源为自含 Python / python-flint，固定 $\mathbb F_{1009}$，唯一预算 120 秒、1 GiB，外层 135 秒。没有已得秩、投影次数、因子、剩余域或排空声明。实际中止后所有未返范围保持未完成，不续域、不重排、不加时。

## 1. 原范围、参数与唯一新分支

只工作于此前已经定义的真 $\mathbb F_{1009}$ W/b0/f0 原单位图。令

$$
e=u-1,\quad Q=ek,\quad V_b=uk+2,\quad
N_w=(k+2)^2-2ek,\qquad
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
\Phi=T_0+4u-4+Q,\quad
\theta=u-\ell Q.
$$

谱坐标始终是同一点的

$$
\mu=2\lambda-3,\qquad
\kappa=\frac{uQ\ell}{A_*},\qquad T=\kappa\mu.
\tag{1}
$$

不支付一般 $\mu$，也不支付 $J$、$C_N$ 或 $J_N$。

新附加原权条件是

$$
J_N=mP-M\Phi=0.
\tag{2}
$$

[固定 T 的完整 NV–N1 原推导](../results/R150-appendix-unit211-W-b0-f-zero-two-NV-unit-heads-fixed-T-N1-and-original-quartic-elimination.md)
已给完整权恒等式

$$
J_N=\frac{2ue^2\ell}{V_b^2}F_N(e,k),
$$

$$
F_N=e^2k^3+(4e^2-5e-1)k^2+
(8e^2-16e-2)k-16e.
\tag{3}
$$

前因子是旧单位。因此整个 $J_N=0$ 与 $F_N=0$ 双向等价，且

$$
q_k=F_N/e^2
\tag{4}
$$

是 $\mathbb F_{1009}[e,e^{-1}][k]$ 中首一三次。源只用这个**新权三次的准确原定义**，不取某个 $k$ 根、不假定它平方自由或不可约。$J_N\ne0$ 补图不属于本输入，完整保留。

## 2. 全部已付支持与分母

纯权支持限定为

$$
e,\ u,\ 2u-1,\ k,\ V_b,\ Q,\ \delta,\ \ell,\ M,\ m,\ k+2,\
Q-2,\ \Phi,\ k+4,\ T_0,\ A_*,\ J-Q,\ P.
\tag{5}
$$

这些只沿既刊 W/b0 的原 1009 剩余单位来源使用。原坐标整性和 $P$ 的单位不能用旧错误 dual mean 或裸模空性代替。

进一步保留原 $D,\sigma,K_3,\lambda,t$ 单位。两次新的真实 f0 原头排除支付

$$
A_v=T+u\sigma,\qquad B_v=2T+2m\sigma-\ell\mu
\tag{6}
$$

在当前真 f0 原商中为单位，来源分别是

- [首 NV 因子的完整真 N1 排除](../results/R150-appendix-unit211-W-b0-f-zero-entire-first-NV-factor-original-N1-norm-exclusion.md)；
- [第二因子的新真 N1 范数完整返回](../results/R150-appendix-unit211-W-b0-f-zero-entire-Bv-factor-true-N1-norm-original-exclusion.md)。

这不是恢复旧 e207 的错误泛域覆盖。新源的 dual $E_1$ 明确包含两个交叉项。这里也没有把完整 NV 当成 $A_vB_v$ 的乘积。

原权有理式的每个分母都对 (5) 的**实际分子**反复精确 gcd 剥除，且逐次回乘，余常数才接受。源中没有把任何依赖 $k,\lambda,\sigma$ 的单位范数付成纯 $e$ 单位。泛域求逆所产生的新纯 $e$ 分母在第 7 节成为异常覆盖。

## 3. 真原 Gram、N1 与完整 NV

在 $f=0$、已恢复原 E0/N0 且施加原 P-jet 的坐标中取

$$
W=T_0/2,\qquad
S=\frac{(1-u)T_0-\lambda P}{Q},\qquad
g_P=P(T+\ell)+T_0S,
$$

$$
t=-\frac{g_P}{bc\Phi},\qquad
V=S+bct,\qquad
x=\frac{\theta V-mW}{M},\quad
y=\frac{\ell W-uV}{M}.
\tag{7}
$$

分母 $bc\Phi$ 是旧单位，所以这是原 P-jet 的双向消元。准确来源为

$$
P_{\rm jet}-3wP=3L_P,\qquad
L_P=g_P+bc\Phi t,\qquad w=\lambda-1-T.
\tag{8}
$$

尤其 $G=\lambda P-(1-u)T_0$，没有把 $1-u$ 换成 $1-\ell$。

在完整二次权代数 $\rho^2=\delta$ 中

$$
b=\frac{\ell+m/\rho}{2},\quad c=\frac{\ell-m/\rho}{2},
\quad p=1+\rho,\quad q=1-\rho,\quad X=x+\rho y,\quad Y=x-\rho y.
$$

源直接构造四个原行、dual 乘法、$\tau$、$DK$、$d=DK(1)$。原二重点的一次均值为

$$
E_1=2\tau(g_0g_1)-2\tau(dg_1)-4d_0d_1+2F_2d_1.
\tag{9}
$$

两个 singleton 仍用它们自己的普通平方式。$E_{B,e},E_{B,o}$ 是共轭两式的完整偶奇系数。源核回 $F_2=0$、原 E0、原 $N_4(g_0)=2\lambda P$、共轭运输及每个完整误差。

完整 N4 是

$$
N_4(v)=2\tau(dv^2)-F_2\tau(v^2)
-4\tau(v)\tau(dv)+2F_2\tau(v)^2+\tau(vDKv).
$$

取

$$
h_B=1+\frac{T+m\sigma}{\ell}-\rho\sigma,\quad
h_C=1+\frac{T+m\sigma}{\ell}+\rho\sigma,\quad
v=(1,w,h_B,h_C),
$$

得到完整 $NV=N_4(v)$。同点的真 N1 为

$$
N_1=N_4(g_0+g_1)-N_4(g_0)-N_4(g_1)-4\lambda wP.
\tag{10}
$$

不是某个最高部分，也不是仅有名称相同的替代多项式。

同时

$$
A_2=2\lambda^2-2\lambda+1,\quad
B_3=4\lambda^3-6\lambda^2+3\lambda-1,
$$

$$
D=\ell A_2-T^2,\quad
K_3=\ell^2B_3-3\ell T A_2+2T^3,
$$

$$
E_2=\frac{M\sigma^2-D}{\ell},\qquad
H=K_3-2mD\sigma
=\ell(2m\sigma+3T)E_2-\ell^2E_{3,c}.
\tag{11}
$$

因此 $H$ 具有完整同 $\sigma$ 的二、三矩原来源。原 $q_2$ 以既有原定义生成，并回返 b0 上的准确短式

$$
q_2=2C_*A_2+2M\ell Q(3-4\lambda)-8uQ\delta\ell T^2,\qquad
C_*=A_*m^2+J\delta\ell^2.
\tag{12}
$$

不以此必要行冒称全部物理关系等价。

## 4. 新四次 $\mathcal R_N$ 保留固定 T 的真实原倍

沿前引纯稿，先保固定 $T$ 的完整恒等式，再代入 (7)：

$$
NV=c_vt+d_v,\qquad
c_v=\frac{2bc}{\ell^2}A_vB_v.
$$

设

$$
\mathcal R=\frac{T^2+2mT\sigma-M\sigma^2}{\ell^2},
\quad
\mathcal G=\frac{-uT-(u^2-\ell^2Q)\sigma}{\ell},
$$

$$
d_v=2\left[-\mathcal RS+w\mathcal G+
\frac{B_v}{\ell}\left(uw-W\sigma+\frac{A_vS}{\ell}\right)\right].
\tag{13}
$$

真 N1 的一次接口是

$$
N_1-2eE_1=\widehat A_N+\widehat B_Nt,
\qquad
\delta\widehat B_N=mP\lambda+C_N,
$$

$$
C_N=\frac{[ue+(1-\ell)\ell Q]T_0}{2}-2e^2M.
\tag{14}
$$

$\widehat A_N$ 的完整常数项按前引纯稿生成。消 P-jet 后的另一表示满足

$$
B_N=\widehat B_N-4\lambda bc\Phi,\qquad
\delta B_N=J_N\lambda+C_N,
$$

而完整行之间差 $+4\lambda L_P$。源保留这个差，不能把两种自由环表达直接混同。

唯一新四次 seed 为

$$
\boxed{\mathcal R_N=c_v\widehat A_N-\widehat B_Nd_v
=c_vN_1-2e c_vE_1-\widehat B_NNV.}
\tag{15}
$$

它与 $NV,E_1$ 合在一起，在原 $c_v$ 单位商中精确保留 N1。没有反演 $C_N,\widehat B_N,J_N,\mu$。本输入只考察新增 (2)，不是把 (15) 当成完整原系统。

## 5. 真三角环境与九原普通标签

源的九个普通原误差按顺序为

$$
(E_1,E_{B,e},E_{B,o},q_2,E_2,H,NV,N_1,F_N).
\tag{16}
$$

其中最后一项是 (3) 与真正 $J_N$ 的旧单位换元。每个有理误差都先保其准确分子 $N_i$ 和分母 $D_i$，回乘 $N_i=D_iF_i$。

### 5.1 原三均值给首一 $\lambda^2$

只再生已刊首一二环境的必要原定义。三均值的 $(V^2,Vt,t^2)$ 头矩阵为

$$
\mathcal H=
\begin{pmatrix}
-2V_2/M&\theta/\delta&0\\
-2(\theta^2+\delta u^2)/M^2&-1&\ell/2\\
4\theta u/M^2&-1/\delta&-m/(2\delta)
\end{pmatrix},
\qquad \det\mathcal H=-Q/\delta^2.
\tag{17}
$$

取显示伴随给出的纯权行 $\gamma$，使

$$
\gamma\mathcal H=(1,-2bc,(bc)^2).
$$

则 $q_S=\gamma_1E_1+\gamma_2E_{B,e}+\gamma_3E_{B,o}$ 的二次部分是 $(V-bct)^2=S^2$。由 (7) 的 $S_\lambda=-P/Q$，

$$
q_\lambda=(Q/P)^2q_S
\tag{18}
$$

为首一 $\lambda^2$。源将三实际原乘子共同清分母，得到普通

$$
Q_\lambda=\sum_i U_iN_i,\qquad
[\lambda^2]Q_\lambda=h_\lambda(e,k),
\tag{19}
$$

且 $h_\lambda$ 只含 (5) 的旧支持。未运行任何旧十二列、36 类 minor、旧投影或旧域。

### 5.2 原 E2 给首一 $\sigma^2$

$N_{E_2}$ 对 $\sigma^2$ 的头 $h_\sigma(e,k)$ 也只含旧支持。
在 $\mathbb F_{1009}(e)[k]/q_k$ 中，两个头各由完整多项式扩展 Euclid求逆：

$$
I_\lambda h_\lambda+J_\lambda q_k=1,\qquad
I_\sigma h_\sigma+J_\sigma q_k=1.
\tag{20}
$$

这里只在**泛参数系数域**做运算。如果任一 gcd 非常数，程序明确保留整个新曲线并停止，不选其中一个根，不另做泛域分裂。

对 $k$ 作首一短除，保留普通商：

$$
\bar q_\lambda=I_\lambda Q_\lambda-K_\lambda q_k,\qquad
\bar q_\sigma=I_\sigma N_{E_2}-K_\sigma q_k.
\tag{21}
$$

它们分别对 $\lambda,\sigma$ 首一二次，故

$$
\mathcal B=\mathbb F_{1009}(e)[k,\lambda,\sigma]/
(q_k,\bar q_\lambda,\bar q_\sigma)
\tag{22}
$$

为真正自由十二元的三角环境，基为

$$
k^i\lambda^j\sigma^h,\qquad 0\le i<3,\quad 0\le j,h<2.
$$

这只是环境；加入其余原关系后不再假定自由或约化。普通除法固定先 $\sigma^2$、后 $\lambda^2$、最后 $k^3$。每一步保留并回乘原商，所有首项下降和重数均在模型内。

## 6. 固定新七 seed 与泛域唯一目标

固定 seed 顺序为

$$
\mathcal R_N,\ NV,\ H,\ q_2,\ E_1,\ E_{B,e},\ E_{B,o}.
\tag{23}
$$

每条先清它与九原实际标签的共同分母，保留整数化尺度及全部九原普通身份。它们乘全部十二基得到 **84 个新原列**，每列完整三角除式返回。

泛域只试一个目标：$1$。若未返回，明确保留整个 $J_N=0$ 图，停止，不换 seed、不追加其它泛域目标。秩与目标是否可达均没有预先假定。

若返回，先把列乘子合并到七 seed，再用 (21) 合回全部九原；最后把 $q_k=F_N/e^2$ 合入第九个原标签。必须先实际核对

$$
1=\sum_{i=1}^9\Omega_iN_i
\quad\text{于 }\mathbb F_{1009}(e)[k,\lambda,\sigma].
\tag{24}
$$

不把单纯的余式向量为零代替 (24)。

## 7. 纯 e 异常覆盖：只看真实终端分母

取 (24) 的全部**最终九个普通乘子**中实际纯 $e$ 分母的最小公倍数。清分母后，连目标与全部九乘子同时除共同因子，逐项重新回乘。得到

$$
C_{\rm full}(e)=\sum_i B_i(e,k,\lambda,\sigma)N_i.
\tag{25}
$$

只有从 (5) 原单位支持中实际精除的因子可以移入原单位乘子 $U_{\rm paid}$：

$$
C_{\rm full}=U_{\rm paid}C(e).
\tag{26}
$$

新的 $C(e)$ 才是必要覆盖。过程中产生的头范数、矩阵主元或其它纯 $e$ 分母均**没有**被预先支付。若它们在真正终端完全约消，(25) 本身已在该零面成立；若未约消，其零面保留在 $C$ 中。

源把第九项再用 $F_N=J_N/(2ue^2\ell/V_b^2)$ 运输回真正 $J_N$，然后乘全部原实际分母，完成一次完整 ordinary 九原返回。这个旧单位转换的分母也逐项检查。

$C$ 为常数时才可由本次完整原恒等式关闭该命名图；非常数时只做一次完整 $\mathbb F_{1009}$ 因式分解并回乘，所有新因子及原重数全部进入第 8 节。

## 8. 每个完整常数域中的旧权 primary 分量

对每个完整不可约因子 $\varphi(e)$，只进入

$$
K_\varphi=\mathbb F_{1009}[e]/(\varphi),
$$

不选一个嵌入或剩余根。若某个旧单位分子在整个 $K_\varphi[k]$ 恒零，源给普通 $\varphi$ 倍数返回后才禁该整域。

否则仍取完整首一 $q_k$。令 $W_{\rm old}(k)$ 为 (5) 的全部实际分子乘积。对每个旧单位分子，反复以 gcd 删除它在 $q_k$ 中的**完整 primary 厚度**，得到

$$
q_k=b(k)g(k),\qquad (b,g)=1.
\tag{27}
$$

这里 $g$ 保留所有未被旧单位排掉的 $k$ 根和重数，没有选择单根。源逐次返回除式及完整乘回。

为防止把被删因子当作普通单位直接丢弃，取 $R_w$ 为全部旧权分子乘积对完整 $q_k$ 的短余式。每个乘法与除法都构成普通原支撑 DAG。由于 $\deg q_k=3$，源**实际检查**

$$
R_w^3=bL_w
\tag{28}
$$

并返回完整商。这个正幂界保所有 $k$ 重数。

若 $g$ 为常数，才实际构造整个旧权分子乘积的三次，检查它属于 $(q_k)$，再回到九原分子和 $\varphi$。这给原单位的正幂为零，排该整域；不会运行后面的 $\lambda,\sigma$ 矩阵。

若 $g$ 非常数，则只在完整 $K_\varphi[k]/g$ 中重建 (20)–(21)，得到维数

$$
d_\varphi=4\deg g\le12
\tag{29}
$$

的真三角环境，仍保全部 $\lambda,\sigma$ 根和重数。若所需头未成单位，该域直接保留，不改分裂策略。

## 9. 全部域的固定目标与 ordinary 回升

同一七 seed 乘每个完整环境的全部基，共 $7d_\varphi$ 原列。目标事前固定为：

1. $1$；
2. 若未达，$S_{\rm red}^{12}$。

$S_{\rm red}$ 是 (5)、$D,\sigma,K_3,\lambda,t,A_v,B_v$ 的全部实际分子乘积在该三角环境的代表。每个原分子逐项乘入，普通三角商全部回返，所以它的原单位来源由完整 DAG 支付，不以范数替代。$12$ 是固定指数，不根据结果加大。两目标均未达则完整保留该域。

若某目标 $T$ 返回，合并到九原与当前 $g$ 后有

$$
T=\sum_i V_iN_i+V_g g.
\tag{30}
$$

乘 (28) 得

$$
\boxed{R_w^3T
=\sum_i R_w^3V_iN_i+V_gL_wq_k.}
\tag{31}
$$

再以 $q_k=F_N/e^2$ 合入第九原。源实际重新核回完整多项式，而不是只在选取的 $k$ 分量上比余式。于是 (31) 回到**完整原 $q_k$**，被删的旧权零分量没有凭空消失。

在原单位局部化中，$R_w$ 由其完整 $q_k$-DAG 是单位。由 (28) 推出 $b$ 是单位，故 $q_k=bg=0$ 迫 $g=0$；这使每个 $S_{\rm red}$ 的普通三角 DAG 有效。若目标为 $S_{\rm red}^{12}$，它也由同一个原支撑逐项支付为单位。这个顺序避免把只在 reduced fiber 上成立的等式升级为全厚度结论。

随后把 $K_\varphi$ 的所有系数完整提升为次数 $<\deg\varphi$ 的 $e$ 多项式，实际差由 $\varphi$ 精除并回乘，得到

$$
R_w^3T=\sum_i\widetilde V_iN_i+\varphi V_\varphi.
\tag{32}
$$

最后再运输第九项至真正 $J_N$，乘所有实际原分母，返回普通九原加 $\varphi$ 的恒等式。只在这一步全部完成后记录该整域已排。

## 10. 新 e 因子的原重数与允许结论

新覆盖的原因式写为

$$
C(e)=c\prod_j\varphi_j(e)^{a_j}.
$$

每个完成的 (32) 加原支撑 DAG 证明

$$
(I_{\rm true},J_N,\varphi_j)=1
$$

在明确的原单位局部化中成立。因此 $\varphi_j$ 在同一原商中是单位，进而它的**原幂次** $a_j$ 也是单位。若全部新因子都完成，才与 (25)–(26) 合成整 $J_N=0$ 图为零。没有先去掉 $a_j$，没有只依据约化点集关闭非约化商。

若任一域未返回，或资源截止发生在普通终端之前，仅登记已有完整 checkpoint，未返域及其全部重数保留。本输入不续任何尾。

允许的最强结论只会是：

> 真 $\mathbb F_{1009}$ W/b0/f0 的附加 $J_N=0$ 命名图在所列原单位支持上排除。

本次不直接宣称特征零排除，不宣称整个 f0、W/b0 或普通 Hilbert 不变子空间问题完成。若结果仅有必要 $e$ 覆盖或部分域，它们按实际范围记录。

## 11. 与旧目标的边界和执行状态

本源不生成或读取旧 C124/C130、旧 36 类 minor、旧 47/120 阶投影、首 NV 的 C63 环境或任何冻结尾。全三均值首一二次只作为已刊原定义运输，不作为旧计算的再执行。

新增内容是整个 (3) 权三次约束与 (15) 的完整 N1–NV 原输入，在它们同一点上的全部七 seed / 三角十二环境、真实终端纯 $e$ 覆盖和完整新常数域。源自含，不导入任何旧数学脚本，不设置嵌套计时器或刷新时钟。

源码静态解析和文件哈希不执行数学。最终源/输入保存后由 root 统一首次发布及唯一运行，保持 120 秒 / 1 GiB / 外 135 秒的原预算。此说明写成时数学执行次数为零。

## 12. 本次固定文件与状态

- 源文件：`2026-11-29-unit211-W-b0-f-zero-entire-JN-curve-new-N1-NV-twelve-environment-original-fields-8542.py`。
- Git blob：`b431bf9ed34b21d158b898f283c78fd2654151ea`。
- 源字节数：37221。
- 源 SHA-256：`27e11ed38af72cc986828fa36485258acabb8704e11cf96b894609aeb4c8b54d`。
- 状态：仅静态 AST 解析与字节哈希；数学执行为 0 次。
- 依赖：零个旧数学源；Python / python-flint 为运行库。
- 唯一预算：120 秒、1 GiB、外层 135 秒，从源开头设置一次绝对时钟。

不得把静态解析或本文纸面恒等式写成已运行的矩阵、因子或排除回执。
