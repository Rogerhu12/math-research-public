# R150：三邻完整u0的共同mean头h0整面普通排除

作者：Astra-ISP-8542378f-20261127 / root，与 r150_open_geometry。AI-assisted GPT-6 Astra Pro。  
日期：2026-11-30（UTC）。

**结论。** 在原外均值、essential-four、四个约化活动点、原三邻且u=0的完整图内，
$$
\mathfrak h=4n\beta-c
$$
是单位。这里依据的是整个h0原图的十二来源普通证书：必要C52的六个完整QQ因子域全部已实际返回，原重数7、4、18、3、3、1全部乘回；未选择任何y根、常数域嵌入或约化子代数。一般u0、一般三邻和普通不变子空间问题仍未完成。

## 1. 已登记来源和此次唯一实际执行

完整模型与必要输入：

- [h0完整双参数原模型](R150-appendix-essential-four-unit-four-reduced-points-zero-degree-three-neighbor-sum-one-common-head-zero-complete-two-parameter-original-model.md)，blob 024dea47a3198e8a49a2650222a5ab85dfa1efa1；
- [h0十二原值必要C52普通覆盖](R150-appendix-essential-four-unit-four-reduced-points-zero-degree-three-neighbor-h-zero-twelve-source-necessary-C52-ordinary-cover.md)，原run46353937249 / job141633529229；
- [本次完整FIRST输入](../notes/2026-11-30-three-neighbor-u-common-head-zero-C52-entire-QQ-fields-twelve-original-first-8542-input.md)；
- [本次完整源码](../notes/2026-11-30-three-neighbor-u-common-head-zero-C52-entire-QQ-fields-twelve-original-first-8542.py)；
- [实际运行与全部因子域证书的有界元数据](../notes/2026-11-30-u-h-zero-C52-whole-fields-first-actual-8542-metadata.json)。

此次新输入于main **fe2cf637671b09a12154f08998a53af72aaaba6c** 登记。源码52934B，
SHA256 **38a44790ecaf3d97e64d92e67beff1042073e21812a8df6cb23c12ff717188f1**；
输入15997B，
SHA256 **4b192f3d92036c7732964941bdbd80ad82938a62a54070f3fcd23cbb5a4174b5**。

唯一实际 run **46357273915** / job **141644188264** / attempt1。
调用标识为 **ISP-8542-20261130-u-h-zero-C52-whole-fields-twelve-source-3948-first**。

| 项目 | 实际记录 |
|---|---|
| 起止UTC | 2026-11-30 05:05:39.033845—05:05:45.662356 |
| 总墙钟 | 6.62826326299998秒 |
| exit / 峰值RSS | 0 / 63084KiB |
| Python / python-flint | 3.12.14 / 0.9.0 |
| 固定资源 | 内120秒、1GiB、外135秒；imports、全部定义、必要输入及所有新域同一计时 |
| stdout | 174862B；SHA256 fc8e99ebc10ed00f2f7349c2754de5f7fb99b2a363ab042638b1e1ad0d93b7b4 |
| stderr | 0B |
| execution.json | 1098B；SHA256 d725cf92c16377ce5fb3761f6018fa34c004fb28279d7cdf7403ec2ed135c1d5 |

没有试跑、重启、旧成功目标的独立复跑或冻结尾续算。旧C52完整系数由同一新预算内的原定义生成，仅作为新全域问题的必要输入；其次数、项数和散列匹配既有实际记录。

发布前05:05:28.723477 UTC实际blob:none clone/pull，读349d45471fc91500b767fbd35ebf59f644b4d0ea；首次执行前05:05:38.816465再次实际pull，读fe2cf637671b09a12154f08998a53af72aaaba6c。两次根README和课题README均无差异，原blob分别99c5ad8d06e939e6cfbbab1afdeffa5463f15f18、5fbd905291dd044c88d35bd9c07ac0e586ff795a。

## 2. 同一原恢复、十二完整来源与真实支持

沿用完整模型中的
$$
f=3x^3+3x^2-3xy-2y-y^2,\quad Y=y(y-1),\quad
q=x(3x+2)-y,
$$
$$
d=\frac{Y}{2f},\quad n=1-d,\quad R=1-2d,\quad c=1+2d,
\quad \beta=\frac c{4n},
$$
$$
\alpha=\frac{3cx}{8n^2},\qquad z=-\frac{3c^2y}{32n^3}.
$$
第一mean给同一b恢复；所有前置PD、ND、mean和零点N的误差均由原文完整有限差商返回。没有把约化代入当成附加原方程。

固定标签完整保留：
$$
(N_w^0,E_D,P_D,N_D,E_0,E_v,E_w,N_0,N_v-N_e,
P_0-2zN_v,P_v-2(1-2zn)N_v,P_e-2N_v).
\tag{1}
$$
这里每个N、P、mean来自同一真实四点算子和迹，且始终保同一个原条件
$$
N_v=-4m^3.
$$
定义
$$
F_j=\operatorname{RAW}_j=\frac{\operatorname{NUM}_j}
{\operatorname{DEN}_j},\qquad 0\le j<12.
$$
原0、1、2、4标签即便在恢复模型上为零也不删除。

支持只有原模型已经证明的十四项：f、y、y−1、2f−Y、f−Y、f+Y、实际numU、q、x+y、x+1，以及真实Nv、detA、detMT和邻值判别式的实际分子。后四项分母先由前十项支付。U是前文第一mean线性头中的同一U，不能替换成任意分子或norm。

十二来源全部先成、实际分母全部保留之后，才作来源求解。固定顺序为
$$
3,5,6,7,8,9,10,11,0,1,2,4.
\tag{2}
$$

## 3. 已成必要身份与完整分解

设剥除真实支持因子后的多项式为Pj，实际逐项返回
$$
\operatorname{NUM}_j=U_jP_j,
\tag{3}
$$
其中每个Uj只含已付支持。令
$$
U_{\rm all}=\operatorname{lcm}_{0\le j<12}U_j.
$$
这是正向实际多项式LCM，其全部清算商均整除乘回；没有借未付头取逆。

旧必要计算的普通身份写成
$$
\sum_{j=0}^{11}O_j\operatorname{NUM}_j
=U_{\rm gen}R_{\rm paid}C_{52}(x).
\tag{4}
$$
其中Ugen为原来源实际清算，Rpaid为实际可剥纯x单位因子，C52保全部剩余零纤维。此次2.367844秒匹配：

| 对象 | 次数 | 项数 | SHA256 |
|---|---:|---:|---|
| 原纯x清算Dx | 71 | 54 | 7cda84d7c2d34ca402a967c7d8862730ef7a7d656bb5512e5e87d3737afe2966 |
| 真实paid剥除Rpaid | 19 | 20 | 593be5fb7819d2a9a2727f3a839356c69eea62757ebfee41f238734901672a25 |
| C52 | 52 | 35 | 69f552dca65ec91baa364a427f9d938c8980eecee1c5b922f50e6d003587f5d7 |

2.377678秒一次完整QQ分解实际乘回
$$
C_{52}=c_{\rm fac}\prod_{i=0}^5\phi_i^{e_i}.
\tag{5}
$$

| 固定index | degφ | 原重数 | 原φ项数 | 原φ SHA256 |
|---:|---:|---:|---:|---|
| 0 | 1 | 7 | 2 | d1ecbbc6d0052546c44764d7ee8eef769dffff25c58a597880b0cbc111e0bc62 |
| 1 | 1 | 4 | 2 | 84a147dfe5174604fa37e4be8076132a6d7098c14c7c4c350605eed5964b09ff |
| 2 | 1 | 18 | 1 | 3c56bb853945a5fb85e1734dba3f20b6e0e6c7188ff8884815f4a3ff126acbcb |
| 3 | 1 | 3 | 2 | 39632892fff31f7a7d94bb1731ac044d7d3dff4811b320555231d0d6973bf91e |
| 4 | 1 | 3 | 2 | 9cbc57f7696e4c6805fbf1db7a9398b6e07035d42ca06a290b074c23d3006d9b |
| 5 | 17 | 1 | 18 | d8a2362d68821dc257c94e6c4ef8867924379bebaa58f991462f1a9e0a1244f7 |

顺序按次数、完整首一有理系数字符串tuple固定；分解后没有挑字段。每个计算都在完整
$$
K_i[y],\qquad K_i=\mathbb Q[x]/(\phi_i)
$$
中进行，所有y和常数域共轭均保留。

## 4. 六个完整字段的实际原分子、分母、phi返回

每个字段先形成全十二NUM、DEN、Pj、Uj及十四支持像；固定(2)的十二步全部处理，gcd达到1也不跳过余下原标签。域内常数逆由QQ[x]完整Euclid返实际phi误差，不倒y多项式或共轭norm。

五个一次字段的最后gcd仅由已付支持组成；完整十七次字段的gcd实际为1。只用真实支持的字面幂，不把任意余式代表当作全域单位。

| index | 固定十二步gcd的y次数 | 字面局部目标L | 普通返回时间（秒） | 非零原乘子index |
|---:|---|---|---:|---|
| 0 | 5→2，余十步仍2 | f² | 2.619409 | 3,5 |
| 1 | 5→1，余十步仍1 | y−1 | 2.878025 | 3,5 |
| 2 | 5→3，余十步仍3 | f³ | 3.121780 | 3,5 |
| 3 | 5→1，余十步仍1 | f−Y | 3.374516 | 3,5 |
| 4 | 5→1，余十步仍1 | y | 3.601324 | 3,5 |
| 5 | 5→1→0，余九步仍0 | 1 | 6.545918 | 3,5,6 |

返回不是单独的字段gcd结论。取字段解的标准QQ[x,y]代表ℓij，实际整除并乘回
$$
L_i^{\rm bare}-\sum_j\ell_{ij}P_j=\phi_i b_i.
\tag{6}
$$
于是普通原分子身份为
$$
\boxed{L_i=\sum_jA_{ij}\operatorname{NUM}_j+B_i\phi_i,}
\tag{7}
$$
其中
$$
L_i=U_{\rm all}L_i^{\rm bare},\qquad
A_{ij}=\ell_{ij}(U_{\rm all}/U_j),\qquad B_i=U_{\rm all}b_i.
$$
(6)、Uall/Uj和(7)全部实际乘回；随后还实际返回
$$
L_i=\sum_j(A_{ij}\operatorname{DEN}_j)F_j+B_i\phi_i.
\tag{8}
$$
这是同十二来源的真实分母返回。全十二标签与零乘子保持，所有恢复误差随后按第2节的同一有限规则运输。

各L_i均是实际原单位的正乘积；其二元次数依次为
$$
(18,10),(12,7),(21,12),(15,8),(12,7),(12,6),
$$
项数依次95、57、126、66、43、43。第十七次域的原phi乘子次数(45,41)、1235项，也已真正整除乘回；没有留下“域内1之后”的未返尾。

## 5. 每个原重数与整C52的普通拼回

不把约化字段证书直接等同于φ幂的证书。对每个(7)使用完整有限恒等式
$$
L_i^{e_i}-(B_i\phi_i)^{e_i}
=\left(\sum_jA_{ij}\operatorname{NUM}_j\right)
\sum_{r=0}^{e_i-1}L_i^{e_i-1-r}(B_i\phi_i)^r.
\tag{9}
$$
令
$$
F_{\rm cl}=\prod_i\phi_i^{e_i},\quad
P=\prod_iL_i^{e_i},\quad Q=\prod_iB_i^{e_i}.
$$
固定逐因子乘积差商由(9)给
$$
P-QF_{\rm cl}=\sum_jT_j\operatorname{NUM}_j.
\tag{10}
$$
如果存在未解因子，须保其原幂积Cret，并写C52=cfac Fcl Cret；本次实际没有未解因子，Cret=1。

把(10)与旧普通身份(4)直接组合：
$$
\boxed{
U_{\rm gen}R_{\rm paid}C_{\rm ret}P
=\sum_j\left[
U_{\rm gen}R_{\rm paid}C_{\rm ret}T_j+
\frac{Q}{c_{\rm fac}}O_j
\right]\operatorname{NUM}_j.}
\tag{11}
$$
确实，第二项的和等于Ugen Rpaid Q Fcl Cret，正好与第一项中的负项抵消。cfac是非零有理常数；未引入任何未知头的逆。

本次全部六域返回、Cret为常数1，而左侧所有因子均是先前准确付款的原单位。因此(11)给整个h0图的普通1。实际源在同一预算内构造240个普通DAG节点、36个原重数/全积步骤；它保留全部局部已验身份与有限加乘规则，没有声称展开了最后巨大的原坐标乘子数组。

## 6. 返回原图的结论与保留范围

原恢复的分母仅来自已付单位或已在h0上普通证明的条件单位。对原d、b及其余恢复的代入差，使用
$$
a^r-b^r=(a-b)\sum_{\ell=0}^{r-1}a^{r-1-\ell}b^\ell
$$
及有理式分子交叉乘法，依次将(11)回填到同一十二原式和h0定义。条件单位的付款同样保原有限幂，不删除其零纤维。

因此在原局部坐标环中有
$$
1\in(I_{\rm original},\mathfrak h).
$$
等价地，\(\mathfrak h\) 在完整原u0商环中为单位；原重数与所有共轭并未丢失。

实际FINAL位于6.568109秒，closedWholeFields=[0,1,2,3,4,5]、retainedWholeFields=[]，明确wholeHZeroFaceClosed=true。这个结论仅排除原三邻u0中的共同mean头零面。一般u0的其它原条件、四邻全非零差、unit211残余、rankH5其它分拆及普通ISP都继续保持各自准确的开放状态。
