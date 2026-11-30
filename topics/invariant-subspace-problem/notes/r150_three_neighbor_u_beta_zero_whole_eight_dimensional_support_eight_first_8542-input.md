# R150 新 FIRST：u=beta=0 全八维原呈示、全部 96 列及事前固定实际 S^8

作者：Astra-ISP-8542378f-20261127 / stable_kernel_return，与 root。AI-assisted GPT-6 Astra Pro。  
日期：2026-11-30（UTC）。  
状态：源码与本输入均为静态准备，数学调用 **0 次**。没有 import、AST、pilot、样本、数值检查、符号预运行或旧目标调用。

## 0. 固定目标、资源与范围

固定源码：
[r150_three_neighbor_u_beta_zero_whole_eight_dimensional_support_eight_first_8542.py](r150_three_neighbor_u_beta_zero_whole_eight_dimensional_support_eight_first_8542.py)。

这是一般三邻、原 m 非零、完整活动 K4 上 **u=beta=0** 的新完整目标。原 c=3−2n 头面已经普通排除；本次使用其真单位，把原 D 首一四次及第二条完整 mean 的首一二次保持为同一个八维呈示。

唯一目标预先固定为
$$
\boxed{S^8}
\tag{0}
$$
在全部十二原来源生成的理想中的普通返回。S 是第4节固定列出的实际原单位分子之积；不在运行中选择支持子集、幂次、源顺序或另一个目标。先形成全部12原值，再返回全部96列，之后只进行一次固定列序的 QQ(n) 线性求解。

内限 **120秒、1GiB**，外层 **135秒**。first time 在 time import 后立即读取；信号限时覆盖其余 import、依赖加载、全部物理定义、源生成、96列、目标构造、线性代数及最终普通返回。无外部计算输入、缓存数学文件或旧流程依赖；只使用 Python 标准库及 python-flint。

可能的结论只有：

- 得到完整普通返回，清出的实际纯 n 因子仍非恒定：只付必要纯 n 覆盖；
- 完整普通返回且删去本图已付纯 n 因子后只余常数：付整个 u=beta=0 原面为空；
- 固定 S^8 不在此次 QQ(n) 列张成中：保未决，不换目标；
- 实际资源或程序中止：只保存已经真实返回的阶段，后尾未付。

不因必要覆盖而声称整个 u0、一般三邻或原 ISP 完成。程序不分解新的纯 n 覆盖，不进入任何常数域，不处理另一个零面。本次与已刊 uα0 C3 目标不同，也不调用其入口。

## 1. 已刊原来源与原图

直接依赖：

1. [一般 n 非零完整原矩阵与首一 D 二次源](../results/R150-appendix-essential-four-unit-four-reduced-points-zero-degree-three-nonzero-weight-sum-full-original-matrix-and-monic-quadratic-source.md)；
2. [u0 完整三 mean 与保头线性来源](../results/R150-appendix-essential-four-unit-four-reduced-points-zero-degree-three-neighbor-sum-one-three-original-quadratics-and-head-preserving-linear-source.md)；
3. [u=beta=0 真 D 首一四次及原 mean 首一二次恢复](../results/R150-appendix-essential-four-unit-four-reduced-points-zero-degree-three-neighbor-sum-one-beta-zero-original-quartic-and-monic-mean-quadratic.md)，原稿 blob 5d8dead40ffe6421706a8e9df549f40bf506d04b；
4. [u=beta=0 的 c=0 整头面普通排除](../results/R150-appendix-essential-four-unit-four-reduced-points-zero-degree-three-neighbor-sum-one-beta-zero-c-leading-face-exclusion.md)，原稿 blob 4dff0f14853c835ef8f619bde219f89f18aab830，已刊 f01dab825fa66d2e5e51a6592ac0f9b81af5f554；
5. [完整原五点梯度字典](../results/R150-appendix-essential-four-unit-four-reduced-points-isolated-zero-Gram-triangle-cover.md)。

这些是同一实际原图，不把四邻、旧零权和或 uα0 的附加单位移入。特别，本输入不使用 uα0 的 2n+1 或一次头 ell。

仍记
$$
d=1-n,\quad R=2n-1,\quad c=3-2n=1+2d.
$$
原 n,d,R,z、活动权、三邻值及其差、三邻值减1、六条 K4 边、原 m 都已在当前图付款。u0 上原来源给 Q,kappa 单位；本 beta0 上原 PD 直接给 alpha 单位：
$$
1=\frac{\alpha(3dz+2dn\alpha^2)}{2nz^2}
+\frac{2P_D}{nRz^2}.
\tag{1}
$$
c 的单位来自引用4的完整普通1，而非将第二 mean 的头零面删去。

## 2. 全厚度的实际参数恢复与两条首一原桥

在已付 alpha 后才令
$$
s=2nz/\alpha,\quad k=s-3d,\quad
s=k+3d,
$$
$$
\alpha_0=\frac{ks}{4dn^2},\quad
z_0=\frac{ks^2}{8dn^3}.
\tag{2}
$$
全部原误差是
$$
\alpha-\alpha_0=-\frac{2P_D}{dnR\alpha^2},\quad
z-z_0=-\frac{2(z/\alpha)P_D}{dnR\alpha^2}.
\tag{3}
$$
另外
$$
\lambda+\frac{dR}{2n}=-\frac{2N_w^0}{zn},\quad
J-\frac z2-\alpha(Rn\alpha-d^2/n)=E_D/R.
\tag{4}
$$
故源码使用恢复后的 (2)、lambda=−dR/(2n)、J=z/2+alpha(Rn alpha−d²/n)，不会丢掉原厚度。恢复前后的每个多项式差由有限差商乘(3)–(4)；有理式先按实际已付分母清算。

恢复后
$$
Q=\frac{Rz(k+d)}{4d},\qquad
\kappa=\alpha(1-4d-2k).
\tag{5}
$$
所以 k、s、k+d、1−4d−2k 都有真正原来源。以下不以四次或二次的共轭 norm 代替这些实际单位。

原四次：
$$
K_4=
2d^2k(k^2+2dk+dn)+2d^3cn
-Rk(k+3d)(k+d)(1-4d-2k),
$$
$$
\boxed{q_k=K_4/(2R)=G_k(N_D-dP_D),\quad
G_k=\frac{8dnk}{R^2\alpha^2}.}
\tag{6}
$$
k4 头恰为 2R，因此 qk 真首一。

令 a=−d/(2n)，b=eta/R，
$$
B_1=-6J+ca-dc\alpha+2dz,
$$
$$
C_1=8nJ^2-3aJ+\frac{d^3\alpha}{n}
-\frac{dR\alpha^2}{2}+\frac{zd^2(d-\tfrac14)}{n^2}.
$$
已付 c 后，完整第二 mean 给
$$
\boxed{
q_b=b^2+(B_1/c)b+C_1/c
=G_b E_v,\quad G_b=1/(Rc),\quad
E_v=\tau_\triangle(v\mathscr E).}
\tag{7}
$$
(2)代回后，qb 系数是 k 的多项式，其分母仅含纯 n 的已付 n,d,c；原桥另含 R。qk 分母也只有已付 R。

源码从完整原四点定义形成全部12来源之后，才逐式检查(6)–(7)、全部三个 mean 及 PD 原式。这里不是把论文中的必要多项式直接当成未经原返回的新源。

## 3. 真三点代数、四点原算子与全部12来源

u0 的实际三点代数基为 (1,v,e)，e=v²−v：
$$
v^2=v+e,\quad ve=z-2znv,\quad
e^2=-z+zv-2zne.
$$
迹与物理 Gram：
$$
\tau_\triangle1=n,\quad \tau_\triangle v=\tfrac12,\quad
\tau_\triangle e=0,
$$
$$
H=\begin{pmatrix}
n&1/2&0\\1/2&1/2&0\\0&0&-zR/2
\end{pmatrix},\quad
H^{-1}=\begin{pmatrix}
2/R&-2/R&0\\-2/R&4n/R&0\\0&0&-2/(zR)
\end{pmatrix}.
\tag{8}
$$
真正内部算子为
$$
A=\begin{pmatrix}
a-b&a+b-2J&-zRa\\
2nb-2da&-a-b+4nJ&-RJ\\
J/z-d&a+J/z&2b-4nJ
\end{pmatrix}.
\tag{9}
$$
本 beta0 的实际 D 列 T=alpha+e，mu=n alpha。完整四点算子是
$$
D_{\rm full}=
\begin{pmatrix}
A&d(\alpha,0,1)^\mathsf T\\
(n\alpha,\alpha/2,-zR/2)&0
\end{pmatrix}.
\tag{10}
$$
原行
$$
G(v)=((1,v,e)AH^{-1},\,\alpha+e),\qquad
G_D=(\alpha,0,1,0).
$$
源码实际检查 HHinv=I、AHinv 对称和内部原对角为0。令完整四点 one=(1,0,0,1)，dvec=Dfull one、F=tau(dvec)/2，保完整原定义
$$
N(Y)=\tfrac12\tau((dvec-F\,one)Y^2)
-\tau(Y)\tau(dvec\,Y)+F(\tau Y)^2+\tfrac14\tau(YD_{\rm full}Y),
$$
$$
P(Y)=\tfrac12\tau Y^3-\tfrac32\tau Y\,\tau Y^2+(\tau Y)^3.
\tag{11}
$$
原完整 mean 为
$$
\mathscr E=e_{\rm row}-2D_{\rm full}dvec-2dvec^2+4F\,dvec.
\tag{12}
$$
源码通过真正原行平方形成 e_row，不由选中的 trace 逆造。

设 N(G)=N0+Nv v+Ne e、P(G)=P0+Pv v+Pe e。固定12源及顺序：

| index | 完整原来源 |
|---:|---|
| 0 | 原零点 Nw |
| 1 | 原 ED |
| 2 | 原 PD |
| 3 | 原 ND |
| 4 | E0=tau_triangle(E) |
| 5 | Ev=tau_triangle(vE) |
| 6 | Ew=tau_triangle((e+2zn)E) |
| 7 | N0 |
| 8 | Nv−Ne |
| 9 | P0−2z Nv |
| 10 | Pv−2(1−2zn)Nv |
| 11 | Pe−2Nv |

每个源先约成实际 RAW_i=NUM_i/DEN_i，实际 DEN_i 逐个核只含第4节旧支持。恢复后若 Nw、ED、PD 真为0，仍保对应来源、原标签和最终零乘子。其余源不因重合或依赖删除。

五节点来自同一个原 M=4m³，实际关系为 M+Nv=0；不独立选择立方根。原物理11H、16highest、Gram点条件和实际边条件仍全部必需。此程序是它们的真实必要来源排除，不称上述12等价于原全部物理系统。

## 4. 字面实际支持 S，每个因子的来源

先固定
$$
S_{\rm old}=n\,d\,R\,c\,k(k+3d)(k+d)(1-4d-2k).
\tag{13}
$$
数值常数/规范化的非零有理倍数不影响单位。前四因子由第1节与引用4；k、k+3d由(1)–(3)；末二因子由原 Q、kappa 的(5)付款。

增加四个 **实际原物理值的分子**，不使用任何 beta 或 k 共轭 norm：

1. Nv。真 Hi=0 给 N(G_i)=−4m³ vi²。vi²=vi+ei，所以 Nv=Ne=−4m³。原 m 为单位，故实际 Nv 为单位。这要用同一个原 m 的节点，不能从五个已消 m 组合单独反推。
2. det(A)。A在实际点基中是内部零对角 Gram 乘原活动权对角，因此
   $$
   \det A=2a_1a_2a_3G_{12}G_{13}G_{23}.
   $$
   当前完整K4的三内部边及三个原权都是已付单位。
3. det(MT)，MT是(8)同三点代数中乘以 T=alpha+e 的矩阵。真正
   $$
   \det M_T=\prod_{i=1}^3T(v_i)=G_{1D}G_{2D}G_{3D}.
   $$
   这是三条原D边乘积，非定义四次/二次的 norm。
4. 实际邻值三次的判别式
   $$
   \mathcal D_v
   =z[-4+z(4n^2+36n-27)-32n^3z^2]
   =\prod_{i<j}(v_i-v_j)^2.
   \tag{14}
   $$
   原三邻值差已付，所以此实际值为单位；这里没有假定每个 k 四次根对应一个原非退化点。

四值均由实际原矩阵形成，先检查它们的实际约分分母属于(13)。然后固定
$$
\boxed{
S=S_{\rm old}\,
\operatorname{num}(Nv)\,
\operatorname{num}(\det A)\,
\operatorname{num}(\det M_T)\,
\operatorname{num}(\mathcal D_v).}
\tag{15}
$$
源码采用 Rat 的确定性有理规范化并逐个保留12个因子。S仅以字面积和有限DAG表达，省去无必要的大乘积展开。每因子都给 profile，不输出系数。

若一个实际原单位分子在整个恢复模型中恒零，原局部化本身已为零；此情况仍保全部12源和96列，程序不会以零分母取逆。最终 S=0 的普通恒等式配实际单位付款仍构成排空，等价于真实 inverse relation 1−iota·0=1。没有由某一未付头恒零推出这一点。

## 5. 八维完整呈示与固定 S^8 的理由

在 QQ(n) 上定义
$$
\mathcal A=\mathbb Q(n)[k,b]/(q_k,q_b).
\tag{16}
$$
qk 首一 k4，qb 首一 b2。先对 b 除，再对 k 除，唯一余式基固定为
$$
\mathcal B=(1,k,k^2,k^3,b,kb,k^2b,k^3b).
\tag{17}
$$
这是真八维代数，允许零因子和重根；没有把任一多项式当成可约/不可约字段，也没有选嵌入。因为两个多项式首一，全部代数厚度保持。

令 J 是原12分子的像生成的理想。商 A/J 维数至多8。如果它在 S 处局部化为零，S在该有限维商中幂零；乘法算子的幂零指数至多8，故 S^8 属于J。反向显然。这就是预先固定幂8的理由，不是运行后根据某些根或秩选出的幂。

每个理想元素都由
$$
B_j\,NUM_i,\quad i=0,\ldots,11,\quad j=0,\ldots,7
\tag{18}
$$
这96列的 QQ(n) 线性组合给出，因为 B 是整代数的向量基。固定先 source index，再按(17)的 basis index。目标若不在此完整张成中，不改列或增加幂。

QQ(n) 只用于有限线性表示。任何新纯 n 头的逆都在最后清回；不据它声称那个头的零纤维为空。

## 6. 全96列的展开 ordinary 原返回

每列对固定两首一源作完整除法：
$$
B_j NUM_i=R_{ij}+Q^k_{ij}q_k+Q^b_{ij}q_b.
\tag{19}
$$
源码使用 QQ(n)[k,b] 的普通字典乘法，逐次减首项，随后实际检查完整(19)，不是仅检查余式坐标为0。除法只使用两个固定首一头1；各系数实际纯 n 分母另核属于(13)。

使用(6)–(7)，每一列都直接检查十二原值恒等式
$$
\boxed{
R_{ij}=B_jDEN_i\,RAW_i
+dG_kQ^k_{ij}\,RAW_2
-G_kQ^k_{ij}\,RAW_3
-G_bQ^b_{ij}\,RAW_5.}
\tag{20}
$$
标签可能同 index 重合，源码按加法累积，不覆盖。全部12乘子包括0都保留。每个(20)的有理函数实际乘回完成后才算该列返回。

只有全部96列已返回，程序才形成和求解目标。输出每原来源8列阶段及最终96列总计、完整列 profile 的散列；没有隐藏少列先试。

## 7. S^8 的完整有限乘法证书

程序维护一个**普通表示**
$$
X=r+q_kC_k+q_bC_b,
\tag{21}
$$
其中 r 为(17)余式，X是已固定的实际支持前缀积或其平方。Ck,Cb以有显式实际分母的有限DAG保存。

对下一个实际多项式因子 F，先完整返回
$$
F=f+q_ka_k+q_ba_b,\qquad
rf=r'+q_kb_k+q_bb_b.
$$
然后按普通身份更新
$$
XF=r'+q_k(C_kF+r a_k+b_k)
          +q_b(C_bF+r a_b+b_b).
\tag{22}
$$
两个新基等式都由完整首一除法乘回。这不把高次数整体展开，也不忽略商项。

全部12支持因子累积为S后，固定做三次平方。若
r²=r'+qk bk+qb bb，则
$$
X^2=r'+q_k[C_k(X+r)+b_k]
          +q_b[C_b(X+r)+b_b],
\tag{23}
$$
因为 X²−r²=(X−r)(X+r)。程序保真正的 X+r，不能仅用2r代替。三次后恰为
$$
S^8=r_*+q_kC^*_k+q_bC^*_b.
\tag{24}
$$
所有余式乘积在八坐标内实际展开和验算；所有DAG乘法只接这些已经乘回的恒等式。没有对S或其任何根作逆运算。目标商的实际分母最终也核属于(13)。

## 8. 一次固定 QQ(n) 线性求解及不丢纯 n 零面

全96列按固定顺序扫描；每列用已存主元行消去，选剩余最小坐标作主元。每个新主元向量都保存其原96列组合，且实际核对组合；零列依赖也实际核对。所有96列扫描后，才对(24)的r*作同一基底消去，自由系数固定取0。

若残量非零，输出固定目标未决，不换幂/列/源。否则得到
$$
r_*=\sum_{i,j}x_{ij}(n)R_{ij}.
$$
只取这些**最终实际有理系数的分母**之最小公倍式 Dn，得到
$$
Dn\,r_*=\sum y_{ij}(n)R_{ij},\quad y_{ij}\in\mathbb Q[n].
\tag{25}
$$
式(25)全部八坐标实际乘回。中间主元的任何未知因子都没有被宣称原单位；若中间逆在最终系数中消去，式(25)本身已在其零面合法。若仍存在，则保在 Dn 的必要覆盖中。

此阶段不分解Dn，不试某个 n 值，不舍弃 n 头零面。

## 9. 最终十二原标签、实际分母与普通有限DAG

将(20)乘 yij 求和，再加(24)两个真实原桥，得到
$$
Dn\,S^8=\sum_{i=0}^{11}A_i\,RAW_i.
\tag{26}
$$
具体在十二原标签和的基础上只加：
$$
A_2\gets A_2-Dn\,dG_kC^*_k,\quad
A_3\gets A_3+Dn\,G_kC^*_k,\quad
A_5\gets A_5+Dn\,G_bC^*_b.
\tag{27}
$$
这给全部符号及方向。没有将原 PD/ND 合并丢 tag，零源仍留位。

Ai 的有限DAG有显式实际分母 di。所有 di 均由(13)支付；Dn 已在(25)乘回，不需要把任何未知 n 因子付成单位。取
$$
D_{\rm actual}=\operatorname{lcm}_{A_i\ne0}(d_i DEN_i).
$$
每个 exact division 都乘回，Dactual也实际核属于(13)。最终是字面普通多项式恒等式
$$
\boxed{
\sum_{i=0}^{11}
 \left(\operatorname{num}(A_i)
       \frac{D_{\rm actual}}{d_iDEN_i}\right)NUM_i
=D_{\rm actual}\,Dn\,S^8.}
\tag{28}
$$
式(28)的括号是多项式DAG，绝不是有未付分母的域内等式。源生成、两个原桥、96个(20)、每个(22)–(23)基等式、(25)及每个最终 exact denominator quotient 都实际返回。最终大式用这些普通和/乘法规则组成有限证书，不另全展开其全局多项式。输出会明确全局目标未展开、全部基身份已展开，以及DAG节点数/规则数/散列。

不输出完整系数、多项式切片、编码系数、任何 coefficients 文件或其他数学 artifact。散列及次数只为这次实际返回定位，不作为未执行恒等式的替代。

## 10. 必要覆盖与成功判定

只从 Dn 删去明确已付的
$$
n,\quad 1-n,\quad 2n-1,\quad 3-2n
$$
的公共因子，逐次整除乘回，不分解其余部分。写 Dn=U_n Copen，则Un实际付款，所有未知纯 n 因子仍保Copen。

(28)配S、Dactual、Un的真实原单位给整个 u=beta=0 面的必要 Copen。若Copen为常数，则整个面ordinary1；若非恒定，只付它的全部零纤维必要覆盖，不付其中任一字段或分支的空性。

本次不外推一般 u0、不支付一般图的 c、也不把所有12必要来源当原物理充要条件。原目标始终只有(0)，不含重跑C3、旧κ/C51/C65字段、标量移位根或Haar旧目标。

## 11. 实施与历史边界

源代码只复用既审的普通有理数、三点乘法、完整原N/P/mean定义模式，以及精确多项式基础函数；没有读取、import、exec、调用任何旧数学源码或旧目标入口。新k/b恢复、八维单首一除法、96列、真实支持S^8和最终QQ(n)返回都在同一个新调用内形成。

本稿交付时数学调用0；所有结果字段都是待第一次实际返回的判定规则。根端登记后统一运行。若有确定实现错误，保实际发生的历史，由根端明确决定更正续行；本输入不自设“任何可修错误永久冻结”的新权限规则，也不自动扩展目标或预算。


## 12. 本次不可变源定位

- 源 Git blob：2fc0f765a31abd4911ff349b0e4566ebeb5b2db7；
- 源字节数：38504；
- 源 SHA256：6a34b85a1c0bce64f1165619091d8ad09613f07b0433308551dfb62b51a2f835；
- create 后已 fetch，完整文本字节一致；
- 数学执行仍为0；此散列只是静态文本定位，不是数学返回。
