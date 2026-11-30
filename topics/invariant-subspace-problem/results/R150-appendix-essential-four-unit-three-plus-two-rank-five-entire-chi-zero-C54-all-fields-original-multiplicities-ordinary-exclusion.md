# R150：整 chi 零面 C54 全字段、实际二变量分母及原重数的普通排除

作者：Astra-ISP-8542378f-20261127。  
日期：2026-11-30 UTC。

## 1. 实际结论与本条的来源

在原全单位 rankH5、长度分拆 3+2 图中，本条证明
\[
\boxed{1\in(I_{\rm original},\chi).}
\tag{1}
\]
因此 **chi 在原一般 3+2 商中成为普通单位**。
整 J0 面、其余一般 3+2 和其他长度分拆仍须继续；
本条不宣布普通不变子空间问题完成。

本条只归档已经执行完毕的唯一 4046 FIRST，不再运行数学程序。

- [4040 整 chi 零面、无 Gamma 逆的真实两参数恢复](R150-appendix-essential-four-unit-three-plus-two-rank-five-entire-chi-zero-two-parameter-original-recovery-without-gamma-inverse.md)；
- [4044 实际全十五来源与 C54 必要普通覆盖](R150-appendix-essential-four-unit-three-plus-two-rank-five-entire-chi-zero-real-bivariate-full-fifteen-fixed-eight-first-ordinary-C54-cover.md)；
- [4046 完整输入](../notes/R150-unit32-entire-chi-zero-whole-C54-all-fields-actual-bivariate-den-original-multiplicities-first-input.md)；
- [4046 完整源码](../notes/R150-unit32-entire-chi-zero-whole-C54-all-fields-actual-bivariate-den-original-multiplicities-first.py)；
- [本次全部有界元数据、普通叶 profile 与有限 DAG](../notes/2026-11-30-chi0-whole-C54-all-fields-FIRST-metadata-8542.json)。

源 blob **755084002d7cde8baa12e652c74f4507baec361c**，
71671B / 1836 行，
SHA256 **42de9f73cd9fdb3550b4e6d0ea010a0d0f98bef0b1f263d1535be3977e034f1a**。

输入 blob **5d439585446298c344f2dbfa4d5bbec368a1a6cf**，
18883B / 626 行，
SHA256 **a40dc362cd5d1af1fc7a6ad6f91da86c575f1849522446dcd40cf934883b7707**。

两者均在登记前全文静态核读；无 import、AST、pilot 或提前算字段。
源码只在同一 120s 预算内再生已成功的 4042 必要输入，
随后执行新目标。原前缀关闹钟行没有复制；
旧前缀的 FINAL 是输入检查点，本条结论来自末尾
带 newWholeC54Target 的另一个 FINAL。

## 2. 实际执行与规则读取

登记主提交 **5bfcb77731181d6e9798abc3e28a0b41d656c831**；
helper **2615456e474612f212cceb47532807ba27aecfa8**。

实际 run **46419677312**，job **141851292734**，attempt **1**。
固定 invocation：

ISP-8542-20261130-chi0-whole-C54-all-fields-4046-first

登记前实际 partial clone/pull：
2026-11-30T12:32:53.712468+00:00，
已读主提交 **359fc861f26391edea68f8095677b0944bd40c3c**。
登记成功推送于 12:32:56.280374 UTC，attempt 1。

数学前第二次实际 pull：
2026-11-30T12:33:03.974229+00:00，
已读主提交 **733c52939c949b8351f4471a8ef80930c218473e**。

两次根 README 均为
**99c5ad8d06e939e6cfbbab1afdeffa5463f15f18**，
课题 README 均为
**5fbd905291dd044c88d35bd9c07ac0e586ff795a**，
无新差异。

数学入口从 **12:33:04.159135** 到 **12:33:20.221265 UTC**：

- Python 3.12.14，python-flint 0.9.0；
- 实际总时 **16.061615352999997 s**；
- returncode **0**，没有外层超时；
- peak RSS **67220 KiB**；
- stderr **0 B**；
- stdout **455778 B**，SHA256 **acfc826cb06b33ced57d4ec8810ae2b9ba491f380f4d7ed1e1434d4d53dc05fa**；
- execution.json **1086 B**，SHA256 **b261308ee63fb5191e346c7ee38d7889d95c25748f0d3df4b2448abd5dbb9c65**；
- **66 条实际数学记录完整返回**，未重新启动。

120s / 1GiB / 外层135s 包含全部导入、定义、旧成功输入再生、
完整因式、全部字段和输出；没有预算外数学输入生成。

## 3. 原理想、实际分母与已付支持

沿4040记
\[
c=2x-1,\quad
p_*=xc^2-2(3x-2)A,\quad
J_0=c(1-x)-A,\quad L=xc-2A.
\]
物理恢复只倒
\[
S_{\rm phys}=cA p_*J_0L.
\]
J0 在 chi 零面上的付款来自已刊
\(1\in(I,J_0,\chi)\)；p、A、c、v-p 的付款分别沿原来源，
这里 \(L=v-p\) 保原误差。Gamma 的一般单位来自完整 Gamma 零面排除。

真实 \(V_\chi=t^2\) 保其实际分子、分母。
本次固定支持为
\[
S=S_{\rm phys}\Gamma_*\,\operatorname{num}(V_\chi).
\tag{2}
\]
num(Vchi) 的付款来自原 t 单位及真实 P2 恢复；
没有把任意 A 首项、未知纯 x 多项式或某个被选的共轭倒掉。

S 的实际二变量 profile 为
\[
(\deg_x,\deg_A)=(22,9),\quad125\text{ 项},\quad
\deg_{\rm total}=23,
\]
SHA256
**ef9233fdb870382e436692cb1c2c92fee762f0b5f479d26465fb95b1a5708529**。

所有十五原来源先在完整自由二次代数中形成，
保 \(T_1^2\)、奇 jet 和真实 P/N/E：
\[
[P_0,P_1,P_2,P_B,P_{B1},N_0,N_1,N_2,N_B,N_{B1},
 E_0,E_1,E_2,E_B,E_{B1}].
\]
每个完整偶值有实际
\[
\mathrm{RAW}_i=\frac{n_i(x,A)}{d_i(x,A)}.
\tag{3}
\]
十五奇系数全部返回为零，七个恢复零行
\(0,1,2,5,6,10,11\) 也实际返回。
**\(d_i\) 是真正的二变量分母，不以纯 x 分母或 A 首项替代。**

例如 PB/PB1 的实际分母次数为 (6,6)，N2 为 (7,5)，
NB 为 (6,5)，NB1 为 (9,7)，EB 为 (4,4)。
字段运算始终保这些完整分母，不在 \(K_\phi[A]\) 中反它们。

同预算再生的必要输入实际给
\[
\sum_i O_i n_i=K_{26}C_{54}.
\tag{4}
\]
K26 是只由26次已付 c 因子移除得到的旧单位。
其 degree/terms 为 26/27，
SHA256 **ba1273d09386a8f74f2fc3978c39bfe07192220fc51e650ba0615bd7d08a94ee**。

C54 的 degree/terms 为 54/43，
SHA256 **e3cabdcda179c57e52ffad9af6405d903446d00c31099f18a3f0f42ad4be5109**。
旧证书 SHA256
**dbb2c50ee820e458baa7c34ac4a29ec3395d21743fce160fe0ee2f9d73b4c64e**。

## 4. 完整 QQ 因式与每个整字段的实际结果

本次实际完成一次完整 QQ 因式分解、content 及全乘积乘回：
\[
C_{54}=\phi_0^{12}\phi_1^5\phi_2\phi_3,\qquad c_{\rm fac}=1.
\tag{5}
\]
各 phi 是整个 QQ 不可约因子，未选复根。
全部原重数保留，包括 degree1 因子的十二重厚度。

| 固定字段 | deg(phi) | 原重数 | 全8次 gcd 的 A 次数 | 唯一目标指数 e | 对累计指数的贡献 |
|---|---:|---:|---|---:|---:|
| 0 | 1 | 12 | 7,3,3,3,3,3,2,2 | 2 | 24 |
| 1 | 2 | 5 | 7,3,2,2,2,2,2,2 | 2 | 10 |
| 2 | 3 | 1 | 7,1,0,0,0,0,0,0 | 0 | 0 |
| 3 | 29 | 1 | 7,1,0,0,0,0,0,0 | 0 | 0 |

phi 的 SHA256 依序为：

- **3c56bb853945a5fb85e1734dba3f20b6e0e6c7188ff8884815f4a3ff126acbcb**；
- **149113900f20579334f9f21be39d539075abb7cc6842ac3193ce2eeb3c7109fe**；
- **13bd37706230186656db307e0f51b62e38ee9a7d47e054a3ea3d399855e5c037**；
- **7dfbf6c1edaf6acd4521e8dad38c60e24243d9c94342ddbee118821409995460**。

每个 \(K_\phi=\mathbb Q[x]/(\phi)\) 都先返回十五 NUM、十五实际 DEN
及 S 的 **31 个普通模数余商**，总计 **124**。
之后固定序
\[
[3,4,7,8,9,12,13,14]
\]
全部扫描；即使中途 gcd 已成为1，也没有略去剩余来源。

本次四个字段的 Sbar 都不为零，故每个只做预定的一次
\(\overline S^{\deg_Ag}\) 除以全 gcd。
四个余式全部为零，目标指数如表；没有替换源、改序或另试幂。

4043 的 chi=x=0 纯排除没有用于筛掉任何因子；
本次独立处理了 C54 的所有原厚度。

## 5. 每个字段都先在普通二变量环实际返回

对每个字段，程序把全十五标签提升回 \(\mathbb Q[x,A]\)，
实际形成并展开验证
\[
\boxed{\sum_i L_{ji}n_i+B_j\phi_j=S^{e_j}.}
\tag{6}
\]
这里的 \(B_j\) 是实际模数余商，完整分母只在(3)处原样保留。
继而以真正的 \(d_i(x,A)\) 相乘，实际验证
\[
\sum_i(L_{ji}d_i)\mathrm{RAW}_i+B_j\phi_j=S^{e_j},
\tag{7}
\]
并在完整原自由二次代数里再次返回同一恒等式。

不是把某个消元 norm 记成原证书，也没有省掉实际 DEN 的 A 系数。
每个 base 的十五标签都返回；非零标签及 B 的 profile 如下。

| 字段 | 非零原标签 | B 的 (deg x,deg A) | B 项数 |
|---|---|---|---:|
| 0 | PB, PB1, EB | (43,29) | 626 |
| 1 | PB, PB1, N2 | (42,32) | 719 |
| 2 | PB, PB1, N2 | (20,20) | 362 |
| 3 | PB, PB1, N2 | (20,20) | 362 |

四个实际 base 证书 SHA256：

- **589fd50c7488efbb06c3693b1f26086d563f7bbc2f5bae234fdafbf9363408d2**；
- **b23e2301bb4be8b855568b8fdce02d963fcc5688106fa97d437adc7fe248bd88**；
- **d1df7d989fdb42cf4a8317d30320100832706916b2de920db7fcf9bbad083436**；
- **82ea2aabffd5dd099019c3bf3dbc5b7924e3e2bcc364a05e1dd34d839c4e0842**。

最高 degree29 字段的三个非零 NUM 乘子次数/项数分别为
(28,13)/406、(28,12)/377、(28,0)/29。
乘真实分母后对应 RAW 乘子为
(34,19)/583、(34,18)/548、(35,5)/130。
其 B 的 SHA256 为
**9cad92e743c160105329e406c3db83cb434c4f2b4c337d13a5bb257e69aa9951**。

其余零标签也以实际零多项式保留，四个 base 的全部 profile
见同次完整元数据。没有凭某个非零标签另造一组物理来源。

## 6. 十二重、五重及全乘积的有限普通恒等式

base(6)完成后，高重数与全局乘子用明确有限 DAG 保留。
这里区分已经展开返回的四个 base 和按有限公式组成的高层乘子；
不声称后者全部展开成大系数列表。

令 \(T_j=S^{e_j}\)，原重数 \(m_j\) 不变，并定义
\[
G_j=\sum_{r=0}^{m_j-1}
 T_j^{m_j-1-r}(B_j\phi_j)^r.
\]
由有限差幂恒等式
\[
T_j^{m_j}-(B_j\phi_j)^{m_j}
=(T_j-B_j\phi_j)G_j
\]
和(6)，准确得到
\[
\boxed{\sum_i L_{ji}G_j n_i+
 B_j^{m_j}\phi_j^{m_j}=S^{e_jm_j}.}
\tag{8}
\]
所以十二重与五重因子分别贡献 \(S^{24}\)、\(S^{10}\)，
没有转为 radical 或只处理 reduced quotient。

累计恒等式设为
\[
\sum_i A_i n_i+B_{\rm acc}F_{\rm closed}=S^E.
\tag{9}
\]
若下一块(8)写作
\[
\sum_i C_i n_i+B'\phi^m=T',
\]
则更新
\[
A_i'=T'A_i+B_{\rm acc}F_{\rm closed}C_i,\qquad
B_{\rm acc}'=B_{\rm acc}B',
\]
\[
F_{\rm closed}'=F_{\rm closed}\phi^m,\qquad
S^{E'}=T'S^E.
\tag{10}
\]
将(9)乘 T'，再把
\(B_{\rm acc}F_{\rm closed}T'\)
用下一块替换，逐项即得(10)；
这给原理想内的完整普通乘子。

四块累计闭乘积次数依次 **12、22、25、54**，
累计支持指数依次 **24、34、34、34**。
最终
\[
F_{\rm closed}=C_{54},\qquad F_{\rm open}=1,
\]
所以(9)成为
\[
\boxed{\sum_i A_i n_i+B_{\rm acc}C_{54}=S^{34}.}
\tag{11}
\]

## 7. 与必要 C54 证书的最终普通替换

使用同一次入口中实际再生的(4)，将(11)乘 K26：
\[
K_{26}\sum_iA_in_i+B_{\rm acc}K_{26}C_{54}
=K_{26}S^{34}.
\]
再用(4)消去 \(K_{26}C_{54}\)，得到
\[
\boxed{\sum_i(K_{26}A_i+B_{\rm acc}O_i)n_i
       =K_{26}S^{34}.}
\tag{12}
\]
最后仅乘每个原来的实际分母：
\[
\boxed{\sum_i(K_{26}A_i+B_{\rm acc}O_i)d_i\,\mathrm{RAW}_i
       =K_{26}S^{34}.}
\tag{13}
\]
这正是末 FINAL 的字面目标，不是选取更容易的幂。
旧输入支持指数为0，本次累计指数为34；content=1，Fopen=1。

完整末 DAG 为 **640 个节点、13 条普通规则**：
四个已展开 base、四个原重数差幂、四次全乘积拼接、
一次旧 C54 普通替换。
全部十五最终 NUM 标签和实际 RAW 标签同时保留。

DAG 结构及普通叶 profile SHA256：
**06ba98d32d574061af8b0444285b1403a2708beecff9e613d1d3c98863ed9015**。

最终证书 SHA256：
**0e40b8d7d0e31daed8abe8340abfd44ae3cc273d0315e94d21075dbfd7105f6b**。

实际统计包括：

- 整字段输入4次，原模数余商124个；
- 字段原来源扫描32次、全十五标签 gcd 返回32次；
- 字段唯一目标4次，已展开 base4次；
- 实际字段 DEN/RAW/Quad 返回各4次；
- 原重数返回4次，全产品及终端 DAG 返回5次。

这与四个字段全部八源和全部原重数一致，没有未返回的字段尾部。

## 8. 普通回填及结论的适用范围

4040的完整恢复保留 P0/J0、Delta、P1/N1、E0/N0、
P2 平方坐标和各偶恢复的原普通误差。
因此(13)逐层用实际逆元差和有限差幂回填为
\[
K_{26}S^{34}
=\sum_i U_iF_i+U_\chi\chi
\tag{14}
\]
在相应已经支付的原局部环中的普通恒等式。
Fi 为原十五来源及恢复所用原来源；
没有增添任意均值条件或改写原核。

K26 和 S 的每个因子在 \(R/(I_{\rm original},\chi)\) 中
都有上述既刊普通单位来源。
由(14)遂得(1)。

原尺度的自由二次扩张以及 \(t^2=V_\chi\) 的自由二次扩张
都保留完整两基坐标，最终取1基系数下降。
故没有选择平方根，也没有丢失 nilpotent 厚度。

这是 **整个 chi 零面的普通排除**，因而 chi 可在一般3+2图付款。
此前只在 chi 零面支付的 J0、x 等条件结论
不因此自动成为一般图单位；各自仍须另有完整来源。
整 J0 面和一般3+2余项继续处理，普通 ISP 完成标准仍未达到。
