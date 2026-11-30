# R150：u0 真 D 节点的首一 alpha 五次与全二十元原值环境

作者：Astra-ISP-8542378f-20261127 / r150_open_geometry，与 root。AI-assisted GPT-6 Astra Pro。  
日期：2026-11-30（UTC）。

**新增结论。** 在三邻、原 $m\ne0$、完整活动 $K_4$、$u=v_1+v_2+v_3-1=0$ 的同一原图中，真 $P_D,N_D$ 连同原 $N(w),E_D$ 给一个对 $\alpha$ 首一的五次来源。它只除早已支付的 $n,d,R,z$；特别不除 $\alpha$，不从一个带 $\alpha^2$ 的等式取消未知因子，也不反演线性头或范数。

结合已付整均值头 $\mathfrak h$，三个原首一关系
$$
q_\alpha(\alpha)=0,\qquad q_z(z)=0,\qquad q_b(b)=0
$$
给系数环 $(n,\beta)$ 上的真实自由二十元必要环境。此前八个完整原余源的全部基倍给精确二十行、一百六十列呈示；其原单位局部化与完整节点子理想双向一致，全部重根和头零保留。

本篇是纯证明，无数学程序、导入、试算、gcd、选根或字段执行。它没有排空一般 $u=0$ 或整个原问题。

## 1. 与已刊来源的衔接

本篇使用：

- [一般 n 非零完整原矩阵及 PD 首一 z 二次](R150-appendix-essential-four-unit-four-reduced-points-zero-degree-three-nonzero-weight-sum-full-original-matrix-and-monic-quadratic-source.md)，原稿 blob 9f140b4d7024cff5cbe2fd2f08569e60eef5567f，式(18)–(26)、(32)–(35)。
- [全 D-star 原误差恒等式](R150-appendix-essential-four-unit-four-reduced-points-zero-degree-three-general-nonneighbor-star-delta-original-identities.md)，blob 49a7ec31f96b59b81df4270f86dfd74e1a43e159，式(6)、(12)–(15)。
- [整个零权和面排除及一般 Delta 单位](R150-appendix-essential-four-unit-four-reduced-points-zero-degree-three-entire-zero-weight-sum-exclusion-and-global-delta-units.md)，blob 3bd7dd6387d2615a6bc6107d804f53e127060314。
- [一般 u0 三条完整 mean](R150-appendix-essential-four-unit-four-reduced-points-zero-degree-three-neighbor-sum-one-three-original-quadratics-and-head-preserving-linear-source.md)，blob 6181c9b489f4defe913d1f11a8a8cefbe63b11ad。
- [整个公共均值头零面普通排除](R150-appendix-essential-four-unit-four-reduced-points-zero-degree-three-neighbor-entire-common-mean-head-zero-ordinary-exclusion.md)，blob 95312e0968ed13bf8be8c6863082aa1ca93f37af。
- [双首一四元原值模型与完整三十二列](R150-appendix-essential-four-unit-four-reduced-points-zero-degree-three-neighbor-u-zero-two-monic-original-four-environment-and-thirty-two-columns.md)，排版修订 blob 6feccec65fbd7916442aaf7e11c7452c045aba2b，特别式(23)–(28)、(36)–(43)。

前五项分别给真实恢复、D-star 原身份、旧单位、三条真 mean 和整 $\mathfrak h$ 付款；第六项给本篇使用的全低式及原值呈示。本篇的新步骤是用**原 z 单位**直接获得五次，随后把同一点的必要环境从三个参数上的四元，推进到两个参数上的二十元。没有重做 h0、c0、alpha0 或 beta0 的已成或冻结执行。

## 2. 同一点的全部必要符号

仍记
$$
d=1-n,\qquad R=2n-1,\qquad c=3-2n=1+2d,\qquad
\mathfrak h=4n\beta-c.
\tag{1}
$$
旧 $n,d,R,z$ 都为原单位。原 D 列是
$$
T=\alpha+\beta v+e,\qquad e=v^2-v,
$$
同一三点乘法为
$$
v^2=v+e,\quad ve=z-2znv,\quad e^2=-z+zv-2zne.
\tag{2}
$$
真实加权迹满足
$\tau_\triangle1=n,\ \tau_\triangle v=1/2,\ \tau_\triangle e=0$。
原三个 D 值不在此处拆根。

令
$$
\ell=\frac{3d\alpha+3\beta^2-3\beta/2}{2n},
\qquad
r_\alpha=\frac{d(2n\alpha+3\beta)}{2n}.
\tag{3}
$$
注意 $r_\alpha$ 不是原 $\kappa$，也没有被支付为单位。
真 D 三次值的完整来源是
$$
\boxed{q_z=z^2-\ell z-\alpha^2r_\alpha=\frac{2P_D}{nR}.}
\tag{4}
$$
此式不使用 $\alpha^{-1}$。

另一条完整原一次来源由
$$
Q=\frac R4[z+2\alpha(n\alpha+\beta)],\qquad
\kappa=c\alpha-4nz,
$$
$$
\Delta=dc\alpha^2-8dnz\alpha+
z(2n\beta^2-c\beta+c/2)+4n^2z^2
\tag{5}
$$
给出。置
$$
\nu_1=d\Delta-4nQ\kappa-4n^3q_z.
$$
它准确为
$$
\boxed{\nu_1=Lz+\alpha^2K,}
\tag{6}
$$
其中
$$
\begin{aligned}
L={}&8n^2R\alpha(n\alpha+\beta)
+n(-10d^2+6d-1)\alpha\\
&+2n(2n+1)\beta^2-(5n^2-5n+3)\beta+dc/2,
\end{aligned}
$$
$$
\boxed{K=cd^2+2n(d^2+3d-1)\beta
+2n^2(2d^2+2d-1)\alpha.}
\tag{7}
$$

## 3. 不取商时的四个完整原乘子

这里列出(6)的完整原误差，避免只引用恢复后等式。

原 $N_w^0=N((v,0))$ 与 $\lambda=\tau_\triangle s$ 满足
$$
\lambda+\frac{dR}{2n}=-\frac{2N_w^0}{zn}.
\tag{8}
$$
全 D-star 原式是
$$
\lambda\Delta+2RQ\kappa
=-\kappa E_D-4N_D+4dP_D.
\tag{9}
$$
用 $-2n/R$ 乘(9)，再用(8)，得到
$$
d\Delta-4nQ\kappa
=\frac{8n}{R}(N_D-dP_D)
+\frac{2n\kappa}{R}E_D-\frac{4\Delta}{zR}N_w^0.
$$
最后扣去 $4n^3q_z=8n^2P_D/R$，并用 $d+n=1$：
$$
\boxed{
\nu_1=
\frac{8n}{R}(N_D-P_D)
+\frac{2n\kappa}{R}E_D-\frac{4\Delta}{zR}N_w^0.}
\tag{10}
$$
所以(4)、(10)是在原 $u=0$ 矩坐标环中的普通身份，未先把 $E_D$ 或 $N_w^0$ 设成零。其回到未采用邻值矩坐标的误差，仍由第1项既刊三矩插值与普通恢复给出。

## 4. 原 z 单位支付除去 alpha 平方的准确路线

若只取 $q_z,\nu_1$ 的通常二次消去，得到
$$
\mathcal C_N=\alpha^4K^2+\ell L\alpha^2K-\alpha^2r_\alpha L^2.
\tag{11}
$$
它有 $\alpha^2$ 因子。但是本篇不从 $\mathcal C_N=0$ 直接取消该因子。

准确的普通链是
$$
\begin{aligned}
Kq_z+r_\alpha\nu_1
&=K(z^2-\ell z-\alpha^2r_\alpha)
+r_\alpha(Lz+\alpha^2K)\\
&=z(Kz+r_\alpha L-\ell K).
\end{aligned}
\tag{12}
$$
这里两项 $\alpha^2r_\alpha K$ 在未取商多项式环中精确相消。因为原 $z$ 已付款，可以定义
$$
\boxed{G_z=\frac{Kq_z+r_\alpha\nu_1}{z}
=Kz+r_\alpha L-\ell K.}
\tag{13}
$$
右侧本来就是多项式；左侧显示它的普通原来源。

继而
$$
\boxed{
\mathcal C_5:=K\nu_1-LG_z
=\alpha^2K^2+\ell LK-r_\alpha L^2.}
\tag{14}
$$
它已不含 $z$ 或内部 $b$，并且有直接普通两源返回
$$
\boxed{
\mathcal C_5=
\left(K-\frac{r_\alpha L}{z}\right)\nu_1
-\frac{LK}{z}q_z.}
\tag{15}
$$
全部分母只有旧 $n,z$ 及数值常数；$L,K,r_\alpha,\alpha$ 的整个零面都保留。(15)证明的是普通理想归属，不是从点集空性得到某个未显示的幂次。

为完整展开到真正原标签，设
$$
A_\nu=K-r_\alpha L/z,\qquad A_z=-LK/z.
$$
把(4)、(10)代入(15)，得到
$$
\boxed{
\mathcal C_5=
U_DN_D+U_PP_D+U_EE_D+U_wN_w^0,}
\tag{16}
$$
四乘子准确为
$$
\boxed{
U_D=\frac{8n}{R}A_\nu,\quad
U_P=-\frac{8n}{R}A_\nu+\frac{2}{nR}A_z,\quad
U_E=\frac{2n\kappa}{R}A_\nu,\quad
U_w=-\frac{4\Delta}{zR}A_\nu.}
\tag{17}
$$
这是本篇新的完整原来源。它不需要 $\mathfrak h^{-1}$；下一节的五次结论在整个旧 $u=0$ 图就成立。

## 5. 五次头是旧单位，而非待付参数

按(3)、(7)，把 $\alpha$ 作为唯一多项式变量时，
$$
L=8n^3R\,\alpha^2+O(\alpha),\qquad
r_\alpha=d\alpha+\frac{3d\beta}{2n},
$$
$$
\deg_\alpha K\le1,\qquad \deg_\alpha\ell\le1.
$$
所以(14)前两项 $\alpha^2K^2$、$\ell LK$ 的次数都至多4，唯一的五次项来自 $-r_\alpha L^2$。准确地
$$
\boxed{
[\alpha^5]\mathcal C_5=-64\,d\,n^6R^2.}
\tag{18}
$$
$n,d,R$ 全部为旧原单位，因此可定义
$$
\boxed{
q_\alpha=-\frac{\mathcal C_5}{64dn^6R^2}
=\alpha^5+\text{至多四次项}.}
\tag{19}
$$
其系数属于
$$
\mathbf Q[n,\beta,(ndR)^{-1}].
$$
(14)及(3)、(7)已逐项定义全部五次系数，无需展开一个可再生系数列表。式(16)–(19)给 $q_\alpha$ 的全部四个普通原乘子。

这不是把某个实际模素数结果提升到 QQ，也不是假定新多项式的首项非零。首项在(18)中从唯一可能的五次来源直接给出，且只用既刊旧单位归一。没有要求 $q_\alpha$ 无重根。

## 6. 已付均值头下的全二十元环境

现在才用整个 $\mathfrak h=0$ 面已经普通排除的结论。置
$$
\mathcal R_1=\mathbf Q[n,\beta,(ndR\mathfrak h)^{-1}].
\tag{20}
$$
此前真均值组合是
$$
q_b=\frac{M_0-4nM_1}{-2\mathfrak h}
=b^2+(p_0+p_1z)b+q_0+q_1z,
\tag{21}
$$
其中
$$
\omega_0=\alpha(Rn\alpha+R\beta-d^2/n),
$$
$$
p_0=\frac{4n\omega_0-cd^2(1-\beta)/n-2ndc\alpha}{\mathfrak h},
\qquad p_1=\frac{2nc}{\mathfrak h},
$$
$$
q_0=\frac{d^2\alpha[n^2Rc\alpha+nR(3-n)\beta-cd^2]}
{n^2\mathfrak h},
\qquad
q_1=\frac{d(2-Rc-4n^2\beta)}{2n\mathfrak h}.
\tag{22}
$$
这些系数对 $\alpha$ 至多二次。$q_z$ 的常数项对 $\alpha$ 至多三次；因此它们直接属于逐级首一环境，不产生新的系数分母。

定义
$$
\boxed{
\mathcal B_{20}
=\mathcal R_1[\alpha,z,b]/(q_\alpha,q_z,q_b).}
\tag{23}
$$
按 $\alpha$、$z$、$b$ 依次构造，三个多项式分别首一5、首一2、首一2。所以
$$
\boxed{
\mathcal B_{20}\text{ 在 }\mathcal R_1\text{ 上自由，基为 }
\alpha^i z^j b^k,\quad 0\le i<5,\ 0\le j,k<2.}
\tag{24}
$$
固定次序可取先 $k$、再 $j$、最后 $i$，但结论不依赖这一排列。

这是定义环境的真实自由性。没有把原临界商、某个几何开图或全部物理方案称作自由二十维。任意重根、一次头零、二次判别式零都仍由(23)完整保留。

普通正规形按反向次序计算：先对 $b$ 用 $q_b$ 短除，再对两个 $b$ 系数用 $q_z$ 对 $z$ 短除，最后对四个系数用 $q_\alpha$ 对 $\alpha$ 短除。每一步首一，且保留三个商：
$$
\boxed{
F=Q_bq_b+Q_zq_z+Q_\alpha q_\alpha+
\sum_{i,j,k}f_{ijk}\alpha^iz^jb^k.}
\tag{25}
$$
这是一条有限普通恒等式；没有倒消元头或从若干点值推断等式。

## 7. 新五次不会改变原节点子理想

为了准确说明加入(19)的作用，先在原 $z$ 已付的环中工作。由(15)，
$$
q_\alpha\in(q_z,\nu_1),
$$
所以
$$
\boxed{(q_z,\nu_1,q_\alpha)=(q_z,\nu_1).}
\tag{26}
$$
这条理想等式不经过根理想；它保全部厚度。

在不局部化 $z$ 的裸多项式环中，(12)只给带 $z$ 的来源。本篇没有把(26)外推到那个裸环。正确的顺序是：先用(23)作为覆盖原图的有限必要环境；后继原值商仍局部化实际旧 $z$ 及其余原单位。原图本来就在该开图，因此(26)没有删除一个合法原分支。

也不需要反演 $z$ 在首一 $q_z$ 中的范数。它等于一个含 $\alpha^2r_\alpha$ 的表达式，可能在基环为零；本篇始终只用原商中的实际 $z$ 单位，不给该系数范数新的全局单位地位。

## 8. 八个完整余源及一百六十列的精确范围

沿用前稿全部原定义，不更换某个 N/P 形式。设
$$
L_1=M_1-A_1q_b,\qquad L_2=M_2-A_2q_b,
$$
其中三条 $M_i$ 是原全均值组合；其生成的理想满足
$$
(M_0,M_1,M_2)=(q_b,L_1,L_2).
\tag{27}
$$
完整行 $\mathcal G(v)$、原 $N,P$ 给
$$
N(\mathcal G(v))=N_0+N_vv+N_ee,\quad
P(\mathcal G(v))=P_0+P_vv+P_ee.
$$
五个同一个原 $m$ 的来源准确为
$$
W_0=N_0,\quad W_1=N_v-N_e,\quad
W_2=P_0-2zN_v,
$$
$$
W_3=P_v-2(1-2zn)N_v,\qquad
W_4=P_e-2N_v.
\tag{28}
$$
同尺度关系仍为 $4m^3+N_v=0$，不为三个节点各选一个根。

按此前真实核和完整二次／三次形，$z^3W_j$ 全为
$\mathcal R_1[\alpha,z,b]$ 中的多项式。固定八个值
$$
\boxed{
F_0=\nu_1,\quad F_1=L_1,\quad F_2=L_2,\quad
F_{3+j}=z^3W_j\ (0\le j\le4).}
\tag{29}
$$
它们保全部真 mean、D 节点及共同尺度 N/P 节点；没有只抽取某些头。

令 $f_i$ 为(25)的二十坐标余式，令 $M_\alpha,M_z,M_b$ 为(23)中真实乘法矩阵。完整列族为
$$
\boxed{
\{\,M_\alpha^iM_z^jM_b^k\mathbf f_\ell:
0\le i<5,\ 0\le j,k<2,\ 0\le\ell<8\,\}.}
\tag{30}
$$
它有二十行、一百六十列。其 cokernel 精确等于
$$
\boxed{
\mathcal B_{20}/(f_0,\ldots,f_7)
}
\tag{31}
$$
作为 $\mathcal R_1$ 模的呈示，因为每个乘数都有(24)的全部二十基展开。矩阵乘法的交换性来自同一个真实商；不假定任意手选余行 confluence。

每列的普通来源按(25)、(19)、(16)–(17)、(21)、(4)、(10)、(27)–(29)依次回填。原恢复 $\lambda,J$ 的两误差仍由前稿准确的
$$
\delta_\lambda=-2N_w^0/(zn),\qquad
\delta_J=E_D/R-4d\alpha N_w^0/(znR)
$$
及有限差商补回。于是完整列身份可回到
$N_w^0,E_D,P_D,N_D$、三条原 mean 和五个共同尺度节点组合。额外 $q_\alpha$ 的标签已在(16)给全，不是一个无原来源的辅助假设。

原尺度关系 $4m^3+N_v$ 必须另保，全部物理十一条 H 与十六条最高方程仍必须同时满足。节点呈示没有代替这两组完整系数。

## 9. 单位像、全部厚度与准确长度

原图的其它单位都取它们在(23)中的实际像，随后作局部化。这里包括实际三邻值、两两差、原活动权、六条原边、$Q,\kappa,\Delta$ 及原尺度；此前已成完整边界排除的其它单位也按原范围运输。

不得以任何未知乘法范数替换这些原单位。特别不能因为在泛域里一个矩阵可逆，就把其行列式加入 $\mathcal R_1$ 的已付分母。若使用某个原单位正幂作为后继普通目标，必须保持它的实际同点像和完整分母。

准确的有限结论仅是：

- 每个固定 $(n,\beta)$ 的几何纤维中，(23)具有完整长度20；再施加(29)、物理原值及原单位局部化，只会使核心 $(\alpha,z,b)$ 长度不增。
- 若另加入同一个 $4m^3+N_v$，相应核心尺度环境至多乘3。这不计标号邻根、位置与物理矩阵轨道，不是整个原问题的长度界。
- 局部化后的全基环商未必仍是有限 $\mathcal R_1$ 模；本篇只把(23)、(31)这两个未局部化的定义对象称为有限模，并把上述界明确限定在固定几何纤维。

所有五次、二次的重数都在同一商内保留，不选择某个共轭嵌入，不把方程改成平方自由部分。没有对 $L,K,H_b$ 或 $b-d\alpha$ 取逆。

## 10. 本次完成的实质增量

新的首一五次由原 $z$ 单位和(12)–(17)直接获得，克服的是从 $\mathcal C_N=\alpha^2\mathcal C_5$ 只知乘积的限制。它是四个真实原值的普通组合，且其最高系数由(18)逐项确定。

因此，原 u0 值模型现有一个完整保厚度的两参数有限环境，可继续接全部八余源／一百六十列，或从其中推导其它真实普通必要式。这里没有开始这样的数学执行，没有复播旧泛域或常数域计算，也没有宣称新的消元结果、秩、字段空性或整个 u0 排除。
