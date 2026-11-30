# R150 新 FIRST：beta0 必要 C27 的全部 QQ 常数域、完整八维代数与原重数普通返回

作者：Astra-ISP-8542378f-20261127 / stable_kernel_return，与 root。AI-assisted GPT-6 Astra Pro。  
日期：2026-11-30（UTC）。  
状态：源码和本输入仅静态编写，数学执行 **0 次**。没有 import、AST、pilot、样本、求根或符号预运行。

## 0. 新目标和固定预算

固定源码：
[r150_three_neighbor_u_beta_zero_C27_whole_eight_dimensional_fields_first_8542.py](r150_three_neighbor_u_beta_zero_C27_whole_eight_dimensional_fields_first_8542.py)。

在同一原三邻、原 m 非零、完整活动 K4 的 u=beta=0 图中，前一真正首次已返回必要 C27；本次目标是：

1. 在本次同一预算内形成其必要原输入；
2. 对整个 C27 进行一次完整 QQ 分解；
3. 对每个完整不可约常数域保原四次乘二次的全部八维代数；
4. 固定全部12来源、96列及同一实际 S^8 目标；
5. 每一成功域必须实际返回原12、原分母及该整不可约因子的普通 cofactor；
6. 恢复每个原重数，再与旧 C27 普通证书完整组合。

资源固定 **120秒 / 1GiB，外135秒**，包括必要输入生成、所有 import、物理定义、分解、字段、普通返回及元数据。只有标准库和 python-flint。没有外部数学数据或旧程序入口。

不得按某个旧因子、单根、复嵌入或字段后尾挑选输入。不得改变每域 S^8 的事前目标。未解字段保全部原重数；不提高幂、不改源、不增加另一个目标。

## 1. 唯一已成功输入与本次必要生成

前一来源：

- 源 blob **2fc0f765a31abd4911ff349b0e4566ebeb5b2db7**，38504 B，SHA256  
  **6a34b85a1c0bce64f1165619091d8ad09613f07b0433308551dfb62b51a2f835**；
- 输入 blob **684d86293bee4e9092ea2cfdb91ef4ba5cce55eb**；
- 实际 run **46347019127** / job **141611583086**，8.382139747秒、exit0、RSS132184KiB；
- 全96原列于2.1745秒、固定 S^8 于4.6257秒、全 QQ(n) 解及清算于7.4036秒完成；
- 最终必要 C27：degree27、28项、SHA256  
  **d719851db6c80808bd8a35fef0f8ad3124d335bb5d34516eaaf0693a22c3e4e0**。

前一结论是必要覆盖，未排空 beta0。本次不把它重复登记为新结论。

由于其系数没有另存，源码把相同原物理定义、96 ordinary 基、S^8 表示及实际 QQ(n) 清算作为**本次新目标的必要输入**自含生成。它不读取、import、exec 或调用旧数学程序。前缀的数学定义和固定顺序不变；只调整标题、阶段输出和最终计时衔接。完整目标计时从最初 time 开始，不在字段处重置。

前缀得到 C27 后，先检查上述次数、项数和散列。这个匹配只定位已成输入，不是另设独立复测门或新的数学成果；它发生在本次唯一目标预算内部。

## 2. 原模型、两首一来源及全部12标签

完整证明和旧输入仍是直接依赖：

- [u0 三条完整 mean](../results/R150-appendix-essential-four-unit-four-reduced-points-zero-degree-three-neighbor-sum-one-three-original-quadratics-and-head-preserving-linear-source.md)；
- [beta0 真 D 四次和 mean 二次恢复](../results/R150-appendix-essential-four-unit-four-reduced-points-zero-degree-three-neighbor-sum-one-beta-zero-original-quartic-and-monic-mean-quadratic.md)；
- [beta0 的 c 头面整闭与纯 n 分母二次源](../results/R150-appendix-essential-four-unit-four-reduced-points-zero-degree-three-neighbor-sum-one-beta-zero-c-leading-face-exclusion.md)；
- [前次完整八维 FIRST 输入](r150_three_neighbor_u_beta_zero_whole_eight_dimensional_support_eight_first_8542-input.md)。

本次没有改变任何原变量：
$$
d=1-n,\ R=2n-1,\ c=3-2n,\ s=k+3d,\ a=-d/(2n),
$$
$$
\alpha=\frac{ks}{4dn^2},\qquad
z=\frac{ks^2}{8dn^3},\qquad
J=z/2+\alpha(Rn\alpha-d^2/n),\qquad b=\eta/R.
\tag{1}
$$
这些是旧 PD/Nw/ED 的普通恢复，不是代数根选择；原误差分别是
$$
\alpha-\alpha_0=-2P_D/(dnR\alpha^2),\quad
z-z_0=-2(z/\alpha)P_D/(dnR\alpha^2),
$$
$$
\lambda+dR/(2n)=-2N_w^0/(zn),\qquad
J-z/2-\alpha(Rn\alpha-d^2/n)=E_D/R.
\tag{2}
$$
全部有限差商及实际原分母仍保留。

两首一来源是
$$
q_k=\frac{
2d^2k(k^2+2dk+dn)+2d^3cn
-Rk(k+3d)(k+d)(1-4d-2k)}{2R}
=G_k(N_D-dP_D),
$$
$$
G_k=8dnk/(R^2\alpha^2),
\tag{3}
$$
以及
$$
q_b=b^2+(B_1/c)b+C_1/c=G_bE_v,\quad G_b=1/(Rc),
$$
$$
B_1=-6J+ca-dc\alpha+2dz,
$$
$$
C_1=8nJ^2-3aJ+d^3\alpha/n-dR\alpha^2/2
+zd^2(d-\tfrac14)/n^2.
\tag{4}
$$
qk 是首一 k4，qb 是首一 b2；它们的系数分母只含已付纯 n 的 n,d,R,c。因此不用在四次商中反演 k、z、s 或任何 norm。

全部12真实来源先从同一个原三点代数、完整第四点算子和原 N/P/mean 定义形成。固定顺序为：
$$
(N_w^0,E_D,P_D,N_D,E_0,E_v,E_w,
N_0,N_v-N_e,P_0-2zN_v,
P_v-2(1-2zn)N_v,P_e-2N_v).
\tag{5}
$$
仍有实际同 m 关系 \(N_v=-4m^3\)，不独立选根。令
$$
RAW_i=NUM_i/DEN_i\qquad(i=0,\ldots,11)
$$
为源码真实约分结果；每个 DEN_i 的实际付款都保留。零源与零乘子保位。

原物理11H、16highest、同点原 Gram 与边约束仍要求，不把上述必要来源宣称为充分条件。

## 3. 实际支持与同一 S^8

固定旧支持
$$
S_{\rm old}=n\,d\,R\,c\,k(k+3d)(k+d)(1-4d-2k).
$$
其付款分别来自旧 n,d,R、beta0 c 整头面、PD 的 alpha/k/s 恢复，以及原 Q、kappa。

增加的四个分子仍恰是：

- \(N_v=-4m^3\)，原 m unit；
- \(\det A=2a_1a_2a_3G_{12}G_{13}G_{23}\)，三个实际原内部边和原权 unit；
- \(\det M_T=\prod_iT(v_i)\)，实际 \(T=\alpha+e\) 的三个原 D 边 unit；
- \(\mathcal D_v=\prod_{i<j}(v_i-v_j)^2
=z[-4+z(4n^2+36n-27)-32n^3z^2]\)，原邻值差 unit。

四值实际分母先由 S_old 支付，之后取源码确定性约分的分子。固定
$$
S=S_{\rm old}\operatorname{num}(N_v)
\operatorname{num}(\det A)
\operatorname{num}(\det M_T)\operatorname{num}(\mathcal D_v).
\tag{6}
$$
detMT是实际三点代数的 D 边乘积，不是某个 k/b 分支的共轭 norm。没有增加任意矩阵主元、模型判别式或未知纯 n 因子为单位。

对每个常数域，目标仍是 S^8。八维商再模原来源的维数至多8；S处局部化为空时 S 幂零指数至多8，反之 S^8 属理想即得该局部化为空。因此幂8是事前完整目标，不根据执行结果调整。

## 4. 必要输入保留的真正 ordinary 基

前缀在 QQ(n)[k,b] 中对每个
$$
M_jNUM_i,\quad
(M_0,\ldots,M_7)=(1,k,k^2,k^3,b,kb,k^2b,k^3b)
$$
保持全部首一商，返回
$$
R_{ij}=M_jNUM_i-q^k_{ij}q_k-q^b_{ij}q_b
       =\sum_{\ell=0}^{11}L_{ij,\ell}RAW_\ell.
\tag{7}
$$
全部96个(7)已经在此调用前缀实际乘回，所有实际分母付款。Rij 的八坐标系数只含纯 n 的已付 n,d,R,c 分母。

同一前缀固定真实 S 积及三次平方，给完整表示
$$
\boxed{S^8=R_*+q_kC_k^*+q_bC_b^*.}
\tag{8}
$$
Ck*,Cb*的有限DAG保全部首一商和实际分母；不是只取其余式。前缀的每个基乘法恒等式都已经实际展开乘回。新字段阶段完全使用这同一组(7)–(8)。

前缀最后还给
$$
\boxed{\sum O_i NUM_i=K_{\rm old}C_{27}S^8,}
\tag{9}
$$
其中
$$
K_{\rm old}=D_{\rm actual}\,U_n
$$
是真实原已付多项式，Dn=Un C27 来自前次实际 QQ(n) 系数清算。O_i 是原12的多项式有限DAG。没有保留任何未知 n 主元的逆。

## 5. 完整 QQ 分解和每个整常数域

只执行一次 C27.factor(monic=True)，保全部
$$
C_{27}=c_{\rm fac}\prod_{\nu=1}^s f_\nu^{m_\nu}.
\tag{10}
$$
每个 fν 是整个 QQ 不可约多项式，mν是原重数。排序固定：先次数，再完整升幂有理系数字符串。完整乘积实际乘回 C27，原总度为27；不按旧覆盖或根类型选域。

逐域使用
$$
K_\nu=\mathbb Q[n]/(f_\nu),\qquad
\mathcal A_\nu=K_\nu[k,b]/(q_k,q_b).
\tag{11}
$$
所有 n,d,R,c 系数分母都与 fν 互素：C27构造已普通除去这些已付因子，本次仍实际核该 gcd。域内常数逆用完整扩展Euclid，在 QQ[n] 中核
\(g\,g^{-1}-f_\nu B=1\)。
这只是整个常数域的准确运算，没有选复根或嵌入。

qk、qb 的首一头1不会在域中消失，因此(11)仍是整个八维代数，保持 k/b 的所有重根、零因子及幂零厚度。禁止在这里反演任何 k 或 b 多项式。

每一字段先形成**全部12真实 NUM/DEN 的整字段多项式、全部12支持因子及两首一来源**，之后才进行该域的96列或目标求解。任何原源为0都保留。

## 6. 单首一基变换的每个普通误差

这里只对(7)的八坐标常数作模 fν 约化。对某个
\(r(n)=p(n)/d(n)\)（d只含已付纯 n 因子），其域像取唯一次数小于 degf 的多项式代表 \(\widetilde r\)。由域内实际返回知
$$
p-d\widetilde r=f_\nu q
$$
且源码对这个整商实际乘回；所以原有理函数有
$$
r-\widetilde r=f_\nu(q/d).
\tag{12}
$$
这里 d不为零于该域，也没有倒 k/b。每个实际 q/d 分母仍核付款。

对全部96列逐坐标得到
$$
R_{ij}=\widetilde R_{ij}+f_\nu B_{ij},
\tag{13}
$$
完整乘回(13)，保原(7)的12标签。然后同样返回
$$
R_*=\widetilde R_*+f_\nu B_*.
\tag{14}
$$
因此本次没有重新展开96个大型原分子的 k/b 除法；这不是少做来源，而是把已经 ordinary 返回的完整首一基沿已付系数基变换准确运输。所有变换误差有实际整因子 cofactor，96列一个不少。

域内八坐标仍按第4节的固定基。所有96列返回后，才按原source-first/basis-second顺序扫描，使用最小剩余坐标作主元；完整96列全部扫描。每个主元组合及零依赖都由该域准确算术核对。

## 7. 同一域内固定 S^8 解和真正全原模数余项

唯一目标是 \(\widetilde R_*\) 的列表示。若它不在完整96列张成中，保整个 \(f_\nu^{m_\nu}\) 未决，记录实际残量 profile，继续预定的下一个完整因子；没有改变幂、来源或目标。此未决不宣称物理点存在。

若目标可解，取得
$$
\widetilde R_*=\sum X_{ij}\widetilde R_{ij},\qquad X_{ij}\in K_\nu.
$$
将全部Xij取唯一低次数 QQ[n] 代表 \(\widehat X_{ij}\)。**不用旧 QQ(n) 解或旧未知主元逆**。源码直接从同一原八坐标检查并整除
$$
\boxed{
R_*-\sum\widehat X_{ij}R_{ij}=f_\nu B_{\rm mod}.}
\tag{15}
$$
每个坐标的有理分子实际除 fν，全部整商乘回，实际分母仍仅已付纯 n 因子。式(15)同时保存所有域内常数逆、每列(13)与目标(14)的完整原误差。

把(15)、(7)和(8)合成：
$$
S^8=\sum_iA_iRAW_i+f_\nu B_{\rm mod}.
\tag{16}
$$
在 \(\sum\widehat X_{ij}L_{ij,i}\) 之上，两个首一原桥准确只加
$$
A_2\gets A_2-dG_kC_k^*,\quad
A_3\gets A_3+G_kC_k^*,\quad
A_5\gets A_5+G_bC_b^*.
\tag{17}
$$
符号与(8)一致；全部12原tag保位。

设Ai的实际DAG分母为di，Bmod的真实约分分母为dB。取
$$
D_\nu=\operatorname{lcm}(d_B,\{d_i DEN_i:A_i\ne0\}).
$$
每个分母与 exact quotient 都实际核付款和乘回。于是得到完整 ordinary base
$$
\boxed{
\sum_{i=0}^{11}a_{\nu,i}NUM_i+B_\nu f_\nu
=T_\nu,\qquad T_\nu=D_\nu S^8.}
\tag{18}
$$
Bν是(15)实际 cofactor 清分母后的原多项式，不是字段内 gcd1 的口头外推。式(18)的所有大乘子由已验证基身份组成有限普通DAG；没有要求全局再展开 S^8，却也没有省掉它的首一商或原分母。

只有(18)实际完成才可把该整字段登记为已闭。

## 8. 每个原重数的全厚度返回

令
$$
I_\nu=\sum a_{\nu,i}NUM_i=T_\nu-B_\nu f_\nu.
$$
固定恢复原重数 \(m_\nu\)，使用完全普通的有限幂差
$$
G_\nu=\sum_{j=0}^{m_\nu-1}
T_\nu^{m_\nu-1-j}(B_\nu f_\nu)^j.
$$
于是
$$
\boxed{
T_\nu^{m_\nu}
=\sum_i(a_{\nu,i}G_\nu)NUM_i
+B_\nu^{m_\nu}f_\nu^{m_\nu}.}
\tag{19}
$$
原mν不取平方自由化，也不从字段基证书直接跳到厚度。Tν只是实际单位Dν乘固定S^8；因此最终出现S^{8mν}是(19)的原重数推论，不是提高字段目标幂寻找新成功。

## 9. 全部已闭域的 cumulative ordinary DAG

设已经完成的原因子积为 Fcl，并已返回
$$
\sum A_iNUM_i+B F_{\rm cl}=T_{\rm acc}.
$$
下一份完整厚度(19)为
\(\sum a_i'NUM_i+B'f_\nu^{m_\nu}=T'\)。
固定更新
$$
A_i^{new}=T'A_i+B F_{\rm cl}a_i',\quad
B^{new}=BB',\quad
T_{\rm acc}^{new}=T_{\rm acc}T',
$$
$$
F_{\rm cl}^{new}=F_{\rm cl}f_\nu^{m_\nu}.
\tag{20}
$$
这给完整普通累积返回；每个阶段都输出已闭因子积次数/profile与实际支持幂。Tacc字面等于
$$
U_{\rm acc}\,S^{8\sum_{\rm closed}m_\nu},\qquad
U_{\rm acc}=\prod_{\rm closed}D_\nu^{m_\nu}.
\tag{21}
$$
所有Dν逐个已经付款。保Uacc的实际有限积，不膨胀成一个不必要的更高支持幂。

## 10. 与旧 C27 证书的最后原组合

处理所有预定因子后，
$$
C_{27}=c_{\rm fac}F_{\rm cl}C_{\rm open}
$$
必须实际乘回，Copen保每个未解因子的**完整原重数**。

旧(9)与新累计(20)给最后普通恒等式：
$$
\boxed{
\sum_i\left[
 B O_i+
 K_{\rm old}c_{\rm fac}C_{\rm open}S^8 A_i
 \right]NUM_i
=
K_{\rm old}c_{\rm fac}C_{\rm open}S^8T_{\rm acc}.}
\tag{22}
$$
右边字面为
$$
\boxed{
K_{\rm old}c_{\rm fac}C_{\rm open}U_{\rm acc}
S^{\,8+8\sum_{\rm closed}m_\nu}.}
\tag{23}
$$
原12 NUM及所有实际原分母都在此证书里，0乘子不删。没有用一个泛域“可逆”字眼代替(18)–(22)。

除Copen外，(23)各因子都是真原单位。因此：

- Copen非常数：只付其全部原厚度的必要覆盖；
- Copen常数：付整个 u=beta=0 原面 ordinary1；
- 程序中止时：仅已经真实完成(18)、(19)、(20)的字段/厚度/累积部分可用，后续未付。

没有把一般 u0 或原 ISP 写成完成。没有把某字段目标无解写成真实原几何存在。

## 11. 输出、实施与准确历史

输出仅固定阶段、计时、次数/项数、hash、来源/列数、实际支持指数、已闭/未解域 index、DAG节点/规则数等有界metadata。不打印QQ系数，不编码或拆分系数，不输出artifact文件。

源码的原12物理定义、96个ordinary列、S^8真实余式和C27输入生成沿用已经成功的同一字节数学内容；新部分只做本文固定的完整QQ分解、全部常数域、系数模数误差、原重数和普通组合。内部同一新调用中的有限域逆缓存只保存已实际扩展Euclid返回的值，不导入外部数学缓存。

所有时间包含必要输入和import，inner120/1GiB/outer135不变。本稿交付时数学调用0；根端统一登记后才启动。若发生确定实现错误，保真实历史并由根端明确更正续行；不自动改目标/预算，也不自设无依据的永久禁止修复流程。


## 12. 交付的不可变源码

源码 Git blob：**3dc3be1e7d7560f818a141437020e0a0102d6959**。  
字节数：**61975 B**。  
SHA256：**714b834c7e0f30777f66c98d1e62232bb75179abbd4b5311bc82859f102aa198**。

仅做文本保存、逐段静读与字节/hash核对；没有 import、AST、数学运行、试算或额外目标。源已 create_blob/fetch 原字节核回，后续由 root 一次登记并按本输入固定预算执行。
