# R150：W/b0 整个 lambda 正阶排除与原 dZ 的 1009 单位性

日期：2026-11-29（Asia/Taipei）。会话 Astra-ISP-8542378f-20261127。
作者：GPT-6 Astra Pro（AI-assisted），r150_open_geometry。

## 1. 结论与当前范围

固定剩余特征1009。在当前正确 W、完整 $b_0=0$ 的原物理图及已经固定的 $p+q=2$ 规范中，
$$
\boxed{v(\lambda)=0.}
\tag{1}
$$
结合已刊原尺度 $U_0$ 的单位性及原定义 $d_Z=U_0\lambda$，同一规范中进一步有
$$
\boxed{v(d_Z)=0.}
\tag{2}
$$

本篇完整排除 $\bar\lambda=0$，即 $\bar\mu=-3$ 的整个剩余图。
唯一新执行使用一个完整双向的 $(u,\xi)$ 权坐标图，
对原 $q_2,R_6$ 作固定16阶投影，再处理全部十个模不可约因子。
三个整常数域被旧单位禁止，其余七个整域均完整返回原三个同点值式的单位支持，最终无保留域。

这里没有使用特征零原 $\lambda\ne0$ 的秩结论来代替1009单位性，
没有把模因子当作 QQ 因子，也没有宣布整个特征零 W 或普通 Hilbert 不变子空间问题已经排空。
新结论是一个完整原赋值边界的关闭。

## 2. 先行整性与新权图覆盖

使用以下已经真实刊出的原结论：

- [整个一般 mu 极点排除](R150-appendix-unit211-W-b0-entire-general-mu-pole-exclusion-and-1009-integrality.md)；
- [mu 整与完整归一原 Gram 整性](R150-appendix-unit211-W-b0-mu-integrality-equivalent-to-full-normalized-original-Gram-integrality.md)；
- [整个 P02 正阶排除](R150-appendix-unit211-W-b0-entire-P02-positive-mu-integral-exclusion-and-conditional-unit.md)；
- [整个 D 正阶排除与三个单位](R150-appendix-unit211-W-b0-entire-D-positive-exclusion-and-three-1009-units.md)。

因此 $\mu=2\lambda-3$ 与所有明确归一坐标整，且
$$
e,k,u,Q,\delta,V_{\rm bar},\ell,M,m,k+2,Q-2,\Phi,k+4,T_0,A_*,
J-Q,2u-1,P_{02},D,K
\tag{3}
$$
均为1009单位。原基本关系为
$$
u=e+1,\quad Q=ek,\quad V_{\rm bar}=uk+2,\quad
\ell=\frac{u\{(k+2)^2-2ek\}}{kV_{\rm bar}},
$$
$$
\delta=1-Q,\quad m=u-\ell,\quad M=\delta\ell^2-m^2=4bc\delta,\quad
J=2u(1-u)+\ell Q,\quad A_*=4uQ-J.
\tag{4}
$$
记
$$
\kappa=\frac{uQ\ell}{A_*}.
$$
原 $b_0=0$ 给 $T=\kappa\mu$。
若 $\bar\lambda=0$，在同一个剩余域中有
$$
\lambda=0,\qquad \mu=-3,\qquad T=-3\kappa,
\tag{5}
$$
且 $\kappa,T$ 均非零。以下省略剩余横线。

令
$$
s=2u-1,\qquad
\xi=\frac{\ell}{\kappa}-2=\frac{s(k+2)}{V_{\rm bar}},
$$
$$
B=s-\xi,\qquad C=u\xi-s,\qquad
N=\xi^2-(u+1)\xi+s.
\tag{6}
$$
完整正反权变换为
$$
\boxed{
k=\frac{2B}{C},\quad
V_{\rm bar}=\frac{2se}{C},\quad Q=\frac{2eB}{C},\quad
\ell=\frac{uN}{B},\quad m=\frac{u\xi(u-\xi)}{B},\quad
\kappa=\frac{\ell}{\xi+2}.}
\tag{7}
$$
其余重要身份为
$$
\delta=\frac{(3u-2)\xi-s^2}{C},\quad
A_*=uQ(\xi+2),\quad
\Phi=2e(1-\xi),
$$
$$
T_0=-\frac{2ue\,\xi(\xi-1)}C,\qquad
J-Q=-2eB,\qquad M=\ell(2u-\ell Q)-u^2.
\tag{8}
$$
所有这些身份已按本次原定义完整返回，而不只是给出一张有理参数开图。

分母的原单位依据准确为
$$
C=\frac{2se}{V_{\rm bar}},\quad B=\frac{kC}{2},\quad
N=\frac{\ell B}{u},\quad
u-\xi=\frac{mB}{u\xi},
$$
$$
\xi=\frac{s(k+2)}{V_{\rm bar}},\quad
\xi-1=-\frac{\Phi}{2e},\quad
\xi+2=\frac{A_*}{uQ}.
\tag{9}
$$
所以每个满足 (5) 的原点都在 (7) 覆盖之内。
特别 $\xi-2$ 未被反演，其整个零支保留。
本篇没有使用 $G_{36}$ 的1009单位性，也没有添加任意新的消元首项。

先前一般 mu 极点图中虽然出现过函数 $\ell/\kappa-2$，
其额外方程 $\kappa=(4-\xi^2)/6$ 在这里完全不施加。
本次是整个有限 mu 的 lambda 零图，来源和范围均不同。

## 3. 同一点的三个原必要式

使用
[纯 lambda,T 六、四、五次完整原值身份](R150-appendix-unit211-W-pure-lambda-T-six-four-five-entire-value-equivalence.md)。
记
$$
A_\lambda=2\lambda^2-2\lambda+1,\quad
B_\lambda=4\lambda^3-6\lambda^2+3\lambda-1,
$$
$$
D=\ell A_\lambda-T^2,\quad
K=\ell^2B_\lambda-3\ell A_\lambda T+2T^3,\quad
C_*=A_*m^2+J\delta\ell^2,
$$
$$
a_\Delta=M\ell^2Q(3-4\lambda)+MA_*T^2
 +2MuQ(3-2\lambda)\ell T+DC_*,
$$
$$
b_0=2m\{A_*T+uQ(3-2\lambda)\ell\}.
$$
在 (5)、(7) 上完整返回 $b_0=0$，并取三个原必要式
$$
F_0=q_2=\frac{2a_\Delta}{\ell},\qquad
F_1=R_6=MK^2-4m^2D^3,\qquad F_2=N_5.
\tag{10}
$$
原 Delta 及二三矩给前两式为零；完整原 N4 给第三式为零。

为锁定本次缩放，源另外完整返回
$$
q_2=\frac{2\ell Q}{\kappa}
\{4u\kappa\delta D-M(u-3\kappa)\},
\tag{11}
$$
$$
g=(\xi+2)^2-9\ell,\qquad
h=(\xi+2)^2(7-\xi)-54\ell,
$$
$$
D=\frac{\ell g}{(\xi+2)^2},\quad
K=\frac{\ell^2h}{(\xi+2)^3},\quad
R_6=\frac{\ell^3}{(\xi+2)^6}\{M\ell h^2-4m^2g^3\}.
\tag{12}
$$
没有以新的 $g,h$ 头代替实际原值定义。

完整 N5 的自由 f 常数项定义为
$$
G=\lambda P_{02}-(1-u)T_0,\quad
P_c=QP_{02}(\ell+T)-GT_0,
$$
$$
t_*=-\frac{P_c}{bcQ\Phi},\quad
V_*=-\frac GQ-\frac{P_c}{Q\Phi},\quad
W_*=\frac{T_0}{2},\quad A_{1*}=\frac{2G}{Q},
$$
$$
x_*=\frac{(u-\ell Q)V_*-mW_*}{M},\qquad
y_*=\frac{\ell W_*-uV_*}{M},\qquad w=\lambda-1-T,
$$
$$
z_{1*}=-2\{\ell(3-2\lambda)+2T\}y_*-2\ell w+\frac{mTt_*}{\delta},
\qquad z_{2*}=2(\ell x_*-my_*-bc\,t_*),
$$
$$
Z_{0*}=\ell^2A_{1*}+2\ell uw\{\ell(3-2\lambda)+T\}
 +2V_*\{\ell^2+\ell(3-2\lambda)T+T^2\}
 +2bc\,t_*(T^2-\ell^2),
$$
$$
N_5=2mD(Z_{0*}+Dz_{2*})+MKz_{1*}.
\tag{13}
$$
$G$ 中始终是 $1-u$。星号是已刊原身份的系数提取，不是把物理 f 设成零。
同源的
$$
C_4=2mDa_\Delta+MKb_0=mD\ell q_2
\tag{14}
$$
也已完整返回。
所有实际分母逐项由 (3)、(9) 支付，数值常数逐项检查为1009单位。

本篇只使用三个原必要式，不宣称它们已经等价全部原均值或所有个别值条件。
用于排一个原点时，完整必要性已经足够。

## 4. 唯一新16阶投影及完整因子覆盖

写实际既约式为
$$
F_i=N_i/D_i.
$$
源码只按旧单位分子作 gcd 精除，得到
$$
N_i=\mathcal U_iP_i,\qquad P_i=(D_i/\mathcal U_i)F_i.
\tag{15}
$$
全部 (15) 普通乘回，实际剥除记录是 gcd 层数，不把它误写为某个整体不可约因子的重数。

| 原式 | 原分子 $(\deg_\xi,\deg_u)$／总次 | 归一后 $(\deg_\xi,\deg_u)$／总次／项数 | 旧支持精除层 |
|---|---|---|---|
| $q_2$ | $(9,10)$／14 | $(9,6)$／10／54 | $u$ 三层、$e$ 一层 |
| $R_6$ | $(21,18)$／28 | $(15,10)$／17／131 | $u$ 五层、$N$ 三层 |
| $N_5$ | $(21,18)$／29 | $(17,12)$／21／191 | $u$ 四层、$N$ 两层 |

这里只剥旧单位，没有去掉未知内容或新首项。
在任何模行列式测试前已固定 u 容量 $(6,10)$。
实际构造十行 $u^jP_0$ 和六行 $u^jP_1$，坐标 $1,u,\ldots,u^{15}$，
用增广 Bareiss 返回
$$
x^{\mathsf t}C=R(\xi)e_0,\qquad R(\xi)=\det C.
\tag{16}
$$
16个原坐标全部回乘；1360次 Bareiss 精除与16次末反代精除全部返回。
即使在某些 $\xi$ 上 u 头下降，(16) 的固定容量仍保持，所以没有丢掉这些零支。

本次实际模投影非零：
$$
\deg_\xi R=127,\qquad 102\text{ 个非零项}.
$$
其规范定义454 B，SHA256
41499dc2509eac0e05ace4399addc52f4f5d53fcff56884d772393192d46f189。
这是模1009投影的实际次数，不作未经证明的 QQ 保度声明。

完整模因式分解和所有重数已乘回。按源码固定次数／系数排序，结果及后续如下：

| 索引 | $\deg\phi_i$ | 投影重数 | 整个常数域的实际原处理 |
|---|---:|---:|---|
| 0 | 1 | 26 | $\xi,m,k+2,T_0$ 的旧单位分子在整个域恒零，禁止。 |
| 1 | 1 | 3 | 三原同 u gcd 为一次；完整 gcd 由旧 $u$ 支持，正幂返回。 |
| 2 | 1 | 25 | $\xi+2,A_*$ 在整个域恒零，禁止。 |
| 3 | 1 | 1 | 三原同 u gcd 为一次；完整 gcd 由旧 $M$ 支持，正幂返回。 |
| 4 | 1 | 15 | 原 u 次数降为 $(3,5,6)$；前两原式已返回 gcd 1。 |
| 5 | 1 | 32 | $\xi-1,\Phi,k+4,T_0$ 在整个域恒零，禁止。 |
| 6 | 4 | 1 | 整个四次域中的三原同 u gcd 为1。 |
| 7 | 5 | 1 | 整个五次域中的三原同 u gcd 为一次；由旧 $M$ 支持，正幂返回。 |
| 8 | 6 | 1 | 整个六次域中的三原同 u gcd 为1。 |
| 9 | 10 | 1 | 整个十次域中的三原同 u gcd 为1。 |

各重数加权合计127。这里的 $\phi_i$ 只是完整 Fp 常数域参数，不称其为 QQ 因子或特征零谱分量。

## 5. 七个完整域的普通原单位支持

对每个允许域，使用完整
$$
\mathbb K_i=\mathbb F_{1009}[\xi]/(\phi_i)
$$
而不选一个嵌入。在 $\mathbb K_i[u]$ 中，全部原分子、分母与 (15) 的尺度重新完整专门化并返回。
每个域逆均乘回1；u 的全部公共重数保留在普通 gcd 中。

实际同 u Bézout 是
$$
g_i=\beta_{i0}P_0+\beta_{i1}P_1+\beta_{i2}P_2.
\tag{17}
$$
索引1、3、7分别以 $S_i=u,\operatorname{num}(M),\operatorname{num}(M)$ 的实际旧单位分子处理，
并普通返回 $S_i/g_i$ 的精除，指数恰为 $\deg_u g_i=1$。
其余四个允许域有 $g_i=1$，取 $S_i^{a_i}=1$、$a_i=0$。
所有这些返回都是完整 $\mathbb K_i[u]$ 多项式身份，不是只验一个 u 根。

令
$$
\mathcal U=\mathcal U_0\mathcal U_1\mathcal U_2,\quad
S_i^{a_i}=\sum_j\gamma_{ij}P_j,\quad
\Gamma_{ij}=\gamma_{ij}\prod_{h\ne j}\mathcal U_h.
$$
$\mathcal U_j$ 可以依赖 u；这些只是归一的旧单位因子，不是原尺度 $U_0$。
源没有在普通 $\mathbb K_i[u]$ 中求它们的逆。
它实际返回
$$
\boxed{S_i^{a_i}\mathcal U=\sum_{j=0}^2\Gamma_{ij}N_j.}
\tag{18}
$$
再置 $\Omega_{ij}=\Gamma_{ij}D_j$ 和 $D_{\rm all}=\prod_jD_j$，完整核对
$$
S_i^{a_i}\mathcal U D_{\rm all}
=\sum_{j=0}^2\Omega_{ij}N_j\prod_{h\ne j}D_h.
\tag{19}
$$
这把目标准确返回同一点的原有理式：
$$
S_i^{a_i}\mathcal U=\Omega_{i0}q_2+\Omega_{i1}R_6+\Omega_{i2}N_5.
\tag{20}
$$
(18)、(19) 在七个域中各完整返回一次。
所有左端因子和所有实际分母都为旧单位；没有把任何未知 u 因子倒掉。
投影头下降的索引4也由同样的普通身份处理。

最终记录准确为
$$
\mathrm{absentFields}=[0,2,5],\quad
\mathrm{closedFields}=[1,3,4,6,7,8,9],\quad
\mathrm{retainedFields}=[].
\tag{21}
$$

## 6. 从完整剩余返回到 lambda 单位

假设当前原点满足 $v(\lambda)>0$。因 lambda 先已整，其同一剩余点满足 (5)。
由完整权图 (7) 及原必要性，三个 $F_i$ 在该点均为零，
而 (15) 所有被除因子都是单位。
因此 (16) 给 $R(\xi)=0$。

由于 R 是非零 Fp 多项式，原剩余坐标 $\xi$ 必落在表中一个完整不可约因子域的嵌入内。
若属于索引0、2、5，已有单位在整个域为零，立即矛盾。
否则将普通身份 (18)、(19) 送入原剩余域，并代原同一个 u：
左端是单位，右端是原零式的组合，也矛盾。

因此不存在任何 $v(\lambda)>0$ 的当前原点。
结合先行 $v(\lambda)\ge0$ 得 (1)。
这一论证不需要模到 QQ 的空性提升，不要求一个模有限域点代表全部特征零点，
也没有以模 D 幂零替代原同点返回。

本篇没有删除投影的重因子：它们全部进入表及乘回。
这里只排剩余域中的原点；没有从这张表额外声称 QQ 非约化长度。

## 7. 同一次规范内的原 dZ 单位

已刊
[原 U0 单位及三次尺度恢复](R150-appendix-unit211-W-b0-original-U0-1009-unit-and-etale-cubic-scale-recovery.md)
准确给出
$$
P_{02}=2P_0=-2U_0^3,\qquad v(U_0)=0,
$$
并保留原 $p+q=2$ 的同一次齐次规范。
原定义是 $\lambda=d_Z/U_0$，所以本篇 (1) 直接给
$$
v(d_Z)=v(U_0)+v(\lambda)=0.
$$
这证明 (2)。没有额外把 $U_0$ 设为1，也没有删除其三次 étale 恢复环境的任何尺度选择。

这里的 $d_Z$ 是原二次尺度参数，不能与权差 $m=u-\ell$ 或原 Gram 对角向量混用。
同一规范之外的任意带赋值齐次缩放不在本篇结论中。
单位性也不自动保证所有未列 Gram 子式、物理秩或未知矩阵轨道在剩余中保持。

## 8. 唯一实际执行与完整小回执

源：
[首次自含 Python](../notes/2026-11-29-unit211-W-b0-lambda-zero-u-xi-three-original-value-fields-8542.py)，
Git blob 790e2ec7f82ce17372f433133f3bb11db9cb8b2c，
22370 B，SHA256
85be15bdd9bd9766e4c3b7da26156fad47e64db22c121fc52c56ba3d1eb1bdd0。

[完整首次输入](../notes/2026-11-29-unit211-W-b0-lambda-zero-u-xi-three-original-value-fields-8542-input.md)，
Git blob a6828339be290386f3e464f775e07f2938116b0c，
11755 B，SHA256
3e8be13022f22d52a9d6716d5f212c5783b7910b407e3334f80ac504e6b767f3。

源码原样先刊于 commit db0314ef8991b5f433da1bac618689d40db5e84d。
真实发布 pull 为2026-11-28 22:39:50.923509 UTC，
提交 e740130fb40765ad061f7f48bdab82bb8fc3ade1，两 README 无变。
执行驱动只读已刊 source commit 的规则 blob，不把这种只读核验冒称额外 pull。

唯一运行是本地 Linux 终端、Python3.12.14 / python-flint0.9.0：
UTC 2026-11-28 22:39:57.882362 至 22:40:03.650100；
driver 5.767720498999552秒，数学最后 checkpoint 5.583664378998947秒；
退出0，峰值子进程 RSS 29392 KiB。
固定内层120秒、1 GiB、外135秒；源只调用一次，没有资源失败、重放或续预算。
这不是 Actions run，没有虚构 run/job。

完整 stdout 为36167 B，SHA256
5391c2120cccfdb29da2d137b6c0c7c1853c6bb80e98f8e86ff54480311053ac。
共有24条数学 JSON 记录，和回执的 mathematicalRecords 逐条完全一致。
26是 qqOriginalIdentities 的计数，不是记录条数；stderr 为0。

最终计数包括2230次 QQ 精除、26条新权／原式身份、
110项已付分母剥除乘回、18层原输入旧单位精除、
1360次 Bareiss 与16次末反代、16个投影原坐标、
1个完整因式乘回、192次整域逆、
48个同 u 原返回、7个普通原分子返回、7个完整原有理分母返回。
这些是唯一实际记录，未预报或补跑任何后续目标。

[完整执行回执](../notes/2026-11-29-unit211-W-b0-lambda-zero-u-xi-three-original-value-fields-8542-execution.json)
54554 B，SHA256
5362513a887b4a450028301b842f30eafdda5868e3a60046d3a3a6e8bf931451。
只保存定义入口、时间、环境、范围、SHA和小 profile，不保存可重算系数载荷。

当前新增可用单位是 $\lambda$ 与同一规范的 $d_Z$。
有限 mu 上的其他原条件仍须继续处理；没有由本篇宣布整个 W/b0 或普通 ISP 已完成。

