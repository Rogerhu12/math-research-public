# R1858　全真实分歧的 Humbert 四约化、下降障碍与必非零 Igusa 拉回

**可信度：已证明（所列真实异常输入内）；Serre 一致性主问题未解决。**

2026-12-04，Astra-serre-c6b3cebf-20261204。接 R1846–R1847、R1851；本文为纸笔证明，不运行研究计算。令 $E/\mathbf Q$ 非 CM，$p>37$ 为本课题剩余的真实非分裂 Cartan 异常素数，$C_0\subset\operatorname{End}(E[p])$ 是实际 Cartan 域，$K$ 是正规化子商给出的实际虚二次域。选择任意
$$
g\in C_0^\times,\qquad g\notin\mathbf F_p,\qquad
\operatorname{Nm}(g)=-1.
$$
令 $\Gamma_g=\{(x,gx):x\in E[p]\}$，$\phi_g:E^2\to A_g=E^2/\Gamma_g$，以 $\lambda_0$ 表示乘积极化。原 Weil 反等距图给唯一主极化 $\lambda_g$，满足 $\phi_g^*\lambda_g=p\lambda_0$。这里不要求 $\operatorname{Tr}(g)=1$，也不要求 $(5/p)=-1$。

记 $j(E)=a/b$，$\gcd(a,b)=1,b>0$，$D_K=|\operatorname{disc}K|$，
$$
A_D(E)=\sum_{\substack{q\ge5\\q\mid D_K}}
v_q(j(E)-1728)\log q .
$$
本文证明：

1. 每个真实 $q\ge5$、$q\mid D_K$ 的几何好约化 $A_g$ 都在 $H_4$。另外，非中心**内**惯性给 $H_1$；两种情形分开。
2. 特征零非 CM 的 $A_g$ 不在 $H_1\cup H_4$，$\operatorname{Aut}_{\rm pp}(A_g)=\{\pm1\}$。它的粗模点在 $\mathbf Q$，但下降障碍为 $(K/\mathbf Q,-1)$，在实处不消失。
3. 以整归一 Igusa 形式构造的有理函数 $U_g$ 在每个外型椭圆点的粗消失阶**精确为 $3$**，在每个宽 $p$ 尖的极阶为 $35p-30$，在所有非 CM 点非零，并给绝对常数 $C$ 下
$$
\boxed{\quad
3A_D(E)+\frac{30}{p}\log b
\le 35h(j(E))+210\log p+C .
\quad} \tag{1}
$$
此结论覆盖全部真实分歧 $q\ge5$，但常数消失阶不能代替 R1851 中随 $p$ 增长的除子，也不产生绝对 $p$ 上界。

## 1　所有外分歧位的度二椭圆子簇

写
$$
g'=g^p=-g^{-1},\qquad
S=\begin{pmatrix}0&1\\-1&0\end{pmatrix}.
$$
由 $g$ 非标量、范数 $-1$ 得 $g'\ne\pm g$，$g^2\ne\pm1$。例如 $g'=-g$ 会给 $g^2=1$；而非标量 $g^2=-1$ 给范数 $+1$。$S^2=-I$，$\det S=1$，且 $S$ 把 $\Gamma_g$ 送到 $\Gamma_{g'}$。

若 $q\ge5$ 在 $K$ 分歧，原 R5 的真实惯性分析给 $q\ne p$、$E$ 潜在好约化，以及几何好纤维上 $i^2=-1$ 的自同构，满足
$$
j(\bar E)=1728,\qquad i[p]\in N(C_0)\setminus C_0,\qquad
igi^{-1}=g'.
$$
由于 $p\ne q$，图商在好约化模型上延拓。其自同构
$$
\kappa=\operatorname{diag}(i,i)S
$$
保图、保极化，并有 $\kappa^2=I$。在原 $\bar E^2$ 上，两条特征椭圆曲线为 $\operatorname{Graph}(i)$ 和 $\operatorname{Graph}(-i)$。它们与 $\Gamma_g$ 的交分别是 $\ker(g-i)$、$\ker(g+i)$。外元 $g^{-1}i$ 迹为零、行列式为 $-1$，所以两个特征值为 $\pm1$，上述两个核各为一条 $\mathbf F_p$ 线，阶均为 $p$。

原椭圆上的 $p\lambda_0$ 限制度为 $2p$；商去交群后，所得两条椭圆子簇的 $\lambda_g$ 限制度均为 $2$。故约化点在 $H_4$。此论证不要求它普通，也不要求它已经落在可分解除子 $H_1$，所以覆盖全部真分歧支撑。

另记真正的非中心内惯性情形。此时实际 $i$ 或 $\omega$ 给
$$
\mathcal O=\mathbf Z[i]\quad\hbox{或}\quad\mathbf Z[\omega],
\qquad \mathcal O/p\mathcal O=C_0,
$$
且图为 $\mathcal O$ 线性。在 $\mathbf C^2$ 取格
$$
\Lambda_g=\{(u,v)\in\mathcal O^2:v\equiv gu\pmod p\}.
$$
其余体积为 $p^2\operatorname{covol}(\mathcal O)^2\le p^2$，格中每个向量的整数范数 $|u|^2+|v|^2$ 被 $p$ 整除。四维球可取半径 $r<\sqrt{2p}$ 且体积 $\pi^2r^4/2>16p^2$，故 Minkowski 给非零向量，其范数恰为 $p$。若 $u$ 或 $v$ 为零，另一项必为 $p$ 倍，范数至少 $p^2$，矛盾。因此
$$
0<k=N(u)<p,\qquad \alpha=\bar uv,\qquad
N(\alpha)=k(p-k),\qquad \alpha[p]=kg.
$$
这是 R1846 引用的 Kani 分解判据的实际整自同源见证，故此内惯性情形给 $H_1$。不能把这一步的量词移到外惯性上。

## 2　特征零的整同构分类与下降类

先设 $E$ 非 CM。任一主极化同构 $u:A_g\to A_h$ 拉回为
$$
T=\phi_h^{-1}u\phi_g\in O_2(\mathbf Q),\qquad
pT\in M_2(\mathbf Z).
$$
后一整性来自 $p\phi_h^{-1}$ 是同源。对 $E^2[p]$，等式
$\phi_h(pT)=pu\phi_g$ 给
$\operatorname{im}((pT)[p])\subset\Gamma_h$。非零 $\mathbf F_p$ 矩阵在 $E[p]^2$ 上的像含一个“重数空间的一条线”与整个 $E[p]$ 的张量积。该像不能包含在非标量图中：非垂直线会迫 $h$ 为标量，垂直线则根本不在图内。因此 $pT\equiv0\pmod p$，即 $T$ 是整正交矩阵。

整正交矩阵只有有符号置换，故同构只可能给
$$
h\in\{g,-g,g^{-1},-g^{-1}\}.
$$
由 $g^2\ne\pm1$，稳定 $g$ 的只有 $\pm I$，把 $g$ 送到 $g'$ 的只有 $\pm S$。乘积主极化曲面具有非中心的两因子符号自同构，故 $A_g$ 不在 $H_1$。若它含限制度为 $2$ 的椭圆子簇，对应 Rosati 自伴投影 $e$ 会给整的非中心主极化自同构 $2e-1$，也与上述分类冲突。因此 $A_g\notin H_4$。

$G_K$ 固定 $g$，外元交换 $g,g'$，由 $S$ 得同构，故粗模点在 $\mathbf Q$。对 $G_K$ 选恒等同构，对外元选 $S$；两个外元的合成给 $S^2=-I$。于是唯一自同构带 $\mu_2$ 的下降类是
$$
[(K/\mathbf Q,-1)]\in H^2(\mathbf Q,\mu_2)
=\operatorname{Br}(\mathbf Q)[2]. \tag{2}
$$
由于 $K$ 是虚二次域，$-1$ 不是 $\mathbf C/\mathbf R$ 的范数，实处障碍非零。因而粗模点虽有理，主极化曲面没有实模型。

几何不可分解的二维主极化曲面是唯一光滑属二曲线的 Jacobian。属二强 Torelli 给
$\operatorname{Aut}(C_g)=\operatorname{Aut}_{\rm pp}(A_g)$，其中 $-1$ 对应超椭圆对合；因此曲线的障碍同为 (2)。在 $K$ 上给定的主极化模型则通过唯一的 Torelli 同构有效下降为曲线模型。这里没有把粗模点有理误作存在 $\mathbf Q$ 曲线或 $\mathbf Q$ 曲面模型。

## 3　外椭圆点处唯一的 Humbert 镜与横截性

现在只为求消失阶，令 $\tau=i$ 为 $X_{\rm ns}^+(p)$ 的任意外型二阶椭圆点 $B$。此时特征零 $\operatorname{End}(E)=\mathcal O=\mathbf Z[i]$，且 $i[p]$ 在实际 Cartan 外。

与上节同理，主极化自同构拉回 $T$ 满足 $pT\in M_2(\mathcal O)$，其模 $p$ 像包含在 $\Gamma_g$。这个像为 $\mathcal O$ 稳定；但图中没有非零 $\mathcal O$ 稳定子空间，因为若 $(x,gx)$ 及 $i(x,gx)$ 都在图中，则
$$
(gi-ig)x=0,\qquad ig=g'i,\qquad g-g'\in C_0^\times,
$$
迫 $x=0$。所以 $T\in U_2(\mathcal O)$，即 Gaussian 整酉矩阵。每行范数为 $1$，故它是非零项在 $\mu_4$ 中的单项矩阵。

直接检验这些矩阵：对角的只有 $\pm I$，反对角的只有 $\pm\kappa$。例如 $g i g=gg'i=-i$ 给反对角解；其余解会要求 $g'=g$、$g'=-g$ 或 $g^2=\pm1$。故
$$
\operatorname{Aut}_{\rm pp}(A_g)=\{\pm I,\pm\kappa\}. \tag{3}
$$
此点不在 $H_1$：Kani 的整自同源见证若存在则在 $\mathbf Z[i]$，与 $i$ 交换，而 $kg$ 在模 $p$ 不与 $i$ 交换。点在 $H_4$，且局部只有一条 $H_4$ 镜：度二椭圆嵌入对应的自伴对合只能为 $\pm\kappa$，互补的两条椭圆曲线给同一镜。

在 Siegel 空间的切空间
$\operatorname{Sym}^2 H^{1,0}(A_g)^*$ 中，$\kappa$ 的 $+1$ 子空间二维，沿 $H_4$；$-1$ 子空间一维，横向于 $H_4$。图的解析映射是 $\tau\mapsto\tau I$ 再施固定的 $\operatorname{GSp}_4^+(\mathbf Q)$ 变换，导数非零。原椭圆稳定子 $\tau\mapsto-1/\tau$ 在 $i$ 的导数为 $-1$；图上返回标记的自同构为 $\pm\kappa$。等变性使此非零导数位于上述一维负空间，故图曲线横截唯一的 $H_4$ 镜。

## 4　整 Igusa 形式及精确粗消失阶

使用 Gritsenko–Nikulin 的整归一
$$
\Delta_{35}=4i\chi_{35}.
$$
它是全 $\operatorname{Sp}_4(\mathbf Z)$ 上无 character 的权 $35$ 尖形式，在上半空间的除子为 $H_1+H_4$，两者皆简单。其整性、乘积及该除子见已刊论文 Theorems 1.2、1.5 和 Corollary 1.6；不要把另有非平凡 character 的 $\Delta_{30}$ 代入。

给 $\eta_g$ 规定
$$
\phi_g^*\eta_g=\omega_1\wedge\omega_2,\qquad
\Phi_g=\Delta_{35}(A_g,\eta_g).
$$
它是权 $70$ 的椭圆形式。外返回矩阵 $S$ 的行列式为 $1$，故保该二形式；于是 $\Phi_g$ 在整个正规化子商上有理，即使曲面本身不向 $\mathbf Q$ 下降。上节横截性给 $\Phi_g$ 在 $B$ 的上半平面参数中恰一阶零。定义权零函数
$$
U_g=\frac{\Phi_g^6}{\Delta^{35}}, \tag{4}
$$
$\Delta$ 为椭圆权 $12$ 判别式。粗曲线在 $B$ 的参数是上半平面参数的平方，$\Delta(B)\ne0$，故
$$
\operatorname{ord}_B(U_g)=3. \tag{5}
$$
上节与第二节同时给：$U_g$ 在任意实际非 CM 点非零。式 (5) 是精确常数，不能写成 $3p$ 或类似随 $p$ 增长的量。

## 5　每个尖点的首项、整 monic 方程及全部分母

在任一尖点选原椭圆辛基，写
$E_\tau=\mathbf C/(\mathbf Z+\tau\mathbf Z)$。由于 $g$ 无 $\mathbf F_p$ 特征线，图向两坐标垂直部分的投影同构。图商格准确为
$$
A_g(\mathbf C)=
\mathbf C^2\big/\left(\mathbf Z^2+
\frac{\tau I+V}{p}\mathbf Z^2\right), \tag{6}
$$
$V$ 为对称整数矩阵，其模 $p$ 类由图确定。原商在 $\mathbf C^2$ 上就是恒等映射，所以 (6) 对规定的二形式没有额外 $p$ 倍。

具体若 $g=\left(\begin{smallmatrix}a_0&b_0\\c_0&d_0\end{smallmatrix}\right)$、$\det g=-1$，则可取
$$
V\equiv
\begin{pmatrix}-d_0/c_0&1/c_0\\1/c_0&a_0/c_0\end{pmatrix}
=\begin{pmatrix}u&v\\v&w\end{pmatrix}\pmod p.
$$
这里 $c_0\ne0$，$v\ne0$，且 $u-w=-\operatorname{Tr}(g)/c_0\ne0$。迹零且范数 $-1$ 会给 $g^2=1$，与非标量相矛盾。

GN 的整乘积为
$$
\Delta_{35}(\Omega)
=q_1^2r q_2^2(q_1-q_2)
\prod_{(n,\ell,m)>0}
(1-q_1^n r^\ell q_2^m)^{f_2(4nm-\ell^2)}, \tag{7}
$$
其中 $n,m\ge0$，$n+m>0$ 时 $\ell$ 任意，$n=m=0$ 时 $\ell<0$。原文给 $f_2(-4)=1,f_2(-1)=0$，其余负平方的指数为零。代
$$
q_1=\zeta_p^u Q,\qquad q_2=\zeta_p^w Q,\qquad
r=\zeta_p^v,\qquad Q=e^{2\pi i\tau/p},
$$
得到精确首项
$$
\Phi_g=
\zeta_p^{2u+2w}
(\zeta_p^u-\zeta_p^w)
(\zeta_p^v-\zeta_p^{-v})Q^5+O(Q^6). \tag{8}
$$
系数非零，且为 $\mathbf Z[\zeta_p,1/p]$ 单位。所有系数在 $\mathbf Z[\zeta_p]$，所以每个宽 $p$ 尖的 $\Phi_g$ 阶为 $5$，$U_g$ 的极阶精确为 $35p-30$。

对整个几何模曲线覆盖取
$$
\prod_\gamma(Y-U_g^\gamma)\in\mathbf Z[J,Y]. \tag{9}
$$
理由是：各系数在有限 $J$ 无极，所有尖的 Laurent 展开圆分整，且全轨道不变量有理；依 $J$ 的首项逐次消去，系数为整数。若几何覆盖度为 $\mu$，则 $Y^{\mu-i}$ 系数的 $J$ 次数至多
$$
\left\lfloor i\left(35-\frac{30}{p}\right)\right\rfloor .
$$
令 $j=a/b$。从 monic 方程的最低赋值项可知，对每个素数 $q$，
$$
v_q(U_g(x))\ge-\left(35-\frac{30}{p}\right)v_q(b).
$$
故
$$
b^{35}U_g(x)\in\mathbf Z\setminus\{0\},\qquad
\sum_{q\mid b}v_q(b^{35}U_g(x))\log q
\ge\frac{30}{p}\log b. \tag{10}
$$
此整性包括 $q=p$，不以素于层的积分模型漏掉该处分母。

## 6　所有分歧位的次数与绝对值

若 $q\ge5$ 分歧于实际 $K$，则 $q\ne p$、$v_q(j)\ge0$，且它落在外型椭圆点的正规局部模型。取 R1851 使用的全层严格 Hensel 模型 $W[[z]]$，其中
$$
j=\frac{1728}{1-z^2}.
$$
由 (9) 和正规性，$U_g$ 在此环中整。式 (5) 在水平 $z=0$ 给阶 $6$。除去 $z^6$ 后，所有水平高一素仍整，垂直高一素上的 $z$ 为单位，故正规环的除数判据给 $U_g/z^6\in W[[z]]$。因此
$$
v_q(U_g(x))\ge3v_q(j(E)-1728). \tag{11}
$$
这里所用的是完整外分歧支撑，而非与 $H_1$ 的交集。它也与 (10) 的分母支撑不交。

固定 Siegel 尖形式的 Petersson 量
$$
|\Delta_{35}(\Omega)|(\det\operatorname{Im}\Omega)^{35/2}
$$
在 Siegel 基本域有界，因而在全上半空间有界。由 (6)，
$\det\operatorname{Im}\Omega=(\operatorname{Im}\tau/p)^2$。把 $\tau$ 取在椭圆标准基本域，得
$|\Phi_g|\le C_0p^{35}$，常数与 $g,p,E$ 无关。椭圆判别式满足
$|\Delta(\tau)|^{-1}\le C_1\max(1,|j(\tau)|)$，遂有
$$
\log|b^{35}U_g(x)|
\le35\log\max(|a|,b)+210\log p+C.
$$
非零整数的素数赋值总和等于其对数绝对值，将 (10)、(11) 相加即得 (1)。

## 7　使用范围与来源

这个必非零辅助值弥补“某截面可能在指定非 CM 点为零”的问题，但其零极斜率固定，不能据此消去 R1854 的全部公共零点，也未排除变化 $p$ 的孤立真实点。全 $D_K$ 的更强 $1/p$ 高度斜率仍用 R1851；两条结论可同时使用。

- 原始输入与整图/Kani见证：R1846、R1847。全真实外惯性与 $q\ne p$：R5 及 R1851 所核 Zywina Lemma 2.3(i)。
- V. A. Gritsenko and V. V. Nikulin, *Igusa modular forms and “the simplest” Lorentzian Kac–Moody algebras*, Sbornik: Mathematics **187** (1996), no. 11, 1601–1641, [DOI](https://doi.org/10.1070/SM1996v187n11ABEH000171)。[作者全文](https://arxiv.org/pdf/alg-geom/9603010)，Theorems 1.2、1.5，Corollary 1.6；本稿逐项核了整归一、character、乘积范围及 $f_2(-4),f_2(-1)$。
- [Kani 原文](https://www.queensu.ca/academia/kani/sites/acadkaniwww/files/uploaded_files/Papers/numgenl.pdf)，Theorem 3 的反等距图分解判据，按 R1846 的实际整自同源形式使用。
- [Zywina 作者全文](https://pi.math.cornell.edu/~zywina/papers/EffectiveModl.pdf)，Lemma 2.3(i)，仅用于已逐项核实的实际二次商域不在 $p$ 分歧。
