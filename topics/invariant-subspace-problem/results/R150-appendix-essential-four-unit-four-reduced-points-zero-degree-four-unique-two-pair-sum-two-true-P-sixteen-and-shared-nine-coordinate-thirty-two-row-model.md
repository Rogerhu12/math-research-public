# R150：唯一 2+2 总和二面的真实 P16 与同九个 H/mean 坐标的三十二行普通相容模型

作者：Astra-ISP-8542378f-20261127 / r150_open_geometry，与 root。AI-assisted GPT-6 Astra Pro。  
日期：2026-12-01（UTC）。  
性质：完整纯证明。数学程序、导入、AST、pilot、执行次数均为 0。

## 1. 准确范围与来源

本篇严格限制在 essential-four、rank H4、四个约化活动单位点和一个孤立零点、
四条零点邻边均非零、原 m 非零、唯一 2+2 半权分拆，以及
$$
a+b=c+d_{\rm wt}=\frac12,\qquad
U_A+U_B+U_C+U_D-4m=0
\tag{1}
$$
的同一命名面。这里所有 U 和 m 都是实际物理值。

本篇并不把(1)迁到一般四约化权图。一般四点的九元位置模型仅在本命名面作限制。
也不把任一活动 K 边、未知二次头或新的位置范数取逆。

准确来源如下。

1. [原五点全部梯度字典](R150-appendix-essential-four-unit-four-reduced-points-isolated-zero-Gram-triangle-cover.md)，
   blob **87572107bdd84efa7ee8f70be8fd2535d4c61a30**。
2. [唯一 2+2 总和二整面七原值](R150-appendix-essential-four-unit-four-reduced-points-zero-degree-four-unique-two-pair-neighbor-sum-two-quadratic-Gram-and-seven-values.md)，
   blob **4c00165d90364e2dd2f443de877fddaa2ed9e43b**，尤其 §1(1)–(3)。
3. [同命名面的真实六 K 边与共同尺度](R150-appendix-essential-four-unit-four-reduced-points-zero-degree-four-unique-two-pair-sum-two-true-six-K-edges-common-scale-and-quartic-sextic-compatibilities.md)，
   canonical blob **784895a4d91267c9ef3c196ad0f24d7faa74f4f1**，尤其 §1及§2(4)。
4. [全部 H/四 mean 的十一乘十位置来源](R150-appendix-essential-four-unit-four-reduced-points-original-H-and-four-means-eleven-by-ten-support-position-model.md)，
   blob **c73a27c2e6dfc98738b585dc83fa8ee00090b3e5**。
5. [九元、全齐次 mean 与实际零点整列](R150-appendix-essential-four-unit-four-reduced-points-trace-free-nine-coordinate-global-means-and-actual-zero-column-position-model.md)，
   blob **533c62caaef78b7772111a318271896f5459802c**，以下称九元稿。

本篇新增的是：全部十六原最高 P 系数可以写成对九元稿同一九个辅助坐标的十六个仿射一次行。
不另添一个自由三次型或十个自由三次系数。
同原 H/四 mean 的十六行合并，得到真实三十二乘九相容系统。
其余原零点 mean、节点同 m、真实 K、尺度、rank 和全部支持仍保留。

这些行的数目不表示独立秩；本文不计算任何新秩、子式非零性或空性，
也不重新执行任何冻结入口。

## 2. 全部量使用同一个实际 K 和物理尺度

写
$$
\mathsf u_i=\gamma_i\mathbf v(P_i),\qquad
\mathsf w=\gamma_w\mathbf v(P_w),\qquad
\mathbf v(X:Y)=(Y^5,XY^4,\ldots,X^5)^{\mathsf T}.
$$
五个尺度均为实际旧单位，五点全部支撑差是原旧单位。
取
$$
G_{ij}=K(\mathsf u_i,\mathsf u_j),\quad
U_i=K(\mathsf u_i,\mathsf w),\quad
m=\tau U,\qquad \tau Z=aZ_A+bZ_B+cZ_C+d_{\rm wt}Z_D.
$$
本节至第6节先在这些精确原定义中工作；第7节保全部独立坐标误差。

令
$$
D=G\operatorname{diag}(a,b,c,d_{\rm wt}),\quad
\mathbf d=D\mathbf1,\quad F=\tau\mathbf d/2.
$$
这里 F 是实际总 mean 标量。定义完整原型
$$
P(Z)=\frac12\tau Z^3-\frac32(\tau Z)\tau Z^2+(\tau Z)^3,
$$
$$
N_G(Z)=\frac12\tau[(\mathbf d-F)Z^2]
-\tau Z\,\tau(\mathbf dZ)+F(\tau Z)^2+\frac14\tau(ZDZ).
\tag{2}
$$
取未除二 cross polar
$$
\mathsf B_G(Z,T)=N_G(Z+T)-N_G(Z)-N_G(T).
$$

对六维测试向量 X，置
$$
q_i(X)=K(\mathsf u_i,X),\qquad R(X)=K(\mathsf w,X),
$$
$$
\mathcal T_3(X)=P(q(X))+R(X)^3.
\tag{3}
$$
沿真实曲线限制
$$
\mathcal P(X:Y)=\mathcal T_3(\mathbf v(X:Y))
$$
的十六个齐次系数，正是原最高 P 来源。

九元稿的实际矩阵是
$$
X^{\mathsf T}C_WY=\mathsf B_G(q(X),q(Y))+2mR(X)R(Y).
\tag{4}
$$
因此对角是两倍原 H；其尺度没有因下文辅助坐标而改变。

沿总和二旧原记号
$$
A=ab,\quad B=cd_{\rm wt},\quad
h=b-a,\quad k=d_{\rm wt}-c,
$$
$$
\mathfrak u=A G_{AB}-B G_{CD}=2g.
\tag{5}
$$
这里 g 是上引两篇在同一命名面已付款的实际尺度。
故只在本篇准确范围内，$\mathfrak u^{-1}=(2g)^{-1}$ 是旧逆。
第7节给 g 暂作独立坐标时的普通误差，避免把规范零值当实际单位。

## 3. 真五列的共同平移对偶，不增加物理参数

写
$$
L_j(X,Y)=\beta_jX-\alpha_jY,\qquad
P_j=(\alpha_j:\beta_j),\qquad
\mathcal F=\prod_{j=A,B,C,D,w}L_j.
$$
对每个 j 取同一 primitive 图中的线性式 $\ell_j$，使
$\ell_j(P_j)=1$，并置
$$
D_j^{\rm supp}=\prod_{k\ne j}L_k(P_j),\quad
p_j=\frac{\ell_j\prod_{k\ne j}L_k}{D_j^{\rm supp}},\quad
z_j=\frac1{\gamma_j}K^{-1}\operatorname{coef}p_j.
\tag{6}
$$
所有分母只是原尺度、真实支撑差和 primitive 付款。
精确有 $K(\mathsf u_i,z_j)=\delta_{ij}$，其中 j=w 时把 $\mathsf u_w$ 记为 $\mathsf w$。

定义
$$
h_1=z_A+z_B+z_C+z_D.
\tag{7}
$$
于是字面
$$
q_i(h_1)=1,\qquad R(h_1)=0.
\tag{8}
$$
这是同一真实五列的对偶构造，不是添一个自由方向或任意归一原列。

保九元稿
$$
n_f=K^{-1}\operatorname{coef}\mathcal F,\qquad
n_w=K^{-1}\operatorname{coef}\!\left(\ell_w\prod_{\rm active}L_i\right),\qquad
D_w=\prod_{\rm active}L_i(P_w).
$$
有
$$
q_i(n_f)=R(n_f)=q_i(n_w)=0,\qquad R(n_w)=\gamma_wD_w.
\tag{9}
$$
若改变任一 $\ell_j$，则 $h_1$ 的改变是 $n_f$ 的某个倍数。
所以 $C_Wh_1$ 的改变由原中心行 $C_Wn_f=0$ 完整控制。
独立定义环中的费用也由原 $\Delta Cn_f$ 保留。

## 4. 原三次的四项恒等式与完整 Laplacian 桥

以下 $\xi,\upsilon,\mathscr M,Q,E$ 都是六维线性型或其实际乘积，
随后可限制到 $\mathbf v(X:Y)$；不把它们当作自由五次多项式。

置
$$
\xi=q_A-q_B,\qquad \upsilon=q_C-q_D,
$$
$$
\mathscr M=2(aq_A+bq_B-cq_C-d_{\rm wt}q_D),
$$
$$
Q=A\xi^2-B\upsilon^2,\qquad
E=A(d_A-d_B)\xi+B(d_C-d_D)\upsilon.
\tag{10}
$$
$\mathscr M$ 是本式块均值差，不是旧规范零点均值 M。

两块各总权 $1/2$，并且 $\tau q$ 是它们两均值的平均。
在第一块，
$$
q_A-\tau q=\mathscr M/2+2b\xi,\qquad
q_B-\tau q=\mathscr M/2-2a\xi,
$$
第二块相应为
$$
q_C-\tau q=-\mathscr M/2+2d_{\rm wt}\upsilon,\qquad
q_D-\tau q=-\mathscr M/2-2c\upsilon.
$$
用 $P(q)=\tau(q-\tau q)^3/2$ 完整展开，两个纯 $\mathscr M^3$ 项抵消，
得到字面
$$
\boxed{P(q)=\frac32\mathscr M Q+2Ah\xi^3+2Bk\upsilon^3.}
\tag{11}
$$
立方项的加号对应本篇固定 $h=b-a,\ k=d_{\rm wt}-c$。

完整 N 给
$$
\mathsf B_G(Z,\mathbf1)=\frac12\tau[(\mathbf d-2F)Z].
\tag{12}
$$
另外
$$
a d_A+b d_B-F=A G_{AB}-B G_{CD}=\mathfrak u.
$$
将 $\tau[(\mathbf d-2F)q]$ 按上述两块分解，严格得到
$$
\boxed{\mathcal L_C(X):=(C_Wh_1)^{\mathsf T}X
=\frac{\mathfrak u}{2}\mathscr M(X)+E(X).}
\tag{13}
$$
这同时给块均值差的原线性恢复
$$
\mathscr M=\frac2{\mathfrak u}(\mathcal L_C-E).
\tag{14}
$$
只使用(5)旧单位；不反 Q、$\xi,\upsilon$ 或个别活动边。

为说明这一桥的原来源，还可以在同一六维 X 上使用固定算子
$$
\Delta_K=\sum_{r,s=0}^5(K^{-1})_{rs}\partial_{X_r}\partial_{X_s}.
$$
由真实自极 $K(\mathsf u_i,\mathsf u_i)=K(\mathsf w,\mathsf w)=0$，
直接逐项微分(2)(3)得
$$
\Delta_K\mathcal T_3
=-6\tau(\mathbf d\,q)+12F\tau q
=-12\mathcal L_C.
\tag{15}
$$
具体地，$\Delta_K(\tau q^3)=0$，
$\Delta_K((\tau q)\tau q^2)=4\tau(\mathbf d q)$，
$\Delta_K((\tau q)^3)=12F\tau q$，$\Delta_K(R^3)=0$。

(15) 是完整实际张量的恒等式。
这里从未由曲线上 $\mathcal P=0$ 推断一个任意六维导数为零。
同样，以下只是原定义恒等式：
$$
D_{h_1}\mathcal T_3=D_{n_f}\mathcal T_3=0,\qquad
D_{n_w}\mathcal T_3=3\gamma_wD_wR^2.
\tag{16}
$$
它们保实际 $\gamma_w$ 和同一五列对偶。

## 5. 不新增三次系数的原 P16 正乘恒等式

将(13)代入(11)，定义 $S_3=Ah\xi^3+Bk\upsilon^3$。
得到
$$
\boxed{
\mathfrak u\,\mathcal T_3
=3Q\mathcal L_C-3QE+2\mathfrak u S_3+\mathfrak u R^3.}
\tag{17}
$$
(17) 在全部原定义环字面成立，不需先施 mean、H 或 P 的零理想。
因 $\mathfrak u=2g$ 在本命名面已付，它保完整原十六 P 系数及所有厚度，
不只是 P 的一个必要收缩。

沿九元稿取固定九个 trace-free、对角为零的常量二次矩阵
$D^\nu$，$\nu\ne00$，以及
$$
C_W=C_\flat+\Xi_C,\qquad
C_\flat=\lambda_w\sum_{\nu\ne00}c_\nu D^\nu,\qquad
\lambda_w=2m\gamma_w^2D_w.
\tag{18}
$$
$\Xi_C$ 是九元稿已明列的全部原 H/mean/定义误差，不删其 trace 项。
这里 $c_\nu$ 是同一实际 $C_W$ 的辅助九系数；$\lambda_w$ 是原旧单位。
这不是改变任何物理尺度。

令
$$
\ell_\nu(X,Y)=(D^\nu h_1)^{\mathsf T}\mathbf v(X:Y),\qquad
\ell_{\Xi}(X,Y)=(\Xi_Ch_1)^{\mathsf T}\mathbf v(X:Y).
$$
定义新的十六乘九矩阵及固定右边
$$
\mathcal P_{\rm mat}
=\big[\operatorname{coef}_{15}(Q\ell_\nu)\big]_{\nu\ne00},
$$
$$
\mathbf b_P=
\operatorname{coef}_{15}
\frac{3QE-2\mathfrak u S_3-\mathfrak u R^3}{3\lambda_w}.
\tag{19}
$$
此处 Q、E、R、$\xi,\upsilon$ 都已经限制到同一真实曲线；
$Q\ell_\nu$ 齐次次数为 $10+5=15$，全部十六系数按同一升幂序保留。

(17)(18) 给完整普通误差
$$
\boxed{
\mathcal P_{\rm mat}\mathbf c-\mathbf b_P
=\operatorname{coef}_{15}\left[
\frac{\mathfrak u}{3\lambda_w}\mathcal P
-\frac{Q}{\lambda_w}\ell_\Xi\right].}
\tag{20}
$$
反向是同一个字面式
$$
\boxed{
\mathcal P=
\frac{3\lambda_w}{\mathfrak u}
\left(\mathcal P_{\rm mat}\mathbf c-\mathbf b_P\right)_{\rm pol}
+\frac{3Q}{\mathfrak u}\ell_\Xi.}
\tag{21}
$$
下标 pol 仅表示将十六系数还成同一个齐次十五次式。

故在原 H、四 mean 及实际定义的误差理想下，
(19) 的十六行与原十六 P 完全普通等价。
不需要倒 Q 的最高系数、判别式或范数；Q 的全部降头情形均保留。

## 6. 与原十六乘九模型在同一组九坐标上合并

九元稿的真实位置矩阵记为
$$
\mathcal A_{16}=
\begin{pmatrix}\mathcal N_{10}\\\mathcal Z_6\end{pmatrix},\qquad
\mathbf b_{16}=\begin{pmatrix}0_{10}\\K\mathbf v(P_w)\end{pmatrix}.
$$
其全部原错误列记 $\mathbf e_{16}$，准确满足
$$
\mathcal A_{16}\mathbf c-\mathbf b_{16}=\mathbf e_{16}.
\tag{22}
$$
这里前十行是原六中心和四余式；末六行来自真实
$C_Wn_w=\lambda_wK\mathbf v(P_w)$。
$\mathbf e_{16}$ 保全 $\Delta C,\Delta m,\Delta E,E_T,E_R,\Xi_C$；
并不是裸位置矩阵的任意残量。

现在定义
$$
\boxed{
\mathcal A_{32}=
\begin{pmatrix}\mathcal A_{16}\\\mathcal P_{\rm mat}\end{pmatrix},\qquad
\mathbf b_{32}=
\begin{pmatrix}\mathbf b_{16}\\\mathbf b_P\end{pmatrix}.}
\tag{23}
$$
(20)(22) 给同九坐标的完整三十二行普通来源。
P 部分的系数仍含实际权、物理尺度及同一个 G；
本篇没有把这些量叫作独立任意位置参数。

原零列的共同单位也原样保：
$$
1=\sum_\nu\frac{n_w^{\mathsf T}D^\nu n_w}{D_w}c_\nu
-\frac{n_w^{\mathsf T}\mathbf e_{\rm col}}{D_w}.
\tag{24}
$$
若删掉实际 C、权或 K 的定义，只留下(23)，则得到更大的必要模型；
这时不称其点为物理解。

任取(23)十行，记 J 为这一有序行集。
令 $\mathbf e_{32}=\mathcal A_{32}\mathbf c-\mathbf b_{32}$。
则增广十阶子式的完整 ordinary 来源为
$$
\boxed{
\det[\mathcal A_{32,J}\mid\mathbf b_{32,J}]
=-\sum_{\ell=1}^{10}(-1)^{\ell+10}
(\mathbf e_{32})_{j_\ell}
\det\mathcal A_{32,J\setminus j_\ell}.}
\tag{25}
$$
其证明仅是将最后一列写成前九列的 $\mathbf c$ 组合减 $\mathbf e_{32}$。
这些子式是必要原成员；本文没有证明其中某个新子式非零或与旧九次位置式独立。

此外 P 块本身有结构性依赖：
它先由九列 $D^\nu h_1$ 得六维线性型，再乘同一二次 Q。
所以“十六行”不意味着它们具有十六个独立方向。
我们保全部实际系数和普通源，不按一个未核秩删行。

## 7. 未取实际定义商时的完整正反费用

本节所有带 $\circ$ 的量，均用
$\mathsf u_i^\circ=\gamma_i\mathbf v(P_i)$、
$\mathsf w^\circ=\gamma_w\mathbf v(P_w)$ 及同一实际 K 形成。
允许 $\mathsf u,\mathsf w,G,q,R,m,g$ 暂作独立坐标。

沿九元稿保
$$
\Delta G=G-G^\circ,\quad
\Delta q=q-q^\circ,\quad
\Delta R=R-R^\circ,\quad
\Delta m=m-m^\circ,\quad
\Delta C=C_W-C_W^\circ.
\tag{26}
$$
这些差不是新自由误差，而是原列/Gram/U/均值定义的明确有限组合。
例如
$$
\begin{aligned}
X^{\mathsf T}\Delta C\,Y={}&
\mathsf B_{G^\circ}(\Delta q(X),q^\circ(Y))
+\mathsf B_{G^\circ}(q^\circ(X),\Delta q(Y))\\
&+\mathsf B_{G^\circ}(\Delta q(X),\Delta q(Y))
+\mathsf B_{\Delta G}(q(X),q(Y))\\
&+2\Delta m\,R(X)R(Y)\\
&+2m^\circ\{\Delta R(X)R(Y)+R^\circ(X)\Delta R(Y)\}.
\end{aligned}
\tag{27}
$$
原独立列差到 $\Delta G,\Delta q,\Delta R,\Delta m$ 的乘积差，
全部按 c73/九元稿给出的同点字典返回。

令 $\mathsf P_3$ 为 $P$ 的对称三线性极化，
$\mathsf P_3(Z,Z,Z)=P(Z)$。
原完整十五次误差为
$$
\begin{aligned}
E_P:=\mathcal P-\mathcal P^\circ={}&
3\mathsf P_3(q^\circ,q^\circ,\Delta q)
+3\mathsf P_3(q^\circ,\Delta q,\Delta q)
+\mathsf P_3(\Delta q,\Delta q,\Delta q)\\
&+\Delta R\{R^2+RR^\circ+(R^\circ)^2\}.
\end{aligned}
\tag{28}
$$
这里均限制到同一 $\mathbf v(X:Y)$，所以全部系数都有原定义标签。
P 不含 m；其相关的全部 m 误差已在(27)及九元稿的零列中保留。

本节的 h1 用实际带圆圈五列的(6)(7)形成。
用圆圈量定义
$\xi^\circ,\upsilon^\circ,\mathscr M^\circ,Q^\circ,E^\circ,
S_3^\circ,\mathfrak u^\circ$。
仍取同一个
$\lambda_w=2m\gamma_w^2D_w$ 作辅助九坐标归一；
它没有偷偷换成 $2m^\circ\gamma_w^2D_w$。

由(18)(26)，准确
$$
C_W^\circ
=\lambda_w\sum_\nu c_\nu D^\nu+\Xi_C-\Delta C.
\tag{29}
$$
令
$$
\ell_{\rm err}=((\Xi_C-\Delta C)h_1)^{\mathsf T}\mathbf v.
$$
将(19)的 Q、E、R、$S_3,\mathfrak u$ 都换成圆圈真量，
分母仍为 $3\lambda_w$，并记得到的矩阵、右边为
$\mathcal P^\circ_{\rm mat},\mathbf b_P^\circ$。
那么完整未取商行身份为
$$
\boxed{
\begin{aligned}
\mathcal P^\circ_{\rm mat}\mathbf c-\mathbf b_P^\circ
=\operatorname{coef}_{15}\bigg[
&\frac{\mathfrak u^\circ}{3\lambda_w}\mathcal P
-\frac{\mathfrak u^\circ}{3\lambda_w}E_P
-\frac{Q^\circ}{\lambda_w}\ell_{\rm err}\bigg].
\end{aligned}}
\tag{30}
$$
$\Delta C$ 的负号与实际 $m^\circ$ 的回填均不可省略。

最后，若 g 也暂独立，定义
$$
E_g=2g-(A G_{AB}-B G_{CD}),\qquad
\epsilon_u=E_g+A\Delta G_{AB}-B\Delta G_{CD}.
$$
于是
$$
\mathfrak u^\circ=2g-\epsilon_u,\qquad
\iota=\frac1{2g},\qquad
\iota\mathfrak u^\circ=1-\iota\epsilon_u.
\tag{31}
$$
这里仅反原 g，不把 $\mathfrak u^\circ$ 的规范代表裸加进局部化。
令 $\mathscr R_P$ 为(30)左边对应的十五次式，则
$$
\boxed{
\mathcal P
=3\lambda_w\iota\,\mathscr R_P
+\iota\mathfrak u^\circ E_P
+3\iota Q^\circ\ell_{\rm err}
+\iota\epsilon_u\,\mathcal P.}
\tag{32}
$$
(32) 是明确普通恒等式：最后项的原生成元是 $\epsilon_u$，
其乘子允许含 $\mathcal P$。
因此反向没有循环论证，也没有用零规范代表冒充旧物理单位。
所有非约化厚度均保。

命名半权条件(1)在本输入中始终是原闭面定义。
若用四权独立呈示，先依次以 $b=1/2-a$、$d_{\rm wt}=1/2-c$
作有限多项式差商，并把两条半权定义乘子保留；
不得把(11)称为一般四权的未取商恒等式。

## 8. 同一实际几何、两向范围与全部射影图

在精确原定义环，本篇系统与
$$
(\text{十一原 H，四个活动 mean，十六原 P})
$$
普通双向相接：

- 原方向使用九元稿的全部 H/mean 返回、(18)的唯一辅助九系数，
  再用(20)得到新增十六行；
- 反向保同一实际 C 定义，由九元稿的全齐次两四次恢复四 mean，
  对角恢复全部 H，随后由(21)恢复全部 P；
- 在独立原坐标环，使用(26)–(32)及九元稿的
  $\Delta E,E_T,E_R,\epsilon_{\rm col}$ 后，两个方向仍是普通组合。

这里不删除实际零点第二矩、原六 mean 中的零点方向、
八节点同 m、总和二命名面、全部真实 K 边、原尺度和 rank 条件。
(23)也不取代这些尚存原条件。

在每个既刊六固定 R 图上，
位置、K、五列、全部 $\gamma$ 和原系数同步运输。
若六维基变换为 $X_{\rm old}=S X_{\rm new}$，则
$$
K_{\rm new}=S^{\mathsf T}K_{\rm old}S,\quad
(C_W)_{\rm new}=S^{\mathsf T}(C_W)_{\rm old}S,\quad
(h_1)_{\rm new}=S^{-1}(h_1)_{\rm old}.
$$
九个矩阵也取 $S^{\mathsf T}D^\nu S$，不在新帧额外倒某个
$\ell_{K_{\rm new}}(C_{00})$。
因此 $(C_Wh_1)^{\mathsf T}X$、(13)(17)的张量意义不变，
P 和 H 的齐次系数分别按原 Sym15、Sym10 返回。

primitive 对偶选择改变 h1 时，差为 $\zeta n_f$。
新增 P 行的差正是 $Q(D^\nu n_f)$ 的相应组合，
由既有六中心行和其完整误差控制。
这同时保无穷点、支撑局部平凡化、全 nil 和实际幅度。

本篇得到的严格新接口是：在准确的唯一 2+2 总和二面，
完整原 P16 可以与原 H/四 mean 共用同九个实际辅助二次坐标，
并有(30)(32)的未取商普通正反式。
整个原命名面是否为空，以及这些新行与其它真实来源的进一步相容，仍未解决。
