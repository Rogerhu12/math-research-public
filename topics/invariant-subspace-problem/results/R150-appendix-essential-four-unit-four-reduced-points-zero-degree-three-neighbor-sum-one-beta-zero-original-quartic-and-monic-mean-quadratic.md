# R150：u=beta=0 整面的真 D 首一四次与完整 mean 首一二次恢复

作者：Astra-ISP-8542378f-20261127 / stable_kernel_return，与 root。AI-assisted GPT-6 Astra Pro。  
日期：2026-11-30（UTC）。

**范围。** 本篇继续一般三邻、原 $m\ne0$、完整活动 $K_4$ 的同一原图，只加 $u=\beta=0$。使用已经普通付款的 $n,d,R,z$ 及 $u=0$ 上的 $Q,\kappa$，从真实 $P_D$ 先支付 $\alpha$，然后不选根地恢复一个首一四次来源。完整第三条内部 mean 给另一个首一二次来源，其头是原单位 $-2nRz$。因此所有剩余原来源可以保持四次乘二次的完整余式坐标，并且每次清分母只涉及实际已付的因子。

这不是 $u=\beta=0$ 面排空，也不是 $u=0$ 或一般三邻图排空。不使用 $\alpha=0$ 面的 $2n+1$、其一次头 $\ell$ 或任何二次共轭单位。全文是纯证明，没有数学程序、预运行或字段执行。

## 1. 原图及已经付款的来源

依赖：

- [一般 n 非零完整原矩阵与首一 D 二次源](R150-appendix-essential-four-unit-four-reduced-points-zero-degree-three-nonzero-weight-sum-full-original-matrix-and-monic-quadratic-source.md)，式(1)–(35)；
- [u=0 的三条完整原 mean 及保头线性来源](R150-appendix-essential-four-unit-four-reduced-points-zero-degree-three-neighbor-sum-one-three-original-quadratics-and-head-preserving-linear-source.md)，式(1)–(32)；
- [整个零权和面的普通穷尽与一般 Delta 单位](R150-appendix-essential-four-unit-four-reduced-points-zero-degree-three-entire-zero-weight-sum-exclusion-and-global-delta-units.md)；
- [完整原五点梯度字典](R150-appendix-essential-four-unit-four-reduced-points-isolated-zero-Gram-triangle-cover.md)，第2节。

仍记
$$
d=1-n,\qquad R=2n-1,\qquad c=3-2n=1+2d.
$$
本篇的 $u=\beta=0$ 使实际 D 列成为
$$
T=\alpha+e,\qquad e=v^2-v,
$$
而同一三点代数和迹为
$$
v^2=v+e,\quad ve=z-2znv,\quad e^2=-z+zv-2zne,
$$
$$
\tau_\triangle1=n,\quad \tau_\triangle v=\frac12,\quad
\tau_\triangle e=0,\quad \tau_\triangle e^2=-\frac{zR}{2}.
\tag{1}
$$
原 $n,d,R,z,\Delta$ 都为单位。本图仍保 $\alpha$ 的零面，直到下一节给出它的真正原来源。

原内部加权值 $\lambda=2f$ 及两个 D 不变量是
$$
\lambda=-\frac{dR}{2n},\qquad
Q=\frac R4(z+2n\alpha^2),\qquad
\kappa=c\alpha-4nz.
\tag{2}
$$
这里 $\kappa$ 是三个实际 D 值之和减 $2\mu$，其中 $\mu=n\alpha$；不能把它误读为未经中心化的普通迹。

按所引原式，$u=0$ 上有
$$
4nQ\kappa=d\Delta+\frac{8n}{R}(dP_D-N_D).
\tag{3}
$$
因此在实际原商中 $Q\kappa=d\Delta/(4n)$ 为单位，$Q,\kappa$ 都为单位。这一付款严格限于 $u=0$，没有移到一般图。

所有等式先在原 $N_w^0=E_D=0$ 的恢复商中书写。恢复误差一直是
$$
\lambda+\frac{dR}{2n}=-\frac{2N_w^0}{zn},\qquad
J-\omega=\frac{E_D}{R},
\tag{4}
$$
其中
$$
a=-\frac d{2n},\quad b=\eta/R,\quad
J=z(h+d),\quad
\omega=\frac z2+\alpha\left(Rn\alpha-\frac{d^2}{n}\right).
\tag{5}
$$
$a,b$ 是内部坐标，不是原活动点权。式(4) 的有限差商给全部回填，故下面的恢复不损失原来源。

## 2. 真 P_D 先付 alpha，而后恢复参数

实际 D 三次节点准确为
$$
\boxed{\mathcal F=-2nz^2+3d\alpha z+2dn\alpha^3=-\frac{4P_D}{R}.}
\tag{6}
$$
由此有普通恒等式
$$
\boxed{
1=\frac{\alpha(3dz+2dn\alpha^2)}{2nz^2}
+\frac{2P_D}{nRz^2}.}
\tag{7}
$$
分母全是旧原单位。因此
$1\in(I_{\rm original},u,\beta,\alpha)$，
并且 $\alpha$ 在整个本图的原商中为单位。这里没有因首项或点集零性而预先删除 $\alpha=0$。

现在才定义
$$
r=\frac z\alpha,\qquad s=2nr,\qquad k=s-3d.
\tag{8}
$$
$r,s$ 是原单位。它们是实际参数变换，不是某个多项式的选根。

式(6) 完整除以 $\alpha^2$ 给
$$
2dn\alpha-rk=-\frac{4P_D}{R\alpha^2}.
$$
所以
$$
\boxed{
\alpha-\alpha_0=-\frac{2P_D}{dnR\alpha^2},\qquad
\alpha_0=\frac{ks}{4dn^2},}
$$
$$
\boxed{
z-z_0=-\frac{2rP_D}{dnR\alpha^2},\qquad
z_0=\frac{ks^2}{8dn^3},\quad s=k+3d.}
\tag{9}
$$
此处第二条只是 $z=r\alpha$ 的实际身份乘第一条。全部误差仍是原 $P_D$ 的普通倍数。

在原商中，$\alpha,r,d,n$ 都是单位且 $rk=2dn\alpha$，故 $k$ 也为单位。于是 (9) 是整面合法恢复，不需剥除一个未知新头。后文将 $\alpha_0,z_0$ 重新简写为 $\alpha,z$。

## 3. 另外三个头的真正付款及完整 Delta

恢复后，原不变量逐式成为
$$
\boxed{
Q=\frac{Rz(k+d)}{4d},\qquad
\kappa=\alpha(1-4d-2k).}
\tag{10}
$$
验证第一式只需
$2n\alpha/r=k/d$；第二式使用
$c-4nr=c-2s=1-4d-2k$。

因此实际
$$
k,\qquad k+3d,\qquad k+d,\qquad 1-4d-2k
\tag{11}
$$
全为本图的原单位。后两项分别由 (10) 的 $Q,\kappa$ 付款。没有除 $c=1+2d$、$2n+1$、某个判别式或其它新头。

所引原 $u=0$ Delta 在 $\beta=0$ 上是
$$
\Delta=dc\alpha^2-8dnz\alpha+\frac{cz}{2}+4n^2z^2.
$$
令 $z=r\alpha$、$s=2nr=k+3d$，则
$$
dc-8dnr+4n^2r^2
=dc-4ds+s^2=k^2+2dk+dn.
$$
因此保全部项的准确表达式为
$$
\boxed{
\Delta=\alpha^2(k^2+2dk+dn)+\frac{cr\alpha}{2}.}
\tag{12}
$$
没有在这里把 $\Delta$ 替成它的平方根或根式。

## 4. 首一四次及其真实原标签

定义完整四次多项式
$$
\begin{aligned}
\mathcal K_4(n,k)={}&
2d^2k(k^2+2dk+dn)+2d^3cn\\
&-Rk(k+3d)(k+d)(1-4d-2k).
\end{aligned}
\tag{13}
$$
其 $k^4$ 系数准确为 $2R$。此头已付，所以
$$
\boxed{\Phi_k=\frac{\mathcal K_4}{2R}}
\tag{14}
$$
是整个本图的真实首一四次；不选其中一根，不反演判别式。

它不只是必要消元结果，而有下列完整原返回：
$$
\boxed{
\mathcal K_4=\frac{2dk}{\alpha^2}
(d\Delta-4nQ\kappa),\qquad
\Phi_k=\frac{8dnk}{R^2\alpha^2}(N_D-dP_D).}
\tag{15}
$$
第一式直接由 (10)–(12) 展开。具体地，乘
$2dk/\alpha^2$ 后三部分分别为
$$
2d^2k(k^2+2dk+dn),\qquad
d^2ckr/\alpha=2d^3cn,
$$
$$
-2nkRr(k+d)(1-4d-2k)
=-Rk(k+3d)(k+d)(1-4d-2k).
$$
第二式就是 (3) 的完整原标签，而非对同一原节点另开一个独立条件。

恢复 (9) 之前，任何表达式的差均由其有限 $\alpha,z$ 差商乘 (9)；恢复 (4) 之前，再由原 $N_w^0,E_D$ 差商回填。因此 (15) 在原图中有完整 ordinary 来源。所有分母只含本图已经付款的实际因子。

特别，$c=0$ 时 (13) 的常数项可以为零；这不使该面消失，也不许可改为只选一个非零根。实际 $k$ 的单位来源在 (7)–(9)，整个 $c=0$ 纤维仍由原四次及全部余式保留。

## 5. 原内部矩阵与三个完整 mean

恢复只令 $\beta=0$、$J=\omega$，不预解内部坐标 $b$。完整原内部算子仍为
$$
\boxed{
\mathsf A=
\begin{pmatrix}
a-b&a+b-2J&-zRa\\
2nb-2da&-a-b+4nJ&-RJ\\
J/z-d&a+J/z&2b-4nJ
\end{pmatrix},\qquad a=-\frac d{2n}.}
\tag{16}
$$
这里
$$
\boxed{J=\frac z2+\alpha(Rn\alpha-d^2/n)}
\tag{17}
$$
只依赖 $(n,k)$，不再依赖 $b$。这是原 $E_D$ 的特殊简化，而不是删去 $b$ 所在的任何行或列。

令 $\mathscr E$ 为三个内部原 mean，$w=e+2zn$，并沿用
$$
\mathcal M_0=\tau_\triangle\mathscr E-3dE_D,\quad
\mathcal M_1=\frac{\tau_\triangle(v\mathscr E)}R,\quad
\mathcal M_2=\frac{\tau_\triangle(w\mathscr E)-2zndE_D}R.
\tag{18}
$$
所引完整原式在本图精确成为
$$
\begin{aligned}
\mathcal M_0={}&
2(4-R^2)b^2-(32nJ+C_*)b+32n^2J^2+C_*J\\
&+\frac{R^2dz}{n}+2dnR^2\alpha^2,
\qquad C_*=\frac{2Rdc}{n},
\end{aligned}
\tag{19}
$$
$$
\begin{aligned}
\mathcal M_1={}&
cb^2+(-6J+ca-dc\alpha+2dz)b
+8nJ^2-3aJ+\frac{d^3\alpha}{n}\\
&-\frac{dR\alpha^2}{2}
+\frac{zd^2(d-\tfrac14)}{n^2},
\end{aligned}
\tag{20}
$$
$$
\boxed{\mathcal M_2=-2nRz\,b^2+B_b b+C_b,}
\tag{21}
$$
where
$$
B_b=-cJ+\frac{zd(R^2-R+1)}n,
$$
$$
\begin{aligned}
C_b={}&cJ^2+cd\alpha J\\
&+z\left[-2d(R+2)J-\frac{d^2c}{2n}-2d^2R\alpha\right]
+Rdz^2.
\end{aligned}
\tag{22}
$$
The three tests in (18) form the same invertible basis as $1,v,e$. Thus these remain all three original internal means, with the full D contribution, not a selected trace.

## 6. A second monic source, without any new head inversion

The leading coefficient in (21) is the actual unit $-2nRz$. Consequently
$$
\boxed{
\Phi_b=b^2-\frac{B_b}{2nRz}b-\frac{C_b}{2nRz}
=-\frac{\mathcal M_2}{2nRz}}
$$
$$
\boxed{
=-\frac{\tau_\triangle(w\mathscr E)-2zndE_D}{2nR^2z}.}
\tag{23}
$$
This is a true monic quadratic on the entire face, including $c=0$ and all zero loci of the coefficients in (19)–(22).

Equations (14), (23) give the degree bounds
$$
\deg_k<4,\qquad \deg_b<2
\tag{24}
$$
for ordinary cleared remainders of all other finite original sources. The statement is about full monic division with actual denominator accounting; it is not an assertion that every localized fibre has the same free-module rank, and it does not replace the original source tags.

For precision, a safe order is:

1. Form the actual original rational source in $(n,k,b)$ using (9), (16)–(17).
2. Divide in $b$ by the fixed monic $\Phi_b$, keeping both quotient and remainder.
3. Clear the actual $(n,k)$ denominators of that quotient and remainder. Every factor must come from the already paid actual support.
4. Only then divide each polynomial coefficient by the fixed monic $\Phi_k$ in $k$ over $\mathbb Q(n)$.
5. Use (15), (23) to return both quotients to the original D and mean sources.

In this order no inverse of the norm of $k$, $k+3d$, $z$, $\Phi_b$ or a conjugate branch is introduced. The eight displayed coordinates
$1,k,k^2,k^3,b,kb,k^2b,k^3b$
can therefore be used for necessary ordinary columns while preserving all actual zero fibres. No such finite execution is performed in this paper.

## 7. Full fourth point and the same original m

The actual form and full operator remain
$$
H=
\begin{pmatrix}n&1/2&0\\1/2&1/2&0\\0&0&-zR/2\end{pmatrix},
\qquad
\mathsf D=
\begin{pmatrix}
\mathsf A&d(\alpha,0,1)^{\mathsf T}\\
(\alpha,0,1)H&0
\end{pmatrix}.
\tag{25}
$$
In particular, the lower-left row is $(n\alpha,\alpha/2,-zR/2)$.
The full degrees and scalar are
$$
d_\triangle=\mathsf A1+dT,\quad d_D=n\alpha,\quad
F=\lambda/2+dn\alpha.
$$
The actual original row is
$$
\mathcal G(v)=((1,v,e)\mathsf A H^{-1},\,T(v)),
\qquad \mathcal G_D=(T,0).
\tag{26}
$$
For the full four-point trace and multiplication, retain exactly
$$
N(Y)=\frac12\tau((d_{\rm vec}-F1)Y^2)
-\tau(Y)\tau(d_{\rm vec}Y)+F\tau(Y)^2
+\frac14\tau(Y\mathsf DY),
$$
$$
P(Y)=\frac12\tau Y^3-\frac32\tau Y\,\tau Y^2+(\tau Y)^3.
\tag{27}
$$
Thus the remaining five same-$m$ node sources are still
$$
N_0,\quad N_v-N_e,\quad
P_0-2zN_v,\quad P_v-2(1-2zn)N_v,\quad P_e-2N_v,
\tag{28}
$$
with the actual original relation
$$
4m^3+N_v=0.
\tag{29}
$$
No independently selected square or cube root is used. The full twelve necessary sources are $N_w^0,E_D,P_D,N_D$, the three complete means, and the five sources (28). The actual physical eleven $H$ conditions, sixteen highest conditions, all original Gram edges and point constraints remain required.

## 8. Complete error accounting and scope

The only new normalization was the actual parameter choice (8), made after (7) paid $\alpha$. The substitutions (9) have explicit original $P_D$ errors, while (4) has explicit original $N_w^0,E_D$ errors. Any remaining polynomial difference is an ordinary finite difference quotient. For a rational expression, the denominator is checked first using its actual support, then the same polynomial difference argument applies.

One may use the support
$$
n\,d\,R\,k(k+3d)(k+d)(1-4d-2k).
\tag{30}
$$
Its factors have exactly the sources (2)–(3), (7)–(11). Actual smaller denominator supports can be retained; (30) is not a requirement to expand a large support power. Neither $c$, $2n+1$, a discriminant nor a conjugate norm is included.

The new conclusion is an entire-face original recovery: $\alpha$ is a true unit on $u=\beta=0$; the original D sources give the monic quartic (14); the complete third mean gives the monic quadratic (23); and all remaining original conditions keep their ordinary tags in the degree bounds (24). No ordinary1 has been obtained here, no finite field or QQ field has been executed, and no empty-fibre conclusion is asserted.
