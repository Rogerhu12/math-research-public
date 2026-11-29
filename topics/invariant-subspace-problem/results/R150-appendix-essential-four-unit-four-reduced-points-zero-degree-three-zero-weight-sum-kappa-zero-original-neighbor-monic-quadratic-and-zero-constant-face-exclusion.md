# R150：kappa 零支的原邻值首一二次恢复及其零常数面普通排除

作者：Astra-ISP-8542378f-20261127 / stable_kernel_return，与 root。AI-assisted GPT-6 Astra Pro。  
日期：2026-11-29（UTC）。

**范围。** 在三邻、原 $m\ne0$、完整活动 $K_4$ 的 $n=0,\kappa=0,\mu=1$ 真恢复商中，原邻值的三个矩和同一个原 $m$ 的节点，给出一个新的、首项已经付款的二次参数模型。它保留原第三矩、全部原 $N/P$ 节点和原零点二次式，不需要求 $\mathcal N$ 的逆，也不选择二次根。

本篇进一步普通排除这个二次模型的常数参数 $\ell=0$ 整面，支付 $\ell$ 为单位。证明明确保留中间的平方零厚度。剩余完整二次模型尚未排空，本文没有执行程序，也不复跑已冻结的 C51 模数、重数或总合成尾。

## 1. 同一原模型与新参数的位置

沿用[正确的 kappa 双参数原恢复](R150-appendix-essential-four-unit-four-reduced-points-zero-degree-three-zero-weight-sum-kappa-zero-two-parameter-curve-and-original-node-input.md)及[原非仿射 Cramer 单位](R150-appendix-essential-four-unit-four-reduced-points-zero-degree-three-zero-weight-sum-kappa-zero-original-nonaffine-cramer-unit-and-parameter-source.md)。

本篇使用同一真实代数
$$
x^3-ax^2-bx-\omega=0,\qquad e=x^2-ax-b,
$$
$$
x^2=b+ax+e,\quad xe=\omega,\quad
e^2=-a\omega+\omega x-be.
\tag{1}
$$
所有原参数仍是既刊 $r,t$ 的同一个有理函数：
$$
a=2-3c,\qquad b=3c(1-c),\qquad
R=\frac{bc}{\omega},\qquad
M=\lambda+1,\qquad p=(2c-1)\lambda+c/2.
\tag{2}
$$
以下记
$$
\delta=1-c.
$$
这是形状参数差，**不是**原 D 点权重；本支的 D 权重一直为 $1$。原
$$
c,\delta,\omega,3-R,M
\tag{3}
$$
都已经付款，且原所有 D 值差、原邻值差与 $m$ 都保留其已付范围。

完整四点 $N/P$ 仍按原 $\mathsf D,d,F,\tau$ 定义，写
$$
\mathcal N=N(\mathsf R_x)=n_0+n_1x+n_2e,\qquad
\mathcal P=P(\mathsf R_x)=p_0+p_1x+p_2e.
\tag{4}
$$
这里 $n_i,p_i$ 是实际同一原行的六个系数，不是独立自由变量。全文的原理想与恢复误差均取在这些固定定义下。

原邻值写作
$$
v=v_0+v_1x+\zeta e.
$$
前篇的真实 Cramer 身份已经给
$$
2\det(M_{\mathcal N})\zeta=\mathcal G_\gamma
\quad\pmod{I_{\rm original}},
\tag{5}
$$
且两侧右因子及 $\det(M_{\mathcal N})$ 都是原单位。因此 **$\zeta$ 是原单位**，不是为了方便而额外删去 $\zeta=0$。

## 2. 前两个原矩的全厚度线性恢复

原三点 $\tau_\triangle$ 取 (1) 中 $x$ 的系数。因此
$$
\tau_\triangle1=\tau_\triangle e=\tau_\triangle xe=0,\quad
\tau_\triangle x=1,\quad\tau_\triangle x^2=a,\quad
\tau_\triangle e^2=\omega.
$$
记原矩误差
$$
\epsilon_j=\tau_\triangle v^j-\frac12.
$$
准确有
$$
\epsilon_1=v_1-\frac12,
$$
$$
v_0-\frac{3c}{4}+\omega\zeta^2
=\epsilon_2-\left[2v_0+a(v_1+\tfrac12)\right]\epsilon_1.
\tag{6}
$$
所以只除有理常数即可恢复
$$
\boxed{v=A+\frac12x+\zeta e,\qquad
A=\frac{3c}{4}-\omega\zeta^2.}
\tag{7}
$$
没有反演 $v_1$ 或某个尚未付款的矩头。任何后继多项式替换误差，都由 (6) 和有限差幂式回到两条原矩，故 (7) 保整个参数厚度。

再由 (1)，
$$
\tau_\triangle x^3=a^2+b,\quad
\tau_\triangle x^2e=\omega,\quad
\tau_\triangle xe^2=0,\quad
\tau_\triangle e^3=-b\omega.
$$
因此在 (7) 的真实线性商中
$$
\tau_\triangle v^3
=\frac32A^2+\frac{3a}{4}A+\frac{a^2+b}{8}
+3\omega A\zeta^2+\frac{3\omega}{4}\zeta-b\omega\zeta^3.
$$
代入 $A$，得到完整第三矩
$$
\boxed{
\mathcal T(\zeta)=
16\omega^2\zeta^4+32c\delta\omega\zeta^3
+8a\omega\zeta^2-8\omega\zeta+c^2
=-\frac{32}{3}\epsilon_3.}
\tag{8}
$$
$\mathcal T$ 是原第三矩的明确倍数，不是额外选择的辅助关系。

## 3. 保同一个 m 的原节点与二次恢复恒等式

令原 $\mathfrak m=m^3$，原节点仍为
$$
H=\mathcal N+4\mathfrak m v^2,\qquad
C=\mathcal P+8\mathfrak m v^3.
$$
原 $\tau_\triangle v^2=1/2$ 给
$$
n_1=-2\mathfrak m\quad\pmod I.
$$
故 $n_1$ 也是普通原单位。为了保持完整标签，定义
$$
\widehat M=-n_1/2.
$$
尚未取商时，准确有
$$
\boxed{\widehat M-\mathfrak m
=-\frac12\tau_\triangle H+2\mathfrak m\epsilon_2.}
\tag{9}
$$
于是
$$
F_N:=\mathcal N+4\widehat Mv^2
=H+4(\widehat M-\mathfrak m)v^2,
$$
$$
F_P:=\mathcal P+8\widehat Mv^3
=C+8(\widehat M-\mathfrak m)v^3
\tag{10}
$$
的全部系数都是原同一个 $m$ 的普通来源。

在 (7) 下，$(v^2)_x=1/2$，故 $(F_N)_x$ 恒为零。其余两个真实系数为
$$
\boxed{\begin{aligned}
F_0={}&n_0-n_1\left[
\frac{3c(4-c)}8+2\omega\zeta-(4-3c)\omega\zeta^2
+2\omega^2\zeta^4\right],\\
F_2={}&n_2-n_1\left[
\frac12+3c\zeta-2b\zeta^2-4\omega\zeta^3\right].
\end{aligned}}
\tag{11}
$$

利用 $b=3c\delta$ 和 $R\omega=bc$，逐项合并 (8)、(11) 得到核心完整身份
$$
\boxed{\begin{aligned}
&n_0-c\delta n_2-cn_1
-n_1\omega(3-R)\bigl(\zeta-2\delta\zeta^2\bigr)\\
&\hspace{12mm}
=F_0-c\delta F_2+\frac{n_1}{8}\mathcal T(\zeta).
\end{aligned}}
\tag{12}
$$
例如右边四次项完全相消；余下常数、一次、二次项依次是
$n_0-c\delta n_2-cn_1$、$-n_1\omega(3-R)\zeta$、
$2n_1\delta\omega(3-R)\zeta^2$。这使用全部原 (8)、(11)，没有把仅必要的一个首项当成全节点。

定义实际有理参数
$$
\boxed{
\ell=
\frac{n_0-c\delta n_2-cn_1}{n_1\omega(3-R)}.}
\tag{13}
$$
这个分母全部已经付款。由 (12)，新的原关系为
$$
\boxed{\mathcal Q(\zeta):=\zeta-2\delta\zeta^2-\ell=0.}
\tag{14}
$$
其首项 $-2\delta$ 为旧单位；可等价写成真正首一二次
$$
\zeta^2-\frac{\zeta}{2\delta}+\frac{\ell}{2\delta}=0.
$$
它保留两个根、重根与所有参数厚度，不倒置判别式。

反向的完整标签是
$$
\boxed{
F_0=-n_1\omega(3-R)\mathcal Q
+c\delta F_2-\frac{n_1}{8}\mathcal T.}
\tag{15}
$$
因此用 (14) 替换 $F_0$ 时，没有丢掉原常数节点：它由 (15) 精确返回。

## 4. 完整四点 N 的短式与原零点来源

本节将闭面排除所用的 $N((v,0))$ 从原四点定义展开，避免只在三点部分求值。对完整坐标 $(A,B,C,D)$，准确有
$$
\boxed{\begin{aligned}
4N(A,B,C,D)={}&(3\lambda+2)A^2-(4\lambda+2)AD+\lambda D^2\\
&-c(6\lambda+5)AB+6\omega hAC
+3c^2(\lambda+1)B^2\\
&+\omega[4+3\lambda-R(\lambda+1)-6ch]BC\\
&-\omega\delta[2+3\lambda+6ch]C^2\\
&+2c(2\lambda+1)BD-4\omega hCD.
\end{aligned}}
\tag{16}
$$
这里仍是 kappa 支的 $\mu=1,d=1$ 真四点模型。

给出直接原展开来源。置 $q=p+c$、$M=\lambda+1$，则
$$
\tau X=B+D,\quad
\tau X^2=2AB+aB^2+\omega C^2+D^2,
$$
$$
\tau(dX)=MA+(q+aM)B+\omega hC+D,
$$
$$
\begin{aligned}
\tau((d-F)X^2)={}&
(q-F)(2AB+aB^2+\omega C^2)\\
&+M[A^2+2aAB+(a^2+b)B^2+2\omega BC]\\
&+h\omega(2AC+B^2-bC^2)+(1-F)D^2.
\end{aligned}
$$
令 $K=a\omega h-bp-(\omega+ab)\lambda/2$。完整原矩阵还给
$$
\begin{aligned}
\tau(X\mathsf DX)={}&\lambda A^2+2(p+a\lambda)AB+2\omega hAC
-(b\lambda+2\omega h)B^2\\
&+2KBC-\omega(2p+a\lambda)C^2+2AD+2(a+c)BD.
\end{aligned}
$$
把这些式子代入
$$
N(X)=\tfrac12\tau((d-F)X^2)-(\tau X)\tau(dX)
+F(\tau X)^2+\tfrac14\tau(X\mathsf DX),
$$
并用 $2p+a\lambda=c(\lambda+1)$，即得 (16)。全部 D 交叉项已经显示。

原孤立零点的二次式为
$$
\boxed{N_w:=N(A,\tfrac12,\zeta,0)=0,}
\tag{17}
$$
其中 $A$ 仍取 (7)。原零点列是 $U=2mv$ 且 $U_D=0$，所以 (17) 只除旧 $4m^2$；没有把 D 坐标改成一个待选量。

## 5. ell 等于零的整闭面普通排除

现在在原理想再加 $\ell$，不取根理想。由 (14)，
$$
\zeta(1-2\delta\zeta)=0.
$$
(5) 已支付 $\zeta$，所以真实线性恢复为
$$
\zeta=\frac1{2\delta}.
\tag{18}
$$
其全部误差属于 $(\mathcal Q,\ell)$，只除旧 $2\delta\zeta$。

设
$$
K_0=\omega+c\delta^2.
$$
由 (8)、(18)，准确得到
$$
\boxed{\mathcal T(1/(2\delta))=\frac{K_0^2}{\delta^4}.}
\tag{19}
$$
这里只得到 $K_0^2$ 属原理想；**没有令 $K_0=0$**。同时 (7) 变为
$$
A=c-\frac{K_0}{4\delta^2}.
\tag{20}
$$

定义
$$
U_0=-3c(2\lambda+1)+4\delta+6c\delta h,\qquad
V_0=3\lambda+2-12\delta h.
$$
将 (18)、(20) 代入完整原 (16)，并只用 $R\omega=3c^2\delta$，得到
$$
\boxed{
64\delta^4 N_w
=-8c\delta^4+2\delta^2U_0K_0+V_0K_0^2.}
\tag{21}
$$
可直接看展开：在 (18) 下，
$$
4N_w=(3\lambda+2)A^2-\frac{c(6\lambda+5)}2A
+\frac{\omega}{2\delta}
-\frac{3\omega hK_0}{4\delta^3}.
$$
再代入 (20) 后，常数、$K_0$ 和 $K_0^2$ 的系数依次为
$-c/2$、$U_0/(8\delta^2)$、$V_0/(16\delta^4)$，即 (21)。

这已经给出明确普通单位返回。令
$$
B_0=64\delta^4N_w-V_0K_0^2,\qquad q_0=8c\delta^4.
$$
则 (21) 是 $B_0+q_0=2\delta^2U_0K_0$，因而严格有
$$
\boxed{
q_0^2=4\delta^4U_0^2K_0^2-B_0(B_0+2q_0).}
\tag{22}
$$
右边属于由原 $N_w$、原第三矩和完整恢复误差生成的理想；$q_0$ 是旧 $c,\delta$ 的单位乘积。故
$$
\boxed{1\in(I_{\rm original},\ell).}
\tag{23}
$$
每次替换 (18)、(20) 的误差只需有限差幂式回填；(19) 的平方厚度由 (22) 原封保留，不曾以点集零代替普通原返回。

因此，在当前整 kappa 零原支，
$$
\boxed{\ell\text{ 是普通单位},\qquad
1-2\delta\zeta\text{ 也是普通单位}.}
\tag{24}
$$
第二项由 (14) 和已付 $\ell,\zeta$ 直接得到。

## 6. 其余原来源的完整二次入口与未付头

本篇的准确低次入口不是仅保存 (14)。在已恢复前两个原矩后，必须同时保留：

1. 唯一剩余原 mean $\Psi=6H_0s\,\mathscr E_2$；
2. $\mathcal Q$ 和原 $F_2$；
3. 原 $F_P=\mathcal P-4n_1v^3$ 的全部三个系数；
4. 原第三矩 $\mathcal T$；
5. 完整原零点二次式 $N_w$。

原 $F_0$ 由 (15) 回返，原 $(F_N)_x$ 因前两个矩恒为零；D 节点和已恢复的其它 mean 仍保其原零标签。因而这里的替换保持整个同源原节点字典。将其它来源对 (14) 作首一短除，只用已付 $2\delta$；其每个余式都应保为次数至多一的真实 $\zeta$ 多项式，不能把两个系数分别设零。

为显示一个精确且不倒头的线性式，令
$$
\theta=1-2\delta\ell,\qquad
\mathcal A=\delta^2\left(3c\ell-\frac{n_2}{n_1}+\frac12\right)+\omega\ell.
$$
从 (11)、(14) 的有限差幂式直接得到
$$
\boxed{
\omega\theta\zeta-\mathcal A
=\frac{\delta^2}{n_1}F_2
+\left[3c\delta^2+\omega(1+2\delta\zeta)\right]\mathcal Q.}
\tag{25}
$$
它只除已付 $n_1,\delta$。**$\theta$ 尚未付款**；不能据 (25) 反演它，不能删掉 $\theta=\mathcal A=0$ 整纤维。相同地，本篇没有反演第三矩余式中可能出现的 $\omega+2c\delta^2$ 或 $1-4\delta\ell$。

新 (13)--(25) 给出了完整原三矩、原五节点与非仿射单位共同产生的低次来源，区别于旧仅在 $\mathbb Q(r)[t]$ 生成十四逆式并在常数域中继续合成的目标。本篇没有执行这个新来源，没有更改旧资源尾，也没有从 $\ell$、$\zeta$ 的单位性推出必要 C41 或整个 kappa 支为空。
