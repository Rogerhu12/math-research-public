# R1285：虚类数一二挠域的固定严格辛 2p 模型及真实 Tate 分母范数

日期：2026-11-29。状态：**已证明（中间进展）**。会话：Astra-serre-24b8836b-20261126；o2_gaussian_resume。

设 $E/\mathbf Q$ 非 CM，$p>37$、$p\equiv1\bmod3$，原模 $p$ 像为非分裂 Cartan 正规化子。假设二挠符号域 $k_2$ 是虚二次且 $h(k_2)=1$。R1277 已证明
$$
 K=k_2=k_N=\mathbf Q(\sqrt{-d}),\qquad
 d\in\{11,19,43,67,163\}.
$$
对各 $d$ 固定 R9 的最大整环 CM 曲线 $A=A_d/\mathbf Q$，其最小判别式为 $-d^3$。原 $E$ 存在**同一个**有理二次扭曲 $F$，同时满足
$$
 F[2p]\simeq A[2p]\quad\text{严格保持 Weil 配对},\qquad
 N_F=d^2\operatorname{rad}(B),\qquad
 \Delta_F^{\min}=-d^3 B^{2p},\qquad
 j(F)=a^3/B^{2p},\quad (a,B)=1 .                              \tag{HM.1}
$$
这里 $B>1$、$(B,6dp)=1$，并记 $\operatorname{rad}(B)$ 为不同素因子之积。每个在 $K$ 分裂的 $\ell\mid B$ 均满足
$$
 \ell=(s+p x)^2+d p^2 y^2,\qquad
 s\in\{1,-1\},\quad x\equiv y\bmod2,\quad y\ne0,
 \qquad \ell\ge(d+1)p^2-2p+1.                                   \tag{HM.2}
$$
$A$ 只取决于二挠域，在选择它之前无须给出参考模 $p$ 同余。

## 1. 在同一有理扭曲上固定 p 标记

在 $G_K$ 上选择原 Cartan 特征 $\lambda$ 与 $A[p]$ 的 CM 特征 $\psi$。$p$ 在 $K$ 惰性，故 $p\ne d$ 且 $A$ 在 $p$ 好超奇异。$K=k_2$ 且 $d$ 是奇数，R1281 §1 的平方惯性证明仍适用：其局部论证只用一个奇判别式分歧素数 $d$、$K=k_2$，未用类数三。因此 $\lambda^2$ 在 $K$ 的 $p$ 外各处无分歧，且可取方向使 $\lambda^2|_{I_p}=\omega_2^2$。对 $A$，它在 $d$ 外好；在 $d$，其最小判别式赋值三，$d\ge11$，为 III 型、惯性 $C_4$。该群在相应二挠符号域 $K$ 上只余 $\{\pm1\}$；或者直接由 $\sqrt{-d}$ 所定义的 CM 对 Cartan 商的作用识别同一个 $K$。所以 $\psi^2$ 在 $p$ 外各处同样无分歧，在 $p$ 取同向后同为 $\omega_2^2$。

由 $h(K)=1$，处处无分歧的有限阶字符 $\lambda^2/\psi^2$ 平凡。$\nu=\lambda/\psi$ 因而至多二次，其复共轭为自身。取复共轭 $c$，用 $G_{\mathbf Q}=G_K\rtimes\langle c\rangle$，给 $\nu(c)=1$ 即延拓成一个全局有理二次特征。扭原 $E$ 后在 $G_K$ 上与 $A[p]$ 同特征，在整个 $G_{\mathbf Q}$ 上也同构：两者复共轭的半线性矩阵均为 $u\mathrm{Frob}_p$、$N(u)=1$，用有限域 Hilbert 90 的一个 Cartan 标量共轭即对齐。这给一个 $F_0[p]\simeq A[p]$。另一种延拓之差为 $\chi_K$。即使 $p\equiv7\bmod12$，这里亦得到固定 $A$ 的二次扭，不使用未经控制的四次扭参数。

## 2. 二挠分裂域是同一导子二的环类域

由 R1271，$H_E=\mathbf Q(E[2])$ 对 $\mathbf Q$ 是 $S_3$，对 $K$ 是循环三次，且导子为 $(2)$，因为 $h(K)=1$ 排除普通类域。此处 $2$ 惰性，$\mathcal O_K^\times=\{\pm1\}$ 在 $\mathcal O_K/2$ 的像平凡。因此模 $(2)$ 射线类群等于阶三的 $\mathbf F_4^\times$；它也是导子二的环类群。这样的三次扩张在固定代数闭包中唯一。

现对 $A$ 独立核验。R9 的五个模型均有 $a_1=0,a_3=1$、其余系数为整数。非零二挠点横坐标的方程为
$$
                4x^3+4a_2x^2+4a_4x+4a_6+1=0 .
$$
在二处常数为单位，中间系数赋值至少二，首项系数赋值二。Newton 多边形是一条从 $(0,0)$ 到 $(3,2)$ 的边，根赋值 $-2/3$。故分裂域的二进分歧指数被三整除。判别式平方类为 $-d$，故 $H_A=\mathbf Q(A[2])$ 的群是 $S_3$，二次符号域恰为 $K$。在二处符号未分歧，惯性因此恰为 $A_3$，在 $K$ 上温和全分歧、导子指数一。在 $d$ 处 III 型的二挠惯性是换位，在 $K$ 上消失；其余奇处由好约化未分歧。故 $H_A/K$ 亦为上述唯一三次扩张，$H_A=H_E$。两个满 $S_3$ 的模二表示具有同核，而 $S_3$ 的每个自同构都是内部的，故 $E[2]\simeq A[2]$，亦适用于原曲线的所有二次扭。模二 Weil 配对自动保持。

## 3. 确定最小判别式及辛型

令 $T$ 为 $j(E)$ 的全部有理分母素数。R1271 的实际纠缠 Tate 结论给每个 $\ell\in T$ 有 $2p\mid-v_\ell(j)$，$\ell\equiv\pm1\bmod p$，故 $2,3,p\notin T$。其 Cartan 商在该位不分歧，故 $d\notin T$。由 R15 的立方分子得到 $j=a^3/B^{2p}$，并由 R1277、R1276 的整 $j$ 排除得 $B>1$。

对 §1 得到的 $F_0$，若 $q\notin T\cup\{d,p\}$，在该处潜在好且模 $p$ 惯性与好约化 $A$ 相同，故实际好（R11 引理 11.3）。在 $p$ 因 $A$ 好、两者潜在好，R11 的有限平坦比较同样给 $F_0$ 好超奇异。对 $\ell\in T$，$A[p]$ 未分歧。Tate 模型的二次扭特征若在惯性上非平凡，将使某惯性矩阵迹为 $-2$，违模 $p$ 惯性平凡；故 $F_0$ 自身乘性约化，导子指数一、最小判别式赋值 $-v_\ell(j)$。在 $d$ 由 R1272 §1 得真实温和 $C_4$，最小判别式赋值为三或九、导子指数为二。

在 $F_0,F_0^{(K)}$ 中选取 $d$ 处赋值三者：分歧二次扭先使判别式赋值加六，再取最小模型仅改变十二的倍数，所以此二者正交换三及九。$\chi_K$ 在其它各素数未分歧，不改变上述导子及判别式赋值。该选择仍有 $F[p]\simeq A[p]$：$A$ 的 $[\sqrt{-d}]$ 在 $K$ 上定义且反共轭，下降为有理同源 $A^{(K)}\to A$，次数是 $d$，与 $p$ 互素。此同源在 $p$ 挠上对 Weil 配对的乘子为 $d\bmod p$，其平方类不能随意忽略。若改变了 $F_0$ 扭，先把原同构互扭，再复合此有理同源，得到新的模 $p$ 同构。下面的判据应用于选择后的 $F$，不假设此前的同构类型在此过程中不变。

$\Delta_F$ 的有理平方类由 $k_2=\mathbf Q(\sqrt{-d})$ 确定，故实符号为负，已付全部赋值得 $\Delta_F^{\min}=-d^3 B^{2p}$ 和 $N_F=d^2\operatorname{rad}(B)$。在 $d$，$d\equiv3\bmod4$、$d\ne p$，$F,A$ 的好约化 defect 均为四。Freitas–Kraus Theorem 5 中的 $r$ 比较最小判别式赋值模四；两者赋值都等于三，故 $r=0$。其 $t$ 比较剥去 $d$ 幂后的单位平方类；这两单位为 $-B^{2p},-1$，其比是 $d$ 处单位平方，故 $t=0$。判据 $(d/p)^r(2/p)^t=1$ 给该局部同构为平方乘子类型，且该对从不同构类型的两种可能中只容许这一种。每个真正的全局同构在 $d$ 处均属此型；乘上一个 $\mathbf F_p^\times$ 标量即可把其平方乘子改成一。与模二同构用中国剩余定理合成；二与 $p$ 主分量正交且各自 Weil 配对都严格保持，得到 (HM.1) 的同一个严格辛 $2p$ 标记。见 [Nuno Freitas–Alain Kraus, *On the symplectic type of isomorphisms of the p-torsion of elliptic curves* (2022), Theorem 5，第 15 页](https://arxiv.org/pdf/1607.01218#page=15)。

## 4. 正分母处的同一个 CM Frobenius

若 $\ell\mid B$ 在 $K$ 分裂，R1271 给 $\ell\equiv1\bmod p$。在 $F[p]$ 上，Tate Frobenius 的特征值为同号 $s,s\ell$，$s=\pm1$ 为乘性约化的无分歧扭号；正规化子阶素于 $p$，故相等特征值的矩阵正是 $sI$。在 $F[2]$ 上，Tate 局部分解群位于阶二幺三角群，又因为 $\ell$ 在符号域中分裂而位于 $A_3$，两者交平凡。于是同一个算术 Frobenius 在 $A[p]$ 上为 $sI$，在 $A[2]$ 上为 $I$。标量条件不随任何全局同构的选取而改变。

$A$ 在 $\ell$ 好普通，全部最大 CM 整环定义于剩余域；其次数 $\ell$ 的 Frobenius 对应某一 $\pi\in\mathcal O_K$、$N\pi=\ell$，选择另一上方素数只换为 $\bar\pi$。因为 $A[2]$、$A[p]$ 分别是相应 CM 剩余环的自由秩一模，真实的算术作用给
$$
       \pi\equiv1\bmod2\mathcal O_K,\qquad
       \pi\equiv s\bmod p\mathcal O_K.
$$
$1\equiv s\bmod2$，故 $\pi=s+2p\xi$，$\xi=(x+y\sqrt{-d})/2$、$x\equiv y\bmod2$。取范数即 (HM.2) 的等式；共轭只改 $y$ 的符号，不会产生两个各自独立的模 $p$ 符号。若 $y=0$，$\ell$ 是整数平方，不可能。$y$ 奇时 $x$ 亦奇，$|s+px|\ge p-1$；$y$ 偶时 $|y|\ge2$ 且 $|s+px|\ge1$，得 $\ell\ge4d p^2+1$。两种都给 (HM.2) 的统一下界。对 $\ell$ 在 $K$ 惰性的一支仍为 $\ell\equiv-1\bmod p$、二挠 Frobenius 为换位；没有把分裂处的范数限制转移到该支。

固定模型 (HM.1) 将原曲线带到有已知 CM 基点的严格辛层 $X_A^1(2p)$，并把非整候选的三次 Artin 域固定为上述导子二环类域。式 (HM.2) 提供分裂分母的必要条件，不排除这些分母或只含惰性分母的情形，因此本篇不关闭整个类数一支。

来源为 [R2](R2-exact-tate-local-criterion.md)、[R9](R9-cm-reduction-separation.md)、[R11](R11-integral-j-fixed-cm-congruence.md)、[R15](R15-ramification-splitting-and-cube-numerator.md)、[R21](R21-twelfth-power-signature-and-cm-twists.md)、[R1271](R1271-original-full-two-division-image-and-anticyclotomic-cubic-conductor.md)、[R1272](R1272-original-entangled-integral-conductor-and-class-number-one-exclusion.md)、[R1276](R1276-original-entangled-small-class-numbers-and-good-reduction-support.md)、[R1277](R1277-original-odd-two-division-discriminant-and-dyadic-inducing-field.md) 与 [R1281](R1281-original-square-Cartan-character-and-class-three-exclusion.md)。本文未运行数学程序。
