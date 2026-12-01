# R150：严格总和二整个 translation-polar 零面排空与原 J0 的普通逆

AI-assisted research note — 2026-12-01 UTC.

性质：唯一已登记 FIRST 的实际完整回返，加上已给的有限普通物理运输。
本篇不运行、重放或追加任何数学计算。

## 1. 结论及准确原范围

仍在严格总和二、指定活动点 i 满足 Ui=2m 的补面，
取准确 p=0 和十个真实 RNC 线性头共同零的原理想 J。
所有原 P/H、四 mean、真实 K/Gamma/查询/幅度、自项定义、
28 条真实余式及 FbarZ 保持同点。

记
$$
J_0=C_N(\mathbf1,U),\qquad I_0=J+(J_0).
\tag{1}
$$
CN 是未除二的交叉项
N(V+W)-N(V)-N(W)，不与半极化混用。

本篇证明
$$
\boxed{1\in I_0.}
\tag{2}
$$
更具体地，有限普通系数给出
$$
1=\sum_\nu A_\nu G_\nu+B_0J_0,
\tag{3}
$$
其中 Gnu 是 J 的原生成元，包括所需的完整定义误差。
因此整个 J 商中的 J0 有普通逆 B0。
这关闭准确的 J0=0 整面，保全部 nil；未称整个 J 已为空。

任何只在 I0 上付款的中间头，不因此逐个迁到 J 上。
全 J 后继能直接使用的是 (3) 给出的 J0 逆。

## 2. 冻结输入、已刊纯来源与实际入口

本次正确纯来源为 4265 的完整 874 行稿：

- blob 22bf413d87b5c8e25e4c3e1b4f94d49d19c4a45e；
- 23272 B /874 换行；
- SHA256 51c068002976a4b5df688adbf306ecb924ebbcb29fce719b602d5553dcc8463b。

它已经按真正十条 trace 展开更正 E，
给出真正 D14、全部十五个 Ehat 系数和原物理费用。
未执行的旧 763 行稿及旧 source 1b10f64f 停用；
本次没有运行它们，也不沿用错误 D15 或 30/90 界。

唯一实际 source：

- blob 81098076601cb43b4671e16fc737668b3ddda191；
- 23353 B /707 换行；
- SHA256 e938433caff667c76ed9ab9dd3affaf7aafe3041ade83ca7c607bf121358a545。

完整固定 input：

- blob c530258cae1c1c999a1e940d62f555d568e33b5c；
- 20103 B /650 换行；
- SHA256 7b3280527e4a8b97a2816a1bc31f3e9a3821cc0c9f883ffa955c0f132d8309de。

source 内部固定全部参数，不从 stdin 补数学输入。
次序始终 R16、D14、N34；唯一目标始终字面 S^15。
全部构造、检查、Euclid、目标、整数回乘和 hash
共用绝对 120 秒 /1 GiB /外层 135 秒。

唯一实际 run 为 46696813146，job 142818982523。
触发身份为 42a3bb101a06d4d7c373ee27d69d0f20d11d6fcf；
分支为 isp-8542-strictsum2-jzero-three-pure-s15-first-20261201。

实际 pull 在 2026-12-01 16:55:02.275699 UTC，
读取 main 693bac0b0911dad048aa73c256e9687210f78d67；
两 README 无变化。此后数学只执行这一次。

## 3. 真正形成的三个纯权多项式

以下 w=omega 是原权比，不是曲线上的标记零点。
设
$$
\lambda=1+w,\quad v=1-2w,\quad
\Psi=16w^2-8w+3,\quad\Theta=16w^2-16w+3.
$$
定义整数二次
$$
Q=q_2A^2+q_1A+q_0,\qquad
U_\star=u_2A^2+u_1A+u_0,
\tag{4}
$$
其中
$$
\begin{aligned}
q_2&=\Psi\Theta,&
q_1&=8w(\Psi v-4w\lambda),&
q_0&=8w^2(2\lambda^2+\Psi),\\
u_2&=-512w^3+320w^2-224w+24,\\
u_1&=64w^4+64w^3-4w^2-4w+27,\\
u_0&=368w^4-32w^3+44w^2+12w.
\end{aligned}
$$
令
$$
\ell_1=q_2u_1-u_2q_1,\quad
\ell_0=q_2u_0-u_2q_0,\quad
L=\ell_1A+\ell_0=q_2U_\star-u_2Q.
\tag{5}
$$

实际 E 由父稿完整七项形成，并逐项核验等于
$$
E_\star=12v^2\widehat E,
\tag{6}
$$
$$
\begin{aligned}
[\widehat E]_{A^0}&=144w^5+124w^4+44w^3+91w^2,\\
[\widehat E]_{A^1}&=-256w^5+192w^4+144w^3-244w^2+60w,\\
[\widehat E]_{A^2}&=256w^5-384w^4-224w^3+312w^2-95w+9.
\end{aligned}
$$
这里不是只用最高层或模某个参数后的代表。

再设
$$
F_*=w(3v^2+8\lambda^2)-2\lambda\Psi A,\quad
Z_*=F_*+3v^2,\quad R_*=4w\lambda+\Psi A,
$$
$$
H_*=(16w-\Psi)A+4w^2-14w.
$$
同点原节点给完整三次
$$
\begin{aligned}
S_\star={}&64w^3\lambda Z_*^2+96w^4\lambda v^2Z_*
+72w^4\lambda v^4(4w+1)\\
&-w^2R_*[2F_*+3v^2(3+2w)]
[4F_*+3v^2(9+4w)]\\
&+3\lambda^2v^2R_*^2H_*=\sum_{j=0}^3s_jA^j.
\end{aligned}
\tag{7}
$$

固定 S4 的列是 Q,AQ,Ustar,AUstar，
行基为 (1,A,A²,A³) 升幂；
固定 S3 的列是 Q,Ustar,Estar，
行基为 (1,A,A²) 升幂。定义
$$
R_{16}=\det S4,\qquad D_{14}=\det S3,
$$
$$
N_{34}=s_0\ell_1^3-s_1\ell_0\ell_1^2
+s_2\ell_0^2\ell_1-s_3\ell_0^3.
\tag{8}
$$
这三个完整多项式先全部实际形成，再开始任何 Euclid。

实际完整检查确认
$$
\begin{array}{c|c|c}
\text{行}&\deg_w&\text{最高系数}\\ \hline
R_{16}&16&2^{25}3^2\,5\,7\\
D_{14}&14&-2^{20}3\,5\,17\\
N_{34}&34&2^{53}3^3\,5\,7\,23
\end{array}
\tag{9}
$$
D14 的负号对应上述升幂顺序。
没有从旧错误十五次头推断本次输入。

## 4. 实际返回，不以 gcd=1 代替目标

唯一实际数学时间为
2026-12-01 16:55:03.591664 至 16:55:05.130170 UTC。

完整回执：

| 项目 | 实际值 |
|---|---:|
| 数学 wall 秒 | 1.538257950000002 |
| exit code | 0 |
| peak RSS | 24428 KiB |
| 三行完整形成时刻 | 0.037722893 秒 |
| 三次固定扫描后的 gcd 度 | 16、6、4 |
| 三次 xgcd 的步数 | 1、9、4 |
| 最终 gcd | degree 4、3 项 |
| 唯一目标 | S^15，degree 540 |
| 成员 / 余式 | true / 字面 0 |
| 完整精确检查 | 71 |
| 规范证书 records | 124 |
| 实际 QQ 公分母 | 176 bits |
| RAM 证书规范字节 | 4614452 |
| stdout 字节 | 4586 |

三个原行均实际整除最终 gcd。
完整三次扫描、三次原行正除、唯一目标、
三原系数回乘和四父系数回乘全部返回；没有资源尾。

最终 gcd 的 SHA256 为
498624529f28745364407b265ac1c33cf5de5e768569b2057cce291f5af8e08a。
回执没有输出其三个系数；本文不猜测该多项式或其因子。

RAM 中完整规范证书 SHA256 为
abda3fa7938a9caa50387affec540f613607aa24d80647c5e2e872b562721ad8。

stdout SHA256 为
91f6cff00d64964f1f5042c012cfc394e5a773d608862918b10b015d9fdc0985。

完整系数在同次 RAM 对象中参与了实际精确核验和规范 hash。
按预先约定未导出系数 payload；
这里不把 hash 说成已另存的 4.6 MB 系数文件。

真正返回的是实际 QQ[w] 系数 CR、CD、CN 满足
$$
\boxed{S^{15}=C_RR_{16}+C_DD_{14}+C_NN_{34}.}
\tag{10}
$$
不需要最终 gcd 等于 1。
也不由“最终 gcd 次数小”替代 (10) 的成员检查。

## 5. 三原行到四父行的实际普通回乘

固定伴随第一列给实际多项式 RQ、RU、dQ、dU、dE：
$$
R_{16}=R_QQ+R_UU_\star,\qquad
D_{14}=d_QQ+d_UU_\star+d_EE_\star.
\tag{11}
$$
再令
$$
V_S=s_1\ell_1^2+s_2(\ell_1^2A-\ell_1\ell_0)
+s_3(\ell_1^2A^2-\ell_1\ell_0A+\ell_0^2).
$$
字面原桥为
$$
N_{34}=\ell_1^3S_\star-LV_S
=u_2V_SQ-q_2V_SU_\star+\ell_1^3S_\star.
\tag{12}
$$
尤其第二个乘子的负号保留。

同次程序实际形成
$$
\begin{aligned}
T_Q&=C_RR_Q+C_Dd_Q+C_Nu_2V_S,\\
T_U&=C_RR_U+C_Dd_U-C_Nq_2V_S,\\
T_E&=C_Dd_E,\qquad T_S=C_N\ell_1^3,
\end{aligned}
$$
并在完整 QQ[w,A] 中核验
$$
\boxed{S^{15}=T_QQ+T_UU_\star+T_EE_\star+T_SS_\star.}
\tag{13}
$$
没有先取 A 商使恒等式变成 0=0。

实际 Dclear 是这七个终端系数的全部 Fraction 分母的 lcm。
Dclear 为 176-bit 非零正整数；
程序把三原回乘与四父回乘分别完整乘 Dclear，
核每个系数为整数，再分别核两条整数恒等式。
这是 QQ 常数清分母，不是参数头局部化。

## 6. 四父行各自来自原 P/H/mean

下列物理层由 4265 全文及固定 input I12 的有限纯证明给出；
本标量程序没有重新展开所有 Gamma/K 坐标。

设原 rfrak、A 保完整定义，
$$
\mathfrak r_*=1+C_0A/w,\quad
\mathfrak r-\mathfrak r_*=-b/(w\mathfrak r),\quad
f-f_*=\frac b{B\lambda\mathfrak r},
$$
其中 C0=Psi/(4lambda)，B=3v²/(8lambda³)。
原 b 已由实际 mean 的整支排除与恢复付费。
父稿的完整正乘式为
$$
\begin{aligned}
Q={}&16w^2\lambda\,q(\mathfrak r,A)
+\frac{16w\lambda}{\mathfrak r}b
[\lambda(\mathfrak r+\mathfrak r_*)-2(A+3w)],\\
U_\star={}&4w\Phi+\frac{4\lambda(H+24A)}{\mathfrak r}b.
\end{aligned}
\tag{14}
$$
这里 q(rfrak,A)=2(a-rfrak A)；
Phi 是原 tau(U Emean) 的指定旧单位倍数。
H 仅是父稿固定多项式，不把它倒入。
全部 Ev、self、权、D/d/F 与尺度定义差保留。

E 的实际来源为
$$
E_\star=48wv^2\lambda^3\,\tau((U^2-2U)Emean)_*
\tag{15}
$$
及 (14) 的同点恢复差。
若 Dact=Dcal+epsilonD、MEact=ME+epsilonE，
完整 trace 误差就是
$$
\begin{aligned}
&\operatorname{Tr}(MEact Dact^2)-\operatorname{Tr}(ME Dcal^2)\\
={}&\operatorname{Tr}\!\left(ME[Dcal\,\epsilon D+
\epsilon D\,Dcal+(\epsilon D)^2]\right)
+\operatorname{Tr}\!\left(\epsilon E[Dcal+\epsilon D]^2\right).
\end{aligned}
\tag{16}
$$
d、F 随同一个实际 G 变化，仍保
DeltaD Deltad、(Deltad)²、DeltaF Deltad。
乘法 E=U²−2U 的误差也保平方项；
原矩递推保全部 e²/e³，不只在约化点使用比较矩阵。

Sstar 来自同一个 i 节点
$$
F_{P,i}=P(g)+8\widetilde\chi,\qquad
F_{H,i}=N_{\widetilde G}(g)+4\widetilde\chi,\qquad
S_N=2F_{H,i}-F_{P,i}.
\tag{17}
$$
其中原 G=delta Gtilde、F=delta f、chi=delta³ chitilde，
delta=2Ji/alpha 已由本 I0 的原普通来源付费。
原 P 与 H 分别带 Gamma_i³、Gamma_i² 的真实节点倍率。
完成同一点的 rfrak/f 恢复后，
$$
S_\star=36w^3\lambda v^4 S_N(f_*,\mathfrak r_*,A).
\tag{18}
$$
所有这些旧分母都由固定父证明的原 ordinary 见证消去。

P 的完整查询差保
3TP(V,V,epsilon)+3TP(V,epsilon,epsilon)+P(epsilon)；
N 的差保 CN(V,epsilon)+N(epsilon)，
矩阵再变时加 N_DeltaG(V+epsilon)。
Ui²/Ui³、原 m_raw、eta³、K/Gamma 与两 primitive 图
均按同一有限差商回填。

因此四个父行有真正的有限表示
$$
P_\mu=\sum_\nu a_{\mu\nu}G_\nu+b_\mu J_0,
\qquad P_\mu\in\{Q,U_\star,E_\star,S_\star\}.
\tag{19}
$$
中间已付逆一律以原 ordinary witness 及其完整误差替换。
没有裸反某个位置 norm，也不把规范零代表当作原单位。

## 7. 固定 S 的十因子全部原付款

本次唯一支撑是
$$
S=w\lambda v(1+2w)\Psi\Theta
(12w^2-4w+11)\ell_1\ell_0\rho_\ell,
$$
$$
\rho_\ell=4w\lambda\ell_1-\Psi\ell_0.
\tag{20}
$$
实际核 degree S=36、最高系数 2^55·3·11·23。
执行后没有追加因子。

| 因子 | 同一 I0 的完整原来源 |
|---|---|
| w | alpha/s，原权 alpha 与 s=2a_b |
| lambda | 3/[2(t+1)]，同图真实 t+1 支持 |
| v | 3t/(t+1)，同图真实 t 支持 |
| 1+2w | 1/s 的完整定义式 |
| Psi | 4lambda C0，4263 的 1539 普通身份 |
| Theta | 4261 两个整头层的 mean/b 排除及有限乘积 |
| 12w²−4w+11 | 原 Uc−Ud 单位及 DeltaU²−Dt=16e |
| ell1 | 4265 固定十六阶伴随与非零 QQ 常数 |
| ell0 | L−ell1 A，原 A 已付款 |
| rhoell | 真实 rfrak/b/L 的完整正乘桥 |

第七项具体为
Dt=3(12w²−4w+11)/(4lambda²)，
且 1−Dt DeltaU^-2=16e DeltaU^-2。
所以其逆误差确实回原 Ev。

第八项的原式为
$$
\ell_1(R_\ell-S_\ell A)/D_\ell
=1-(S_\ell/D_\ell)L,
\tag{21}
$$
Dell 是固定非零 QQ 常数，未倒参数头。
第九项用 -A#ell1#，并保两原逆误差与 L。
第十项的原式为
$$
\rho_\ell=4w\lambda\ell_1\mathfrak r-\Psi L
+\frac{4\lambda\ell_1}{\mathfrak r}b.
\tag{22}
$$
其第一项是真正已付单位，后两项有原标签。

设按 (20) 的顺序每个因子满足
$$
f_jf_j^\#=1-\epsilon_j,\qquad \epsilon_j\in I_0.
$$
有限乘积给
$$
S^\#=\prod_jf_j^\#,\quad
\epsilon=1-SS^\#
=\sum_j\epsilon_j\prod_{k<j}f_kf_k^\#\in I_0.
\tag{23}
$$
这保留每一个 nil 及定义误差，不要求底环约化。

## 8. 字面普通 1 与 J0 的全 J 逆

由同次实际返回的 (13)，置
$$
G_{15}(X)=\sum_{k=0}^{14}X^k.
$$
未取商的恒等式为
$$
\begin{aligned}
1
&=(SS^\#)^{15}+(1-SS^\#)G_{15}(SS^\#)\\
&=(S^\#)^{15}
(T_QQ+T_UU_\star+T_EE_\star+T_SS_\star)
+\epsilon G_{15}(SS^\#).
\end{aligned}
\tag{24}
$$
所有项都是普通正乘，唯一逆来自已付来源。

再写
epsilon=sum anuepsilon Gnu+bepsilon J0，
将 (19) 代入 (24)，显式定义
$$
\begin{aligned}
A_\nu&=(S^\#)^{15}\sum_\mu T_\mu a_{\mu\nu}
+a_{\epsilon\nu}G_{15}(SS^\#),\\
B_0&=(S^\#)^{15}\sum_\mu T_\mu b_\mu
+b_\epsilon G_{15}(SS^\#).
\end{aligned}
\tag{25}
$$
这就是 (3) 的完整有限系数构造。
从而
$$
\boxed{J_0B_0=1-\sum_\nu A_\nu G_\nu.}
\tag{26}
$$
(26) 是整个 J 中真正的 J0 普通付款，
并非从某个零代数的 0=1 规范代表反推。

不需要选最终 gcd 的根、分解它、丢掉重数，
也不需要再运行 gcd=1、S 的另一幂或新的目标。
唯一 S^15 实际成员式已足以完成 (26)。

## 9. 完成范围与后继

本次整个 I0=J+(J0) 关闭，原 J 上 J0 已付。
另一开图现在可沿 (26) 使用该实际逆，
但其它条件单位须仍按各自原来源调用。

原完整 P/H、四 mean、28 余式/FbarZ、两 primitive 图、
K/Gamma/尺度及所有未被本篇排除的分支继续保留。
本文没有把某个必要有限模型、归一轨道或系数域的结论
扩大成一般四邻、一般 311 或整个严格总和二图为空。

旧失败冻结入口均保持冻结。
唯一实际计算已完整返回；本稿及后继不重播该入口。

## 10. 本仓库文件与唯一运行

- [完整4265原来源](R150-appendix-essential-four-unit-four-reduced-points-strict-two-pair-sum-two-common-RNC-head-linear-unit-three-pure-original-sources-and-monic-fourteen-weight-core.md)。
- [固定数学源码](../notes/2026-12-01-strictsum2-jzero-three-pure-S15-FIRST-8542.py)、[完整固定输入](../notes/2026-12-01-strictsum2-jzero-three-pure-S15-FIRST-input-8542.md)、[单次launcher](../notes/2026-12-01-strictsum2-jzero-three-pure-S15-FIRST-launcher-8542.py)。
- [实际小回执](../notes/2026-12-01-strictsum2-jzero-three-pure-S15-FIRST-success-8542.json)、[唯一Actions运行](https://github.com/Rogerhu12/math-research-public/actions/runs/46696813146)。
- 工作流保存在同一触发提交42a3bb101a06d4d7c373ee27d69d0f20d11d6fcf的.github/workflows/isp-8542-strictsum2-jzero-three-pure-s15-first-20261201.yml；小回执同时记录完整workflow/launcher的blob、字节数及SHA256。
