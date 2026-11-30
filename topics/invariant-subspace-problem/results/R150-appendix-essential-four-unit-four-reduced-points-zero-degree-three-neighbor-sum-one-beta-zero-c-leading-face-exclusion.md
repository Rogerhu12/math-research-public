# R150：u=beta=0 的 c=3−2n 整头面普通排除与纯 n 分母的第二首一源

作者：Astra-ISP-8542378f-20261127 / stable_kernel_return，与 root。AI-assisted GPT-6 Astra Pro。  
日期：2026-11-30（UTC）。

**结论。** 在一般三邻完整活动 $K_4$ 的同一原图中，整个
$u=\beta=c=0$、$c=3-2n$ 面为空。因此 $c$ 只在 $u=\beta=0$ 的原商中成为单位。结合此前真 D 首一四次，可以改用第二条完整原 mean 除以 $c$，得到一个系数分母仅依赖已付纯 $n$ 因子的首一内部二次式。这是对原四次乘二次恢复的增量；未排空整个 $u=\beta=0$，不涉及已登记 $u=\alpha=0$ 首次程序的重放或改动。

全文纯证明。下面的两个二次式、线性式和非零整数返回均直接从原节点与完整 mean 手算取得，没有执行数学程序或选择代数根。

## 1. 所用原来源与范围

引用：

- [u=0 的完整三 mean](R150-appendix-essential-four-unit-four-reduced-points-zero-degree-three-neighbor-sum-one-three-original-quadratics-and-head-preserving-linear-source.md)，式(4)–(16)、(30)–(32)；
- [u=beta=0 的真 D 首一四次及 mean 首一二次恢复](R150-appendix-essential-four-unit-four-reduced-points-zero-degree-three-neighbor-sum-one-beta-zero-original-quartic-and-monic-mean-quadratic.md)，式(6)–(23)，不可变原稿 blob 5d8dead40ffe6421706a8e9df549f40bf506d04b；
- [一般三邻完整原矩阵](R150-appendix-essential-four-unit-four-reduced-points-zero-degree-three-nonzero-weight-sum-full-original-matrix-and-monic-quadratic-source.md)。

仍令
$$
d=1-n,\quad R=2n-1,\quad c=3-2n,\quad
a=-\frac d{2n},\quad b=\eta/R,\quad J=z(h+d).
$$
在整个 $u=\beta=0$ 中，旧 $n,d,R,z$ 以及前篇已付的 $\alpha$ 都为单位。$\alpha$ 的付款是原恒等式
$$
1=\frac{\alpha(3dz+2dn\alpha^2)}{2nz^2}
+\frac{2P_D}{nRz^2}.
\tag{1}
$$
所以本篇对 $\alpha$ 的使用没有循环依赖 $c$。

先在原 $N_w^0,E_D$ 的恢复商中写
$$
\lambda=-\frac{dR}{2n},\qquad
J=\frac z2+\alpha(Rn\alpha-d^2/n).
\tag{2}
$$
完整误差仍是
$$
\lambda+\frac{dR}{2n}=-\frac{2N_w^0}{zn},\qquad
J-\frac z2-\alpha(Rn\alpha-d^2/n)=\frac{E_D}{R}.
\tag{3}
$$

## 2. c=0 上两个真 D 节点的短返回

只在本节的整头面加 $c=0$。因此
$$
n=\frac32,\quad d=-\frac12,\quad R=2,\quad a=\frac16.
\tag{4}
$$
原三次节点与原 $N_D-dP_D$ 分别给
$$
\boxed{F_2:=2z^2+\alpha z+\alpha^3=\frac43P_D,}
\tag{5}
$$
$$
\boxed{E_9:=36\alpha^2-2\alpha+9z=\frac{4N_D+2P_D}{z}.}
\tag{6}
$$
给出第二式的全部原常数。此时
$$
Q=\frac{z+3\alpha^2}{2},\quad \kappa=-6z,\quad
\Delta=6z\alpha+9z^2,
$$
因而
$$
d\Delta-4nQ\kappa
=\frac{3z}{2}(36\alpha^2-2\alpha+9z)
=6(N_D+P_D/2).
$$
这就是 (6)，不反演一个新二次式。

式(2)–(3) 还给出准确误差
$$
\boxed{J+\frac z4=\frac{E_D}{2}+\frac{E_9}{12}.}
\tag{7}
$$
因此把 $J$ 恢复成 $-z/4$ 的所有后继差均是原 $E_D,N_D,P_D$ 的普通倍数。

## 3. 两条完整原 mean，保内部自由坐标

令 $\mathcal M_0,\mathcal M_1$ 为所引 u0 论文的完整组合
$$
\mathcal M_0=\tau_\triangle\mathscr E-3dE_D,\qquad
\mathcal M_1=\tau_\triangle(v\mathscr E)/R.
$$
在 (4)、(7) 的恢复商中，**原完整式**准确成为
$$
\boxed{\mathcal M_0=12zb+\frac92z^2-\frac43z-6\alpha^2,}
$$
$$
\boxed{\mathcal M_1=\frac12zb+\frac34z^2+\frac z{24}
-\frac\alpha{12}+\frac{\alpha^2}{2}.}
\tag{8}
$$
例如第一式的 $b^2$ 头是
$2(4-R^2)=0$，但原 $-32nbJ$ 给 $12zb$；第二式的 $b^2$ 头是 $c=0$，而 $-6J+2dz$ 给 $z/2$。两式不是把头零后二次式整个删除。

取真正原组合
$$
H=\mathcal M_0-24\mathcal M_1.
$$
其内部坐标精确消去：
$$
\boxed{6H=-81z^2-14z-108\alpha^2+12\alpha.}
\tag{9}
$$
第三 mean、其余节点和所有物理条件并未从原图删除；本面排除只需要已经显示的这两个原 mean 和两个 D 节点。

## 4. 两个 alpha 二次式的全部原误差

定义
$$
z_*=\frac{2\alpha-36\alpha^2}{9},\qquad E_9=9(z-z_*),
$$
$$
A_2=2592\alpha^2-531\alpha+26,\qquad
B_2=2187\alpha^2+774\alpha-160.
\tag{10}
$$
两个二次式均由原来源普通生成，而非只由共同零点推出。第一条精确恒等式是
$$
\boxed{
A_2=\frac{81F_2}{\alpha^2}
-\frac{9E_9}{\alpha^2}\,[2(z+z_*)+\alpha].}
\tag{11}
$$
因为
$$
F_2(z)-F_2(z_*)=(z-z_*)[2(z+z_*)+\alpha],
\qquad F_2(z_*)=\frac{\alpha^2}{81}A_2.
$$
第二条同样完整：
$$
\boxed{
B_2=-\frac{108H}{\alpha}-\frac{729F_2}{\alpha}
+\frac{2E_9}{\alpha}\left(\frac{81\alpha}{2}-14\right).}
\tag{12}
$$
具体地，(5)、(9) 给
$$
6H+\frac{81}{2}F_2
=\left(\frac{81\alpha}{2}-14\right)z
+\frac{81\alpha^3}{2}-108\alpha^2+12\alpha.
$$
在 $z=z_*$ 处，右侧准确是 $-\alpha B_2/18$；其差就是
$(z-z_*)(81\alpha/2-14)$，所以得到 (12)。

式(11)–(12) 中只使用已付 $\alpha,z$ 和数值常数，没有除 $A_2,B_2$ 或它们的判别式。完整 $J,\lambda$ 恢复误差由 (3)、(7) 的有限差商回填。

## 5. 非零整数 ordinary 返回，排除全部厚度

令
$$
L=32B_2-27A_2=39105\alpha-5822.
\tag{13}
$$
直接整数身份为
$$
\boxed{
39105^2A_2-(101360160\alpha-5674131)L
=6724435968.}
\tag{14}
$$
右边的非零常数亦可保守核作
$$
2592\cdot5822^2-531\cdot39105\cdot5822
+26\cdot39105^2,
$$
其模 $7$ 为 $5$。这里没有调用模素数计算器、采样或数值求根；模 $7$ 只是这个已给整数表达式非零的短纸面核对。

将 (13) 代 (14)，再代 (11)–(12)、(5)–(9)，便得到常数 $1$ 的完整普通原组合。将 $c=0$ 恢复到一般参数时，
$$
n-\frac32=-\frac c2,\qquad
d+\frac12=\frac c2,\qquad
R-2=-c.
$$
每个原表达式与它在 (4) 的值之差都是 $c$ 的有限差商；分母仅是已付 $n,d,R,z,\alpha$ 和常数。故这不是只在点集或约化商中的结论，而是
$$
\boxed{1\in(I_{\rm original},u,\beta,c)}
\tag{15}
$$
在旧实际单位局部化中的 ordinary 证书。由此
$$
\boxed{c=3-2n\ \text{只在整个 }u=\beta=0\text{ 原商中为单位}.}
\tag{16}
$$
不把 (16) 移到一般 u0 或一般三邻图。

## 6. 对完整四次乘二次模型的实际改进

前篇的全部参数恢复保持不变：
$$
s=k+3d,\quad
\alpha=\frac{ks}{4dn^2},\quad z=\frac{ks^2}{8dn^3},\quad
J=\frac z2+\alpha(Rn\alpha-d^2/n).
$$
原 D 首一四次 $\Phi_k$ 及其标签 (15) 仍原封保留。

现在才用 (16)。完整第二 mean 可写
$$
\mathcal M_1=c\,b^2+B_1b+C_1,
$$
$$
B_1=-6J+ca-dc\alpha+2dz,
$$
$$
C_1=8nJ^2-3aJ+\frac{d^3\alpha}{n}
-\frac{dR\alpha^2}{2}
+\frac{zd^2(d-\tfrac14)}{n^2}.
$$
因此另一个真实首一来源是
$$
\boxed{
\widetilde\Phi_b=b^2+\frac{B_1}{c}b+\frac{C_1}{c}
=\frac{\mathcal M_1}{c}
=\frac{\tau_\triangle(v\mathscr E)}{Rc}.}
\tag{17}
$$
其系数在恢复后是 $k$ 的多项式，分母仅含纯 $n$ 因子 $n,d,c$；原返回另含已付 $R$。特别不需对 $z$、$k$ 或 $k+3d$ 在四次商中取逆，更不需反演它们的 norm。

故可以先对 (17) 作单首一 $b$ 除法，再对原 $\Phi_k$ 作单首一 $k$ 除法。所有余式都保
$$
1,k,k^2,k^3,b,kb,k^2b,k^3b
$$
八个坐标；所有 quotient 都用两个真实原桥完整回填。实际原源本身的分母仍须逐个清算，原 $z$ 造成的实际因子 $k(k+3d)^2$ 并没有因此从原账中消失。

这只改进后继有限呈示的真实分母费用，尚无普通1或必要参数覆盖的执行返回。本篇不准备或执行一个隐藏的新有限目标，不改已经固定的 uα0 十二来源 FIRST，也不复跑任何旧冻结尾。
