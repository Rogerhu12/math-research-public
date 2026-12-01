# R150：原四 mean 的全齐次恢复、无迹九元位置呈示与真实零点整列

作者：Astra-ISP-8542378f-20261127 / r150_open_geometry，与 root。AI-assisted GPT-6 Astra Pro。  
日期：2026-12-01（UTC）。  
性质：完整纯证明；数学程序、导入、AST、pilot 和数学执行次数均为 0。

## 1. 原图、前置与本篇范围

仍在同一 essential-four、rank H4、四个约化活动单位点加孤立零点的原图。
固定 K、五个真实物理尺度、全部支撑差、四个活动权和零点均值 m 沿原图已付。
原最高十六系数、全部十一 H、六 mean、实际 K 边、同 m 节点及所有定义关系均保留。

准确前置：

- 原 H、四 mean 和支撑五次的 11×10 完整位置稿，blob **c73a27c2e6dfc98738b585dc83fa8ee00090b3e5**；
- 其中固定十阶子式非恒零的纯证明，blob **3935cfb8798f048520b77711eecc6f75f9e81e7f**；
- 原五点及全部梯度字典，blob **87572107bdd84efa7ee8f70be8fd2535d4c61a30**，§1–2。

本篇新增三个互相连接的原接口：

1. 原四 mean 的加权和就是实际双五次矩阵的固定 K-trace，因而十个辅助 quadric 系数可降到一个真正自由的九元常量空间。
2. 两个相互关联的齐次四次在所有无穷点上普通恢复四 mean，不需要先倒支撑五次首项。九元矩阵有一个明确非零的九次最大子式。
3. 实际零点给完整六分量列身份，而不止一个共同单位标量；归一后的必要位置系统是一个保真实定义的 16×9 仿射线性系统。

这些仍是原必要位置条件。除所述非零多项式外，不求秩分层、根或因式，不宣称其余原相容已经完成、位置有限或原图为空。矩阵单独的可解性不等于物理解。

## 2. 实际 K-trace 是四 mean 的普通组合

沿前稿记
$$
u_i=\gamma_i v(P_i),\quad w=\gamma_wv(P_w),\quad
G_{ij}=K(u_i,u_j),\quad U_i=K(u_i,w),
$$
$$
\tau X=\sum_i a_iX_i,\quad \sum_i a_i=1,\quad
D=G\operatorname{diag}(a_i),\quad d=D1,\quad F=\tau d/2,\quad m=\tau U.
$$
$v(X:Y)=(Y^5,XY^4,\ldots,X^5)^{\mathsf T}$，K 完全不变。
完整二次型、未除二极化和实际双五次为
$$
N_G(X)=\frac12\tau((d-F)X^2)-\tau X\,\tau(dX)
+F(\tau X)^2+\frac14\tau(XDX),
$$
$$
B_G(X,Y)=N_G(X+Y)-N_G(X)-N_G(Y),
$$
$$
W(T,t)=B_G(q(T),q(t))+2mR(T)R(t)
=v(T,1)^{\mathsf T}C_Wv(t,1).
\tag{1}
$$
其中 $q_i=K(u_i,v)$、$R=K(w,v)$，均是同一真实极式。

定义固定有理线性泛函
$$
\ell_K(C)=\operatorname{tr}(K^{-1}C).
$$
将 (1) 以 $K^{-1}$ 收缩，$G_{ii}=K(u_i,u_i)=0$ 和 $K(w,w)=0$ 给
$$
\boxed{
\ell_K(C_W)
=-2\tau d^2+4F^2+\tfrac12\operatorname{tr}(D^2)
=4Q_2=\tfrac12\sum_i a_iE_i.}
\tag{2}
$$
这里
$$
Q_2=F^2-\tfrac12\tau d^2+\tfrac18\operatorname{tr}(D^2),\quad
E_i=\sum_j a_jG_{ij}^2-2(Dd)_i-2d_i^2+4Fd_i.
$$

完整收项是：极化的对角项含 $G_{ii}$ 而为零；两个交项各给 $-\tau d^2$；
$2F\tau X\tau Y$ 给 $2F\tau d=4F^2$；
最后半个 D 项给 $\operatorname{tr}(D^2)/2$。
零点项给 $2mK(w,w)=0$。
另一方面 D 自伴，故 $\tau(Dd)=\tau d^2$，直接求 $\sum a_iE_i$ 得 (2)。
本式没有增加一个新 mean，也不使用自由 Gram。

## 3. 差商最高系数和全无穷的两个四次

记原支撑五次
$$
\mathcal F(X,Y)=\prod_{i=1,2,3,4,w}L_i(X,Y),\qquad
L_i=\beta_iX-\alpha_iY,\qquad f(t)=\mathcal F(t,1)=\sum_{r=0}^5f_rt^r.
$$
沿前稿，$n_f=K^{-1}\mathbf f$，对任意对称 C 定义
$$
\mathcal R_f(C;t)
=\sum_{l,j}(K^{-1}C)_{lj}d_l(t)t^j
-f(t)\sum_{j>l}(K^{-1}C)_{lj}t^{j-l-1},
\quad
d_l(t)=\sum_{r>l}f_rt^{r-l-1}.
$$
这是字面至多四次多项式。其最高系数有普遍恒等式
$$
\boxed{
[t^4]\mathcal R_f(C)
=f_5\ell_K(C)-(CK^{-1}\mathbf f)_5.}
\tag{3}
$$
证明中若 $A=K^{-1}C$，最高项恰为
$f_5\sum_{l=0}^4A_{ll}-\sum_{l=0}^4f_lA_{l5}$；
再用 $f^{\mathsf T}A=(CK^{-1}f)^{\mathsf T}$ 即得 (3)。
没有对 $f_5$ 作局部化。

在精确真实定义环，$C_Wn_f=0$。
置
$$
\vartheta=\ell_K(C_W)=\tfrac12\tau E,\qquad
\mathscr R(t)=\mathcal R_f(C_W;t),\qquad
\mathscr S(t)=t\mathscr R(t)-\vartheta f(t).
$$
由 (3)，$\deg\mathscr S\le4$。前稿的完整齐次 identity 给
$$
\boxed{
\begin{aligned}
\mathscr R_h(X,Y)&=\tfrac12\sum_i a_iE_i\beta_i\,\mathcal F/L_i,\\
\mathscr S_h(X,Y)&=\tfrac12\sum_i a_iE_i\alpha_i\,\mathcal F/L_i.
\end{aligned}}
\tag{4}
$$
这里下标 h 表示齐次四次化。第二式也可直接由
$$
X\mathscr R_h-Y\mathscr S_h=\vartheta\mathcal F
$$
及 $X\beta_i-L_i=\alpha_iY$ 得到；除 Y 是字面多项式除法。

对每个活动点，在原 primitive 代表中取
$r_i\alpha_i+s_i\beta_i=1$，并记
$$
D_i=\prod_{j\ne i}L_j(P_i).
$$
$D_i$ 是实际支撑差的旧单位，包括零点因子。
评价 (4) 得全齐次普通反向
$$
\boxed{
E_i=\frac{2}{a_iD_i}
\{r_i\mathscr S_h(P_i)+s_i\mathscr R_h(P_i)\}.}
\tag{5}
$$
即使 $\beta_i=0$，第二个四次保留该活动 mean；
即使 $\alpha_i=0$，第一个四次保留它。
这不是先对约化点集选分支，而是原 unimodular 坐标的普通 identity。

因此在实际定义下，中心六行、$\ell_K(C_W)$ 与
$\mathcal R_f(C_W)$ 的前四个系数共同恢复全部四 mean。
首项由 (3) 返回，不能删去 trace 后在 $f_5=0$ 声称同样的反向。
全部六原 mean 的付款仍由前稿的真实五列左逆与原向量身份给出；
零点 $E_w$ 不由本四条自动删除。

## 4. 真正自由的九元固定空间

沿前稿用十个固定矩阵
$$
C^{ij}=\operatorname{coef}((T-t)^2b_{ij}),\quad
b_{ii}=T^it^i,\quad b_{ij}=T^it^j+T^jt^i,\quad0\le i\le j\le3.
$$
它们是 $v(t)^{\mathsf T}Cv(t)=0$ 的全部对称矩阵的常量基。
设 $C^{00}=C_a$。原 K 的逆直接给
$$
(K^{-1})_{02}=0,\qquad (K^{-1})_{11}=1/128,\qquad
\boxed{\ell_K(C_a)=-1/64.}
\tag{6}
$$
其余九个下标按 $01,02,03,11,12,13,22,23,33$ 的原次序排列。
对每个 $\nu\ne00$ 固定
$$
\boxed{D^\nu=C^\nu+64\ell_K(C^\nu)C_a.}
\tag{7}
$$
每个 $D^\nu$ 的对角多项式和 K-trace 都字面为零。
它们在任意 Q 底环上构成该双零空间的自由九元基：
若 $C=\sum b_\nu C^\nu$ 且 trace 为零，
其 $C_a$ 系数唯一为 $64\sum_{\nu\ne00}\ell_K(C^\nu)b_\nu$。
这里仅用固定非零有理常数，没有倒一个原参数头。

取前稿固定 $S_k$，满足 $v(t)^{\mathsf T}S_kv(t)=t^k$。
写
$$
h_k=[t^k](2\mathcal H),\quad
C^\sharp=C_W-\sum_kh_kS_k,\quad
e_{\rm tr}=\ell_K(C^\sharp).
$$
定义
$$
C^\flat=C^\sharp+64e_{\rm tr}C_a,\qquad
\Xi_C=\sum_kh_kS_k-64e_{\rm tr}C_a.
$$
则字面
$$
\boxed{
C_W=C^\flat+\Xi_C,\qquad
C^\flat=\sum_{\nu\ne00}b_\nu D^\nu.}
\tag{8}
$$
$e_{\rm tr}=\tfrac12\tau E-\sum h_k\ell_K(S_k)$ 在精确定义环中有原标签，
所以 $\Xi_C$ 的每项都属于原 H/mean 理想。
十个中的第一个系数是由此普通消去的，未反其原值。

## 5. 十行九列的完整原系统与全部普通误差

定义固定 10×9 位置矩阵
$$
\mathcal N(\mathbf f)=
\left[
\begin{array}{c}
D^\nu n_f\\
[t^0]\mathcal R_f(D^\nu)\\
[t^1]\mathcal R_f(D^\nu)\\
[t^2]\mathcal R_f(D^\nu)\\
[t^3]\mathcal R_f(D^\nu)
\end{array}
\right]_{\nu\ne00}.
\tag{9}
$$
全部条目仍对实际五次系数齐次一次。

未取独立物理定义商时，沿前稿用圆列定义星值，
保 $\Delta C=C_W-C_W^\circ$、$\Delta E_i=E_i-E_i^\circ$ 及完整 m 误差。
就地定义两个明确原费用
$$
E_T=\ell_K(\Delta C)-\tfrac12\sum_i a_i\Delta E_i,
$$
$$
E_R(t)=\mathcal R_f(\Delta C;t)
-\tfrac12\sum_i a_i\Delta E_i\beta_i\,\mathcal F(t,1)/L_i(t,1).
\tag{10}
$$
其每项沿前稿 (40)–(43) 为实际列、尺度、K、m 与 mean 的有限差。
于是完整
$$
\ell_K(C_W)=\tfrac12\tau E+E_T,\qquad
\mathcal R_f(C_W)=\tfrac12\sum_i a_iE_i\beta_i\mathcal F/L_i+E_R.
\tag{11}
$$
(8) 的准确 trace 源为
$$
e_{\rm tr}=\tfrac12\tau E+E_T-\sum_kh_k\ell_K(S_k).
$$
因此以下不是只在矩商中的零式：
$$
\boxed{\mathcal N\mathbf b=\mathbf r_9,}
\tag{12}
$$
前六项为
$$
\Delta C\,n_f-\Xi_Cn_f,
$$
后四项为
$$
[t^j]\left[
\tfrac12\sum_i a_iE_i\beta_i\mathcal F/L_i
+E_R-\mathcal R_f(\Xi_C)\right],\quad 0\le j\le3.
\tag{13}
$$

全无穷反向 (5) 也保精确费用：先以
$\mathscr R=\mathcal R_f(C_W)-E_R$、
$\vartheta=\ell_K(C_W)-E_T$
构造 $\mathscr S=t\mathscr R-\vartheta f$，
再用 (5)。这两个量已由 (11) 精确具有 (4) 的原 E 表达式，
所以其最高项相消是字面身份，不在有误差时直接丢掉一个 t5 头。

仍用前稿
$$
p_w^{\rm hom}=\ell_wg_4,\quad
\ell_w(P_w)=1,\quad g_4=\prod_{\rm active}L_i,\quad
n_w=K^{-1}\operatorname{coef}p_w^{\rm hom},\quad D_w=g_4(P_w).
$$
其原单位是 $\Omega_w=2m\gamma_w^2D_w^2$，且
$$
n_w^{\mathsf T}C_Wn_w=\Omega_w+E_{\rm prim},
\quad
E_{\rm prim}=n_w^{\mathsf T}\Delta Cn_w-2\Delta m\gamma_w^2D_w^2.
$$
由 (8) 得九个实际系数的共同单位
$$
\boxed{
1=\sum_{\nu\ne00}
\frac{n_w^{\mathsf T}D^\nu n_w}{\Omega_w}b_\nu
+\frac{n_w^{\mathsf T}\Xi_Cn_w-E_{\rm prim}}{\Omega_w}.}
\tag{14}
$$
任取 (9) 九行形成 $\mathcal N_J$，普通伴随给
$$
\boxed{
\begin{aligned}
\det\mathcal N_J={}&
\mathbf u_9^{\mathsf T}\operatorname{adj}(\mathcal N_J)(\mathbf r_9)_J\\
&+\det\mathcal N_J
\frac{n_w^{\mathsf T}\Xi_Cn_w-E_{\rm prim}}{\Omega_w}.
\end{aligned}}
\tag{15}
$$
因此全部十个九阶子式均在完整原理想中，保原 nil，不仅在 radical 中。
不能把这些子式单独替代 (8)、(12) 和实际 C 定义。

## 6. 一个明确非零的齐次九次子式

固定 $\mathcal N_0$ 为 (9) 的六中心行加余式 $t^0,t^1,t^2$ 三行，
只删最后的 $t^3$ 行，令
$$
\mathscr D_9=\det\mathcal N_0.
$$
沿前篇已完整手展的形式输入
$f_*=54t^2-4t^3+5t^4$（其系数向量为 $K e_2$），
在 $\mathbb F_7$ 中先取原十个 C 系数
$(a,b,c,d,e,f,g,h,i,j)$。
中心六行消去
$a=b=i=0,e=c,f=d,h=2g$ 后，
剩余 $(c,d,g,j)$。
前篇原 $K^{-1}C$ 表另给
$$
\boxed{\ell_K(C)=3c+6d+5g+6j\pmod7.}
\tag{16}
$$
为独立核此式，所用对角项依次是
$3c,\ 2c+3d+6g,\ 0,\ 2c,\ 3c+3d+6j,\ 6g$，
其和就是 (16)。

在原十列中，加入末 trace 行并取
六中心、余式前三行、trace 共十行，记该矩阵为 $\widehat{\mathcal M}$。
中心消去后余 4×4 是
$$
\begin{pmatrix}
1&5&0&0\\
3&1&5&0\\
4&6&3&2\\
3&6&5&6
\end{pmatrix}.
\tag{17}
$$
它的行列式为 1 模 7：减第一行相应倍数后，
余 3×3 为
$\left(\begin{smallmatrix}0&5&0\\0&3&2\\5&5&6\end{smallmatrix}\right)$，
行列式为 $50=1$。

中心六主元的乘积仍为 −2，列排列符号仍为正，
故 $\det\widehat{\mathcal M}=5\bmod7$。
现在作固定列变换
$$
(C_a,C^\nu_{\nu\ne00})\longmapsto(C_a,D^\nu_{\nu\ne00}).
$$
其行列式为 1，末 trace 行变为 $(-1/64,0,\ldots,0)$。
按末行第一列展开，符号为负，准确
$$
\det\widehat{\mathcal M}=\mathscr D_9/64.
$$
因此
$$
\boxed{\mathscr D_9(\mathbf f_*)=5\bmod7,\qquad
\mathscr D_9\ne0\ \text{于 }\mathbb Q[f_0,\ldots,f_5].}
\tag{18}
$$
所有分母仅固定 2、5，故此约化合法。
(18) 和 (15) 给真正非零的齐次九次原位置必要式；
仍只是支撑位置 proper hypersurface 条件，不给有限或空性。

前篇十次子式也有一个不涉及原商的字面解释：
对六中心加四余式的十行，作同一列变换，
其矩阵是 $[\mathbf l(\mathbf f),\mathcal N(\mathbf f)]$，
其中 $\mathbf l$ 是 $C_a$ 的那一列。
沿第一列展开，原十次行列式是十个九次最大子式的
固定线性系数组合。这里没有反任一九次子式，
也不宣称各子式之间不存在进一步公因子或关系。

## 7. 实际零点给六个整列来源

前篇只用过 $n_w^{\mathsf T}C_Wn_w$ 的标量。
完整 (1) 还直接给
$$
\boxed{
C_Wn_w=\lambda_w K v(P_w),\qquad
\lambda_w=2m\gamma_w^2D_w.}
\tag{19}
$$
证明是每个实际 q 的系数与 $n_w$ 配对为零，
而 R 的配对恰为 $\gamma_wD_w$；
故 (1) 剩下
$2m(\gamma_wD_w)\,\gamma_wKv(P_w)$。
$\lambda_w$ 是原 m、真实尺度及支撑差的乘积，已经付款。
本篇没有改 K、G、w 的物理尺度；下面只归一一个辅助矩阵。

若更换满足 $\ell_w(P_w)=1$ 的 primitive 线性式，
其差是 $cL_w$，则 $n_w$ 改为 $n_w+cn_f$。
由原中心行，(19) 的改变仍有同一普通来源。
因此 (19) 不依赖一个未记录的新中心选择。

保独立定义时，(19) 的精确错误向量为
$$
\epsilon_{\rm col}
=\Delta C\,n_w-2\Delta m\,\gamma_w^2D_wKv(P_w),
$$
$$
\boxed{C_Wn_w=\lambda_wKv(P_w)+\epsilon_{\rm col}.}
\tag{20}
$$
其两处 m 同时保持实际值；
$\Delta C$ 保全 q/R/Gram 的线性及二次交项，
不能把规范零代表误充原单位。

## 8. 真正的 16×9 仿射位置输入

置 $c_\nu=b_\nu/\lambda_w$，这是已付量下辅助系数的可逆重标度，
不是把某个真实活动列或固定 K 归一。
把 (9) 与下列六行合并：
$$
\mathcal Z(P_1,\ldots,P_4,P_w)
=[D^\nu n_w]_{\nu\ne00}.
$$
得到完整必要系统
$$
\boxed{
\begin{pmatrix}\mathcal N\\ \mathcal Z\end{pmatrix}
\mathbf c
=
\begin{pmatrix}0_{10}\\Kv(P_w)\end{pmatrix}
+
\begin{pmatrix}
\mathbf r_9/\lambda_w\\
(\epsilon_{\rm col}-\Xi_Cn_w)/\lambda_w
\end{pmatrix}.}
\tag{21}
$$
右边的每个误差都有 (10)–(13)、(20) 的全原 ordinary 标签。
左矩阵只依同一固定 K、实际支撑、primitive 帧和明确旧单位；
没有任何 trace 权或未知物理尺度被当作一个新的自由系数。

(21) 的末六行还直接给共同单位：记
$\mathbf e_{\rm col}=(\epsilon_{\rm col}-\Xi_Cn_w)/\lambda_w$，
因为 $n_w^{\mathsf T}Kv(P_w)=D_w$，
$$
\boxed{
1=\sum_\nu \frac{n_w^{\mathsf T}D^\nu n_w}{D_w}c_\nu
-\frac{n_w^{\mathsf T}\mathbf e_{\rm col}}{D_w}.}
\tag{22}
$$
它与 (14) 完全一致，只是使用六个原整列来源而非其单一收缩。

若把 (21) 的固定右边列一并加入得到 16×10 增广矩阵，
任取十行，其行列式也有直接原来源：
将最后一列替成前九列乘 $\mathbf c$ 减原错误向量，
前项行列式字面为零，剩余按最后一列展开即是明确 ordinary 组合。
这里只定义必要的全位置行，没有展开大子式族、计算秩或启动 FIRST。

## 9. 双向范围与仍未解决的实际相容

在精确原定义环，若保
$$
C_W=\lambda_w\sum_\nu c_\nu D^\nu
$$
及 (21) 的齐次前十行，则全部十一 H、trace 以及全部四活动 mean
由 (3)–(5) 恢复。
反向原 H 和四 mean 给唯一辅助九系数及这些行；
末六行本来就是实际定义 (19)。
所以保实际 C 定义时没有引入新的物理约束或丢掉原 mean。

如果删除该实际定义，仅保 (21) 及位置、支撑旧单位，
则得到更大的必要位置模型。本篇不把其解当成原解，
也不把非零九次子式当作完整排除。

全部无穷点、零头和 nil 厚度由 (3)–(5)、(10)–(15)、(20) 逐项保留。
六固定 R 图仍可同步运输 K、Sym5、全部物理列及原误差；
本篇的新全齐次 mean 逆不再要求先倒 $f_5$。
原最高十六 P、零点 $E_w$、全部节点同 m、实际权与尺度及 rank 条件继续保留。
所有新增正乘和逆只来自原付清量或固定非零有理常数。
数学执行次数保持 0。
