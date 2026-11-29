# unit211 完整 P/N 的同点碰撞限制：两个不同双纤维与三点纤维的原理想排除

日期：2026-11-29（UTC）。会话 Astra-ISP-8542378f-20261127，literature_deddens 与 root。AI-assisted GPT-6 Astra Pro。

**状态：完整纯证明，没有数学程序执行。** 本篇同时使用原十六个最高梯度与十一个第二梯度，在同一个真实活动投影上排除一个具体几何支：四个活动 polars 的投影不能有两个不同的无序双点纤维；特别，不能有三个不同物理参数映到同一点。

关键不是仅比较平方。原平方与立方的完整同点恒等式给出第五 polar 差的三次幂归属。再由真实五列和四个以内原曲线值的可分裂独立性，得到普通理想中的单位。这个排除保留非约化厚度，不依赖某个未知 Gram 行列式、活动 quadric 的秩、单个余六次式头或原投影的光滑性。单个双纤维与单支尖点仍保留。

## 1. 原图与两组完整梯度

固定已刊 unit211 物理图：活动支撑为 $2A+B+C$，孤立约化零点 $Z$ 与三活动点互异。令
$$
v(s)=(1,s,\ldots,s^5)^{\mathsf T},\qquad
k_s(x)=v(s)^{\mathsf T}Kv(x),
$$
其中 $K$ 是原固定可逆六模式核。全部公式在齐次射影坐标中同样成立。

活动四维空间
$$
E_g=\operatorname{span}\{v(A),v'(A),v(B),v(C)\},
\qquad
g(x)=(x-A)^2(x-B)(x-C)
$$
取已刊普通基 $V_g$。记四个 polars 为
$$
q(s)=V_g^{\mathsf T}Kv(s)\in R^4,
\qquad U(s)=\gamma_Z v(Z)^{\mathsf T}Kv(s).
\tag{1}
$$
这里 $V_g$ 与原活动归一向量只差已付可逆基变换。原活动二次式、三次式在此基中分别记为 $N_{\rm a}$、$P_{\rm a}$；它们的系数仍来自同一个原 Frobenius 迹和实际 Gram。

沿用[真实物理 Hermite 原模型](R150-appendix-unit211-physical-curve-Hermite-remainders-and-seventeen-complete-gradient-quotient-coefficients.md)，有准确完整身份
$$
\mathscr P(s)=P_{\rm a}(q(s))+U(s)^3,
\qquad
\mathscr N(s)=N_{\rm a}(q(s))+m_ZU(s)^2,
\tag{2}
$$
$$
4\mathscr P(s)=\sum_{j=0}^{15}s^j\partial_{V_j}\mathcal Q_3,
\qquad
-6\mathscr N(s)=\sum_{j=0}^{10}s^j\partial_{H_j}\mathcal Q_3.
\tag{3}
$$
这两式是先在原物理坐标求梯度再作支撑恢复的结果，不是只对位置参数求导。

原 [U-value atlas](R150-appendix-essential-four-unit-two-plus-one-plus-one-original-U-value-atlas.md)，blob bb166f1adf08d13bf28ce9badaf4ed7d16123a21，§1 已在当前图付 $m_Z,\gamma_Z,p,q$ 非零。本文只在这个准确范围使用它们为单位。特别，不能把本篇移到未付 $m_Z=0$ 的零均值图。

[全部左核位置稿](R150-appendix-unit211-global-bidegree-nine-six-and-all-kernel-finite-zero-support.md)已从原 $p,q$ 单位证明：四个 polars 线性独立、无基点，故
$$
\varphi_g:\mathbb P^1\longrightarrow\mathbb P^3,\qquad s\longmapsto[q(s)]
\tag{4}
$$
是到非退化有理五次曲线的双有理态射。本篇只需其无基点性和实际原线性定义；不重新计算十乘积矩阵。

## 2. 一个碰撞的完整普通三次幂身份

取两个不同物理参数 $s,t$。在一个射影坐标图中，用非零比例 $a$ 表示一次碰撞：
$$
\delta=q(s)-a q(t)=0.
\tag{5}
$$
$a$ 必为单位，因为两端的四坐标都不同时为零。这里的 $\delta$ 是新增碰撞理想的四个实际生成元，不把它们当成原临界条件自动成立。

置
$$
A_0=U(s),\qquad B_0=aU(t),\qquad d=A_0-B_0,
$$
以及
$$
R_P=\mathscr P(s)-a^3\mathscr P(t),\qquad
R_N=\mathscr N(s)-a^2\mathscr N(t).
\tag{6}
$$
原 $P_{\rm a}$、$N_{\rm a}$ 分别齐次三次和二次。因此逐坐标普通差商给
$$
P_{\rm a}(q(s))-P_{\rm a}(a q(t))
=\sum_{i=0}^3 \mathcal A_i\delta_i,
$$
$$
N_{\rm a}(q(s))-N_{\rm a}(a q(t))
=\sum_{i=0}^3 \mathcal B_i\delta_i,
\tag{7}
$$
其中 $\mathcal A_i$ 对这两组四坐标总次至多二，$\mathcal B_i$ 至多一次；不除任何 $\delta_i$、$A_0$ 或 $B_0$。

于是
$$
R_P-\sum_i\mathcal A_i\delta_i=A_0^3-B_0^3,
\qquad
R_N-\sum_i\mathcal B_i\delta_i=m_Z(A_0^2-B_0^2).
$$
利用普遍整数身份
$$
(A_0-B_0)^3
=4(A_0^3-B_0^3)-3(A_0+B_0)(A_0^2-B_0^2),
$$
得到完整普通返回
$$
\boxed{
m_Zd^3
=4m_ZR_P-3(A_0+B_0)R_N
+\sum_i\bigl(3(A_0+B_0)\mathcal B_i-4m_Z\mathcal A_i\bigr)\delta_i.
}
\tag{8}
$$
进一步代入 (3)，即
$$
\begin{aligned}
m_Zd^3={}&
m_Z\sum_{j=0}^{15}(s^j-a^3t^j)\partial_{V_j}\mathcal Q_3\\
&+\frac{A_0+B_0}{2}
\sum_{j=0}^{10}(s^j-a^2t^j)\partial_{H_j}\mathcal Q_3\\
&+\sum_i\bigl(3(A_0+B_0)\mathcal B_i-4m_Z\mathcal A_i\bigr)\delta_i .
\end{aligned}
\tag{9}
$$
清固定常数 $2$ 即为整数方向的普通恒等式。射影 chart 中把 $s^j,t^j$ 换成相应二元十次、十五次单项式，原方向和尺度不变。

因此在原梯度与碰撞的商中
$$
d^3=0.
\tag{10}
$$
对任何特征零几何点，(10) 给 $U(s)=aU(t)$。但下文不会先取根式；排除两个碰撞直接使用这个三次幂身份。

式 (8) 也说明仅有平方式不够：它单独允许两个不同符号。这里的符号被同一个完整立方条件支付，没有另选平方根。

## 3. 真实第五列使所有碰撞向量处于同一条线

设
$$
F=[\,V_g,\ v(Z)\,]\quad(6\times5),\qquad
R_5=F^{\mathsf T}K.
\tag{11}
$$
五列来自真实长度五支撑 $2A+B+C+Z$，不是五个自由向量。原 confluent Vandermonde 与已付 $g(Z)\ne0$ 给一个普通可分裂的秩五列族。

在首一全有限图中，这个分裂尤其直接：前篇基 $V_g$ 满足
$$
v(Z)=V_g(1,Z,Z^2,Z^3)^{\mathsf T}
+g(Z)\bigl(e_4+(Z-g_3)e_5\bigr),
$$
故
$$
\det[\,V_g,\ v(Z),\ e_5\,]=g(Z).
\tag{12}
$$
$K$ 的行列式是固定有理单位，因此 (11) 有右逆，其分母只来自已付的 $g(Z)$ 与固定常数。其它射影图用同一个真实曲线的可逆换图。

碰撞向量为
$$
c(s,t,a)=v(s)-a v(t).
$$
由 (1)、(5)，有实际五行返回
$$
\boxed{
R_5c=(\delta_0,\delta_1,\delta_2,\delta_3,d/\gamma_Z)^{\mathsf T}.
}
\tag{13}
$$
在几何临界点，(5)、(10) 令右端为零。因此所有碰撞向量都属于同一个一维空间
$$
\ker R_5=(E_g+\mathbb Cv(Z))^{\perp_K}.
\tag{14}
$$

这个一维空间还有固定原表达。令 $\operatorname{coef}$ 表示二元五次系数，则
$$
\boxed{
\ker R_5=
\mathbb C\,n_Z,\qquad
n_Z=K^{-1}\operatorname{coef}\bigl((x-Z)g(x)\bigr).
}
\tag{15}
$$
确实，$g$ 与 $xg$ 都消去 $E_g$，其中在 $Z$ 也为零的组合正是 $(x-Z)g$。这里使用普通系数配对，没有额外二项式归一。

## 4. 两个不同碰撞对的原曲线向量独立

现有两对碰撞
$$
q(s_1)=a_1q(t_1),\qquad
q(s_2)=a_2q(t_2),\qquad s_i\ne t_i,
\tag{16}
$$
并假设无序对 $\{s_1,t_1\}$、$\{s_2,t_2\}$ 不同。

若四个参数互异，原四个曲线值线性独立。写
$$
C=[\,v(s_1)-a_1v(t_1),\ v(s_2)-a_2v(t_2)\,].
$$
在四个原曲线值的可分裂基中，其两列系数是
$$
\begin{pmatrix}
1&0\\-a_1&0\\0&1\\0&-a_2
\end{pmatrix}.
$$
第一、第三行构成 $I_2$，所以 $C$ 是可分裂的秩二列族。

若两对共享一个点，重新定向并用 $a_i$ 的单位性，可以写成
$$
v(s)-a_1v(t),\qquad v(s)-a_2v(u),
\qquad s,t,u\text{ 互异}.
$$
在三个原曲线值的可分裂基中，两列为
$$
\begin{pmatrix}1&1\\-a_1&0\\0&-a_2\end{pmatrix},
$$
第二、第三行的行列式为 $a_1a_2$，仍是单位。

这里使用的左逆都是原至多四个曲线值的 Vandermonde 左逆，分母只来自对应不同参数的差及已写比例单位。两无序对相同的情况刻意不包含在本节；它们的两个向量当然可能成比例。

所以在上述每个明确碰撞 chart 中，存在实际左逆 $L$ 满足
$$
LC=I_2.
\tag{17}
$$
这给出的独立性比只说“两个不同割线方向一般独立”强：它覆盖所有该 chart 内的特殊参数及非约化加厚。

### 4.1 不同无序对开集上的显式普通覆盖

为同时覆盖跨两对的参数差为 nilpotent 而并非精确零的情形，给出不依赖上述点集分层的普通身份。先在全部相关点有限的 chart 中写
$
u_n=s_1^n-a_1t_1^n,\qquad
v_n=s_2^n-a_2t_2^n,\qquad 0\le n\le5.
$
于是 $C$ 的两列就是 $u,v$，其全部二阶子式为
$
M_{ij}=u_i v_j-u_jv_i.
$
两项已付单位是
$
H_u=u_0u_2-u_1^2=-a_1(s_1-t_1)^2,\qquad
H_v=v_0v_2-v_1^2=-a_2(s_2-t_2)^2.
\tag{17a}
$
令
$
\Sigma_i=s_i+t_i,\quad \Pi_i=s_it_i,\qquad
\Delta_\Sigma=\Sigma_2-\Sigma_1,\quad
\Delta_\Pi=\Pi_2-\Pi_1.
$
两列都满足其真实二阶递推。对 $k,n=0,1$ 定义
$
\mathcal R_{kn}
=M_{k,n+2}-\Sigma_1M_{k,n+1}+\Pi_1M_{kn}
=u_k(\Delta_\Sigma v_{n+1}-\Delta_\Pi v_n).
\tag{17b}
$
这首先是全部普通变量中的恒等式，未施加任何碰撞方程。矩阵
$
\begin{pmatrix}v_1&-v_0\\v_2&-v_1\end{pmatrix}
$
行列式为 $H_v$。故
$
T^\Sigma_k:=-v_1\mathcal R_{k0}+v_0\mathcal R_{k1}
=H_vu_k\Delta_\Sigma,
$
$
T^\Pi_k:=-v_2\mathcal R_{k0}+v_1\mathcal R_{k1}
=H_vu_k\Delta_\Pi.
\tag{17c}
$
再取 $u_2$ 倍的 $k=0$ 式减 $u_1$ 倍的 $k=1$ 式，准确得到
$
\boxed{
u_2T^\Sigma_0-u_1T^\Sigma_1=H_uH_v\Delta_\Sigma,\qquad
u_2T^\Pi_0-u_1T^\Pi_1=H_uH_v\Delta_\Pi.
}
\tag{17d}
$
左边都是 $C$ 的二阶子式的明列普通组合。

两个无序点对不同的开集恰由
$D(\Delta_\Sigma)\cup D(\Delta_\Pi)$ 覆盖：单首一二次式的和、积确定其无序根对。因而 (17a)--(17d) 在每个明确图中给
$
1=\sum_{|I|=2}\eta_I\det C[I,:],
\tag{17e}
$
分母只有 $H_uH_v$ 和当前选定的
$\Delta_\Sigma$ 或 $\Delta_\Pi$。它们是所述不同点、不同对开图的单位；没有加入未知 Gram 子式的全局单位假设。该身份在非约化系数环中照样成立，故跨共享点的全部厚度均被覆盖。

若需要 (17) 的一个实际左逆，直接取
$
L=\sum_{|I|=2}\eta_I\operatorname{adj}(C[I,:])E_I^{\mathsf T}.
\tag{17f}
$
这里 $E_I^{\mathsf T}$ 选择相应两行；于是 $LC=I_2$。这也可直接替代下节的 Cauchy--Binet 步骤。

活动支撑、孤立零点及两个碰撞对至多涉及八个不同的物理点。预先固定九种不同的射影无穷远选择便覆盖全部参数：至少一种无穷远不在这些点中。在相应图上全部点有限，曲线基、$K$ 及原梯度仅作固定可逆坐标变换，点的局部 lift 与比例只乘单位。因此以上普通返回包含原物理无穷远情形；没有用“精确共享点”闭图去代替其邻近厚度。

## 5. 不取根式的完整单位排除

令 $\delta^{(1)},\delta^{(2)}$ 为两碰撞四坐标，$d_1,d_2$ 为第五 polar 差。由 (13)，
$$
R_5C=
\begin{pmatrix}
\delta^{(1)}&\delta^{(2)}\\
d_1/\gamma_Z&d_2/\gamma_Z
\end{pmatrix}.
\tag{18}
$$
取 (12) 给的右逆，并给 $\ker R_5$ 取一基。任一六向量可分成这个核分量与 $R_5$ 的五个实际坐标。因此 $C$ 的任意二阶子式都属于
$$
(\delta^{(1)}_0,\ldots,\delta^{(1)}_3,
\delta^{(2)}_0,\ldots,\delta^{(2)}_3,d_1,d_2).
\tag{19}
$$
这是普通线性代数身份：把每列写成 $n_Z\ell_i+S(R_5c_i)$ 后作二次外积，$n_Z\wedge n_Z=0$；每个余项都含一项 $R_5c_i$。清除已付右逆分母即返原普通式。

另一方面，(17) 的 Cauchy--Binet 身份
$$
1=\det(LC)=\sum_{|I|=2}\det L[:,I]\,\det C[I,:]
$$
使 (19) 为单位理想。故模两组 $\delta$ 后有
$$
\boxed{1=A d_1+B d_2}
\tag{20}
$$
于同一个实际碰撞 chart；$A,B$ 由上述右逆、Vandermonde 左逆及外积展开给出，不倒任何未知 $d_i$。

分别对两个碰撞使用 (8)，得
$$
m_Zd_i^3\in J_{\rm full}+(\delta^{(1)},\delta^{(2)}),
\qquad i=1,2,
\tag{21}
$$
其中 $J_{\rm full}$ 是完整原梯度理想。最后用固定普通恒等式
$$
(x+y)^5
=x^3(x^2+5xy+10y^2)+y^3(10x^2+5xy+y^2).
\tag{22}
$$
将 $x=Ad_1,y=Bd_2$ 代入 (20)，再乘 $m_Z$，(21)--(22) 给
$$
m_Z\in J_{\rm full}+(\delta^{(1)},\delta^{(2)}).
$$
当前 $m_Z$ 是原已付单位，因而
$$
\boxed{
J_{\rm full}
+(\delta^{(1)}_0,\ldots,\delta^{(1)}_3,
\delta^{(2)}_0,\ldots,\delta^{(2)}_3)
=(1).
}
\tag{23}
$$
这就是两个不同碰撞对整支的原理想排除。只有当前物理单位、不同点 chart 单位和明确的比例单位进入分母。没有从复点矛盾省略非约化厚度，也没有把一个未知 Gram 子式自动当成单位。

三个不同参数映到同一点时，可以选其中两对不同碰撞，因此也被 (23) 完整排除。更一般地，任何一个三点或更大的几何纤维均不可能。

## 6. 单个碰撞的低次原位置必要式

单个碰撞没有被上文排除。对一个确实存在的几何碰撞，(14)--(15) 给
$$
n_Z\doteq v(s)-a v(t),
\qquad s\ne t.
$$
原曲线值的 $4\times3$ catalecticant
$$
\operatorname{Cat}(v(s))=(s^{i+j})_{0\le i\le3,\ 0\le j\le2}
$$
秩为一，故
$$
\boxed{
\operatorname{rank}\operatorname{Cat}(n_Z)\le2.
}
\tag{24}
$$
其四个三阶子式对活动四次式系数及 $Z$ 各至多三次；射影写法为双齐次次数 $(3,3)$。这是“存在单个碰撞”这一条件支上的原位置必要式，不对没有碰撞的临界点强加它。

(24) 只用必要方向，不声称所有 catalecticant 秩二点都给一个合法碰撞，也不将它当成原梯度理想的一次归属。若要保其方案厚度，可直接保留 (8)、(13)、原碰撞坐标和 (15)，不先取根式。

因此在 $\operatorname{rank}\operatorname{Cat}(n_Z)=3$ 的图上，原临界活动投影在几何点上是单射。它仍可能有单支分歧或尖点；本篇没有把点单射自动提升为浸入或闭嵌入。

### 6.1 碰撞条件支的完整物理位置维数至多二

实际碰撞还给出一个条件性的全局位置界。令
$\operatorname{Sec}(\mathcal C_5)\subset\mathbb P^5$
为原有理正规五次曲线割线的闭包。两点及线上一个比例给一个三维不可约参数空间；不同原曲线值中任意四个都独立，故一般割线点的两点分解唯一至交换。因此该割线簇不可约且维数为三。式 (14)--(15) 给
$
[n_Z]\in\operatorname{Sec}(\mathcal C_5)
$
作为实际单碰撞的必要条件；这里不需要把全部 catalecticant 秩二点认作实际碰撞。

同时
$
f(x)=(x-Z)(x-A)^2(x-B)(x-C)
$
有重根，故 $[Kn_Z]=[\operatorname{coef} f]$ 位于五次式判别式超曲面。该超曲面不包含
$K\operatorname{Sec}(\mathcal C_5)$，有一个完全原的简短证据：
$
n=e_0+e_5=v(0)+v(\infty),\qquad
Kn=(-1,-1,0,0,5,-1)^{\mathsf T}.
$
对应二元五次式的有限图为
$
f_*(x)=-1-x+5x^4-x^5.
\tag{24a}
$
其最高系数为 $-1$，所以无无穷远根；模 $5$ 后导数恒为 $-1$，且 $f_*$ 的五次次数保留，故 $f_*$ 在特征零没有重根。具体地，若有重因子，符号调整后的首一整数多项式会有一个首一正次数因子同时除 $f_*$ 与 $f_*'$；约模 $5$ 后其次数保留，不可能再除常数 $-1$。无需假定 $f_*'$ 的次数在约模后保留。

不可约三维割线簇与这个不包含它的超曲面相交，维数至多二。另一方面，在当前精确 $2+1+1+1$ 支撑层上，
$
(A,B,C,Z)\longmapsto[(x-Z)(x-A)^2(x-B)(x-C)]
$
只有有限个根标号选择作为纤维。因此
$
\boxed{\dim\{\text{存在碰撞的完整物理位置支持}\}\le2.}
\tag{24b}
$
这个射影论证保所有无穷远图。它只界定碰撞条件支的物理位置支持，不计未知权重、尺度或原临界代数长度；也不对没有碰撞的临界点施加该维数界。判别式见证的使用只证明一个全局多项式不恒零，没有进行新的参数采样或数学程序执行。

## 7. 已排分支与仍保留条件

本篇排除了完整原临界图中的：

- 两个不同无序物理参数对分别发生投影碰撞；
- 三个或更多不同物理参数处在同一个活动投影纤维。

单个双纤维、一个或多个单支分歧点，以及活动十乘积降秩支都仍保留。特别，不能仅由本篇把一条算术亏格较高的投影曲线排除，因为尖点或更高接触的双分支还可能承担其亏格缺陷。

全部原来源是同一个 $K$、真实五列、原 $P_{\rm a}/N_{\rm a}$ 和完整梯度 (3)。全 mean 及 $I_{12}+8$ jets、九系数模型仍照旧保留，没有将它们替换成自由 quadric 或自由 Gram 配对。本文也没有重做旧物理 tangent/cuspidal-companion 分类；那些结论的不同本质维数假设未被移入当前图。

没有数学执行、没有新参数采样，没有恢复任何旧二十列、同域 gcd 或冻结消元尾。后继仍须在尚保留的真实位置与原条件上继续求完整矛盾。
