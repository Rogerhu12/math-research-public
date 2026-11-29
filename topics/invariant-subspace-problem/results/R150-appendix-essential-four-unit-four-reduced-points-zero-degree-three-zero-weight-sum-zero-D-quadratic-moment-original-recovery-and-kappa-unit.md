# R150：零权和、零 D 中心二次值面的全 mean 恢复与两个原单位

作者：Astra-ISP-8542378f-20261127 / stable_kernel_return，与 root。AI-assisted GPT-6 Astra Pro。  
日期：2026-11-29（UTC）。

**结论。** 只在原三邻、$m\ne0$、完整活动 $K_4$ 的闭面
$$
n=1-d=0,\qquad Q=\mu^2-\frac12\tau_\triangle T^2=0,\qquad
T_i=G_{iD},\quad \mu=\tau_\triangle T
$$
上工作。先前整个 $n=\mu=0$ 面已普通排除，所以此处可规范 $\mu=1$。在新的真实基 $(1,T,T^2-2T)$ 中，全部原 mean 有一个显式的两参数恢复。恢复系数 $h$ 和实际 D 值的迹偏移 $\kappa=\sum_iT_i-2$ 都被普通支付为单位；于是内部边和 $f$ 也成为单位。本篇不排除整个 $n=Q=0$ 面，不执行数学程序。

## 1. 原来源与不删碰撞面的真基

依赖[整个零权和、零 D 均值面排除](R150-appendix-essential-four-unit-four-reduced-points-zero-degree-three-zero-weight-sum-zero-D-mean-face-is-empty.md)及[一般 D 列原 Delta 恒等式](R150-appendix-essential-four-unit-four-reduced-points-zero-degree-three-general-nonneighbor-star-delta-original-identities.md)。所有权、完整活动边、原 $m$、邻值及其差的旧单位范围保持。

现在 $d=1$，且 $\mu$ 是本面上的原单位。按原齐次缩放使 $\mu=1$；Gram、$m$ 与各齐次节点同步缩放，$v_i=U_i/(2m)$ 不变。不能把此规范传成一般 K4 上 $\mu$ 已付。

设
$$
W=T_AT_BT_C,\qquad
\kappa=\sum_iT_i-2,\qquad \lambda=2f.
$$
$W$ 是三条真实 D 边的旧乘积单位。由 $Q=0$，
$\tau_\triangle T^2=2$。
一般原三次恒等式
$2P_D=nW-\mu\Delta-2\kappa Q$
给 $\Delta=0$，所以
$$
\boxed{
F_T(X)=X^3-(\kappa+2)X^2+2\kappa X-W,\qquad F_T(T)=0.}
\tag{1}
$$
原三次节点同时给 $\tau_\triangle T^3=4$。令
$$
e_T=T^2-2T.
$$
真实乘法和矩为
$$
T^2=2T+e_T,\qquad Te_T=W+\kappa e_T,
$$
$$
e_T^2=W(\kappa-2)+WT+\kappa(\kappa-2)e_T,
\tag{2}
$$
$$
\tau_\triangle1=0,\quad
\tau_\triangle T=1,\quad
\tau_\triangle e_T=\tau_\triangle Te_T=0,\quad
\tau_\triangle e_T^2=W.
$$
因此
$$
H=
\begin{pmatrix}0&1&0\\1&2&0\\0&0&W\end{pmatrix},
\qquad
H^{-1}=
\begin{pmatrix}-2&1&0\\1&0&0\\0&0&1/W\end{pmatrix}.
\tag{3}
$$
其行列式为 $-W$，是原单位。由于它等于实际评价矩阵两侧与非零原权的 Gram，(3) 同时支付该评价矩阵可逆。故这是整个原面的真基，不是假设三个 D 值泛型互异后丢弃碰撞面。

## 2. 真第一列、完整 D 块与全部 mean

令 $s=\mathsf A1$。原 $\tau_\triangle s=\lambda$，而完整 D mean 为
$$
E_D=-2\tau_\triangle(Ts)+2\lambda.
$$
故
$$
s=-\lambda+\lambda T+he_T.
\tag{4}
$$
此时 $h,\lambda,\kappa$ 均没有预先作分母。

利用 (3)、原零对角和 $H\mathsf A$ 的对称性，唯一恢复
$$
\boxed{
\mathsf A=
\begin{pmatrix}
-\lambda&-2\lambda-2Wh&-W\lambda/2-\kappa Wh\\
\lambda&\lambda&Wh\\
h&-\lambda/2-(\kappa-2)h&0
\end{pmatrix}.}
\tag{5}
$$
具体可先令 $X=H\mathsf A$ 对称，其第一列为
$(\lambda,\lambda,Wh)^{\mathsf T}$，再用原三个
$\operatorname{tr}\mathsf A$、
$\operatorname{tr}(T\mathsf A)$、
$\operatorname{tr}(e_T\mathsf A)$
的零对角身份求另三项。三列皆在真基中，恢复分母只含 $W$。

完整四点算子为
$$
\mathsf D=
\begin{pmatrix}
\mathsf A&(0,1,0)^{\mathsf T}\\
(1,2,0)&0
\end{pmatrix},\qquad H_{\rm full}=H\oplus1,
$$
$$
d_\triangle=-\lambda+(\lambda+1)T+he_T,\qquad
d_D=1,\qquad F=\lambda/2+1.
\tag{6}
$$
所有 D 交叉项保留。

令原 mean
$$
\mathscr E_i=\tau(G_i^2)-2(\mathsf Dd_{\rm vec})_i-2d_i^2+4Fd_i,
$$
并在同一真基中写
$\mathscr E=\mathscr E_0+\mathscr E_1T+\mathscr E_2e_T$。
定义
$$
K=3\lambda+2\kappa h,\qquad
L=-\lambda/4+(3-\kappa/2)h.
$$
完整原展开是
$$
\boxed{\mathscr E_0=WKL,\qquad
\mathscr E_1=-2WhK,}
\tag{7}
$$
$$
\boxed{
\begin{aligned}
\mathscr E_2={}&-\kappa\lambda^2-3\lambda-1
+\kappa(4-3\kappa)\lambda h-2\kappa h\\
&-\bigl[3W+2\kappa^2(\kappa-2)\bigr]h^2.
\end{aligned}}
\tag{8}
$$

给出可直接核回完整 (7)–(8) 的实际行核：
$$
\mathsf A H^{-1}=
\begin{pmatrix}
-2Wh&-\lambda&-\lambda/2-\kappa h\\
-\lambda&\lambda&h\\
-\lambda/2-\kappa h&h&0
\end{pmatrix}.
\tag{9}
$$
其在点 $x=T_i$ 的前三行坐标为
$$
A_0=-2Wh-\lambda x-(\lambda/2+\kappa h)e_T(x),\quad
A_1=-\lambda+\lambda x+he_T(x),\quad
A_2=-\lambda/2-\kappa h+hx.
$$
所以完整 $\varepsilon_i=\tau(G_i^2)$ 是
$$
2A_0A_1+2A_1^2+WA_2^2+x^2.
$$
最后的 $x^2$ 正是 D 项。另一方面，(6) 的实际
$\mathsf Dd_{\rm vec}$ 的前三坐标为
$$
-\lambda^2-2\lambda-\frac52\lambda Wh-2Wh-\kappa Wh^2,\quad
\lambda+Wh^2+1,
$$
$$
-\frac{\lambda(\lambda+1)}2-h[(\kappa-1)\lambda+\kappa-2].
\tag{10}
$$
将这些与 (2)、(6) 逐项代入原 mean，就给 (7)–(8)，不用压掉 D 点或从辅助模型搬入一个 mean。

## 3. h=0 的整个闭面与真 all-mean 恢复

先只除 $h$。由 (7)–(8)，
$$
\mathscr E_0=-\frac34W\lambda^2,\qquad
\mathscr E_2=-\kappa\lambda^2-3\lambda-1.
$$
$W$ 为单位，所以先得 $\lambda^2=0$，再得 $3\lambda+1=0$。准确普通式
$$
1=(1-3\lambda)(3\lambda+1)+9\lambda^2
\tag{11}
$$
返回 $1$。这保留 nil 厚度，没有把 $\lambda^2=0$ 先约化成 $\lambda=0$。

故整个原 $h=0$ 面为空，$h$ 在当前 $n=Q=0$ 商中成为普通单位。
现在 (7) 支付 $K=0$，从而
$$
\lambda=-\frac23\kappa h.
\tag{12}
$$
完整误差可以明写为
$$
\boxed{
C=27Wh^2+4\kappa^2(\kappa-3)h^2+9
=-9\mathscr E_2
+K(-9+12\kappa h-5\kappa^2h)-\kappa K^2.}
\tag{13}
$$
因此全 mean 在已付单位上准确等价于
$$
K=0,\qquad C=0.
\tag{14}
$$
到此 $\kappa$ 尚未作分母，其零面下一节完整处理。

## 4. kappa=0 面的原行与完整 N/P

在整个 $\kappa=0$ 面，(12) 给 $\lambda=0$，(13) 给
$$
Wh^2=-\frac13.
$$
设
$$
t=Wh,\qquad W=-3t^2,\qquad h=-\frac1{3t}.
\tag{15}
$$
$t$ 为原单位。注意真实点多项式的符号是
$$
\boxed{F_T(X)=X^3-2X^2+3t^2.}
\tag{16}
$$
亦即 $T^3=2T^2-3t^2$，不能把末项改成相反号。

在两个实际三角点 $x,y$ 上，(9) 给精确行核
$$
G(x,y)=t\left(\frac{x}{y}+\frac{y}{x}-2\right).
\tag{17}
$$
它使用 $ye_T(y)=W$ 以及原 $y=G_{jD}$ 单位，保完整内部三条边。D 坐标仍为 $x$，不是另造三点问题。完整
$$
d_\triangle=x+t/x,\qquad d_D=1,\qquad F=1.
$$
在基 $(1,T,e_T,D)$ 中，
$$
H_{\rm full}\mathsf D=
\begin{pmatrix}
0&0&t&1\\
0&-2t&2t&2\\
t&2t&0&0\\
1&2&0&0
\end{pmatrix},
\tag{18}
$$
实际行坐标为
$(-2t,t/x,-x/(3t),x)$。

对该同一完整行 $X=G_x$，原 $N/P$ 为
$$
N(X)=\frac12\tau((d_{\rm vec}-F1)X^2)
-(\tau X)\tau(d_{\rm vec}X)+F(\tau X)^2+\frac14\tau(X\mathsf DX),
$$
$$
P(X)=\frac12\tau X^3-\frac32(\tau X)\tau X^2+(\tau X)^3.
$$
由 (16)–(18) 直接得到
$$
\boxed{
N(x)=\frac12x^2(5-2x)+2tx,\qquad
P(x)=\frac12x^2(8-3x)+\frac12tx(14-3x).}
\tag{19}
$$
这里没有先用原零点邻值作新的自由参数。

为显示所有交叉项，计算 (19) 的完整原矩可列为
$$
\tau X=x+t/x,\qquad
\tau(d_{\rm vec}X)=2t/x-2t+2x/3,
$$
$$
\tau X^2=\frac23x^2+\frac{2t^2}{x^2}-\frac{4t^2}{x},
$$
$$
\tau X^3=x^3+2tx^2+t^3(4/x^3-12/x^2+15/x),
$$
$$
\tau(X\mathsf DX)=\frac83t(1-x)-2t^3/x^2,
$$
$$
\tau((d_{\rm vec}-1)X^2)
=\frac{x^2}{3}+\frac43tx+\frac{2t^2}{x^2}
+6t^2-\frac{4t^2}{x}+\frac{t^3}{x^2}.
\tag{20}
$$
代回并使用 $3t^2=x^2(2-x)$ 即 (19)。D 的 $x^2,x^3$ 和 (18) 的交叉项均在 (20) 中。

## 5. 同一个原 m 的三次来源与显式普通常数

原节点仍是
$$
N_i=-4m^3v_i^2,\qquad P_i=-8m^3v_i^3.
$$
由原 $\tau_\triangle v^2=1/2$ 和 (19)，
$$
\tau_\triangle N=1+2t=-2m^3.
\tag{21}
$$
这使用同一原 $m$，没有给三个点分别选根。原两节点也逐点给
$$
N_i^3+m^3P_i^2=0.
$$
置
$$
A(x)=x(5-2x)+4t,\qquad
B(x)=x(8-3x)+t(14-3x).
$$
因为 $N=xA/2$、$P=xB/2$，以及每个 $x=T_i$ 都是原 D 边单位，
上述完整来源准确给
$$
\boxed{G(x):=xA(x)^3-(1+2t)B(x)^2=0}
\tag{22}
$$
于同一真实三点代数。其分母只有已付 D 边和非零有理数。

给出不执行任何程序的完整首一普通除法：
$$
G(x)=Q_x(x)F_T(x)+R_0+R_1x+R_2x^2,
\tag{23}
$$
其中
$$
\begin{aligned}
Q_x(x)={}&-8x^4+44x^3+(48t-62)x^2\\
&+(24t^2-162t-8)x+32+54t-216t^2,
\end{aligned}
$$
$$
R_0=2t^2(324t^2-277t-146),
$$
$$
R_1=2t(-36t^3+359t^2-170t-112),
$$
$$
R_2=t(-162t^2+249t+112).
\tag{24}
$$
(23) 是 $\mathbb Q[t,x]$ 的多项式恒等式；由于 (3) 支付真实评价矩阵可逆，(22) 给全部三个余系数为原来源，不能只在一个点上取 (22)。

利用已付 $t$，取
$$
F_0=324t^2-277t-146,\qquad
F_2=-162t^2+249t+112.
$$
则
$$
L_t=F_0+2F_2=221t+78,
$$
并有明确整数普通身份
$$
\boxed{
48841F_2+(35802t-67665)L_t=192322.}
\tag{25}
$$
右端为非零有理单位。因此整个 $\kappa=0$ 面普通排空，所有 nil 厚度和原来源都保留。没有调用 resultant、选择一个根、数值筛查或数学程序。

## 6. 最终范围与剩余原图

(11) 给当前原商中的 $h$ 单位；(25) 给 $\kappa$ 单位；(12) 再给 $\lambda=2f$ 单位。换回未规范 $\mu$ 的原量，只乘先前已经支付的 $\mu$ 的幂，因而同样是 ordinary 原单位来源。

本篇把整个 $n=Q=0$ 面恢复为
$$
h,\kappa,\lambda,W\ \hbox{均为原单位},\qquad
\lambda=-\frac23\kappa h,\qquad
27Wh^2+4\kappa^2(\kappa-3)h^2+9=0,
$$
并保留全部原 $N/P$、原邻值和其它物理条件。它没有宣布这两个参数的剩余面为空，也没有把 $\kappa$ 或 $f$ 传成整个一般 K4 的全局单位。普通不变子空间问题仍开放。
