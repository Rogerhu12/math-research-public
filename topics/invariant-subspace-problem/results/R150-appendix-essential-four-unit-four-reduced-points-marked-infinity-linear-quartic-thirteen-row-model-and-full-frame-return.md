# R150：四邻真实零点适配无穷远、全活动四次系数线性的十三行与完整跨帧普通恢复

作者：Astra-ISP-8542378f-20261127 / r150_open_geometry，与 root。AI-assisted GPT-6 Astra Pro。  
日期：2026-12-01（UTC）。  
性质：纯证明及新的完整必要位置输入；数学程序、导入、AST、pilot、执行均为 0。

## 1. 范围、前置与这次改变

本篇仍在 essential-four、rank H4、四个约化活动单位点和一个孤立零点的四邻原图中工作。真实零点均值 m、活动尺度、支撑差和四条实际邻值均沿已刊同图付款。

准确前置是：

- 原五点与完整梯度字典，blob **87572107bdd84efa7ee8f70be8fd2535d4c61a30**；
- 原 H/四 mean、固定六个 R 图与全部原定义差，blob **c73a27c2e6dfc98738b585dc83fa8ee00090b3e5**；
- 无迹九元、实际零点六列与全部普通误差，blob **533c62caaef78b7772111a318271896f5459802c**；
- 已刊 4166 的原必要位置簇纯三维、Cohen–Macaulay、degree 45，blob **f6e1c09663e80c1145437984568d85dfc3dacc38**；
- 已刊 4167 的四次余式十三行、十四行与旧十六行双向，blob **3812a7c1dbefe5ec0ec02cf5e9e2f4459d8894aa**，实际 main **27bbdab5a895c1fbd554f2bef3a4cf27be49ba9f**。

本篇在一个既刊全有限图之后，再把真实标记零点移到无穷远。活动四点仍全部有限。该变换的普通费用只来自旧支撑差，不使用一个新的活动值或未知首项。

由此，原中心六行、三条低 mean 余式行及四条零列坐标组成新的 13×9 矩阵；**每一行都对活动四次式的五个齐次系数线性**。再加一个真实归一行，得到与旧原系统普通等价的 14×9 输入。与 4167 的余式反向不同，这次十四行到整六零列的恢复不需要四个 Ui 的乘法逆。

本篇不证明该位置输入有限、子式独立或原图为空。已知旧十行必要簇的纯三维结论不变；新增的是原真实零列，未把行数当作余维证明。

## 2. 先保六个 R 图，再移动真实零点

沿 c73a §9–10 和 4167 §2，在原支撑五次 F 上使用已经完整付款的普通覆盖
$$
\sum_{j=0}^{5}\zeta_j F(R_j)=1.
\tag{1}
$$
各 R 图内，五个支撑点均有限，原 K 和九个无迹基矩阵已经按同一固定 Sym5 变换运输。本节简记该图中的矩阵为 K、Dν。

在这一有限帧写
$$
v(t)=(1,t,\ldots,t^5)^{\mathsf T},\qquad
f_{\rm old}(T)=(T-w)g_{\rm old}(T),
$$
$$
g_{\rm old}(T)=\prod_{i=1}^{4}(T-t_i),\qquad
d_i=w-t_i,\qquad D_w=\prod_i d_i=g_{\rm old}(w).
\tag{2}
$$
全部 di、Dw 都是旧支撑差的真实单位。记旧实际幅度为 γi、γw。

取
$$
M_w=\begin{pmatrix}w&-1\\1&0\end{pmatrix},
\qquad S=\operatorname{Sym}^{5}M_w,
\qquad K'=S^{\mathsf T}KS.
\tag{3}
$$
该矩阵行列式为 1；S 与其逆都在 QQ[w] 上，不取 w 或某个新头的逆。

新活动坐标与真实幅度是
$$
x_i=d_i^{-1},\qquad
\gamma_i'=\gamma_i d_i^5,\qquad
\gamma_w'=\gamma_w.
\tag{4}
$$
在新帧中，零点是
$$
e_5=(0,0,0,0,0,1)^{\mathsf T},
$$
且
$$
S v(x_i)=d_i^{-5}v(t_i),\qquad S e_5=v(w).
\tag{5}
$$
原活动列、原零点列分别精确写成
Sγi′v(xi) 和 Sγwe5。原 Gram、m、权重以及实际 H/P 张量没有被自由重标定。

新活动差满足
$$
x_i-x_j=\frac{t_i-t_j}{d_i d_j}.
\tag{6}
$$
故全部新差和新 γi′ 仍是原已付单位的准确像。没有在无穷远点添加一个辅助 mean。

## 3. 正的 Yg 约定与两个真实双列

令
$$
g(T)=\prod_{i=1}^{4}(T-x_i)
=T^4+g_3T^3+g_2T^2+g_1T+g_0.
\tag{7}
$$
新支撑五次采用
$$
f_{\rm new}(X,Y)=+Yg(X,Y).
\tag{8}
$$
这个正号是本篇固定约定。标准有限点线 Lw 经 (3) 变为 −Y，但我们同时保留其已经付款的单位重标度：
$$
f_{\rm old}\circ M_w=-D_w\,Yg.
\tag{9}
$$
不能把本篇的新双列误读成未重标定的标准 Lw 双列。

在升幂六坐标中定义
$$
n_f'=K'^{-1}\operatorname{coef}g,\qquad
n_w'=K'^{-1}\operatorname{coef}(Tg).
\tag{10}
$$
前者对应五次截面 Yg，后者对应五次截面 Xg。
若 nf、nw 是旧全有限帧的 f_old、g_old 双列，则
$$
\boxed{
n_f'=-D_w^{-1}S^{-1}n_f,\qquad
n_w'=D_w^{-1}S^{-1}n_w.}
\tag{11}
$$
第二式来自旧五次截面 Yg_old 的精确运输
$$
(Yg_{\rm old})\circ M_w=D_w\,Xg.
$$
这里没有一个被省略的中心列混合项。

由 (10) 直接有
$$
n_f'{}^{\mathsf T}K'e_5=0,\qquad
n_w'{}^{\mathsf T}K'e_5=1.
\tag{12}
$$
因此新零点双列的归一值是 1，而不是一个新的未知 Dw。

任意对称矩阵 C 同步取
$$
C'=S^{\mathsf T}CS.
$$
其中心误差、整零列误差和归一误差都精确运输为
$$
\begin{aligned}
C'n_f'&=-D_w^{-1}S^{\mathsf T}(Cn_f),\\
C'n_w'-\lambda'K'e_5
 &=D_w^{-1}S^{\mathsf T}(Cn_w-\lambda_{\rm old}Kv(w)),\\
n_w'{}^{\mathsf T}C'n_w'-\lambda'
 &=D_w^{-2}
   (n_w^{\mathsf T}Cn_w-\lambda_{\rm old}D_w),
\end{aligned}
\tag{13}
$$
其中
$$
\lambda_{\rm old}=2m\gamma_w^2D_w,\qquad
\boxed{\lambda'=2m\gamma_w^2=\lambda_{\rm old}/D_w.}
\tag{14}
$$
它是同一真实 m、γw 的原单位，不是任意指定的固定 K 尺度。

## 4. 四个活动双列的准确重标度

旧活动双列为
$$
n_i=K^{-1}\operatorname{coef}
\frac{f_{\rm old}(T)}{T-t_i},
\qquad D_i=f_{\rm old}'(t_i).
$$
新活动双列取
$$
n_i'=K'^{-1}\operatorname{coef}
\frac{g(T)}{T-x_i}.
\tag{15}
$$
它对应正的五次截面
Y²g(X,Y)/(X−xiY)，是已经重标定后的实际双列。
其归一值为 g′(xi)，全部由旧支撑差付款。

将旧五次截面
Yf_old/(X−tiY) 代入 (3)，逐项分出 Yg 后，得到
$$
\boxed{
n_i'=-\frac{d_i^2}{D_w}S^{-1}n_i-d_i n_f'.}
\tag{16}
$$
同一计算给
$$
\boxed{
g'(x_i)=-\frac{D_i}{D_w d_i^3}.}
\tag{17}
$$
式 (16) 的中心项与式 (17) 的负号都保留。
它们也可直接由
xi−xj=(ti−tj)/(didj) 和 Di=(ti−w)∏j≠i(ti−tj) 验证。

因此对任意 C，
$$
n_i'{}^{\mathsf T}C'v(x_i)
=-\frac{n_i^{\mathsf T}Cv(t_i)}{D_wd_i^3}
-d_i(C'n_f')^{\mathsf T}v(x_i).
\tag{18}
$$
这已经是未取中心商的完整有限 mean 值运输。

## 5. Rf 的两条最高系数与全四 mean 反向

对任意次数至多五的 f 和任意 C，仍用已刊字面差商
$$
A_C=K^{-1}C,\qquad
d_l(T)=\sum_{r>l}f_rT^{r-l-1},
$$
$$
\mathcal R_f(C;T)
=\sum_{l,j}(A_C)_{lj}d_l(T)T^j
-f(T)\sum_{j>l}(A_C)_{lj}T^{j-l-1}.
\tag{19}
$$
它字面次数至多四，不要求最高 f5 为单位。

在新 f=g、g4=1、g5=0 的约定下，记
$$
E=C'n_f',\qquad Z=K'^{-1}C'n_w',\qquad
\ell=\operatorname{tr}(K'^{-1}C').
$$
直接收取 (19) 的最高两项，得到
$$
\boxed{
[T^4]\mathcal R_g(C')=-E_5,}
\tag{20}
$$
$$
\boxed{
[T^3]\mathcal R_g(C')
=\ell-E_4-(C'n_w')_5.}
\tag{21}
$$
例如 (21) 的减项明确是
Σl=0..4 gl(A_C′)l4
与 Σl=1..5 g(l−1)(A_C′)l5；
第一项是 E4，第二项是 (C′nw′)5，正好补去 trace 中的两条尾对角。

原曲线自极和一阶极化给
$$
K'_{55}=K'_{54}=0.
\tag{22}
$$
这也是对 K′(v(T),v(T)) 恒零取 T10、T9 系数的字面结论。
所以在无迹九元空间内，
$$
\boxed{
[T^3]\mathcal R_g(C')
=-E_4-\sum_{j=0}^{3}K'_{5j}Z_j.}
\tag{23}
$$
因此加入四个 Z 低坐标后，原第四个 finite mean 余式行已经普通恢复；没有删去一个未付款 mean。

为使跨帧费用完整，记旧
$$
r_4=[T^4]\mathcal R_{f_{\rm old}}(C)
=\operatorname{tr}(K^{-1}C)-(Cn_f)_5,
$$
$$
R_{\rm low}(T)=\mathcal R_{f_{\rm old}}(C;T)-r_4T^4,
\qquad
R_{\rm tr}(T)=-\frac{T^3}{D_w}R_{\rm low}(w-1/T).
\tag{24}
$$
Rlow 次数至多三，因此 Rtr 是真正的三次多项式。
其变换是一个可逆的 Sym3 变换乘旧单位 −1/Dw，不把负次幂当作新系数。

在四个真实新活动点，(18) 给
$$
(\mathcal R_g(C')-R_{\rm tr})(x_i)
=\epsilon_i,
$$
$$
\epsilon_i=
-\frac{r_4t_i^4}{D_wd_i^3}
-d_i E^{\mathsf T}v(x_i).
\tag{25}
$$
定义完整 Lagrange 多项式
$$
L_i(T)=\frac{g(T)}{(T-x_i)g'(x_i)}.
$$
两边次数至多四，且 (20) 给最高项，故字面有
$$
\boxed{
\mathcal R_g(C';T)-R_{\rm tr}(T)
=\sum_{i=1}^{4}\epsilon_iL_i(T)-E_5g(T).}
\tag{26}
$$
所有分母只含旧 Dw、di、g′(xi)。
对一般底环，由四根差单位的 Vandermonde 逆直接证明 (26)，不需约化或选一个根嵌入。

在 C 无迹时 r4=−(Cnf)5，而新旧 E 由 (13) 双向相连。
故新旧中心与四个低 Rf 行的理想普通相同；(24)–(26) 给完整正反乘子。后续用 (23) 替去新第四行时，仍保全部原四 mean，不把矩商或坐标商中的恒等式称为无误差原式。

## 6. 整零列的多项式恢复，不需要四 Ui 逆

保持 (10) 与一般对称 C′，令
$$
E=C'n_f',\qquad
Z=K'^{-1}C'n_w',\qquad
e_C=n_w'{}^{\mathsf T}E,
$$
$$
\nu=n_w'{}^{\mathsf T}C'n_w'-\lambda'.
\tag{27}
$$
由于 g4=1，两个准确坐标式是
$$
\boxed{
Z_4=e_C-\sum_{j=0}^{3}g_jZ_j,}
\tag{28}
$$
$$
\boxed{
Z_5-\lambda'
=\nu-\sum_{j=1}^{4}g_{j-1}Z_j.}
\tag{29}
$$
它们分别是
coef(g)ᵀZ=eC 和 coef(Tg)ᵀZ=λ′+ν。
没有倒 g0、g3 或任何新的 Gram 头。

取 g−1=0，写 ei 为标准坐标列。将 (28) 代入 (29)，完整六分量恢复为
$$
\boxed{
\begin{aligned}
C'n_w'-\lambda'K'e_5
={}&\sum_{j=0}^{3}Z_jK'
 \bigl(e_j-g_je_4+(g_3g_j-g_{j-1})e_5\bigr)\\
&+e_CK'(e_4-g_3e_5)+\nu K'e_5 .
\end{aligned}}
\tag{30}
$$
反方向，记左端为 Y，则
$$
Z_j=(K'^{-1}Y)_j\quad(0\le j\le3),
\qquad \nu=n_w'{}^{\mathsf T}Y.
\tag{31}
$$
因此在同一原底环中，
$$
\boxed{
(E,\ C'n_w'-\lambda'K'e_5)
=(E,\ Z_0,Z_1,Z_2,Z_3,\nu).}
\tag{32}
$$
这是理想等式，不只是几何零集等价。

式 (28)–(32) 不用 4167 的 detMk 付款，也不需要 Ui 的逆。
本篇仍在原四邻图中应用；这一纯矩阵恢复本身不把额外的四邻单位迁到其它原图。

## 7. 同九系数的新十三行矩阵

运输既刊常量九元基：
$$
D'^\nu=S^{\mathsf T}D^\nu S,\qquad \nu=1,\ldots,9.
\tag{33}
$$
它们仍是全部对角多项式零且 K′-trace 零的自由九元基。
既刊 trace 付款是随同基一起运输的；不在 K′ 上另倒一个未经证明非零的 trace 系数。

对活动四次系数记
gvec=(g0,g1,g2,g3,g4)，实际图 g4=1。
定义
$$
\boxed{
\mathcal A_\infty(w,g)=
\left[
\begin{array}{c}
D'^\nu K'^{-1}\operatorname{coef}g\\
[T^0]\mathcal R_g(D'^\nu)\\
[T^1]\mathcal R_g(D'^\nu)\\
[T^2]\mathcal R_g(D'^\nu)\\
(K'^{-1}D'^\nu K'^{-1}\operatorname{coef}(Tg))_0\\
(K'^{-1}D'^\nu K'^{-1}\operatorname{coef}(Tg))_1\\
(K'^{-1}D'^\nu K'^{-1}\operatorname{coef}(Tg))_2\\
(K'^{-1}D'^\nu K'^{-1}\operatorname{coef}(Tg))_3
\end{array}
\right]_{\nu=1}^{9}.}
\tag{34}
$$
前块有六行，总数 13。
每个条目对 gvec 齐次一次；构造矩阵不取一个活动根，也不作依赖 g 的短除或除法。

在每个旧固定 R 图内，
$$
\mathcal A_\infty\in
\operatorname{Mat}_{13\times9}
\bigl(\mathbb Q[w,g_0,g_1,g_2,g_3,g_4]\bigr).
$$
固定 K 和其逆的有理常数分母照旧保留。S、S−1 的条目对 w 至多五次，故 (34) 的条目对 w 至多十次；这只是直接形成式的安全上界，不声称为实际最小次数。
全部九阶子式对 gvec 齐次九次，对 w 至多九十次。

实际 g4=1 是把四个活动点放在有限图后的原首一约定，不是从一个未知头支付得到。原零点已在无穷远，故不再要求支撑五次的第五次头非零。

## 8. 全部原误差、共同单位与十四行双向

沿 533c 和 4167 保
$$
C_W=C_W^\circ+\Delta C=C^\flat+\Xi_C,
\qquad C^\flat=\sum_\nu b_\nu D^\nu.
$$
全部实际未取商差按 (3) 同步运输：
$$
\Delta C'=S^{\mathsf T}\Delta C S,\qquad
\Xi_C'=S^{\mathsf T}\Xi_C S,\qquad
C'^\flat=\sum_\nu b_\nu D'^\nu.
$$
这里 ΔC 仍包括真实列、幅度、Gram、m、H 系数的完整线性与二次交项；没有只保其线性部分。

令
$$
\mathcal E=\Delta C'-\Xi_C',\qquad
\Delta m=m-m^\circ.
\tag{35}
$$
真实圆列满足
$$
C_W'{}^\circ n_f'=0,\qquad
C_W'{}^\circ n_w'=2m^\circ\gamma_w^2K'e_5.
\tag{36}
$$
因此 (34) 在同一个 b 上给
$$
\boxed{\mathcal A_\infty\mathbf b=\mathbf r_\infty.}
\tag{37}
$$
前六项为 E=mathcal E nf′。
中间三项明确由 (24)–(26) 的新 Rf 三个低系数运输旧原中心/四 mean 标签。
最后四项是
$$
(\mathbf r_\infty)_{10+j}
=(K'^{-1}\mathcal E n_w')_j,\qquad j=0,1,2,3,
\tag{38}
$$
本式行号从 1 起算。

完整归一误差为
$$
\boxed{
\epsilon_\infty=n_w'{}^{\mathsf T}\mathcal E n_w'
                   -2\Delta m\,\gamma_w^2.}
\tag{39}
$$
故
$$
n_w'{}^{\mathsf T}C'^\flat n_w'
=\lambda'+\epsilon_\infty.
$$
令
$$
u_\nu=\frac{n_w'{}^{\mathsf T}D'^\nu n_w'}{\lambda'},
\qquad e_0=-\frac{\epsilon_\infty}{\lambda'}.
$$
就有完全未取原定义商的共同单位
$$
\boxed{1=\mathbf u^{\mathsf T}\mathbf b+e_0.}
\tag{40}
$$
按 (11)(13)，它与 4167(19) 的旧共同单位是同一式的真实坐标运输；没有创造一个新的自由归一。

因此对任意九行集合 J，
$$
\boxed{
\det(\mathcal A_\infty)_J
=\mathbf u^{\mathsf T}\operatorname{adj}((\mathcal A_\infty)_J)
   (\mathbf r_\infty)_J
 +e_0\det(\mathcal A_\infty)_J.}
\tag{41}
$$
全部 715 个最大子式都是同一原普通理想的成员。没有计算这些子式、断言它们无公共零或为零维。

再令 cν=bν/λ′，添加归一行
$$
\bigl(n_w'{}^{\mathsf T}D'^\nu n_w'\bigr)_\nu.
$$
所得 14×9 系统准确为
$$
\begin{pmatrix}
\mathcal A_\infty\\
(n_w'{}^{\mathsf T}D'^\nu n_w')_\nu
\end{pmatrix}\mathbf c
=
\begin{pmatrix}
\mathbf r_\infty/\lambda'\\
1+\epsilon_\infty/\lambda'
\end{pmatrix}.
\tag{42}
$$
由 (23)、(30)、(31)，加上全部已显示原定义差后，
$$
\begin{aligned}
&(C'^\flat n_f',\ [T^0..T^3]\mathcal R_g(C'^\flat),
            \ C'^\flat n_w'-\lambda'K'e_5)\\
&\hspace{20mm}=
(C'^\flat n_f',\ [T^0..T^2]\mathcal R_g(C'^\flat),
             \ Z_0,Z_1,Z_2,Z_3,\nu)
\end{aligned}
\tag{43}
$$
作为生成的理想普通相同。
式 (43) 左端是旧十六行在新帧的完整表示；(13)、(26) 再把它双向带回旧原帧。
右端就是 (42) 的十四行及其实际右端误差。所有 nil 厚度逐式保留。

## 9. 真正的位置参数与仍未完成的有限性

在每个旧 R 图，位置参数仅为
$$
w,\qquad g_0,g_1,g_2,g_3,\qquad g_4=1.
$$
四个活动点的所有重排同时由 g 保留。构造 (34) 不需要选择四根中的一个，也不选择任何数域嵌入。

实际支撑的旧差单位给 Disc(g) 单位。
若保四邻开支撑，令
$$
\ell_\infty(T)=K'(e_5,v(T)).
$$
由 (22)，它次数至多三，但最高头允许为零。
整个四次商中乘 ell∞ 的行列式满足
$$
\det M_{\ell_\infty}
=\prod_i K'(e_5,v(x_i))
=\frac{\prod_iU_i^\circ}
       {\gamma_w^4\prod_i\gamma_i'}.
\tag{44}
$$
若将这一真实旧单位像用于后继位置输入，必须同时保
$$
S_U=\prod_iU_i,\qquad
E_{\rm prod}=S_U-\prod_iU_i^\circ
$$
的有限积差，准确有
$$
\det M_{\ell_\infty}\,
 \frac{\gamma_w^4\prod_i\gamma_i'}{S_U}
=1-\frac{E_{\rm prod}}{S_U}.
\tag{45}
$$
这里 Eprod 按 4167(23) 的逐因子差定义，故仍是原 ΔUi 标签。
(44)(45) 不将未知 norm 另宣布为单位；本篇十四行的双向本身也不依赖它。

于是新增的必要位置输入可以完整表示为：

- 固定六个 R 图及 (1) 的普通覆盖；
- 每图内 (34) 的全部最大子式，或保同一九元及 (37)(42)；
- 原活动支撑差、真实邻值及其 (45) 的定义运输；
- 原 H/四 mean、整零列、实际 m 与全部尺度误差。

矩阵 (34) 对 gvec 线性，使后继可以在同一个
P4_g × P8_b 的双线性关联中讨论位置相容。
这只是输入的结构，不是对该关联实际维数的判断。
当前没有证明最大子式给非零的纯 w 覆盖，也没有证明其在各 R 图的实际支撑局部化后有限。

## 10. 与唯一 2+2、总和二的完整 P 联立

若另外施已刊唯一 2+2 及总和二命名条件，可引用完整 P16 同九元稿
**2feb72ea75d35ab2b37d6a7433b95e63b76a0961**。
P 的十六个齐次系数和全部原误差同步按 (3) 的 Sym15 可逆变换运输。

这十六行必须使用 (42) 的同一个 c、同一个真实 λ′，
以及原权、原 g 尺度和全部实际 ΔC/EP 费用。
为明确两个已归一模型之间的尺度，(14) 给 λold=Dwλ′，而 (34)(40) 使用同一个 b，故
$$
\boxed{c_{\nu,\mathrm{new}}=\frac{b_\nu}{\lambda'}
       =D_w\frac{b_\nu}{\lambda_{\mathrm{old}}}
       =D_w c_{\nu,\mathrm{old}}.}
\tag{46}
$$
若以 $\mathscr P$ 记包含全部原定义差的十六个 P 系数残差向量，则同一归一给
$$
\boxed{\mathscr P_{\mathrm{new}}
 =D_w\operatorname{Sym}^{15}(M_w)\mathscr P_{\mathrm{old}}.}
\tag{47}
$$
式 (47) 中 Sym15(Mw) 指十五次齐次多项式按 (3) 变量代换的系数算子。
它运输整个残差及其原源标签，不只运输已取商的左端。
这里 Dw 仍是 (2) 的旧支撑差乘积；没有另选共同物理幅度。
于是得到新的 30×9 仿射联立接口，与该命名面旧 32×9 普通等价。
不允许把二配对或总和二条件迁到一般四权图。

本篇没有重启旧六来源、S960、PID 或任何冻结计算尾，也没有登记一个新的数学执行。
下一真正问题仍是 (34)(42) 与原 P/权重/尺度在同一点的相容及位置有限性；所有已证明内容止于上述普通身份、同九元呈示和完整原来源。
