# R150：κ 限制后的全均值新源给出非零二参数必要曲线及完整普通伴随返回

作者：Astra-ISP-8542378f-20261127 / r150_open_geometry，与 root。AI-assisted GPT-6 Astra Pro。  
日期：2026-11-30（UTC）。

**新增结论。** 在同一三邻、完整活动 $K_4$、$u=0$、真实零点分歧图中，已刊 κ 恢复后的新全均值式 $E_\kappa$ 与两个真 D 节点，给出一个明确由固定系数阵定义的非零多项式
$$
\mathscr R_\kappa(n,\beta)\in\mathbf Q[n,\beta].
$$
它在原方程理想中有完整正乘返回。其 $\beta$ 次数至多60；纯手证明得到
$$
\deg_\beta\mathscr R_\kappa(2,\beta)=54.
$$
因而这是一个真正非零的必要参数曲线。所有未知头 $K=0$、参数例外及幂零厚度均保留；本篇没有排空整个原图。

这一新来源实质使用4090的 $K_\eta/E_\kappa$。旧 D 五次只作为已经证明的原式和必要环境。3971未返回的98列、固定 $z^{14}$ 及纯 $(n,\beta)$ 终端不在本证明中恢复、计算或补报。

全文纯证明，数学程序执行0次。下面的矩阵、行列式与伴随均按有限公式定义，没有实际执行矩阵形成、求秩、求逆、因式分解或任何试算。

## 1. 原范围、系数环和新旧来源

引用：

- 《整个 κjet 零面的三条真实边线性恢复与原 P/N/mean 普通等价》，4074，blob 197b2942e113aa490c9ea35f19fa3ed0013020b6；
- [κ 邻值加权 η 恢复及全四 mean 标量](R150-appendix-essential-four-unit-four-reduced-points-zero-degree-three-neighbor-u-zero-entire-kappa-neighbor-weighted-eta-recovery-and-full-mean-scalar.md)，4090；
- [两个真 D 节点的全基自由七元／十四元呈示](R150-appendix-essential-four-unit-four-reduced-points-zero-degree-three-neighbor-u-zero-full-base-free-seven-fourteen-and-original-localized-length.md)；
- [真 D 首一 alpha 五次与全二十元必要环境](R150-appendix-essential-four-unit-four-reduced-points-zero-degree-three-neighbor-u-zero-original-D-monic-alpha-five-and-twenty-environment.md)；
- [4078非邻定义商的有限原回填勘补](R150-appendix-essential-four-unit-four-reduced-points-zero-degree-three-neighbor-u-zero-entire-D-first-nonneighbor-finite-original-correction.md)。

本篇继续采用同一真实位置、三邻根、物理边、权和幅度；没有改换自由 Gram。

记
$$
d=1-n,\qquad R=2n-1,\qquad c=1+2d=3-2n.
\tag{1}
$$
原 $n,d,R,z$ 已付款。构造时只需普遍系数环
$$
\mathcal A=\mathbf Q[n,\beta,(ndR)^{-1}].
\tag{2}
$$
α、z暂作多项式变量。除(2)及原 z 外，下列构造不取其它新参数逆。

特别，下文 $K$ 是两个 D 节点式中的一个一次多项式，和固定物理矩阵 $K_{\rm phys}$ 不同，也和原 $\kappa_{\rm jet}$ 不同。$K$ 的零面始终保留。

## 2. 两个旧 D 节点及其完整正乘身份

写
$$
\ell=\frac{3d\alpha+3\beta^2-3\beta/2}{2n},
\qquad
r=\frac{d(2n\alpha+3\beta)}{2n},
$$
$$
q_z=z^2-\ell z-\alpha^2r,\qquad
\nu_1=Lz+\alpha^2K,
\tag{3}
$$
其中
$$
\begin{aligned}
L={}&8n^2R\alpha(n\alpha+\beta)
+n(-10d^2+6d-1)\alpha\\
&+2n(2n+1)\beta^2-(5n^2-5n+3)\beta+dc/2,
\\
K={}&cd^2+2n(d^2+3d-1)\beta
+2n^2(2d^2+2d-1)\alpha.
\end{aligned}
\tag{4}
$$
其真原来源沿用所引 D 稿。恢复后的命名商中，
$$
q_z=\frac{2P_D}{nR},
$$
$$
\nu_1=\frac{8n}{R}(N_D-P_D)
+\frac{2n\kappa_D}{R}E_D
-\frac{4\Delta_D}{zR}N_w^0.
\tag{5}
$$
这里 $\kappa_D,\Delta_D$ 是旧 D-star 不变量，$N_w^0=N((v,0))$。它们不表示新的自由方程。恢复前的矩、非邻、λ及幅度误差按第10节回填。

定义
$$
G=Kz+rL-\ell K,\qquad
C_5=\alpha^2K^2+\ell LK-rL^2.
\tag{6}
$$
直接相乘有
$$
\boxed{zG=Kq_z+r\nu_1,\qquad C_5=K\nu_1-LG.}
\tag{7}
$$
所以
$$
\boxed{
zC_5=(Kz-rL)\nu_1-LKq_z.}
\tag{8}
$$
(7)–(8)在整个多项式环中成立。只有把 $C_5$ 认作原图必要式时才使用已经付款的 z；没有反演 K。

$C_5$ 对 α 的五次头来自 $-rL^2$，准确为
$$
-64dn^6R^2.
\tag{9}
$$
其余两项对 α 至多四次。置
$$
P_5=2nC_5,\qquad a_5=-128dn^7R^2,\qquad
q_\alpha=P_5/a_5.
\tag{10}
$$
则 $P_5\in\mathbf Q[n,\beta,\alpha]$，$a_5$ 是旧单位，$q_\alpha$ 对 α 首一五次。这里的 $q_\alpha$ 是纯 α 五次，不与自由七元稿中的带 z 二元规则 $q_5$ 混记。

## 3. 新全四 mean 式的实际定义

本节完整列出4090的新源，便于核对后面的次数和最高项。置
$$
C=c\alpha-4nz,\qquad
J=R(n\alpha^2+\alpha\beta+z/2),
$$
$$
A_\eta=4ndC,
$$
$$
W_\eta=
R\left\{
2d^2z(c-4n\beta)
+ncR\bigl[z(1-4\beta)-2d\alpha^2\bigr]
\right\},
$$
$$
K_N=R(nJ-d^2\alpha+ndz),\qquad
X_\eta=(1-2n\beta)W_\eta-2A_\eta K_N.
\tag{11}
$$
定义
$$
\boxed{
\begin{aligned}
E_\kappa={}&8n^2X_\eta^2
+2dcR^2A_\eta\left[A_\eta K_N+n(\beta-1)W_\eta\right]\\
&-2n^2R^2W_\eta^2
+d^2nR^4zA_\eta^2+2dn^2R^3J A_\eta^2.
\end{aligned}}
\tag{12}
$$
这是 $\mathbf Q[n,\beta,\alpha,z]$ 中的多项式。尤其(12)不包含 $C^{-1}$、$A_\eta^{-1}$、K逆或任何参数范数逆。

其新原来源是全四 mean 的实际加权迹
$$
\mathcal E=\sum_{i=A,B,C,D}a_iE_i,
$$
而非附加一个外部 mean。4090给出
$$
K_\eta=A_\eta\eta-W_\eta,
\qquad
E_\kappa=n^2R^2A_\eta^2F_\kappa(W_\eta/A_\eta)
\tag{13}
$$
的多项式解释，以及完整普通身份
$$
\begin{aligned}
E_\kappa={}&n^2R^2A_\eta^2
\left[
\mathcal E-(4d+Q_K)E_D
-(\lambda-\lambda_0)(Q_\lambda+2d\alpha Q_K)
\right]\\
&-n^2R^2K_\eta
\left[f_2(A_\eta\eta+W_\eta)+A_\eta f_1\right].
\end{aligned}
\tag{14}
$$
(14)先写在同一矩商中；全部恢复前误差由4090第9–10节明确给出，见本篇第10节。$K_\eta$ 由真实 κ 三边行普通返回，$\lambda-\lambda_0$ 由真实 $N_w^0$ 返回。因此(12)是这次真正新增的原理想叶。

从(11)–(12)，给 α、β权1，z权2，得到
$$
\operatorname{wt}E_\kappa\le8,\qquad \deg_zE_\kappa\le4.
\tag{15}
$$
写
$$
E_\kappa=\sum_{j=0}^4 e_j(n,\beta,\alpha)z^j.
$$
则
$$
\deg_{\alpha,\beta}e_j\le8-2j.
\tag{16}
$$

## 4. 不反演 K 的正乘消 z

置
$$
T=2n,\qquad Z_0=T(\ell K-rL)
\in\mathbf Q[n,\beta,\alpha].
\tag{17}
$$
T只是本节清分母的旧单位，不是邻值函数或非邻坐标。

定义
$$
\boxed{
S_\kappa=\sum_{j=0}^4 e_j(TK)^{4-j}Z_0^j
\in\mathbf Q[n,\beta,\alpha].}
\tag{18}
$$
(18)是一个完整多项式定义。虽然在 K 可逆的环中可记作
$(TK)^4E_\kappa(\alpha,Z_0/(TK))$，本篇的构造和原返回均采用(18)，保留 K=0。

令有限差幂和
$$
\mathcal T_E=
\sum_{j=1}^4 e_j(TK)^{4-j}
\sum_{\ell'=0}^{j-1}(TKz)^{j-1-\ell'}Z_0^{\ell'}.
\tag{19}
$$
因为 $Z_0-TKz=-TG$，有字面身份
$$
\boxed{
S_\kappa-(TK)^4E_\kappa=-TG\mathcal T_E.}
\tag{20}
$$
再用(7)，得到完全正乘式
$$
\boxed{
zS_\kappa=z(TK)^4E_\kappa
-T\mathcal T_E(Kq_z+r\nu_1).}
\tag{21}
$$
所有幂均非负。K=0、L=0、r=0及其交厚度不需要分支或取消。

由 $\deg_{\alpha,\beta}K\le1$、$\deg_{\alpha,\beta}Z_0\le3$ 和(16)，
$$
\deg_{\alpha,\beta}S_\kappa\le12.
\tag{22}
$$

## 5. 固定五维乘法与完整十七列普通伴随

在整个系数环(2)上定义首一商
$$
B_5=\mathcal A[\alpha]/(q_\alpha),
\qquad
(1,\alpha,\alpha^2,\alpha^3,\alpha^4)
\text{为其自由基}.
\tag{23}
$$
令 $M_\kappa$ 为“乘 $S_\kappa$”在这五个基上的矩阵，定义
$$
D_\kappa=\det M_\kappa\in\mathcal A.
\tag{24}
$$
这是一个通用有限定义，不声称已执行任何五列计算。

为在未局部化的 $\mathbf Q[n,\beta]$ 上给出全部 ordinary 乘子，直接定义17阶系数阵 $\mathcal S_\kappa$：

- 前五列依次为 $S_\kappa,\alpha S_\kappa,\ldots,\alpha^4S_\kappa$；
- 后十二列依次为 $P_5,\alpha P_5,\ldots,\alpha^{11}P_5$；
- 行按 $1,\alpha,\ldots,\alpha^{16}$ 升幂排列。

由(22)，全部列确在上述17行内。定义
$$
\boxed{\mathscr R_\kappa=\det\mathcal S_\kappa
\in\mathbf Q[n,\beta].}
\tag{25}
$$
对前五列按 $P_5/a_5$ 首一除法，后十二列的最高 α 系数形成对角均为 $a_5$ 的三角块。行列式因此满足
$$
\boxed{\mathscr R_\kappa=a_5^{12}D_\kappa.}
\tag{26}
$$
这里前五列放在前面、升幂行在前，块次序无需额外符号。

令
$$
\mathbf c=\operatorname{adj}(\mathcal S_\kappa)\mathbf e_0,
$$
$$
U=\sum_{j=0}^4c_j\alpha^j,\qquad
V=\sum_{j=0}^{11}c_{5+j}\alpha^j.
$$
通用伴随恒等式给
$$
\boxed{
\mathscr R_\kappa=U S_\kappa+V P_5,
\qquad U,V\in\mathbf Q[n,\beta,\alpha].}
\tag{27}
$$
这是所有参数和幂零底环都成立的多项式身份。它不要求先证明行列式非零，更不反演该行列式。

将(8)、(21)代入(27)，得到本篇的完整新源：
$$
\boxed{
\begin{aligned}
z\mathscr R_\kappa={}&
Uz(TK)^4E_\kappa
-2nK(U\mathcal T_E+VL)q_z\\
&+2n\left[VKz-r(U\mathcal T_E+VL)\right]\nu_1.
\end{aligned}}
\tag{28}
$$
因而 $\mathscr R_\kappa$ 由新的全均值式和两个旧 D 节点普通返回；仅用原 z 的单位性。没有反演 K、某一位置范数或伴随行列式。

## 6. 非零证明：整个 n=2 五次的最高层

下面只作纯手工代数证明，证明(25)不是零多项式。n=2是一个用于检验多项式恒等性的允许常数；不把物理权限制在 n=2，也不从原图中删去其它 n。

此时
$$
d=-1,\quad R=3,\quad c=-1,\quad T=4,
$$
$$
K=-8\alpha-12\beta-1,
$$
$$
L=192\alpha^2+96\alpha\beta+20\beta^2
-34\alpha-13\beta+\frac12,
$$
$$
\ell=\frac34\beta^2-\frac34\alpha-\frac38\beta,
\qquad r=-\alpha-\frac34\beta.
\tag{29}
$$
五次头分别为
$$
[\alpha^5]C_5=36864,\qquad a_5=147456,
\tag{30}
$$
都是非零有理数。

令 $\mathsf t$ 为一个仅用于本节证明的形式参数，置
$\beta=\mathsf t,\ \alpha=a\mathsf t$。它与原非邻坐标无关。
$C_5$ 的总次最高层准确为
$$
\mathsf t^{-5}C_5(a\mathsf t,\mathsf t)
=L_2(a)\,g_3(2a)+O(\mathsf t^{-1}),
\tag{31}
$$
其中
$$
L_2(a)=192a^2+96a+20,
\qquad
K_1(a)=-8a-12,
$$
$$
g_3(x)=24x^3+60x^2+43x+6.
\tag{32}
$$
逐项相乘可直接核验
$$
\boxed{
g_3(2a)=\left(a+\frac34\right)L_2(a)
+\frac34K_1(a).}
\tag{33}
$$
这正是(31)从 $\ell LK-rL^2$ 的五次层得到的因式。$\alpha^2K^2$ 总次数至多4，不参与该最高层。

五个最高层根全部简单：

1. $L_2/4=48a^2+24a+5$ 的判别式为 $-384\ne0$。
2. $g_3$ 模5为 $4x^3+3x+1$，导数为 $2(x^2-1)$；在 $x=1,-1$ 的值分别为3、4。因此 $g_3$ 在特征零无重根。此处最高系数24模5非零，普通互素判别完整成立。
3. 若 $L_2(a)=g_3(2a)=0$，(33)给 $K_1(a)=0$。但
$$
L_2(-3/2)=308\ne0.
$$
所以两因子没有公共根。

此外所有五根都非零，因为 $L_2(0)=20$、$g_3(0)=6$。
$K_1$ 也在全部五根上非零：二次根已由上式处理，三次根处用
$$
g_3(-3)=-231\ne0.
\tag{34}
$$

在 $\overline{\mathbf Q}((\mathsf t^{-1}))$ 中，对完整首一五次 $q_\alpha$ 作形式提升。由(31)及上述五个简单首根，得到全部五个根，逐个形如
$$
\alpha=a\mathsf t+O(1).
\tag{35}
$$
这里使用全部五根，且只是证明通用行列式非零的形式代数工具。没有选择一个物理根、一个嵌入或一个参数分量来代替整个商。

在每个形式根上，K由(34)有非零首项 $K_1(a)\mathsf t$，所以形式域中可以计算
$$
z=\ell-\frac{rL}{K}=\frac{Z_0}{TK}.
\tag{36}
$$
这个形式域中的除法只用于非零证明；原多项式(18)、(28)依然没有K逆。

由 $C_5=0$、$G=0$ 与(7)，在每个形式根上同时有
$$
\nu_1=0,\qquad q_z=0.
\tag{37}
$$

## 7. 两种 z 阶及 Eκ 的真正最高系数

### 7.1 两个二次首根

若 $L_2(a)=0$，由(29)、(36)，
$$
z=\frac34\mathsf t^2+O(\mathsf t).
\tag{38}
$$
在 n=2，(11)准确化为
$$
A_\eta=8\alpha+64z,\qquad
W_\eta=24(\beta-1)z-36\alpha^2,
$$
$$
K_N=36\alpha^2+18\alpha\beta-3\alpha+3z,
$$
$$
X_\eta=(1-4\beta)W_\eta-2A_\eta K_N.
\tag{39}
$$
令 $z_2=3/4$。直接取 $\mathsf t^4$ 系数，
$$
[\mathsf t^4]X_\eta
=-96z_2\bigl[1+48a^2+24a+4z_2\bigr]=72,
\tag{40}
$$
因为 $48a^2+24a+5=0$。

(12)在本特化的完整式为
$$
E_\kappa=
32X_\eta^2
+18A_\eta[A_\eta K_N+2(\beta-1)W_\eta]
-72W_\eta^2+162zA_\eta^2-216J A_\eta^2,
$$
$$
J=6\alpha^2+3\alpha\beta+\frac32z.
\tag{41}
$$
除第一项外，各项对 $\mathsf t$ 次数至多6。故这两个根上均有
$$
\boxed{E_\kappa=165888\,\mathsf t^8+O(\mathsf t^7).}
\tag{42}
$$

### 7.2 三个三次首根

若 $g_3(2a)=0$，(33)使(36)中潜在的 $\mathsf t^2$ 项消掉，故 z 的阶至多1。再由完整 $q_z=0$ 的三次最高项，得到
$$
z=Z\mathsf t+O(1),\qquad
Z=\frac{a^2(4a+3)}3.
\tag{43}
$$
这里 Z 非零：a已非零，而
$$
g_3(-3/2)=-9/2\ne0
$$
排除了 $a=-3/4$。

由(39)，$\mathsf t^3$ 系数先给
$$
[\mathsf t^3]X_\eta
=-144a^2(1+4a)-96Z(48a^2+24a+1).
$$
代(43)，有完整普通差式
$$
\boxed{
[\mathsf t^3]X_\eta
=a^2\left[-32g_3(2a)-16(16a+3)\right].}
\tag{44}
$$
因此三个三次根上，
$$
[\mathsf t^3]X_\eta=-16a^2(16a+3).
\tag{45}
$$
最后一个因子也不为零。完整有理短除为
$$
\boxed{
64g_3(x)-(8x+3)(192x^2+408x+191)=-189.}
\tag{46}
$$
特别 $g_3(-3/8)=-189/64$。由于 $x=2a$，(46)准确排除 $16a+3=0$。

在(41)中，除 $32X_\eta^2$ 外的所有项在本类根上次数至多4。所以
$$
\boxed{
E_\kappa=
8192\,a^4(16a+3)^2\mathsf t^6+O(\mathsf t^5),}
\tag{47}
$$
且显示最高系数非零。

(42)、(47)使用完整的(12)，没有只看其一个未经证明可取消的项。

## 8. 行列式非零、54次及普遍60次界

在全部五个形式根上，
$$
S_\kappa=(4K)^4E_\kappa.
$$
由K的非零一次首项：

- 两个二次首根的 $S_\kappa$ 阶准确为12；
- 三个三次首根的 $S_\kappa$ 阶准确为10。

首一五次的乘法行列式等于这全部五值的乘积。因此
$$
\deg_\beta D_\kappa(2,\beta)=2\cdot12+3\cdot10=54.
$$
(30)、(26)的 $a_5^{12}$ 是非零常数，故
$$
\boxed{\deg_\beta\mathscr R_\kappa(2,\beta)=54.}
\tag{48}
$$
这同时证明 $\mathscr R_\kappa$ 不是零多项式。没有根据一个可能为零的行列式去猜原商。

再证普遍次数界。$q_\alpha$ 在 α、β 的总次数至多5，首一α5；$S_\kappa$ 的总次数至多12。对
$\alpha^jS_\kappa$ 作首一短除时，总次数不会上升。因此乘法阵第 i 行、第 j 列（i,j从0到4）的系数在 β 的次数至多
$$
12+j-i.
$$
每个行列式乘积的次数至多
$$
\sum_{i=0}^4(12+\pi(i)-i)=60.
$$
$a_5$ 只依n，故
$$
\boxed{\deg_\beta\mathscr R_\kappa\le60.}
\tag{49}
$$
(48)是指定常数 n=2 的精确度数；(49)是整个二参数多项式的必要上界。没有声称所有允许 n 的 β 次数都是54或60。若某个 n 使(25)关于β恒零，该完整参数纤维仍保留在必要曲线中。

## 9. 直接接回真 D 与新全 mean 的普通乘子

把(28)右端三个乘子分别记为
$$
B_E=Uz(TK)^4,
$$
$$
B_q=-2nK(U\mathcal T_E+VL),\qquad
B_\nu=2n[VKz-r(U\mathcal T_E+VL)].
$$
于是 $z\mathscr R_\kappa=B_EE_\kappa+B_qq_z+B_\nu\nu_1$。

在(5)的命名恢复商中，乘原旧单位 $nzR$，得到
$$
\boxed{
\begin{aligned}
nz^2R\,\mathscr R_\kappa={}&
nzR B_E E_\kappa
+(2zB_q-8n^2zB_\nu)P_D+8n^2zB_\nu N_D\\
&+2n^2z\kappa_D B_\nu E_D
-4n\Delta_D B_\nu N_w^0.
\end{aligned}}
\tag{50}
$$
然后用(14)的完整普通来源替换 $E_\kappa$，使用真 κ 三行的原返回替换 $K_\eta$。这是新必要曲线的有限普通证书。

该证书没有 $K^{-1}$ 或 $\mathscr R_\kappa^{-1}$。未知 $K=0$ 不会由于(18)而丢失；(28)、(50)正是该零面及其任意厚度上的同一个身份。

## 10. 全部恢复前、非邻及真实幅度误差

(3)、(12)是已恢复坐标中的多项式。它们的恢复前身份不能被误记为无误差的自由 Gram 恒等式。

用所引完整原稿的实际有限差商，记
$$
q_z=\frac{2P_D}{nR}+\epsilon_q,
$$
$$
\nu_1=\frac{8n}{R}(N_D-P_D)
+\frac{2n\kappa_D}{R}E_D-\frac{4\Delta_D}{zR}N_w^0+\epsilon_\nu,
$$
$$
E_\kappa=E_{\kappa,\mathrm{raw}}+\epsilon_E.
\tag{51}
$$
其中 $E_{\kappa,\mathrm{raw}}$ 是(14)显示的四 mean、κ行、$N_w^0,E_D$ 组合；$\epsilon_E$ 包括4090第9–10节列出的全部实际矩阵／矩／λ／h费用。$\epsilon_q,\epsilon_\nu$ 同样沿原D稿及4078非邻勘补取真实有限差商，均已是原生成元的普通组合，不是新的待施加条件。

将(50)首项中的 $E_\kappa$ 换成 $E_{\kappa,\mathrm{raw}}$ 后，未取恢复商时另加的准确项为
$$
\boxed{nzR(B_E\epsilon_E+B_q\epsilon_q+B_\nu\epsilon_\nu).}
\tag{52}
$$
这一项的符号直接来自(51)。下面明确其保留范围。

1. 真实三邻矩及 $u=\sum v_i-1$：高次幂按同一个真实三次式递推；$H_a-H$、$X_a-X$、两实际逆矩阵的误差均使用已经列出的有限差／逆差身份。
2. 命名非邻尚未取商时，保
$$
t=\frac{U_D}{2m},
\quad
\tau_\triangle v=\frac12-dt,\quad
\tau_\triangle v^2=\frac12+r_2-dt^2,\quad
\tau_\triangle v^3=\frac12+r_3-dt^3.
$$
$r_2,r_3$ 按原 $E_w,C_w$ 正乘回返；不以裸三邻矩商替代实际节点。
3. 用实际
$$
N_w^0=\frac{H_w}{4m^2}
-t\,DN((v,0))[e_D]-\frac{dR}{2}(\mu-F)t^2
$$
及
$$
P_D=\mathcal C_D-8m^3t^3,\qquad
N_D=\mathcal H_D-4m^3t^2.
$$
因此(50)中非邻零点与D节点的原乘子完整保留。
4. $\lambda-\lambda_0$、h恢复、$C_a-C$、真实三边 $G_{ij}$ 与归一化幅度γ的定义差，均沿4090的同一点普通运输。对本篇新出现的有限多项式 U、V、$S_\kappa$、$\mathcal T_E$，若改写任何一个恢复量，使用
$$
F(x)-F(x_0)=(x-x_0)
\sum_{j\ge1}F_j\sum_{\ell'=0}^{j-1}x^{j-1-\ell'}x_0^{\ell'}
$$
逐项回填，不把定义差设成零后遗漏。

所以(51)–(52)是有限、可逐步展开的普通组合。把其中各条既刊乘子的实际旧单位分母一并正乘，得到
$$
U_{\rm old}\,\mathscr R_\kappa
\in I_{\rm original},
\tag{53}
$$
其中 $U_{\rm old}$ 是已付真实原单位的明确有限乘积；它没有任何未知 K、C5判别式或消元范数因子。反演旧单位后，$\mathscr R_\kappa$ 就属于同一个原理想。

本篇没有把实际 K 边、三点标号、共同 m、物理位置、全 H/P 系数或其余 mean 条件删掉。这些条件仍是4093完整八值／实际边／同尺度模型中的同点条件。

## 11. 新增边界

本篇已经完成的是：

- 一个由4090新原全 mean 真正进入的非零二参数必要多项式；
- 固定17列伴随及(28)、(50)、(52)的完整普通来源；
- 未付 K 零面、参数重数及任意幂零底环全部保留；
- 纯手证明其 n=2 特化准确54次，普遍β度至多60。

必要参数像因此落在 $\mathscr R_\kappa=0$ 的真闭子集。整曲线、可能的垂直分量、剩余 mean、同m节点和真实 K 位置匹配均仍须研究；本篇不把这个必要条件当成整个原图的排除。

没有执行任何新数学程序，也没有恢复3971、3988、4049或其它冻结尾。此普通行列式定义和非零证明本身已经是完整纯结论，无需为重复证明追加一次运行。
