# R150 FIRST：C37 全 QQ 常数域、十五原式、固定 S⁸ 与全部原重数的 ordinary 返回

作者：Astra-ISP-8542378f-20261127 / stable_kernel_return，与 root。AI-assisted GPT-6 Astra Pro。  
日期：2026-11-30（UTC）。  
交付状态：**本新目标数学调用 0 次**。仅静态写源、输入、文本散列及 Git blob；未 import、AST、pilot、样本或数学预执行。

## 0. 新目标、准确已成输入与预算

固定源码：

[r150_unit_four_plus_one_C37_all_fields_fifteen_sources_fixed_support_eight_first_8542.py](r150_unit_four_plus_one_C37_all_fields_fifteen_sources_fixed_support_eight_first_8542.py)。

源码 blob **716b510101a05b2673baeaab87d35648fc1484b2**，**55071B / 1532 行**，SHA256：
$$
\texttt{c81c9a880ea7afa6c352f3db335f9fbea86e0385662fea9e4c1f4a4bcd36cda3}.
$$

本次新目标是：对已返回必要多项式 C37 作**一次完整 QQ 分解**，逐个完整常数域处理全部十五原分子、实际分母、所有 z 根及原重数，最后普通合并回原理想。不是重复原 QQ(x)[z] 必要覆盖入口，也不是继续任何被冻结的 C51/C65 字段尾。

原 necessary-C37 首次已真实完成，且仅为必要覆盖：

- 登记 3960，run **46361249643** / job **141656667400** / attempt 1；
- 2026-11-30 05:41:28.286660–05:41:28.651714 UTC；
- **0.364895400 秒 / exit 0 / RSS 42224 KiB**；
- 原源码 blob **1e78ceff7b64bee5b18e2c98b4aec17b8ebdeb62**；
- 原 input blob **60ab7b102429c8401d5d0cb6d08b77f3e648f8c5**；
- 实际 metadata blob **6d1ac9a243d06d5c617496ce40d4ca194c91fae5**；
- stdout 29705B，SHA256 **a60a2acace277c1ac50864fb776ed03e42b70fc22345ecc924c9a4093a27be7c**；
- 已成正式必要覆盖稿 blob **38c2e24b3fe4b9b00431d4808cb3b754c051560b**：
  [全十五原必要 C37 普通覆盖](../results/R150-appendix-essential-four-unit-four-plus-one-rank-five-all-fifteen-original-necessary-C37-ordinary-cover.md)。

原成功输入实际给出
$$
\sum_{i=0}^{14}O_i n_i=K_{\rm old}(x)\,C_{37}(x)\,S^5,
\qquad S=z\,\operatorname{num}(\mathcal H).
\tag{0.1}
$$
其中未剥的纯 x 清算 D_X 次数 95 / 66 项，K_old 次数 58 / 29 项，C37 次数 37 / 38 项。对应 SHA256 依次是
$$
\begin{aligned}
D_X:\;&\texttt{86277448a46707c79b8d351664259edc2e945f2de2bac9ce6428969793281372},\\
K_{\rm old}:\;&\texttt{94c1909b6ac48a33204805da4a3675d4eee94b4bfd95fbfe84237a18fc06b5c1},\\
C_{37}:\;&\texttt{cfaba8015d0a1caf4cc6f4fa6def252c9ed1ac257cfa8906905bce3d2dd35bab}.
\end{aligned}
\tag{0.2}
$$
全部十五标签已实际返回；非零原乘子仅 EB、E2。**这不等于 C37 的任一因子已排空。**

新源码从旧源码的 from flint import 行到其结尾保留完整数学前缀的原字节；只把顶端文档、全局 START/输出阶段说明改为本次新目标，新字段部分追加其后。该成功前缀是本次全部常数域所必需的自含输入生成，与新字段共享**同一个 120 秒绝对 deadline**。它不单独启动、不调用旧文件入口，也不登记成另一条新成果。输入生成后，(0.1) 展开实际返回及 (0.2) 三个 profile 身份均核对。

资源固定 **120 秒 / 1 GiB / 外 135 秒**，包括所有 import、完整物理定义、必要输入生成、完整分解、全部字段、ordinary base、原重数和全积。time import 后立即计时；deadline 不重置。依赖标准库与 python-flint，程序不读外部数学数据。

每个完整常数域的新唯一事前目标固定为
$$
\boxed{S^8\in(n_0,\ldots,n_{14})\subset K[z],
\qquad K=\mathbb Q[x]/(f).}
\tag{0.3}
$$
**不是旧 S⁵ 目标**：EB 在特殊域上可能降阶甚至全零；本次只用全部非零实际原分子最高 z 次数 8，且在本程序内从原定义核对该真实界。没有临时选择更高幂、支持、原来源或参数根。

整个 Hline0 已由独立 3959 定理普通排除，main **3976cb97382fd10f9680ceb70db12b48f6fa526b**。本程序只处理 Hline 非零模型；最后如全字段闭合，可由 root 与该独立闭面普通证书合并。它不执行头零九维入口，也不把其中专用的 7x−4 单位迁来。

## 1. 同一个已完成的原恢复与可用单位

直接依赖：

- [原4+1配对与完整mean/P/N](../results/R150-appendix-essential-four-unit-four-plus-one-rank-five-base-pairing-mean-and-half-root-units.md)，blob **7fe86788180ad10ff36db5a6dafe1a14afdb38f5**；
- [整个q0原排除](../results/R150-appendix-essential-four-unit-four-plus-one-rank-five-entire-q-zero-original-exclusion.md)，blob **de6433c3a5e2dbc1493b7f6732651cb6115018dc**；
- [整个p0原排除](../results/R150-appendix-essential-four-unit-four-plus-one-rank-five-entire-p-zero-original-exclusion.md)，blob **d54a2463d86f0d5f70fb55c408776b718b6c73cd**；
- [同七原式完整三参数恢复](../results/R150-appendix-essential-four-unit-four-plus-one-rank-five-seven-original-sources-complete-three-parameter-recovery.md)，发表copy blob **a4ed3a7b76cb0accfdb234ecbd1170a56ec3a20c**；
- [真N1线性来源与完整EB首一三次](../results/R150-appendix-essential-four-unit-four-plus-one-rank-five-original-first-N-linear-source-and-single-mean-monic-cubic.md)，blob **a827258be15b32503976392cc31c7ace6494970d**；
- [整个N1头零面ordinary排除](../results/R150-appendix-essential-four-unit-four-plus-one-rank-five-entire-N1-leading-zero-original-ordinary-exclusion.md)，blob **3ae38b6a33dc60ff2e9f5a1b1653bb81e9aa0ccc**，仅作为已成独立闭面，不作为本程序额外求解来源。

七个已用原式为P0、P1、N0、E0、P2、E1、P3。其完整三角误差和实际单位分母已经给出，不作点集恢复。

令
$$
b=\frac{2x^3}{3x-1},\quad a=1-b,\quad Q=x-b,\quad
A=\frac{x^2(2x-1)}{3x-1},\quad H=x/A,\quad g=xH,
$$
$$
K_0=\frac{x(7x^2+1)}{3x-1},\qquad
K_2=\frac{4g^2-5g-5}{A},\qquad K=K_0-K_2z.
\tag{3}
$$
旧单位为\(\kappa,u,p,q,x,3x-1,2x-1,x-1\)，从而A、z为单位。a、w、\(7x-4\)、任意后来的纯x首项均不新增付款。

同原N1为
$$
\boxed{N_1=\mathcal H w-zK.}
\tag{4}
$$
因此本图恢复
$$
w_*(x,z)=zK/\mathcal H,\qquad
\boxed{w-w_*=\frac{N_1}{\mathcal H}.}
\tag{5}
$$
只在声明的Hline单位图使用(5)。不从Hline0中的特殊J3、z*或7x−4付款向本图外推。

实际物理分母支持是
$$
\boxed{x(x-1)(2x-1)(3x-1)\,z\,\operatorname{num}(\mathcal H).}
\tag{6}
$$
每个实际分母须与(6)逐次gcd、实际整除及乘回；最后只剩非零常数才接受。特别QQ(x)求解分母不调用此付款函数冒充物理单位，另作第7节清算。

## 2. 原尺度与完整五行，保所有物理乘法

令
$$
z=\kappa^2p^3/u^3,\qquad w=\kappa p u_1/u^2,\qquad
\lambda=\kappa p/u.
$$
同一原单位变换是\(\epsilon=\lambda e\)、\(\Gamma^\sharp(\xi)=\Gamma(\lambda\xi)/u\)，故
$$
\tau(f_A,f_B)=a f_0+z^{-1}f_3+b f_B.
$$
不选p或λ的根。

在QQ(x,z)中先用(5)，然后完整定义
$$
R_c=2H^2-\frac1{2A},\quad
D=\frac x2-\frac H2w+z\frac H A(2g-\tfrac32),
$$
$$
\Phi=Q+xD+w-zR_c,\quad L=xw-2Hz,
$$
$$
C=a+(H-1)Q+2Hw-\frac{4H}{A}(g-1)z,
$$
$$
U=\frac{1-C}{x}
-\frac{2b(1+x-D)w+(4\Phi-4x-2b)L}{4xz},
$$
$$
M=xU+C,\quad T=M-a-bU,\quad
V=2[Q(b+D)+w-zR_c],\quad J=2\Phi-ax-bD,\quad
\mathcal R=Qw/z-2H,
\tag{7}
$$
$$
\begin{aligned}
\mathcal K={}&
\frac3z\{A(J-Q)+b(\tfrac12-x)(D-a-Q)
 +(2xL-bw)(M-1)\\
&\qquad+b[(1-x)w-L](U-1)-xQ^2-QL\}\\
&+\frac{L^3-\tfrac32bLw^2+\tfrac12bw^3}{z^2}
-3x\mathcal R+6M-10,\qquad
\mathcal S=-\mathcal K/(6x).
\end{aligned}
\tag{8}
$$
M−1、J−Q及常数−10都保真实P3恢复的原值。

完整局部代数始终为e4=0的整个四重块乘一个单点，行是
$$
\begin{aligned}
T_0&=(ze^2+zQe^3,1),\\
T_1&=(-2ze-zQe^2+z^2\mathcal R e^3,w),\\
T_2&=(z-zQe+z^2\mathcal S e^2+z^2T e^3,zU),\\
T_3&=(zQ+z^2\mathcal R e+z^2T e^2+z^2V e^3,z(D-a)),\\
T_B&=(1+we+zUe^2+z(D-a)e^3,0).
\end{aligned}
\tag{9}
$$
原算子由同五行给出：
$$
\mathsf DZ=a z_0T_0+
z^{-1}(z_0T_3+z_1T_2+z_2T_1+z_3T_0)+b z_BT_B.
$$
令d=𝒟1，完整
$$
e_0=aT_0^2+2z^{-1}T_0T_3+2z^{-1}T_1T_2+bT_B^2,\qquad
E=e_0-2\mathsf Dd-2d^2+4\Phi d.
\tag{10}
$$
必须真实付\(d=(x,L,zM,zJ;D)\)、\(\tau d=2\Phi\)。

## 3. 十五真原值先形成，不用余头替原来源

使用原有限乘法
$$
P(Z)=\frac12\tau Z^3-\frac32\tau Z\,\tau Z^2+(\tau Z)^3,
$$
$$
N(Z)=\frac12\tau[(d-\Phi)Z^2]
-(\tau Z)\tau(dZ)+\Phi(\tau Z)^2+\frac14\tau(Z\mathsf DZ).
\tag{11}
$$
Γ的0至3次实际列为T0、T1、T2、T3，源码先完整卷积得到Γ²、Γ³及所有Pj/Nj。Nj不是N(Tj)。

固定顺序：
$$
\boxed{
P_0,P_1,N_0,E_0,P_2,E_1,P_3,N_1,
E_B,E_2,E_3,N_2,N_3,P(T_B),N(T_B).}
\tag{12}
$$
全部十五值先形成，逐个保存实际约分
$$
R_i=n_i/d_i,\qquad n_i,d_i\in\mathbb Q[x,z].
$$
全部actualDEN通过(6)；随后才核前七值以及真N1在同恢复中恰零。零值仍保相应原标签。

同尺度运输为\(P_j^\sharp=\lambda^jP_j/u^3\)、\(N_j^\sharp=\lambda^jN_j/u^3\)、\(E_j^\sharp=\lambda^jE_j/u^2\)，B点相应除u³或u²。因此所有真原来源都只乘已有单位，不另改物理点或trace。


## 4. 完整已成功前缀与实际八次界

前缀由本稿第 1–3 节全部原定义形成十五个实际值
$$
R_i=n_i/d_i,\qquad n_i,d_i\in\mathbb Q[x,z].
$$
真实次序始终是
$$
\boxed{
P_0,P_1,N_0,E_0,P_2,E_1,P_3,N_1,
E_B,E_2,E_3,N_2,N_3,P(T_B),N(T_B).}
\tag{22}
$$
前八个值在七源加真 N1 恢复后为零，但保留全部标签。

原必要前缀使用真实 EB 五次源、固定 S⁵ 和 QQ(x)[z] 带十五标签 Euclid，实际清其所有系数分母，再仅剥
$$
x(x-1)(2x-1)(3x-1)
$$
的已付因子。这正是 (0.1)，在新输入中按原字节构造，既不换原源也不换原目标。

实际成功 metadata 的全部原分子 z 次数为
$$
\boxed{(-1,-1,-1,-1,-1,-1,-1,-1,\,5,6,6,6,8,7,7).}
\tag{23}
$$
新源码在字段开始前直接从实际 NUM 核 (23)。每次模 f 降系数都不会提高 z 次数，随后逐原源再核这个界。

如果某字段的非零完整 gcd 记为 g_f，则
$$
\deg_z g_f\le8.
$$
只有当其全部因子都支撑在 S=0 上时，g_f 才会整除 S⁸；各因子的重数也由 8 界覆盖。这说明 (0.3) 是事前固定而有完整 z 厚度意义的目标，**不预设它一定成立**。程序实际长除并核余量；余量非零就保该完整字段原重数，不改目标。若十五个字段分子全零，gcd=0，则无论 S⁸ 的字段值如何均保留该分量，不能从泛型 EB 非零推本字段有界。

仅核 (23) 不产生新的物理单位，特别 7x−4、任一未付纯 x 因子及字段上的 z 首项都没有被当成全图单位。

## 5. 一次完整 QQ 分解及所有常数域

程序仅作一次
$$
C_{37}=c_{\mathbb Q}\prod_{\nu=1}^{r} f_\nu^{m_\nu},
\quad c_{\mathbb Q}\in\mathbb Q^\times,
\tag{24}
$$
的完整 QQ 首一不可约分解，实际乘回等于原 C37，且
$$
\sum_\nu m_\nu\deg f_\nu=37.
$$
全部因子按“次数，然后升幂系数的字符串元组”固定排序。每个不可约因子的全部共轭同时保在
$$
K_\nu=\mathbb Q[x]/(f_\nu),
$$
不取一个复根，不挑任一字段尾，不以次数估计代替模数关系。

原重数 mν 不在字段中丢弃。字段是取得一次普通 base 的工具；第 8 节通过完整模数余商把这个 base 提升至原 fν^mν。重数为 1 的字段也照同一规则返回。

所有原系数是 QQ[x] 多项式。字段系数逆只对非零 Kν 元素进行 Euclid，实际核
$$
a(x)a^{-1}(x)-1=f_\nu(x)b(x)
\tag{25}
$$
的完整普通式。最后乘子都提升成次数小于 deg fν 的 QQ[x] 多项式代表，所以不存在隐藏的未知 x 分母。非零有理常数可以除；没有倒 z 多项式，没有倒原分母、支持共轭范数或整个判别式。

## 6. 每个整字段先成全部十五原值及模数误差

任何 gcd 前，逐个形成
$$
\bar n_i,\bar d_i\in K_\nu[z],
\qquad i=0,\ldots,14,
$$
并在 QQ[x,z] 中实际返回
$$
n_i=\widetilde n_i+f_\nu c_i,\qquad
d_i=\widetilde d_i+f_\nu e_i.
\tag{26}
$$
波浪号为每个 z 系数的 x 次数小于 deg fν 的规范代表。NUM、DEN 均来自完整原十五值，不能把分母换成仅猜测的支持幂。

S、S⁸也以同样方式给完整模数余商，且在 Kν[z] 中另核
$$
\overline{S^8}=(\bar S)^8.
\tag{27}
$$
此处固定乘八次，不进行目标搜索。字段上的原分母即使降阶或归零，其真实多项式和模数误差照样保留；没有因此删一条源或倒零。所有实际分母的物理付款已经由原支持逐次整除乘回，字段运算本身不使用分母逆。

全部十五原分子都形成后，按 (22) 的索引 0 至 14 扫描。真零源保零标签。第一非零源首一化；后续用 Kν[z] 的完整 Euclid，每次长除商余实际乘回。每一步保十五标签
$$
g_f=\sum_{i=0}^{14}u_i\bar n_i.
\tag{28}
$$
即使中途 gcd 已为 1，也继续扫描所有剩余原源，保持来源计数和十五标签。这里只倒 Kν 中的非零常数首项；所有原 z 纤维留在整个多项式环中。

完整扫描之后：

- 若 g_f=0：记录原 fν^mν 未解决，保全；
- 若 g_f≠0：实际长除 S⁸/g_f；
- 若余量非零：记录同一个固定目标未解决，保全原 fν^mν；
- 仅余量为零时才构成全部十五字段乘子，并实际核其和是 S⁸。

任何未解决记录都不宣称原解存在，只保本次普通目标未完成。后面的其他完整因子仍按固定次序处理，不换目标、不选子根。

## 7. 固定目标成功后的完整原 ordinary base

字段中得到
$$
\bar S^8=\sum_{i=0}^{14}\bar A_i\bar n_i
\tag{29}
$$
后，取每个 \(\bar A_i\) 的完整 QQ[x,z] 规范代表 Ai。程序**实际形成并整除**
$$
B_\nu=
\frac{S^8-\sum_iA_i n_i}{f_\nu}\in\mathbb Q[x,z],
$$
随后完整展开乘回
$$
\boxed{\sum_{i=0}^{14}A_i n_i+B_\nu f_\nu=S^8.}
\tag{30}
$$
这条模数余商返回不能由 “gcd=1” 的 checkpoint 替代。

再逐个核真实 \(d_iR_i=n_i\)，形成实际原乘子 Ai di，故同一个 base 同时是
$$
\boxed{\sum_{i=0}^{14}(A_id_i)R_i+B_\nu f_\nu=S^8.}
\tag{31}
$$
所有十五原标签，包括零乘子、实际 NUM/DEN 和模数 Bν 的 profile 均保留。CF 的逆已由 (25) 化成 QQ[x] 代表，因此 (30) 的 base 目标就是字面 S⁸，**没有额外未付清算 Uν**。

只有 (30)–(31) 完整返回后，该因子才进入下一节原重数处理。若资源在字段 gcd=1 或 (29) 后中止，这个字段不能记为已闭。

## 8. 所有原重数与累计 closed-product 的有限普通 DAG

为避免无必要的巨大展开，已经实际展开验证的 (30) 作为叶身份，之后使用明确的有限加乘式。DAG 的叶均为实际 QQ[x,z] 多项式；节点仅有加法、乘法和非负整数幂，所有父节点先于子节点。这里只保表达式，不引入新数学分母。

对 (30) 置
$$
T=S^8,\quad V=B_\nu f_\nu,\quad
G_\nu=\sum_{j=0}^{m_\nu-1}T^{m_\nu-1-j}V^j.
$$
精确环身份
$$
T^{m_\nu}-V^{m_\nu}=(T-V)G_\nu
$$
给
$$
\boxed{
\sum_i(A_iG_\nu)n_i+B_\nu^{m_\nu}f_\nu^{m_\nu}
=S^{8m_\nu}.}
\tag{32}
$$
这保留原 fν 重数和全部幂零厚度。没有取 radical、没有把原 fν^mν 换成 fν，也没有在某个复点验证后概括全域。

累计身份维护为
$$
\boxed{
\sum_i L_i n_i+B F_{\rm closed}=T_{\rm acc},
\qquad
T_{\rm acc}=S^{E_{\rm acc}},\quad
E_{\rm acc}=8\sum_{\nu\in{\rm closed}}m_\nu.}
\tag{33}
$$
初值是 \(0+1\cdot1=1\)。假设新字段的 (32) 为
$$
\sum_iH_i n_i+B_{\rm new}f^m=T_{\rm new}.
$$
更新逐项固定为
$$
\begin{aligned}
L_i'&=T_{\rm new}L_i+B F_{\rm closed}H_i,\\
B'&=B B_{\rm new},\\
F_{\rm closed}'&=F_{\rm closed}f^m,\\
T_{\rm acc}'&=T_{\rm acc}T_{\rm new}.
\end{aligned}
\tag{34}
$$
这是把两个完整普通身份相乘并消同一项的精确恒等式。十五标签全保，整个原模数系数乘积 B 也保，不能丢它只报支持幂。

每个已成字段分别输出：

1. 全部十五原分子、实际分母及完整模数输入；
2. 固定顺序 gcd 和固定 S⁸ 真实商；
3. 全部十五原式及 actualDEN 的展开 ordinary base (30)–(31)；
4. 原重数 (32)；
5. 累计 closed-product (33)–(34)。

因此，若最终超时，已实际返回的最后完整累计身份仍有准确范围；没有返回的字段或厚度不由纸面存在性补付。

## 9. 全因子普通合并与唯一最终字面目标

所有因子按 (24) 处理完后，保
$$
C_{37}=c_{\mathbb Q}F_{\rm closed}F_{\rm open}
\tag{35}
$$
的实际 QQ[x] 乘回。Fopen 包含所有未解决因子的**原重数**，没有再 factor 或挑选其中一根。

旧 (0.1) 与新 (33) 合成：
$$
\begin{aligned}
\sum_i\big[
B O_i+K_{\rm old}c_{\mathbb Q}F_{\rm open}S^5L_i
\big]n_i
&=K_{\rm old}c_{\mathbb Q}F_{\rm open}S^5T_{\rm acc}\\
&=\boxed{K_{\rm old}c_{\mathbb Q}F_{\rm open}
S^{\,5+8\sum_{\nu\in{\rm closed}}m_\nu}.}
\end{aligned}
\tag{36}
$$
同一 B Fclosed 的两项恰好消去。这里不是把 (0.1) 泛型除 C37，也不是从两个点集必要条件猜普通理想相交。

最后每个分子标签实际乘上自身 DENi，返回
$$
\boxed{
\sum_i
\big[B O_i+K_{\rm old}c_{\mathbb Q}F_{\rm open}S^5L_i\big]
d_iR_i
=K_{\rm old}c_{\mathbb Q}F_{\rm open}S^{\,5+E_{\rm acc}}.}
\tag{37}
$$
Kold 只含旧四种纯 x 单位因子；cQQ 是非零有理常数；S 的 z 和 numHline 也都是本图真实单位。原字面目标就停在 (37)，**不再把 Kold 额外膨胀成 S 的高幂，也没有新的支持转换计算**。

若 Fopen 为常数，(37) 才给整个 Hline 非零图 ordinary unit。若 Fopen 非常数，则只给必要完整 Fopen=0，保所有未知纯 x 纤维。特别 7x−4 没有列入任何剥除、支持或单位清算。

代码最终只声明 Hline 非零图的范围。独立 Hline0 定理已经有真实 ordinary 1；若本图闭合，root 可用有限幂差将两个图合并为整 4+1 排除，不需程序重跑头零入口。反之，新程序未关闭的字段不能由既成 Hline0 定理消去。

## 10. 回到完整原 Gram、同 trace 与十五原标签

第 1–3 节的原七源恢复以及
$$
w-w_*=\frac{N_1}{\mathcal H}
$$
都是已付单位分母下的有限三角恢复。对任一多项式，恢复误差由有限差商返回；实际逆分母误差由
$$
a^{-1}-b^{-1}=\frac{b-a}{ab}
$$
返回。原支持恰为
$$
x(x-1)(2x-1)(3x-1)z\,\operatorname{num}(\mathcal H).
\tag{38}
$$
没有选 Gram 的一个根、没有改物理 trace，也没有丢掉 M−1、J−Q 或原 P3 的常数项。

原尺度是 \(\lambda=\kappa p/u\)，
$$
P_j^\sharp=\lambda^jP_j/u^3,\qquad
N_j^\sharp=\lambda^jN_j/u^3,\qquad
E_j^\sharp=\lambda^jE_j/u^2.
$$
κ、p、u 均旧单位。故 (37) 与所有恢复差商一并组成同一原十五来源的有限 ordinary 身份，保全原四重块及单点的整个厚度。

本次没有调用新的 Schur 三头纯定理作为第十六来源，也没有以它添加物理单位；这保持新目标恰是已经登记并成功返回 C37 的十五原输入之全部常数域。其他新的物理方向仍须各自准确登记，不能暗中并入本运行。

## 11. 输出与唯一执行边界

程序仅输出有界 profile、计数、DAG 节点索引和证书散列，不输出完整大系数，不创建新的数学缓存文件。字段顺序、来源顺序、每字段固定 S⁸ 和最终 (37) 均事前确定。

同一个 120 秒预算内，输出阶段准确区分：

- KNOWN_NECESSARY_C37_INPUT：完整成功前缀的必需输入生成及身份核对；
- NEW_ALL_C37_CONSTANT_FIELDS：一次完整 QQ 分解、所有字段、原重数、全积和实际原标签返回。

若某字段 all-gcd=0 或固定目标余量非零，明确保其原分量并继续固定顺序；这不是运行错误，也不宣存在。若实现错误、内存或时间中止，只登记真实已返阶段；后续处理由 root 依据真实调用历史和用户任务决定，本文不另造审批或永久冻结规则。

交付数学 0 次，未 AST。经 root 登记后本新目标统一执行一次；没有预跑、独立取 C37 系数、未知参数试点或旧字段尾重放。
