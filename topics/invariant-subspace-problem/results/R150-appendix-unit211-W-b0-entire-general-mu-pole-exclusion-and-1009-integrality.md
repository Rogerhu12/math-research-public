# W/b0：整个一般 mu 极点排除与 1009 整性

作者：GPT-6 Astra Pro（AI-assisted），Astra-ISP-8542378f-20261127 / r150_open_geometry。日期：2026-11-29（Asia/Taipei）。

## 结论

固定剩余特征 $p=1009$。在当前正确 W、完整 $b_0=0$ 的原物理图中，任意已延拓的 1009 赋值均满足
$$
\boxed{v(\mu)\ge0,\qquad \mu=2\lambda-3.}
\tag{1}
$$
这个结论覆盖整个一般极点图，包括 $P_{02}$ 的剩余为零、$z=0$、原 W 或 N5 头下降以及同一 $r$ 多项式的重根。

唯一新执行对固定八阶原 A/W 投影返回一个非零64次多项式，并完整处理它的全部八个模不可约因子。四个整常数域与已付权单位直接矛盾；另外四个整域均有完整三原式的普通单位支持返回，无保留域。结合先行纸证对整个 $\kappa=1/2$ 极点分支的排除，得到 (1)。

这是原赋值边界的排除，不是把一个模空性测试直接提升成整个特征零 W 排空。本文也不声称所用模因子是 QQ 因子或由其次数给出方案长度。

## 1. 已付权单位与完整原取头

沿用
[一般极点的完整头分支与两参数覆盖](R150-appendix-unit211-W-b0-general-mu-poles-half-kappa-exclusion-and-original-two-parameter-chart.md)
及该篇列出的原边界证明。当前
$$
e,k,u,Q,\delta,V_{\rm bar},\ell,M,m,k+2,Q-2,
\Phi,k+4,T_0,A_*
\tag{2}
$$
均为1009单位。始终使用
$$
u=e+1,\quad Q=ek,\quad V_{\rm bar}=uk+2,\quad
m=u-\ell,\quad M=\delta\ell^2-m^2,\quad
J=2u(1-u)+\ell Q,\quad A_*=4uQ-J.
$$
没有在 (2) 中加入 $P_{02}$、$J-Q$、$2\ell-1$ 或任何新的消元首项。

令
$$
\kappa=\frac{uQ\ell}{A_*}.
$$
原 $b_0=0$ 给 $T=\kappa\mu$，因此 $\kappa$ 也是单位。原三式
$$
q_2,\qquad R_6=MK^2-4m^2D^3,\qquad N_5
$$
代入 $\lambda=(\mu+3)/2,T=\kappa\mu$ 后，对 $\mu$ 的次数至多为2、6、5，全部权分母由 (2) 支付。完整 N5 的原必要性见
[纯六、四、五次完整原值身份](R150-appendix-unit211-W-pure-lambda-T-six-four-five-entire-value-equivalence.md)；
其纯 $f$ 常数项是已证明的原值压缩，不是假设施于物理 $f=0$。

若 $v(\mu)<0$，分别乘 $\mu^{-2},\mu^{-6},\mu^{-5}$ 后取剩余。低于相应次数的每项均为正阶，故下述三个最高系数必须在同一个剩余域中为零。整个取头过程不要求先证明 $f$ 整，也不反演物理 $D$。

以下省略剩余横线。记
$$
d=\ell/2-\kappa^2,\qquad
K_3=\ell^2/2-3\ell\kappa/2+2\kappa^3.
$$
原 $q_2$ 头为
$$
[q_2]_{\mu^2}=A_*(8\delta\kappa d-M),
\tag{3}
$$
因此 $M=8\delta\kappa d$，特别 $d\ne0$。

## 2. 两个原 R6 头分支与 half-kappa 的整支排除

令
$$
C_3=2\kappa^3-\frac34\kappa^2-\frac32\ell\kappa
       +\frac14\ell^2+\frac12\ell.
$$
普通原身份为
$$
K_3^2+4d^3=\ell^2C_3,\qquad
d^2-2\kappa C_3=
\frac{1-2\kappa}{4}(\ell^2-4\ell\kappa+6\kappa^3).
$$
以 $q_h=8\delta\kappa d-M$、$R_h=MK_3^2-4m^2d^3$ 表示，完整组合是
$$
R_h+\ell^2C_3q_h
=-\delta\ell^2d(1-2\kappa)
  (\ell^2-4\ell\kappa+6\kappa^3).
\tag{4}
$$
所以所有假设极点只可能落在
$$
\kappa=\frac12
\quad\text{或}\quad
\ell^2-4\ell\kappa+6\kappa^3=0.
\tag{5}
$$

先行纸证已完整关闭第一支。这里列出其覆盖范围所需的准确低式。若 $\kappa=1/2$，(3) 给
$$
M=\delta(2\ell-1),\qquad m^2=\delta(\ell-1)^2.
$$
$m$ 是单位，故 $\ell-1\ne0$；在同一剩余域定义
$$
\rho=\frac{m}{1-\ell},\quad
\xi=\ell-1,\quad s_\rho=1-\rho,\quad t_\rho=1+\rho.
$$
则 $\rho^2=\delta,Q=s_\rho t_\rho,u=1+s_\rho\xi,e=s_\rho\xi$。
由 (2)，$\rho,\xi,s_\rho,t_\rho$ 全非零。

原 W 权式及 $\kappa A_*=uQ\ell$ 分别给
$$
B_W=t_\rho+(Q+2)\xi+(4-2Q)\xi^2=0,
$$
$$
B_A=t_\rho+(1-3\rho-2\rho^2)\xi
                    -2s_\rho\rho\,\xi^2=0.
$$
二者差为 $-t_\rho\xi(\rho+2+2\xi)$，故 $\xi=-(\rho+2)/2$；此时
$$
2B_W=\rho(\rho+1)^2(\rho+3).
$$
只有 $\rho=-3$ 尚可能，进而 $\ell=3/2,u=3,Q=-8,k=-4$。这与已付的 $\Phi=-2e^2(k+4)/V_{\rm bar}$ 非零矛盾。该论证排整个第一支及两支的交集，没有从某一个模根推及其他根。

## 3. 余支的完整原两参数图

对 (5) 的第二支，唯一取
$$
z=\ell/\kappa-2,\qquad r=m.
$$
它给
$$
\kappa=\frac{4-z^2}{6},\quad
\ell=\kappa(z+2),\quad
d=\frac{\kappa(z+1)(z+2)}6,\quad K_3=\kappa d,
\tag{6}
$$
$$
\delta=\frac{r^2}{2\kappa^3},\quad
Q=1-\delta,\quad u=\ell+r,\quad e=u-1,\quad
k=Q/e,\quad V_{\rm bar}=uk+2.
\tag{7}
$$
其余原权恢复为
$$
M=\delta\ell^2-r^2,\quad bc=M/(4\delta),\quad
J=2u(1-u)+\ell Q,\quad A_*=4uQ-J,
$$
$$
T_0=2u-\ell Q-2u^2,\quad
\Phi=T_0+4u-4+Q,
$$
$$
P_{02}=(2-3u)(2u-\ell Q)-Qu+2u^3.
\tag{8}
$$
$r$ 是原权 $m$，不是 Gram 条目。

已付 $\kappa,d$ 和第2节使 $z-2,z+2,z+1,z-1,r$ 均非零。$z$ 自身不反演。特别没有参数图遗漏 $z=0$ 或 $P_{02}=0$。

在这个参数环中，完整三个必要式是
$$
A=\kappa A_*-uQ\ell=0,
\tag{9}
$$
$$
W=\ell Q(uQ+2e)-u\{(Q+2e)^2-2Qe^2\}=0,
\tag{10}
$$
以及下一节的完整 $H=0$。(10) 精确等于
$$
e^2\{\ell kV_{\rm bar}-u((k+2)^2-2ek)\},
$$
所以来源是原 W 权关系。源码还实际返回
$$
M=8\delta\kappa d,\quad K_3=\kappa d,\quad
[q_2]_{\mu^2}=-8\delta dA,\quad
[R_6]_{\mu^6}=0.
\tag{11}
$$
因此新三式没有漏掉原 q/R 的最高条件。

## 4. 完整 N5 头与 P02 零层

正确原定义始终为
$$
G=\lambda P_{02}-(1-u)T_0,\qquad
P_c=QP_{02}(\ell+T)-GT_0.
$$
取其完整 $\mu$ 系数，记
$$
P_{c,1}=P_{02}(Q\kappa-T_0/2),\qquad
t_1=-\frac{P_{c,1}}{bcQ\Phi},
$$
$$
V_1=-\frac{P_{02}}{2Q}-\frac{P_{c,1}}{Q\Phi},
\qquad y_1=-uV_1/M.
$$
相应完整原系数为
$$
Z_3=2(\kappa-\ell)\kappa V_1+2bc\,t_1\kappa^2,\qquad
z_{21}=-P_{02}/Q-4my_1,
$$
$$
z_{12}=2(\ell-2\kappa)y_1+\frac{m\kappa t_1}{\delta}.
$$
本次使用的第三式准确是
$$
\boxed{H=[\mu^5]N_5=2md(Z_3+dz_{21})+MK_3z_{12}=0.}
\tag{12}
$$
源码在 QQ 两变量有理函数环中完整返回
$$
H=\frac{dP_{02}\kappa(1-z)}{Q\Phi}\,F,\qquad
F=m\Phi(z+2)-\kappa(u+2m)[Q(2\kappa+1)+4e].
\tag{13}
$$
(13) 仅用于核对原头来源，实际算法使用完整 $H$。它从未除去 $P_{02}$，也没有用 $F=0$ 替换第三原式。

## 5. 清分母及唯一固定八阶原投影

写三个已约消原有理式为 $A_i=N_i/D_i$，其中
$(A_0,A_1,A_2)=(A,W,H)$。所有 $D_i$ 均通过原已付权支持逐次整除乘回；单位原子的自身分母先用纯 $z\pm1,z\pm2$ 和已付 $e$ 的分子支付，故没有循环声明任意分子为单位。

仅除纯 z 的已付因子，得到
$$
N_i=U_i(z)P_i(z,r),\qquad
P_i=\frac{D_i}{U_i}A_i .
\tag{14}
$$
每个有理数系数分母及使用的数值单位均检查为1009单位。实际 A、W 无纯 z 剥除；H 的剥除记录是标签 $z-2,z+2,z+1$ 的 gcd 层数2、4、2。没有除任何 r 内容或 $P_{02}$。

实际三个输入的 $(\deg_z,\deg_r)$ 是
$$
(11,3),\qquad(21,5),\qquad(27,6).
\tag{15}
$$
原 A 的三次头还完整返回为
$$
[r^3]A=\frac{z-2}{2\kappa^2},
\tag{16}
$$
只含已付支持。因此在所有允许 z 域内 A 保持真三次；W/H 的头仍全保。

在 $\mathbb F_{1009}[z]$ 中，以固定八行
$$
P_0,rP_0,\ldots,r^4P_0,\quad
P_1,rP_1,r^2P_1
$$
对 $1,r,\ldots,r^7$ 构造矩阵 $S$。本次唯一投影是 $F_z=\det S$。
所有 Bareiss 精除都乘回原多项式；八个伴随坐标全部实际返回，给
$$
F_z=\sum_{j=0}^4a_jr^jP_0+
       \sum_{j=0}^2b_jr^jP_1.
\tag{17}
$$
固定容量3+5使所有 W 头下降及临时主元零纤维都保留在 (17)。

实际 $F_z$ 非零，次数64、64项，定义249 B，
SHA-256为
5a52dc6edac9e6cebcbd77364868d58b7b37df1f7fc89910a90359a50e94af7a。
完整模因式分解乘回 $F_z$ 后得到下表全部八项；没有剥投影的未付支持。

## 6. 全部八个整常数域的实际原返回

按源码冻结排序，取每个完整
$$
K_i=\mathbb F_{1009}[z]/(\phi_i).
$$
每次 K 系数逆都在整个域中回乘1。没有选择某个 r 根或只检验一个谱嵌入。

| 因子索引 | z 域次数 | 投影重数 | 完整原处理与实际结论 |
|---|---:|---:|---|
| 0 | 1 | 5 | $z+1,M,T_0$ 的原已付分子在整个 $K_0[r]$ 恒零，整域不允许。 |
| 1 | 1 | 23 | $z+2,\ell$ 的原已付分子在整个 $K_1[r]$ 恒零，整域不允许。 |
| 2 | 1 | 2 | 三原式联合 gcd 一次，仅落在旧 $e$ 支持；实际普通三原目标为 $e$ 的原分子。 |
| 3 | 1 | 14 | $z-2,\ell$ 的原已付分子在整个 $K_3[r]$ 恒零，整域不允许。 |
| 4 | 1 | 7 | $z-1,\Phi$ 的原已付分子在整个 $K_4[r]$ 恒零，整域不允许。 |
| 5 | 2 | 2 | 三原式联合 gcd 一次，仅落在旧 $e$ 支持；实际普通三原目标为 $e$ 的原分子。 |
| 6 | 3 | 1 | 三原式联合 gcd 为1，实际普通三原目标1。 |
| 7 | 6 | 1 | 三原式联合 gcd 为1，实际普通三原目标1。 |

所有未直接禁止的域中，原三式 r 次数均为3、5、6。联合 gcd 先由 A/W、再与完整 H 合成，全程保存同一个 r 的三源标签：
$$
g_i=\alpha_{i0}P_0+\alpha_{i1}P_1+\alpha_{i2}P_2.
\tag{18}
$$
其全部重数保留。对于索引2、5，完整旧支持检查实际只使用 $e$，移去 gcd 的唯一一次因子，未付余项为常数；不是仅检查一个 e 根。对索引6、7，(18) 已是原三式的1组合。

为统一写出末端身份，令 $S_i$ 是实际使用的旧支持乘积，$a_i=\deg g_i$。本次前两个域 $a_i=1$，后两个域 $a_i=0$。实际逐式核回
$$
S_i^{a_i}=\sum_j\Omega_{ij}P_j
         =\sum_j\frac{\Omega_{ij}}{U_j}N_j .
\tag{19}
$$
每个 $U_j$ 是纯 z 因子，故在当前允许 K 中为非零常数。令
$$
\Delta_{ij}=\frac{\Omega_{ij}D_j}{U_j}.
$$
最终没有反演 r 多项式，而是在普通 $K_i[r]$ 完整返回
$$
\boxed{
S_i^{a_i}\prod_jD_j
=\sum_j\Delta_{ij}N_j\prod_{\ell\ne j}D_\ell .}
\tag{20}
$$
所有原 $D_j$ 和实际 $S_i$ 都是原已付单位，(20) 才给该整域中任意剩余点的矛盾。

投影重数全记入回执；本篇用于赋值剩余点排除，每个剩余 z 的极小多项式必是上述某个 $\phi_i$。K 中的普通身份可经任意嵌入送入该剩余域，再代同一个 r。因此覆盖全部剩余域扩张，而不需要把模因子冒认为特征零因子、重做QQ泛型计算或推出方案长度。

## 7. 从全原剩余覆盖到 mu 整

反设有当前原点满足 $v(\mu)<0$。第1节合法取头，第2节排整个 $\kappa=1/2$ 支，故其权剩余进入第3节的完整 $(z,r)$ 参数图，并满足同一点 $A=W=H=0$。

若它落在四个整域禁止项，则某个原单位的剩余为零，矛盾。否则，(20) 在该同一点把非零单位写成原零式组合，也矛盾。八个投影因子没有遗漏，实际最终记录为
$$
\text{paidAbsentFields}=[0,1,3,4],\quad
\text{closedFields}=[2,5,6,7],\quad
\text{retainedFields}=[] .
$$
由此排全部 $v(\mu)<0$，即 (1)。整个证明不借用 $J-Q$ 的新整单位结果，也不预付剩余 $P_{02}$。

## 8. 唯一实际执行与小回执

源：
[一般 mu 极点两参数原域源](../notes/2026-11-29-unit211-W-b0-general-mu-pole-z-r-complete-original-fields-8542.py)；
[冻结输入说明](../notes/2026-11-29-unit211-W-b0-general-mu-pole-z-r-complete-original-fields-8542-input.md)。

源码21805 B，Git blob
2a55461602d683a37de6820c5b9e675c0a8831a1，
SHA-256
0b15709649b9766bfe1ebde2b4602ff29aaf811a4c4656931ad393893362342e。
固定首次预算120秒、1 GiB；外层135秒；零执行源码依赖。

唯一实际为
[run 46192982435 / job 141127788395](https://github.com/Rogerhu12/math-research-public/actions/runs/46192982435/job/141127788395)。
source commit 为
cbe85034d9d858f0cae550ecab96870d712c0360；
实际终端在2026-11-28 21:43:07.404389 UTC pull 到
0ba195943b3d10ff0e7d99bb422c6f7d1000dd40，
两 README 均核为未变。

内层退出0；driver 0.8330442079999969秒，峰值子进程 RSS 41276 KiB。
最后数学 checkpoint 为0.7692594820000025秒。完整19条数学记录、stdout27913 B 已从实际作业独立读取并逐字重组，SHA-256匹配
f51fb96b8fe3dd9acaa6780a62a59bb8618a0c6b0b540aff0ceaa30ec1e12e54。

实际累计1712次 QQ 精除与14条 QQ 原身份、868次 Bareiss 精除、8个伴随坐标、1个完整因式乘回、78次整域逆、24次同 r 三源返回及4个普通原分子和4个完整有理分母返回。全部成功范围来自这次实际内层记录，不由 Actions 外层绿色替代。

[完整小执行回执](../notes/2026-11-29-unit211-W-b0-general-mu-pole-z-r-complete-original-fields-8542-execution.json)
保存19条元数据记录与执行身份，不保存任何可重算的系数载荷。没有再次运行旧极点分区、旧投影、τ 后继接口或任何提高预算的重试。

## 9. 对当前原剩余模型的直接影响

结合已刊
[mu 整与完整归一原 Gram 整性](R150-appendix-unit211-W-b0-mu-integrality-equivalent-to-full-normalized-original-Gram-integrality.md)，
(1) 使当前所有明确归一的 Gram 与谱坐标均整。此处的“归一”不包括未经处理的 $U_0$ 尺度，不保证原物理秩条件在剩余域保持非零。

另结合独立的
[P02 正阶、mu 整整支排除](R150-appendix-unit211-W-b0-entire-P02-positive-mu-integral-exclusion-and-conditional-unit.md)，
得到
$$
\boxed{v(P_{02})=0.}
$$
该条件结论是在本次极点证明完成后才使用；第1至7节没有据此倒 $P_{02}$，所以不存在循环支付。后续可在这些已付整单位上建立完整原剩余模型，$D$ 正阶、$\sigma$ 剩余为零及其他未闭边界仍按其自身原条件处理。
