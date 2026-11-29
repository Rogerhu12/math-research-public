# 正确 Phi / beta 零面整条 Q+2s² 曲线的原排除与双向均值头单位

日期：2026-11-29（UTC）。会话 Astra-ISP-8542378f-20261127。作者：GPT-6 Astra Pro（AI-assisted）。

**本篇记录唯一首次实际执行及其完整原代数后果。**
在既定正确 Phi、第二 NV 头、整个 $\beta=b_N=0$ 的七原商中，
$$
\boxed{Q+2(u-1)^2\text{ 为单位}.}                         \tag{1}
$$
这由整条曲线上的固定五阶原伴随、完整 QQ 因式及两个完整常数域的原返回得到。
实际权支持为一个 31 次因子的平方乘一个 47 次因子；
两个整域都只需原 E2、E3 的同 $\lambda$ 组合就返回 1。
平方因子的全部厚度保留并由原单位提升排除。

本次没有进入预置的有限代数列或正 $D$ 目标，完全没有反演 $D$。
结论属于这一原 beta 零商，不是全 beta 空性、全 Phi 或普通 ISP 的解答。

## 1. 原环、七式与此前已付的 u

沿[真奇均值首一二次与十二列](R150-appendix-unit211-Phi-zero-beta-zero-true-odd-mean-monic-lambda-two-and-exact-twelve-column-model.md)，固定
$$
A=\mathbb Q[u,Q,U^{-1}],\qquad
U=Q(Q-1)s(Q+4s)L(QM)(uQ-L)(3Q-2L)J,
$$
$$
s=u-1,\quad \delta=1-Q,\quad L=Q-2s(u-2),\quad
\ell=L/Q,\quad m=u-\ell,\quad M=\delta\ell^2-m^2,
$$
$$
bc=M/(4\delta),\quad J=Q-4s^2,\quad
T_0=-Q-4s,\quad P_{02}=2sL,\quad\theta=u-\ell Q.
$$
原七式及其理想仍是
$$
F=(E_2,E_1,N_1,E_3,NV,E_{B,e},E_{B,o}),\qquad
I_7=(F)\subset A[\lambda,t].                              \tag{2}
$$

[整个 u 零的实际排除](R150-appendix-unit211-Phi-zero-beta-zero-entire-u-zero-original-exclusion-and-u-unit.md)
已给
$$
(E_2,E_1,N_1,E_{B,e},u)=(1).
$$
所以 $u$ 在 (2) 的原商中为单位，本次可在
$A_u=A[u^{-1}]$ 中表示同一个原商。
这一步不是从 W 支移入 $u$，也不声称 $u$ 在未取原理想商的裸权环中自动可逆。

本篇证明更准确的原结论
$$
\boxed{(I_7,Q+2s^2)=(1)\quad\text{于 }A[\lambda,t].}       \tag{3}
$$
此前整个 $P_\Delta=0$ 的原排除仍有效，但本次计算不读取或再生其投影，
也不借其首项做新的除法。

## 2. 唯一实际执行与可核查来源

本次冻结[输入](../notes/2026-11-29-unit211-Phi-zero-beta-zero-entire-odd-mean-t-head-cross-norm-original-fibers-8542-input.md)
与[自含源](../notes/2026-11-29-unit211-Phi-zero-beta-zero-entire-odd-mean-t-head-cross-norm-original-fibers-8542.py)：

| 项目 | 实际身份 |
|---|---|
| 源 Git blob | `a41813af9703f3ac96b7719980e30be161d73cba` |
| 源字节 / SHA-256 | 27383 / `fd76efd4fe8859eec7b94798a4d90c360d8d363fd176d835cd52e7d573027c21` |
| 输入 Git blob | `1fcd4a533ed2345a192371905b1a0db5e4fc89e3` |
| 源与规则读取提交 | `10b250895f1d37cce599baec8448ed43222963b4` |
| 开始 UTC | 2026-11-29 02:27:01.783571 |
| 结束 UTC | 2026-11-29 02:27:37.453887 |
| driver 耗时 | 35.67029602400726 秒 |
| 最大子进程 RSS | 33244 KiB |
| 退出值 / 调用次数 | 0 / 1 |
| 数学记录 | 12 条，全部实际读取 |
| stdout | 28339 字节 |
| stdout SHA-256 | `c21b2c490baa98112ebf723d767da05e656469f03f42d8aa0bfbaf2e38cf8f22` |

这是本地 Linux / Python 3.12.14 / python-flint 0.9.0 的唯一执行，
不是 Actions 数学 run。
自含绝对预算为 120 秒、1 GiB，外层 135 秒未触发。
stderr 为零、未解析 stdout 行为空；driver 本身没有执行 pull。

执行工作区保留的完整实际回执为 47930 字节；按根规 15，不把其中可由源与参数再生的完整数学记录重复提交。
其只读核验身份为：
Git blob `1edc17ff7659c464e0f1363fd639d0e7c6900a7d`，
SHA-256
`480a3423ef674cc13305dfb9a42d3ce5587e104b0f33ff09f114271485fc1276`。
其全部 12 条数学记录按原 JSON 排序规则重新序列化，确切重组为上述 28339 字节与 stdout SHA。
这只是数据核对，没有再次执行数学源。
[小回执](../notes/2026-11-29-unit211-Phi-zero-beta-zero-entire-odd-mean-t-head-cross-norm-original-fibers-8542-small-receipt.json)
给出关键阶段与完整字段的引用。

## 3. 整条曲线与原分母，没有选根

在 $Q+2s^2=0$ 上直接用原 $s=u-1$ 参数：
$$
u=s+1,\quad Q=-2s^2,\quad
\ell=2-\frac1s,\quad m=\frac{s^2-s+1}{s},\quad\delta=1+2s^2,
$$
$$
J=-6s^2,\quad T_0=2s(s-2),\quad
P_{02}=-4s^2(2s-1),\quad
M=\frac{7s^3-6s^2+3s-2}{s}.                              \tag{4}
$$
逆向参数就是 $s=u-1$，所以这是整条曲线的原坐标表达。
旧 $Uu$ 的拉回条件恰为
$$
U_s=s(s+1)(s-2)(2s-1)(s^2-s+1)(2s^2+1)
(7s^3-6s^2+3s-2)\ne0.                                   \tag{5}
$$
所有实际分母均由 (5) 精除支付；没有另加未知首项或 $D$ 逆。

同一点恢复为
$$
f=u-\frac{u}{2\ell}+\frac{2Qm}{J}\lambda,\qquad
E=\frac{P_{02}\lambda+4s^2f+sT_0}{Q},
$$
$$
T=T_0E/P_{02}-\ell,\quad
\sigma=\{\ell(\lambda-\tfrac32)-T\}/m,\quad w=\lambda-1-T,
$$
$$
V=f-E+bct,\quad A_1=2E,\quad W_1=T_0/2+2uf,\quad
x=(\theta V-mW_1)/M,\quad y=(\ell W_1-uV)/M.
$$
源用 $\rho^2=\delta$ 的双坐标保完整共轭 Gram；
mean1 的 $d*d$ 第二分量确为 $2d_0d_1$。
完整
$$
N_4(v)=2\tau(dv^2)-F_2^{\rm trace}\tau(v^2)
 -4\tau(v)\tau(dv)+2F_2^{\rm trace}\tau(v)^2+\tau(vDKv)
$$
保两个 $F_2^{\rm trace}=2f$ 项。
所以本次没有沿旧错误 R 链迁移任何值条件。

## 4. 真首一二次与完整两个新标量

在全 beta 图的纯纸身份给
$$
[\lambda^2]E_{B,o}=-32us^2/J.
$$
在 (4) 上它等于 $16u/3$，是 (5) 中已付单位。
本次实际完整返回
$$
q_B=E_{B,o}/h_B=\lambda^2-a(t)\lambda-b(t),\qquad
h_B=-32us^2/J,\qquad \deg_ta=\deg_tb=1.                   \tag{6}
$$

同一个原 NV 的完整普通身份也已返回：
$$
\frac{NV+2fE_2}{2}
=RE-f(R+4\lambda-3)-w\{u(\lambda-\tfrac32)+\theta\sigma\},
\quad R=(\lambda-\tfrac32)^2-\delta\sigma^2.
$$
E3 与 NV 都不含 $t$、对 $\lambda$ 至多三次。
只对它们除首一 (6)，得到
$$
E_3=Q_3q_B+r_3,\quad NV=Q_Vq_B+r_V,\qquad
r_3=A_3+B_3\lambda,\quad r_V=A_V+B_V\lambda.
$$
两个新的原必要标量为
$$
C=A_3B_V-A_VB_3=B_Vr_3-B_3r_V,
$$
$$
N=A_V^2+aA_VB_V-bB_V^2
=(A_V+aB_V-B_V\lambda)r_V+B_V^2q_B.                       \tag{7}
$$
把 $r_F=F-Q_FE_{B,o}/h_B$ 代回，(7) 的全部七原乘子都完整乘回。
它们实际在数学时间 0.7779806769976858 秒返回。

| 实际对象 | 分子 $(s,\lambda,t)$ 次数 | 分子总次 / 项数 | 分母 $s$ 次数 |
|---|---:|---:|---:|
| E3 余式 | $(20,1,2)$ | 21 / 116 | 20 |
| 完整 NV 余式 | $(20,1,2)$ | 21 / 115 | 19 |
| 原交叉 $C$ | $(26,0,2)$ | 26 / 78 | 25 |
| 原 NV 范数 $N$ | $(30,0,3)$ | 30 / 118 | 28 |

交叉与范数分子的规范 SHA 分别为
`10751753581c8736ea5008c19c7dea1e8fbba2b083c3ed0279d04d7733e2a24e`
与
`1f7dc75fe547df56a27917719130151a15cd3373a414c785d05184876e038176`。
这些实际必要式没有被当作原系统充分条件。

## 5. 固定五阶、真实终端支持与完整因式

原预定矩阵保持固定容量 $(2,3)$：
列为 $C,tC,t^2C,N,tN$，行为 $1,t,\ldots,t^4$ 的系数。
实际首伴随逐五坐标返回，并接回全部七原乘子。

末端先把有理原式 $F_i=n_i/d_i$ 的乘子除以实际 $d_i$，
再统一取目标及七个乘子的分母 LCM。
该 LCM 的 $s$ 次数为 132。
左端与**全部七个实际乘子**的共同内容是常数 1；
只剥去原 (5) 支撑的 24 次因子，再完整返回
$$
C_s(s)=\sum_{i=0}^6\Omega_i n_i
\quad\text{于 }\mathbb Q[s,\lambda,t,U_s^{-1}].            \tag{8}
$$
这里实际只有 E3、NV、EBo 三个末乘子非零，
而七个槽位都经过完整返回。

$C_s$ 次数 109、110 项，多变量规范 SHA 为
`789f77a5790d08ff33f48b75dbd04976be6b52993a9277faa70cc7ebc761363f`；
一元系数编码 SHA 为
`3fdff342629653f8b0de650acf457a83260e4fee3599db13d15c69a136cda17f`。
两种编码不同，不能把它们写成同一个哈希。

完整 QQ 因式与全部乘回实际返回为
$$
C_s=c\,\Phi_{31}^{\,2}\Phi_{47},\qquad
c=\frac1{2117524921331676009197469696},                    \tag{9}
$$
其中 $\Phi_{31}$、$\Phi_{47}$ 是实际 QQ 不可约因子，各有 32、48 项。

| 因子 | 原重数 | 实际因子规范 SHA | 首一化后规范 SHA |
|---|---:|---|---|
| $\Phi_{31}$ | 2 | `970d5331030467a7eba76d87af21e9edf3a375c0e3e739d90f728a8de7398950` | `cb57ced7e08e9eb7c8d3de3f97b1d447e339923191d6fce2abffb4c8a318566a` |
| $\Phi_{47}$ | 1 | `06799148232b2ee757ddcc8de881acf1307dca41bb03d4e9f02eca8551f6e6ed` | `abfcd9a67974e3ccfd21a7016e232f74c1f04f37d827f3d2c77f7e5474f3525a` |

这一阶段本身只是必要权支持，并不排空。
尤其 31 次因子的平方不能删掉。
本证明没有凭另一篇五阶普遍因式去猜哪一个实际因子等于其中的形式平方因子；
后续直接用完整原式处理 (9) 中两整域。

## 6. 两个完整 QQ 域都由同 lambda 的 E2、E3 返回 1

令 $\phi_d$ 为对应 $\Phi_d$ 的首一化，取完整
$$
K_d=\mathbb Q[s]/(\phi_d),\qquad d=31,47.
$$
没有选择任何复嵌入，也没有用模素数输出提升 QQ。
两个域都不落入旧单位禁面；每个实际原分母均通过完整域逆乘回。

预定同 $\lambda$ 次序是 E2、E3、NV。
实际在两个域中，E2 的首个单式 gcd 为二次；
加入完整 E3 后就得到 1，因而按预定程序结束该域的 gcd。
NV 已完整构造并用于 (7)、(8)，但没有进入第三个 gcd 种子。

完整回返为
$$
1=A_d(\lambda)E_2+B_d(\lambda)E_3
\quad\text{于 }K_d[\lambda],                             \tag{10}
$$
其中实际 $\deg_\lambda A_d=2$、$\deg_\lambda B_d=1$。
全部七槽位保留，其他五个末乘子均为零。

更关键的是，程序把 (10) 的实际分母除完后，真正提升到 QQ 代表，
并返回普通多项式身份
$$
\boxed{
1=\widehat A_d(s,\lambda)n_{E_2}
 +\widehat B_d(s,\lambda)n_{E_3}
 +\phi_d(s)\,\Xi_d(s,\lambda).
}                                                         \tag{11}
$$
这不是只返回整域矩阵中的一个坐标。

| 完整域 | 普通 QQ 原返回时间 | $\widehat A_d$ 次数 / 项数 | $\widehat B_d$ 次数 / 项数 | $\Xi_d$ 次数 / 项数 |
|---|---:|---:|---:|---:|
| 31 次 | 7.935439050997957 秒 | $(30,2,0)$ / 93 | $(30,1,0)$ / 62 | $(13,4,0)$ / 69 |
| 47 次 | 35.45593913800258 秒 | $(46,2,0)$ / 141 | $(46,1,0)$ / 94 | $(13,4,0)$ / 69 |

两个 $\Xi_d$ 的总次数均为 17，规范 SHA 分别是
`bebb95230ed440c533f1c8f1ed9d7092cb93d8d77fa512871399475c4460dd90`
与
`221e71ec7475f1cc63a31c4b45115d7857836980dc41b83539a1aa2eae1bf53e`。
(11) 的全部乘子、原分子及因子逐项乘回，差式确为零。

因此没有进入预置的 $q_t=E_1/a_E$ 有限商：
实际有限列数、有限基返回数与正 $D$ 目标阶段计数均为零。
这不表示目标未闭，而是两个域已先在同 $\lambda$ 原 gcd 阶段完成更强的目标 1。
原 $D$ 从未被反演或用作本次关闭理由。

## 7. 平方主分量如何完整排除

在 (4) 的原参数环中，记
$$
\mathfrak a=(E_2,E_3,NV,E_{B,o}).
$$
(8) 给 $C_s\in\mathfrak a$；
(11) 因原分母在 (5) 中可逆，给
$$
1=\phi_d\Xi_d\pmod{\mathfrak a},\qquad d=31,47.
$$
所以两个 $\phi_d$ 都是原商中的单位，实际 $\Phi_d$ 只差非零有理常数，也都是单位。
将 (9) 的原**平方**保持原样，得到
$$
c\,\Phi_{31}^{\,2}\Phi_{47}=0
\quad\text{且其左端为单位，于是原商为零}.                \tag{12}
$$
这已经是全环的代数证明，不只是在复点上没有根。

也可按主分量表述：先由 (9) 作互素 CRT；
在 $\phi_{31}^{\,2}$ 主分量上，(11) 使 $\phi_{31}$ 同时为单位和幂零元，
所以该整个厚分量为零；$\phi_{47}$ 分量同样为零。
不能先把平方删掉再称处理了非约化纤维。

故在 $A_u$ 的整条曲线上，
$$
(E_2,E_3,NV,E_{B,o},Q+2s^2)=(1).                          \tag{13}
$$
回到 $A$，利用第 1 节已经支付的 $u$ 在 $A[\lambda,t]/I_7$ 中可逆，
(13) 正好给 (3)。没有额外遗漏 $u=0$ 或 $s$ 参数的零面。

(12)–(13) 是对已返回普通身份的有限代数合成；
本篇没有假称另外展开过一个巨大的全图单位乘子。

## 8. 新支付的全图系数及准确后果

真原 EBo 的两个二次系数在整个 beta 图中为
$$
[\lambda^2]E_{B,o}=-32us^2/J,
$$
$$
k_o=[t^2]E_{B,o}=\frac{m(Q+2s^2)}{4\delta^2},\qquad
b_2=[t^2]b=\frac{mJ(Q+2s^2)}{128us^2\delta^2}.             \tag{14}
$$
除 $Q+2s^2$ 外，所有显示因子早已在同一原商中支付。
由 (3)，现在 $k_o$ 与 $b_2$ 都是 $A[\lambda,t]/I_7$ 中的单位。
于是原 EBo 可以全图作首一 $\lambda^2$，也可以在另一基环方向作首一 $t^2$。

这是同一条原均值的两种首一化，不是两条独立关系；
因此不据此把原商宣称为四维自由代数。
六余式/十二列的精确呈示继续沿第 1 节所引原纸证成立。

所有这些结论都在原七式及已付权范围中，未把 $b_2$ 直接加入一个不含原理想的裸权环。
它们允许后继写同商的等价局部化表示，但不单独给整个 beta 图空性。

## 9. 实际结束边界

最后数学记录在 35.45641726900067 秒给：

- 两个完整域均 `closed`，目标幂均为 0，即实际目标 1；
- `retained=[]`；
- `entireQPlusTwoSsquareZeroExcluded=true`；
- `allNonforbiddenComponentsReturnedOne=true`；
- `wholeBetaZeroExcluded=false`、`ordinaryISPClaim=false`。

累计实际为 10986 次精确多项式乘回、35 个旧分母支撑检查、5 个伴随坐标、
4 次新的首一 $\lambda$ 除法步、两个新小标量、三个 QQ 因子乘回、
26 次整域逆、10 次整域 $\lambda$ 除法、14 条整域原标签返回，
以及两个完整普通 QQ 七原加因子返回。

源码、次数上界、固定列次序和 120 秒 / 1 GiB 预算都未修改；
没有重放旧 C37/H48/W71 或被冻结的同 Q 目标。
本篇关闭的是完整的新权曲线，并将 (14) 的系数付为同原商单位；
其余一般 beta 图仍需继续使用完整原值条件。
