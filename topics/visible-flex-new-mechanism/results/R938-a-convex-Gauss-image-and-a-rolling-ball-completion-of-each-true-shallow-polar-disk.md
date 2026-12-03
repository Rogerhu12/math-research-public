# 浅正极盘的凸高斯像、相反切球与保留整张真盘的闭凸体

取[完整正极盘](a-complete-even-polar-disk-can-receive-any-expanding-rim-and-both-small-curvature-signs.md)，外向子午弧长为 $t$，材料标号为 $u$。令 $T=X_t,\ e=X_u/p$，向上法向为 $N$，形算子取 $S=dN$。设 $w\ge\tau>0$，$a=e^{-\tau}$，出边的 $p'=-V>0$。假设整盘 $N_z>0$ 并且
$$
                  -V>\frac{2a}{1+a}.                                  \tag{1}
$$
已知 $S$ 的两个主值为 $c(1\pm e^{-w})$，记其共同上界 $\kappa_*=c(1+a)$。则 $N$ 把闭材料盘一一映到上半球内的一个测地凸闭域 $G$。对其中任意两真实法向 $\xi,\eta$，有
$$
 \big(X(\xi)-X(\eta)\big)\cdot\xi
        \ \ge\ \frac{1-\xi\cdot\eta}{\kappa_*}.                       \tag{2}
$$
这里 $X(\xi)$ 取原实体位置。任取 $0<r<1/\kappa_*$，整张盘原位包含在一个闭凸体的边界上。该边界的 reach 至少为 $r$，在原盘保留原有材料映射。对盘上所有有序点对，半径 $r$ 的外侧切球与另一点的内侧切球内部不交。以上包括盘缘。

## 真边缘的转角与高斯像

按极点的定向令 $(T,e,N)$ 为正向。真实盘缘有 $\ell=c(1+a\cos 2u),\ m=ca\sin 2u$；整体角相移只将 $2u$ 改为 $2u+\phi$。因此 $N_u=p(mT+\ell e)$。沿盘缘，$(T,e)$ 投影到 $N^\perp=T_NS^2$ 后的导数为 $T_u^\top=p'e,\ e_u^\top=-p'T$。于是 $N_u$ 在球切平面中的有向转率（相对于球的平行旋转）按参数 $u$ 等于
$$
 p'+\frac{m\ell_u-\ell m_u}{m^2+\ell^2}
 =p'-\frac{2a(a+\cos 2u)}{1+a^2+2a\cos 2u}.
$$
后项含符号的负分式关于 $\cos 2u$ 单调递减，其最小值为 $-2a/(1+a)$。由 (1) 转率处处严格正。

中心投影 $P(n)=(n_x,n_y)/n_z$ 将上半球送至平面，把大圆弧送至直线。$f=P\circ N$ 在整个材料圆盘（取正则极点坐标）都有正雅可比，因为 $\det S>0$。其边缘的平面曲率也严格正，这是由于
$$
 \det\big((P\circ N)_u,(P\circ N)_{uu}\big)
     =\det(N,N_u,N_{uu})/N_z^3 .
$$
边曲线转数为一。在单位材料圆盘坐标中，边切方向是 $Df_{(\cos u,\sin u)}(-\sin u,\cos u)$ 的归一化。将下标半径连续收缩到零始终保在 $\mathrm{GL}^+(2)$，末端方向是一固定正行列式线性映射作用于标准圆切向，其转数为一。因边切角严格增加且只走一周，每条外支撑线的法向对应唯一支撑点：该法向的高度函数沿圈恰有一个极大和一个极小。每个边点都是自身法向的唯一极大，故曲线为简单严格凸 Jordan 圈。平面度数在其内为一、外为零，所有内点原像均有局部度一；边界不能另有内部原像，否则靠外的点也有原像。故 $f$ 一一覆盖整个凸域。逆中心投影给出 $G$；上半球中两点的较短大圆弧恰为其投影线段的逆像，整个弧留在 $G$。

## 两点支撑和闭凸延拓

在 $G$ 中从 $\xi$ 到 $\eta$ 取单位速较短大圆 $\gamma(s)$，长度 $\alpha<\pi$。在环境三维中，$\gamma(s)^\perp$ 同时是法向球和对应原盘的切平面。故
$$
 \frac{dX(\gamma(s))}{ds}=S^{-1}\dot\gamma(s),\qquad
 \xi=\gamma(s)\cos s-\dot\gamma(s)\sin s .
$$
沿整段积分，因 $S^{-1}\succeq\kappa_*^{-1}I$，得
$$
 (X(\xi)-X(\eta))\cdot\xi
 =\int_0^\alpha \sin s\,\langle S^{-1}\dot\gamma,\dot\gamma\rangle ds
 \ge(1-\cos\alpha)/\kappa_* .
$$
包括端点在盘缘的情形由连续性得到。令 $C_r^\pm(\xi)=X(\xi)\pm r\xi$。则
$$
 |C_r^+(\xi)-C_r^-(\eta)|
 \ge (C_r^+(\xi)-C_r^-(\eta))\cdot\xi
 \ge 2r+(\kappa_*^{-1}-r)(1-\xi\cdot\eta).
$$
不同基点有严格余量，重合基点的相反球相切。

令 $K_r=\operatorname{conv}\{C_r^-(\eta):\eta\in G\}$，取闭凸体 $L_r=K_r+r\overline B(0,1)$。由 (2)，
$$
  (C_r^-(\xi)-C_r^-(\eta))\cdot\xi
      \ge(\kappa_*^{-1}-r)(1-\xi\cdot\eta).
$$
因此 $C_r^-(\xi)$ 是 $K_r$ 在方向 $\xi$ 的唯一支撑点，$X(\xi)=C_r^-(\xi)+r\xi$ 正是 $\partial L_r$ 在该方向的唯一支撑点。开盘法向组成开域，因此原盘内部整片连同其原基本形式均得保留；盘缘位置与原侧导数沿原材料延拓到边缘。补上的部分一般只具有 $C^{1,1}$ 正则性。为核其厚度，$\partial L_r=\{y:\operatorname{dist}(y,K_r)=r\}$。外点对闭凸体的投影唯一；内点 $z$ 如距该边界小于 $r$，则不在 $K_r$，并有唯一核心投影 $k$。令 $s=|z-k|\in(0,r)$，则 $k+(r/s)(z-k)$ 为边界最近点；其唯一性由 $r=\operatorname{dist}(y,K_r)\le |y-k|\le|y-z|+s$ 的等号条件得出。故 $\operatorname{reach}(\partial L_r)\ge r$。

## 实际两种浅盘尺度

对[已确定的浅盘](R938-shallow-positive-polar-disks-with-two-normal-balls-and-a-registered-spherical-attachment.md) $\tau=7/50,\ V=-19/20$，已有 $N_z>0$ 且 $1/\kappa_* > .84P$。由 $e^{.14}>1+.14+.14^2/2$，有 $2/(1+e^{.14})<.931$，故 (1) 的余量大于 $.019$。对 $P=2/3$ 及 $P=37/100$，均可取 $r=.30$。结论对任意刚体摆位成立。$\partial L_r$ 是单盘自身的闭凸延拓；带负曲率的真实腰肩还需通过实际桥接入，不能沿用这个新凸体的度量或直径作为整个目标面的量。
