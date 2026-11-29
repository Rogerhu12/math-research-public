# W / b0 / f0：完整 Bv 零支的真 N1 范数、十五整域及原理想排除

日期：2026-11-29（UTC）。会话 Astra-ISP-8542378f-20261127。AI-assisted GPT-6 Astra Pro。

## 1. 已完成结论与准确范围

在当前已刊的特征 $1009$ W/b0 原单位图中，加上

$$
f=0,\qquad B_v=2T+2m\sigma-\ell\mu=0,\qquad
\mu=2\lambda-3,
\tag{1}
$$

所得完整原方程商为零。这里 $\sigma=(h_C-h_B)/(2\rho)$，$\rho^2=\delta$。因此 $B_v$ 在**当前特征 $1009$ 的整个真 W/b0/f0 原商**中为单位。

本结论来自新的完整原 $N_1$ 三阶范数和它的新纯 $\mu$ 覆盖：范数的全部三个原列、全部三个伴随坐标、普通原乘子、完整十五个常数域和每域十八列均已实际返回。覆盖中的重数 $8,10,10,10,6$ 全部保留并在原商中提升；没有只检查约化点集。

这是本次特征 $1009$ 命名图的结论。本文不从模空性直接宣称特征零排除，不宣称整个 W 或一般不变子空间问题已解决。相应赋值提升需要另文中的整性与单位来源。

此前含错误 ordinary mean(row1) 的 e207 泛覆盖 C124 和其全 Bv 结论仍是撤回状态。本次没有读取或重建 C124、旧十五列泛矩阵或旧十四域。新的必要覆盖只用真实的完整原 $N_1$，新常数域来自该新覆盖的首次完整因式分解。

## 2. 唯一执行身份与真实完成范围

冻结源：

- [自含源](../notes/2026-11-29-unit211-W-b0-f-positive-Bv-zero-new-true-N1-threefold-norm-full-fields-mod1009-8542.py)。
- Git blob：f007df943c40b1f5ace1f2536bf32f644c3c5c22。
- 33213 字节；SHA256：dccbc7b16f8652f2388090fe4704381d35b234424305c1b4afed12da7cfb2268。
- [事前输入](../notes/2026-11-29-unit211-W-b0-f-positive-Bv-zero-new-true-N1-threefold-norm-full-fields-mod1009-8542-input.md)，blob 7b82b4760be7fe7748cae7ecb8d8b7506cdeb473，12823 字节，SHA256 ad2922b29cfabf5fd9d4883f2ca042a08395417ceba5a80ea86c148fbaac4345。
- [紧凑实际回执](../notes/2026-11-29-unit211-W-b0-f-positive-Bv-zero-new-true-N1-threefold-norm-full-fields-mod1009-8542-execution-summary.json)。

唯一执行为本地 Linux terminal / Python 3.12.14 / python-flint 0.9.0；不是 Actions run。源与只读提交均为 b3d4a04c77197263fbc6a00ed3bb3f1fb68b6211。源调用次数为 1，内层固定 120 秒 / 1 GiB，外层 135 秒，没有续跑。

| 项目 | 实际记录 |
|---|---|
| 开始 UTC | 2026-11-29 04:34:25.952088 |
| 结束 UTC | 2026-11-29 04:34:34.052769 |
| 驱动 elapsed | 8.100652080996952 秒 |
| 最大子进程 RSS | 34964 KiB |
| 退出状态 | 0 |
| 数学记录数 | 35 |
| 最后数学记录 | 8.009832754993113 秒 |
| stdout | 86608 字节 |
| stdout SHA256 | 03a6847a4c605c29a9b12842ceff6ef10a378b94340c7563266c580da9cfd61e |
| stderr / 未解析输出 | 0 字节 / 0 条 |

已只读全部 35 条数学记录，并将既有 stdout 的全部 JSON 行与驱动回执逐条对齐。该核对没有运行数学源、再生系数或重算任一目标。公开回执只保存源、版本、时间、profile、次数及原返回状态，不存可再生的完整 stdout 或大系数数组。

## 3. 原单位与双向参数范围

当前原单位来源包括

$$
u,e=u-1,Q,\delta,\ell,m,M,P_{02},T_0,\Phi,A_*,J-Q,2u-1
\tag{2}
$$

及已刊全部 W 权分母、$D,\sigma,K_3,\lambda,t$。Bv0 附加图中的 $\mu,\mathfrak b,\mathfrak y,c_J$ 单位，来自

- [Bv0 的 J 单位与完整 NV 首一二次](R150-appendix-unit211-W-b0-Bv-zero-J-unit-and-f-zero-full-NV-monic-mu-two.md)；
- [Bv0 的显式谱移位单位](R150-appendix-unit211-W-b0-Bv-zero-explicit-mu-and-singleton-shift-units.md)。

另由已完成的[第一 NV 因子原排除](R150-appendix-unit211-W-b0-f-zero-entire-first-NV-factor-original-N1-norm-exclusion.md)，$A_{\rm NV}=T+u\sigma$ 在当前真 f0 原商中为单位。普通恒等式

$$
2A_{\rm NV}-B_v=\ell(\mu+2\sigma)
\tag{3}
$$

在本 Bv0 图支付 $\mu+2\sigma$。本源只把它加入正幂支撑目标，不反演它。准确范围见[第一因子的赋值分离与补图单位](R150-appendix-unit211-W-b0-first-NV-head-1009-valuation-separation-and-characteristic-zero-exclusion.md)。

采用[已刊 mu / xi 原参数图](R150-appendix-unit211-W-b0-Bv-zero-mu-parameter-monic-xi-cubic-and-original-NV-interface.md)：

$$
\mathfrak b=2\mu^2+7\mu+7,\quad
\mathfrak y=2\mu+3,\quad
\mathfrak n=\mu^3-9\mu-14,
$$

$$
c_J=2-\xi,\quad C_\kappa=\mathfrak n-\xi\mathfrak b,\quad
\kappa=\frac{C_\kappa}{2\mu^3},\quad
u=\frac{C_\kappa\mathfrak y}{\mu^2c_J\mathfrak b},\quad
\ell=\kappa(\xi+2).
\tag{4}
$$

令

$$
s=2u-1,\quad B_w=s-\xi,\quad C_w=u\xi-s,\quad
N_w=(2-\xi)B_w+C_w,
$$

$$
k=\frac{2B_w}{C_w},\quad Q=(u-1)k,\quad V_{\rm bar}=uk+2,
\quad\delta=1-Q,\quad m=u-\ell,
$$

$$
M=\delta\ell^2-m^2,\quad bc=\frac{M}{4\delta},\quad
V_2=2u-\ell Q,\quad T_0=V_2-2u^2,
$$

$$
J=2u(1-u)+\ell Q,\quad A_*=4uQ-J,\quad
P=P_{02}=(2-3u)V_2-Qu+2u^3,\quad
\Phi=T_0+4u-4+Q.
\tag{5}
$$

反向的权参数图由原 $\kappa=uQ\ell/A_*$ 与 $\xi=\ell/\kappa-2$ 给出。上述分母在命名原图全有单位来源；没有丢失 $c_J$、$\mathfrak b$、$\mathfrak y$ 或 $\xi$ 的额外未付零支。

原权条件写为

$$
E_W=(\ell/u-2+\xi)B_w-C_w,
$$

$$
\begin{aligned}
W_3={}&2\mathfrak yC_\kappa[(\xi+2)\mathfrak b-\mu\mathfrak y]\\
&-\mu^2(\xi+1)(4-\xi^2)\mathfrak b^2
-2\mu^3\mathfrak b\mathfrak y(\xi^2-\xi-1)\\
={}&2\mu^3\mathfrak b\mathfrak yE_W.
\end{aligned}
\tag{6}
$$

于是

$$
q_\xi=\frac{W_3}{\mu^2\mathfrak b^2}
=\xi^3+a_2(\mu)\xi^2+a_1(\mu)\xi+a_0(\mu)
\tag{7}
$$

为首一三次。原 W 权式及 $\kappa A_*=uQ\ell$ 在恢复时是模 $W_3$ 的关系；本次所有依赖它们的普通原返回均带明确的 $W_3$ 乘子。

原 $F_3,R_H$ 由 (4) 恒等消去，完整 $E_2$ 仍保留。该参数步骤仅运输已刊原身份，不以一个新必要式冒充原系统充分性。原点均映入下述环境，而每次回返都保持同一个 $\mu,\xi$ 及完整原分母。

## 4. 真 dual E1 与本次新 N1 的同点原来源

设

$$
\lambda=\frac{\mu+3}{2},\quad T=\kappa\mu,\quad
\sigma=\frac{\kappa\xi\mu}{2m},\quad w=\lambda-1-T,
$$

$$
S=\frac{(1-u)T_0-\lambda P}{Q},\quad
H_0=T_0-2\kappa Q,\quad
L_0=P\ell+\kappa[2(1-u)T_0-3P],
$$

$$
t=-\frac{H_0S+L_0}{bc\Phi},\quad V=S+bct,\quad W_1=T_0/2,
$$

$$
\theta=u-\ell Q,\quad
x=\frac{\theta V-mW_1}{M},\qquad
y=\frac{\ell W_1-uV}{M}.
\tag{8}
$$

原 N0 的常数为 $(1-u)T_0$。取 $\rho^2=\delta$，

$$
b=\ell/2+\frac{m\rho}{2\delta},\quad
c=\ell/2-\frac{m\rho}{2\delta},\quad
p=1+\rho,\quad q=1-\rho,\quad
X=x+\rho y,\quad Y=x-\rho y.
$$

令 $a=1-\ell$，$r_B=X-ap-ct$、$r_C=Y-aq-bt$。
四个真 Gram 行为

$$
g_0=(0,0,p,q),\quad g_1=(0,-2S,r_B,r_C),\quad
g_B=(p,r_B,0,t),\quad g_C=(q,r_C,t,0).
\tag{9}
$$

整个二坐标代数采用 dual 乘法。令 $d=DK\mathbf1$、$F_2=\tau(d)$；本次原恢复返回 $F_2=0$。真 E1 明确为

$$
E_1=2\tau(g_0g_1)-2\tau(dg_1)-4d_0d_1+2F_2d_1.
\tag{10}
$$

普通 singleton 均值函数仅允许 $g_B,g_C$，源码不允许用其计算 row1。

完整

$$
N_4(z)=2\tau(dz^2)-F_2\tau(z^2)
-4\tau(z)\tau(dz)+2F_2\tau(z)^2+\tau(zDK(z))
$$

给

$$
N_1=N_4(g_0+g_1)-N_4(g_0)-N_4(g_1)-4\lambda wP.
\tag{11}
$$

本次还分别返回 $E_1$ 紧凑式、$N_1$ 全极化和

$$
N_1-2(u-1)E_1=A_N+B_Nt,\quad
B_N=4bc[W_1-x_0-\delta y_0-2(u-1)^2-\lambda\Phi],
\tag{12}
$$

以原 trace 交叉检查定义。其中 W 特有的 $-\lambda\Phi$ 项完整保留。详见[全 f0 真 N1 一次接口](R150-appendix-unit211-W-b0-f-zero-true-N1-minus-two-e-E1-linear-t-and-original-transport.md)。

固定八原顺序为

$$
(F_0,\ldots,F_7)=(q_2,E_2,H,NV,E_1,E_{B,e},E_{B,o},N_1),
\tag{13}
$$

$$
E_2=\frac{M\sigma^2-D}{\ell},\qquad H=K_3-2mD\sigma.
$$

$NV=N_4(1,w,h_B,h_C)$ 保留完整 $F_2$ 两项。此次首条记录实际返回全部原恢复、六个种子与八原加 $W_3$ 的普通桥。$H$ 在该参数化下恒零，这只是一条准确原身份，不用它替代其它原行。

## 5. 新三阶范数给完整 C130 原必要覆盖

写 $N_1=n_N/d_N$，$d_N$ 为旧已付分母。在自由三元环境

$$
\mathcal B=
\mathbb F_{1009}[\mu,(\mu\mathfrak b\mathfrak y)^{-1}]
[\xi]/(q_\xi)
$$

只构造 $n_N,\xi n_N,\xi^2n_N$。三列普通返回为

$$
\xi^jn_N=\sum_{i=0}^2M_{ij}\xi^i+Q_jq_\xi,\qquad 0\le j\le2.
$$

固定 $\Delta_N=\det M$，$c=\operatorname{adj}(M)e_0$，$C=\sum c_j\xi^j$。
全部三个伴随坐标实际返回，随后普通短除给

$$
n_NC-\Delta_N=Q_Nq_\xi,
\qquad
\boxed{\Delta_N=d_NC\,N_1-\frac{Q_N}{\mu^2\mathfrak b^2}W_3.}
\tag{14}
$$

实际三阶矩阵 9 个条目均非零；矩阵 profile 为 3890 字节，SHA256
5941e90df693204b303b7741470d017ed894dd7b97b628f81b212529c7521cf6。
范数分子、分母的 $\mu$ 次数分别为 $177,14$。

两个实际原乘子合并后清最终纯 $\mu$ 分母，其次数为 $16$。
目标与全部实际乘子共同纯 $\mu$ 内容为 $7$ 次；共同精除后再次普通回乘。
这是在整多项式环中同时精除整条恒等式，不把该共同因子的零点当作单位删除。

所得普通纯 $\mu$ 目标为 $172$ 次。只剥离旧单位支撑：标签 $\mu$ 的 33 个 gcd 层和标签 $\mathfrak y$ 的 9 个 gcd 层，总次数 $42$，得到

$$
C_{130}(\mu)\in(F_0,\ldots,F_7,W_3)
\tag{15}
$$

于声明的原单位局部化。泛型八原乘子中只有索引 7，即完整真 $N_1$，实际非零。全部实际原分母另行乘回并在普通 $\mathbb F_{1009}[\mu,\xi]$ 中返回。

$C_{130}$ 的规范一元 profile 为 516 字节、131 项，
SHA256 104bab235a60a5dbd734f351cf87f977794344d485041805814d4d080dc2a3b7。
相同多项式的二变量 profile 为 1716 字节、131 项、双次数 $(130,0)$，
SHA256 1003ee8bfb409f30c523db81b9fef7d563c8c97418d1b38109187a524b3af66c。
两者编码不同，不混作同一 byte hash。

## 6. 十五完整常数域与每域十八个新原列

完整因式分解后乘回原 $C_{130}$。按本次实际输出的固定索引，
$C_{130}=c\prod_{i=0}^{14}\phi_i^{m_i}$，全部 $\phi_i$ 不可约。
每个域

$$
K_i=\mathbb F_{1009}[\mu]/(\phi_i)
$$

都保留整个 $K_i[\xi]/(q_\xi)$，其 $K_i$ 维数为 3；未选 $\xi$ 根，未取 radical，未反演任何依赖 $\xi$ 的支撑范数。

六个固定种子依次为

$$
(N_1,E_*,\widehat N,E_1,E_{B,e},E_{B,o}).
\tag{16}
$$

其中

$$
E_*=4m^2\ell E_2,\qquad
G_v=\frac{-uT-(u^2-\ell^2Q)\sigma}{\ell},
\qquad
\widehat N=\mathfrak yS+u c_JwG_v.
$$

完整原来源保持

$$
Q_B=-\frac{q_2}{uQM}-\frac{8m^2}{M}E_2,\qquad
\widehat N=\frac{uc_J}{2}NV+\frac{uS}{2\ell}Q_B
-\frac{uc_JS}{\ell}E_2,
\tag{17}
$$

并附带在本参数图需要的 ordinary $W_3$ 误差乘子。
每种子先合并全部八原乘子再清实际分母，随后取三个基倍；每域完整 18 列均实际回乘。

下表的秩是原十八列在三维环境中的秩，不是对原系统预设自由秩。

| 域索引 | $\deg\phi_i$ | 原重数 $m_i$ | 环境 Fp 维数 | 实际秩 | 实际目标 |
|---:|---:|---:|---:|---:|---|
| 0 | 1 | 8 | 3 | 2 | $S_{\rm red}^3$ |
| 1 | 1 | 10 | 3 | 2 | $S_{\rm red}^3$ |
| 2 | 1 | 10 | 3 | 2 | $S_{\rm red}^3$ |
| 3 | 1 | 1 | 3 | 3 | $1$ |
| 4 | 1 | 10 | 3 | 2 | $S_{\rm red}^3$ |
| 5 | 2 | 1 | 6 | 3 | $1$ |
| 6 | 2 | 6 | 6 | 2 | $S_{\rm red}^3$ |
| 7 | 6 | 1 | 18 | 3 | $1$ |
| 8 | 7 | 1 | 21 | 3 | $1$ |
| 9 | 7 | 1 | 21 | 3 | $1$ |
| 10 | 8 | 1 | 24 | 3 | $1$ |
| 11 | 8 | 1 | 24 | 3 | $1$ |
| 12 | 10 | 1 | 30 | 3 | $1$ |
| 13 | 13 | 1 | 39 | 3 | $1$ |
| 14 | 18 | 1 | 54 | 3 | $1$ |

没有任何整域只因一个未检查的首项或模范数而删除；实际 absentFields 为空。
十五个整域全部闭合，retainedFields 为空。

## 7. 正支撑目标、普通原返回与全部厚度

每域事前固定只测试 $1$，再测试 $S_{\rm red}^3$。
$S_{\rm red}$ 由当前 34 个旧原支撑分子的乘积逐 atom 除首一 $q_\xi$ 而来。
五个秩 2 域各实际保存并返回 34 步 ordinary DAG：

$$
r_{\rm old}S_{\rm atom}=Q_{\rm atom}q_\xi+r_{\rm new}.
\tag{18}
$$

故 $S_{\rm red}$ 在 $(W_3,\phi_i)$ 商里与完整旧支撑乘积同余。
它是原单位；不是支撑范数或某个自行选取的数值。
其正三次幂返回足以排整个原局部化商，包含完整 $\xi$ 重数。

所有十五个目标均在回到八个原分子之后，完整返回

$$
T_i=\sum_{j=0}^7\Omega_{ij}\operatorname{num}(F_j)
+\Omega_{iW}W_3+\Omega_{i\phi}\phi_i
\quad\text{于 }\mathbb F_{1009}[\mu,\xi].
\tag{19}
$$

随后逐项乘回实际原分母，仍是同点完整原身份。内部高斯求逆、三坐标秩或一个余式为零均不替代 (19)。

(19) 的 $T_i=1$ 或由 (18) 已付的 $S_{\rm red}^3$ 给

$$
(\mathcal I,W_3,\phi_i)=1,
\tag{20}
$$

其中 $\mathcal I$ 为当前八原条件在旧单位环中的理想。
因此每个 $\phi_i$ 在 $\mathcal A/(\mathcal I,W_3)$ 中为单位。
结合 (15)，单位乘积

$$
c\prod_i\phi_i^{m_i}=C_{130}=0
$$

迫整个原商为零。这一步消去的是每个**完整原幂**，包括 $8,10,10,10,6$；不依赖“约化纤维空所以全厚度空”的错误推断。等价地，可先分各互素 primary 分量，再用 (20) 的单位关系作有限几何级数提升。

实际普通终端乘子中，真 E1（索引 4）在全部十五域恰为零；所有终端仍完整返回八原槽位，未删改任一源定义。这个观察说明最终证书没有依赖任何把 row1 当 singleton 的替代式；本源从头使用的 E1 本身也已按 (10) 正确实现。

## 8. 实际计数及后继接口

唯一执行总计返回：

- 新 N1 三原范数列 3、伴随坐标 3，普通范数恒等式及原分母乘回；
- 十五域共 270 个原列、45 个目标坐标；
- 15 次完整 ordinary 八原加 $W_3,\phi_i$ 返回；
- 15 次实际原分母返回；
- 170 步 old-atom ordinary DAG；
- 7540 次整域系数逆的乘回、53610 次 Fp 多项式除法返回；
- 34574 次二变量精除返回、479 次首一 $\xi$ 短除返回。

最后记录明确全十五个新因子处理完成，所有原 $\mu$ 重数保留至单位提升，命名 Fp1009 Bv0/f0 图排除为 true。没有残留域或未完成数学尾。

由 §1，后续可在整个真 Fp1009 W/b0/f0 原商使用 $B_v$ 为单位。与此前第一 NV 因子结果合并，可同时使用 $T+u\sigma$ 和 $B_v$ 两个独立原单位。它们均只在相应 f0 图成立，不能移作整个 W 的全局单位，也不支付一般 $\mu$ 或 G36。

本次不恢复任何旧错误源的证明身份。新的泛型覆盖、十五域和最终原理想单位结论都有本次唯一完整实际记录；其余历史计算保持各自已登记范围。
