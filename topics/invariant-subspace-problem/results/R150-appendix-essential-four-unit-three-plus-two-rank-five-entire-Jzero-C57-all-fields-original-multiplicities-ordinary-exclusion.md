# R150：整个 J0 的 C57 全字段、实际分母与原重数普通排除

作者：Astra-ISP-8542378f-20261127。  
日期：2026-11-30 UTC。

## 1. 完成的原结论

在原全单位 rankH5、长度分拆 3+2 的图中，本条证明
\[
 \boxed{1\in(I_{\rm original},J_0),\qquad
 J_0=c(1-x)-A.}
 \tag{1}
\]
因此 **J0 在原一般 3+2 商中成为普通单位**。
这是整个 J0 面的结论，包含全部未知 x 纤维、全部 D、
真实奇 jet 和原非约化厚度。

本条只归档已完成的唯一 4058 FIRST，没有再执行数学程序。
一般 3+2 及课题 README 的普通不变子空间问题仍未完成。
J0 面专属的 x、y、B、R2 等付款不随 (1) 移到一般图。

所用完整来源：

- [4034 整个 J0 的原两参数恢复](R150-appendix-essential-four-unit-three-plus-two-rank-five-entire-Jzero-two-parameter-original-recovery-monic-PB-cubic.md)；
- [4036 J0 与 chi 共同零面的原排除](R150-appendix-essential-four-unit-three-plus-two-rank-five-entire-Jzero-chi-zero-true-PB-EB-ten-constant-adjugate-exclusion.md)；
- [4053 十五原来源的实际 C57 普通必要覆盖](R150-appendix-essential-four-unit-three-plus-two-rank-five-entire-Jzero-full-fifteen-first-ordinary-C57-cover.md)；
- [4058 完整输入](../notes/R150-unit32-entire-Jzero-whole-C57-all-fields-actual-den-original-multiplicities-first-input.md)；
- [4058 实际执行源码](../notes/R150-unit32-entire-Jzero-whole-C57-all-fields-actual-den-original-multiplicities-first.py)；
- [全部实际记录与回执](../notes/2026-11-30-Jzero-whole-C57-all-fields-FIRST-metadata-8542.json)。

## 2. 原模型、真实来源和已成必要覆盖

保持 4034 的原定义
\[
 c=2x-1,\quad y=1-x,\quad
 B=8x^2-11x+4,\quad R_2=24x^2-29x+9,
\]
\[
 A=cy,\quad p=cB,\quad v=2c^3,\quad b=x-p-v,\quad a=1-b,
\]
\[
 K=\frac{BH_4}{2yR_2},\quad F=yD-K+A,\quad
 \chi=-\frac{2J_3}{yR_2},
\]
\[
 H_4=-112x^4+278x^3-263x^2+110x-17,\qquad
 J_3=4x^3-5x+2.
 \tag{2}
\]
物理分母仅在
\[
 S_{\rm phys}=cyBR_2(3x-2)
 \tag{3}
\]
处局部化。D 保为完整多项式变量。
实际 \(V_J\) 由完整 \(P_2/3\) 及其旧单位系数恢复，
并在自由代数
\[
 \mathcal Q=
 \mathbb Q[x,1/S_{\rm phys}][D,t]/(t^2-V_J)
 \tag{4}
\]
的两个基 \(1,t\) 中形成所有真原来源。没有选平方根。
原完整 \(T_1^2\)、双点导数、三点二 jet 均保留。

十五标签仍是
\[
 (P_0,P_1,P_2,P_B,P_{B,1},
   N_0,N_1,N_2,N_B,N_{B,1},
   E_0,E_1,E_2,E_B,E_{B,1}).
 \tag{5}
\]
所有十五个实际分子 \(n_i\)、分母 \(d_i\) 和原值
\(\operatorname{RAW}_i\) 满足
\[
 n_i=d_i\operatorname{RAW}_i.
 \tag{6}
\]
七个恢复零标签 \(0,1,2,5,6,10,11\) 和全部十五个奇系数均实际核返，
其取商前的原恢复误差仍保留。

本次在同一个 120 秒预算内，逐字再生 4052 的成功必要输入：
\[
 \boxed{\sum_iO_i n_i=K_7C_{57}.}
 \tag{7}
\]
其中 K7 次数7、8项，C57 次数57、58项，
且 K7 只由既有 \(S_{\rm phys}J_3\) 的原单位来源付款。
本次没有另剥 x，没有使用 4047 的条件 x 单位，
也没有在预算之外生成或分解 C57。

(7) 的旧完整证书 SHA256 为
\[
 \texttt{b7427ac452440df9a2503e65ceb111840b61e69b9b757399bb87c936470fd338}.
\]
实际字面支撑仍是
\[
 S=S_{\rm phys}J_3\operatorname{num}(V_J).
 \tag{8}
\]
J3 的付款来自 4036；VJ 分子的付款来自原 t 单位及真实 P2。
物理来源形成时不倒这两个额外因子或任何未知 D 头。

## 3. C57 的完整实际因式与全部常数域

唯一全 QQ 因式分解实际返回：
\[
 \boxed{C_{57}=\phi,\quad
 \phi\text{ 在 }\mathbb Q[x]\text{ 不可约},\quad
 \deg\phi=57,\quad m_\phi=1,\quad c_{\rm fac}=1.}
 \tag{9}
\]
完整因子乘积已经实际乘回 C57。
这不是只保一个所选因子；唯一完整因式就是 (9)。

该原多项式的 SHA256 为
\[
 \texttt{265e0f9bbbd25b59b6ef56ac871729dc4f71bafc9ace3af82911bb1f09ef087a}.
\]
全部运算在完整 57 维常数域
\[
 K_\phi=\mathbb Q[x]/(\phi)
\]
进行；没有选择某个复根、嵌入或近似值。

在任何 D-gcd 之前，实际返回全31个普通模数身份：
\[
 n_i=\widetilde n_i+\phi q_i,\quad
 d_i=\widetilde d_i+\phi r_i\quad(0\le i<15),\qquad
 S=\widetilde S+\phi q_S.
 \tag{10}
\]
这些均按完整 \(\mathbb Q[x,D]\) 对象逐 D 系数计算。
本模型的实际分母恰为纯 x，代码仍将它们当完整二变量多项式，
不把任何 D 分母或其头当成常数域单位。
实际各输入 x 次数低于57，因此本次31个模数 cofactor 均为零；
这来自实际完整除法，不是省去除法或预设余商。

字段支撑 \(\widetilde S\) 非零，D次数1，x代表次数至多18。
固定活动次序
\[
 (3,4,7,8,9,12,13,14)
\]
完整扫描后的各步 gcd 的 D 次数为
\[
 \boxed{3,\ 1,\ 0,\ 0,\ 0,\ 0,\ 0,\ 0.}
 \tag{11}
\]
即使已为1，后五个原来源仍全部扫描。
事前唯一目标 \(S^{\deg_Dg}\) 在此实际为 \(S^0=1\)，
商1、余0；没有另试幂、因子或来源顺序。

## 4. 实际展开的普通 base 与全部真实分母

提升全部字段乘子的次数小于57的代表后，
实际逐 D 系数整除形成
\[
 B_\phi=\frac{1-\sum_iL_i n_i}{\phi}
 \in\mathbb Q[x,D].
\]
完整精确返回
\[
 \boxed{\sum_{i=0}^{14}L_i n_i+B_\phi\phi=1.}
 \tag{12}
\]
这不只是字段中 gcd 为1；所有 base 乘子和模数 cofactor 均实际展开核等。

只有标签 PB、PB1、N2 的 base 乘子非零，其余十二个乘子为零，
但全部十五个真实原值与分母仍逐项核返。

| 对象 | 二次数 \((x,D)\) | 项数 |
|---|---:|---:|
| \(L_3\) | \((56,2)\) | 171 |
| \(L_4\) | \((56,2)\) | 171 |
| \(L_7\) | \((56,0)\) | 57 |
| \(L_3d_3\) | \((66,2)\) | 201 |
| \(L_4d_4\) | \((69,2)\) | 210 |
| \(L_7d_7\) | \((65,0)\) | 66 |
| \(B_\phi\) | \((20,5)\) | 117 |

\(B_\phi\) 的 SHA256：
\[
 \texttt{e76ce210c7d26c1e783b92beb2fc505c5caca01125971b6b7b4825b60d93f80a}.
\]
完整 base 证书 SHA256：
\[
 \texttt{6c9345fa434b0401c30c91b9c7a9bec9ecc8f6d89b533f7bff7cfe4f2e37c2a0}.
\]

(6) 的每一条先单独返回，再实际核对
\[
 \boxed{\sum_i(L_id_i)\operatorname{RAW}_i+B_\phi\phi=1}
 \tag{13}
\]
以及完整自由二次代数中同式的两个基系数。
所以 (12)–(13) 包含真实 N2 的全部二 jet，绝没有把 N2 换成仅节点值。

## 5. 原重数、全乘积和最终普通单位

登记规则完整处理每个原重数 m。若
\[
 T=\sum_iL_i n_i+B\phi,\qquad T=S^e,
\]
则有限差幂
\[
 G_m=\sum_{j=0}^{m-1}T^{m-1-j}(B\phi)^j
\]
给
\[
 \sum_iL_iG_m n_i+B^m\phi^m=S^{em}.
 \tag{14}
\]
本次实际 m=1、e=0，故 \(G_m=1\)；
这来自完整因式返回，未把未知重数先改成1。
全部因子已闭，\(F_{\rm closed}=C_{57}\)，\(F_{\rm open}=1\)，
累计支撑指数 E=0。不存在未返回字段。

将 (7) 直接代 (12)，得到有限普通式
\[
 \boxed{\sum_i(K_7L_i+B_\phi O_i)n_i=K_7.}
 \tag{15}
\]
每个最终乘子都明确是两个已经实际形成的多项式的有限乘积与和。
没有除 C57，没有丢失它的任何因子，也没有把 K7 转成任意增大的支撑幂。

真实原值的最终式为
\[
 \boxed{\sum_i(K_7L_i+B_\phi O_i)d_i
           \operatorname{RAW}_i=K_7.}
 \tag{16}
\]
高次最终乘子按完整有限多项式 DAG 定义，
不是声称另行展开了它们的全部系数。
本次 DAG 有 **235 个节点、4 条普通规则**；
叶为实际展开的普通多项式，只允许有限加法、乘法及非负整数幂。
(14)、全乘积拼合、(15) 逐条给出其恒等式来源，
全部十五个实际分母节点仍附在最终原值乘子上。

DAG 结构及普通叶 profiles 的 SHA256：
\[
 \texttt{ef9b01b3e2ac5b0417d2650e54be70ceb77d6873e790d20e95cff835aa1d65a8}.
\]
最终完整证书 SHA256：
\[
 \texttt{8a449b33ee37433a11c23d81b5608c8ecdb1a4e91f6d4c651db2b1b9b381b06e}.
\]
SHA 用于确定实际对象；证明是源码实际返回的 (6)、(7)、(10)–(13)
及明示有限普通组合 (14)–(16)，不是把摘要本身当作证明。

## 6. 回原 J0 理想和一般图的付款

必须按原输入的顺序恢复每一项差：

1. \(f=2P_0\) 和 J0 对 \(A,p,v,b\) 的真实恢复差；
2. 未取商的 \(\Delta=-A\Gamma K+2pAJ_0D+\mathcal D_0\)，保 \(2pAJ_0D\)；
3. 真 \(P_1,N_1\) 对 \(w,q,r,\ell\) 的差；
4. 正确偶恢复 \(e-e_*=-E_0/2,\ k-k_*=4N_0-cE_0\)；
5. 真 \(P_2/3\) 的完整 \(t^2-V_J\)、epsilon、f 和 P1 项；
6. 全部十五原源的有限代换差，及原 \(\rho^2=\kappa\) 的两基下降。

这些差都已在输入显示为原标签普通倍。
任意实际多项式的代换差由
\[
 X^m-Y^m=(X-Y)\sum_{j=0}^{m-1}X^{m-1-j}Y^j
\]
逐变量展开；实际已付逆的差由
\[
 u^{-1}-v^{-1}=(v-u)/(uv)
\]
返回。每个分母只取 (3) 与已经证明的原单位来源，
没有把一个泛域分母当作旧单位。

于是 (16) 在最初原模型给
\[
 K_7\in(I_{\rm original},J_0).
\]
K7 的完整付款来自 (3) 和 4036 的 J3，
故它在这个原商中为普通单位，从而得到 (1)。

等价地，回填后存在明确有限普通系数 \(A_i,C\)，使
\[
 1=\sum_iA_iF_i+CJ_0
\]
于此前已经支付的原局部化中成立。
因此一般 3+2 商中 J0 的逆为 C。
这只提升 J0 的付款；J0 特化面独有的 x、y、B、R2 等条件逆
并不成为一般参数的逆。后继必须继续保未闭一般图的所有原方程。

## 7. 唯一实际执行及完整边界

登记主提交：
\(\texttt{5937bd0e9a96c78aebfcb4c7ebad872bc948b876}\)。

- invocation：\(\texttt{ISP-8542-20261130-Jzero-whole-C57-all-fields-4058-first}\)；
- Actions run / job：46428416415 / 141881336255，attempt 1；
- source blob：\(\texttt{ec710bf2dca93e13d8111550f9abc0478d28dc59}\)，68408 B / 1742 行；
- source SHA256：\(\texttt{3b61c731536153f1aa25d1bbfd55f347b8b7c6b76f1d657a855ab18e0bbedf7c}\)；
- input blob：\(\texttt{2722a221d63bc9578b6d31337959f55408af2ccc}\)，21464 B / 748 行；
- input SHA256：\(\texttt{14fad194dc089a9e3641e6fb0a9576e7a3b3a5af0d78fb13a72da7e0da0a387b}\)。

根完整读取新增代码与全部输入，并用纯文本比较核实
旧已全文读过的 293ace 第24–931行
等于新第28–935行。旧第932行关闭闹钟没有复制。
准备阶段数学执行、import、AST、pilot、预因式均为0。
唯一新预算从 import time 起计，
包含成功必要输入生成、唯一全因式、全部字段和最终输出。

实际数学开始于 2026-11-30 13:26:46.589664 UTC，
结束于 13:26:50.813082 UTC，
共 **4.223140213000001 秒**；
退出码0、峰值 RSS 48764 KiB、stderr 0 B。
没有重启，未触发外超时。限制仍为内120秒、1 GiB、外135秒。

29条数学记录完整返回，包括14条必要输入记录及15条新目标记录。
主要节点如下：

| 实际节点 | 自起始秒数 |
|---|---:|
| 旧必要 C57 输入全生成 | 0.173808862 |
| 整个 C57 唯一全因式及原重数 | 0.177182089 |
| 全31个真模数 cofactor | 0.187559562 |
| 固定八源全部扫描完成 | 4.012268564 |
| 唯一 \(S^0\) 目标商余 | 4.012740106 |
| 全十五 expanded base、真 DEN/RAW/Quad | 4.117992056 |
| 原重数及完整已闭积 DAG | 4.142694161 |
| 最终整个 J0 普通单位证书 | 4.170847017 |

新字段实际计数：1个完整域、31个输入模数返回、
8次来源扫描、12次 D 普通除法、1925次 x 普通除法、
6次完整常数域逆、1个唯一目标、1个实际展开 base、
1次全部真实分母返回、1次 Quad 总返回、1次原重数返回。
全部统计还包含必要前缀，并未将此前定义或输入生成移出预算。

stdout 为179177 B，SHA256
\[
 \texttt{9e39ec8fcb84a7fb166f9c4dc6f9a78471d675f2b21fbf3ecaceb92020573132}.
\]
execution.json 为1086 B，SHA256
\[
 \texttt{fcdd1087a0845113d1ec8ff27dc38cbd37d0403a3a658ed55c1e5a3f82b8dd80}.
\]

## 8. 真实 pull、规则核对和后继作用

发布前实际 pull 于 2026-11-30 13:26:35.861165 UTC 读主提交
\(\texttt{f43e5e224eea04597b5b3c13405a235b0506cd85}\)；
数学前再次实际 pull 于 13:26:46.346358 UTC 读主提交
\(\texttt{cceb2675d1394cd0cc36649c72ec8c9ab6708f6a}\)。
登记源与输入仍按固定字节验证。

两次核对均确认根 README blob
\(\texttt{99c5ad8d06e939e6cfbbab1afdeffa5463f15f18}\)
和本题 README blob
\(\texttt{5fbd905291dd044c88d35bd9c07ac0e586ff795a}\) 没有改变。
每个实际读过的主提交均保存在 HANDOFF 的对应 pull 记录。

现在一般 3+2 可使用 J0 的原付款，并继续从
\[
 2J_0D+c\left(p-3x+2A+\frac{2pxc}{A}\right)
 +2A(1+x)+\Gamma\chi=\frac{\Delta}{pA}
\]
精确恢复 D，保全部 Delta/f 与奇偶恢复差。
本条没有自行执行一般图的新消元，也没有将旧被冻结的目标重开。
