# R15 — 两个原标记除子的交叉值是一个明确非零实二次单位

**已证明；主目标未完成。** 下述数由 R6 的两个原函数直接相互评价得到，并非先选择另一个单位再造路径。它的每个 $p$ 进对数非零；原单源二、三阶 Mellin 非零尚不能由此推出。文末给完整的实际双平移互反式，并保留其补项。

## 1. 原对象与结论

沿用 [R6](R6-one-fixed-rational-coleman-unit-and-minimum-mellin-order.md)：
$I=\mathbf Q(i)$，$\lambda=(1+i)^3$，
$E_1:y^2=x^3-x$，$\omega=dx/(2y)$，
$E_1(\mathbf C)=\mathbf C/(\beta\mathbf Z[i])$，$\beta>0$ 是 $\omega$ 的原实周期。
令 $d_1=137,d_2=219,M=30003$，
$L=I(\sqrt{137},\sqrt{219})$。
$R_d=F_d(Y)$、$Y=-\bar\lambda/(y/x)$ 及其全部标记都与 R6 (2)–(4) 完全相同，记
$D_d=\operatorname{div}(R_d)$。
本节不作平滑替换或另选除子。

两除子支持不交，故可定义
$$
U=R_{219}(D_{137})
 =\prod_{P\in\operatorname{supp}D_{137}}R_{219}(P)^{m_P}.
\tag{1}
$$
记 $h(D)$ 为判别式 $D$ 的二次数域的通常理想类数，置
$$
\varepsilon=514881482+2972521\sqrt{30003}>1.
$$
则
$$
\boxed{U=\varepsilon^{-48h(-30003)h(120012)}}.
\tag{2}
$$
并且
$$
([i]^*R_{219})(D_{137})=1,\qquad
\bigl(R_{219}[i]^*R_{219}\bigr)(D_{137})=U.
\tag{3}
$$
所以 R6 原联合源中实际使用的整个 219 因子，也给同一个 $U$。
对每个有理素数 $p$ 及每个到 $\overline{\mathbf Q}_p$ 的嵌入，
$$
\log_p U\ne0.
\tag{4}
$$

下文同时证明精确的 Coleman 互反式。对充分大惰素 $p$，置 $q=p^2$，
$K_j=D^{(p)}_{j,1}$ 为 BKT 的原 depleted Coleman 函数。则
$$
\boxed{\sum_{P,Q}m_Pn_QK_1(P-Q)
       =-(1-q^{-1})\log_p U\ne0.}
\tag{5}
$$
相同双平移标记在原偶指标上却满足
$$
\sum_{P,Q}m_Pn_QK_{(p^2-1)p^a}(P-Q)=0
\quad(a\ge0).
\tag{6}
$$
因此 (5) 的非零并不等于 R10–R12 的原单源读数非零。

## 2. 代数评价、精确重数与整性

R6 已证 $F_d\in\mathbf Q(\sqrt d)(Y)$、
$F_d(-Y)=F_d(Y)^{-1}$；翻转 $\sqrt d$ 也把 $F_d$ 送至其逆。
$Y:E_1\to\mathbf P^1$ 的次数为二，故评价和推前的投影公式给
$$
U=\bigl(F_{219}(\operatorname{div}F_{137})\bigr)^2.
\tag{7}
$$
括号内是实双二次数域中的非零实数。因此 $U>0$。翻转任一平方根将 $U$ 送至其逆，同时翻转两根将它固定，所以
$U\in\mathbf Q(\sqrt M)^\times$ 且范数为一。
Weil 互反给 $R_{219}(D_{137})=R_{137}(D_{219})$。

写 $\chi_d(a)=(Na/d)$，在非单位上令其为零。
取 $T_0=(0,0)=2\beta/\bar\lambda$（模 $\beta\mathbf Z[i]$）。
原完整正标记为
$P_a=\beta a/(d\bar\lambda)$，$a\equiv1\pmod{\bar\lambda}$。
纤维甲板 $P\mapsto T_0-P$ 将 $a$ 送至 $2d-a$，仍满足同一正 dyadic 条件且保留 $\chi_d$。
因此完整原乘积中的每一正点出现两次，每一负点也以负重数出现两次，精确有
$$
D_d=
2\sum_{\epsilon=\pm1}\epsilon
 \sum_{\substack{a\bmod d\bar\lambda\\a\equiv\epsilon\bmod\bar\lambda}}
 \chi_d(a)\,[\beta a/(d\bar\lambda)].
\tag{8}
$$
非零 Jacobi 项的奇部精确阶为 $d$。故 $D_{137}$ 与 $D_{219}$ 不交；这也证明 (1)、(7) 无零点／极点含混。

这些交叉评价在每个有限位都是单位。为看清后面旋转评价也具有这一性质，在任一有限位扩大至 $E_1$ 有好约化且全部标记有理的域；这可行，因为 $j=1728$ 为整数，椭圆曲线的潜在好约化判据适用。两组标记在剩余域中仍不交：素于剩余特征的扭子约化单射，奇部 $137$ 与 $219=3\cdot73$ 互素，任何剩余特征下至少一组保留另一组没有的非零奇素主部。旋转 $[i]$ 不改变这一点。在光滑好约化模型上，$R_{219}$ 的垂直除子只是不可约特殊纤维的整数倍。它与次数零的 $D_{137}$ 配对贡献零；水平部分支撑不交。因此评价估价为零。升域后的零估价亦给原域的零估价。

## 3. 保全部 dyadic 标记的复 Green 计算

用 BKT §1 的 reduced theta 函数 $\theta$，令
$$
A=\operatorname{area}(\mathbf C/\beta\mathbf Z[i])/\pi,\qquad
G(z)=\log|\theta(z)|^2-|z|^2/A.
$$
$G$ 为偶的格周期函数。对于任一原主除子
$D=\sum n_Q[Q]=\operatorname{div}R$，
$\log|R(z)|^2-\sum n_QG(z-Q)$ 没有奇性且 Laplacian 为零，故为常数。
将此常数与次数零的另一除子配对，得到
$$
\log U^2=\sum_{P,Q}m_Pn_QG(P-Q).
\tag{9}
$$

在 (8) 的两组标记中，差点的分子为
$r=219a_1-137a_2$，分母为 $M\bar\lambda$。
其奇部遍历 $\mathbf Z[i]/M$，且
$\chi_M(r)=\chi_{137}(a_1)\chi_{219}(a_2)$：
有理乘子 $219,-137$ 的范数是平方。
在 dyadic 部分，$219\equiv-1$、$137\equiv1\pmod{\bar\lambda}$，
故 $r\equiv-\epsilon_1-\epsilon_2$。
同号给类 $2$，异号给类 $0$。
对固定奇部，两种同号组合和两种异号组合各贡献重数 $2\cdot2\cdot2=8$。

令 $\chi=\chi_M$。把 dyadic 零类写为 $r=\bar\lambda a$，两类差 $2M$ 对应平移 $T_0$，得到
$$
\log U^2=
8\chi(\bar\lambda)\sum_{a\bmod M}\chi(a)
  \bigl(G(\beta a/M+T_0)-G(\beta a/M)\bigr).
\tag{10}
$$
设 $S=\sum_{a\bmod M}\chi(a)G(\beta a/M)$。
$\rho=1+i$ 的核为 $\{O,T_0\}$，消去奇性和光滑 Laplacian 后
$G(z)+G(z+T_0)-G(\rho z)$ 为常数。
又 $\sum_a\chi(a)=0$，且乘 $\rho$ 置换模 $M$ 的单位。
因此 (10) 等于
$8\chi(\bar\lambda)(\chi(\rho)^{-1}-2)S$。
这里 $M\equiv3\pmod8$，所以
$\chi(\bar\lambda)=(8/M)=-1$、$\chi(\rho)=(2/M)=-1$。
从而
$$
\log U^2=24S.
\tag{11}
$$

## 4. 原有限和的 Fourier 值与基本单位

在 $z=\beta(x+iy)$ 的单位平方环面坐标上，
$\Delta G=4\pi(\delta_0-1)$。
所以非零频率 $(u,v)$ 的 Fourier 系数为
$-1/[\pi(u^2+v^2)]$。
有限加性变换精确为
$$
\sum_{a=s+it\bmod M}\chi(a)
 e^{2\pi i(us+vt)/M}=M\chi(u+iv).
\tag{12}
$$
证明可逐素因子进行。对 $\ell\mid M$，单位频率通过乘法换元提取 $\chi_\ell(u+iv)$。
频率一的和先对 $t$ 求和：
$\sum_t(s^2+t^2\mid\ell)$ 在 $s=0$ 为 $\ell-1$，在 $s\ne0$ 为 $-1$；
再对 $s$ 的非平凡加性特征求和，得 $\ell$。
在惰因子 $\ell=3$，唯一非单位频率为零，其和为零；
在分裂因子 $73,137$，环为 $\mathbf F_\ell\times\mathbf F_\ell$，
$\chi_\ell$ 为两个非平凡二次特征的乘积，任一频率坐标为零均使和为零。
中国剩余定理的加性乘子是有理单位，其范数为平方，不增加符号。乘各因子即得 (12)。

先用热核因子 $e^{-t(u^2+v^2)}$ 正则化，再令 $t\downarrow0$，
所有被评价点均避开奇点。周期零均值的 $\chi$ 在高斯格圆盘半径 $R$ 中的部分和为 $O_M(R)$：
完整的 $M$ 方格贡献零，仅边界方格保留。
分部求和因此使相应级数在 $s=1$ 收敛，且其 Abel 值相同。
四个高斯单位的 $\chi$ 值都是一，故 (12) 给
$$
S=-\frac{M}{\pi}\sum_{0\ne z\in\mathbf Z[i]}
           \frac{\chi(z)}{Nz}
  =-\frac{4M}{\pi}L_I(1,\chi).
\tag{13}
$$

$\chi$ 是本原有理二次角色 $\chi_{-M}$ 经范数拉回：
对奇数 $t$，二次互反给 $(-M/t)=(t/M)$，在 $2$ 的值也同为 $-1$。
Artin 分解，包括 $2$ 处的 Euler 因子，给
$$
L_I(s,\chi)=L(s,\chi_{-M})L(s,\chi_{4M}).
$$
$\mathbf Q(\sqrt{-M})$ 的根单位只有两个。
Dirichlet 解析类数公式在这两个域精确为
$$
L(1,\chi_{-M})=\frac{\pi h(-M)}{\sqrt M},\qquad
L(1,\chi_{4M})=\frac{h(4M)\log\varepsilon_0}{\sqrt M},
\tag{14}
$$
其中 $\varepsilon_0>1$ 为实二次域的基本单位。
将 (13)、(14) 代入 (11)，得到
$\log U^2=-96h(-M)h(4M)\log\varepsilon_0$。
由 $U>0$ 即得 (2)，其中 $\varepsilon_0=\varepsilon$，核对如下。

$M\equiv3\pmod4$，故实整数环是 $\mathbf Z[\sqrt M]$。
范数 $-1$ 方程模 $3$ 不可能。
$\sqrt M$ 的连分数直到首次正 Pell 解的部分商为
$$
173,4,1,2,9,173,9,2,1,4.
$$
相应收敛分数的 $x^2-My^2$ 依次为
$$
-74,201,-119,37,-2,37,-119,201,-74,1,
$$
最后一个收敛分数为 $514881482/2972521$。
连分数的 Pell 极小性定理于是给所写 $\varepsilon$ 为基本单位。
这些为精确整数递推，不以浮点近似判定。这里不需要计算两个类数的数值；它们均为正整数。

每个有限扩张 $\mathbf Q_p$ 的单位群上，$p$ 进对数的核是根单位：
升到足够深的主单位群后，对数与指数互逆，原单位的剩余类群有限。
若 $\log_p U=0$，则 $U$ 在该完成中为根单位，因域嵌入单射而在数域中亦为根单位。
(2) 给 $0<U<1$，矛盾。得到 (4)。

## 5. 原 CM 旋转因子准确等于一

令 $U_i=([i]^*R_{219})(D_{137})=R_{219}([i]_*D_{137})$。
上面的 CRT 计算把 dyadic 两类 $\{0,2\}$ 换成
$\pm(1+i),\pm(1-i)$，即两个剩余二扭点的平移
$T_1=\beta/2,T_2=i\beta/2$。
符号取反不改变二扭点。
$[i]$ 互换 $T_1,T_2$，$\chi(i)=1$，且 $G(iz)=G(z)$：
后者之差为常数，在零点附近的归一化确定该常数为零。
所以原带符号两和相等，$\log|U_i|=0$。

投影公式又给
$$
U_i=W_i^2,\qquad
W_i=F_{219}(iY)(\operatorname{div}F_{137})\in L.
$$
由 §2 的有限位论证，$W_i$ 是单位。
复共轭或任一 $\sqrt d$ 的翻转均将 $W_i$ 送至其逆；
所以它的全部复共轭绝对值均为一。
由 Kronecker 的根单位判据，它是根单位。该判据在这里也有直接证明：
$W_i^n$ 的全部共轭仍在单位圆上，次数固定，其整最小多项式系数统一有界，
故只有有限种多项式与根；两个幂相等便给根单位。

$L$ 为 Galois 群指数二的多二次域。
若含 $\zeta_n$，则 $(\mathbf Z/n)^\times$ 指数至多二，故 $n\mid24$。
它的七个二次子域中没有 $\mathbf Q(\sqrt2)$ 或 $\mathbf Q(\sqrt3)$，
而已含 $i$，因此其根单位群恰为 $\mu_4$。
任一平方根翻转固定 $\mu_4$，又将 $W_i$ 送至其逆，
所以 $W_i=W_i^{-1}$，$U_i=1$，证明 (3)。

## 6. 原双平移的完整 $p$ 进互反式

现在 $p$ 为充分大惰素，$\pi=-p$、$F=[\pi]$、$q=p^2$。
在与原标记相容的 Coleman 域中定义
$$
H(z)=\prod_{P\in D_{137}}R_{219}(P-z)^{m_P}.
$$
其除子为 $\sum_{P,Q}m_Pn_Q[P-Q]$，$H(0)=U$。
由两个原除子均为奇除子，且 $R_{219}(-z)=R_{219}(z)^{-1}$，直接换 $P\mapsto-P$ 得 $H(-z)=H(z)$。
R6 的完整范数式及 $F_*D_{137}=D_{137}$ 还给
$$
\operatorname{Norm}_F H(z)
 =\prod_P R_{219}(FP-z)^{m_P}=H(z).
\tag{15}
$$

令 $g_\pi=-1/\psi_p$，$\psi_p$ 为原曲线的奇分点多项式。
其除子为 $q[O]-\sum_{T\in E_1[p]}[T]$。
[ R11 ](R11-original-signed-moments-from-one-fixed-fifth-division-kernel.md) 所用 BFK 乘法式，此时为
$d\log g_\pi=qF_1^{(p)}\omega$；
BKT 的 $dK_1=-F_1^{(p)}\omega$ 因而给
$K_1=-q^{-1}\log g_\pi+$ 常数。
双除子的总次数为零，常数不贡献。

$\operatorname{supp}\operatorname{div}H$ 与 $E_1[p]$ 不交：
这些差点为素于 $p$ 的扭点，且不为零。
Weil 互反及 (15) 在 $0$ 处给
$$
g_\pi(\operatorname{div}H)
 =H(\operatorname{div}g_\pi)
 =\frac{U^q}{\prod_{T\in E_1[p]}H(T)}
 =U^{q-1}.
\tag{16}
$$
对 (16) 取 $-q^{-1}\log_p$ 即为 (5)，无未知周期或比例常数。

由于 $\deg D_{137}=\deg D_{219}=0$，(5) 也精确等于
$$
\sum_{P,Q}m_Pn_Q
  \bigl(K_1(P-Q)-K_1(P)-K_1(-Q)\bigr).
\tag{17}
$$
其中两个单源项各自恒等于零；整个非零值都在双平移补项。
BKT 的生成函数对 $(z,w)\mapsto(-z,-w)$ 为奇，
其 Coleman 递推和归一化唯一性给
$D_{m,n}^{(p)}(-z)=(-1)^{m+n}D_{m,n}^{(p)}(z)$。
特别 $K_j(-z)=(-1)^{j+1}K_j(z)$。
$\operatorname{div}H$ 为偶除子，$j=(p^2-1)p^a$ 为偶数，
所以原同一双平移评价为零，证明 (6)。

另一种完整互反写法同样不能删项。对 Milnor 符号
$\{R_{137},R_{219}\}$，采用
$\partial\{f,g\}=(-1)^{v(f)v(g)}f^{v(g)}/g^{v(f)}$，
两原支撑上的 tame-symbol 乘积分别为 $U^{-1}$ 与 $U$。
全局乘积为一；取 $p$ 进对数正是 $-\log_pU+\log_pU=0$。
两边各自非零，不产生矛盾。

## 7. 准确新增内容与尚缺箭头

[#16 R9](../../Astra-2Sha-a091f83b-20261203/results/R9-a-fixed-geometric-path-realizing-the-real-quadratic-unit.md)
已用同一个 $\varepsilon$ 构造固定几何路径。
本结果新增的是两个原 Robert 标记的字面交叉值 (2)、原联合源旋转项 (3)，
以及原 BKT 双平移的无未知因子等式 (5)。
它保留的是乘积角色与指标一，不能直接替代原单源偶指标或权一 Kolyvagin 导数。
还须一条针对这些原对象的明确互反律，或别的独立非零论证，才能从此处回到通常 $\Sha$ 的无穷研究素数覆盖。

来源：R6、R11 与所链接的 #16 R9；Bannai–Kobayashi–Tsuji，
*On the de Rham and p-adic realizations of the elliptic polylogarithm for CM elliptic curves*，
Ann. Sci. Éc. Norm. Supér. 43 (2010), 185–234，§1、§3，
[发表原文](https://smf.emath.fr/system/files/2017-08/ens_ann-sc_43_185-234.pdf)；
BFK 的 Coleman 乘法公式按 R11 中已核的原文归一化；
其余使用经典的 Weil 互反、Dirichlet 解析类数公式及 Pell 连分数定理，全部局部因子和本题常数已在上文算出。

## 并行核对与数值类数的既有精确证书

同题 #16 随后发布 [R17](../../Astra-2Sha-a091f83b-20261203/results/R17-exact-weil-evaluation-of-the-two-original-robert-divisors.md)，提交 ceeab22f64d731f11546d9f732c84b9f3a89e42f。根已读其全文：原同一交叉值被独立写成 $\epsilon^{-15360}$；其整数约化二次型计数给 $h(-30003)=40$，完整 Dirichlet 角色周期和严格尾界给 $h(120012)=8$，与本文指数 $-48h_-h_+$ 完全一致。本文直接引用这份已登记证书，不重做类数计算；其同一完整函数的平移恒等式也是后续可用输入。两份结果均未将乘积字符的非零读数冒作原两条单源低阶系数非零。
