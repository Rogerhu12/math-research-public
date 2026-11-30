# R150 u=alpha=0：C3 全部 QQ 常数域、整 beta 与真实物理单位的 FIRST 输入

作者：Astra-ISP-8542378f-20261127 / stable_kernel_return，与 root。AI-assisted GPT-6 Astra Pro。  
日期：2026-11-30（UTC）。

## 0. 唯一新目标、固定资源与先前实际范围

本输入固定一个真正新目标：对已完成的 $u=\alpha=0$ 必要纯 $n$ 三次式 $C_3$，作一次完整 QQ 分解，保全部不可约因子和原重数；在每个完整有理常数域上，以整 $\beta$ 多项式环使用全部十二原分子，加入同一个原 $m$、完整 $K_4$ 的真实边及真实邻值差所支付的单位支持；最后实际 ordinary 回到十二条原式及它们的实际分母。

不是重放原 3908 两行投影，不另设其复测或独立门。已成功的必要多项式及其 ordinary 证书在本新 FIRST 内按原定义自含生成，是新输入构造，全部时间包含在本次预算中；其已知 profile 只作身份核对，不登记为新结果。

固定源码：

- 建议 notes 文件名：r150_three_neighbor_u_alpha_zero_C3_whole_physical_units_first_8542.py；
- 不可变 Git blob：9e7d2f97bfccabf1675b51eb5832037e334d766b；
- 53529 bytes，SHA256：185c9991ae86a8207c896a3f5c052ebc7bd6fbe25639f527e1d3b8c5740aee4e；
- 本输入建议同 stem 文件名：r150_three_neighbor_u_alpha_zero_C3_whole_physical_units_first_8542-input.md。

**尚未执行。** 编写中只读既成文本、复用通用精确常数域/DAG 实现、写入/hash/create_blob/fetch；没有 import、AST、数学预运行、pilot、采样或独立试验。root 登记后唯一执行；本新整 C3 物理单位目标当前数学调用数为零。

固定资源：

- 首次 import time 后立即记录 START，绝对 120 秒包含其它 imports、定义、必要输入生成和全部新字段；
- RLIMIT_AS = 1 GiB，外层 135 秒；
- python-flint 与标准库，无网络、外部系数、外部源码执行、旧任务入口调用；
- stdout 只含有界 profiles、SHA、阶段计数和范围，不输出完整系数、编码系数或拆分系数；不写数学中间文件。

原 3908 实际：run 46341418244 / job 141593727131，全二十四列在 0.265843 秒完成，全 276 对与十二原 ordinary 返回在 0.373812 秒完成，FINAL 为 0.373931 秒。只付必要三次覆盖，未排空本图。其 $C_3$ 的 univariate profile SHA 为
db452112821154166e8b17c5908d9304cd3543c1a8b93855d12479e278f528a6。
原 gcd 次数25，已付纯 n 因子次数22；完整原 ordinary 目标的 $(n,\beta)$ 次数为 $(53,7)$、322项，SHA
a15b5b3715b6c9160706abd18198889244d0ad05fcef500ded329a4ed4125e87。
本输入不补造它的系数存档，也不把新执行说成旧目标第一次。

## 1. 原图及数学来源

沿用：

1. [一般 n 非零完整原矩阵](../results/R150-appendix-essential-four-unit-four-reduced-points-zero-degree-three-nonzero-weight-sum-full-original-matrix-and-monic-quadratic-source.md)，不可变稿 9f140b4d7024cff5cbe2fd2f08569e60eef5567f；
2. [u0 完整三 mean 与 alpha0 头零排除](../results/R150-appendix-essential-four-unit-four-reduced-points-zero-degree-three-neighbor-sum-one-three-original-quadratics-and-head-preserving-linear-source.md)，6181c9b489f4defe913d1f11a8a8cefbe63b11ad；
3. [alpha0 实际一次头单位及整面恢复](../results/R150-appendix-essential-four-unit-four-reduced-points-zero-degree-three-neighbor-sum-one-alpha-zero-linear-head-unit-and-whole-recovery.md)，bf4a8344a2081e2fa3c24c304abd19662bfbaca8；
4. [完整原五点梯度字典](../results/R150-appendix-essential-four-unit-four-reduced-points-isolated-zero-Gram-triangle-cover.md)，第2节；
5. 3908 已成功的十二原来源源码 e209f877e96a39bee31adb4695a7157c4554608c 及输入 fa8b66f6b1d7d727b6bba5cd1328748bdb0e12c0。

新源只读复用了 C65 源 90eae73f81c42e6d44aae60e6c737d973e5f2cbb 的通用精确常数域 Euclid 与有限 ordinary DAG 规则。没有复制它的原物理模型、目标、字段输入或执行入口，也不重建任何冻结的 C51/C65 字段尾。

仍记
$$
d=1-n,\quad R=2n-1,\quad c=3-2n,\quad k_0=2n+1,\quad t=2\beta-1.
$$
$n,d,R,z$ 是原单位。$k_0$ 和原一次头 $\ell$ 严格只在本 $u=\alpha=0$ 图付款；本输入不使用 beta0 增量中的 $c$ 单位。

实际恢复保持原样：
$$
z=\frac{3d(6d\beta-c)}{8n^2k_0},\qquad a=-\frac d{2n},
$$
$$
\ell=2R(2nt+1)z+\frac{dc}{2n}(t-1)(1-2dt),
$$
$$
\ell_0=z\left[
4nz+\frac{2dR}{n}t+
\frac d{2n^2}(2nt-1)(2n^2(t+1)-R^2-2)\right],
$$
$$
b=-\ell_0/\ell,\qquad J=\beta b+z/2,\qquad
\lambda=Ra,\quad \mu=\beta/2,\quad F=\lambda/2+d\mu.
\tag{1}
$$
这些 $a,b$ 是内部坐标，不是原活动点权。旧字面支持为
$$
S_0=n\,d\,R\,k_0\,\operatorname{num}(z)\operatorname{num}(\ell).
\tag{2}
$$
旧源的每个实际分母都通过对字面 $S_0$ 的逐次 gcd/整除并乘回付款，没有假定整二次商中 $\ell$ 的另一个共轭可逆。

## 2. 全十二原式必须先形成

源码从同一个实际三点代数
$$
v^2=v+e,\quad ve=z-2znv,\quad e^2=-z+zv-2zne,
\qquad \tau_\triangle(x+yv+he)=nx+y/2
$$
以及完整第四点矩阵形成
$$
A=\begin{pmatrix}
a-b&a+b-2J&-zRa\\
2nb-2da&-a-b+4nJ&-RJ\\
J/z-d&a+J/z&2b-4nJ
\end{pmatrix},
$$
$$
H=\begin{pmatrix}n&1/2&0\\1/2&1/2&0\\0&0&-zR/2\end{pmatrix},
\qquad
D=\begin{pmatrix}A&d(0,\beta,1)^{\mathsf T}\\
(\mu,\beta/2,-zR/2)&0\end{pmatrix}.
\tag{3}
$$
原真实行是
$$
G(v)=((1,v,e)AH^{-1},\,\beta v+e),\qquad
G_D=(\beta v+e,0).
$$
完整 $N,P,E$ 使用原字典，不以某个展开后必要头替代。固定十二条来源及顺序为：

| 索引 | 原来源 |
|---:|---|
| 0 | $N_w^0$ |
| 1 | $E_D$ |
| 2 | $P_D$ |
| 3 | $N_D$ |
| 4 | $\tau_\triangle E_\triangle$ |
| 5 | $\tau_\triangle(vE_\triangle)$ |
| 6 | $\tau_\triangle((e+2zn)E_\triangle)$ |
| 7 | $N_0$ |
| 8 | $N_v-N_e$ |
| 9 | $P_0-2zN_v$ |
| 10 | $P_v-2(1-2zn)N_v$ |
| 11 | $P_e-2N_v$ |

这里 $N(G(v))=N_0+N_vv+N_ee$，$P(G(v))=P_0+P_vv+P_ee$。零来源和零标签均保留。真实原 $m$ 还满足
$$
N_v+4m^3=0.
\tag{4}
$$
十二条来源全部先形成并返回 numerator/denominator profiles，再发生任何新字段运算。初始整 beta 二次桥仍实际乘回：
$$
Q_\beta=\beta^2-\frac{5n^2-5n+3}{2nk_0}\beta+\frac{dc}{4nk_0}
=\frac4{Rzk_0}(N_D-P_D).
\tag{5}
$$
本新字段阶段直接处理全部十二原分子作为 beta 多项式，没有选择二次的一个根，也没有对其判别式或共轭 norm 取逆。

## 3. 四个新使用的实际物理单位逐项付款

这四个表达式全部在原 $(n,\beta)$ 分式环中从实际模型形成，分母先由 $S_0$ 付款。后继使用其实际 numerator。付款来自原图，不是从 QQ 字段某个共轭值猜测。

### 3.1 同一个原 m 给 N_v

依赖1的五项节点恢复同时保留 (4)。原 $m$ 已是本三邻 $m\ne0$ 图的单位，故
$$
N_v=-4m^3
$$
是实际原单位。3908 的十二源 ordinary 返回没有使用这一单位；本次才把它加入实际支持。没有从五项消去 $m$ 的必要式单独推它非零。

若 $N_v=P/D$ 已约分且 $D$ 已由 $S_0$ 付款，则实际新单位是 $P$。其 inverse 关系也可由
$4m^3D+P=0$ 普通给出，分母只有旧 $m,D$。不是整 beta 另一根上的 $N_v$。

### 3.2 det A 是三条实际内部边的乘积

原点基中的 $A=G_\triangle\operatorname{diag}(a_1,a_2,a_3)$，对角为零，所以
$$
\boxed{\det A=2a_1a_2a_3G_{12}G_{13}G_{23}.}
\tag{6}
$$
四个原权与完整 $K_4$ 的边全为本图单位。基变换只作相似，故源码直接从 (3) 求得的 determinant 就是 (6)，亦为实际单位。这里没有把某个拟合矩阵的 determinant 当成实际 Gram 边。

### 3.3 det M_T 是三个实际 D 边

令 $T=\beta v+e$，$M_T$ 是同一三点代数中乘以 $T$ 的矩阵。原评价基可逆，
$$
\boxed{\det M_T=T(v_1)T(v_2)T(v_3)
=G_{1D}G_{2D}G_{3D}.}
\tag{7}
$$
这三个实际 D 边都是原 $K_4$ 单位。源码完整构造 $M_T$ 并核
$$
\det M_T
=z\{\beta(1-\beta)^2+z(2n\beta-R)\}.
\tag{8}
$$
(8) 也直接来自
$\prod v_i=z$ 与
$F_3(X)=X^3-X^2+2znX-z$：
$\prod T(v_i)=-zF_3(1-\beta)$。
这是实际三个邻点的乘积，**不是 beta 二次共轭的 norm**；前者在原图有付款，后者没有自动付款。

### 3.4 邻值判别式是全部实际差的平方乘积

依赖1使用的三个实际邻值两两差均已普通付款，因此
$$
\boxed{
\operatorname{disc}F_3
=\prod_{i<j}(v_i-v_j)^2
=z[-4+z(4n^2+36n-27)-32n^3z^2]}
\tag{9}
$$
亦为实际单位。源码只用 (9) 的原多项式；没有求 $v_i$，没有对 beta 判别式取逆。

### 3.5 实际字面支持

新支持固定为
$$
\boxed{S_{\rm phys}=S_0\,
\operatorname{num}(N_v)\,
\operatorname{num}(\det A)\,
\operatorname{num}(\det M_T)\,
\operatorname{num}(\operatorname{disc}F_3).}
\tag{10}
$$
不得在执行中增加其它未知头、选择哪个单位更容易或变更目标。所有四项都先形成并记录实际分子/分母 profiles。

若直接形成的某个实际单位分子在整个恢复模型中恒等为零，则这已给更强的原局部化 ordinary1：引入该已付单位的形式 inverse $\iota$，关系 $1-\iota U$ 在 $U=0$ 时准确等于1。源码完整保留这一关系及其乘子1，并令十二个原多项式乘子为零；付款仍严格引用本节对应的原节点/原边/原差。它不是根据未返回字段或点集的推断。否则继续下面完整 C3 字段目标。

## 4. 已成 C3 只作为同一次必要输入生成

在本次120秒内，成功源的完整原定义、首一二次列及固定276个两行式按相同数学定义形成，保全原 ordinary 返回。输出将其标成已知输入阶段，不当成新成果；不另起一个数学进程或计时门。

记十二原源为 $R_i=n_i/d_i$。这段已知输入给
$$
\boxed{\sum_{i=0}^{11}A_i n_i=U_{\rm old}C_3,}
\tag{11}
$$
其中 $U_{\rm old}$ 是真实已付的旧乘子及实际分母乘积。它的组成就是成功源的
$D_LD_RK_{\rm paid}$，不为美观再膨胀为支持幂。

源码实际核 $C_3$ 次数3及第0节的 SHA，然后才进入新阶段。没有从三次 profile 猜系数，没有外部系数文件，也没有额外采样。

## 5. 一次完整 QQ 分解，保全部因子与原重数

固定执行一次
$$
C_3=c_{\rm fac}\prod_\nu f_\nu(n)^{m_\nu}.
\tag{12}
$$
全部 $f_\nu$ 首一 QQ 不可约。按次数、再按升幂系数的确定字典序处理全部因子，不取子集，不选实根、复根或嵌入。源码将 (12) 完整乘回。不可约因子仅输出次数、重数、项数与 SHA。

对每个因子使用完整域
$$
K_\nu=\mathbb Q[n]/(f_\nu).
$$
只在这个真实常数域中作标量 inverse，且每次以
$sa+tf_\nu=1$ 完整返回；从未反演 beta 多项式。随后处理的是整个 $K_\nu[\beta]$，不是某个 beta 根或约化点集。

先在每个字段完整形成：

- 全十二原分子 $n_i$ 和原分母 $d_i$ 的整 beta 多项式；
- 四个实际物理单位的分子/分母；
- 原首一 beta 二次的分子/分母；
- 字面 $S_{\rm phys}$ 的整 beta 多项式。

全部形成之后才开始 gcd。任何实际分母为零时，不在字段中偷作分式 inverse；由其原付款，它属于字面支持零分支，按下一节普通处理。

## 6. 字段中固定十二源与实际支持的 ordinary 目标

若整字段的 $S_{\rm phys}$ 为零多项式，则直接保
$$
S_{\rm phys}=f_\nu B
\tag{13}
$$
的 exact polynomial quotient。因为 $S_{\rm phys}$ 是已付原单位，这关闭整个 $f_\nu$ 面；十二实际源仍全部先形成。没有把零分母点删去后继续在一根上运算。

否则按固定顺序 $0,1,\ldots,11$ 对全部原分子作一条带十二标签的 Euclid。仅在 gcd 已为非零常数时可提前停止，仍保已形成的其余原源及零标签。每次 quotient/remainder、extended gcd 与全部标签均乘回。

设最终 gcd 为 $g(\beta)$。只反复用
$$
\gcd(g,S_{\rm phys})
$$
尝试把完整 gcd 付入字面实际支持正幂；每次整除乘回，原 beta 重数不作 square-free 处理。

- 若全部 gcd 已付，得到整个 $K_\nu[\beta]$ 上
  $\sum_i\bar A_i\bar n_i=\overline{S_{\rm phys}}^{e_\nu}$。
- 若仍有未付 beta gcd，返回该整 beta 必要条件及真实标签，整个 $f_\nu^{m_\nu}$ 保留在 open product；不自动扩支持、不换 source、不另 factor beta。
- 若十二分子全零且支持非零，只保留该整字段，不声称排空。

这一步不靠 generic rank 或数值 determinant，不由一个选定 beta 根的零性推整个域闭合。

## 7. 每个 base 必须完整回原十二式与实际分母

把字段标签提升成原 $\mathbb Q[n,\beta]$ 多项式 $L_i$，目标为实际字面
$T=S_{\rm phys}^{e_\nu}$。源码**实际**求并乘回
$$
\boxed{\sum_i L_i n_i+B_\nu f_\nu=T.}
\tag{14}
$$
这里 $B_\nu$ 是
$(T-\sum_iL_in_i)/f_\nu$ 的全多项式 exact quotient，不是省略的模数误差。

实际原分母同样完整返回：
$$
\boxed{
\sum_i(L_i d_i)R_i+B_\nu f_\nu=T.}
\tag{15}
$$
十二个乘子全部保留，包括零项。每个原 source 的实际分母都逐项乘回，不仅核一个字段 residue。若 gcd 未付，则也对实际必要目标作同样 (14)–(15)，但不据此关闭整字段。

这使所有常数域 inverse 的误差留在真实 $f_\nu B_\nu$ 中，没有把其系数分母当成原全 n 图的单位。

## 8. 原 n 重数与完整 ordinary 合成

已闭字段的 base
$T=I+B_\nu f_\nu$ 用精确差幂式
$$
T^{m_\nu}-(B_\nu f_\nu)^{m_\nu}
=I\sum_{j=0}^{m_\nu-1}
T^{m_\nu-1-j}(B_\nu f_\nu)^j
\tag{16}
$$
返回到原 $f_\nu^{m_\nu}$。不把原分解重数丢掉，也不把只在域里返1当成所有厚度已付。

全部 base (14)–(15) 都是展开、实际乘回后的身份。厚化及不同字段的累计合成用固定有限多项式 DAG 记录；只用 (16) 与普通乘法分配，不额外展开巨大厚乘子或全乘子。

若已闭积为 $F_{\rm cl}$、未闭原重数积为 $C_{\rm open}$，则
$$
C_3=c_{\rm fac}F_{\rm cl}C_{\rm open},
$$
而累计 identity 为
$$
\sum_i B_i n_i+B F_{\rm cl}=S_{\rm phys}^E.
\tag{17}
$$
将 (11) 代入，精确得到
$$
\boxed{
\sum_i\left[
U_{\rm old}C_{\rm open}B_i+\frac{B}{c_{\rm fac}}A_i
\right]n_i
=U_{\rm old}C_{\rm open}S_{\rm phys}^E.}
\tag{18}
$$
再分别乘实际 $d_i$，就是完整十二原分式来源的 ordinary 返回。$c_{\rm fac}$ 只是非零有理常数；没有反演一个未知参数。最终字面目标保持
$U_{\rm old}C_{\rm open}S_{\rm phys}^E$，
不再将 $U_{\rm old}$ 任意改写为一个大支持幂。

DAG 节点只含实际 base 多项式、add/mul/非负整数 power 和全部原标签。日志记录节点/身份计数及结构和各叶 profile 的 SHA，不输出完整系数或任何编码系数。

## 9. 结论与失败边界

只有全部因子/原重数都完成 (14)–(18)，且 $C_{\rm open}$ 为非零常数时，才返回
ENTIRE_U_ALPHA_ZERO_ORIGINAL_K4_FACE_ORDINARY_UNIT。
它严格只闭本 $u=\alpha=0$ 原图。

若有未付 beta gcd 或其它未闭字段，则最终保
REMAINING_C3_WHOLE_FIELDS_WITH_ORIGINAL_MULTIPLICITY，
给真实剩余纯 n 乘积与已经完成的 ordinary 合成，不宣存在，不扩成排空。

任何断言、资源中止或未返回 checkpoint 都按实际阶段登记；不能把字段 gcd1 自动升成尚未返回的模数、实际分母、原重数或全合成。确定实现错误若需修正，由 root 保真实旧记录后明确后续，不自设额外禁止必要输入构造或永久禁止修错的规则。

本次没有改变旧3908结论，没有重跑任何旧冻结尾。整个 u0、beta0、一般三邻 K4 和普通 ISP 均不由本目标自动完成。
