# FIRST 输入：唯一单点半权全两参数图的完整五原种子、二十列与纯 chi 覆盖

作者：Astra-ISP-8542378f-20261127 / r150_open_geometry，与 root。AI-assisted GPT-6 Astra Pro。  
日期：2026-11-29（UTC）。

## 1. 精确身份与唯一目标

数学执行次数为零。唯一新源码为：

- 建议 basename：2026-11-29-essential-four-unit-four-unique-half-five-original-seeds-whole-quartic-generic-chi-cover-first-8542.py；
- Git blob：1db903f94e5f8f41e47493a63b0d8b8f3c9a6d96；
- 字节数 16633，505 行；
- SHA256：e318d55e1f064142f67910f296045aaeaa353997e35d5e6ec9e355d69af820f5；
- 已作的本地检查仅为 ast.parse；没有导入或执行该源。

本次固定目标是：在整个唯一单点半权四邻原图的
$\mathbb Q(\chi)[\Theta]$ 首一四次环境中，**先完整形成五个
真原种子的全部二十列**，固定尝试 $1$，不返时仅尝试已列
原单位乘积的四次幂。成功后合并所有普通原乘子，清实际最终
纯 $\chi$ 分母，返回准确必要覆盖 $C(\chi)=0$。

本次到这个完整普通覆盖为止。不包含 $C$ 因式分解、
任何完整常数域、其它种子、改变排序或运行后追加目标。
若有非恒定 $C$，其全部零面保留；进一步处理须根据此次
实际完整参数另行登记真正新输入。没有把未知庞大域尾
硬塞进本次预算，也不把泛域返回冒作整图排除。

## 2. 已付的原范围和四次环境

范围与[全六个纯参数原节点模型](../results/R150-appendix-essential-four-unit-four-reduced-points-zero-degree-four-unique-half-six-pure-parameter-original-node-and-zero-moment-model.md)
完全相同：四个不同活动点、孤立零点邻全部四点、
唯一单点半权 $(b_1,b_2,b_3,1/2)$，原 $U_i,U_D,m$ 及旧
权和尺度均为单位。所有未知 Gram 边仍保留。

采用[正确恢复符号](../results/R150-appendix-essential-four-unit-four-reduced-points-zero-degree-four-unique-half-rho-zero-recovery-sign-correction.md)：

$$
\begin{gathered}
\epsilon=\Theta\chi,\quad L=\Theta(1-\chi),\quad n=1+L,\\
d_\chi=1-4\chi,\quad H_\chi=1+\Theta\chi(1-\chi),\\
z=\Theta d_\chi,\quad k=z(1+\epsilon),\quad
c=\Theta^2d_\chi H_\chi/8,\quad q=(k+n^2-1)/4,\\
r_2=\epsilon,\quad r_1=(L-n\epsilon)/2,\quad
r_0=[-L^2+(k+L)\epsilon]/4 .
\end{gathered}
\tag{1}
$$

真 D-node 四次来自[完整原四次稿](../results/R150-appendix-essential-four-unit-four-reduced-points-zero-degree-four-unique-half-original-D-node-quartic-and-entire-leading-fiber.md)：

$$
A_\chi=1-2\chi+2\chi^2,\quad
a_4=9\chi^5d_\chi^3A_\chi^2,\quad
V_{\rm old}=c^3\Theta^{10}\chi^2,
$$

$$
V_{\rm old}F_4=2^{17}A_D,\qquad
A_D=2n_D^3-t_Np_D^2 .
\tag{2}
$$

整个 $A_\chi=0$ 已由唯一实际
run 46298823764 / job 141458812391，源提交
1e7fdd74 的完整四维普通返回排除；其实际 stdout SHA256 为
f38bbb080495a86b13e0273f15239cc8965615a6f2ec0717c92cbdbd9de91fa1。
已刊实际 note 为 2026-11-29-unique-half-Achi-zero-first-success-8542.md，
提交 93ba879f。本源使用这次已成结论付 $A_\chi$，不重做那个条件域、
三个条件域像或四维逆。

因此 $a_4$ 是当前完整原图的纯 $\chi$ 单位，
而 $q_4=F_4/a_4$ 是真实首一四次。
本源可再生其必要定义和普通 (2)，但不调用旧数学源。
整个环境

$$
E=\mathbb Q(\chi)[\Theta]/(q_4)
\tag{3}
$$

是真自由四元，保同一个 $\Theta$ 的全部根与重数。
没有指定其中一根或把商误当域。

## 3. 完整 P、N 和三个外围必要式

源码自含原三次

$$
f_3(X)=X^3-nX^2+qX-c,
$$

对称真核 $g(X,Y)$、完整 $R(Y)$、$\mathcal B$ 和
$\overline P,\overline N$。这里 $\sigma$ 是对原 $f_3$
首一余式取常数；每次短除均保普通商并乘回。

形成完整外围多项式和 D-node 值：

$$
P_{\rm raw}=f_3Q_P+\mathsf P,\quad
N_{\rm raw}=f_3Q_N+\mathsf N,\quad
p_D=\overline P(R,0),\quad n_D=\overline N(R,0),
$$

$$
t_N=(\sigma N_{\rm raw}+n_D)/2.
$$

三个已经定义的外围系数在本次全图中使用：

$$
2\mathsf N^3-t_N\mathsf P^2
=f_3Q_A+A_0+A_1X+A_2X^2 .
\tag{4}
$$

完整 $P_{\rm raw},N_{\rm raw}$ 到 (4) 的普通差商仍为

$$
Q_A+2Q_N(N_{\rm raw}^2+N_{\rm raw}\mathsf N+\mathsf N^2)
-t_NQ_P(P_{\rm raw}+\mathsf P).
$$

同三个实际原根的 Lagrange 运输保留根差全部已付分母。
没有将这些原根挑成一个域嵌入。

## 4. 新的一矩与完整 N(w) 两种子的真实普通来源

在同一个 $A[X]/(f_3)$ 中，先形成乘 $\mathsf N$ 的
实际三阶矩阵及其首伴随列。定义

$$
\mathfrak n=\det M_{\mathsf N},\qquad
I(X)\mathsf N=\mathfrak n+f_3Q_N^{\rm inv}.
$$

源码实际返回全部三个伴随坐标及该普通多项式身份。
再作

$$
\mathsf PI=f_3Q_\eta+\eta_{\rm num},\qquad\deg_X\eta_{\rm num}<3.
$$

其完整普通桥是

$$
\boxed{\ 
\mathfrak n\mathsf P-\eta_{\rm num}\mathsf N
=f_3(Q_\eta\mathsf N-\mathsf P Q_N^{\rm inv}).
\ }
\tag{5}
$$

$\mathfrak n$ 是**三个同时存在的真实物理节点 $n_i$ 的乘积**，
所以由三个原 $H_i$、$U_i$ 和 $m$ 的既刊单位来源支付。
它不是四个未知 $\Theta$ 根上的权因子范数。
本源绝不形成或反演 $\operatorname{Norm}_{q_4}(S_{\rm old})$。

固定

$$
D_{\rm tot}=n_D\mathfrak n,\qquad
W_B(X)=n_D\eta_{\rm num}(X),\qquad
W_D=p_D\mathfrak n.
$$

两个新种子为

$$
B_{1,\rm num}=n_D\sigma(\eta_{\rm num})
+p_D\mathfrak n-2D_{\rm tot},
\qquad
B_{N,\rm num}=\overline N(W_B,W_D).
\tag{6}
$$

它们分别是既刊一矩差及完整 $N$ 的实际正分母像；
源码从真核计算 $\overline N$，没有以某个必要最高项替代它。

为准确接回原条件，记原归一量
$u_i=U_i/s_G$、$\lambda_G=m/s_G$，
$c_i=p_i+u_i^3$、$h_i=n_i+\lambda_Gu_i^2$。
以 (5) 在每个原根取值并同时包含 D 点，得到

$$
n_i[\lambda_GW_i-D_{\rm tot}u_i]
=D_{\rm tot}(\lambda_Gc_i-u_ih_i).
\tag{7}
$$

全 $n_i$ 都是原已付单位；没有新根的选择。
令 $\mathcal E=\lambda_GW-D_{\rm tot}u$。
原定义 $m=\tau U$ 给 $\tau u=\lambda_G$，
故

$$
\lambda_G B_{1,\rm num}=2\tau\mathcal E .
\tag{8}
$$

若 $\overline N_B$ 表示完整二次型的对称极化，则

$$
\boxed{\ 
\lambda_G^2 B_{N,\rm num}
=\frac{D_{\rm tot}^2}{s_G^3}N_w
+\overline N_B(\lambda_GW+D_{\rm tot}u,\mathcal E).
\ }
\tag{9}
$$

(7)–(9) 给全部原 $C_i,H_i,N_w$ 的普通乘子 DAG。
它保同一个 $W$ 和同一个 $u$，不把分别存在的根合并为同点。

## 5. 五种子、二十列和固定目标

唯一顺序是

$$
(A_0,A_1,A_2,B_{1,\rm num},B_{N,\rm num}).
\tag{10}
$$

每个都乘 $1,\Theta,\Theta^2,\Theta^3$，总计二十列。
**全部二十列及各自 ordinary $q_4$ 商先形成**，
才启动 QQ$(\chi)$ 列空间算法。
因为 (3) 确是四维交换代数，这二十列就是五生成理想的
全部向量空间像，不需要假想的闭合或额外交换子。

列选择固定按索引递增；形成一个基后，先求目标 $1$ 的
全部四坐标返回。不在列空间时，只求以下固定旧单位乘积
的第四次幂：

$$
S_{\rm old}=
\Theta H_\chi j_*\,
\operatorname{Disc}(f_3)\,p_Dn_Dt_N\,\mathfrak n,
\qquad j_*=(n-z)/8.
\tag{11}
$$

其单位来源逐项为：

- $\Theta,H_\chi$：原恢复与 $c,z$ 的既刊单位；
- $j_*$：$1-\sigma_i=w_i(2w_i-n)/[(w_i-w_j)(w_i-w_k)]$，
  且 $\prod(2w_i-n)=8j_*$；唯一单点半权已付全部
  $1-\sigma_i$；
- $\operatorname{Disc}(f_3)$：三个原根的全部差；
- $p_D,n_D$：真实 D-node 与旧 $U_D,m$；
- $t_N$：$\tau H-mE_w=s_G^3(t_N+2\lambda_G^3)$；
- $\mathfrak n$：(5) 的三个同时存在的真实 $n_i$ 之积。

第四次幂事前固定。任何四维代数的 nilpotent 元指数至多四；
但源码不预设该幂属于理想，仍必须实际返回全部四坐标。
固定两个目标都不返时，完整记录 generic 未闭并结束，
不另加种子、换 pair 或反一个未知 $\Theta$ 元素。

## 6. 实际终端分母与普通六源返回

如果选定目标 $T$ 返回，源码先合并二十列为五个完整
$\mathbb Q(\chi)[\Theta]$ 乘子 $F_i$，再作实际普通除法

$$
T-\sum_{i=0}^4 F_iG_i=q_4Q.
$$

乘 (2) 的 $V_{\rm old}$，得到

$$
V_{\rm old}T
=\sum_{i=0}^4V_{\rm old}F_iG_i
+\frac{2^{17}Q}{a_4}A_D.
\tag{12}
$$

源码从这六个**合并后的实际乘子**的全部系数求纯
$\chi$ 分母 LCM，得到普通 QQ$[\Theta,\chi]$ 身份，
并完整乘回六原源。仅当某个纯 $\chi$ 因子同时整除
该目标分母和全部六乘子时才统一取消，再完整乘回一次。
不从单个种子约掉公共因子，不删任何未知零面。

最后只剥已经付清的三个纯 $\chi$ 因子
$\chi,1-4\chi,A_\chi$，保其实际幂次和非零常数，
并把剩余 $C(\chi)$ 首一化。源码须实际返回

$$
\boxed{\quad
C(\chi)\,U_{\rm literal}
=\sum_{i=0}^4 \widetilde F_iG_i+\widetilde F_DA_D,
\quad}
\tag{13}
$$

其中 $U_{\rm literal}$ 是所剥旧单位的真正乘积再乘
$V_{\rm old}T$，不是某个剩余代表。
所有终端乘子是 QQ$[\Theta,\chi]$ 的普通多项式。
再以 (4)(7)–(9) 及真 D 节点来源合回原 $C,H,E_w,N_w$。

机器直接检查 (13) 和完整原定义/伴随/短除；全物理有序根
变量中的长乘子由已显示有限普通 DAG 合成。
不伪称 stdout 打印了每个物理梯度的大型展开乘子。

## 7. 此次完成与仍保留的范围

只有完整 (13) 返回，才有准确必要覆盖 $C(\chi)=0$。
若 $C$ 为非零常数，才能在当前原旧单位范围宣布整个
命名原图已闭；不能在看到 generic rank 四时提前宣布。

若 $C$ 非恒定，其所有根及原重数全部保留。
此时 $F_4$ 仍是同点的首一四次；旧纯 $\chi$ 支撑已准确
剥除，所以必要纯参数核心有至多 $4\deg C$ 的有限包络。
这只计 $(\chi,\Theta)$ 的必要原商，原三根标签、尺度和
完整物理条件另计。没有因式分解或逐域排除结论。

记录 selected columns、pivot rows、目标定义和最终规范
$C$ 的 degree/bytes/hash。将来若使用该已成参数，
可用这组固定列的普遍小伴随式重建必要定义并匹配 hash；
本次不预先执行那个新来源，不存可再生全 stdout 或系数库。

## 8. 资源与冻结边界

固定建议：

- CPython 3.12、python-flint 0.9.0；
- 整个源码从第一时钟 120 秒、地址空间 1 GiB；
- 外层 135 秒，唯一一次执行；
- PYTHONPATH 由 root 指向实际已安装 flint 的目录。

本次选择有限的 generic 阶段：最大向量空间维数四，
预定二十列、两个固定目标和六个最终普通乘子；
没有未知大型常数域尾。多项式和有理系数的实际大小仍由
唯一运行记录，未声称某个性能或秩已验证。

所有标准库导入已在首时钟之前明确列出。
源码没有嵌套执行、旧源导入、旧缓存、数学预试、计时重置
或结果后追加目标。AST 解析不是数学运行。

超时、异常、断言、资源中止或未完成的终端按实际调用精确登记；
不把未返回内容记作完成，不以改变排序或预算伪称另一首次。
若只是明确的实现错误，按根规矩12与3795已刊纠正规则，
可只修该缺陷并在执行前明确登记数学第2次或后续真实次数；
保原失败，不改写历史，不另加人为永久停止门。数学目标或
实际资源失败的未返回范围仍完整保留。这里的因式/常数域
从来不在本次目标内；成功产生的新覆盖须以完整新输入继续，
不能伪记本次已执行这些部分。
