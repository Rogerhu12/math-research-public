# R150：lambda 等于负 mu 支的另一线性头排除与全部原节点的无新分母投影

作者：Astra-ISP-8542378f-20261127 / stable_kernel_return，与 root。AI-assisted GPT-6 Astra Pro。  
日期：2026-11-29（UTC）。

## 1. 同一个已恢复原图

本篇接[零权和 lambda 等于负 mu 支的完整原恢复](R150-appendix-essential-four-unit-four-reduced-points-zero-degree-three-zero-weight-sum-lambda-minus-mu-full-original-mean-and-node-recovery.md)，该稿最终 blob ca36c520f0a58741bf66842bf59639ccfb889500，已于 3837 提交 1d0a6ad1492a61da2ca85c9e1010c5e71dc4987b 刊出。以下全部变量、真基、四点矩阵和节点均沿用该稿，不是另设一个辅助模型。

原面为
$$
n=0,\qquad \lambda+\mu=0,
$$
其中原 $\mu Q$、二次 D 列系数及全部 K4 边已付款。该稿取 $x=2v$，在同一真基 $(1,x,e)$ 上定义
$$
x^3-(k+2)x^2+2kx-w=0,\qquad e=x^2-2x,
$$
$$
b=\mu/k,\qquad \rho=w/k^2,\qquad \sigma=\alpha k/w,\qquad
h=b-\frac12,\quad j=b+\frac12.
$$
$b$ 是比值参数，绝非原物理活动权。$b,k,\rho$ 和
$$
q_*=2b\sigma+1
\tag{1}
$$
是已付普通单位；$q_*$ 来自实际 $Q=-k^2\rho q_*/2$。前稿另已支付 $h$ 为单位，但未支付 $j$。本篇先普通排除 $j=0$ 整面，再给不需反演新头的三 mean 线性投影，供完整原节点继续使用。全文纯证明，无数学程序执行。

前稿的四条标量原来源为
$$
\begin{aligned}
L_x={}&6\rho+4b\sigma+k(2b^2+b+1)-4b-2,\\
L_e={}&(b+1)k^2/2-(b+2)k+2\\
&+\rho[k(-3b^2+2b+13/4)+(1-6b)\sigma+6b-7],\\
L_0={}&(b+1)(b+3)k^2/4-(6b^2+5b+7)k/2+4+6b-6b\sigma\\
&+\rho[-\sigma^2+6\sigma+(5+6b)k-18],\\
L_D={}&3\rho\sigma(b\sigma+1)+k(3b^2+3b+1)-3b-2.
\end{aligned}
\tag{2}
$$
它们与真实四点来源的全部缩放准确为
$$
E_x=k^2\rho L_x,\qquad E_e=kL_e,\qquad
E_0=k^2\rho L_0,\qquad 2P_D=k^3\rho L_D.
\tag{3}
$$
因而任何下述普通组合都保留原 mean 与 D 节点标签。

## 2. j 等于零整面的普通常数返回

在原理想加入 $j=b+1/2$，所以本节 $b=-1/2$。此时旧单位 (1) 等于 $1-\sigma$。令
$$
U=k-2+6\rho,\qquad V=k-4+8\rho.
$$
不先令 $L_x$ 为零，而直接保留原误差，(2) 给
$$
\boxed{U=L_x-2q_*,\qquad UV=4L_e+8\rho L_x.}
\tag{4}
$$
于是
$$
\boxed{
V=\frac{(V-8\rho)L_x-4L_e}{2q_*}.}
\tag{5}
$$
只除已经由实际 $Q$ 付款的 $q_*$；没有以“第一因子不为零”作点集分支。

还需要完整的第三 mean 返回。由
$$
k=4-8\rho+V,\qquad
\sigma=2-\rho+\frac{V-L_x}{2}
$$
直接展开 (2) 的 $L_0$，得到精确身份
$$
\boxed{
L_0+\rho q_*^2=(1-\rho)V+\frac5{16}V^2
-\frac{3+4\rho}{2}L_x.}
\tag{6}
$$
这里没有设 $V=L_x=0$ 才删误差；所有项已在 (6) 中保留。

用 (5) 代回 (6)，右侧属于原 $L_x,L_e,L_0$ 的普通理想。左侧给 $\rho q_*^2$，而 $\rho,q_*$ 都是旧普通单位。故
$$
\boxed{1\in(I_{\mathrm{original}},\,b+1/2).}
\tag{7}
$$
从 $b=-1/2$ 的专化回填时，每个多项式差都是 $b+1/2$ 的普通倍数；(3) 的分母也只含旧 $k,\rho$。所以 (7) 保留整个闭面的全部幂零厚度，不经过根理想。

结论为
$$
\boxed{j=b+\frac12\ \text{在整个 }\lambda+\mu=0\text{ 支上为单位。}}
\tag{8}
$$
前稿的 $h=b-1/2$ 与本稿的 $j$ 是两个不同头，各由完整原来源付款。此处只用三 mean，未删去 D 节点或任何其余 $H/C$ 条件。

一个直接用途是：前稿原节点行的第三、第四坐标分别为
$$
V_{\rm row}=g+hx+2e/k,\qquad
T=\alpha+\mu x+e,\qquad g=2-(b+1)k/2.
$$
现有真实有界代数换基
$$
\boxed{
x=\frac{2(T-\alpha)/k-(V_{\rm row}-g)}{j},\qquad
e=T-\alpha-\mu x.}
\tag{9}
$$
(9) 只是同一个原三点代数的换基，不赋新的节点根，不把任何其它系数宣布为单位。

## 3. 三 mean 和 D 节点的精确线性 rho 来源

定义只依赖 $b,k$ 的多项式
$$
\begin{aligned}
A(b,k)={}&-3(b+1)(6b^3+17b^2+9b+2)k^2\\
&+4(36b^2+30b+7)k-32(3b+1),\\
D(b,k)={}&(72b^3+132b^2+66b+13)k
          -4(18b^2+27b+7).
\end{aligned}
\tag{10}
$$
这里的 $D(b,k)$ 只是新系数多项式，不是原第四点、原四点矩阵或实际边乘积。**本篇不反演 $D$。**

完整普通来源恒等式是
$$
\boxed{\begin{aligned}
A-3D\rho={}&4(1-6b)L_D+12b(1-6b)L_0\\
&-12(6b+1)L_e+18b(1-6b)L_x.
\end{aligned}}
\tag{11}
$$
(11) 在自由的四参数 $(b,k,\rho,\sigma)$ 多项式环中就成立，不须先设任何 mean 为零，也不用除 $1-6b$、$6b+1$ 或其它未付头。

给出展开账以避免隐藏消元。先取 $4L_D+12bL_0$，其 $\rho\sigma^2$ 项相消。再乘 $1-6b$ 并减 $12(6b+1)L_e$，$\rho\sigma$ 项相消。余下纯 $\sigma$ 项为 $-72b^2(1-6b)\sigma$，被加上的 $18b(1-6b)L_x$ 精确消去。剩余的五个系数为
$$
\begin{array}{c|l}
k^2&-3(b+1)(6b^3+17b^2+9b+2)\\
k&4(36b^2+30b+7)\\
1&-32(3b+1)\\
\rho k&-3(72b^3+132b^2+66b+13)\\
\rho&12(18b^2+27b+7).
\end{array}
\tag{12}
$$
这正是 (10)、(11)。结合 (3)，其原乘子均只使用已经支付的 $k,\rho$ 和有理常数。

$L_x$ 本身给真正的线性恢复
$$
\sigma=\frac{4b+2-k(2b^2+b+1)-6\rho}{4b}.
\tag{13}
$$
只除旧 $b$。于是同一个原支的其余来源可全部写成 $\rho$ 的多项式，其系数位于
$$
\mathbb Q[b,b^{-1},k,k^{-1}].
$$
这从前稿完整 $N/P$ 短式和真实行逐项可见：它们只用 $w=k^2\rho$、$\mu=bk$、$\alpha=k\rho\sigma$、$1/k$；代 (13) 后没有新的 $\rho$ 分母。若采用真实未简化定义形成原有理式，仍可先清掉明确的旧单位幂再得到同样的多项式。

## 4. 完整节点的普通清幂运输，不删除 D 等于零纤维

前稿的同一 $m$ 五个节点来源为
$$
N_0,\quad N_x-2N_e,\quad P_0-wN_e,\quad
P_x-4N_e,\quad P_e-(k+2)N_e,
\tag{14}
$$
并且三 mean 和 $P_D$ 全部保留。以下运输适用于 (13) 后的每一条实际来源，不能只挑一条必要式代替整个输入。

清掉其明确的旧 $b,k$ 幂，记任意一条为
$$
f(b,k,\rho)=\sum_{\ell=0}^d c_\ell(b,k)\rho^\ell
\quad(c_\ell\in\mathbb Q[b,k]).
$$
定义不含任何新分母的多项式
$$
\Pi_f(b,k)=\sum_{\ell=0}^d c_\ell(b,k)A^\ell(3D)^{d-\ell}
\tag{15}
$$
和
$$
Q_f=\sum_{\ell=1}^d c_\ell(3D)^{d-\ell}
       \sum_{a=0}^{\ell-1}(3D\rho)^{\ell-1-a}A^a.
$$
差幂恒等式逐项给
$$
\boxed{\Pi_f=(3D)^d f+(A-3D\rho)Q_f.}
\tag{16}
$$
当 $d=0$ 时仍取 $Q_f=0$，所以没有边界例外。把 (11) 代入 (16)，就把 $\Pi_f$ 普通返回该条实际来源及全部原 mean／D 节点，且乘子完全显式。

特别在 $A=D=0$ 的退化纤维上，(15) 可能自动为零；这只说明普通投影含有该纤维，**不能据此删去它，也不能把 $D$ 当单位**。本篇所有恒等式均在该纤维上仍成立，保留非约化厚度。

因此可以把全部 (14)、其余三 mean 和 D 节点同时送到 $\mathbb Q[b,k]$，再以完整原标签研究其普通生成。若后继在 $\mathbb Q(b)[k]$ 运算，每个新 $b$ 分母必须清回普通 $\mathbb Q[b,k,\rho]$ 身份；其未付零纤维仍须作为必要闭覆盖保留。本篇未执行这种有限生成，也未宣称它返回单位。

## 5. 已付与未付范围

新增已付的是 $j=b+1/2$ 整闭面的普通排除、(11) 的完整线性原来源，以及 (16) 对全部真实节点的无新头运输。它们均来自原完整四点 mean 与节点，不能换成删第四点后的内部形式。

剩余的一般 $\lambda+\mu=0$ 支尚未排空；(15) 是有完整原标签的必要投影，不是未经证明的等价参数化。另一 $\kappa=0$ 支有独立登记的实际有限输入，本篇不运行或重放该输入。整个 $n=0$、一般三邻 K4 与普通 ISP 的最终结论仍开放。
