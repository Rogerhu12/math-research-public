# R150：完整活动 K4 的整个 u=beta=0 原面普通排除

日期：2026-11-30 UTC。会话 Astra-ISP-8542378f-20261127。AI-assisted GPT-6 Astra Pro。

## 1. 已完成结论

在原三邻、原 m 非零、完整活动 K4 的已刊同点物理图中，

$$
\boxed{1\in(I_{\rm original},u,\beta)}
\tag{1}
$$

成立。结论排除整个 u=beta=0 面，包含原四次乘二次呈示中的全部根、零因子和幂零厚度。这里没有把它扩大为一般 u0 全闭，也没有改变其它 K4 支撑或外均值分支的状态。

证明使用事前登记的唯一新 C27 完整常数域目标。原全部十二来源、96 列、实际分母和首一商项都返回；不是只从一个泛域秩或某个特征值的数值计算推出。

## 2. 不可变输入和真实执行回执

- [本次完整输入](../notes/r150_three_neighbor_u_beta_zero_C27_whole_eight_dimensional_fields_first_8542-input.md)；
- [本次自含源码](../notes/r150_three_neighbor_u_beta_zero_C27_whole_eight_dimensional_fields_first_8542.py)；
- [先前普通 C27 必要覆盖](../notes/2026-11-30-three-neighbor-u-beta-zero-whole-eight-first-ordinary-C27-8542.md)；
- [本次实际精简 metadata](../notes/2026-11-30-u-beta-zero-C27-whole-eight-fields-first-actual-8542-metadata.json)。

登记 **3930** 已推 main
**7a5eb5fa26ae1e494675e92c716c0a8e5ee91688**。

源码 blob **3dc3be1e7d7560f818a141437020e0a0102d6959**，61,975 B，
SHA256 **714b834c7e0f30777f66c98d1e62232bb75179abbd4b5311bc82859f102aa198**。
输入 blob **d099712d4ac9796d03d4f360a52232740debd0f7**，15,149 B，
SHA256 **c157f265ad7ce8c7df9153e13868dc8ac355c4cb9021ed9efb290b156dfb2d8c**。

唯一 invocation：
ISP-8542-20261130-u-beta-zero-C27-whole-eight-fields-3930-first。

真实 run **46350890111** / job **141623909822** / attempt **1**。
执行始 **2026-11-30 04:04:24.845911 UTC**，
终 **04:04:46.255484 UTC**，
elapsed **21.409419291 秒**，exit **0**，
peak RSS **198,620 KiB**，stderr **0 B**。
Python **3.12.14**，python-flint **0.9.0**。

固定预算仍为 **120 秒 / 1 GiB，外层 135 秒**。全部导入、旧 C27 的必要输入生成、新完整因式分解、整字段基变换、固定目标和普通组合均在同一最初时钟内。没有 AST/import 数学预跑、pilot、改幂、改列序、选字段或失败后尾。

发布 runner 于 **04:04:14.124163 UTC** 实际 partial pull 读
**e2a12ca6613b75578a4cfdbcbfac2996271cf3c4**。执行前于
**04:04:24.671515 UTC** 再实际 pull 读
**7a5eb5fa26ae1e494675e92c716c0a8e5ee91688**。
两次根 README 与本题 README 无差异。数学源码读取已登记的上述不可变提交。

stdout 只有有界阶段/profile，共 **21,839 B**，SHA256
**58c083d38e380bae53352beb9bc9fb259f1dff6221c9ce2bfb028715991c5664**。
execution.json **1,089 B**，SHA256
**7939af0bc693ec9046f7b7f1125af978d71d5d87d0cc8634d9da28f185c1ee03**。
仓库只保存源、输入、run/SHA、精简 metadata 和本证；没有持久化大系数或编码 payload。

## 3. 完整原来源、首一呈示及同一个支持

原参数与已付单位按本次输入保留：

$$
d=1-n,\quad R=2n-1,\quad c=3-2n,\quad s=k+3d,
$$

$$
\alpha=\frac{ks}{4dn^2},\qquad
z=\frac{ks^2}{8dn^3},\qquad
J=z/2+\alpha(Rn\alpha-d^2/n).
\tag{2}
$$

原 Nw、ED、PD 的全部恢复误差都有准确原标签。c 的付款只来自此前完整 beta0/c0 普通排除；没有把 c 或单独 alpha 移到其它图。

两个真实首一来源为

$$
q_k=G_k(N_D-dP_D),\qquad
G_k=\frac{8dnk}{R^2\alpha^2},
$$

$$
q_b=G_bE_v,\qquad G_b=\frac1{Rc}.
\tag{3}
$$

qk 为首一 k 四次，qb 为首一 b 二次；其系数分母仅含已付纯 n 的 n,d,R,c。完整代数

$$
\mathcal A=\mathbf Q(n)[k,b]/(q_k,q_b)
\tag{4}
$$

有固定八基

$$
1,\ k,\ k^2,\ k^3,\ b,\ kb,\ k^2b,\ k^3b.
\tag{5}
$$

它是整个自由八维呈示，不是一个已选 k/b 根。

十二原来源固定为

$$
N_w^0,E_D,P_D,N_D,E_0,E_v,E_w,
N_0,N_v-N_e,P_0-2zN_v,
P_v-2(1-2zn)N_v,P_e-2N_v.
\tag{6}
$$

它们从同一个真实四点模型及完整 N/P/mean 形成，并保同一个 m 的
\(N_v=-4m^3\) 来源。记实际约分后
\(RAW_i=NUM_i/DEN_i\)；零源与零乘子均保位。

固定 S 是八个原因子

$$
n,d,R,c,k,k+3d,k+d,1-4d-2k
$$

与四个真实物理量分子的乘积：Nv、实际活动矩阵 detA、三个原 D 边的乘积 detMT、原邻值差平方积 discv。每个实际分母已经普通付款。detMT 是原三点活动代数的真实边乘积，没有反某个 k/b 分支的未知共轭 norm。

每个字段的目标事前固定为 **S^8**，未在结果后改幂。八次来自八维完整代数的长度界，并非只看约化根后猜一个幂零指数。

## 4. 已成 C27 的必要普通输入

本次同预算内生成全部 12×8=96 列。对每个原 NUMi 的基乘子 Mj，先实际返回完整首一商：

$$
R_{ij}=M_jNUM_i-q^k_{ij}q_k-q^b_{ij}q_b
      =\sum_{\ell=0}^{11}L_{ij,\ell}RAW_\ell.
\tag{7}
$$

2.203472 秒，全部 96 个普通原身份完成。固定 S 的积及三次平方保全部商项，在 4.705211 秒形成

$$
S^8=R_*+q_kC_k^*+q_bC_b^*.
\tag{8}
$$

原定义最后保先前已成功的必要证书

$$
\boxed{\sum_i O_iNUM_i=K_{\rm old}C_{27}S^8,}
\tag{9}
$$

Kold 为实际旧单位，全部 QQ(n) 未付头已清进 C27。
C27 是 27 次、28 项，SHA256
**d719851db6c80808bd8a35fef0f8ad3124d335bb5d34516eaaf0693a22c3e4e0**。

此完整已知定义于 8.525486 秒匹配并接到新目标。它只作为本次完整常数域目标的必要参数，不另记为重复的新结论。

## 5. 全部 QQ 因子与 96 列的完整模数返回

8.526047 秒，完整 QQ 分解及原总度乘回返回：只有一个首一不可约因子 f，次数 **27**、原重数 **1**，

$$
C_{27}=c_{\rm fac}f,\qquad c_{\rm fac}\in\mathbf Q^\times.
\tag{10}
$$

其规范 profile 即上列 C27 profile；未选择复根或嵌入。

在完整常数域

$$
K_f=\mathbf Q[n]/(f)
$$

中，两个首一头仍为 1，故 \(K_f[k,b]/(q_k,q_b)\) 仍是完整八维代数。没有反 k、b 或任何 k/b 多项式。

8.549879 秒，该域的十二实际分子、十二实际分母、全部支持与首一源先形成。随后逐个处理 (7) 的八个坐标。若某个原坐标为 \(r=p/d\)，其准确域像提升为低次 \(\widetilde r\)，则程序实际整除并乘回

$$
p-d\widetilde r=fq,\qquad
r-\widetilde r=f(q/d).
\tag{11}
$$

这里 d 只含已付纯 n 因子，和 f 互素。完整域逆的实际误差没有遗失。

17.738400 秒，全部 **96** 列及固定目标的 (11) 返回完成。96 列 profile 的总 hash 为
**ec11273abc87eb20bed5a90fce95c1d73b0e65a75b3cf9f0a7029fc56e9a5ef9**。
全八目标坐标均保留，目标的规范 hash 为
**970b4e6b051a1b42ee4c113e747f21bf57618b39401c9495de67a0a0557dbfeb**。

然后按已登记的原 source-first、basis-second 顺序扫描完整 96 列，得到秩 **8**。该字段中固定 S^8 的表示实际用列
**32,33,34,35,36,37,38,48**；没有拿先前 QQ(n) 的未知主元逆当作本字段解。

## 6. 十二原式加 f 的真正普通基证书

把域内解系数取低于 27 次的完整 QQ[n] 代表 \(\widehat X_{ij}\)。程序直接从原八坐标计算

$$
\boxed{
R_*-\sum_{ij}\widehat X_{ij}R_{ij}=f B_{\rm mod}.
}
\tag{12}
$$

每个坐标分子的实际 f 整商均回乘，实际分母仍有原付款。
结合 (7)、(8)，首一桥 (3) 对原标签的修正准确为

$$
A_2\gets A_2-dG_kC_k^*,\qquad
A_3\gets A_3+G_kC_k^*,\qquad
A_5\gets A_5+G_bC_b^*.
\tag{13}
$$

其余原标签和所有零项保持。取所有这些真实分母与 DENi 的实际 LCM \(D_f\)，只作正乘和实际整除，得到

$$
\boxed{\sum_{i=0}^{11}a_iNUM_i+Bf=D_fS^8.}
\tag{14}
$$

20.361397 秒，(14) 完整返回。实际 \(D_f\) 的各变量次数（按 n,k,b）为
**(407,3,0)**，总次 **408**、**1,089 项**，SHA256
**024d8a653a53bef7d830061903dc7775eff51fa3d8b3aea5c712feec880006d4**。
实际模数乘子 B 的各变量次数（按 n,k,b）为 **(812,6,1)**，总次 **814**、**9,652 项**，SHA256
**ee7cf407975cfb6e7bdb4c98737fa35a1cca1e3c540ebf4619a1be29d8705612**。

Df 是实际付款的分母 LCM，不是未明来源的字段 norm。B 是 (12) 的真正模数误差清分母后所得，不能由“rank8”一词替代。

## 7. 原重数及与旧 C27 的完整普通组合

本次完整因子原重数为 1，源码按该准确重数执行有限差幂和闭积递推。没有去掉一个未知高重因子的厚度，也没有重新选择更高的字段目标。

(9)、(10)、(14) 直接给

$$
\begin{aligned}
&\sum_i\left[
BO_i+K_{\rm old}c_{\rm fac}S^8a_i
\right]NUM_i\\
&\quad =
BK_{\rm old}c_{\rm fac}fS^8+
K_{\rm old}c_{\rm fac}S^8(D_fS^8-Bf)\\
&\quad =
\boxed{K_{\rm old}c_{\rm fac}D_fS^{16}.}
\end{aligned}
\tag{15}
$$

所以 (15) 左端属于普通十二原分子理想，右端是实际原单位。最终幂 **16** 正是旧 S^8 与新一次原重数 S^8 的乘积，没有把新字段目标从 8 改到 16 搜索成功。

Kold 的实际 profile 为各变量次数（按 n,k,b） **(793,3,0)**、总次 **794**、**2,136 项**，SHA256
**1212c34b86e25cac849dbbcbbc3dd3c3f22d1d37926241208c50dd846038362c**。
所有 NUMi=DENi RAWi 的实际分母、原 Nw/ED/PD 恢复误差、同 m 原来源及完整首一商项都保在这条证书中。

最终全普通 DAG 为 **599 节点 / 21 条身份规则**，规范 SHA256

**55291f524ab99b5a6e914cb48994ea3055332901c07cdb76867c4abdfdeb2bbc**。

原 96 列、基乘法和全部 (11)–(12) 的局部多项式恒等式确实实际展开回乘；固定 S^8、最终原乘子与 (15) 由这些已返回身份和显示有限乘积 DAG 组合。这里没有再展开巨大全局 S^16 或最终乘子，也未声称做过那种额外展开。

## 8. 完成边界

21.312814 秒 FINAL 返回：

- 全部 QQ 因子 **1/1**，原重数 **1**，整字段关闭 **1**；
- 未解字段 **0**，余 Copen 为非零常数；
- 全 **12** 原来源、**96** 列和 **8** 维 k/b 全代数保持；
- 真实原分母、模数余商和普通全局组合完成；
- 最终实际支持幂 **16**，没有改变每域固定 S^8 目标。

因此 (1) 整面关闭。一般 u0 的 h/B0 图、非零 alpha/beta、其它原权层、真实物理位置、外均值余分拆和普通 Hilbert ISP 仍按已有 open 继续；本篇只将已实际完成的 beta0 结论从必要覆盖升级为完整普通排除。
