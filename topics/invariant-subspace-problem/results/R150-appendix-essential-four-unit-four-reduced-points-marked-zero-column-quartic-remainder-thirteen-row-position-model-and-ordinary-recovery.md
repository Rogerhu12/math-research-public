# R150：四邻图真实零点整列的四次余式压缩、同九元十三行位置系统与完整普通回返

作者：Astra-ISP-8542378f-20261127 / r150_open_geometry，与 root。AI-assisted GPT-6 Astra Pro。  
日期：2026-12-01（UTC）。  
性质：完整纯证明与新必要输入；数学程序、导入、AST、pilot 及数学执行次数均为 0。

## 1. 准确范围与新增输入

本篇在 essential-four、rank H4、四个约化活动单位点加孤立零点的**四邻图**中工作。四条真实邻值 $U_i=K(u_i,w_{\rm vec})$、零点均值 m、全部活动权、真实尺度及支撑差均沿同图已付。

这比原一般 H/四 mean 位置稿多用了四个 $U_i$ 全为单位的范围。若零点仅有三条或更少非零邻边，本篇仍有前向必要式，但不能使用 §6 的整四次乘法逆或反向等价；不得把该逆迁到那些图。

准确前置：

- 原五点及完整梯度字典 **87572107bdd84efa7ee8f70be8fd2535d4c61a30**；
- 原 H/四 mean 位置及六个固定 R 图 **c73a27c2e6dfc98738b585dc83fa8ee00090b3e5**；
- 无迹九元、原零点六分量及所有误差 **533c62caaef78b7772111a318271896f5459802c**；
- 同一必要位置簇的纯三维、degree 45 结论 **f6e1c09663e80c1145437984568d85dfc3dacc38**，已刊 4166。

新的结论是一个只依赖标记零点 w、活动首一四次 g 及固定 K 的 **13×9 齐次必要位置矩阵**。新增三行取一个完整四次商中的三个低系数；其第四个系数由旧十行普通恢复。它不选择四个活动根，不反新的极式首项，也不倒一个未知 norm。

加上一个原归一行后，该 14×9 仿射系统与旧 16×9 的真实零点整列系统普通等价，保原定义、尺度和全部 nil。若再施唯一 2+2、总和二条件，可把既刊 P 的十六行接到同九个系数，得到等价的 30×9 联立接口。

本篇没有证明新位置商有限、子式独立或原图为空。原十行九列必要簇已经确定为纯三维、次数 45；本篇新增的是它之外的真实零列条件，不能再把旧簇自身当作尚可被这些旧子式继续降维的未知对象。

## 2. 六个固定 R 图与同一真实尺度

先沿 c73a §9 的普通覆盖进入一个全有限图。取六个固定有理点
$R_j=(r_j:1)$，例如 $r_j=0,\ldots,5$。
原支撑五次 $\mathcal F=\prod_iL_i$ 有已刊普通身份
$$
\sum_{j=0}^5\zeta_j\mathcal F(R_j)=1.
\tag{1}
$$
它来自原支撑差单位和固定 Vandermonde 逆，不仅是约化点集上的覆盖。

在 $\mathcal F(R_j)$ 开图，取
$$
M_j=\begin{pmatrix}r_j&-1\\1&0\end{pmatrix},\qquad
S_j=\operatorname{Sym}^5M_j,\qquad
K_j=S_j^{\mathsf T}KS_j.
$$
同步运输原列与实际幅度：
$$
t_i=\frac{\beta_i}{r_j\beta_i-\alpha_i},\qquad
\gamma_i'=\gamma_i(r_j\beta_i-\alpha_i)^5,
\tag{2}
$$
$$
t_i-t_l=
\frac{\alpha_i\beta_l-\beta_i\alpha_l}
{(r_j\beta_i-\alpha_i)(r_j\beta_l-\alpha_l)}.
$$
每个分母和真实新幅度均是旧单位的准确像。
新五次取 $(\mathcal F\circ M_j)/\mathcal F(R_j)$，因而首一。

在本图内简记 $K_j$ 为 K、$\gamma_i'$ 为 $\gamma_i$，写
$$
v(t)=(1,t,\ldots,t^5)^{\mathsf T},\qquad
u_i^\circ=\gamma_i v(t_i),\qquad
w^\circ_{\rm vec}=\gamma_wv(w).
$$
活动点为 $t_1,\ldots,t_4$，孤立点坐标为 w。
令
$$
g(t)=\prod_{i=1}^4(t-t_i),\qquad
f(t)=(t-w)g(t),\qquad
D_w=g(w),\qquad D_i=f'(t_i).
\tag{3}
$$
所有 $D_i,D_w,t_i-w$ 均为旧支撑差的单位。

原九元常量基也同步运输为 $D_j^\nu=S_j^{\mathsf T}D^\nu S_j$。
它们仍满足对角多项式零与 K-trace 零，并构成同一自由九元空间。
本篇不在新 K 图上重新假定某个 trace 系数非零。以下简记该运输基为 $D^\nu$。

原 Gram、m 及全部实际原张量不变。
H 的十一系数按可逆 Sym10 运输，P 的十六系数按 Sym15 运输；全有限原 mean、中心和余式接口来自同一 c73a 证明。没有在辅助 R 点增加 mean。

## 3. 首一五次的完整双帧

写
$$
p_i(T)=\frac{f(T)}{T-t_i},\qquad
p_w(T)=g(T),\qquad
n_i=K^{-1}\operatorname{coef}p_i,\quad
n_w=K^{-1}\operatorname{coef}g,\quad
n_f=K^{-1}\operatorname{coef}f.
\tag{4}
$$
所有商都是实际多项式商，次数分别为四、四、五。
令 $\mathbf e_\infty=(0,0,0,0,0,1)^{\mathsf T}$。
由完整 Lagrange 值，
$$
n_i^{\mathsf T}Kv(t_l)=D_i\delta_{il},\quad
n_f^{\mathsf T}Kv(t_l)=0,\quad
n_i^{\mathsf T}K\mathbf e_\infty=0,\quad
n_f^{\mathsf T}K\mathbf e_\infty=1.
\tag{5}
$$
这里 i、l 包含孤立点 w。

因此对任意六列 Y 都有字面身份
$$
\boxed{
Y=\sum_{i=1,2,3,4,w}\frac{n_i^{\mathsf T}Y}{D_i}Kv(t_i)
+(n_f^{\mathsf T}Y)K\mathbf e_\infty.}
\tag{6}
$$
证明只需与六个行 $n_i^{\mathsf T},n_f^{\mathsf T}$ 配对。
它们是完整 split 双帧；其行列式的付款仅来自 (3) 的支撑差和首一头。
没有倒五阶 K-Gram 行列式。

对任意对称 C，置
$$
\mathbf e_C=Cn_f,\qquad e_C=n_w^{\mathsf T}\mathbf e_C,\qquad
Z_i=n_i^{\mathsf T}Cn_w .
$$
则 (6) 给
$$
Cn_w=\sum_i\frac{Z_i}{D_i}Kv(t_i)+e_CK\mathbf e_\infty.
\tag{7}
$$
这是未取中心商的式子；末项始终保留。

## 4. 两个真正的四次商与新增三行

仍用前稿的五次差商列
$$
d_l(t)=\sum_{r>l}f_rt^{r-l-1},\qquad
\mathbf d_f(t)=(d_0(t),\ldots,d_5(t))^{\mathsf T}.
$$
定义
$$
\mathscr Z_C(t)=\mathbf d_f(t)^{\mathsf T}K^{-1}Cn_w,\qquad
a_C=[t^4]\mathscr Z_C(t),
$$
$$
\boxed{\mathscr B_C(t)=\mathscr Z_C(t)-a_Cg(t).}
\tag{8}
$$
因 f、g 分别首一五次和四次，$\deg\mathscr Z_C\le4$、
$a_C=(K^{-1}Cn_w)_0$，而 $\deg\mathscr B_C\le3$。

再置
$$
k_w(t)=\frac{K(v(w),v(t))}{t-w},\qquad
\boxed{\mathscr W_C(t)=\operatorname{rem}_g(k_w(t)\mathscr B_C(t)).}
\tag{9}
$$
原曲线恒等 $K(v(t),v(t))=0$ 及其一阶导数给
$K(v(w),v(t))$ 被 $(t-w)^2$ 整除；因此 $k_w$ 是次数至多四的字面多项式。
这里没有取其最高系数逆，也不删去该系数或自曲率为零的面。
对首一 g 的余式只是有限普通短除。

在每个活动根，
$$
\mathscr B_C(t_i)=\mathscr Z_C(t_i)=Z_i,
\tag{10}
$$
而
$$
\mathscr B_C(w)=Z_w-a_CD_w.
\tag{11}
$$
这些式子直接由 $\mathbf d_f(t_i)=\operatorname{coef}p_i$ 得到，不选择一个嵌入或一个活动根。

现在用首一四次的 Lagrange 迹
$$
[t^3]\operatorname{rem}_g A(t)
=\sum_{i=1}^4\frac{A(t_i)}{g'(t_i)}.
\tag{12}
$$
由 $D_i=(t_i-w)g'(t_i)$，(9)(10) 给
$$
[t^3]\mathscr W_C
=\sum_{i=1}^4\frac{K(v(w),v(t_i))Z_i}{D_i}.
\tag{13}
$$
将 (7) 与 $v(w)$ 配对，并保 $K(v(w),v(w))=0$，得到
$$
[t^3]\mathscr W_C
=n_w^{\mathsf T}Cv(w)-\varkappa_\infty e_C,\qquad
\varkappa_\infty=K(v(w),\mathbf e_\infty).
$$
前稿的原余式满足
$\mathcal R_f(C;w)=n_w^{\mathsf T}Cv(w)$，因为 $f(w)=0$。
因此完整字面身份是
$$
\boxed{
[t^3]\mathscr W_C=
\mathcal R_f(C;w)-\varkappa_\infty n_w^{\mathsf T}Cn_f.}
\tag{14}
$$
这正是旧余式行中的一个评价，不是新添一条 mean。

特别当 C 在固定无迹九元空间中，
$[t^4]\mathcal R_f(C)=-(Cn_f)_5$，故
$$
\boxed{
[t^3]\mathscr W_C
=\sum_{j=0}^3w^j[t^j]\mathcal R_f(C)
-w^4(\mathbf e_C)_5-\varkappa_\infty n_w^{\mathsf T}\mathbf e_C.}
\tag{15}
$$
所以新增条件只需 $[t^0],[t^1],[t^2]\mathscr W_C$ 三行。
第四行已由原六中心及四余式行普通恢复。

(12) 的证明可在原已付差值环内直接用四个 Lagrange 多项式。
两边又都是关于 g 系数、w、C 的多项式身份，因此没有把局部根选择或约化点集结论误搬到 nil 环中。

## 5. 真正固定的十三行九列位置输入

对运输后的同九个 $D^\nu$，定义
$$
\mathcal T(w,g)=
\begin{pmatrix}
\mathcal N(f)\\
\bigl([t^0]\mathscr W_{D^\nu}\bigr)_\nu\\
\bigl([t^1]\mathscr W_{D^\nu}\bigr)_\nu\\
\bigl([t^2]\mathscr W_{D^\nu}\bigr)_\nu
\end{pmatrix}
\in\operatorname{Mat}_{13\times9}(\mathbb Q[w,g_0,g_1,g_2,g_3]),
\tag{16}
$$
其中 $g=t^4+g_3t^3+g_2t^2+g_1t+g_0$。
每一列的形成只用固定 K、五次差商、两个首一余式与常量九元基。
它不使用 $t_1,\ldots,t_4$ 的选择，不取一个纯参数 norm 逆，也不需要先判定旧 $\mathcal N$ 的实际秩。

原实际矩阵仍记
$$
C_W=C^\flat+\Xi_C,\qquad
C^\flat=\sum_\nu b_\nu D^\nu,
$$
沿 533c 保完整 $\Delta C=C_W-C_W^\circ$ 及
$\mathcal N\mathbf b=\mathbf r_9$。
实际圆列定义给
$$
C_W^\circ n_w=2m^\circ\gamma_w^2D_wKv(w).
\tag{17}
$$
由差商恒等
$\mathbf d_f(t)^{\mathsf T}v(w)=g(t)$，任何矩阵满足
$Cn_w=\lambda Kv(w)$ 时都字面有 $\mathscr B_C=0$，因而 $\mathscr W_C=0$。
所以
$$
\boxed{
\mathcal T\mathbf b=\mathbf r_{13},\qquad
(\mathbf r_{13})_{11+l}
=[t^l]\mathscr W_{\Delta C-\Xi_C},\quad 0\le l\le2,}
\tag{18}
$$
这里按行从 1 起编号，前十项仍为 $\mathbf r_9$。
新增误差仅为前稿已列原定义差和 H/mean 差的明确线性像，保全部二次幅度/Gram 交项。

旧共同单位为
$$
\Omega_w=2m\gamma_w^2D_w^2,\qquad
1=\mathbf u^{\mathsf T}\mathbf b+e_0,
\tag{19}
$$
其中 $\mathbf u,e_0$ 精确取 533c(14)，不重新归一原 K 或活动列。
对任意九行 J，
$$
\boxed{
\det\mathcal T_J
=\mathbf u^{\mathsf T}\operatorname{adj}(\mathcal T_J)(\mathbf r_{13})_J
+\det\mathcal T_J\,e_0.}
\tag{20}
$$
故全部 $\binom{13}{9}=715$ 个最大子式都有原 ordinary 来源。
本篇没有展开或计算这些大子式，也没有证明它们的零集是零维。

## 6. 四次乘法行列式的真实原付款

取四次代数的固定基 $1,t,t^2,t^3$。
令 $M_k$ 为乘 $k_w(t)$ 后模 g 的 4×4 矩阵，则
$$
\operatorname{coef}\mathscr W_C
=M_k\,\operatorname{coef}\mathscr B_C.
\tag{21}
$$
在真实四根的完整 Lagrange 基中它对角化为
$k_w(t_i)=K(v(w),v(t_i))/(t_i-w)$，所以
$$
\begin{aligned}
D_k:=\det M_k
&=\prod_{i=1}^4\frac{K(v(w),v(t_i))}{t_i-w}\\
&=\frac{\prod_{i=1}^4 U_i^\circ}
{\gamma_w^4(\prod_{i=1}^4\gamma_i)D_w}.
\end{aligned}
\tag{22}
$$
第二式用了 $U_i^\circ=\gamma_i\gamma_wK(v(t_i),v(w))$ 与
$\prod_i(t_i-w)=g(w)$。这是整个四次代数的行列式，不按根因式分块；其付款来自真实四条旧单位邻值，不是由“norm 非零”作的假设。

完整独立原坐标下写
$$
\Delta U_i=U_i-U_i^\circ,\qquad
S_U=\prod_{i=1}^4 U_i,\qquad
D_{\rm fac}=\gamma_w^4(\prod_i\gamma_i)D_w.
$$
有限积差为
$$
E_{\rm prod}=
\sum_{i=1}^4\Delta U_i
\left(\prod_{j<i}U_j\right)
\left(\prod_{j>i}U_j^\circ\right)
=S_U-\prod_i U_i^\circ .
\tag{23}
$$
因此令
$$
T_k=D_{\rm fac}/S_U,\qquad
\epsilon_k=E_{\rm prod}/S_U,
$$
便有未取定义商的普通付款
$$
\boxed{D_kT_k=1-\epsilon_k.}
\tag{24}
$$
只倒同图已付的 $S_U$；$\epsilon_k$ 含完整原 $\Delta U_i$ 标签。
以伴随正乘 (21) 后，
$$
\boxed{
\operatorname{coef}\mathscr B_C
=T_k\operatorname{adj}(M_k)\operatorname{coef}\mathscr W_C
+\epsilon_k\operatorname{coef}\mathscr B_C.}
\tag{25}
$$
最后一项仍是原定义误差，不能在未取商时省略。
式 (25) 是所需完整反向来源；不必把 $D_k^{-1}$ 作为原底环的新未知逆。

$k_w$ 的次数、最高头、自曲率或其它 jet 系数为零的面均保留。
只要四个原 $U_i$ 为单位，(24) 就在同一原理想中支付整个 $D_k$；不存在把这些 jet 零面误删的问题。

## 7. 六分量整零列的完整反向恢复

令 $\lambda_w=2m\gamma_w^2D_w$，对一般 C 设
$$
\epsilon_{\rm norm}=n_w^{\mathsf T}Cn_w-\lambda_wD_w.
$$
由 (7)、(10)、(11) 得字面
$$
\boxed{
Cn_w-\lambda_wKv(w)
=\sum_{i=1}^4\frac{\mathscr B_C(t_i)}{D_i}Kv(t_i)
+\frac{\epsilon_{\rm norm}}{D_w}Kv(w)
+(n_w^{\mathsf T}Cn_f)K\mathbf e_\infty.}
\tag{26}
$$
把 (15)、(25) 代入 (26)，每个右端都由
原中心/四余式、新三行、原归一和定义误差普通恢复。
所有 $D_i,D_w$ 均为既有支撑差单位。

反方向也完全线性。记 $Y=Cn_w-\lambda_wKv(w)$，则
$$
\boxed{
\mathscr B_C(t)=
\bigl(\mathbf d_f(t)^{\mathsf T}-g(t)\mathbf e_0^{\mathsf T}\bigr)
K^{-1}Y,\qquad
\epsilon_{\rm norm}=n_w^{\mathsf T}Y.}
\tag{27}
$$
这里 $\mathbf e_0=(1,0,\ldots,0)^{\mathsf T}$，没有反一个新的矩阵头。
再乘 $k_w$ 并模首一 g 即恢复三条新行。

因此，在固定无迹九元空间并保全部原定义误差的同一底环上，
$$
\boxed{
(\text{六中心、四余式、完整六分量零列})
=
(\text{六中心、四余式、}\mathscr W_0,\mathscr W_1,\mathscr W_2,
\epsilon_{\rm norm}).}
\tag{28}
$$
这是理想的普通双向等价；(24) 中的 $\epsilon_k$ 及所有原定义标签在两边共同保留。

对原 $C^\flat$，准确归一误差为
$$
\epsilon_{\rm norm}
=E_{\rm prim}-n_w^{\mathsf T}\Xi_Cn_w,\qquad
E_{\rm prim}=n_w^{\mathsf T}\Delta Cn_w
-2\Delta m\,\gamma_w^2D_w^2 .
\tag{29}
$$
因此 $\lambda_w$ 仍取同一个实际 m，不以星值 m 偷换。
同样 $\Delta C$ 仍是 c73a(42) 的完整双五次差，$\Delta U_i$ 是 c73a(40) 的真实列/尺度/K 误差。这里只施明确有限线性、乘积和首一余式操作，所有原交项完整保留。

## 8. 同九元的十四行与 P 的三十行接口

归一辅助系数 $c_\nu=b_\nu/\lambda_w$，仅使用已付的原 $\lambda_w$。
定义
$$
\mathcal L(w,g)=
\begin{pmatrix}
\mathcal T(w,g)\\
(n_w^{\mathsf T}D^\nu n_w)_\nu
\end{pmatrix}.
$$
则完整 14×9 仿射系统是
$$
\boxed{
\mathcal L\mathbf c=
\begin{pmatrix}
0_{13}\\D_w
\end{pmatrix}
+
\begin{pmatrix}
\mathbf r_{13}/\lambda_w\\
(E_{\rm prim}-n_w^{\mathsf T}\Xi_Cn_w)/\lambda_w
\end{pmatrix}.}
\tag{30}
$$
它与旧 533c 的 16×9 完整实际零列系统由 (25)–(29) 普通互返。
这只是删去两条已精确证明的冗余，不删一个未知头零面。

若进一步处于**唯一 2+2 半权、总和二命名面**，可接已刊
**2feb72ea75d35ab2b37d6a7433b95e63b76a0961** 的真实 P 十六行。
它们必须使用同一个 $\mathbf c$、$\lambda_w$、K 和实际六条边。
于是旧 32×9 系统可等价改为本篇 14 行加真实 P 的 16 行，即 30×9。
其 P 行右端、原 $\Delta C$、$E_P$、实际 m 和 $\epsilon_u$ 仍逐字沿原 P 稿；本篇没有把两半权条件迁到一般四权。

(30) 的固定右边和所有原费用也必须保留。若加为增广第十列，则任何十阶子式仍由“最后一列减前九列乘实际 $\mathbf c$”的有限展开返回原理想。
这不证明增广子式非零，不以行数推断位置有限。

## 9. 清晰的新位置有限化问题

在一个固定 R 图上，(16) 给仅五个参数的明确多项式输入：
$$
w,\ g_0,\ g_1,\ g_2,\ g_3,\qquad
g=t^4+g_3t^3+g_2t^2+g_1t+g_0.
$$
相应必要位置开图可写在
$$
\mathbb Q[w,g_0,g_1,g_2,g_3,
(D_w\,\operatorname{Disc}(g)\,D_k)^{-1}]
\tag{31}
$$
中。三个支撑因子有真原来源：

- $D_w=g(w)$ 是四条与零点的支撑差乘积；
- $\operatorname{Disc}(g)=\prod_{i<j}(t_i-t_j)^2$ 是全部活动支撑差的平方乘积；
- $D_k$ 由 (22)–(24) 是四条真实原邻边的单位像，独立定义费用不能丢。

这三个因子都没有要求选择活动四次的一根或一个域嵌入。
在原参数有独立定义时，对该开图的运输必须使用 (23)(24) 的 ordinary 付款，不直接把规范多项式代表称为原旧单位。

新必要位置理想可以保全部 715 个最大子式，或保 (18)、(19) 的完整辅助系数呈示。后者保更准确的 nil 数据；仅列子式不宣称反向物理解存在。

一个后续严格问题是：在 (31) 中，这些**新**标记零点最大子式的商是否有限，或是否还保正维必要分支。六个固定 R 图必须完整一起保留，不能只选某一有限图的泛域。若采用原 30 行，则还须同时保原权、真实边和 P 右端，不能把它改成自由位置权模型。

本篇尚未证明该有限性，没有计算任何大子式、消元多项式、秩分层、特征域或根。它只是把待解决的问题压到一个完整、可审且有 ordinary 原返回的固定输入，明确比已刊纯三维 $J_{\rm pos}$ 多用了哪些真实条件。

## 10. 原覆盖、厚度与执行边界

六 R 图的 (1) 是实际原环中的普通单位理想，所有新恒等在图上使用的额外分母都已在 (2)(3)、(24) 明确付款。各图的 C、九元基和原张量同步按 Sym5 运输，因此图上双向理想在原开覆盖中拼接，保所有 nil。

本篇全程未任意规范四条物理幅度、m 或固定 K。未使用未知自曲率、极式首项、个别系数或未知纯参数 norm 的逆；没有将几何点集分类当作原环单位证据。

本篇没有生成、导入或执行数学源，也没有启动新的 FIRST。既有 K0 PID、S960、全27或其它资源未返回尾全部保持既刊冻结范围。本篇的新增十三行/十四行/三十行输入不被冒称为那些旧算法已经完成。
