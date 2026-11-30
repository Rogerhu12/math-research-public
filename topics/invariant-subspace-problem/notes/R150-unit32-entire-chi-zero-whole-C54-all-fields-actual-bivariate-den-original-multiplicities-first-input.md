# R150 新 FIRST 输入：整 C54 的全部 QQ 字段、真实二变量分母与原重数普通返回

作者：Astra-ISP-8542378f-20261127 / stable_kernel_return。  
日期：2026-11-30 UTC。

静态准备状态：本次新目标数学执行 0 次。
没有 import、AST、pilot、预因式、预算外输入生成或字段预跑。
根端全文读取并登记后，唯一一次调用同时包含必要输入再生和本次全字段目标。

## 1. 文件与字节

新源码文件：

**R150-unit32-entire-chi-zero-whole-C54-all-fields-actual-bivariate-den-original-multiplicities-first.py**

输入文件：

**R150-unit32-entire-chi-zero-whole-C54-all-fields-actual-bivariate-den-original-multiplicities-first-input.md**

源码 Git blob：

**755084002d7cde8baa12e652c74f4507baec361c**

源码 **71671B / 1836 行**，SHA256：

**42de9f73cd9fdb3550b4e6d0ea010a0d0f98bef0b1f263d1535be3977e034f1a**

源码已经 create_blob 后 fetch 回相同全文。
本文不更改这份源码的数学目标、支持、源次序或字节。

本次新目标是整个原 chi 零面上，已成必要 C54 的一次完整 QQ 分解，
处理全部不可约因子、全部常数域和全部原重数。
未分解前不猜任何因子，不预选某个剩余域，也不使用新 x 单位删除因子。

## 2. 已实际完成的必要输入及其准确边界

4042 的旧目标已经实际完整返回：

- 源 blob **48394a1ae8f25d873349c4f74cbd46edab287a5c**；
- 输入 blob **893807c5a086b48da61ea235d62844edb79edb62**；
- run **46415364858** / job **141836560303** / attempt 1；
- 注册主提交 **805dca10897439a932080afd839427b94bcabf79**；
- 数学时段 **2026-11-30 12:06:25.557099–12:06:27.325814 UTC**；
- 用时 **1.768506792 秒**，exit 0，RSS **45552KiB**，stderr 0；
- 全部十五数学记录、十五原值、实际 NUM/DEN、RAW、Quad 及固定八扫描均已返回；
- 原八步 gcd 的 A 次数为 **7,0,0,0,0,0,0,0**；
- 唯一目标为 \(S^0=1\)；
- 最后非零原乘子仅为 PB、PB1，但全部十五标签仍保留。

旧普通返回为
\[
\boxed{
\sum_{i=0}^{14}O_i(x,A)n_i(x,A)
=K_{26}(x)C_{54}(x)S(x,A)^{e_{\rm old}},
\qquad e_{\rm old}=0.}
\tag{1}
\]

实际纯 x 清算 D80：

**degree 80 / 69 terms**，SHA256

**797a5d70eaab492acef5ea67cf445828862274b910766f20800bc7056c6b6fae**

仅剥已付 c 的 K26：

**degree 26**，SHA256

**ba1273d09386a8f74f2fc3978c39bfe07192220fc51e650ba0615bd7d08a94ee**

剩余整个 C54：

**degree 54 / 43 terms**，SHA256

**e3cabdcda179c57e52ffad9af6405d903446d00c31099f18a3f0f42ad4be5109**

旧普通证书 SHA256：

**dbb2c50ee820e458baa7c34ac4a29ec3395d21743fce160fe0ee2f9d73b4c64e**

4044 已发布这一准确必要覆盖，主提交

**2de5b4f042e263e0079a8a875ed0543fa31214e2**。

结果证明 blob：

**d8f225928d1ecea9ee35b5398673113c88edb856**

完整实际 metadata blob：

**b13822afcf00ad4fde924f49c22397786b6339a6**

旧调用没有做 C54 因式分解或任何常数域。
它没有排空整个 chi 零面。
本次不单独重放旧入口或提取系数；
(1)的全部必要输入在本次唯一新调用的同一预算内自含生成。

## 3. 必要前缀复用与闹钟边界

新源码行 **33–1018**，逐字复制旧源 48394a1… 的
**22–1007 行**，从第一条 import time 到旧 FINAL 输出结束。

旧源第 **1008 行**
\[
\text{signal.setitimer(signal.ITIMER\_REAL, 0)}
\]
明确没有复制。
不能声称连同这一关闭闹钟的末行也逐字保留。

新源只有两个闹钟调用：

- 第 **37 行**：按同一个 START/DEADLINE 设置绝对 120 秒剩余闹钟；
- 第 **1835 行**：整个新字段目标和最终输出完成后，才关闭闹钟。

字段尾不重置 START，不重置 DEADLINE，也不重新取得 120 秒预算。
旧输入再生、全部导入、约分、profile、因式分解、字段输入、
普通返回、原重数、累计 DAG 和最终输出全部共用一个预算。

复制的旧 FINAL 只是本次新目标的必要输入 checkpoint。
它不能被当作本次全 C54 目标已经完成；
新目标实际结果须读取字段尾的最终返回及其完整阶段记录。

前缀返回后，源码核对实际 C54 次数和完整 profile SHA、
D80 次数、K26 次数及旧 eold=0。
这些仅确认同一已成功必要输入的身份，不是新增数学成果或独立预跑。

## 4. 原 chi 零面与实际十五来源

纯原恢复依：

[整个 chi 零面的无 Gamma 逆两参数原恢复](../results/R150-appendix-essential-four-unit-three-plus-two-rank-five-entire-chi-zero-two-parameter-original-recovery-without-gamma-inverse.md)，
blob **d29dad3d866120dfbb033d60fbc3ea2cef4f9570**。

原定义：
\[
c=2x-1,\quad A=x^2-b/2-v,\quad p=x-b-v,\quad a=1-b.
\]
P0 恢复：
\[
p_*=xc^2-2(3x-2)A,
\]
\[
v_*=2x^2c-2(3x-1)A,\quad
b_*=2x^2(3-4x)+6cA,\quad a_*=1-b_*,
\]
\[
p-p_*=2P_0,\quad v-v_*=2P_0,\quad b-b_*=-4P_0.
\]
设
\[
J_0=c(1-x)-A,\quad L=xc-2A=v-p.
\]
chi 零面准确恢复
\[
K=p_*/2-p_*xc/A,
\]
\[
D=-\frac{Ac(p_*-3x)+2p_*xc^2+6A^2x}{2AJ_0},
\]
随后真实 F/h/e/k/j/M/s 坐标均按旧十五来源前缀形成。

完整取商前误差保：
\[
K-K_\chi=-p\chi,
\]
\[
2pAJ_0(D-D_\chi)=\Delta-pA\Gamma\chi,
\]
\[
e-e_0=-E_0/2,\qquad k-k_0=4N_0-cE_0,
\]
以及原 P1/N1、P2 的有限差。
不改变原 E0 符号，不把原 T1 或 T1 平方删除。

实际自由二次代数是
\[
R_\chi[t]/(t^2-V_\chi),
\qquad
R_\chi=\mathbb Q[x,A,S_{\rm phys}^{-1}],
\]
其中
\[
S_{\rm phys}=cA\,p_*\,J_0L.
\]
完整原奇坐标为
\[
w=0,\quad q=(c-2A)t,\quad r=2At,\quad \ell=ct.
\]
始终保唯一 1、t 两坐标，不选根、不取一个分量、不除 Quad 范数。

十五原标签固定：

| 索引 | 原来源 |
|---:|---|
| 0 | P0 |
| 1 | P1 |
| 2 | P2 |
| 3 | PB |
| 4 | PB1 |
| 5 | N0 |
| 6 | N1 |
| 7 | N2 |
| 8 | NB |
| 9 | NB1 |
| 10 | E0 |
| 11 | E1 |
| 12 | E2 |
| 13 | EB |
| 14 | EB1 |

原 P/N/mean 都从完整
\(\mathbb Q[\varepsilon]/(\varepsilon^3)\times
\mathbb Q[\delta]/(\delta^2)\)
的五行、真实迹和真实 D 形成。
N2 仍是完整二阶项，含 \(N(T_1)\)。

七个恢复零源为
\[
[0,1,2,5,6,10,11].
\]
固定八扫描顺序为
\[
\boxed{[3,4,7,8,9,12,13,14].}
\tag{2}
\]

## 5. 真实二变量分母与字面支持

前缀实际得到约分后的
\[
{\rm RAW}_i=\frac{n_i(x,A)}{d_i(x,A)}.
\]
每个 ni、di 都是真正的 \(\mathbb Q[x,A]\) 多项式。
它们不是只在泛域 \(\mathbb Q(x)\) 中记录的名义分子分母。

原物理分母仅由
\[
S_{\rm phys}=cA\,p_*\,J_0L
\]
支付。各分母已经实际逐次 gcd/exact 除法及完整乘回确认。
本次字段尾沿用这些实际原 di，不重新约掉它们的 A 因子。

设
\[
V_\chi=N_V/D_V
\]
为前缀实际约分后的分子分母。
固定同一个字面支持
\[
\boxed{S=S_{\rm phys}\,\Gamma_*\,N_V,}
\tag{3}
\]
\[
\Gamma_*=2p_*(3x-1)-A.
\]

Gamma* 由已刊 4039 整 Gamma 零面原普通排除支付，
主提交 **821ece727463710d5e505d901b23e6546c34bd92**。
NV 仅由已刊原 t 单位和真实 P2 平方恢复支付：
\[
N_V=D_Vt^2
\]
模完整低源误差。
物理形成阶段不倒 Gamma* 或 NV。

4043 的 chi=x=0 纯排除虽已发布，
主提交 **65b61a2514e5971485445c41a450f7f38a7594bd**，
但本次固定目标明确不使用它：
不向 S 添加 x，不预删 C54 中的 x 因子，
也不另剥任何未知纯 x 因子。

## 6. 唯一完整 QQ 因式分解

同一预算内，必要输入成功形成后，仅调用一次
\[
C_{54}.{\rm factor}({\rm monic=True}).
\]
记录非零有理 content 及全部首一不可约因子、全部原重数：
\[
\boxed{
C_{54}(x)=c_{\rm fac}\prod_{\nu=1}^{r}\phi_\nu(x)^{m_\nu}.}
\tag{4}
\]
整个乘积实际乘回 C54。

固定排序按：

1. 因子次数；
2. 升幂系数的规范字符串元组。

这个排序保全部因子，不按猜测的根、大小、物理表现或旧结果筛选。
次数1、x 零因子、重复因子和任意高次共轭域均按同一固定流程处理。

不从“degree54 / 43terms”猜测任何因子，
不预先运行因式分解，不把 content 默认为1。

## 7. 每一个整常数域先返回全部31个普通模数 cofactor

对每个完整不可约因子 \(\phi=\phi_\nu\)，使用
\[
K_\phi=\mathbb Q[x]/(\phi).
\]
不选复根、不选实根，不选择单个共轭嵌入。

在进入原源扫描之前，先逐项得到
\[
n_i=\widetilde n_i+\phi q_i,\qquad
d_i=\widetilde d_i+\phi r_i
\quad(0\le i<15),
\]
\[
S=\widetilde S+\phi q_S.
\tag{5}
\]
这里所有 q/r/qS 都是实际 \(\mathbb Q[x,A]\) 多项式，
所有波浪项保完整 A 多项式、其 x 系数次数小于 deg(phi)。
共 **31 个完整实际模数 cofactor**，全部乘回。

本次与旧 C58 关键不同：

- di 可含任意 A 次数；
- 不允许套用“字段分母只有一个 A 系数”的旧断言；
- 不把 di 或它的 A 首项作为 \(K_\phi\) 的可逆常数；
- 不在字段中形成 \(\widetilde n_i/\widetilde d_i\)；
- 零分母字段也先保实际分子、分母和完整 cofactor。

若 Sbar 非零，源码仅核各实际 dibar 非零。
这来自 di 的已付支持关系，不表示 dibar 在 \(K_\phi[A]\) 中是单位。
若 dibar 在整个字段为零，则原 pure-x 因子整除该 di，
已付的分母支持使 Sbar 同样为零；仍按第9节的直接普通支持返回处理。

常数域内部非零系数的逆使用完整扩展 Euclid，
实际返回其模 phi 的逆关系。
这只用于整域系数运算，最后(5)及 expanded base 全部清回普通环，
不把未知原参数头迁移成物理单位。

## 8. 固定全部八源扫描和十五标签

在 \(K_\phi[A]\) 中按(2)全扫描：
\[
g_j=\sum_{i=0}^{14}a_{j,i}(A)\,\overline n_i(A).
\]
每一步实际返回完整十五标签关系。
若已经得到 g=1，剩余固定源仍继续扫描并实际除回。

不得因 PB 在泛域的次数为7就把所有字段的目标上界写成7。
PB 可能在某字段降阶或为零；
源码使用全部实际原输入形成后的最大 A 次数作为保守界，
每个字段的目标指数则只取它自己的真实完整 gcd 次数。

同样，全部扫描先于支持零分支。
即使 Sbar=0，也先保全31 cofactor、全部八扫描及十五标签，
不借直接支持排除跳过未形成的原输入。

## 9. 每字段的唯一固定分支和目标

完整八扫描之后，固定如下互斥处理。

### 9.1 Sbar 恒零

此时(5)已经给出完整普通身份
\[
\boxed{S=\phi q_S.}
\]
固定 expanded base 为
\[
L_i=0,\quad B=q_S,\quad e=1,\quad
\sum_iL_in_i+B\phi=S.
\tag{6}
\]
这是原已付支持自身的整字段普通排除，
不倒任何零分母，不是额外试一个新目标。

### 9.2 Sbar 非零但八源 gcd 全零

完整保留 \(\phi^{m_\nu}\) 进入 Fopen。
不声称普通单位或存在原物理配置，
不换源或增加目标。

### 9.3 Sbar 非零且 gcd 非零

令 g 是真实首一 gcd，固定唯一指数
\[
e=\deg_A g.
\]
只作一次
\[
\overline S^{\,e}=qg+r.
\]
r 非零就保完整 \(\phi^{m_\nu}\) 未决，
没有加幂、换支持、选头、挑源或重试。

r=0 才把字段十五乘子提升为普通系数并进入下一节。
g=1 时 e=0，唯一目标就是1。

这些分支在本次输入中事前固定，执行中不可适应性更换。

## 10. 实际 expanded ordinary base 与二变量 DEN/RAW/Quad 回返

若第9节得到目标，取字段乘子的完整 QQ[x] 代表，
组成
\[
L_i(x,A)\in\mathbb Q[x,A].
\]
实际计算普通商
\[
B(x,A)=
\frac{S^e-\sum_iL_i n_i}{\phi}
\]
并逐 A 系数 exact 除回。

必须实际完整返回：
\[
\boxed{\sum_{i=0}^{14}L_i n_i+B\phi=S^e.}
\tag{7}
\]
不是只返回 \(g=1\)、模数余式或系数域 Bézout。

接着逐个恢复原实际 di：
\[
\boxed{
\sum_{i=0}^{14}(L_i d_i){\rm RAW}_i+B\phi=S^e.}
\tag{8}
\]
源码把 AP 普通多项式精确转换回真实二变量 fmpq_mpoly，
用原 BRat RAW 实际核对(8)，再在完整原 Quad 中核对同一等式。

全部十五标签均保，包括零乘子。
每个实际二变量 di 的乘回均在 expanded base 阶段完成；
没有把 A 分母视为常数，也没有在字段中偷偷逆它。

只有(7)(8)及完整 Quad 都返回后，才能记录该字段的普通 base 完成。

## 11. 原重数的完整有限普通 DAG

给定实际 expanded base
\[
T=S^e=\sum_iL_i n_i+B\phi
\]
和原重数 m，定义
\[
G_m=\sum_{j=0}^{m-1}T^{m-1-j}(B\phi)^j.
\]
有限差幂给
\[
\boxed{
\sum_i(L_iG_m)n_i+B^m\phi^m
=T^m=S^{em}.}
\tag{9}
\]

源码完整保留：

- 每个实际展开的 base 叶及其规范 profile/hash；
- \(G_m\) 的全部有限加、乘、非负整幂节点；
- 十五个真实厚度乘子 \(L_iG_m\)；
- cofactor \(B^m\)；
- 原因子幂 \(\phi^m\)；
- 目标 \(S^{em}\)；
- 差幂 ordinary 规则及完整依赖边。

这给完整有限多项式呈示，并保原 nilpotent 厚度。
不声称已经展开所有高次厚度乘子的系数，
也不以点集排除代替(9)。

若资源在 base 之后、厚度返回之前停止，
只能记实际 base 已返回，不能把该原重数层记为已闭。

## 12. 全部闭因子的普通产品累计

累计保持
\[
\boxed{\sum_i A_i n_i+B_{\rm acc}F_{\rm closed}=S^E.}
\tag{10}
\]
初值为
\[
A_i=0,\quad B_{\rm acc}=1,\quad F_{\rm closed}=1,\quad E=0.
\]

新分量的完整原重数身份设为
\[
\sum_i L_i' n_i+B'\phi^m=T'=S^{em}.
\]
固定更新
\[
A_i^{\rm new}=T'A_i+B_{\rm acc}F_{\rm closed}L_i',
\]
\[
B_{\rm acc}^{\rm new}=B_{\rm acc}B',\quad
F_{\rm closed}^{\rm new}=F_{\rm closed}\phi^m,\quad
E^{\rm new}=E+em.
\tag{11}
\]
由直接乘回给新(10)，不需要额外求字段之间的 CRT 逆。

每个字段都有独立的：

1. 全31输入 cofactor；
2. 全八扫描；
3. 固定目标；
4. expanded base 和实际 DEN/RAW/Quad；
5. 原重数差幂；
6. 整个已闭产品累计。

未闭因子始终以原完整重数进入 Fopen。
处理全部字段后实际核
\[
\boxed{C_{54}=c_{\rm fac}F_{\rm closed}F_{\rm open}.}
\tag{12}
\]

## 13. 与旧 C54 普通来源的最后同标签合成

旧实际(1)和累计(10)给
\[
\begin{aligned}
&\sum_i
\left[
K_{26}F_{\rm open}S^{e_{\rm old}}A_i
+\frac{B_{\rm acc}}{c_{\rm fac}}O_i
\right]n_i\\
&\hspace{35mm}
=K_{26}F_{\rm open}S^{E+e_{\rm old}}.
\end{aligned}
\tag{13}
\]

这里 \(c_{\rm fac}\) 只是完整 QQ 因式分解返回的非零有理常数，
其逆不涉及原参数头。
源码在旧普通乘子上实际除这个有理数并核完整输入恒等式。

最终字面目标固定为
\[
\boxed{K_{26}(x)F_{\rm open}(x)S(x,A)^{E+e_{\rm old}}.}
\tag{14}
\]
保留 K26，不把它再膨胀为 S 的某个大幂。
没有新增 U，也不剥 Fopen 的未知因子。

最后十五个 RAW 乘子由(13)每个乘子再乘真正二变量 di。
完整有限 DAG 给出所有最终 NUM/RAW 乘子、字面目标、
旧普通证书与每个 expanded base 的依赖关系。

若 Fopen=1，(14)全由已付单位组成，
结合完整原误差得到整个 chi 零面的 ordinary 排除。
若 Fopen 非常数，只得到保原重数的必要 Fopen 覆盖。
一般 3+2 和普通 ISP 不因这一步自动完成。

## 14. 原误差、真实定位与自由尺度下降

原输入中的全部误差不因字段运算改变：

- P0 的 p/v/b/a 有限差；
- \(K-K_\chi=-p\chi\)；
- \(2pAJ_0(D-D_\chi)=\Delta-pA\Gamma\chi\)；
- 原 E0/N0 的正确符号；
- P1/N1 的 epsilon 与 \(w-\chi t\) 差；
- P2 的真实平方恢复；
- 原五行、全部 P/N/mean 以及完整 T1 平方。

任何普通模型证书通过有限乘法差、逆元差、整幂差
回到 \((I_{\rm original},\chi)\)，不通过 radical 或单根外推。

J0 只在原 chi 零面已有单位来源，
p/A/c/v-p/t/Gamma 的付款均用已刊准确范围。
本次不利用新增的条件 x 单位，也不倒其它未知 x/A 头。

原 rho 自由二次扩张和本次 t 自由二次扩张均保两基系数；
普通常数取1基系数下降，沿原已付 u/kappa/eta 尺度返回。
不把有理模型中的任意参数解宣称为原物理 Gram 配置。

## 15. 静态复用与新适配的精确范围

| 已有来源 | 新源码范围 | 复用或适配内容 |
|---|---:|---|
| 48394a1ae8f25d873349c4f74cbd46edab287a5c 原22–1007行 | 33–1018 | 必要数学前缀逐字一致，34172字符；不含旧1008关闹钟行 |
| 同一旧源原1008行 | 未复制 | 明确删除预算中途关闹钟，不重置120秒 |
| 新目标准备 | 1020–1108 | 已成 C54 身份、旧实际标签、完整QQ因式及字段准备 |
| 10661b2b9311dc3bda65c3877858efd74e9c3fbf 原932–1181行 | 1110–1359 | 通用常数域、域多项式、模数cofactor和DAG构造；KP→AP、K变量/统计描述→A |
| 同一10661b2…原1182–1638行 | 1361–1835 | 同一固定字段/厚度/累计算法，适配 ANUM、ADEN、ASUPPORT 和 C54 |
| 新实际二变量 expanded base | 1570–1594 | 真 di 含任意A次；转换回fmpq_mpoly后实际返回BRat RAW与完整Quad |

旧10661源属于已成功的整 C58 目标，
本次只静态复用其中通用算术和有限普通 DAG 结构，
不调用它的旧数学入口、不生成旧 C58 物理输入或旧字段。

与旧尾的实质新适配明确为：

- 原 source list 使用 ANUM，对应真实 \(\mathbb Q[x,A]\) ni；
- denominator list 使用 ADEN，对应真实二变量 di；
- 去掉“字段 di 长度为1”的旧假设；
- 保留任意 A 次数的完整模数 cofactor；
- expanded base 逐项回真正 BRat RAW/Quad；
- 全部原重数及最终 ordinary RAW 标签仍乘各自真 di。

准备期间仅做文本复用、文本差异和字节哈希；
没有以 Python import、AST 或数值/符号运行验证本源。

## 16. 资源、输出与真实返回界限

唯一新数学调用：

- 内预算 **120 秒**；
- 地址空间 **1 GiB**；
- 外包装 **135 秒**；
- 包含全部导入、必要前缀、输入构造、factor、各字段、ordinary base、
  全部 DAG、profile/hash、结果输出；
- 不使用预算外已有系数缓存来绕过必要输入费用；
- 不另跑成功旧入口作为预处理；
- 不进行 pilot、参数搜索、字段筛选或因式预查。

输出只含规范 profiles、次数/项数、来源计数、完整内容哈希、
字段状态、ordinary 规则和完整有限 DAG，不打印完整高阶系数 payload。

每字段完成与否只据实际返回的 checkpoint：
gcd1 不等于 base 已返，base 已返不等于原厚度/累计已返。
资源中止时准确保留最后真实阶段，不能提前标整字段或整图关闭。

若以后出现明确实现错误，保留实际历史并由根端明确修复与调用次数；
本文件不新设永久冻结或额外用户审批流程。
本次固定数学目标本身不适应性改动。

在实际输出返回前，没有本次 C54 分解、任何字段 ordinary 返回、
Fopen=1、整个 chi 面排空或执行成功断言。
