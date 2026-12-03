# R1：E219的固定权四中央值与原横向导数非零

**状态：已证明。** 本文补一个固定权算术输入；没有证明本题所需的无穷研究素数。3单位断言只用于原始整数plus模符号，完整原3平滑仍有3因子。

记 $I=\mathbb Q(i)$，$\psi_1$ 为 $E_1:y^2=x^3-x$ 的标准CM特征，$f=\theta(\psi_1)$、$F=\theta(\psi_1^3)$，分别为层32、平凡中心特征的权2、4标准新形式。取
$$
\beta=\int_1^\infty\frac{dx}{\sqrt{x^3-x}},\qquad
\chi=\chi_{-219}=\chi_{-3}\chi_{73}.
$$

## 定理

有
$$
L(F\otimes\chi_{-219},2)=L(\overline{\psi}_{219}^{\,3},2)\ne0.
$$
若将 $F$ 的plus特征模符号取为整个整数plus模符号格中原始的生成元，则它在219中央扭曲循环上的值是3单位。原始的精确测试值为 $8\bmod3$。

在母题原完整射线及平滑的归一化下，$E_{219}$ 的固定横向一阶系数是非零代数数，因而在所有充分大的有限素位为单位；这没有把其局部惯性类型换成本题所需的原最高临界权，也没有给横向估价上界。

## 1. 原plus模符号空间的一维性

以下整格与实际3同源的约定与母题
[R1082-first-fixed-gaussian-weight](../../../rank2-sha-infinitely-many-p/results/R1082-the-first-fixed-gaussian-weight-from-four-actual-three-isogenies-and-tunnells-411-coefficient.md)
一致；这里把所用论证列全，特别固定plus号。

在任何分裂素数 $\ell\ne2,3$ 上，主高斯生成元的模3三次幂是 $\mathbb F_9$ 共轭，故
$a_\ell(F)\equiv a_\ell(f)\pmod3$；惰素的两迹均为零。记公共的去掉2、3后的剩余Hecke极大理想为 $\mathfrak m$。

$E_1[3]$ 的惯性字符为 $\omega_2,\omega_2^3$，均为阶8。可由实际3除多项式
$$3x^4-6x^2-1$$
直接核定：任一非零3挠点的 $v_3(x)=-1/4$、$v_3(y)=-3/8$，形式参数 $-x/y$ 的赋值为 $1/8$；故惰二次CM处的惯性含阶8元素。Frobenius交换两条CM线，给绝对不可约的剩余表示。因而Eisenstein边界在 $\mathfrak m$ 处消失。任何层整除96的权2、3-new特征因子在3有Steinberg的未歧一维商，剩余惯性有一个平凡特征，不能与上述阶8惯性同构。因此层96中所有 $\mathfrak m$ 特征因子都是 $f$ 的两个3-old退化像。

层32的权2尖点空间维数为1。取 $J=\operatorname{diag}(-1,1)$ 的plus部分，则层32、96的完整 $\mathfrak m$ 局部化相对模符号格秩分别为1、2：每个权2特征形式在每个号恰贡献一维。这里是整个完备Hecke代数的局部化，没有只挑一个普通因子。两个模曲线模去 $\{\pm1\}$ 后无椭圆稳定子；常系数紧支撑一阶整数上同调无3挠，二阶为无挠定向线。因此模3后的局部化plus维数仍为1、2。局部化及 $(1+J)/2$ 与约化交换。

对 $\mathbb F_3^2$ 的四条直线取代表
$$(1,0),(0,1),(1,1),(-1,1).$$
二次齐次多项式的求值把 $\operatorname{Sym}^2$ 单射到四维置换模，像恰为坐标和零的三维部分。逐一求值 $X^2,XY,Y^2$ 可见其坐标和为零；常数向量坐标和为 $4=1$，故置换模是常数模与该三维模的直和。该三维模自对偶。

覆盖 $Y_0(96)\to Y_0(32)$ 的Shapiro同构把上述置换模给出。分解与 $J$ 及去2、3的Hecke作用相容；用伴随矩阵约定求值时多出的行列式平方在 $\mathbb F_3^\times$ 上等于1。因此层32权4的 $\mathfrak m$ 局部化plus模符号空间维数恰为 $2-1=1$。

Eichler–Shimura给 $F$ 的有理plus特征线。该线与整个整数相对模符号格的交是饱和的，故原始生成元模3不为零。系数正合列给整数紧支撑 $H^1/3$ 到模3 $H^1$ 的单射，这一步不需要对权4的二阶上同调另作无挠假设。故任何非零模3plus符号均为此原始生成元的非零倍数。

## 2. 权2实际周期的3整性与四个3同源

定义
$$
\varphi^+\{\infty,x\}
=\frac{\operatorname{Re}\int_\infty^x2\pi i f(z)\,dz}{\beta}.
$$
$E_1$ 对 $dx/(2y)$ 的周期格为 $\beta\mathbb Z[i]$。以无穷尖点为原点的 $X_0(32)$ 模型为 $y^2=x^3+4x$，有有理2同源到 $E_1$。在好素数3处此同源为étale；标准 $q$ 微分首项为1，$q$ 是尖点处整余切参数，故该微分与Néron微分之比是3单位。闭路周期的实部除以 $\beta$ 因而是3整的。

尖点差由Manin–Drinfeld是挠点，且在 $\mathbb Q(i)$ 上有定义（层32的尖点圆分模数整除4）。这些挠点阶不含3：在 $I$ 上5的好约化中，$\#E_1(\mathbb F_5)=8$，prime-to-5挠点单射到约化。相对尖点周期只引入3单位分母。因此以上固定 $\beta$ 归一化的 $\varphi^+$ 是3整的。实Fourier系数使 $J$ 对积分作用为复共轭，所取确为plus号。

四个实际3同源由
$$
\delta_\infty=\begin{pmatrix}3&0\\0&1\end{pmatrix},
\qquad
\delta_b=\begin{pmatrix}1&b\\0&3\end{pmatrix}\quad(b=0,1,2)
$$
给出，核线分别为 $(1,0)$、$(-b,1)$。对相对除子 $D$ 和二次多项式 $P$，令
$$
\Psi^+(D,P)=\sum_{\mathcal L}P(\mathcal L)\,
\varphi^+(\delta_{\mathcal L}D)\pmod3.
$$
这是Shapiro同构与层96第二退化像的配对，保持plus号和所述Hecke系统。

取 $d=219$、
$$
D_a=\{\infty,a/d\},\qquad P_a=Y(dX-aY).
$$
$J$ 把该张量变为 $-D_{-a}\otimes P_{-a}$（若改变模d代表，同时平移尖点及变换多项式），而 $\chi$ 为奇字符。因此总扭曲循环属于plus部分。

无穷核线的求值为零；在另三线上的系数为 $-(a+bd)$，模3即 $-\chi_{-3}(a+bd)$，非单位时两边均为零。令 $n=a+bd$，则 $n$ 恰遍历模657全部剩余类，且 $\chi(n)=\chi(a)$。所以
$$
\sum_{a\bmod219}\chi(a)\Psi^+(D_a,P_a)
=-\sum_{\substack{n\bmod657\\(n,3)=1}}\chi_{73}(n)
\,\varphi^+\{\infty,n/657\}\pmod3.                 \tag{1}
$$
必须保留模9及单位限制，不能把右侧当成一个本原模219的Gauss和。

## 3. 模657的不本原Gauss因子

令 $\chi_0=\chi_{73}$。中国剩余定理及本原二次Gauss和给，对每个整数 $m$，
$$
\sum_{\substack{n\bmod9\cdot73\\(n,3)=1}}
\chi_0(n)e^{2\pi i mn/(9\cdot73)}
=\sqrt{73}\,\chi_0(m)c_9(m),                    \tag{2}
$$
其中
$$c_9(m)=9\,1_{9\mid m}-3\,1_{3\mid m}.$$
确切地说，模73的因子为 $\tau(\chi_0)\chi_0(m)\chi_0(9)$，
$\tau(\chi_0)=\sqrt{73}$、$\chi_0(9)=1$；模9的互逆单位不改变Ramanujan和。若73整除m，两边同为零。

写 $f=\sum a_mq^m$。$a_3=0$ 给
$$a_{3^{2r}}=(-3)^r,\qquad a_{3^{2r+1}}=0.$$
在绝对收敛区域，模9倍数的子级数等于
$-3^{1-2s}L(f\otimes\chi_0,s)$；模3恰一次的系数均为零。因为 $c_9=6$ 在9倍数上，得
$$
\sum_{m\ge1}a_m\chi_0(m)c_9(m)m^{-s}
=-6\,3^{1-2s}L(f\otimes\chi_0,s).               \tag{3}
$$
这里保留了整个3处Euler因子，而非只保留首项。

有限个尖点加性扭曲的Mellin积分在两端均有尖点指数衰减，故(2)、(3)从绝对收敛区域延拓到 $s=1$，可计算确切的相对积分。得到(1)右侧不含最前负号时的实周期和为
$$-2\sqrt{73}\,L(E_{73},1)/\beta.$$
因此(1)的测试值为
$$2\sqrt{73}\,L(E_{73},1)/\beta\pmod3.          \tag{4}$$

## 4. Tunnell的73系数与原始模符号非零

Tunnell, *A classical Diophantine problem and modular forms of weight 3/2*, Invent. Math.72 (1983),323–334，Theorem2（p.327）及中央值公式（p.329），给奇平方自由n：
$$
\frac{\sqrt n\,L(E_n,1)}{\beta}
=\frac14\left(r_{32}(n)-\frac12r_8(n)\right)^2,
\quad
r_j(n)=\#\{(x,y,z)\in\mathbb Z^3:x^2+2y^2+jz^2=n\}. \tag{5}
$$
该L值公式无须假定BSD。原文：[扫描](https://sites.math.rutgers.edu/~zeilberg/EM22/JT1983.pdf)，[DOI](https://doi.org/10.1007/BF01389327)。

n=73时，$|z|=0,1,2,3$ 所需的二元余数为73、65、41、1。$x^2+2y^2$ 的相应有序带符号表示数为4、0、4、2：绝对坐标分别为 $(1,6)$、无、$(3,4)$、$(1,0)$，平方界直接排除其他解。因此
$$r_8(73)=4+2\cdot0+2\cdot4+2\cdot2=16,$$
$$r_{32}(73)=4+2\cdot4=12.$$
代入(5)得 $\sqrt{73}L(E_{73},1)/\beta=4$。故(4)等于
$$8\pmod3,$$
非零。$\Psi^+$ 遂为第一节一维空间的生成元；$F$ 的原始整数plus特征模符号在同一循环上的值也是3单位。

在复数域 $P_a(z,1)=219(z-a/219)$。中央Mellin公式把该扭曲模符号配对写成 $L(F\otimes\chi,2)$ 乘以非零常数（含本原 $\tau(\chi)$ 和明确的219幂、$2\pi i$幂）。既然配对非零，所求中央L值非零。理想共轭以及 $\chi^3=\chi$ 给
$$L(F\otimes\chi,2)=L(\overline\psi_{219}^{\,3},2).$$

## 5. 原完整横向导数与结论边界

母题
[R1082-fixed-transverse-derivative](../../../rank2-sha-infinitely-many-p/results/R1082-a-fixed-transverse-derivative-makes-the-original-supersingular-critical-value-of-weight-two-p-minus-one-a-unit.md)
的(1)–(5)是完整射线求和的解析恒等式。其推导只用原完整有限特征、平滑及 $L(E,1)=0$，逐项适用于本曲线。E219的已证有理秩2排除了非零 $L(E_{219},1)$：模椭圆曲线解析秩零定理的逆否命题即可，不假设BSD。

沿用该来源的原平滑整数 $n_0$、导子 $f_{219}$、原CM周期 $\Omega_{219}$ 与横向坐标，有
$$
[z]K_{219}
=-24(n_0^2-n_0)\frac{f_{219}^2}{\overline f_{219}}\,
 \pi\Omega_{219}^{-3}L(\overline\psi_{219}^{\,3},2)\ne0. \tag{6}
$$
代数性由原除法函数在代数挠点及代数微分标架上的导数恒等式给出。因此(6)是一个固定非零代数数，只有有限多个非单位素位。

**这里不把(6)称为3单位。** 原完全平滑要求 $n_0\equiv1\bmod3$，所以 $3\mid n_0^2-n_0$；第四节的3单位只属于原始模符号读数。也不能把相邻权的单位移给原最高临界权：惰 $p\ge7$ 的惯性类型
$\{\omega^{2p-1},\omega^{2-p}\}$ 与原
$\{\omega,\omega^p\}$ 不同；固定未歧扭曲不能改变这个事实。本题需要的无限p严格估价上界仍未证明。
