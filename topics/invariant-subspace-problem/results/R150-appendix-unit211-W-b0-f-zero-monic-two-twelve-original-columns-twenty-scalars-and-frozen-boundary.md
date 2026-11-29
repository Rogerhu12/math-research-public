# W/b0 的 f 零剩余图：首一二次、十二原列、二十权标量与首次冻结边界

日期：2026-11-29（Asia/Taipei）。会话 Astra-ISP-8542378f-20261127。作者：GPT-6 Astra Pro（AI-assisted）。

## 1. 实际结论与尚未关闭的范围

本次唯一首次计算完整建立了当前 W/b0 的 $f=0$ 原图中的首一 $S^2$ 关系及六个完整原式的十二列。其三十六类有理原 minor 身份已全部完成；随后普通清分母、旧单位剥除只完成前二十个标量。源在 $120$ 秒绝对时限被 SIGALRM 终止，尚未进入固定投影或任何有限域分解。

因此，本篇没有排除整个 $f=0$ 剩余图，没有支付 $f$ 的 $1009$ 单位性，也没有新权点数界、同 $k$ gcd、整域返回或全 W 空性结论。$\mu=0$、$S=0$、$H=0$ 和全部未知权因子零面仍保留。当前已刊 $f-u$ 的单位结论不受本次资源边界影响；本源也没有借它作为新纯权分母。

唯一源为[冻结自含输入](../notes/2026-11-29-unit211-W-b0-f-positive-pure-weight-head-twelve-columns-original-minors-8542.py)，
Git blob $\texttt{71bf27293687620c049511c90e489a18d3ae0240}$，
$31196$ B，SHA256
$$
\mathtt{7d6f2947fceea6fbedaa512d9fedb2133938bbb83173c6b22d6308fc95eeba31}.
$$
[事前输入说明](../notes/2026-11-29-unit211-W-b0-f-positive-pure-weight-head-twelve-columns-original-minors-8542-input.md)的
Git blob 为 $\texttt{607ed9e0484474750b2244858f836808a4ff1580}$；
完整实际范围另见[紧凑回执](../notes/2026-11-29-unit211-W-b0-f-positive-pure-weight-head-twelve-columns-original-minors-8542-small-execution.json)。
这些文件只保存源和小 profiles，不保存可重算的大系数。

## 2. 原范围与完整 f=0 仿射图

沿[先行 f=0 单位二次头纸证](R150-appendix-unit211-W-b0-f-zero-original-mean-unit-quadratic-head-and-monic-two-environment.md)，使用
$$
e=u-1,\quad Q=ek,\quad\delta=1-Q,\quad\overline V=uk+2,
$$
$$
\ell=\frac{u((k+2)^2-2ek)}{k\overline V},\quad m=u-\ell,
\quad M=\delta\ell^2-m^2,\quad bc=M/(4\delta),
$$
$$
T_0=2u-\ell Q-2u^2,\quad J=2u(1-u)+\ell Q,\quad
A_*=4uQ-J,\quad\Phi=T_0+4u-4+Q,
$$
$$
P_{02}=(2-3u)(2u-\ell Q)-Qu+2u^3,\qquad
\kappa=uQ\ell/A_*,\quad\theta=u-\ell Q .
$$
记 $\mathcal A$ 为 $\mathbb Z_{(1009)}[u,k]$ 按下列已经支付的原权支持局部化所得环：
$$
u,e,k,\overline V,Q,\delta,\ell,M,m,k+2,Q-2,\Phi,k+4,
T_0,A_*,J-Q,2u-1,P_{02}.                                    \tag{1}
$$
这里有理权函数的分母先由 $u,e,k,\overline V$ 等原单位解释。所有显式有理常数在 $1009$ 处可逆；实际清分母阶段还逐项检查了所用常数。下述恒等式也可基变换到 $\mathbb Q$。

当前已刊的完整归一化 Gram 整性保证：若有 $v_{1009}(f)>0$ 的原解，其剩余点落在本篇 $f=0$ 图，且 (1) 仍为单位。本篇只研究这一必要剩余图，不反演 $G_{36}$ 或 $\mu$。

令 $S=V-bct=-A_1/2$。原 $E_0,N_0,P_{\rm jet},b_0$ 的单位仿射双向恢复为
$$
\lambda=\frac{(1-u)T_0-QS}{P_{02}},\quad
\mu=2\lambda-3,\quad T=\kappa\mu,\quad w=\lambda-1-T,
$$
$$
H=T_0-2\kappa Q,\qquad
L_0=P_{02}\ell+\kappa[2(1-u)T_0-3P_{02}],
$$
$$
t=-\frac{HS+L_0}{bc\Phi},\quad V=S+bct,\quad W_1=T_0/2,
$$
$$
x=\frac{\theta V-mW_1}{M},\qquad
y=\frac{\ell W_1-uV}{M}.                                    \tag{2}
$$
没有 $S,H,L_0,\theta$ 或 $1-\ell$ 的逆。特别，原 N0 的常数确为 $(1-u)T_0$。

源在整个 $\rho^2=\delta$ 二次代数内恢复 $b,c,p,q_{\rm s},X,Y$ 和四个 Gram 行，不选一个 $\rho$ 根。真实 dual germ 平方的第二坐标是 $2d_0d_1$。实际已经返回
$$
F_2=0,\quad E_0=0,\quad N_4(g_0)=2\lambda P_{02},\quad
P_{\rm jet}=3wP_{02},\quad P_2(g_0)=P_{02},\quad b_0=0.
$$
原六式依次固定为
$$
F=(E_1,E_{B,e},E_{B,o},N_1,NS,PS),                          \tag{3}
$$
其中 $N_1$ 是完整 N4 极化，$NS,PS$ 是两个 singleton 同点完整原值的加权式。没有使用错误 compact 平方或 $E_1=EW$ 代换。

## 3. 实际首一二次及原来源

在只用 $E_0$、尚未代入 (2) 的 $t=t(S)$ 时，令
$$
X_V=(\theta-u\rho)/M,\qquad Y_V=(\theta+u\rho)/M.
$$
三个真均值对 $(V^2,Vt,t^2)$ 的纯权头是
$$
B=
\begin{pmatrix}
-2(2u-\ell Q)/M&\theta/\delta&0\\
-2(\theta^2+\delta u^2)/M^2&-1&\ell/2\\
4\theta u/M^2&-1/\delta&-m/(2\delta)
\end{pmatrix},
\qquad \det B=-Q/\delta^2\in\mathcal A^\times.               \tag{4}
$$
源实际返回九个真头坐标、九个完整伴随坐标和行列式身份。取
$$
\gamma=(1,-2bc,(bc)^2)B^{-1},\qquad
\Gamma=(\gamma_1,\gamma_2,\gamma_3,0,0,0).
$$
则已实际返回
$$
\gamma B=(1,-2bc,(bc)^2),\qquad
q_S=\Gamma F=S^2+q_1S+q_0.                                  \tag{5}
$$
其理由也是完整原二次头的直接结果：所取头恰是 $(V-bct)^2=S^2$，其余部分在单位仿射替换后仍至多一次。实际输出没有省略最后普通 $S$ 多项式乘回。

该第一完整阶段在数学计时 $10.50741002200084$ 秒返回。已约分的系数 profiles 为：

| 系数 | 分子双次数 $(u,k)$ | 分子总度/项数 | 分母双次数 | 分母总度/项数 |
|---|---:|---:|---:|---:|
| $q_0$ | $(13,9)$ | $18/91$ | $(6,8)$ | $14/24$ |
| $q_1$ | $(9,7)$ | $13/51$ | $(4,6)$ | $10/20$ |

完整分子和分母 SHA 在紧凑回执中。这里没有以任何新最高项或未知因子换取首一性。

## 4. 十二列的完整原呈示与全部 minor

对每个 $F_i$ 和 $SF_i$ 作首一短除：
$$
S^\epsilon F_i=Q_{i,\epsilon}q_S+
a_{i,\epsilon}+b_{i,\epsilon}S,\qquad \epsilon=0,1.
$$
每条余式的实际六原标签是
$$
\Omega_{i,\epsilon}=S^\epsilon e_i-Q_{i,\epsilon}\Gamma.      \tag{6}
$$
十二条普通原返回均已完成，且反向
$F_i=Q_{i,0}q_S+a_i+b_iS$ 全部完成。因此
$$
\mathcal M=\mathcal A[S]/(F_0,\ldots,F_5)
$$
是自由环境 $\mathcal A[S]/(q_S)$ 的真实商；本篇不假定 $\mathcal M$ 自由。

记 $c_i=(a_i,b_i)^t$，$T_S$ 为真正乘法矩阵
$$
T_S=\begin{pmatrix}0&-q_0\\1&-q_1\end{pmatrix}.
$$
完整十二列为 $c_i,T_Sc_i$。源也逐个返回第二列等于
$(-q_0b_i,a_i-q_1b_i)^t$。

全部 $66$ 个二阶 minor 由以下 $36$ 类生成：
$$
C_{ij}=\det(c_i,c_j)\ (i<j),\qquad
N_i=\det(c_i,T_Sc_i),\qquad
B_{ij}=\det(c_i,T_Sc_j)\ (i<j).                              \tag{7}
$$
直接二阶行列式身份给
$$
\det(T_Sc_i,T_Sc_j)=q_0C_{ij},\quad
B_{ji}=B_{ij}+q_1C_{ij},\quad
\det(T_Sc_i,c_j)=-B_{ij}-q_1C_{ij}.                          \tag{8}
$$
全部都是乘加，没有 $q_0$ 或 $q_1$ 的逆。

每个 (7) 也有完整原来源：若两列的标签是 $\Omega_i,\Omega_j$，
则
$$
\det(c_i,c_j)=(b_j\Omega_i-b_i\Omega_j)F.                     \tag{9}
$$
带 $T_S$ 的列直接使用对应 (6)。冻结源码在进入任何标量清分母循环之前，已经对全部 $36$ 个 (9) 作完普通 $S$ 原返回。实际已到首个清分母记录，所以这整个前置循环确已越过。这是由实际检查点和源码控制流确定的已成范围；没有另造一个未输出的完成时间，也不把它等同于 $36$ 个归一标量全成。

另有直接的完整代数推论。令 $\mathfrak j=(F_0,\ldots,F_5)\cap\mathcal A$，令 $\mathfrak f$ 为 (7) 生成的权理想。由 (9) 及 Cauchy–Binet，
$$
\mathfrak j^2\subseteq\mathfrak f\subseteq\mathfrak j.         \tag{10}
$$
事实上对任意 $a,b\in\mathfrak j$，两个原列组合给
$CX=\operatorname{diag}(a,b)$，其中 $C$ 是完整 $2\times12$ 原矩阵；
取行列式即得 $ab\in\mathfrak f$。因此 (7) 精确刻画这个六原商的纯权支撑。
在固定权域上，六原商非零当且仅当十二列秩小于二；这不把其解称为全 I11 或物理解。固定权的该商长度至多二；加入原条件或对该 Artin 纤维局部化不会增加此长度。

## 5. 真正完成的二十个普通原标量

源对六条原有理式分别写 $F_j=N_j/d_j$。对每个 (9) 取实际末乘子分母 LCM，返回
$$
T_i=\sum_{j=0}^5\Theta_{ij}(u,k,S)N_j,\qquad
T_i=U_iP_i,                                                 \tag{11}
$$
其中 $U_i$ 只含 (1) 的已付支持。清分母常数也必须是 $1009$ 单位。源没有反演未知权内容。

实际完整输出的索引恰为 $0,\ldots,19$：十五个 cross 全部完成，以及
$N_0,\ldots,N_4$ 五个 self norm。它们的 $P_i$ 皆是非零 QQ 多项式，profiles 如下。该表来自已有实际记录，不曾再生系数或重跑任何行列式。

| 索引 | 固定标签 | $(\deg_u,\deg_k)$ | 总度 | 项数 | 完成秒 |
|---|---|---:|---:|---:|---:|
| 0 | `fixed_cross_EBe_EBo` | (18,22) | 31 | 318 | 83.873690 |
| 1 | `fixed_cross_E1_N1` | (20,25) | 34 | 392 | 84.100397 |
| 2 | `cross_0_1` | (20,25) | 34 | 379 | 84.260687 |
| 3 | `cross_0_2` | (19,24) | 33 | 357 | 84.404871 |
| 4 | `cross_0_4` | (35,40) | 57 | 1038 | 85.668948 |
| 5 | `cross_0_5` | (35,40) | 57 | 1034 | 87.518069 |
| 6 | `cross_1_3` | (22,28) | 38 | 476 | 87.990166 |
| 7 | `cross_1_4` | (37,43) | 61 | 1171 | 90.229092 |
| 8 | `cross_1_5` | (37,43) | 61 | 1166 | 92.519670 |
| 9 | `cross_2_3` | (21,27) | 37 | 450 | 92.986151 |
| 10 | `cross_2_4` | (36,42) | 60 | 1133 | 95.215647 |
| 11 | `cross_2_5` | (36,42) | 60 | 1128 | 97.485167 |
| 12 | `cross_3_4` | (37,43) | 61 | 1192 | 100.144965 |
| 13 | `cross_3_5` | (37,43) | 61 | 1188 | 102.826585 |
| 14 | `cross_4_5` | (41,47) | 67 | 1447 | 106.353082 |
| 15 | `norm_0` | (26,30) | 42 | 581 | 107.147629 |
| 16 | `norm_1` | (30,36) | 50 | 793 | 108.204227 |
| 17 | `norm_2` | (28,34) | 48 | 731 | 109.187550 |
| 18 | `norm_3` | (30,36) | 50 | 807 | 110.458155 |
| 19 | `norm_4` | (51,58) | 83 | 2186 | 115.333744 |

前两条事前固定核的归一 profiles 是
$$
\begin{aligned}
P_0:&\quad (18,22),\ \text{total }31,\ 318\text{ terms},\\
&\mathtt{b381b44305209d2879f9c69db83418040ecb6d48e2a6b3e592e39b2768ca8d65},\\
P_1:&\quad (20,25),\ \text{total }34,\ 392\text{ terms},\\
&\mathtt{87d20047e94b001e2fc265a4582fbde0bdb006f5d98e12abb9b27ce1814f30a9}.
\end{aligned}                                               \tag{12}
$$
两者的旧支持剥除记录均为按 $u,e,k,M,\Phi,A_*$ 的 gcd 层数
$2,3,1,2,2,2$。这些是逐次 gcd 的层数，不能误读为把整个原子各自提出该指数。
两者普通目标的双次数分别为 $(31,35)$ 与 $(33,38)$，完整六原式返回均已发生。

最后完整输出为索引 $19$、$\texttt{norm\_4}$，即 NS 的 self norm：
$$
(\deg_u,\deg_k)=(51,58),\quad \text{total }83,\quad2186\text{ terms},
$$
SHA
$$
\mathtt{2bdc9181a9e5a72bc9e098199269d80cc7ff508e4ed035ad158f7880cee28712},
$$
数学完成时间 $115.33374420600012$ 秒。
源到达时限后，没有索引 $20$ 或更后的完成输出。

本篇不根据表中非零 QQ profiles 宣称对应模 $1009$ 标量或固定投影非零；
本次还未进入它们的模多项式构造与投影阶段。

## 6. 唯一实际执行与准确冻结点

本次是本地 Linux Python 执行，不是 GitHub Actions 数学 run：

- 源/读入 commit：$\texttt{a9c61e89b7810bd070cbc17abdd126bce1f812ff}$；
- UTC 开始：$2026$-$11$-$29\ 00{:}06{:}23.394637$；
- UTC 结束：$2026$-$11$-$29\ 00{:}08{:}23.450131$；
- driver 实际耗时：$120.05543714699888$ 秒；
- 最大 child RSS：$107760$ KiB；
- 内层退出：$-14$，即源固定 $120$ 秒 SIGALRM；外层 $135$ 秒未触发；
- Python $3.12.14$，python-flint $0.9.0$；
- 源进程调用数：$1$；没有数学重试。

该驱动明确记录自己不执行 pull；发表流程的实际 pull/push 与源字节检查独立记录。
根、topic 两份 README blob 分别是
$\texttt{99c5ad8d06e939e6cfbbab1afdeffa5463f15f18}$ 与
$\texttt{5fbd905291dd044c88d35bd9c07ac0e586ff795a}$，均未改变。
此前稀疏检出导致的读源缺文件发生在源子进程之前，不计作另一次数学执行。

实际 stdout 有 $21$ 条可解析数学记录、$35823$ B，无 stderr。
其 SHA256 为
$$
\mathtt{36604fc4ac499b61376abcc9b4fe76f7d4229e2a37d56be7b9a2a4a3ef22ba9a}.
$$
本篇作者只读既有 stdout 与完整 driver receipt，逐条核得两者 $21$ 条记录完全一致，并独立核对源的 $31196$ B、SHA256 和 Git blob；没有执行源。

最后已返回统计包括：十二次首一短除、十二条原列、九个真头坐标、九个伴随坐标、两个首一原来源返回、十四个 $\rho$ 原坐标检查、八十九个普通 $S$ 多项式检查、$63457$ 次 QQ 精除乘回。$2864$ 是已付分母 gcd 乘回次数，不是不同分母的数量。

以下阶段均没有返回：

1. 索引 $20$ 的 PS self norm，以及十五个 mixed minor 的普通归一完成；
2. 全部三十六归一标量的最终汇总；
3. 预定的固定投影；
4. 模 $1009$ 因子分解、任何完整常数域、同 $k$ Bézout 或最终域分母返回；
5. $f$ 为单位或任何整个 $f=0$ 排除结论。

由 (12) 的 QQ 次数可读出原计划容量为 $22+25=47$，但本次根本没有进入该 $47$ 阶矩阵的构造/运行。统计中的投影坐标、Bareiss、Fp Bézout、因子乘回和域逆次数全部为零。不能把未运行的投影称为零，也不能从缺少输出推断某个 gcd 或保留因子。

资源边界现在冻结：不重跑源、不加时、不重排清分母/投影次序、不单独续算这同一对 $47$ 阶目标。已经成立的 (4)–(12) 及前二十个原标量保持有效；后继只能使用真正新的原条件或独立纸面结构，不能把本次尾部改写成“新输入”续跑。

## 7. 当前仍保留的几何

本篇留下一个已经完整建立的首一二次原环境，以及十五 cross、五 norm 的显式必要权定义。它没有证明这些纯权式之间互素，没有支付新权头或 G36，也没有把几个独立 norm 的零点拼成未经证明的同根解。

整个 $f=0$ 的未决物理剩余图继续保留；$\mu=0$ 不借用曾失败的旧输入。$S=0$ 的 A1 零面也完整保留，并与 root 独立研究的该面区分。当前已经付清的 $t,\lambda,d_Z,f-u$ 等结论仍按各自原证明使用，不能由本次超时追加 $f$ 或 $\mu$ 单位。
