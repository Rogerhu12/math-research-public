# R150 新 FIRST：u=c=0 的完整四次×二次、十二原式、九十六列与固定 S^8

作者：Astra-ISP-8542378f-20261127 / stable_kernel_return，与 root。AI-assisted GPT-6 Astra Pro。  
日期：2026-11-30（UTC）。  
状态：完整源码与输入静态成文，数学调用 **0 次**；未 import、AST、pilot、样本、符号预运行或调用旧入口。

## 0. 固定范围、目标与资源

固定源码：
[r150_three_neighbor_u_c_zero_whole_eight_dimensional_support_eight_first_8542.py](r150_three_neighbor_u_c_zero_whole_eight_dimensional_support_eight_first_8542.py)。

这是一般三邻、原 m 非零、完整活动 K4 的同一原图上的新闭面
$$
u=0,\qquad c=3-2n=0.
$$
beta 是自由参数；本次不假设 beta=0。由两个真实 D 节点唯一恢复 z，再以同一个真 PD 和完整第三 mean Ew 定义两个常数首一方程。完整呈示是 QQ[beta] 上自由秩8的四次乘二次代数，不选其任何根或平方自由商。

**唯一目标在执行前固定为实际支持的八次幂 S^8。** S 的七个因子及顺序见第4节。先形成全部十二原式与实际分母，再返回全部12×8=96个普通原列，最后按固定列序仅解一次 QQ(beta) 上的八行目标。不更换幂、支持、源序、列序或目标。

资源为内限 **120秒 / 1GiB**，外层 **135秒**。time import 后立即计 first time；其后的 signal/resource、所有标准库和 python-flint 导入、全部定义、源生成、普通返回与目标求解都在同一预算内。无外部数学文件、缓存系数或旧任务执行依赖。

只允许以下实际结果：

1. 同十二原来源完整普通返回，实际纯 beta 清算仍留下非恒定因子：只付必要纯 beta 覆盖。
2. 同一完整返回后只余已付因子和非零常数：付整个 u=c=0 原面为空。
3. 固定 S^8 不在本次96列的 QQ(beta) 张成中：准确未决，不换目标。
4. 程序或资源中止：只登记已返回阶段，其余未付。

不从必要覆盖声称整个 c0 排空；也不将 c0 的结论扩到一般 u0、完整三邻或普通不变子空间问题。无 factor、常数域、根选择、数值采样、增加目标或系数文件输出。

## 1. 原来源、付款范围与完整恢复

直接来源：

- [一般 n 非零原矩阵](../results/R150-appendix-essential-four-unit-four-reduced-points-zero-degree-three-nonzero-weight-sum-full-original-matrix-and-monic-quadratic-source.md)；
- [u0 完整三 mean 和真 D 节点](../results/R150-appendix-essential-four-unit-four-reduced-points-zero-degree-three-neighbor-sum-one-three-original-quadratics-and-head-preserving-linear-source.md)；
- [整个 c0 的 D 一次恢复和完整四次×二次代数](../results/R150-appendix-essential-four-unit-four-reduced-points-zero-degree-three-neighbor-sum-one-c-zero-whole-original-quartic-times-quadratic-recovery.md)，不可变纯稿 blob f6f2a0fa7a75f280c92ddbf8c5cbe6f917d64e67；
- [旧 u=beta=c=0 普通排除](../results/R150-appendix-essential-four-unit-four-reduced-points-zero-degree-three-neighbor-sum-one-beta-zero-c-leading-face-exclusion.md)，原稿 blob 4dff0f14853c835ef8f619bde219f89f18aab830，实际已刊 f01dab825fa66d2e5e51a6592ac0f9b81af5f554；
- [完整原五点梯度字典](../results/R150-appendix-essential-four-unit-four-reduced-points-isolated-zero-Gram-triangle-cover.md)。

不使用尚未发生的本次返回，也不借 h0 的 B0、f 或任何一次头。此前整 uα0、uβ0 后续返回都不是本次源定义所必需的单位。

在 c=0 上，精确有
$$
n=\frac32,\quad d=-\frac12,\quad R=2,\quad
a=-\frac d{2n}=\frac16,\quad\lambda=Ra=\frac13.
\tag{1}
$$
还令
$$
T=\alpha+\beta v+e,\quad e=v^2-v,\quad
\mu=\frac{3\alpha+\beta}{2},\quad F=\frac{\lambda}{2}+d\mu.
$$
原 Nw、ED 的恢复误差为
$$
\lambda-\frac13=-\frac{4N_w}{3z},\qquad
J-\beta b-\omega=\frac{E_D}{2},\qquad
\omega=\frac z2+\alpha(3\alpha+2\beta-\tfrac16).
\tag{2}
$$

真正的 D 组合是
$$
36\alpha^2+24\alpha\beta-2\alpha-\beta^2+9z
=\frac{4N_D+2P_D}{z}.
$$
因此全厚度恢复
$$
\boxed{z_0=\frac{\beta^2+2\alpha-36\alpha^2-24\alpha\beta}{9},\qquad
z-z_0=\frac{4N_D+2P_D}{9z}.}
\tag{3}
$$
这里只除原单位 z，系数9是常数；没有删掉任何参数头。

源码使用 z0 与
$$
\omega_0=\alpha^2+\frac23\alpha\beta+
\frac{\beta^2-\alpha}{18},\qquad J=\beta b+\omega_0.
\tag{4}
$$
恢复前后的任何原有理式先清实际已付分母，再以有限差商乘(2)–(3)返回原源；c 的替换误差也是 c 的普通倍数。这给原闭面到源码模型的全厚度运输，不是只在代数闭域点上选根。

在已恢复模型中只付
$$
2N_D+P_D=0,
$$
不把两个节点分别置零。两个完整原标签始终形成并保留。

## 2. 两个常数首一原桥

真 PD 为
$$
P_2=2z^2+z(\alpha-2\beta^2+\beta)+\alpha^2(\alpha+\beta)
=\frac43P_D.
$$
定义
$$
\boxed{q_\alpha=\frac1{32}
\left[2z_0^2+z_0(\alpha-2\beta^2+\beta)+
\alpha^2(\alpha+\beta)\right]=\frac{P_D}{24}.}
\tag{5}
$$
因为 z0 的 alpha2 头为−4，qalpha 的 alpha4 头恰为1。其全部系数在 QQ[beta]，没有 beta 参数分母。

完整第三 mean 在 Nw、ED 恢复后给
$$
\frac{\mathcal M_2}{z}
=-6b^2+(4\beta-1)b+z+12\alpha^2+8\alpha\beta
-\frac{5\alpha}{3}+\frac{\beta^2-\beta}{2},
\qquad
\mathcal M_2=\frac{E_w}{2}+\frac{3zE_D}{4}.
$$
所以在同一个恢复模型里
$$
\boxed{\begin{aligned}
q_b={}&b^2-\frac{4\beta-1}{6}b
-\frac43\alpha^2-\frac89\alpha\beta+
\frac{13}{54}\alpha-\frac{11}{108}\beta^2+\frac{\beta}{12}\\
={}&-\frac{E_w}{12z_0}.
\end{aligned}}
\tag{6}
$$
qb 的 b2 头同样为1，全部系数只有数值有理分母。

执行时先用完整原四点字典形成十二原式，才实际检查(5)–(6)：
$$
q_\alpha=\sum_{i=0}^{11}A_iR_i,\quad A_2=\frac1{24},
\qquad
q_b=\sum_{i=0}^{11}B_iR_i,\quad B_6=-\frac1{12z_0},
\tag{7}
$$
其余 A_i、B_i 均为0。源码保存两个完整长度12的标签数组，并在所有后继普通返回中使用同一数组。

**本次标签与旧 beta0 程序不同：不使用旧四次的 index2/3，也不使用旧二次的 index5。** 此处 qalpha 只有真实 PD/index2，qb 只有真实 Ew/index6；旧代码仅作通用有理数、多项式、单首一除法和有限 DAG 的静态参考。

## 3. 真三点代数、完整第四点与全部十二原式

源码中的原三点代数是
$$
v^2=v+e,\quad ve=z_0-3z_0v,\quad
e^2=-z_0+z_0v-3z_0e,
$$
$$
\tau_\triangle1=\frac32,\quad
\tau_\triangle v=\frac12,\quad\tau_\triangle e=0.
$$
物理 Gram 与逆保持
$$
H=\begin{pmatrix}n&1/2&0\\1/2&1/2&0\\0&0&-z_0R/2\end{pmatrix},
\quad
H^{-1}=\begin{pmatrix}2/R&-2/R&0\\-2/R&4n/R&0\\0&0&-2/(z_0R)\end{pmatrix}.
$$
原内部算子为
$$
A=\begin{pmatrix}
a-b&a+b-2J&-z_0Ra\\
2nb-2da&-a-b+4nJ&-RJ\\
J/z_0-d&a+J/z_0&2b-4nJ
\end{pmatrix}.
\tag{8}
$$
完整四点矩阵
$$
D_{\rm full}=
\begin{pmatrix}
A&d(\alpha,\beta,1)^{\mathsf T}\\
\mu&(\alpha+\beta)/2&-z_0R/2&0
\end{pmatrix}.
\tag{9}
$$
特别保留右列中的 beta、底行中的 (alpha+beta)/2 以及真实 T=alpha+beta v+e；不能沿用 beta0 的简化行。

原行
$$
G(v)=\big((1,v,e)AH^{-1},\,\alpha+\beta v+e\big),
\qquad
G_D=(\alpha,\beta,1,0).
$$
源码检查 HHinv=I、AHinv 对称和内部原行对角为0。用完整 one=(1,0,0,1) 构造 dvec=Dfull one，再以实际 tau(dvec)/2 检查 F。

原函数按同一字典完整生成：
$$
N(X)=\frac12\tau((dvec-F\,one)X^2)
-\tau X\,\tau(dvec X)+F(\tau X)^2+\frac14\tau(XD_{\rm full}X),
$$
$$
P(X)=\frac12\tau X^3-\frac32\tau X\,\tau X^2+(\tau X)^3.
$$
完整 mean
$$
\mathscr E=e_{\rm row}-2D_{\rm full}dvec-2dvec^2+4F\,dvec
$$
中的 e_row 从真行平方取得，保第四点，不由选出的三个 trace 反造。

设 N(G)=N0+Nv v+Ne e，P(G)=P0+Pv v+Pe e。固定来源与顺序：

| index | 真原来源 |
|---:|---|
| 0 | 原零点 Nw |
| 1 | 原 ED |
| 2 | 原 PD |
| 3 | 原 ND |
| 4 | E0=tau_triangle(E) |
| 5 | Ev=tau_triangle(vE) |
| 6 | Ew=tau_triangle((e+3z0)E) |
| 7 | N0 |
| 8 | Nv−Ne |
| 9 | P0−2z0 Nv |
| 10 | Pv−2(1−3z0)Nv |
| 11 | Pe−2Nv |

后五保同一个 m：Nv=−4m^3 是原 H/C 恢复的同 m 条件，不独立求 m 的根。所有十二真值及各自约分分母均先形成，再输出首个完整来源 checkpoint；在此之前不做任何目标求解。

原三个 mean 也完整检查：
$$
\begin{aligned}
\mathcal M_0&=72J^2-48bJ-\frac43z_0-6\alpha^2-4\alpha\beta,\\
\mathcal M_1&=12J^2-6bJ+(\beta/2-z_0)b-J/2-\alpha/12\\
&\quad+\alpha(\alpha+\beta)/2+z_0(\beta/2-1/12),\\
\mathcal M_2&=z_0[-6b^2-b+4J-\alpha+(\beta^2-\beta)/2-z_0].
\end{aligned}
$$
分别返回 E0+3ED/2、Ev/2、Ew/2+3z0 ED/4。

## 4. 实际支持的七个因子与每项付款

令
$$
Q=\frac{z_0}{2}+\frac{3\alpha^2}{2}+\alpha\beta,\qquad
\kappa=-6z_0.
$$
Q 是已刊一般 u0 的真实 D 不变量单位。源码再次从原 D 公式检查 Q、kappa、Delta 和两原节点的精确比例，并不把这次检查当新付款。

固定 S 的因子依次为：

1. beta：旧整个 u=beta=c=0 已有 ordinary1，故只在本 c0 原商中是单位。源码只把它放入正支持，物理定义和首一除法不逆 beta。
2. z0 的实际约分分子：恢复(3)后的原 z 单位。
3. Q 的实际约分分子：上述一般 u0 原 D 不变量。
4. Nv 的实际约分分子：Nv=−4m^3，原 m 单位。
5. det(A) 的实际约分分子：原内部三权和三条 K4 内边皆单位，det(A)=2a1a2a3G12G13G23。
6. det(M_T) 的实际约分分子：真三点代数中乘 T 的矩阵，行列式为三个原 D 边的乘积。
7. 邻值三次判别式的实际约分分子：
$$
\mathcal D_v=z_0[-4+z_0(4n^2+36n-27)-32n^3z_0^2],
$$
它是原三邻值差平方乘积，已由原互异插值图付款。

后五个有理量的实际分母先用数值常数与 z0 检查。先付分母，再取分子作为单位。不是把定义四次、二次或任何未知头的共轭 norm 作为付款。

S 是这七个**完整原约分分子**的字面乘积，不删重复因子，不挑支持子集，目标严格为 S^8。所有 alpha、beta 纤维仍在整个代数内。z0 的零点没有作为额外解留下，而是以实际原单位的正支持保留在 ordinary 目标；没有逆其代数 norm。

若某个实际已付物理量在整个参数模型中恒为0，则它的恒等式已与原单位相矛盾。源码仍先形成十二真源、96普通列，再对同一字面 S^8=0 返回；输出会明确列出这种实际零单位，不伪称一般非零支持的目标求解。未出现这一情况时按通常流程继续。

## 5. 整个四次乘二次呈示与所有96普通列

使用
$$
\mathcal A=\mathbb Q[\beta,\alpha,b]/(q_\alpha,q_b),
\qquad
\mathcal B=(1,\alpha,\alpha^2,\alpha^3,b,\alpha b,\alpha^2b,\alpha^3b).
\tag{10}
$$
两个头均为常数1；\(\mathcal A\) 在 QQ[beta] 上自由秩8。先按 b 度降序首一除 qb，再按 alpha 度降序首一除 qalpha。除法全保商和余式，实际展开并乘回
$$
p=Aq_\alpha+Bq_b+r,\qquad
\deg_\alpha r<4,\quad\deg_b r<2.
\tag{11}
$$
定义系数只有数值分母，因此这些首一除法的商、余式也只含数值分母；源码显式检查，不把 QQ(beta) 的任意泛型逆放进这一步。

将十二原值写作 R_i=n_i/d_i，分子分母在 QQ[beta,alpha,b] 中。先固定 source index 0…11，再按(10)的基顺序，每列从实际多项式
$$
m_j n_i
$$
开始。若(11)的商为 Aij、Bij，余式为 rij，则直接用(7)形成
$$
r_{ij}
=m_jd_iR_i
-\sum_{\ell=0}^{11}(A_{ij}A_\ell+B_{ij}B_\ell)R_\ell.
\tag{12}
$$
源码把完整12个标签逐项乘回真实 R_l，检查恰等该余式；零乘子不删。**必须全部96列返回后**才开始构造固定目标或求解。

这一过程保整个8维代数、全部 beta 纤维、全部原重数和实际 d_i；没有逆 alpha、b 或任何定义判别式，也没有单根输入。

## 6. 固定 S^8 的普通有限 DAG

目标构造不展开巨大的 S^8，也不只保其余式。始终维护真正的有理普通恒等式
$$
X=r+q_\alpha C_\alpha+q_b C_b.
\tag{13}
$$
每乘一个实际支持因子 f，先展开 f 的首一除法，再展开 r 与 f 余式乘积的首一除法。原商按(13)的普通分配律更新，所有新基等式实际乘回。

形成整个 S 后固定平方三次：S→S²→S⁴→S⁸。每次使用
$$
X^2-r^2=(X-r)(X+r)
$$
并把 r² 的两首一商完全保留。没有 inverse of X、没有改变指数、没有从数值相等猜 DAG 身份。

有限 DAG 的叶全部是真 QQ[beta,alpha,b] 多项式；只有加法和乘法，分母作为明确实际多项式单独保存。目标规范余式以外的两个完整商也保存。最终需要的是这个完整(13)，并非余式中的成员关系。

## 7. 唯一固定 QQ(beta) 求解与未知头保留

在全部96列与固定 S8 已返回后，按列0…95单次扫描；每次只取最先尚未消去的行作主元。每个规范化列组合都实际回到原96列，全部列扫描完毕，才用同一主元表解固定八行目标。

QQ(beta) 中使用的主元是通用线性代数工具，**不是原单位**。源码保每个实际解系数的分母，并取它们的准确最小公倍式 D_beta。没有数值判断、抽根、因子分支或改目标。

若有残量，报告
INCONCLUSIVE_FIXED_SUPPORT_EIGHT_NOT_IN_THE_QQBETA_SPAN，
保存真实残量 profile，停止整个尾；不增支持、幂次或源。

若残量为0，实际返
$$
\sum_{j=0}^{95}Y_j(\beta)\,\mathbf r_j
=D_\beta(\beta)\,\mathbf r_{S^8}
\tag{14}
$$
八个坐标。所有未知 beta 头都进入 D_beta，未删除其零纤维。

## 8. 完整十二原式、实际分母与必要 beta 覆盖

把(14)的每列用(12)回到同一十二原标签，再加(13)的完整两首一商和(7)，得到
$$
\sum_{i=0}^{11}V_iR_i=D_\beta S^8.
\tag{15}
$$
此处两个桥的回代仍分别只有 index2 和 index6，但每个 V_i 都保持为完整12标签有限 DAG。

最后取所有实际 V_i 分母与原 d_i 的最小公倍多项式 U，逐一检查每个商确切乘回，形成真正 ordinary 多项式身份
$$
\boxed{\sum_{i=0}^{11}L_i n_i=U D_\beta S^8.}
\tag{16}
$$
U 的每个原分母只来自已付实际支持；(16)不是在未知参数头已反演的函数域里结束。所有零标签也保留。

最后仅按第4节七个因子的固定顺序，从纯 beta 的 D_beta 中逐次取与该实际支持因子的 gcd。每次都实际乘回：

- 原纯 beta 清算 = 新纯 beta 清算 × gcd；
- 实际支持因子 = gcd × 实际 cofactor。

gcd 既是纯 beta，又是已付因子的普通除因子，因此可付款。全部其他因子保为 C_open(beta)。这个过程不分解任何多项式，不挑字段，不将未付 Gaussian 头变成单位。

因此最终字面目标保为
$$
U\,K_{\rm paid}(\beta)\,C_{\rm open}(\beta)\,S^8.
$$
所有原分母、每次支持整除、全部96原返回、各首一普通基等式和最后全12标签均由同一有限 DAG 连起来。只有 C_open 为非零常数时才付整个原 c0；否则只报必要纯 beta 覆盖。

## 9. 输出、停止与调用边界

只输出阶段时间、原来源计数、项数/次数/SHA、已付实际分母 profile、普通返回计数、DAG 摘要及最终范围。不输出完整系数、根近似、数学文件或实验缓存。

预先固定的主要 checkpoint 是：

1. 全十二实际原值及分母形成；
2. 两个首一桥、真实 D/mean 恢复及七支持全部形成；
3. 每个来源的八列普通返回，直到全部96；
4. 固定 S8 的完整商/余式形成；
5. 全96固定顺序扫描与真实解分母清算；
6. 同十二原式 ordinary DAG 与必要 beta 覆盖返回。

任一中止只按实际已返回 checkpoint 定范围。源码不调用旧 beta0、C27、uα0 C3、h0 或其他已冻结数学入口；静态复用通用代码不等于重放它们。

全文源与输入在交付时数学执行0次。后继必须由 root 原样登记一次后统一执行，120秒/1GiB/外135不变。完成之后也不因结果不好增加第二目标或自动改源重跑。
