# 浅正极盘的两侧法球、完整法向单射与球面环带接头

给定材料缘半径 $P>0$、入向纬径斜率 $-1<V<0$ 和终值 $\tau>0$，取[唯一的二次角谐正极盘](R938-a-unique-positive-shoot-and-explicit-brackets-for-every-expanding-harmonic-polar-rim.md)。令 $t$ 从极点向边缘递增，终点为 $T$；真实物理极点在竖直轴上，法向 $N(0)$ 为正竖直。设
$$
 \kappa_*=c(1+e^{-\tau}),\qquad k_0=c^2(1-e^{-2\tau}),\qquad
 A_0=\sqrt{\coth(\tau/2)}\,\arccos(-V).
$$
当 $A_0<\pi/2$ 时，整个盘嵌入。以每个材料点（含边缘）的两条相反单位曲面法向为轴的两个半径 $1/\kappa_*$ 的开切球均避开全盘。对每个 $r<1/\kappa_*$，$\overline{\mathbb D}\times[-r,r]$ 上的有向法向映射是满秩单射。

此外，原位置的水平投影是一个星形平面域上的单值图。真实每条纬线均有正方位导数及绕数一。取任意位于同一竖直轴上、严格低于极点的球投影中心 $O$，完整盘的球投影在其图像上一一，图像为其边缘纬度图的极点侧，且入向子午导数在边界严格横截。这给[两端真实二阶迹的球面环带桥](an-embedded-world-bridge-with-two-prescribed-rim-jets-in-a-spherical-annulus.md)提供一个可解析核对的受纳盘。桥的另一侧、两圈的纬度间隙以及所需的整体度量仍需检验。

## 由两项材料参数控制真实法球

[极盘方程](a-complete-even-polar-disk-can-receive-any-expanding-rim-and-both-small-curvature-signs.md)给出主值 $c(1\pm e^{-w})$，$w\ge\tau$，故 $K\ge k_0$ 且所有主值在 $(0,\kappa_*]$。$p(0)=0,\ p'(0)=1,\ p''=-Kp<0$，而 $p'(T)=-V>0$，所以 $p'>0$。能量
$$
 (p'^2+k_0p^2)'=-2pp'(K-k_0)\le0
$$
从初值 $1$ 起单调不增。对 $\theta=\arg(p'+i\sqrt{k_0}p)$ 有
$$
 \theta'=\sqrt{k_0}\,\frac{p'^2+Kp^2}{p'^2+k_0p^2}\ge\sqrt{k_0},
 \qquad \cos\theta(T)=\frac{-V}{\sqrt{V^2+k_0P^2}}\ge -V .
$$
因此 $T\le\arccos(-V)/\sqrt{k_0}$，$\kappa_*T\le A_0$，同时
$$
       \kappa_*P\le\sqrt{(1-V^2)\coth(\tau/2)}.                         \tag{1}
$$

在完备极平面上以保持 $p'>0$ 的方式延长度量。连接原盘任意两点的最短测地线留在原盘内，因为超出两端半径的内部极大值会有 $t'=0,\ t''=pp'(u')^2>0$。经过极点的折线路径给最短长度 $L\le2T$。从而 $\kappa_* L<\pi$，可直接应用[短测地线的弦角与两法球定理](an-exact-even-single-harmonic-polar-cap-with-variable-gaussian-curvature-and-both-normal-balls.md)，得到空间位置单射以及所有有序点对的不等式
$$
 |(X(y)-X(x))\cdot N(x)|\le\tfrac12\kappa_*|X(y)-X(x)|^2.
$$
对于 $Z=X(x)+dN(x)$ 和 $y\ne x$，
$$
 |Z-X(y)|^2-d^2\ \ge\ (1-\kappa_*|d|)|X(y)-X(x)|^2.
$$
当 $|d|\le r<1/\kappa_*$ 时，$X(x)$ 因而是 $Z$ 在盘内的唯一最近点。另一材料法线若也给出同一 $Z$，其基点亦应是唯一最近点，故参数相同。两主方向的微分因子 $1+d\kappa_i$ 此时严格为正。结论涵盖材料缘的两侧法线。孤立带边点集的一般最近点方向还可以包含边界向外余法向，整闭面与另片的法管也要单独处理。

## 每一真实纬圈与球面图

令 $A=\kappa_*T<\pi/2$。极点切平面中，以每条子午线的初切向及正向纬切的极限作水平正交基 $e_r(u),e_\varphi(u)$。真单位子午线的空间曲率至多 $\kappa_*$，于是 $N\cdot e_z\ge\cos A>0$，这也可直接从 $|N_t|\le\kappa_*$ 积分得到。对于到任意 $t>0$ 的径向位置弦 $D=X(t,u)-X(0)$，同一短测地线弦角定理给 $\angle(D,e_r)\le\kappa_*t/2$。真纬向单位矢 $E=X_u/p$ 沿径在材料内平行，所以
$$
           |E_t|=|m|\le ce^{-\tau}
                 =\kappa_*\frac{e^{-\tau}}{1+e^{-\tau}}<\tfrac12\kappa_* .
$$
从极点积分给 $\angle(E,e_\varphi)<\kappa_*t/2$。与水平基矢所成夹角小于直角时，水平投影非零且夹角不会变大。因此 $D_h$ 与 $E_h$ 的有向夹角距 $\pi/2$ 小于 $\kappa_*t\le A$；平面行列式 $[D_h,E_h]>0$。每个纬圈的方位导数 $\phi_u=p[D_h,E_h]/|D_h|^2$ 为正。因 $D_h$ 与 $e_r(u)$ 的夹角小于 $\pi/2$，两者同伦，纬圈方位的绕数为一。

以极点正下方的水平点作为极坐标原点，记 $\rho=|D_h|$。$[\partial_tX_h,\partial_uX_h]=pN_z>0$，而该行列式也等于 $\rho\phi_u(\partial_t\rho)|_\phi$。于是每一固定方位的水平半径从零严格增至边界。极点的水平微分可逆，整个盘是星形域上的正则高度图 $z=h(X_h)$。向上法向且两主值正，与 $dN$ 取正形算子的约定相符，给出负定 Hessian $D^2h$。沿每条水平半径 $h_\rho(0)=0$；严格凹性给 $h(\rho)-\rho h_\rho(\rho)\ge h(0)$。若 $O=(0,0,z_c)$ 且 $z_c<h(0)$，则
$$
 N\cdot(X-O)=\frac{h-\rho h_\rho-z_c}{\sqrt{1+|\nabla h|^2}}>0,\qquad
 \left.\partial_\rho\frac{h-z_c}{\sqrt{\rho^2+(h-z_c)^2}}\right|_\phi
 =\frac{\rho(\rho h_\rho-h+z_c)}{(\rho^2+(h-z_c)^2)^{3/2}}<0 .
$$
后一式针对 $\rho>0$。故球面纬度在固定方位沿外向严格下降，至边缘时入向严格横过其纬度图。具体地，在边界 $\eta=\eta_1(\phi)$，入向导数满足 $\eta_t-\eta_1'(\phi)\phi_t>0$；此处 $t$ 的导数取朝极方向。若下圈 $\eta_0(\phi)<\eta_1(\phi)$，归一纬度 $q=(\eta-\eta_0)/(\eta_1-\eta_0)$ 在接盘侧即有 $q_t>0$。该结论涉及真正极点与全圈，不需要预设边界图的样本形状。

## 一个完全确定的浅盘

取精确有理数 $V=-19/20$、$\tau=7/50$。对 $x>0$，$\coth x<1/x+x/3$；这由 $(1+x^2/3)\sinh x-x\cosh x$ 在零为零且导数 $x(x\cosh x-\sinh x)/3>0$ 得出。于是 $\coth(7/100)<100/7+7/300<14.31$。又 $\cos(1/3)\le1-1/18+1/1944<19/20$，故 $\arccos(19/20)<1/3$。于是
$$
 2 A_0<\tfrac23\sqrt{14.31}<3<\pi,\qquad
 (\kappa_*P)^2 <\tfrac{39}{400}\,14.31 <(25/21)^2 .
$$
所以这个具体盘的两侧切球半径严格大于 $21P/25=0.84P$，连同边缘的全部材料法线在闭偏移区间 $[-.84P,.84P]$ 上一一。另有 $T\le20P/19$，从而该盘自己的空间直径至多 $40P/19$。这些参数和判据由解析不等式确定，没有沿用深扩张盘 $V=.145$ 的截断场或另行科学求值。接到真实肩后的直径、度量、宏观标记和跨片法球仍由完整组装的共同物理量决定。
