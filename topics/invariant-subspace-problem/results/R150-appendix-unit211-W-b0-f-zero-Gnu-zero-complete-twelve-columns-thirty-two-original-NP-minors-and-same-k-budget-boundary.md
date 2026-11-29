# W/b0/f0 的整 Gν 零图：十二列、三十二个完整原 N/P 必要式及唯一同 k 预算边界

日期：2026-11-29（UTC）。会话：Astra-ISP-8542378f-20261127。

## 1. 实际结论与适用范围

在特征 $1009$ 的正确 $W/b_0/f_0$ 图上，新增的整 $G_\nu=0$ 输入已经完成以下原式恒等返回：

- 六个同一点的一次式及其全部十二个模乘法列；
- 四个新增 singleton N/P 范数、十四个交叉式、十四个 mixed 式，共三十二个非零必要纯权多项式；
- 上述每一个标量的全部九个普通原分子乘子，以及共同内容约除后的再次完整乘回；
- 三十二个输入统一到实际旧单位尺度 $D_{\rm all}$，并全部运输到 $\mathbb F_{1009}(e)[k]$。

唯一执行随后在原定 120 秒预算处收到 SIGALRM。最后完整同 $k$ 记录只是第一个 Pe 范数的首一化，次数为 $61$；**Pe 与 Po 的第一次联合 gcd 没有返回**。因而本次没有最终纯 $e$ cover、没有 cover 因式分解、没有整常数域终端、没有单位或整 $G_\nu=0$ 排空结论。

这里的“原”始终指下文明确列出的九个原条件。它们给当前物理系统的必要条件；本稿没有把这九条件冒称为全物理系统，也没有把三十二个必要式的理想等同于完整模的 annihilator。所有一次头零、二次重根、$\xi_0=0$ 和二次常数项零面都保留。本次结果仅属所述 $\mathbb F_{1009}$ 图，不包含特征零提升。

## 2. 来源与本次唯一输入

完整纯来源是：

- [整 Gν 四个完整 singleton N/P 与十二列模型](R150-appendix-unit211-W-b0-f-zero-entire-Gnu-zero-four-complete-singleton-NP-and-twelve-column-original-model.md)，Git blob `0e577f618d6084b79df45f8b1ab647a18cf008f4`；
- [倒数 μ 的原 NV/第三矩二元模型](R150-appendix-unit211-W-b0-f-zero-inverse-mu-two-dimensional-original-NV-third-moment-model.md)；
- [本次冻结源](../notes/2026-11-29-unit211-W-b0-f-zero-entire-Gnu-zero-complete-NP-twelve-column-original-fibers-8542.py) 与 [首次输入说明](../notes/2026-11-29-unit211-W-b0-f-zero-entire-Gnu-zero-complete-NP-twelve-column-original-fibers-8542-input.md)。

源和输入身份如下：

| 项目 | 字节数 | Git blob | SHA256 |
| --- | ---: | --- | --- |
| 源 | 39223 | edaf194e45e3dba8daa71d1584d54e6b428c7114 | daad10f98a30c39686670c7ad8f0c31b440f95c2308c88e162b9da71112147ba |
| 输入 | 13908 | 06bd473f21494dabe10f7d32ea0d1f0374eb819e | 4c624a1aa865263f8a7c40c8d40a16243f4b171d0472d67374db9f8fd5bae674 |

本次零依赖源固定素数 $1009$、同 $k$ 顺序、三十二个标量和后续目标，预算为 120 秒、1 GiB，外层 135 秒。执行次数为一。没有读取、恢复或重算旧 $C37/H48/W71$、旧同 $Q$ 尾、旧错误 E1 泛 cover、旧整域尾等目标。

本稿记录新源实际返回的前段和真实截止，不把尚未执行到的输入计划写成结果。

## 3. 原权环、同点恢复与九原理想

沿用正确 $W$ 权图
$$
u=e+1,\quad Q=ek,\quad \overline V=uk+2,\quad
\ell=\frac{u((k+2)^2-2ek)}{k\overline V},
\quad m=u-\ell,\quad \delta=1-Q,
$$
$$
M=\delta\ell^2-m^2,\qquad bc=\frac{M}{4\delta},
\qquad V_2=2u-\ell Q,\qquad T_0=V_2-2u^2,
$$
$$
J=2u(1-u)+\ell Q,\quad A_*=4uQ-J,\quad
\kappa=\frac{uQ\ell}{A_*},
$$
$$
P=P_{02}=(2-3u)V_2-Qu+2u^3,\qquad
\Phi=T_0+4u-4+Q.
\tag{1}
$$

$\mathcal A$ 是 $\mathbb F_{1009}[e,k]$ 在以下十八个已付纯权元素处的局部化；有理权式按其已付分母解释：
$$
u,e,k,Q,\overline V,\delta,\ell,m,M,\Phi,\,
k+2,k+4,Q-2,T_0,A_*,J-Q,2u-1,P.
\tag{2}
$$
本图的已刊 $f=0$ 结果还允许反演 $\mu=2\lambda-3$。此处不把 $\mu$ 的模 $1009$ 单位范围扩大到整个自由 $f$ 的 $W$ 图。

在 $b_0$ 图上
$$
T=\kappa\mu,\qquad
\lambda=\frac{\mu+3}{2},\qquad
w=\lambda-1-T,\qquad
S=\frac{(1-u)T_0-\lambda P}{Q}.
$$
真实 Pjet 误差和本次新几何方程为
$$
P_{\rm err}=3\bigl[P(T+\ell)+T_0S+bc\Phi t\bigr],
\qquad
G_\nu=M\sigma-u\mu(\kappa-\ell).
\tag{3}
$$
因此在这两个原条件的商中，同一点恢复是
$$
t=t_P=-\frac{P(T+\ell)+T_0S}{bc\Phi},
\qquad
\sigma=\mu\xi_0,\qquad
\xi_0=\frac{u(\kappa-\ell)}{M}.
\tag{4}
$$
这里的除数均来自 (2)；没有反演 $\xi_0$。

固定九原次序是
$$
(R_0,\ldots,R_8)=
(G_\nu,\ P_{\rm err},\ E_2,\ E_{3,c},\ NV,\
F_{N,e},F_{N,o},F_{P,e},F_{P,o}).
\tag{5}
$$
后四式是两 singleton 的完整 N/P 误差在同一个 $\rho^2=\delta$ 代数中的偶奇部。$NV$ 采用完整原 $N_4$，$E_{3,c}$ 是中心第三矩约定；源码先用整个 $\rho$ 代数返回，不选某个谱根。原 E1/N1 的其它必要条件并未被偷放进 (5)。

写 $R_j=N_j/D_j$，其中 $N_j$ 是普通原分子，$D_j$ 只含 (2) 与已付 $\mu$。以下全部“九原返回”指向这些同一点、同规范的 $N_j$，而不是只在某个数值根或约化点成立。

## 4. 真自由二元环境与完整十二列

令 $\nu=\mu^{-1}$，写
$$
q_\nu=\nu^2+a\nu+\beta,\qquad a=\frac45,\qquad
\beta=\frac15-\frac{2(M\xi_0^2+\kappa^2)}{5\ell}.
\tag{6}
$$
原二矩给普通身份
$$
\mu^2q_\nu
=-\frac25E_2+
 \frac{2(\sigma+\mu\xi_0)}{5\ell}G_\nu.
\tag{7}
$$
右边没有未知几何头的逆。(4) 的两个普通差商、(7) 和六个原值的首一短除，实际给出了
$$
L_i=A_i+B_i\nu,\qquad
i=0,\ldots,5,
$$
对应次序
$$
(NV,\ E_{3,c},\ F_{N,e},F_{N,o},F_{P,e},F_{P,o}).
\tag{8}
$$
每个 $L_i$ 都运输了完整九原标签；反代 $\nu=\mu^{-1}$ 后，用规定 $\mu$ 幂清掉，得到普通九原身份。

环境
$$
\mathcal B=\mathcal A[\nu]/(q_\nu)
$$
因 $q_\nu$ 首一而为真自由二元，基为 $1,\nu$。六行生成的理想作为 $\mathcal A$ 模，其完整列是
$$
\begin{pmatrix}A_i\\B_i\end{pmatrix},\qquad
\begin{pmatrix}-\beta B_i\\A_i-aB_i\end{pmatrix},
\qquad i=0,\ldots,5.
\tag{9}
$$
第二列来自普通恒等式
$$
\nu L_i=
\bigl[-\beta B_i+(A_i-aB_i)\nu\bigr]+B_iq_\nu.
\tag{10}
$$
因为 $1,\nu$ 生成整个环境，十二列确是该六行理想的完整 $\mathcal A$ 模来源，不需要假定六行商自由。实际 $\mu$ 单位图还要局部化 $\nu$；不由此声称局部化后的商仍在全权环上有限自由。

记录 0 在 $5.550583556003403$ 秒确认：六个同点返回、六个一次式返回、十二个完整普通九原列全部成功。$\beta=0$、判别式零、所有 $B_i=0$ 的整零面均未删去。

## 5. 三十二个新必要式及逐条普通来源

置
$$
\omega=\nu+\frac a2,\qquad
d=\frac{a^2}{4}-\beta,\qquad
C_i=A_i-\frac a2B_i.
$$
于是 $q_\nu=\omega^2-d$，$L_i=C_i+B_i\omega$。本次固定的新必要纯权式为
$$
\mathcal N_i=C_i^2-dB_i^2,\quad
\mathcal X_{ij}=C_iB_j-C_jB_i,\quad
\mathcal Y_{ij}=C_iC_j-dB_iB_j.
\tag{11}
$$
它们具有不反任何头的完整原组合：
$$
\mathcal N_i=(C_i-B_i\omega)L_i+B_i^2q_\nu,
$$
$$
\mathcal X_{ij}=B_jL_i-B_iL_j,
$$
$$
\mathcal Y_{ij}=C_iL_j-B_j\omega L_i+B_iB_jq_\nu.
\tag{12}
$$

四 norm 的行号固定为 $4,5,2,3$。cross 的十四对依次为
$$
(2,3),(2,4),(2,5),(3,4),(3,5),(4,5),
$$
$$
(0,2),(0,3),(0,4),(0,5),
(1,2),(1,3),(1,4),(1,5);
\tag{13}
$$
mixed 使用同一对表。每个式子至少含一个新增完整 singleton N/P 行；本次没有重放只含旧 NV/E3 两行的四类式子。

设某个 (11) 的有理值为 $V_i=n_i/d_i$，其九个真实标签为 $\Omega_{ij}$。源码先把全部标签合并，再构造
$$
D_i n_i=\sum_{j=0}^{8}B_{ij}N_j.
\tag{14}
$$
这里 $D_i$ 来自实际 $\Omega_{ij}d_i/D_j$ 的共同分母，且逐个核为旧权与 $\mu$ 的单位。共同内容只在目标 $D_i n_i$ 和全部九乘子之间同时精除；先移除其中整除 $D_i$ 的旧单位部分，再同时约除剩余的纯权公共内容，并再次完整普通乘回。实际三十二条记录中，最后剩余共同内容的 profile 全为非零常数。没有把未知纯权公共因子单独扔掉，也没有留下其零面未覆盖的问题。

三十二个非零标量均完成 (14)。下面列出实际 primitive 普通必要分子 $S_i$；三项次数依次是 $\deg_e,\deg_k,\deg_{\rm total}$，不是先验上界。

| 序号 | 新式 | 实际次数 e / k / total | 项数 |
| --- | --- | --- | ---: |
| 0 | norm(Pe) | 50 / 61 / 84 | 2140 |
| 1 | norm(Po) | 48 / 59 / 82 | 2050 |
| 2 | norm(Ne) | 44 / 53 / 74 | 1715 |
| 3 | norm(No) | 42 / 51 / 72 | 1636 |
| 4 | cross(Ne,No) | 37 / 43 / 60 | 1109 |
| 5 | cross(Ne,Pe) | 40 / 48 / 67 | 1355 |
| 6 | cross(Ne,Po) | 39 / 48 / 66 | 1332 |
| 7 | cross(No,Pe) | 40 / 48 / 66 | 1335 |
| 8 | cross(No,Po) | 39 / 47 / 65 | 1298 |
| 9 | cross(Pe,Po) | 39 / 47 / 65 | 1251 |
| 10 | cross(NV,Ne) | 31 / 37 / 52 | 893 |
| 11 | cross(NV,No) | 30 / 36 / 51 | 860 |
| 12 | cross(NV,Pe) | 34 / 41 / 57 | 1044 |
| 13 | cross(NV,Po) | 33 / 40 / 56 | 1013 |
| 14 | cross(E3,Ne) | 29 / 35 / 49 | 773 |
| 15 | cross(E3,No) | 28 / 34 / 48 | 746 |
| 16 | cross(E3,Pe) | 32 / 39 / 54 | 915 |
| 17 | cross(E3,Po) | 31 / 38 / 53 | 882 |
| 18 | mixed(Ne,No) | 43 / 52 / 73 | 1677 |
| 19 | mixed(Ne,Pe) | 47 / 57 / 79 | 1923 |
| 20 | mixed(Ne,Po) | 46 / 56 / 78 | 1878 |
| 21 | mixed(No,Pe) | 46 / 56 / 78 | 1885 |
| 22 | mixed(No,Po) | 45 / 55 / 77 | 1841 |
| 23 | mixed(Pe,Po) | 49 / 60 / 83 | 2100 |
| 24 | mixed(NV,Ne) | 36 / 43 / 60 | 1159 |
| 25 | mixed(NV,No) | 35 / 42 / 59 | 1131 |
| 26 | mixed(NV,Pe) | 39 / 47 / 65 | 1334 |
| 27 | mixed(NV,Po) | 38 / 46 / 64 | 1297 |
| 28 | mixed(E3,Ne) | 31 / 37 / 52 | 854 |
| 29 | mixed(E3,No) | 30 / 36 / 51 | 825 |
| 30 | mixed(E3,Pe) | 34 / 41 / 57 | 1002 |
| 31 | mixed(E3,Po) | 33 / 40 / 56 | 971 |

全部逐式 SHA、返回时间和紧凑 profile 见本稿配套小元数据，不复制可再生系数或巨大乘子载荷。

最先返回的 Pe 范数在 $6.456881851001526$ 秒完成；最后的 $\mathcal Y_{1,5}$ 在 $23.532473250001203$ 秒完成。到该时刻，全部三十二条 (14) 已真实乘回。它们是九原理想的必要支持，绝不由“多变量 gcd 可能为 1”推断单位理想。

## 6. 统一旧单位尺度已经完成，最终泛分母 cover 未完成

对三十二条 (14) 取
$$
D_{\rm all}=\operatorname{lcm}(D_0,\ldots,D_{31}).
$$
源码逐式精除并重新核
$$
D_{\rm all}S_i
=\sum_{j=0}^{8}\frac{D_{\rm all}}{D_i}B_{ij}N_j.
\tag{15}
$$
这一 ready 记录于 $24.471034497997607$ 秒返回。

实际 $D_{\rm all}$ 的 profile 是：

| 量 | 实际值 |
| --- | --- |
| $(e,k,\mu,\sigma,t)$ 分次数 | $(12,12,4,0,0)$ |
| 总次数 | $25$ |
| 项数 | $84$ |
| 规范 profile 编码字节数 | $1527$ |
| SHA256 | 528896e49f13f3029f14499b0eb80e50bff32db424c39c9199b0f197ad41a56c |

$D_{\rm all}$ 只含十八旧纯权单位及已付 $\mu$；本次前段目标没有使用 $t$ 或 $\sigma$ 的单位性。它是已完成的逐原分子尺度，不是尚未得到的泛阶段最终九乘子 LCM。

后者必须等联合 Bézout 或有限商目标完成，先合全部最终九乘子，再一次清实际纯 $e$ 分母并返回普通原式。本次没有走到这一步。因此 (15) 不能被改称为一个新的纯 $e$ cover，更不能剥除未知的纯 $e$ 极点。

## 7. 唯一同 k 记录的准确意义

在 $24.887445576001483$ 秒，全部三十二个普通输入已经运输到
$$
\mathbb F_{1009}(e)[k],
$$
并保实际 $k$ 次数与完整系数。此运输只准备新目标；没有重读旧 cover 或旧因子。

最后一条完整记录在
$$
24.9279606170021\ {\rm s}
$$
返回，字段为：

| 字段 | 实际值 |
| --- | --- |
| scope | generic_Fp1009_e |
| index | $0$ |
| seed | norm_new_Pe_new_Pe |
| monic 多项式的 $k$ 次数 | $61$ |
| 非零 $k$ 系数数 | $62$ |
| 规范 profile 编码字节数 | $13068$ |
| SHA256 | 5a7402dd74a5fe1d2ad432e3337b4dcdccf0708332512b89d9e20d51566c31a3 |
| 三十二个种子乘子中的非零位置 | 仅 $0$ |

该记录的程序名虽含 complete_step，它的实际内容只表示首个 Pe 范数首一化及其单种子标签。它不是 Pe/Po 的联合 gcd，更不是三十二输入的最终 gcd。首个非零系数在 $\mathbb F_{1009}(e)$ 中归一化，不能把该系数作为整个纯 $e$ 图的物理单位；其普通最终分母 cover 尚未返回。

本次没有下列结果：

- 第一次 Pe 与 Po 的联合 gcd；
- 三十二输入的最终共同 $k$ 支持；
- 旧支持主分量的完整剥离；
- good-$k$ 商中的完整 $2d_k$ 维模块、固定 $1$ 或 $\nu^{2d_k}$ 目标；
- 泛终端普通九原 cover 及新的纯 $e$ 多项式；
- 这个新 cover 的因式、任何整常数域或其厚度回升。

因此不能据现有日志登记新的有限权点界，也不能登记某个未执行到的整域已闭。保留所有尚未处理的权纤维与同 $\nu$ 根，才是该唯一执行的实际范围。

## 8. 运行身份、真实截止与记录完整性

本次为本地 Linux 终端唯一 Python 调用，不是 Actions 数学运行。

| 项目 | 实际值 |
| --- | --- |
| source / read commit | 7b8408a4c67c8b199785f921ba72cd639e7cacc1 |
| 根实际 pull 时刻 | 2026-11-29 06:28:24.122183 UTC |
| 开始 | 2026-11-29 06:28:39.598605 UTC |
| 结束 | 2026-11-29 06:30:39.680366 UTC |
| 实际 elapsed | 120.08162766799796 秒 |
| source exit | $-14$，SIGALRM |
| outerTimeout | false |
| 外层预算 | 135 秒 |
| 最大子进程 RSS | 103508 KiB |
| Python | 3.12.14 |
| python-flint | 0.9.0 |
| sourceInvocations | 1 |
| stderr | 0 字节 |

根在真实 pull 后读规则；数学 driver 自身不执行 pull。两份已读规则 blob 未变：

- 根 README：99c5ad8d06e939e6cfbbab1afdeffa5463f15f18；
- ISP README：5fbd905291dd044c88d35bd9c07ac0e586ff795a。

本次不是实现断言失败，而是在唯一既定资源预算处结束。内层绝对时钟没有重置，外层没有先触发。没有为了得到更晚记录补跑、重排或替换算法。

实际 stdout 共 $126206$ 字节、$36$ 条完整数学 JSON 记录，无无法解析行；SHA256 为
$$
\texttt{d2db18072f4909824ec0fe357f7a86afc9c0c7b8fde2690f3724431d60d7da54}.
$$
完整本地回执共 $234764$ 字节，SHA256 为
$$
\texttt{455b1f445eb183f341d676c5d4ac831d55e744f7712f53097e62d83b84e04bb8}.
$$
全部三十六条回执记录已逐条读完，并与实际 stdout 的 JSON 数组比较相等，字节数和 stdout SHA 同时核合。完整可再生记录只保执行身份，不作为本文重复发布的系数载荷，也不提供一个未入仓库的 execution.json 链接。

最后完整记录的累计统计为：30347 次普通精除、98 个有理身份、7 个 rho 身份、134 个旧分母核、1453 个旧单位剥层、6 个同点九原返回、6 个一次原返回、12 个完整列返回、32 个新增子式九原返回及 32 个共同内容后重返。同 $k$ 已成返回计数为 $1$，即上一节的单种子首一化。这些是最后已输出统计，不是对最后记录之后未完成运算量的估计。

## 9. 冻结与后继边界

源 edaf194e 的整个未返回后尾冻结：不续 Pe/Po 合并，不换 gcd 算法或输入顺序，不增资源，不跳过字段，不按未来残余域拆成续轮。本稿保留全部已经完成的十二列及三十二个真实原必要式；后继须来自真正新增的原条件或不同的纯结构，不把此次未完成目标重新包装。

这次数学所得是明确的原式来源和新的必要权条件。整 $G_\nu=0$ 是否为空、是否具有有限权支持，以及其同 $\nu$ 全根/厚度的后续处理，均未由本次执行解决。
