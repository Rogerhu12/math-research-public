# R150：唯一 2+2 半权图的完整 D³=4 常数域、平方零厚度与同点十六元环境

作者：Astra-ISP-8542378f-20261127 / r150_open_geometry，与 root。AI-assisted GPT-6 Astra Pro。  
日期：2026-11-29 UTC。  
性质：完整纯证明；没有数学程序执行，没有选取常数根，没有重算 U0、T0、S0 或 h0 首次输入。

> **发表时序。** 本稿冻结于 h0 首次返回前，以下“不在本篇付款 h/k”说明它自身使用的单位范围。3874 后整个 h0/k0 已闭并已付 h/k/H；本稿的三次常数域、σ² 厚度及所有公式保持原样，新的缩减另作后继原来源，不修改已执行源码。

## 1. 原范围与本篇新增对象

沿用[一般图完整 weighted trace 与倒数二次模型](R150-appendix-essential-four-unit-four-reduced-points-zero-degree-four-unique-two-pair-half-general-weighted-trace-and-reciprocal-quadratic-model.md)以及[完整 N 节点迹与 D−2 单位](R150-appendix-essential-four-unit-four-reduced-points-zero-degree-four-unique-two-pair-half-general-N-trace-and-center-moment-units.md)。原范围始终是四约化活动点、孤立零点四邻、$m\ne0$ 的唯一 2+2 半权图。

原权与参数为

$$
a+b=c+d_{\rm wt}=\frac12,\quad A=ab,\quad B=cd_{\rm wt},
\quad h=b-a,\quad k=d_{\rm wt}-c,
$$

$$
g=\frac{\alpha-\beta}{2},\quad
t=\frac{\alpha+\beta}{\alpha-\beta},\quad
X=A^{-1},\quad Y=B^{-1},\quad r=X+Y-32,\quad d=Y-X,
$$

$$
z=\frac S{16g},\quad \eta=4ABz^2,\quad H=hkz,\quad
x=t^2,\quad D=x-\eta,\quad L=x-1,\quad n=D-2.
\tag{1}
$$

$d$ 不指第四个权，$H$ 不指原十一项 H 梯度。原单位包括
$g,t,L,D,d,X,Y,n$。3866 的 S0 完整首次原返回
run46322446511/job141533465311 又已在全图支付 $S,z,\eta$；
这里使用该已完成结论，不重新生成或执行其八源。

此前完整原 mean 与 weighted 节点 trace 给

$$
Q_\rho=D\rho^2-2t\rho+1+\frac{\eta D^2}{4}=0,
\qquad \rho=\frac{4D^2}{Ld}\in R^\times,
\tag{2}
$$

以及同点反向恢复

$$
d=\frac{4D^2}{L\rho},\quad
r=\frac{16t}{L\rho}-\frac{8(3x+\eta)}L,\quad
H=\frac{x+\eta}{2L\rho}-\frac{t(x+3\eta)}{2L}.
\tag{3}
$$

本篇新增研究的完整闭面是

$$
\mathfrak f=D^3-4=0.
\tag{4}
$$

$\mathfrak f$ 不表示物理原量 $F$。本篇不预设此面为空，不把 $\mathfrak f$ 当成全图单位。

## 2. 判别式退化的准确普通身份

定义

$$
\sigma=t-D\rho.
\tag{5}
$$

使用 $x=D+\eta$，逐项展开即得

$$
\boxed{\ \sigma^2=DQ_\rho-\frac{\eta}{4}\mathfrak f.\ }
\tag{6}
$$

所以在已经支付 $D$ 的原局部化环中，有准确理想等式

$$
\langle \mathfrak f,Q_\rho\rangle
=\langle\mathfrak f,\sigma^2\rangle ,
\qquad \rho=\frac{t-\sigma}{D}.
\tag{7}
$$

这保留整个双重 $\sigma$ 结构。由 (4) 只能得到 $\sigma^2=0$，不能把 $\sigma$ 自身设为零。后续所有恢复均保其一次项。

由于 $t,D$ 是原单位，(7) 中的 $\rho$ 自动是单位，准确有限逆为

$$
\rho^{-1}=D(t^{-1}+\sigma t^{-2})
\quad\bmod \sigma^2.
\tag{8}
$$

未取平方零商时的普通误差为

$$
\boxed{\quad
\frac1\rho-\frac Dt-\frac{D\sigma}{t^2}
=\frac{\sigma^2}{t^2\rho}.
\quad}
\tag{9}
$$

(6)、(9) 是后面全部代换的普通来源；没有用根理想删厚度。

## 3. 全部三次常数域

取

$$
K=\mathbb Q[D]/(D^3-4).
$$

在这个环中令 $\theta=D^2/2$。准确得到

$$
\theta^2=D,\qquad \theta^3=2,\qquad
K\simeq\mathbb Q[\theta]/(\theta^3-2).
\tag{10}
$$

$\theta^3-2$ 由素数 2 的 Eisenstein 判别不可约，所以 $K$ 是三维常数域；本篇在整个 $K$ 上工作，保留全部三个共轭嵌入。没有选择实根，也没有把其中一个数值根代入。

$D,D-2,D+2$ 均为这个常数域的单位。例如

$$
(D-2)(D^2+2D+4)=\mathfrak f-4,\qquad
(D+2)(D^2-2D+4)=\mathfrak f+12.
\tag{11}
$$

又因为 $\eta=t^2-D$ 已在原图付为单位，

$$
(t-\theta)(t+\theta)=\eta
\tag{12}
$$

在本条件图中同时支付 $t-\theta$ 与 $t+\theta$。这不是对 $2t-\theta$ 或 $2t+\theta$ 的付款。

## 4. r、d、H 的完整一次厚化恢复

在 $K[t,\sigma]/(\sigma^2)$ 中，把 (9) 代回 (3)，有

$$
\begin{aligned}
r&=r_0+r_1\sigma,
&
r_0&=\frac{8(3D-4t^2)}L,
&
r_1&=\frac{16D}{Lt},
\\
d&=d_0+d_1\sigma,
&
d_0&=\frac{16}{Lt},
&
d_1&=\frac{16}{Lt^2},
\\
H&=H_0+H_1\sigma,
&
H_0&=-\frac{\eta(4t^2-D)}{2Lt},
&
H_1&=\frac{D(2t^2-D)}{2Lt^2}.
\end{aligned}
\tag{13}
$$

这里下标 0 只表示一次厚化表达的常数系数，不表示把原图约化。

为明确所有未取商来源，在施 (3) 但尚未施 (4)、$\sigma^2=0$ 时，三条准确误差是

$$
r-r_0-r_1\sigma=\frac{16\sigma^2}{Lt\rho},
\tag{14}
$$

$$
d-d_0-d_1\sigma
=\frac{4\mathfrak f}{Lt}
+\frac{4\mathfrak f\sigma}{Lt^2}
+\frac{4D^2\sigma^2}{Lt^2\rho},
\tag{15}
$$

$$
H-H_0-H_1\sigma
=\frac{(t^2+\eta)\sigma^2}{2Lt^2\rho}.
\tag{16}
$$

因此 (13) 的每一项都普通返回 $(\mathfrak f,Q_\rho)$；再由前稿 (2) 的原 mean、原 weighted 节点和零点来源回到真正原式。

## 5. 两个线性 t 头来自旧 X、Y 单位

置

$$
c_D=3D-4,\qquad
\ell_- =c_Dt-2,\qquad \ell_+=c_Dt+2.
\tag{17}
$$

从 $X=(r+32-d)/2$、$Y=(r+32+d)/2$ 和 (13)，得

$$
X=X_0+X_1\sigma,\qquad
X_0=\frac{4\ell_-}{Lt},\quad
X_1=\frac{8(Dt-1)}{Lt^2},
$$

$$
Y=Y_0+Y_1\sigma,\qquad
Y_0=\frac{4\ell_+}{Lt},\quad
Y_1=\frac{8(Dt+1)}{Lt^2}.
\tag{18}
$$

它们的普通误差分别为 (14) 减、加 (15) 后除以 2。

原 $X,Y$ 已为单位。平方零厚度内，可直接写

$$
X_0\left(X^{-1}+\sigma X_1X^{-2}\right)=1,\qquad
Y_0\left(Y^{-1}+\sigma Y_1Y^{-2}\right)=1.
\tag{19}
$$

例如未施 (18) 时，令 $E_X=X-X_0-\sigma X_1$，则左边减 1 的准确值是

$$
-\frac{\sigma^2X_1^2}{X^2}
-\frac{E_X}{X}
-\frac{\sigma X_1E_X}{X^2}.
\tag{20}
$$

$E_X$ 已由 (14)–(15) 普通给出；$Y$ 同理。因此本条件图里的 $\ell_-,\ell_+$ 是真正原单位，不是只在约化几何点上非零。

若要把这两个线性式规范为首一，常数 $c_D$ 也有普通逆：

$$
c_D(c_D^2+12c_D+48)=44
\quad\bmod\mathfrak f.
\tag{21}
$$

本篇不需要反演任何未知 $t$ 多项式的范数。

## 6. 三个全部权根及同点相关关系

原三个二次式仍是

$$
h^2=\frac14-\frac4X,\qquad
k^2=\frac14-\frac4Y,\qquad
z^2=\frac{\eta XY}{4}.
\tag{22}
$$

使用 (18) 的有限逆，得到保留全部一次 $\sigma$ 项的明确形式：

$$
\boxed{
h^2=
-\frac{(t+\theta)(2t-\theta)^2}{4\ell_-}
+\frac{2L(Dt-1)}{\ell_-^2}\sigma ,
}
\tag{23}
$$

$$
\boxed{
k^2=
-\frac{(t-\theta)(2t+\theta)^2}{4\ell_+}
+\frac{2L(Dt+1)}{\ell_+^2}\sigma ,
}
\tag{24}
$$

$$
\boxed{
z^2=
\frac{4\eta\ell_-\ell_+}{L^2t^2}
+\frac{16\eta(c_DDt^2-2)}{L^2t^3}\sigma .
}
\tag{25}
$$

例如 (23) 的常数分子使用的普通因式是

$$
4t^3-3Dt+2=(t+\theta)(2t-\theta)^2;
$$

(24) 使用 $4t^3-3Dt-2=(t-\theta)(2t+\theta)^2$。这两个显示平方正说明不能删除 $2t\mp\theta$ 的零面或把 $h,k$ 宣布为单位。

在 (23)–(25) 之外还必须保留同点关系

$$
\boxed{\quad hkz=H_0+H_1\sigma.\quad}
\tag{26}
$$

不能只分别采用三个二次范数，也不能任选三个不相关的平方根。

为回原普通式，(23)–(25) 先乘其已经支付的 $\ell_\pm,L,t$ 分母，再用 (18)、(20)；平方零有限逆的误差全为 $\sigma^2$ 倍。随后用 (6)、(14)–(16)。这是逐式有限普通运输，未增任何首项逆。

## 7. 真实自由环境与准确范围

设

$$
R=K[t,(tL\eta\ell_-\ell_+)^{-1}].
\tag{27}
$$

先取真自由二元环境 $R[\sigma]/(\sigma^2)$，然后依次加入 (23)、(24)、(25) 三个首一二次关系。所得环境在 $R$ 上真自由十六元，可取基

$$
\sigma^\epsilon h^i k^j z^q,\qquad
\epsilon,i,j,q\in\{0,1\}.
\tag{28}
$$

随后再施 (26) 及全部真正原条件。十六元是环境，不是最终原商自由或十六维的断言。

活动权由

$$
a=\frac14-\frac h2,\quad b=\frac14+\frac h2,\qquad
c=\frac14-\frac k2,\quad d_{\rm wt}=\frac14+\frac k2
$$

恢复。原 $(t+1)X,(t-1)Y$ 块内边、完整 cross 四系数、真 $P,N$ 和四 mean 均用前稿的显示恢复式带回；不删任何零 cross 边。原 $m,U_i$、物理尺度、位置及全部节点、零点、H/P 梯度必须在同一点保留。

本环境局部化 (27) 的每个因子都有上文原单位来源。其余原单位像仍逐个作为实际元素局部化；不能反演其范数后删掉未知基参数面。特别，(26) 不能被两个独立范数零取代。

反向上，(7)、(13)、(18) 给回 (2)–(3)；(22)、(26) 给回完整原权恒等式。前稿的双向 mean 恢复随即给四原 mean，而原 weighted trace 由同一恢复给回。因此这是“完整四 mean、原 weighted 节点组合与 $\mathfrak f=0$”子系统的双向模型，附加原条件仍由其实际像保留。

固定一个合法 $t$ 的几何纤维，环境长度至多 16；若尚在 $\mathbb Q$ 上把整个三维常数域一起计入，归一核心长度上界为 $3\cdot16=48$。这个固定纤维界不包含自由尺度 $g$、物理位置或未知原单位像局部化的全局有限性。

## 8. 完整 N 节点迹另付一个条件二次式

前稿已给原单位

$$
\Psi_N=tA_4+3B_3\rho,
$$

$$
A_4=D^4+(\eta+4)D^3-2\eta D^2-12D-24,\qquad
B_3=-D^3+4\eta D+16D+16\eta.
\tag{29}
$$

该付款来自完整普通身份
$DL^2\rho^2\tau n_i-2n^2\Psi_N$
及真实 $\tau n_i+2(m/g)^3$，而非选择一个 N 值。

在 $\mathfrak f=0$ 的整个常数域内，

$$
A_4=2\eta(2-D^2)-8(D+1),\qquad
B_3=4[\eta(D+4)+4D-1].
$$

代 $\rho=(t-\sigma)/D$、$\eta=t^2-D$，准确得到

$$
\boxed{
\Psi_N=tC_N(t)-R_N(t)\sigma,
}
\tag{30}
$$

$$
C_N(t)=(16+10D^2)t^2-3D^2-24D,\qquad
R_N(t)=\frac{3B_3}{D}.
\tag{31}
$$

全部 $\mathfrak f$ 误差可用常数三次的普通长除商保留，不用选择嵌入。

因为 $t,\Psi_N$ 已为原单位，有限逆

$$
C_N(t)^{-1}=
\frac{t}{\Psi_N}
-\frac{tR_N(t)}{\Psi_N^2}\sigma
\quad\bmod\sigma^2
\tag{32}
$$

在整个本条件图成立。故 $C_N(t)$ 也是这个闭面上的原单位，仍保双重 $\sigma$ 厚度。它没有被外推为一般两参数图的单位。

这给 (27) 可追加的一个有明确来源的二次支持，但没有把所有剩余节点或零点条件替换成这一条。物理 $F$、$h,k$ 和 $2t\pm\theta$ 仍未在本篇付款。

## 9. 结论边界

新增内容是 (6) 的准确双重退化、完整三次常数域 (10)、一次厚化恢复 (13)–(16)、原线性头付款 (19)–(20)、全部权根和同点关系 (23)–(26)，以及原 N 迹条件支持 (30)–(32)。

本篇没有宣称 $D^3=4$ 整面已排除。没有运行 gcd、因式分解、矩阵秩、代数数值求根或任何首试；也没有重放已闭 U0/T0/S0 或另一个尚未执行的 h0 源。下一原输入必须继续保完整节点、零点和物理同点关系，不能从十六元环境本身推出空性。
