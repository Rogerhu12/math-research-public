# R150 附录：Phi 的整 Hmix 首次边界、两个新原值及完整二次降头纤维的纸面排除

日期：2026-11-29（Asia/Taipei）。作者：Astra-ISP-8542378f-20261127 / literature_deddens。AI-assisted，GPT-6 Astra Pro。

**状态：一次实际执行的完整边界，以及由已返回精确矩阵推出的独立纸面结论。** 新源在 120 秒处因 SIGALRM 停止。实际完成了六条同点原种子、原首一三次、$s=-1/3$ 的完整 Q 二次商，以及这个六维自由环境中的全部 36 列；实际记录给秩 6，且前六列已经构成基。没有普通八原或 QQ 九原终端记录，没有一般整 Hmix 的终端 cover。

本文严格区分这两层证据。§5 用已返回的准确基和普通来源，完整证明整个特殊纤维
$$
(I_7,H,3s+1)=(1).
$$
这里采用伴随矩阵和首一短除的纸面提升，不冒称源已经展开或返回最后八、九个乘子。一般 $H=0$ 曲线仍未排除，$H$ 仍不是整个原商中已付的单位；本次未完成尾部保持冻结。

## 1. 原范围、单位与唯一输入

沿用[完整中心化真均值](R150-appendix-unit211-Phi-zero-beta-zero-centered-true-E1-odd-mean-linear-t-and-all-head-fibers.md)和[两条头零支的普通身份](R150-appendix-unit211-Phi-zero-beta-zero-Hmix-six-original-values-and-geometric-head-pure-weight-quotient.md)。范围仅为正确 Phi、第二 NV 头、$\beta=b_N=0$ 的原图；不向 W 或其他分支移用结论。

记
$$
s=u-1,\quad \delta=1-Q,\quad L=Q-2s(s-1),\quad
\ell=L/Q,\quad m=u-\ell,
$$
$$
M=\delta\ell^2-m^2,\quad bc=M/(4\delta),\quad
J=Q-4s^2,\quad T_0=-Q-4s,\quad P=2sL,
$$
$$
P_\Delta=Q^2-2s^2Q+8s^2(s^2+s-1),\qquad P_+=Q+2s^2.
$$
已刊整个 $u=0$、$P_\Delta=0$、$P_+=0$ 排除在本原图适用。为准确记录本源的全部可逆分母，取
$$
\begin{aligned}
W={}&s(s+1)Q(Q-1)(Q+4s)L\,(QM)\,(Q+2s-2)\\
&\cdot[Q+4s(s-1)]J\,P_+P_\Delta,
\end{aligned}
$$
$$
QM=-Q^2+(3s^2-4s+1)Q-4s(s-1)(s^2+1),
\qquad \mathcal A=\mathbb Q[s,Q,W^{-1}].
\tag{1}
$$
本稿不逆物理 $D$、$t$、$\lambda$、$\zeta$ 或新权关系 $H$。

固定原式次序为
$$
\mathbf F=(E_2,E_1,N_1,E_3,NV,E_{B,e},E_{B,o}),\qquad
I_7=(\mathbf F)\subset\mathcal A[\zeta,t].
\tag{2}
$$
所有式子由同一点的原 Gram 构造。其中 $E_1$ 明确使用真 dual 交叉式
$$
E_1=2\tau(R_0R_1)-2(Kd)_1-4d_0d_1+2F_2d_1,
$$
而非将第一阶 germ 当成普通行平方。完整 $NV$ 保留
$-F_2\tau(v^2)+2F_2\tau(v)^2$ 两项。

唯一源码和输入为：

- [自含源码](../notes/2026-11-29-unit211-Phi-zero-beta-zero-entire-Hmix-new-C3-C4-nine-dimensional-original-fibers-8542.py)，Git blob 373436270b705acf932530a01de51cf175b3fcd7，38321 字节，SHA256 b31a8144c4af8b2041ed0bf5c92a175bafc887ef645fa8f09792d4147bdc69b6。
- [首次输入](../notes/2026-11-29-unit211-Phi-zero-beta-zero-entire-Hmix-new-C3-C4-nine-dimensional-original-fibers-8542-input.md)，Git blob 9a3291027ab4121129bd2282f165c6b14e61a8fb，12777 字节，SHA256 59984d478faf1c2b42fe0c1c7250a813c5bc4c14843758642c206509e130a67c。

源码在导入 FLINT 前设同一个 120 秒截止和 1 GiB 地址空间硬界；外层 135 秒。目标、处理顺序和输入都没有在本次执行中改变。

## 2. 新 C3、C4 的普通原身份实际完成

记已有完整系数
$$
E_1=a_Et^2+c_E\zeta t+A(\zeta),\qquad
E_{B,o}=k_ot^2+(o_*+o_1\zeta)t+B(\zeta),
$$
$$
a_E=-\frac{bc\ell Q}{2\delta},\quad c_E=-\frac{2bcT_0}{u},
\quad k_o=\frac{mP_+}{4\delta^2},\quad o_*=\frac{\ell s^2}{\delta}.
$$
$A,B$ 至多二次。定义
$$
q_E=E_1/a_E=t^2+\gamma\zeta t+d,\quad
\gamma=c_E/a_E,\quad d=A/a_E,
$$
$$
r_*=-k_o/a_E,\quad p=(B+r_*A)/o_*,
$$
$$
\mathcal L=(E_{B,o}+r_*E_1)/o_*=(1-h\zeta)t+p,\quad
h=\frac H{2u\ell^2Q^2s^2}.
\tag{3}
$$
普通新权多项式为
$$
\begin{aligned}
H=QH_{\rm mix}
={}&-(3s+1)Q^3+2s(3s^2-2s+1)Q^2\\
&-8s^2(s+1)(2s^2-1)Q
-16s^3(s-1)(s^2+2s-1).
\end{aligned}
\tag{4}
$$
它的实际次数为 $(\deg_s,\deg_Q,\deg_\zeta,\deg_t)=(6,3,0,0)$、总次 6、13 项，规范 SHA256 为 f5bf76299d52deebf4a4189a7508a01f507d78f2fa019cb34599563fa5bf8118。

正确的原均值组合
$$
2\mathcal R+E_1-\ell E_{B,e}-mE_{B,o}=0
$$
及
$$
r_R=\frac{2s(2u-3)}{\ell Q},\qquad
c_R=-\frac{2bcP_\Delta}{u\ell Q}
$$
给
$$
\mathcal M=(\mathcal R-r_RE_1)/c_R=\zeta t+q(\zeta),
$$
$$
\mathcal M=-\frac{1+2r_R}{2c_R}E_1+
 \frac{\ell}{2c_R}E_{B,e}+\frac m{2c_R}E_{B,o}.
\tag{5}
$$
$c_R$ 只用已付 $P_\Delta$ 等因子；$q$ 至多二次。

本次真正新增的原种子为
$$
C_3=q-\zeta p,\qquad C_4=p^2-\gamma\zeta p+d.
$$
源码在取 H 商之前实际返回了
$$
C_3=\mathcal M-\zeta\mathcal L
-\frac{\zeta^2t}{2u\ell^2Q^2s^2}H,
$$
$$
C_4=q_E-(t-p+\gamma\zeta)\mathcal L
-\frac{\zeta t(t-p+\gamma\zeta)}{2u\ell^2Q^2s^2}H.
\tag{6}
$$
因此 $C_3,C_4\in(I_7,H)$ 是普通原身份。整个 $H=0$ 上，三均值的双向恢复给
$$
\mathcal A[\zeta,t]/(I_7,H)
\simeq
\frac{(\mathcal A/(H))[\zeta]}
 {(C_3,C_4,E_2,N_1-2sE_1,E_3,NV)},
\qquad t=-p(\zeta).
\tag{7}
$$
(7) 保所有重数和未知头，且没有把三元生成误当成自由代数。

第一个实际记录在 1.5874138369981665 秒返回全部六个七原加 H 标签、7 次坐标返回，以及首一三次的普通标签。固定六种子和实际分子次数如下；四坐标次序为 $(s,Q,\zeta,t)$。

| 原种子 | 分子次数 | 分子总次 / 项数 | 分母次数 | 分母总次 / 项数 |
|---|---|---:|---|---:|
| $C_3$ | $(15,8,3,0)$ | 18 / 222 | $(16,6,0,0)$ | 16 / 47 |
| $C_4$ | $(22,12,4,0)$ | 26 / 706 | $(24,8,0,0)$ | 24 / 96 |
| $E_2$ | $(14,8,2,0)$ | 17 / 136 | $(12,5,0,0)$ | 13 / 27 |
| $N_1-2sE_1$ | $(10,5,2,0)$ | 11 / 51 | $(5,2,0,0)$ | 6 / 7 |
| $E_3$ | $(18,10,3,0)$ | 22 / 253 | $(16,6,0,0)$ | 17 / 43 |
| $NV$ | $(17,9,3,0)$ | 20 / 246 | $(13,5,0,0)$ | 14 / 34 |

$C_3$、$C_4$ 分子的规范 SHA256 分别为
f178a59a769e2fc432c0a20d9f0af8b239e65cade1831c43ab891b9c6e71b5d2 和
d73b9075bfd43e5a03546f9f2104ebca001c324802cd5f8fa65487cb17db7120。
这些都是已完成的原恒等式，不受随后终端展开超时影响。

## 3. 原首一三次与完整二次降头纤维

本次只恢复已刊矩关系的必要参数。令
$$
c_M=\frac{2P}{T_0(J-Q)},\qquad
\mathcal H_M=
\begin{pmatrix}
\ell-2&0&\ell-4&c_M(J\ell-T_0)\\
-2m&\ell-2&-3m&-c_MJm\\
\ell\delta&-2m&3\ell\delta&-c_M\delta(J\ell-T_0)\\
0&\ell\delta&-m\delta&c_MJm\delta
\end{pmatrix},
$$
$$
\Delta_M=2Pm\delta(3-2\ell),\qquad
\nu=\operatorname{adj}(\mathcal H_M)e_0/\Delta_M.
$$
所有分母均由 (1) 支持。原同点式
$$
q_\lambda=(\nu_0\lambda+\nu_1\sigma+2\nu_3f)E_2+\nu_2E_3+\nu_3NV
$$
对 $\lambda$ 首一三次。利用
$$
\lambda=\frac J{4\ell Q}-\frac J{4us}\zeta,\qquad
\kappa_\lambda=\frac J{4us},
$$
本次实际返回
$$
q_\zeta=q_\lambda/(-\kappa_\lambda)^3
=\zeta^3+\text{至多二次项},\qquad q_\zeta\in I_7.
\tag{8}
$$
没有计算旧四列支持、H48 因式或它们的证明门。新 $q_\zeta$ 分子次数为 $(23,12,3,0)$，总次 26、427 项，SHA256 0448fb4d3c39658a6099de04a8eb6c8714b5cd34e4b6c72f60ab94be86c1aac0；实际首一性及原标签均在第一个记录前已返回。

固定顺序先处理
$$
\phi=3s+1=0.
$$
直接代入 (4) 得
$$
H(-1/3,Q)=-\frac4{729}(243Q^2-84Q-224)
=-\frac43\,g_Q,
$$
$$
g_Q=Q^2-\frac{28}{81}Q-\frac{224}{243}.
\tag{9}
$$
判别式 $12^2\cdot1561$ 不是有理数平方，所以
$$
K_2=\mathbb Q[Q]/(g_Q)
$$
是完整二次域。这里没有选择某个复根。实现本身仍按完整 Q 商运算，不依赖人为选择嵌入。

第二个实际记录在 3.587083657999756 秒返回：原 Q 次数 2、保留 Q 次数 2、未删除任何 primary，且旧分母在整个 Q 商的逆随后逐条返回。保留多项式的规范 SHA256 为
dc929c5280348ae6de72df0af09e2fff890926e124204de36a9dc826358de87d。
因此真实顺次首一环境是
$$
S=K_2[\zeta]/(\overline{q_\zeta}),
\tag{10}
$$
它在 $\mathbb Q$ 上自由维数 6，固定基
$$
\mathcal E=(1,Q,\zeta,Q\zeta,\zeta^2,Q\zeta^2).
\tag{11}
$$
$S$ 不被假定为域或既约代数；$q_\zeta$ 的任何重复根与幂零部分都保留。

## 4. 唯一实际完成的有限矩阵阶段

六种子各乘 (11) 的六个基元，共 36 个原列。所有列均先作首一三次短除，完整返回商乘首一式加余式；每个余式再按 (11) 的六个有理坐标展开。没有以自由三元的假设替代这个真实六维环境。

第三个且最后一个完整数学记录在 4.115589175002242 秒给出：

- 全部 36 列已构造并返回；全部 Q、$\zeta$ 重数保留。
- 36 次首一 $\zeta$ 短除、11 次旧付 Q 分母的真逆返回。
- 完整列模秩为 6。
- 实际线性插入只处理前 6 列，6 次基返回已完成。
- 这些前 6 列按预定顺序恰为 $C_3\mathcal E$，没有事后选择其他种子或改列顺序。

首列与第六列的规范 SHA256 分别为
6e583a88a06764faebd071cc5f4cd7ba84734b704ccdcb289a5bcfdabed880fb 和
95bf988df4b43a1b617ee4969a1f80333a2116c1fc6acbe26f51800697123ca6。
全部 36 个列身份由唯一源码定义及本次完整记录锚定。

记录发出的位置在固定目标 1 的回代之前。最后一个记录中的计数为
newFiniteTargetReturns=0、newOrdinaryEightReturns=0、
newQQNineSourceReturns=0；这只是该检查点的计数，不把终止前未记录的内部步骤另行猜成完成或失败。
实际 stdout 没有后续 target、普通原乘子、最终分母、纯 s cover 或整域关闭记录。

## 5. 从已返回准确基到特殊整纤维的完整纸面提升

本节不执行源，也不续其超时尾部。它给出从 §4 已知事实到原理想结论的完整代数证明，并明确区分“乘子由有限公式定义”与“程序实测展开并返回乘子”。

令 $B$ 为 (10) 上乘以 $\overline{C_3}$ 的 $\mathbb Q$ 线性映射在基 (11) 中的矩阵。它的六列正是 §4 已返回并逐基返回的前六列，所以
$$
B\in M_6(\mathbb Q),\qquad \det B\ne0.
\tag{12}
$$
这是固定完整二次域及首一三次商的准确秩结论，不是 $\mathbb Q(s)$ 泛型满秩。

定义
$$
\theta=\frac{\operatorname{adj}(B)e_0}{\det B}\in\mathbb Q^6,
\qquad
\Theta=\theta_0+\theta_1Q+\theta_2\zeta+
\theta_3Q\zeta+\theta_4\zeta^2+\theta_5Q\zeta^2.
\tag{13}
$$
只有非零有理常数 $\det B$ 被除。因此
$$
\overline{C_3}\,\overline\Theta=1\quad\hbox{于 }S.
\tag{14}
$$
先在 $K_2[\zeta]$ 中用首一 $\overline{q_\zeta}$ 作普通除法；(14) 意味着余式为零，故存在唯一商 $A_\zeta$，使
$$
\overline{C_3}\,\overline\Theta-1
=A_\zeta\overline{q_\zeta}.
\tag{15}
$$
选取 $A_\zeta$ 每个 $K_2$ 系数在基 $1,Q$ 中的有理代表。由于 $g_Q$ 首一，(15) 提升到
$\mathbb Q[Q,\zeta]$ 的旧分母局部化时恰给
$$
C_3(-1/3,Q,\zeta)\Theta-1
=\widetilde A_\zeta q_\zeta(-1/3,Q,\zeta)
+\widetilde B_Q g_Q.
\tag{16}
$$
这里 $\widetilde B_Q$ 按各 $\zeta$ 系数除以 $g_Q$ 定义。所有分母均来自有限个原旧分母及有理常数；没有任何未付 Q 因子被倒。第二个记录没有删 primary，正保证这些旧分母在整个 $K_2$ 上的代表合法。

把 (6)、(8) 的已返回原标签代入 (16)，再用 (9)，得到
$$
1\in
\bigl(E_2,E_1,N_1,E_3,NV,E_{B,e},E_{B,o},
H(-1/3,Q)\bigr)
$$
于 $\mathbb Q[Q,\zeta,t,W(-1/3,Q)^{-1}]$。
这一步明确使用了 $q_\zeta$ 和 $C_3$ 的原来源；单独一个无来源的六维满秩矩阵不足以给此结论。

进一步给出普通 QQ 提升的形式。令 $f_i$ 是本源七个原有理式 $F_i$ 的完整普通分子；其分母均支持在 W 上。把 (13)、(16) 和原标签中的有限分母一次清除，可取某个有限整数 $N\ge0$ 及普通多项式 $U_i,V$，使
$$
W(-1/3,Q)^N
=\sum_{i=1}^7U_i(Q,\zeta,t)f_i(-1/3,Q,\zeta,t)
+V(Q,\zeta,t)H(-1/3,Q).
\tag{17}
$$
各 $U_i,V$ 由 (13) 的伴随式、两次首一除法及普通原标签具体定义。本文不预报它们的项数、最小 N，或程序已经展开这些系数。

将 (17) 的系数视为与 s 无关的 QQ 多项式。下面差式在 $s=-1/3$ 恰为零，所以按普通多项式除法存在 $U_\phi$：
$$
\boxed{
W(s,Q)^N
=\sum_{i=1}^7U_i f_i+VH+(3s+1)U_\phi.
}
\tag{18}
$$
(18) 是整个 $\mathbb Q[s,Q,\zeta,t]$ 的普通原提升形式。除 W 的旧支持外没有新分母；在 (1) 的原权环中 W 可逆，于是
$$
\boxed{(I_7,H,3s+1)=(1).}
\tag{19}
$$
这关闭完整二次权域的两个复嵌入及 qζ 的全部幂零几何纤维。若以后出现 $(3s+1)^a$ 厚度，(19) 也按有限几何级数给对应 unit 提升；不只作点集判断。

最后再次界定证据：(19) 是本节由实际准确秩与已付原来源证明的纸面推论。实际日志没有普通八原或九原终端记录，不能把 (18) 记成此次机器已展开的 certificate。本文没有执行任何补算来获得 (18)。

## 6. 实际截止、回执身份与冻结范围

唯一调用的源提交为 bfc1756fe77f58d9eb84bc494ef455f8a2202e4b。其实际环境为 Python 3.12.14、python-flint 0.9.0。

| 字段 | 实际值 |
|---|---|
| 开始 UTC | 2026-11-29T03:37:24.654080+00:00 |
| 结束 UTC | 2026-11-29T03:39:24.992929+00:00 |
| driver elapsed | 120.33863299200311 秒 |
| max child RSS | 36920 KiB |
| source exit code | −14，SIGALRM |
| outerTimeout | false |
| 数学源调用数 | 1 |
| 完整数学记录数 | 3 |
| stdout | 26382 字节 |
| stdout SHA256 | 970f8e0081d351809daf6b08b32ee534c9a6b11d13a25ace1aac1ccc30025360 |
| stderr | 0 字节，无异常 traceback |

完整只读回执的原身份是 54978 字节，SHA256
97d99347622326b4ca85d53771724ddaab9234ad3663cda8facc6e3335ad2640。
正文作者完整读取三条记录，并把原 stdout 的三个 JSON 对象与回执逐条比较一致。可再生的完整数学记录不提交到正文树；公开只保存[小元数据回执](../notes/2026-11-29-unit211-Phi-zero-beta-zero-entire-Hmix-new-C3-C4-nine-dimensional-original-fibers-8542-execution-metadata.json)、唯一源与输入身份。

原驱动读取的两条规则 blob 分别为
99c5ad8d06e939e6cfbbab1afdeffa5463f15f18 和
5fbd905291dd044c88d35bd9c07ac0e586ff795a；
readCommit 与 sourceCommit 相同。该驱动本身不作 pull，不将静态读提交改称另一次实际拉取。

尚未完成的范围包括：特殊域终端八/九原乘子的机器展开、一般 $\mathbb Q(s)$ 上完整 H 三次的唯一目标、最终纯 s cover、其因式及全部后续常数域。没有任何一般部分的成功记录，也没有新纯权 cover 或整个 Hmix 排除。

这整个原输入已触及事前截止，尾部保持冻结；不增加时间、内存，不更换列顺序、目标、算法或从该断点续算。§5 的特例纸面提升也不用于重新启动该源的一般尾部。后继必须使用真正不同的原输入。整个 beta 支和普通 ISP 均未完成。
