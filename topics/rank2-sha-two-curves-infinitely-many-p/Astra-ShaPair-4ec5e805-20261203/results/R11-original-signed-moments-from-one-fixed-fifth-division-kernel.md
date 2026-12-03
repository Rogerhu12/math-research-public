# R11. 原 signed syntomic 值的固定五除法核与精确积分斜率

**已证明。** 本文把 [R10](R10-original-signed-syntomic-coordinates-without-periods.md) 的同一个原带符号坐标，写成固定有理函数 $g=1/\psi _5$ 所确定的 Coleman 积分。固定的是曲线、有理函数及端点除子；Frobenius 修正仍依赖研究素数。全部 Euler 因子、阶乘与 $p$ 幂均保留。结论未证明无穷多个素数的非消失或上估值。

## 1. 原对象与结论

在 $E_1:y^2=x^3-x$ 上取
$$
 \omega=dx/(2y),\qquad \partial=d/\omega,\qquad B=(0,0).
$$
令 $R_*$ 和 $D=\sum_Pm_P[P]=\operatorname{div}R_*$ 为 [R6](R6-one-fixed-rational-coleman-unit-and-minimum-mellin-order.md) 的原有理单位及完整除子。特别地，$\sum m_P=0$，原标记、重数及两个非平凡二次特征一概保留。定义
$$
 T_D(h)=\sum_Pm_Ph(-P),\qquad
 L_D(\alpha)=\sum_Pm_P\int_B^{-P}\alpha .
 \tag{1}
$$
这里及下文的积分均为 Coleman 积分。因除子次数零，(1) 不依赖共同基点；对在端点有定义的 Coleman 函数 $h$，有 $L_D(dh)=T_D(h)$。

固定足够大的好惰素数 $p\ge7$，令
$$
 \pi=-p,\quad F=[\pi],\quad q=p^2,\quad N=q-1.
$$
端点在某有限未分歧扩张 $K/\mathbf Q_{p^2}$ 中；该扩张可随 $p$ 选取，不把其系数改成平凡特征。记 $\ell=\log_{E_1}$，归一化为 $d\ell=\omega$。全部挠点处 $\ell=0$。

取通常的五除法多项式 $\psi _5$，即
$$
 \operatorname{div}\psi _5=\sum_{0\ne T\in E_1[5]}[T]-24[O],
 \qquad g=\psi _5^{-1},\qquad b=\partial\log g.
$$
在 $Y=E_1\setminus E_1[5]$ 的良好整模型上定义
$$
 H_p=\frac1p\log\frac{g\circ F}{g^q},\qquad
 W_j=L_D(\ell^{\,j-2}H_p\omega)\quad(j\ge2).
 \tag{2}
$$
所有原端点与 $B$ 均不在 $E_1[5]$。式 (2) 的对数在 §4 按 $1+p\mathcal O$ 的支定义，不留下任意加性常数。

令 $\mathcal E_j$ 为 R10 式 (2) 的原 BKT syntomic 坐标。对每个正偶数 $j\ge2$，有精确恒等式
$$
 \boxed{\quad
 \mathcal E_j=
 \frac{W_j}{25p(1-5^{-j-1})(j-2)!}.
 \quad} \tag{3}
$$
尤其 $j=Np^a$ 时，$1-5^{-j-1}\equiv4/5\pmod p$ 为单位。

记
$$
 e=\operatorname{ord}_0 M_{J,p},\qquad C_e=p[U^e]M_{J,p},
 \qquad m=p^a.
$$
R6 给 $2\le e<\infty$。式 (3) 与 R10 给出，所有充分大的 $a$ 上
$$
 \boxed{\quad
 v_p\!\left(p^{-p^a}W_{Np^a}\right)
       =(e-1)a+v_p(C_e)-2 .
 \quad} \tag{4}
$$
因此，对无穷多个惰素数，若能在任意大的 $a$ 上证明左侧不超过 $2a+O_p(1)$，则至少一条原曲线的通常 $\Sha[p^\infty]$ 有限。本文没有证明这项上界。

## 2. 原端点的分布恒等式

R6 的完整范数关系给
$$
 [\pi]_*D=D,\qquad [5]_*D=D. \tag{5}
$$
第二式不是另选除子：$5\equiv1\pmod{(1+i)^3}$，其范数 $25$ 在两个原 Jacobi 特征下均为平方，故 R6 式 (7) 的 Galois 作用为恒等。两映射也固定二阶点 $B$。Coleman 积分的函子性与 (5) 因而给
$$
 L_D(F^*\alpha)=L_D(\alpha),\qquad
 L_D([5]^*\alpha)=L_D(\alpha). \tag{6}
$$
若拉回增加了极点，就在除掉这些极点的共同开集上应用函子性；原端点不受影响。以下每次使用 (6) 都保留整个 signed 除子，没有换成绝对值或无权迹。

令 $A=F_1^{\mathrm{col}}$ 为 Bannai–Furusho–Kobayashi 发表版 Lemma 4.4、Proposition 4.6 中的 Coleman 函数。我们把其 Weierstrass 坐标写成 $y_{\rm BFK}=2y$，故其不变微分正是 $\omega$。方格格子的 $e_2^*$ 为零，因而
$$
 dA=-x\omega,\qquad
 A-\pi^{-1}A\circ F=F_1^{(p)}.
 \tag{7}
$$
第二式是该文式 (12)；第一式也由其 Lemma 4.4 的微分公式直接得出。

还需要与固定有理函数的**准确**比较：
$$
 b=25A-5A\circ[5]. \tag{8}
$$
证明如下。在复变量中，$F_1(z)$ 的加性拟周期在此组合中抵消，右侧成为椭圆函数。它乘 $dz$ 在 $O$ 的留数为 $25-1=24$，在每个非零五挠点的留数为 $-1$，无其他极点；这些与 $d\log g$ 相同。二者差为常数，而两边皆为奇函数，故该常数为零。该 Laurent 恒等式在 $O$ 具有代数系数；BFK 的 residue-disk 定义及 Coleman 唯一性原则将它传到 (8)。此证明固定了常数，没有使用未知 theta 单位。

## 3. BKT 递推与第一次积分

采用 BKT 发表版 §3 的
$$
 D_j=D_{j,1}^{(p)},\qquad D_0=F_1^{(p)}.
$$
这里的初值需要区分未耗尽连接函数。Definition 3.1 的两个 $w^{-1}$ 项在 Frobenius 耗尽中相消，留下
$L_0^{(p)}=0$ 和 $L_1^{(p)}=F_1^{(p)}$；不是未耗尽版本的 $L_1=0$。
Theorem 3.6 及式 (3.7) 因 $D_{j,0}^{(p)}=0$ 给
$$
 dD_j=-D_{j-1}\omega .
$$
Proposition 3.17 的式 (3.18)、式 (3.16) 及 Theorem 5.7，在正偶数 $j$ 上给
$$
 \mathcal E_j=-T_D(D_j). \tag{9}
$$

逐项微分有限和，得到
$$
 d\left(\sum_{k=0}^{j-1}\frac{\ell^kD_{j-k}}{k!}\right)
       =-\frac{\ell^{j-1}F_1^{(p)}}{(j-1)!}\,\omega .
$$
端点的 $\ell$ 全为零，代入 (1)、(9)，便有
$$
 \mathcal E_j
       =\frac{L_D(\ell^{j-1}F_1^{(p)}\omega)}{(j-1)!}.
 \tag{10}
$$

置
$$
 V_j=L_D(\ell^j x\omega),\qquad
 I_j=L_D(\ell^{j-1}d\log g).
$$
由 $d(\ell^j A)=j\ell^{j-1}A\omega-\ell^j x\omega$ 及端点取值零，
$$
 L_D(\ell^{j-1}A\omega)=V_j/j.
$$
另一方面，$F^*\ell=\pi\ell$、$[5]^*\ell=5\ell$，因此 (6) 分别给
$$
 L_D(\ell^{j-1}(A\circ F)\omega)=\pi^{-j}V_j/j,\qquad
 L_D(\ell^{j-1}(A\circ[5])\omega)=5^{-j}V_j/j.
$$
代入 (7)、(8)、(10)，完整得到
$$
 \mathcal E_j=(1-\pi^{-j-1})\frac{V_j}{j!},\qquad
 I_j=25(1-5^{-j-1})\frac{V_j}{j}. \tag{11}
$$
由于 $j$ 为偶数，第一式的因子是 $1+p^{-j-1}$，其符号不能改成负号。

## 4. Frobenius 对数的整性与第二次积分

$g$ 是 $Y$ 上的整单位，且定义在 $\mathbf Z_p$ 上。惰素数处 $F=[-p]$ 约化为 $q$-Frobenius，所以
$$
 \frac{g\circ F}{g^q}\equiv1\pmod p.
$$
于是 (2) 的对数除以 $p$ 是整函数。它也是过收敛函数：先在 $Y$ 的弱完备环中写此比值为 $1+pa$，再取足够小的严格邻域使 $\lVert pa\rVert<1$，对数级数即在那里一致收敛。这里不要求一个对所有 $p$ 相同的严格邻域。

直接求微分给
$$
 p\,dH_p=F^*d\log g-q\,d\log g,\qquad
 dH_p=-(b\circ F+pb)\omega . \tag{12}
$$
从第一式出发，用 (6) 与分部积分，
$$
 \begin{aligned}
 (1-q\pi^{j-1})I_j
 &=p\pi^{j-1}L_D(\ell^{j-1}dH_p)\\
 &=-p(j-1)\pi^{j-1}W_j.
 \end{aligned}
$$
没有边界项，因为 $\ell(B)=\ell(-P)=0$ 且 $j-1>0$。代入 $\pi=-p$、偶数 $j$，得到
$$
 (1+p^{j+1})I_j=p^j(j-1)W_j. \tag{13}
$$
式 (11) 和 (13) 中的
$(1+p^{-j-1})p^j/(1+p^{j+1})=p^{-1}$
**完全相消**，于是得到 (3)。

这给出的 $H_p$ 本身确有非零约化。由 (12)，
$$
 d\bar H_p=-\bar b^{\,q}\bar\omega\ne0. \tag{14}
$$
最后的不等式是因为 $d\log g$ 在非零五挠点的留数为 $-1$，故 $\bar b\ne0$。因此 $H_p$ 的整模型 Gauss 赋值恰为零。这个事实只涉及积分核，不能将其直接推给 (1) 的 signed 积分。

## 5. 阶乘归一化与真实斜率

取 $j=Nm$、$m=p^a$，写
$$
 F_a=\frac{j!}{p^{(p+1)m-2}}\in\mathbf Z_p^\times,\qquad
 K_j=1-5^{-j-1}\in\mathbf Z_p^\times .
$$
Legendre 公式给 $v_p(j!)=(p+1)m-2$，且 $v_p(j)=a$、$v_p(j-1)=0$。故 (3) 也可写为
$$
 p^{pm}\mathcal E_j
 =\frac{p\,j(j-1)}{25F_aK_j}\,p^{-m}W_j. \tag{15}
$$
R10 的准确斜率
$$
 v_p(\mathcal E_{Np^a})=-p^{a+1}+ae+v_p(C_e)-1
$$
代入 (15) 即得 (4)。这一步没有借用普通主部的局部条件，也没有改动 Mellin 源。

特别地，原 $W_{Np^a}$ 在 $a$ 充分大时都不为零，但这仍容许 (4) 的任意有限首阶 $e$。完成标准要用的是无穷多个 $p$ 上的斜率上界，不能以每个积分最终非零代替。

## 6. 一个准确但属于不同权的端点检查

为明确区分固定几何读数与原 Mellin jet，令
$$
 f=\partial\log R_*.
$$
R10 的极点比较在求两次导数后给
$$
 T_D(A'')=f''(O).
$$
由 (8) 与 $[5]_*D=D$，
$$
 T_D(b'')=(25-125)f''(O)=-100f''(O).
$$
对 (12) 再求两次不变导数，并用 $F_*D=D$，得到精确公式
$$
 \boxed{\quad T_D(\partial^3H_p)=100p(p+1)f''(O).\quad} \tag{16}
$$
$f''(O)$ 是固定的非零代数数。确实，R6 式 (8)–(9) 在 $n=3$ 给两个不同二次特征下的分量，比例分别为
$137^{3/2}c_3(137)$ 与 $(1-i)219^{3/2}c_3(219)$；
两个 $c_3(d)$ 都是非零的最高临界值，位于绝对 Euler 乘积收敛范围。两个非零分量在
$\mathbf Q(i,\sqrt{137},\sqrt{219})$ 的不同字符中，不能相消。因此 (16) 在除掉有限素数后赋值恰为一。

式 (16) 的三阶是几何方向 $\partial$ 的三阶，不是原 Mellin 参数 $U$ 的三阶；其 tame 权也不同。它既没有证明 $C_2\ne0$，也没有证明 $C_3\ne0$。后续如要利用它，必须建立同一原 signed 泛函的额外互反关系。

## 来源和剩余缺口

- 本会话 R6，提交 119d0638ea05bfd790c5c394cc003e88db9a684e：原函数、完整除子及所有 Gaussian primary 范数关系。
- 本会话 R10，提交 bc323c5548b98e38ef65ee446fea126083879ef7：原 syntomic 坐标、全部周期消去及准确赋值。
- K. Bannai, S. Kobayashi, T. Tsuji, *On the de Rham and p-adic realizations of the Elliptic Polylogarithm for CM elliptic curves*, Ann. Sci. ENS 43 (2010), 185–234，[发表版](https://smf.emath.fr/system/files/2017-08/ens_ann-sc_43_185-234.pdf)，Definition 3.1、式 (3.2)、Theorem 3.6、式 (3.7)、Proposition 3.17、Theorem 5.7。
- K. Bannai, H. Furusho, S. Kobayashi, *p-adic Eisenstein–Kronecker series for CM elliptic curves and the Kronecker limit formulas*, Nagoya Math. J. 219 (2015), 269–302，[发表版](https://www.math.nagoya-u.ac.jp/~furusho/paper/BFK.pdf)，§4.1 的积分函子性、Lemma 4.4、式 (12)、Propositions 4.6–4.7。

尚缺无穷 $p$ 上对实际 $p^{-p^a}W_{Np^a}$ 的 $2a+O_p(1)$ 上界，或另一条直接完成原通常群目标的论证。新表达不改变该缺口的逻辑强度。
