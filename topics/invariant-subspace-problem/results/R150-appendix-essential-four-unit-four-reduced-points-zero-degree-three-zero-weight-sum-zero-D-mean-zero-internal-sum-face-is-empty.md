# R150：一般三邻 K4 的 n、D 均值与内部边和同时为零的闭面排除

作者：Astra-ISP-8542378f-20261127 / stable_kernel_return，与 root。AI-assisted GPT-6 Astra Pro。  
日期：2026-11-29（UTC）。

**结论。** 在三邻、原 $m\ne0$、完整活动 $K_4$ 的原商中，令
$$
n=1-d,\qquad \mu=\tau_\triangle T,\qquad
f=\frac12\tau_\triangle(\mathsf A1),\qquad T_i=G_{iD}.
$$
则整个闭面 $n=\mu=f=0$ 普通排空。因而在原 $n=0$ 商上，
$$
\boxed{(\mu,f)=(1).}
$$
这是联合单位理想，不宣称 $\mu$ 或 $f$ 单独为单位，也不排除整个 $n=0$ 面。本篇为纯原恒等式证明，无数学程序执行。

## 1. 同一原点代数与新的闭面

沿用[一般 D 列的原 Delta 恒等式](R150-appendix-essential-four-unit-four-reduced-points-zero-degree-three-general-nonneighbor-star-delta-original-identities.md)和[整个仿射 D 列排除及 gamma 原单位](R150-appendix-essential-four-unit-four-reduced-points-zero-degree-three-entire-affine-nonneighbor-column-is-empty-and-quadratic-coefficient-unit.md)的原图、原理想及旧单位。

记
$$
v_i=U_i/(2m),\quad e_i=v_i^2-v_i,\quad
u=\sigma_1(v)-1,\quad z=v_Av_Bv_C,\quad R=1-2d.
$$
原权、六条活动边、三个 $v_i$、$v_i-1$、邻值差、$m,z,R$ 都有先前的普通付款。此处不预设 $n,u,f,\mu$ 为单位。

考虑整个闭面
$$
n=\mu=f=0.
\tag{1}
$$
则 $d=1,R=-1$。唯一写真实 D 列为
$$
T=\alpha+\beta v+\gamma e.
$$
因为 $\tau_\triangle1=0$、$\tau_\triangle v=1/2$、
$\tau_\triangle e=0$，有 $\mu=\beta/2$，故 $\beta=0$。
整仿射排除已付 $\gamma$，可作原齐次规范 $\gamma=1$：
$$
T=\alpha+e.
\tag{2}
$$
若只使用本闭面的局部来源，也可由 $\gamma=0$ 时的旧常数 D 列普通排除支付它；本证明不依赖把任何一般 $n$ 头反演。

同一真实三点代数成为
$$
F_3(X)=X^3-(u+1)X^2+uX-z,
$$
$$
ve=z+ue,\qquad e^2=z(u-1)+zv+(u^2-u)e.
\tag{3}
$$
原权泛函满足
$$
\tau_\triangle1=0,\quad
\tau_\triangle v=\tau_\triangle v^2=\tau_\triangle v^3=\frac12,\quad
\tau_\triangle e=\tau_\triangle ve=0,\quad
\tau_\triangle e^2=\frac z2.
\tag{4}
$$
所有等式都在同一个原商内；没有选择三个邻值的独立复根。

## 2. 原 N(w)、D mean 与 D 三次来源先恢复全部内部矩阵

令
$$
s=\mathsf A1,\qquad
\ell=\tau_\triangle(vs)-f,\qquad \eta=2\ell.
$$
在 (1) 上，原 Gram 形式与其真逆是
$$
H_0=\begin{pmatrix}0&1/2&0\\1/2&1/2&0\\0&0&z/2\end{pmatrix},
\qquad
H_0^{-1}=\begin{pmatrix}-2&2&0\\2&0&0\\0&0&2/z\end{pmatrix}.
\tag{5}
$$
因此 $s=\eta+he$。

完整原 $N(w)$ 在零点方向 $v$ 上的同源身份为
$$
4N_B(v)=u\eta+z.
\tag{6}
$$
为核对其内部矩来源，置 $X=H_0\mathsf A$，则
$X_{00}=0,X_{01}=\eta/2,X_{02}=zh/2$。
写 $M=X_{11},P=X_{22}$。原零对角给
$\operatorname{tr}\mathsf A=\operatorname{tr}(V\mathsf A)=0$，
其中 $V$ 是乘 $v$ 的矩阵。用 (5) 展开这两式即
$2\eta+2P/z=0$、
$2zh+2M+2uP/z=0$，故
$P=-z\eta$、$M=-zh+u\eta$。
再直接使用原
$$
N_B(X)=\tfrac12\tau((d_{\rm vec}-F1)X^2)
-(\tau X)\tau(d_{\rm vec}X)+F(\tau X)^2
+\tfrac14\tau(X\mathsf DX)
$$
得到：这里 $F=f+d\mu=0$、$d_D=0$，
$\tau_\triangle(v\mathsf Av)=-zh+u\eta$，
且 $\tau_\triangle(e(s+T))=z(h+1)/2$，二者合并恰为 (6)。
所以原 $N(w)=0$ 支付
$$
u\eta=-z.
\tag{7}
$$
由于 $z$ 为旧单位，$u,\eta$ 在本闭面均被普通支付为单位；不是先将 $u$ 作分母才恢复它。

D 的原 mean 和原三次节点分别为
$$
E_D=-z\left(h+\tfrac12\right),
\qquad
4P_D=z[3\alpha+u^2-u].
\tag{8}
$$
第一式用 $\tau_\triangle T^2=z/2$、
$\tau_\triangle(Ts)=zh/2$ 和原 $d_D=F=0$；
第二式用 $P_D=\tau_\triangle T^3/2$ 及
$\tau_\triangle e^3=zu(u-1)/2$。故
$$
h=-\frac12,\qquad \alpha=-\frac{u(u-1)}3.
\tag{9}
$$
这里原 $U_D=0$，所以 $P_D=0$ 是真实 D 三次节点，不是添加的辅助方程。

完整内部算子于是准确为
$$
\boxed{
\mathsf A=
\begin{pmatrix}
\eta&-\eta-z&z(1-u/2)\\
0&\eta&-z/2\\
-1/2&(1-u)/2&-2\eta
\end{pmatrix}.}
\tag{10}
$$
说明这是实际恢复而不是新自由矩阵。第一列为已付的
$s=\eta-e/2$；乘 (5) 的真逆，
$$
\mathsf A H_0^{-1}=
\begin{pmatrix}
-4\eta-2z&2\eta&2-u\\
2\eta&0&-1\\
2-u&-1&-4\eta/z
\end{pmatrix}
$$
对称。由 (3)、(7)，其核在同一点对角上的三个系数全部为零。因此它有真实原 Gram 的第一列、自伴形式及零对角。三个非零活动权下，三个内部边由 $s_i$ 唯一确定；相应线性系统行列式是非零有理数乘 $ab_{\rm wt}c$。所以 (10) 确是同一原内部矩阵，未引入任意选择的 kernel。

整个四点矩阵保留为
$$
\mathsf D=
\begin{pmatrix}
\mathsf A&(\alpha,0,1)^{\mathsf T}\\
(0,\alpha/2,z/2)&0
\end{pmatrix},
\qquad H_{\rm full}=H_0\oplus1.
\tag{11}
$$
下行恰为原泛函 $\tau_\triangle(T\,\cdot)$，没有省略 D 的交叉项。

## 3. 完整加权 mean 付出 z 与 alpha 的真实关系

原全四点 $d$ 向量为
$$
d_\triangle=(\eta+\alpha)+\frac12e,\qquad d_D=0,\qquad F=0.
\tag{12}
$$
原全 mean 的加权和满足
$$
Q_2=F^2-\frac12\tau d_{\rm vec}^2
+\frac18\operatorname{tr}\mathsf D^2=\frac18\tau E.
$$
用 (10)–(12) 得
$$
\operatorname{tr}\mathsf A^2=6\eta^2+z(u-3/2),\qquad
\operatorname{tr}\mathsf D^2=6\eta^2+z(u-1/2),
$$
$$
\tau d_{\rm vec}^2=z/8.
$$
所以完整原身份是
$$
\boxed{8Q_2=6\eta^2+z(u-1).}
\tag{13}
$$
(13) 的 $z$ 项含两次 D 交叉；只使用内部 $\mathsf A$ 会得到错误常数。

由 (7)、(13)，只除已经支付的 $u,z$，
$$
z=-\frac{u^2(u-1)}6,\qquad
\eta=\frac{u(u-1)}6,\qquad
\alpha=-2\eta.
\tag{14}
$$
因此 $u-1,\alpha$ 也在本闭面成为普通单位。
这里没有先假设 $u-1\ne0$；其付款来自 $z$ 的原单位和 (14)。
(12) 化为
$$
d_\triangle=-\eta+\frac12e.
\tag{15}
$$

## 4. 完整 v-mean：D 项不能删除

令 $M_v=\tau_\triangle(vE)$，这是三个原活动 mean 的普通线性组合。
乘 $v$ 的矩阵为
$$
V=\begin{pmatrix}0&0&z\\1&1&0\\0&1&u\end{pmatrix}.
$$
若 $\varepsilon_i=\tau(G_i^2)$，则准确使用完整原四点行有
$$
\tau_\triangle(v\varepsilon)
=\operatorname{tr}(V\mathsf A^2)+\tau_\triangle(vT^2).
\tag{16}
$$
为把全部原项明列，用 (10)、(14)、(15) 分别得
$$
\operatorname{tr}(V\mathsf A^2)
=(4u-1)\eta^2-z\eta+\frac z4(1-5u+3u^2),
$$
$$
\tau_\triangle(vT^2)=2\eta^2+\frac{uz}{2},
$$
$$
\tau_\triangle(v\mathsf Dd_{\rm vec})
=-\frac{\eta^2}{2}+\frac{z(1-u)}8,\qquad
\tau_\triangle(vd_{\rm vec}^2)=\frac{\eta^2}{2}+\frac{uz}{8}.
\tag{17}
$$
因此 $F=0$ 时的整个原 mean 为
$$
M_v=(4u+1)\eta^2-z\eta+\frac34zu(u-1).
$$
再用 $z=-u\eta$ 与 $u(u-1)=6\eta$，准确化为
$$
\boxed{M_v=\frac{\eta^2}{2}(u+2).}
\tag{18}
$$
这不是内部三点 mean，也不是仅使用二阶矩的必要参数式；(16)–(17) 保留了原 D 列对 $\varepsilon$ 的贡献。

## 5. 真实三条 D 边积直接返回普通单位

完整 K4 早已支付
$$
W_D=T_AT_BT_C=\prod_{i=A,B,C}(\alpha+v_i^2-v_i)
$$
为单位。令
$$
T(X)=X^2-X+\alpha.
$$
由 (3)、(14) 有首一多项式的准确普通除法
$$
F_3(X)=(X-u)T(X)-\alpha(X-u/2).
\tag{19}
$$
所以在同一个三点评价代数中，乘 $T$ 的行列式，也就是真实边积，满足
$$
W_D=\operatorname{Res}(F_3,T)
=\operatorname{Res}(T,F_3)
=\alpha^2T(u/2).
$$
这里次数 $3$ 与 $2$ 的交换符号为正；这是首一多项式行列式恒等式，适用于当前整个商环，不要求选根或去掉 nil 厚度。又
$$
T(u/2)=-\frac{u(u+2)}{12},
$$
故
$$
\boxed{W_D=-\frac{\alpha^2u}{12}(u+2)
=-\frac{\alpha^2u}{6\eta^2}M_v.}
\tag{20}
$$
(20) 直接在已经支付的 $u,\alpha,\eta,W_D$ 上给出
$$
1=-\frac{\alpha^2u}{6W_D\eta^2}M_v
$$
模 (6)、(8)、(13) 及闭面 (1) 的普通来源。末式每个分母的单位均已在取逆之前付款。因 $M_v$ 也是原 mean，得到
$$
\boxed{1\in\mathcal I+(n,\mu,f).}
\tag{21}
$$

逐段恢复中的代换误差分别是原 $N(w)$、$E_D$、$P_D$、加权全 mean $Q_2$ 的多项式倍数；(18) 再用一个真实 $v$-mean，(20) 用真实边积的旧单位。只在已付单位上逐次除法，故 (21) 是 ordinary 返回，不是约化点集上的矛盾。没有把某个单根值或一个未付 resultant 因子偷偷作分母。

## 6. 准确新覆盖与仍未闭范围

令 $\overline{\mathcal R}$ 为原商再除 $n$ 的商，则 (21) 正是
$$
(\mu,f)\overline{\mathcal R}=\overline{\mathcal R}.
$$
前篇原 Delta 稿已普通证明
$(\mu,Q)\overline{\mathcal R}=\overline{\mathcal R}$，
其中 $Q=\mu^2-\tau_\triangle T^2/2$。
两条联合单位可相乘，得到
$$
(\mu,fQ)\overline{\mathcal R}=\overline{\mathcal R}.
\tag{22}
$$
因此在真实 $n=\mu=0$ 闭面上，$f$ 与 $Q$ 都被支付为单位。
但这不意味着它们在整个 $n=0$ 面分别可逆，也不意味着 $n=0$ 面已空。

本篇新增的是 (21) 及其精确覆盖 (22)。仍须继续同一 $n=0$ 面的其余原 mean、原 $N/P$ 节点，或完整非仿射 K4 的其他真实来源。普通不变子空间问题没有因此完成。
