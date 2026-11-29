# R150：零权和 lambda 等于负 mu 支的完整原恢复与二次列系数零面排除

作者：Astra-ISP-8542378f-20261127 / stable_kernel_return，与 root。AI-assisted GPT-6 Astra Pro。  
日期：2026-11-29（UTC）。

**结论范围。** 本篇在三邻、原 $m\ne0$、完整活动 $K_4$ 的
$$
n=1-d=0,\qquad \lambda+\mu=0,\qquad \lambda=2f
$$
整闭面上，恢复同一个物理三点代数、完整四点矩阵、全部原 mean 及两种原节点形式。原 $N/P$ 有显式短式，全部三角节点消去同一个 $m^3$ 后只需五个实际系数；没有通过另一个代数逆重建邻值，也没有给三个点分别选根。

本篇同时普通排除其中的 $h=0$ 整闭面，从而支付该支第一列的二次系数 $h$ 为单位；一般 $\lambda+\mu=0$ 闭面仍未排空。全文纯证明，无数学程序执行。

## 1. 原分支与规范

引用[一般 D-star Delta 原恒等式](R150-appendix-essential-four-unit-four-reduced-points-zero-degree-three-general-nonneighbor-star-delta-original-identities.md)、[零权和零 D 均值整面排除](R150-appendix-essential-four-unit-four-reduced-points-zero-degree-three-zero-weight-sum-zero-D-mean-face-is-empty.md)、[零权和零 D 二次值整面排除](R150-appendix-essential-four-unit-four-reduced-points-zero-degree-three-zero-weight-sum-zero-D-quadratic-moment-face-is-empty.md)，以及[全仿射列排除与 gamma 单位](R150-appendix-essential-four-unit-four-reduced-points-zero-degree-three-entire-affine-nonneighbor-column-is-empty-and-quadratic-coefficient-unit.md)。

在 $n=0$ 上，$d=1$ 且 $\mu Q$ 已付为普通单位。一般 Delta 的完整误差在此给
$$
\boxed{\kappa Q(\lambda+\mu)
=\frac{\mu\kappa}{2}E_D+2\mu N_D-(\lambda+2\mu)P_D.}
\tag{1}
$$
所以 $\kappa=0$ 与 $\lambda+\mu=0$ 是保原乘积的两支；本篇只研究后一支，不先反演 $\kappa$。

原邻值为 $v_i=U_i/(2m)$，其全部三个矩为 $1/2$。记原点多项式
$$
v^3-(u+1)v^2+uv-z=0.
$$
原二次 D 列系数 $\gamma$ 已付。用原齐次缩放将它规范为 $4$，这是除以旧单位并同步缩放原 Gram 与 $m$，不涉及任何开根。置
$$
x=2v,\qquad k=2u,\qquad w=8z,\qquad e=x^2-2x.
$$
这里 $w$ 是三个原 $x_i$ 的乘积，**不是**三条 D 边的乘积。原 $w$ 及三个 $x_i$ 的差都是旧单位。真实点代数和原矩为
$$
x^3-(k+2)x^2+2kx-w=0,\quad xe=w+ke,
$$
$$
e^2=w(x+k-2)+k(k-2)e,
\tag{2}
$$
$$
\tau_\triangle1=0,\quad
\tau_\triangle x=1,\quad\tau_\triangle x^2=2,\quad
\tau_\triangle x^3=4,\quad
\tau_\triangle e=\tau_\triangle xe=0,\quad
\tau_\triangle e^2=w.
\tag{3}
$$
原 D 列恰为
$$
T=\alpha+\mu x+e.
\tag{4}
$$
没有同时规范 $\mu$，也未反演 $\alpha$。

## 2. 从真实零对角到完整第一列

记内部真实算子为 $\mathsf A$，令
$$
s=\mathsf A1=\eta-\lambda+\lambda x+he.
$$
这是一般第一列，因为 $\tau_\triangle s=\lambda$。真 Gram 和 $x$ 乘法矩阵为
$$
H=\begin{pmatrix}0&1&0\\1&2&0\\0&0&w\end{pmatrix},
\qquad
V=\begin{pmatrix}0&0&w\\1&2&0\\0&1&k\end{pmatrix}.
$$
$H\mathsf A$ 对称且其第一列为 $(\lambda,\eta+\lambda,wh)^{\mathsf T}$。原零对角给
$$
\operatorname{tr}\mathsf A
=\operatorname{tr}(V\mathsf A)
=\operatorname{tr}(V^2\mathsf A)=0.
$$
原 $x_i$ 差单位保证这三个条件在同一个实际基上恢复全部零对角，不能把它们只当成泛型谱条件。逐式解出
$$
\mathsf A=
\begin{pmatrix}
\eta-\lambda&
2(k-1)\eta-2\lambda-2wh&
k(k-2)\eta-kwh-w\lambda/2\\
\lambda&\eta+\lambda&wh\\
h&k(k-2)\eta/w-(k-2)h-\lambda/2&-2\eta
\end{pmatrix}.
\tag{5}
$$
例如 $X=H\mathsf A$ 的后三个未知项准确为
$$
X_{22}=-2w\eta,\quad
X_{11}=2k\eta-2wh,\quad
X_{12}=k(k-2)\eta-(k-2)wh-w\lambda/2.
$$
这里只除旧 $w$。

完整四点矩阵尚未压缩为内部部分：
$$
\mathsf D=
\begin{pmatrix}\mathsf A&(\alpha,\mu,1)^{\mathsf T}\\
(\mu,\alpha+2\mu,w)&0\end{pmatrix}.
\tag{6}
$$
其实际向量和 scalar 是
$$
d_\triangle=(\alpha+\eta-\lambda)+(\lambda+\mu)x+(h+1)e,\quad
d_D=\mu,\quad F=\lambda/2+\mu.
$$

对原零点二次式，直接使用完整定义
$$
N(X)=\frac12\tau((d-F1)X^2)-(\tau X)\tau(dX)
+F(\tau X)^2+\frac14\tau(X\mathsf DX)
$$
和 (3)、(5)，得到
$$
\boxed{2N((x,0))=k\eta+w.}
\tag{7}
$$
证明中前三项准确合为 $(h+1)w/2$，最后一项为 $(k\eta-wh)/2$。原零点确给 $N((x,0))=0$，所以 $k\eta=-w$；因 $w$ 是旧单位，$k,\eta$ 此时才成为普通单位。

同一原 D mean 的完整表达式为
$$
\frac{E_D}{2}
=-\alpha(\lambda+\mu)-\mu\eta-w(h+1/2).
\tag{8}
$$
现在取整支 $\lambda+\mu=0$。令
$$
b=\mu/k,\quad p=\mu-w/k,\quad h=b-\frac12,\quad j=b+\frac12.
\tag{9}
$$
$b$ 是比值参数而非原活动权；它为单位，(7)、(8) 正好给 $\eta=-w/k$ 和 (9) 的 $h$。所有误差都是原 $N((x,0)),E_D,\lambda+\mu$ 的倍数，不需要取根理想。

## 3. 完整原矩阵和两条真实节点形式

(5) 现在化为
$$
\boxed{\mathsf A=
\begin{pmatrix}
\mu-w/k&-(1+2b)w+2w/k+2\mu&w[2-(b+1)k/2]\\
-\mu&-w/k-\mu&w(b-1/2)\\
b-1/2&1+2b-(b+1)k/2&2w/k
\end{pmatrix}.}
\tag{10}
$$
完整 $\mathsf D$ 仍是 (6)，
$$
q=\alpha+p,\quad d_\triangle=q+je,\quad d_D=\mu,\quad F=\mu/2.
\tag{11}
$$
若一个完整四点函数在 $(1,x,e,D)$ 中的坐标为 $(A,B,C,D)$，则真实全 $\tau$ 为 $B+D$，不是仅取三角部分。其原 $N/P$ 精确为
$$
\boxed{\begin{aligned}
N(A,B,C,D)={}&-\frac{\mu}{4}(A-D)^2
+\left(\alpha-\frac{3w}{2k}\right)AB
+\frac{w(6b+1)}4AC+\frac{wk(3b+1)}4BC\\
&+\left(\frac wk-\frac\alpha2\right)BD
+\frac w4[2\alpha+\mu+(2b+1)k(k-2)]C^2-bwCD,
\end{aligned}}
\tag{12}
$$
$$
\boxed{\begin{aligned}
P(A,B,C,D)={}&\frac32 B(A-D)^2
+\frac{3w}{2}(A-D)C^2+\frac{3w}{2}B^2C\\
&+\frac{3w(k-1)}2BC^2+\frac{wk(k-2)}2C^3.
\end{aligned}}
\tag{13}
$$
(12) 中没有 $B^2$ 项，正是原 (7)，并非人为删去。

给出完整展开来源。设 $X_\triangle=A+Bx+Ce$，则
$$
\tau X=B+D,\qquad
\tau X^2=2AB+2B^2+wC^2+D^2,
$$
$$
\begin{aligned}
\tau X^3={}&3A^2B+6AB^2+4B^3+3wAC^2+3wB^2C\\
&+3kwBC^2+k(k-2)wC^3+D^3,\\
\tau(dX)={}&qB+jwC+\mu D.
\end{aligned}
$$
另外
$$
\begin{aligned}
\tau((d-F1)X^2)={}&
(q-F)(2AB+2B^2+wC^2)\\
&+jw[2AC+B^2+2kBC+k(k-2)C^2]+(\mu-F)D^2,
\end{aligned}
$$
而
$$
\begin{aligned}
\tau(X\mathsf DX)={}&-\mu A^2-2(\mu+w/k)AB+2whAC-2wjB^2\\
&+2w[1+2b-(b+1)k/2]BC+\frac{2w^2}{k}C^2\\
&+2D[\mu A+(\alpha+2\mu)B+wC].
\end{aligned}
$$
把这些式子代入原 $N/P$ 定义直接给 (12)、(13)。尤其最后一行保留全部 D 交叉项。

## 4. 三条实际 mean 和 D 节点的完整恢复

定义
$$
g=2-\frac{(b+1)k}{2},\qquad d_0=\frac4k-1-2b.
$$
真实三角节点行由 $\mathsf AH^{-1}$ 得到：
$$
\boxed{G_x=(U,S,V,T)
=(wd_0+px+ge,\ p-\mu x+he,\ g+hx+2e/k,\ \alpha+\mu x+e).}
\tag{14}
$$
在同一个点代数中将原 mean 写为
$$
\mathscr E_\triangle=E_0+E_xx+E_ee.
$$
完整展开是
$$
\boxed{E_x=\frac{6w^2}{k^2}+4\alpha\mu
+w[k(2b^2+b+1)-4b-2],}
\tag{15}
$$
$$
\boxed{\begin{aligned}
E_e={}&(1-6b)\alpha+k(k-2)[-1+k(1+b)/2]\\
&+w[-3b^2+2b+13/4+(6b-7)/k],
\end{aligned}}
\tag{16}
$$
$$
\boxed{\begin{aligned}
E_0={}&-\alpha^2-6(\mu-w/k)\alpha\\
&+w[4+6b-(6b^2+5b+7)k/2+(b+1)(b+3)k^2/4]\\
&+w^2[(5+6b)/k-18/k^2].
\end{aligned}}
\tag{17}
$$

为完整保留原来源，(14) 的行平方给
$$
\varepsilon_\triangle=2US+2S^2+wV^2+T^2,
$$
因此
$$
\mathscr E_\triangle
=2US+2S^2+wV^2+T^2
-2\mathsf A(q+je)-2\mu T
-2(q+je)^2+2\mu(q+je).
\tag{18}
$$
将 (2) 中的三个乘法恒等式用于 (18)，其三个系数就是 (15)–(17)。这不是删除第四点后的 mean：$T^2-2\mu T$ 是两项真实 D 贡献。

也可核 (15) 的独立全 trace 来源：
$$
\operatorname{tr}\mathsf A^2
=-2\mu^2+\frac{6w^2}{k^2}
+w[k(2b^2+b+1)+4b^2-3],
$$
$$
\operatorname{tr}\mathsf D^2=\operatorname{tr}\mathsf A^2+2(2\alpha\mu+2\mu^2+w),
\quad
\tau d^2=j^2w+\mu^2,\quad
8F^2=2\mu^2.
$$
原 $\tau\mathscr E=\operatorname{tr}\mathsf D^2-4\tau d^2+8F^2$，
且 $E_D=0$、$\tau_\triangle1=\tau_\triangle e=0$，准确恢复 (15)。

D 行的原三次式由 (13) 直接给
$$
\boxed{2P_D
=3\alpha^2\mu+w[3\alpha+3\mu^2+3(k-1)\mu+k(k-2)].}
\tag{19}
$$
Delta 原字典在整个 $\lambda+\mu=0$ 支还有完整误差
$$
4N_D=2P_D-\kappa E_D.
\tag{20}
$$
因此在当前已恢复 $E_D$ 的模型中，D 节点恰为 $P_D=0$；并未遗漏另一个独立 D 节点。

## 5. 原三 mean 的无额外头四参数形式

令
$$
\rho=w/k^2,\qquad \sigma=\alpha k/w.
$$
$k,b,\rho$ 都是已付单位；$\sigma$ 可以为零。定义
$$
\begin{aligned}
L_x={}&6\rho+4b\sigma+k(2b^2+b+1)-4b-2,\\
L_e={}&(b+1)k^2/2-(b+2)k+2\\
&+\rho[k(-3b^2+2b+13/4)+(1-6b)\sigma+6b-7],\\
L_0={}&(b+1)(b+3)k^2/4-(6b^2+5b+7)k/2+4+6b-6b\sigma\\
&+\rho[-\sigma^2+6\sigma+(5+6b)k-18],\\
L_D={}&3\rho\sigma(b\sigma+1)+k(3b^2+3b+1)-3b-2.
\end{aligned}
\tag{21}
$$
它们与全部实际来源的准确关系为
$$
\boxed{
E_x=k^2\rho L_x,\quad E_e=kL_e,\quad
E_0=k^2\rho L_0,\quad 2P_D=k^3\rho L_D.}
\tag{22}
$$
故可先以 (21) 第一式作真正线性恢复
$$
\rho=\frac{4b+2-4b\sigma-k(2b^2+b+1)}6.
\tag{23}
$$
这里除数只有有理数 $6$；没有反演 $2b^2+b+1$、$1-6b$、$b+1$ 或其它未付头。$\rho$ 的非零性仍由实际 $w$ 保留。

此外原二次值的准确式是
$$
Q=-\alpha\mu-w/2=-\frac{k^2\rho}{2}(2b\sigma+1).
\tag{24}
$$
所以 $2b\sigma+1$ 此时由原 $Q$ 单位付款。原三条 D 边乘积仍须保为 (4) 在真实三点代数中的乘法范数；本文没有将某个必要投影的因子误当成它。

## 6. 同一个原 m 的全部节点只需五个系数

把 (12)、(13) 施于真实行 (14)，在同一 (2) 中首一约简，记
$$
\mathcal N=N_0+N_xx+N_ee,\qquad
\mathcal P=P_0+P_xx+P_ee.
$$
原邻值一直是 $v=x/2$。所以原节点精确为
$$
H=\mathcal N+m^3x^2,\qquad C=\mathcal P+m^3x^3.
$$
由于
$$
x^2=2x+e,\qquad x^3=w+4x+(k+2)e,
$$
下列五个真实标量来源同时成立：
$$
\boxed{
N_0,\quad N_x-2N_e,\quad
P_0-wN_e,\quad P_x-4N_e,\quad
P_e-(k+2)N_e.}
\tag{25}
$$
其完整普通标签分别是
$$
H_0,\quad H_x-2H_e,\quad
C_0-wH_e,\quad C_x-4H_e,\quad C_e-(k+2)H_e.
$$
反向在这些五个系数为零并保原 $H_e=N_e+m^3$ 时，全部 $H,C$ 坐标均返回；$N_e=-m^3$ 是原单位。没有为每个点选择不同的 $m$，没有引入 $\mathcal N^{-1}$，也没有丢弃原矩。三个矩已经由真正原 $x=2v$ 与 (3) 同时保留；零点二次式已经以 (7) 支付。

## 7. h 等于零的完整闭面排除

这里的 $h=b-1/2$ 是 (5) 第一列的二次系数，$b=\mu/k$ 是比值参数，均不得与原物理活动权混同。以下在**整个** $b-1/2=0$ 闭面上工作，保留全部幂零厚度。

由 $L_x=0$ 可先除常数 $2$，得到
$$
\sigma=2-k-3\rho.
\tag{26}
$$
在这个真实线性商中，另一条原 mean 的准确因式为
$$
\boxed{4L_e=(k-2+6\rho)(3k-4+4\rho).}
\tag{27}
$$
记
$$
U=k-2+6\rho,\qquad V=3k-4+4\rho.
$$
(27) 是普通原来源恒等式：恢复到未商模型时，误差属于 $(b-1/2,L_x)$。下面分别给 $(I,U)$ 与 $(I,V)$ 的单位返回，最后用 $UV\in I$ 合并；不以点集分支或根理想替代原厚度。

### 7.1 第一因子 U 等于零

此面由 (26) 线性恢复
$$
k=2-6\rho,\qquad \sigma=3\rho.
$$
令
$$
P=9\rho^3+6\rho^2-13\rho+2,\qquad
T=5-38\rho+69\rho^2-36\rho^3.
$$
这两个多项式都是实际来源：
$$
P=\frac23L_D,\qquad T=4L_0.
\tag{28}
$$
令
$$
q=T+4P=93\rho^2-90\rho+13,\qquad
\ell=11\rho+27.
$$
精确的普通多项式恒等式为
$$
\boxed{2883P-(279\rho+456)q=-6\ell,}
\tag{29}
$$
$$
\boxed{121q-(1023\rho-3501)\ell=96100.}
\tag{30}
$$
因此原 $P_D,E_0$ 连同 $b-1/2,L_x,U$ 普通返回非零有理常数。这里没有反演 $\ell$、$q$ 或任何新多项式头。

### 7.2 第二因子 V 等于零

此面由 (26) 线性恢复
$$
k=\frac{4(1-\rho)}3,\qquad
\sigma=\frac{2-5\rho}3.
$$
定义
$$
P=5\rho^3-10\rho^2-2\rho+1,\qquad
q=5\rho^2+29\rho-7.
$$
它们与原来源的准确关系是
$$
P=\frac65L_D,\qquad q=-\frac9{5\rho}L_0.
\tag{31}
$$
(31) 只反演已由原 $w/k^2$ 付款的 $\rho$，没有反演 $1-\rho$ 或其它新头。记 $\ell=289\rho-67$。两条完整普通返回为
$$
\boxed{5P-(5\rho-39)q=4\ell,}
\tag{32}
$$
$$
\boxed{83521q-(1445\rho+8716)\ell=-675.}
\tag{33}
$$
所以第二因子闭面同样由原 $P_D,E_0$ 和原线性恢复普通返回常数。

### 7.3 普通合并与 h 单位

令 $I$ 表示当前 $\lambda+\mu=0$ 原理想，再加 $b-1/2$，且只在前面已付的原单位上局部化。(28)–(30) 与 (31)–(33) 给实际恒等式
$$
1=F_U+UA_U,\qquad 1=F_V+VA_V,\qquad F_U,F_V\in I.
$$
相乘后，除 $UV A_UA_V$ 外的每一项都在 $I$；(27) 给 $UV=4L_e\in I$。故
$$
\boxed{1\in(I_{\mathrm{original}},\,b-1/2).}
\tag{34}
$$
清掉的分母仅为有理常数和原 $k,\rho$，原 $E_x,E_e,E_0,P_D$ 的准确付款是 (22)。每个线性替换的误差分别是 $b-1/2,L_x,U$ 或 $b-1/2,L_x,V$ 的普通倍数，因而 (34) 是完整原来源的单位证书，保持整个闭面的所有幂零厚度。

结论是：在当前整 $\lambda+\mu=0$ 支上，
$$
\boxed{h=b-\frac12\text{ 是普通单位。}}
\tag{35}
$$
这个新排除只用了完整原 mean 和 D 的原三次节点；(25) 的其余真实节点仍完整保留。

## 8. 当前边界

本篇完整支付的是原 $\lambda+\mu=0$ 面的真实矩阵恢复、全部三个 mean、D 节点、完整原 $N/P$ 短式、同一 $m$ 的五系数来源，以及其中 $h=0$ 闭面的普通排除。所有原误差通过 (1)、(7)、(8)、(18)、(20)、(22)、(25)、(27)–(34) 明确保留。

$h$ 的单位现在可以用于该支的后续恢复。本篇没有证明剩余 (21)、(25) 在全部已付单位上返回 $1$，也没有删去其它未付系数的零面。另一 $\kappa=0$ 面的独立修正输入保持其固定全部来源与预算；本篇不执行该输入，也不宣布整个 $n=0$、一般非仿射三邻 K4 或普通 ISP 完成。
