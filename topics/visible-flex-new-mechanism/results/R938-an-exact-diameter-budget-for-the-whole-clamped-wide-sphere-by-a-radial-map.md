# 对保持真实宽腰与两条完整肩的整个闭体强制直径预算

固定已验证的空间位置，即物料文件 `6fd6b36e…` 所给的空间标架 ODE 和真实腰。其腰及镜射的两侧肩 $0\le t\le t_{68}$ 位于闭原点球 $|X|\le 1.427238$。[真实原点球证书及区分的焦点读数](../notes/R938-the-certified-origin-ball-and-the-sampled-focal-radius-of-the-68-protected-wide-shoulder-rings.md)

给任何在截口以后接上的有限 $C^2$ 闭位置 $X$，以 $R_0=1.43$ 固定不动的球。任选 $R_\ast>R_0$，$d=R_\ast-R_0$，整数 $m\ge3$。在 $s\le R_0$ 定 $\psi(s)=s$。在 $s>R_0$ 定

$$

 q=(s-R_0)/d,\quad a=(1+q^m)^{-1/m},\quad \psi(s)=R_0+dqa.

$$

取 $\Phi(0)=0,\ Y=\Phi(X)=(\psi(s)/s)\,X,\ s=|X|$。这给出一个与全部原点正交变换交换、在保护开邻域等于恒等的 $C^m$ 微分同胚 $\mathbb R^3\to B(0,R_\ast)$。事实上

$$

 b=\psi'(s)=a^{m+1}>0,\quad \psi''(s)=-(m+1)q^{m-1}(1+q^m)^{-2-1/m}/d,\quad
 \psi(s)=s+O((s-R_0)^{m+1}).

$$

径函数从零严格递增至 $R_\ast$，逆函数在每个有限像半径处正则。因 $X$ 的定义域紧，**整个新球面的真实直径严格小于 $2R_\ast$**。取 $R_\ast=5r$ 后，$\operatorname{reach}(Y)\ge r$ 将足以给出真厚度。两个具体预算 $r=.3005,.3065$ 分别给 $D<3.005,3.065$。后一个 $r$ 仍须在原保护肩验证。保存同一完整真实宽腰及其相位标号时，[双弦腰见证](R938-a-wider-smooth-waist-keeps-the-macroscopic-axis-gap-and-controls-its-high-angular-modes.md)给出的原标记位移下界为 $>.9323$，则在 $D<3.065$ 下归一比值 $>.304$；这里沿用该见证的原刚体对齐及相位假设。

## 一张位置的六个真实导数

设 $w=X/s,\ c=\psi(s)/s$。在 $s>R_0$，

$$

 A=D\Phi=c(I-w\otimes w)+b\,w\otimes w,\quad
 c'=(b-c)/s,\quad c''=\psi''/s-2(b-c)/s^2 .

$$

对任何正则坐标 $i,j$（包括真实极点的平面坐标），置

$$

 s_i=w\cdot X_i,\qquad s_{ij}=w\cdot X_{ij}+
 (X_i\cdot X_j-s_i s_j)/s.

$$

则

$$

 Y_i=cX_i+c's_iX,\qquad
 Y_{ij}=cX_{ij}+c'(s_iX_j+s_jX_i+s_{ij}X)+c''s_i s_jX.

$$

保护球内所有导数保持。两式在界面连续。若在截口用连续真实三条径迹的 Hermite 余项夹紧，先把该余项加到 $X$，然后对整张图取 $\Phi$。在真实截口的一个开邻域 $\Phi=\mathrm{id}$，故左右两阶匹配。整个半径预算对未知的夹紧余项也成立。若原图尚无沉浸、嵌入或真实 $C^2$ 匹配，径映射本身不改变这些性质。

在任意已知 $X$ 上，成像前后的第一基本形式有精确关系

$$

 g_Y=c^2g_X+(b^2-c^2)\,ds\otimes ds.

$$

这一个秩一项可能因物料角而异。各相位相对体量、固定共同度量误差、两特征曲率及法球均应在 $Y$ 的真实六项上重读。给定原全单位法向 $N$，新全法向为归一化的 $A^{-1}N$，即

$$

 N_Y=\frac{N+(c/b-1)(N\cdot w)w}{\sqrt{1+[(c/b)^2-1](N\cdot w)^2}}.

$$

因 $c\ge a,\ b=a^{m+1}$，有 $0<b/c^2\le a^{m-1}\le1$。在 $ds=0$ 且原图为沉浸的点，记 $N=\zeta w,\ \zeta=\pm1$，采用二型 $N\cdot X_{ij}$ 的号数。该点的两主向保持，且对各主曲率

$$

 \kappa_Y+\zeta/\psi=(b/c^2)(\kappa_X+\zeta/s).

$$

证明由 $Y_{ij}$ 直接得到 $II_Y=b\,II_X+\zeta(b-c)g_X/s,\ g_Y=c^2g_X$。这给出了外径达到极大值处曲率偏离同心球的确切衰减。对 $ds\ne0$ 的点仍需完整六项，尤其需检查两条过渡纬圈与截口后的第一圈。曲面上 $Y\cdot N_Y$ 的号等于原来的 $X\cdot N$；横向支撑门 $Y_h\cdot (N_Y)_h-r|(N_Y)_h|^2$ 按其真实数值另验。

这个空间参数化让帽的直径在每一步均满足所选预算。闭球共同度量、宏相位运动及全部双侧法管仍以同一张实际位置为对象。

## 整体径向支撑在紧缩前后的精确关系

取 $\sigma=X\cdot N>0,\ \sigma_Y=Y\cdot N_Y$。从上式消去 $N_Y$ 的分母得

$$

 {1\over \sigma_Y^2}={1\over\psi^2}
       +\left({b\over c^2}\right)^2\left({1\over\sigma^2}-{1\over s^2}\right).

$$

在 $s>R_0$ 有 $(\psi-R_0)/(s-R_0)=a$，又有 $c\ge a$ 以及 $(\psi+R_0)/(s+R_0)\ge a$。因此

$$

 b^2=a^{2m+2}\le a^4\le a c^2{\psi+R_0\over s+R_0},
 \qquad
 (b/c^2)^2\le {1-R_0^2/\psi^2\over1-R_0^2/s^2}.

$$

对于任何 $0<h\le R_0$，右侧若将 $R_0$ 换为 $h$ 只会增大，因为 $1/\psi^2\ge 1/s^2$。若 $\sigma\ge h$，代入第一式得到 $\sigma_Y\ge h$。严格不等式同样传递。保护球内映射恒等，故此结论覆盖整个闭体。于是，只要实际位移之后、径向紧缩之前的图已经有 $X\cdot N>r$，紧缩不会破坏这一充分条件。两条主曲率仍需在紧缩后的图上直接控制。若其绝对值处处小于 $1/r$，每个 $|h|<r$ 平行球面具有 $ (Y+hN_Y)\cdot N_Y>0$ 且正则；其径向投影是局部微分同胚，由紧致性及目标球面单连通得到一层覆盖。沿固定方向 $\omega$ 的径向坐标满足 $\partial_h\rho=1/(\omega\cdot N_Y)>0$，故不同平行层互不相交。对紧闭的 $C^2$ 面，这给出真 reach 至少 $r$。
