# R150：四邻原活动 Gram 的三阶子式共同单位、三边五次普通返回与 marked∞ 双中心三二次位置覆盖

作者：Astra-ISP-8542378f-20261127 / literature_deddens，与 root。AI-assisted GPT-6 Astra Pro。  
日期：2026-12-01（UTC）。  
性质：完整纯证明；数学程序、导入、AST、pilot 和数学执行均为 0。

## 1. 准确原图、来源与新增结论

本篇只在 essential-four、rank H4、四个约化活动单位点及一个不同孤立零点的原四邻图工作。真实四条零点邻值 $U_i$、同一个零点均值 $m$、实际物理幅度及全部支撑差，取该图已经支付的旧单位。活动权保持一般值；不加唯一 2+2、总和二或任意半权条件。

准确来源是：

- 原五点、同一个六维 $K$、完整 $P/N$ 与全部原系数，blob **87572107bdd84efa7ee8f70be8fd2535d4c61a30**，§1–2，特别 (4)–(7)、(15)–(21)；
- 原 H/四 mean 及全部物理定义差，blob **c73a27c2e6dfc98738b585dc83fa8ee00090b3e5**，§1–2、§9–11；本篇沿用其同图 $m$ 单位与六个 $R$ 图；
- marked∞ 的正 $Yg$、真实幅度、四邻值单位像及中心/零列完整费用，canonical **ac8c7f4e2358234ba8a10e4244014efec557045e**，§1–3、§8–9，特别 (1)–(14)、(35)–(45)。

在原实际物理定义精确成立的旧单位环上，记 $\mathcal I$ 为全部原梯度理想，$G$ 为四个活动物理列的实际 Gram。新增结论为
$$
\boxed{\mathcal I+I_3(G)=(1).}
\tag{1}
$$
这里 $I_3(G)$ 保全部三阶子式，包含非主子式。结论是普通理想身份，不只排除约化几何点。

在每个原 $R$ 图把真实零点移到无穷远后，令
$$
g(T)=T^4+g_3T^3+g_2T^2+g_1T+g_0,
$$
$$
\mathbf f=(g_0,g_1,g_2,g_3,1,0)^{\mathsf T},\qquad
\mathbf t=(0,g_0,g_1,g_2,g_3,1)^{\mathsf T}.
$$
以同帧实际 $K$ 定义
$$
\chi_0=\mathbf f^{\mathsf T}K^{-1}\mathbf f,\qquad
\chi_1=\mathbf f^{\mathsf T}K^{-1}\mathbf t,\qquad
\chi_2=\mathbf t^{\mathsf T}K^{-1}\mathbf t.
\tag{2}
$$
本篇同时给出字面的普通理想等式
$$
\boxed{I_3(G)=(\chi_0,\chi_1,\chi_2),}
\qquad
\boxed{\mathcal I+(\chi_0,\chi_1,\chi_2)=(1).}
\tag{3}
$$
这些式子只支付三头的共同理想。没有支付某个 $\chi_j$、某条活动边、$\det G$ 或原二次型 $N_G$ 的行列式。四邻原图仍未排空，位置有限性亦未由本篇证明。

### 1.1 定向去重及范围区别

已读旧叶
“the reduced four-point original Gram matrix has rank at least three”
的原范围是 essential-dimension-three、outside mean 的四点 length-four 图；它没有这里第五个孤立零点，证明使用原 nodal cubic 的纤维。不能把其付款直接迁入本图。

已读同五点的旧 no-active-leaves/connected-Gram 叶只给完整五点图的边度与连通性。本篇不重复该几何证明，而从完整 P/H 的同节点二次、三次值构造 (1) 的普通乘子。此定向核对不声称已经穷尽全库一切等价表述。

## 2. 真实物理列、同一个 K 与六维旧单位帧

沿 ac8c 的六个 $R$ 图及其标记零点变换，当前图中
$$
v(T)=(1,T,\ldots,T^5)^{\mathsf T},\qquad
u_i=\gamma_i v(x_i),\qquad w=\gamma_w e_5 .
\tag{4}
$$
标准坐标 $e_j$ 从 $j=0$ 到 $5$ 编号。所有 $\gamma_i,\gamma_w$、$x_i-x_j$ 都是原旧单位；$K$ 已按同一个 Sym5 变换运输，仍非退化，且
$$
K(v(T),v(T))=0.
$$
所以
$$
G_{ij}=K(u_i,u_j),\qquad U_i=K(u_i,w),\qquad G_{ii}=0.
\tag{5}
$$
这些是实际定义，不是自由 Gram 的附加假设。

使用六列
$$
\mathcal V=[u_1,u_2,u_3,u_4,w,e_4],\qquad
\mathscr K=\mathcal V^{\mathsf T}K\mathcal V .
\tag{6}
$$
按 (4) 的升幂坐标，直接沿第五列和末列展开得
$$
\det\mathcal V
=-\gamma_w\Bigl(\prod_{i=1}^4\gamma_i\Bigr)
   \prod_{1\le i<j\le4}(x_j-x_i).
\tag{7}
$$
因此
$$
\mathfrak d:=\det\mathscr K
=(\det\mathcal V)^2\det K
\tag{8}
$$
是有明确旧单位逆的字面值。此处没有倒四阶 $G$ 或五阶完整 Gram。$\mathscr K$ 的前五阶块准确为
$$
\widehat G=\begin{pmatrix}G&U\\U^{\mathsf T}&0\end{pmatrix}.
$$
最后一列只是补足实际六维基，完全不增加一个物理节点或 mean。

## 3. 八个同节点原源及其全系数标签

保原活动迹 $\tau X=\sum_i a_iX_i$、$\sum_i a_i=1$。以
$$
D=G\operatorname{diag}(a_i),\quad d=D1,\quad F=\tfrac12\tau d
$$
写原两个齐次型
$$
P(X)=\tfrac12\tau(X^3)-\tfrac32\tau X\,\tau(X^2)+(\tau X)^3,
$$
$$
N(X)=\tfrac12\tau((d-F)X^2)-\tau X\,\tau(dX)
       +F(\tau X)^2+\tfrac14\tau(XDX).
\tag{9}
$$
记 $P_3$ 为 $P_3(X,X,X)=P(X)$ 的对称三线性形式，记
$$
B_N(X,Y)=N(X+Y)-N(X)-N(Y)
$$
为未除二的二次极化。以下只用齐次三次与二次性质，仍始终使用 (9) 的原实际系数。

令 $g_i=G_{i,\bullet}$，定义
$$
\Pi_i=P(g_i)+U_i^3,\qquad H_i=N(g_i)+mU_i^2
\quad(1\le i\le4).
\tag{10}
$$
它们是同一个真实 $m$ 下的原 P/H 值，不能分别自由重标定。

为明确全部原标签，设
$$
\mathcal P(T)=P(q(T))+R(T)^3=\sum_{r=0}^{15}p_rT^r,
$$
$$
\mathcal H(T)=N(q(T))+mR(T)^2=\sum_{r=0}^{10}h_rT^r,
$$
其中 $q_j(T)=K(u_j,v(T))$、$R(T)=K(w,v(T))$。由 (4)(5) 直接有
$$
\boxed{\Pi_i=\gamma_i^3\sum_{r=0}^{15}p_rx_i^r,\qquad
H_i=\gamma_i^2\sum_{r=0}^{10}h_rx_i^r.}
\tag{11}
$$
因此八个值的每一个乘子都能原样乘回十六 P 与十一 H 系数。本篇未用 mean，也未把八个值当作全部原方程的替代。

下文记
$$
\mathcal J=(\Pi_1,\ldots,\Pi_4,H_1,\ldots,H_4,I_3(G)).
\tag{12}
$$
将证明 $\mathcal J=(1)$；(11) 随即给 (1)。

## 4. 一条临时活动边与字面三阶 Schur 子式

先记 $a=G_{12}$。只为书写有限差式，在形式 Laurent 环中暂写 $a^{-1}$；最后用固定 $a^5$ 清除，绝不把 $a$ 加入原旧单位集合。

对 $i=3,4$ 置
$$
\xi_i=G_{1i}/a,\qquad \eta_i=G_{2i}/a,\qquad
v_i=\xi_i g_2+\eta_i g_1,\qquad
\delta_i=g_i-v_i .
\tag{13}
$$
由 $G_{11}=G_{22}=0$ 得 $(\delta_i)_1=(\delta_i)_2=0$。对 $i,j\in\{3,4\}$ 定义实际三阶子式
$$
M_{ij}=
\det\begin{pmatrix}
0&a&G_{1j}\\
a&0&G_{2j}\\
G_{1i}&G_{2i}&G_{ij}
\end{pmatrix}.
$$
直接沿首行展开得
$$
\boxed{(\delta_i)_j=-M_{ij}/a^2,\qquad
\xi_i\eta_i=M_{ii}/(2a^3).}
\tag{14}
$$
第二式用的是原 $G_{ii}=0$。所有 $M_{ij}$ 均是 (12) 中真实 $I_3(G)$ 的成员，不能只保主子式。

## 5. 同节点二次与三次值恢复真实 Ui，不选平方根或立方根

令
$$
W_i=\xi_iU_2+\eta_iU_1.
$$
保以下完整有限差：
$$
D_{P,i}=P_3(\delta_i,g_i,g_i)
       +P_3(\delta_i,g_i,v_i)
       +P_3(\delta_i,v_i,v_i)=P(g_i)-P(v_i),
$$
$$
D_{N,i}=\tfrac12 B_N(\delta_i,g_i+v_i)=N(g_i)-N(v_i).
\tag{15}
$$
每项都含一个 (14) 的明确原三阶子式因子。

定义
$$
\begin{aligned}
R_{3,i}={}&\Pi_i-\xi_i^3\Pi_2-\eta_i^3\Pi_1-D_{P,i}\\
&-3\xi_i\eta_i\bigl[
 \xi_iP_3(g_2,g_2,g_1)+\eta_iP_3(g_2,g_1,g_1)
 +U_1U_2W_i\bigr],
\end{aligned}
$$
$$
\begin{aligned}
R_{2,i}={}&H_i-\xi_i^2H_2-\eta_i^2H_1-D_{N,i}\\
&-\xi_i\eta_i\bigl[B_N(g_2,g_1)+2mU_1U_2\bigr].
\end{aligned}
\tag{16}
$$
二次、三次完整展开分别给字面身份
$$
\boxed{R_{3,i}=U_i^3-W_i^3,\qquad
R_{2,i}=m(U_i^2-W_i^2).}
\tag{17}
$$
因此
$$
\boxed{
U_i-W_i=
\frac{R_{3,i}-(W_i/m)R_{2,i}}{U_i^2}.}
\tag{18}
$$
分母 $m,U_i$ 都是原四邻旧单位。没有逆 $W_i$、$\xi_i$ 或 $\eta_i$，没有通过约化点上挑根决定两种比例相同。

### 5.1 精确 a 分母界

这里区分“实际表达的分母”与“原源乘子的分母”。

- $\xi_i,\eta_i,v_i,\delta_i,W_i,U_i-W_i$ 的实际表达只含至多一个 $a^{-1}$。
- 将 $\delta_i$ 用 (14) 写回原子式时，源乘子为 $a^{-2}$。
- (15) 的三次差乘子至多 $a^{-4}$，二次差乘子至多 $a^{-3}$。
- (16) 的三次混合项用 $M_{ii}/(2a^3)$，再乘至多一次 $\xi_i,\eta_i,W_i$，故至多 $a^{-4}$；二次混合项至多 $a^{-3}$。
- (18) 的 $W_iR_{2,i}/m$ 至多 $a^{-4}$。

所以 (18) 给出的每个 $\mathcal J$ 原源乘子至多含 $a^{-4}$。所有其余分母只是 $\mathbb Q$ 常数和已经指定的旧单位。

## 6. 六帧行列式给固定 a 五次普通返回

对 $\mathscr K$ 同时作两次行操作
$$
{\rm row}_i\longmapsto{\rm row}_i-\xi_i{\rm row}_2-\eta_i{\rm row}_1,
\qquad i=3,4.
\tag{19}
$$
行列式仍是 $\mathfrak d$。新第 $i$ 行准确为
$$
F_i+\zeta_i e_6^{\mathsf T},
$$
$$
F_i=((\delta_i)_1,\ldots,(\delta_i)_4,U_i-W_i,0),
$$
$$
\zeta_i=K(u_i,e_4)-\xi_iK(u_2,e_4)-\eta_iK(u_1,e_4).
\tag{20}
$$
这里六帧行坐标临时从 1 到 6 编号；$e_6^{\mathsf T}$ 是末位行，与 (4) 的原标准列 $e_5$ 不混。

以 $\mathcal D(A,B)$ 表示保持 $\mathscr K$ 原第 1、2、5、6 行，而第 3、4 行为 $A,B$ 的行列式。由末方向重复时行列式为零，
$$
\mathfrak d=
\mathcal D(F_3,F_4)+\zeta_4\mathcal D(F_3,e_6^{\mathsf T})
+\zeta_3\mathcal D(e_6^{\mathsf T},F_4).
\tag{21}
$$
更明确地，
$$
\begin{aligned}
\mathfrak d
={}&\sum_{j=1}^{5}(F_3)_j
 \bigl[\mathcal D(e_j^{\mathsf T},F_4)
       +\zeta_4\mathcal D(e_j^{\mathsf T},e_6^{\mathsf T})\bigr]\\
&+\zeta_3\sum_{j=1}^{5}(F_4)_j
        \mathcal D(e_6^{\mathsf T},e_j^{\mathsf T}).
\end{aligned}
\tag{22}
$$
对选出的 $(F_i)_j$ 使用 §5.1 的原源表达，其分母至多 $a^4$；方括号及另一行的实际表达只需再付至多一个 $a$。因此
$$
\boxed{
a^5\mathfrak d
=\sum_i A_i\Pi_i+\sum_i B_iH_i
 +\sum_{|I|=|J|=3}C_{IJ}\det G[I,J]}
\tag{23}
$$
的全部系数均属于未倒 $a$ 的原旧单位环。系数的精确定义是依 (13)–(18)、(22) 展开，再整体正乘 $a^5$；没有只记录理想所属而丢弃父乘子。

关键是 (22) 每项只把一条 $F_i$ 当作源，另一条保实际分母 $a^{-1}$。不把两条源的 $a^{-4}$ 误相乘成新的 $a^{-8}$ 费用。

### 6.1 a 为零或幂零时的合法性

(13)–(23) 可先在仅前四个活动对角为零的普遍对称六阶矩阵、任意三次型与二次型系数的多项式环中推导；末补列 $e_4$ 的自项保持任意，不置零。只把形式参数 $U_i,m$ 局部化。该环中 $a$ 是独立参数。乘 $a^5$ 后所有负次幂完全消失，(23) 成为字面多项式身份，再代入实际物理矩阵与 (9)。

因此它在任意含幂零的原底环上成立，包括 $a=0$。此处没有从某个已经含零因子的环中取消 $a$。

最后用 (8) 的旧逆，(23) 给
$$
\boxed{a^5\in\mathcal J.}
\tag{24}
$$

## 7. 三条 incident 边的全厚度拼合

将 §4–6 按活动指标重排，分别用于
$$
a_2=G_{12},\quad a_3=G_{13},\quad a_4=G_{14}.
$$
同一六帧行列式在同时重排行、列后保持不变，故得到三个明确普通身份
$$
a_j^5\in\mathcal J\quad(j=2,3,4).
\tag{25}
$$
这里仍未支付任一单边。

令 $p=P(g_1)$。由于 $G_{11}=0$，$p$ 是三个 $a_j$ 的齐次三次多项式。于是 $p^5$ 的每个单项式总次数为 15；若三个指数都至多 4，总次数只能至多 12。因此可按“第一个指数至少 5 的 $j$”把全部单项式分组，定义有限多项式 $B_j$ 使
$$
p^5=\sum_{j=2}^{4}a_j^5B_j .
\tag{26}
$$
这是整数次数的逐单项式分组，保持所有权系数，不需要任何约化假设或因式选择。

又由 $\Pi_1=p+U_1^3$，
$$
\boxed{
U_1^{15}
=\Pi_1\sum_{r=0}^{4}U_1^{3(4-r)}(-p)^r-p^5.}
\tag{27}
$$
将 (25) 的三个普通身份代入 (26)(27)，再乘旧 $U_1^{-15}$，便得到
$$
\boxed{
1=\sum_i\mathcal A_i\Pi_i+\sum_i\mathcal B_iH_i
+\sum_{|I|=|J|=3}\mathcal C_{IJ}\det G[I,J].}
\tag{28}
$$
每个乘子由前述有限差商、行列式展开及单项式分组完整定义。用 (11) 展开八节点值即为全部原二十七系数加真实三阶子式的普通返回，证明 (1)。

因此在每个几何点上活动 $G$ 的秩至少为三；普通结论 (28) 还排除整个三阶子式理想的幂零厚面。

## 8. 三阶子式到同 K 双中心三二次式的精确字典

继续使用 §2 的实际六帧。令
$$
Z=\bigl(\mathscr K^{-1}\bigr)_{\{5,6\},\{5,6\}}.
$$
这里 5、6 是六帧的末两坐标。直接评价 $g(x_i)=x_ig(x_i)=0$、$g_4=1$，得
$$
\mathcal V^{\mathsf T}\mathbf f=e_6,\qquad
\mathcal V^{\mathsf T}\mathbf t=\gamma_we_5+g_3e_6.
\tag{29}
$$
所以
$$
\begin{pmatrix}\chi_0&\chi_1\\\chi_1&\chi_2\end{pmatrix}
=
R^{\mathsf T} ZR,\qquad
R=\begin{pmatrix}0&\gamma_w\\1&g_3\end{pmatrix},
\quad\det R=-\gamma_w.
\tag{30}
$$
两向完整坐标为
$$
Z_{66}=\chi_0,\quad
Z_{56}=(\chi_1-g_3\chi_0)/\gamma_w,
$$
$$
Z_{55}=(\chi_2-2g_3\chi_1+g_3^2\chi_0)/\gamma_w^2.
\tag{31}
$$
因此 $I_1(Z)=(\chi_0,\chi_1,\chi_2)$，仅用旧 $\gamma_w$ 逆。

### 8.1 全三阶子式都属于 I1(Z)

对任意活动行集、列集 $I,J\subset\{1,2,3,4\}$，$|I|=|J|=3$，完整可逆六阶矩阵的互补子式恒等式给
$$
\det G[I,J]
=(-1)^{\sum I+\sum J}\mathfrak d\,
 \det\bigl(\mathscr K^{-1}[J^c,I^c]\bigr).
\tag{32}
$$
互补集均含末两坐标 5、6 与一个活动坐标。该三阶行列式的每个 Leibniz 单项式都至少含一个 $Z$ 条目：末两行若均不用末两列，则只有一个活动列可用，不能构成排列。因此 (32) 逐项给
$$
I_3(G)\subseteq I_1(Z).
\tag{33}
$$
这已经给全部普通乘子；没有把只对域的秩等价当作环上身份。

### 8.2 Z 的三个条目都属于 I3(G)

每个 $Z_{rs}$ 是一个五阶互补子式乘 $\pm\mathfrak d^{-1}$。该五阶子式具有形状
$$
\det\begin{pmatrix}G&a\\ b^{\mathsf T}&d\end{pmatrix}
=d\det G-b^{\mathsf T}\operatorname{adj}(G)a.
\tag{34}
$$
(34) 是对任意 $G$ 的多项式身份，不用 $G^{-1}$。伴随矩阵的每项是三阶子式，$\det G$ 沿一行展开也属于 $I_3(G)$。因此
$$
I_1(Z)\subseteq I_3(G).
\tag{35}
$$
(30)–(35) 证明 (3) 中第一条精确理想等式。把 (32)(31) 的乘子代回 (28)，即得第二条普通单位证书。

三条 $\chi$ 只依同帧的实际 $K$ 和完整四次系数。四根均保留；无需对某个活动根取嵌入，也不倒 $g_0$、$g_3$ 或某个新位置头。

## 9. 与 marked∞ 同 C 双核的准确接合

沿 ac8c 的原呈示，记 $J_K=K^{-1}$，
$$
n_f=J_K\mathbf f,\qquad n_w=J_K\mathbf t,\qquad
\lambda=2m\gamma_w^2.
$$
令 $C^\flat$ 是同九元、同物理尺度的实际二次矩阵代表，并保持完整误差
$$
E=C^\flat n_f,\qquad
Y=C^\flat n_w-\lambda Ke_5.
\tag{36}
$$
置
$$
\mathscr B=J_KC^\flat J_K-\lambda e_5e_5^{\mathsf T}.
$$
利用 $\mathbf f_5=0$、$\mathbf t_5=1$，未取商即有
$$
\boxed{\mathscr B\mathbf f=J_KE,\qquad
\mathscr B\mathbf t=J_KY.}
\tag{37}
$$
E、Y 的所有真实费用正是 ac8c (35)–(39) 的同一原定义差和原 H/mean 返回。本篇 (2) 的配对使用 $J_K$，不是在 (37) 的共同核中再次计算 $\mathscr B$ 配对。

(3) 给这一完整原关联新增一个纯位置三图覆盖
$$
D(\chi_0)\ \cup\ D(\chi_1)\ \cup\ D(\chi_2).
\tag{38}
$$
它来源于完整原 P/H 节点，而非单由十三条 H/mean 线性行推出。因此若后继只保裸十三行或十四行，必须额外保原 P 与 (28) 的完整节点来源；不得把 (38) 免费附给一个已删 P 的更大必要模型。

本篇也没有证明 $\mathscr B$ 的秩为四。零活动边和原二次型退化仍保留。排除的是实际四维活动子空间的 K-Gram 三阶子式同时为零，即其二位正交补的 K 限制全零面。

## 10. 原定义误差、全部无穷远及普通回升

### 10.1 独立 Gram/列坐标的费用

以上首先在 (4)(5)(9) 精确定义的呈示中证明。若原输入把列、Gram、邻值或 $m$ 暂写为独立变量，须加入 c73a §10–11/ac8c §8 的原定义误差，并把全文按同一映射拉回。

为使这里的规则完全显式，对任意有限多项式 $F(X_1,\ldots,X_N)$，令
$$
X^{[j]}=(X_1,\ldots,X_j,\bar X_{j+1},\ldots,\bar X_N).
$$
则
$$
F(X)-F(\bar X)
=\sum_{j=1}^{N}(X_j-\bar X_j)
 \frac{F(X^{[j]})-F(X^{[j-1]})}{X_j-\bar X_j}.
\tag{39}
$$
每个商是逐幂差的有限多项式。全文的 P 三次、N 二次、行列式、(26) 和三条 $\chi$ 的差都用 (39) 返回；所有混合项均保。

对旧单位的实际像，不把一个尚未付费的几何代表逆元另加入原环。具体可先把全部有限分母合成旧支持乘积 $S$ 的某个正幂，再把本篇证书写成
$$
\bar S^N=\sum_\nu C_\nu(\bar X)F_\nu(\bar X).
$$
用 (39) 返回各项；随后用原 $S$ 的旧逆及完整差幂
$$
\boxed{
S^N-\bar S^N=(S-\bar S)
   \sum_{r=0}^{N-1}S^{N-1-r}\bar S^r}
\tag{40}
$$
得到未取定义商的普通 1。$S-\bar S$ 自身是全部原单位像误差的逐因子有限差，故也有明确原标签。

若原输入只保一个旧逆见证 $S v=1-\epsilon_S$，则再用
$$
1-(Sv)^N=\epsilon_S\sum_{r=0}^{N-1}(Sv)^r
\tag{41}
$$
返回该旧逆费用。形式边 $a=G_{12}$ 不属于旧支持乘积：它已经在 (23) 清掉，没有一个需伪装成旧逆的活动边。

(39)–(41) 连同 (11) 给未取定义商的原 P/H、列/尺度和 K 标签返回。所有有限多项式的完整交项均保，且没有只带理想所属说明而未绑定父乘子的新增逆元。

### 10.2 所有原 R 图的普通覆盖

本篇的标记无穷远帧来自 ac8c (1)–(6)。对原支撑五次 $\mathcal F$ 已有
$$
\sum_{j=0}^{5}\zeta_j\mathcal F(R_j)=1.
\tag{42}
$$
每个图均使用同一物理变换，原先在无穷远的任何活动点也由该六图覆盖。$m,G,U$ 是原实际标量/张量；活动代表的全部单位尺度同时运输，不能只移动支撑而保错误的 K。

若需要在未局部化的总原环写一条证书，对每个图将 (28) 的有限旧图分母清掉，得
$$
\mathcal F(R_j)^{N_j}\in\mathcal I+I_3(G)
$$
和全部显式父乘子。$N_j$ 可定义为 (4)、(7)、(11)、(13)–(28) 实际有限表达代入该图后的最大负分母次数，乘子即同一表达正乘该幂，不需任何数学计算或新的选择。

令 $N=1+\sum_j(N_j-1)$，将 (42) 的 N 次幂逐单项式展开；每项都有某个 $\mathcal F(R_j)$ 指数至少 $N_j$。按最小该 j 分组并代入其证书，就得到总原环上的普通 1。若某图 $N_j=0$，它已直接给全局 1，可立即结束该拼合。这一有限正幂接合不要求底环约化。

对 (3) 的三头在各图使用相应实际 K 与完整 $\mathbf f,\mathbf t$。两图上的列都是活动四空间的整个二位 annihilator 的基，因此按旧单位的可逆二阶基变换作 congruence；(31)–(35) 更直接把每图三头都等同于原 $I_3(G)$。所以无需猜三头各自的跨图倍率。

## 11. 结论及保持开放的范围

已经完整得到：

- 原四邻完整图上的 $\mathcal I+I_3(G)=(1)$；
- 每图三个实际位置二次式的共同单位及其与全部三阶子式的精确普通等价；
- 三条临时 incident 边各用五次正乘、三次值再用五次有限分组的完整原返回；
- 全部旧 R 图、原物理尺度、定义误差和非约化厚度的保留。

本篇没有把该三头覆盖升级成位置有限、$\det G$ 单位、某条活动边单位或 $N_G$ 非退化。没有使用 strict 2+2 的额外单位，也没有触碰 unit211 4171 已冻结的任何线性代数或终端尾。未登记、未执行一个新数学计算。

静读核验范围：root 与 r150_open_geometry 已分别全文读取本篇 512 换行原稿，独立手核原节点来源、Schur/同 m 恢复、五次正乘、三边普通拼合、实际六帧、Jacobi 两向、双核字典及六 R 图/定义误差。唯一文字修订是 §6.1 明确只置前四活动对角为零，末补列自项任意；所有数学公式不变。各自旧源只按实际定点读取范围使用，不扩大为全部前置库重审。没有数学执行。
