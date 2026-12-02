# R256 三条实际自由赤道穿过整个第二转窗的精确等距嵌入

2026-12-02，已证明。对 R247 的 3108-K16、3108-K24 两条实际曲线，以及新共同原曲线 988d 的 K24 完整左端，保持各自的物理材料角和自身的准确赤道。三条曲线均在同一固定 $g_*$ 上给出整个 $|\ell|\le p/k=0.28569279820409\ldots$ 的全圆 $C^2$ 等距嵌入。这覆盖首加速窗及随后的整个常转率窗。三个嵌入均有径向支撑 $X\cdot n>.03706$。本证明所得整窗主曲率绝对值上界为 $6.952$，当前 reach 证明路线选用的 $3.33$ 曲率预算与更后方的转窗、正曲率肩、两端闭合均保留。三条曲线分别证明，形状之间没有相互转用端点预算。

## 原边界与特征量

$u$ 是物理材料角，$\ell$ 是从赤道算起的实际经线弧长，$g_*=d\ell^2+r^2du^2$ 于本领域。初始 $M=0$、完整 $N$ 取各原始左端字并修正唯一常项使 $[JN]_0=-1$。R251 的有理程序在三个实际输入上各自通过，其零初值变量为 $v=1+\rho N$，$\rho$ 为自身赤道的曲率半径。988d 的初始 $\min(-N)>.3638554$，真实材料半弦差 $.29956687<G<.29985497$，均值修正约 $4.97618\,10^{-17}$。[首窗证明](R251-entire-first-turn-for-two-reconstructed-equators.md) · [988d 实际全字](../scripts/resume_980f70e5/parameters/keep-shared-shoulder/free-equator-988d-k24.json)

固定经线的第一峰为 $p$，$k$ 为第一转弯曲率帽（约 $1.95$），$\beta$ 为原 binary64 $0.1$ 的精确有理字。首窗终点 $\ell_1=\beta p/[k(1-\beta)]$，第二窗终点 $\ell_2=p/k$。在第二窗置 $\theta_1=k\ell_1/2$，
$$
 \theta=\theta_1+k(\ell-\ell_1),\quad r'=\sin\theta,\quad
 r=r_1+(\cos\theta_1-\cos\theta)/k,\quad q=rr''=rk\cos\theta>0 .
$$
写 $a=\sqrt q,\ \lambda=r'/r$，对真实的原第二基本形式引入
$$
 x=-(M+a)/N,\qquad y=(M-a)/N,\qquad
 N=-2a/(x+y),\quad M=a(x-y)/(x+y),\quad L=2axy/(x+y).
$$
在 $\ell_1$，$|M|\le E$、$|v|\le v_*$。故 $x,y$ 同处显式区间
$$
 z_1=\frac{(a_1-E)\rho_{\min}}{1+v_*}
 \ \le x,y\le\
 Z_1=\frac{(a_1+E)\rho_{\max}}{1-v_*}.
$$
三组真实字给 $z_1>.60783$、$Z_1<2.418992$。这里 $\rho_{\min},\rho_{\max}$ 均由同一赤道的 $J/(1-s)$ 有理包围。

由原 $M_\ell=L_u-\lambda M,\ N_\ell=M_u+rr'L+\lambda N$ 直接求导。以 $D_y=\partial_\ell-y\partial_u,\ D_{-x}=\partial_\ell+x\partial_u$ 记两方向，有
$$
 D_y x=F(x,y),\quad D_{-x}y=F(y,x),\qquad
 F(x,y)=-\frac{5\lambda+k\tan\theta}{4}x+
 \frac{3\lambda-k\tan\theta}{4}y+rr'x^2y .
$$
例如 $a'/a=(\lambda-k\tan\theta)/2$，它决定两个线性项的符号。在整窗 $3-kr/\cos\theta>.5882$，所以交叉线性系数非负。沿特征作标量比较，保持两个变量正，且各自下界为
$$
 z(\ell)=z_1(r_1/r)^2\cos\theta/\cos\theta_1.
$$
这是把对角线性项直接积出的 $(r_1/r)^{5/4}(\cos\theta/\cos\theta_1)^{1/4}$ 再向下舍宽。取两变量在整圈的最大值作上比较，标量上解满足
$Z'=-\tfrac12(\lambda+k\tan\theta)Z+rr'Z^3$。积分因子为 $r/\cos\theta$，因此
$$
 Z^{-2}=\frac r{\cos\theta}
 \left\{\frac{\cos\theta_1}{r_1 Z_1^2}
           -\frac{\sin^2\theta-\sin^2\theta_1}{k}\right\}.
$$
大括号在三组整窗都 $>.04177$。在任一光滑存在段上比较，得到全圆一致 $.45975<x,y<4.4041$。

## 全段延拓与形状精化

特征交叉项不会引发未受控的梯度增长。置 $w=x+y$，$U=w x_u,\ V=w y_u$，$G(x,y)=F(y,x)$。从两原式逐项相加、微分可得
$$
 D_y U=((F+G)/w+F_x)U+F_yV,\qquad
 D_{-x}V=G_xU+((F+G)/w+G_y)V .
$$
原 $x_u y_u$ 项刚好消去。已证 $w$ 远离零，且所有系数连续有界，沿两特征积分和 Gronwall 给完整第一导数界。逐阶微分原方程，最高阶未知量仍按相同两实特征输运，以已界第一导数乘最高阶，余项只含较低阶，故所有有限阶角导数在有限窗内有界。平滑周期初值的局部经典解可逐次沿上一近似速度的特征解线性输运，再以 Lipschitz 速度及源在短时间作一致收缩；微分输运式给一致导数界与唯一性。在上列振幅和梯度界下，不会在 $\ell_2$ 前失去局部延拓条件。因此获得原未投影的周期解。首窗与第二窗在 $\ell_1$ 的 $r,r',q,L,M,N$ 相等。

这也给真实固定形状的空间收敛。对 $(x,y)$ 的两条输运方程作材料角正交 Fourier 投影，初值投影同一份真首窗终态。与光滑原解的投影作差，对至多 $s$ 阶角导数取平方积分，$s\ge3$。对称实对角主部的一阶项分部积分仅留下有界速度导数。Leibniz 余项及系数差由 $H^s$ 差乘有界系数控制，在差的 $H^s$ 范数小于一的连续区间这些界都独立于阶数。被删原光滑解尾在 $H^{s+1}$ 任意幂次衰减，短时差分能量不等式及全段 Gronwall 得整个固定窗的 $H^s$ 收敛。取足够大的 $s$，回代 $L,M,N$ 和正交框的径向积分即给空间 $C^2$ 收敛。原 Gauss–Codazzi 方程使角向框及 $X_u=rT$ 的相容残差满足零初值齐次方程，故极限准确实现 $g_*$。

## 全圈空间嵌入

三个形状共用以下证法，但所有数分别由原字求出。记 $A=X_\ell,\ T=X_u/r,\ n=T\times A$，初始为 $(e_z,t_0,\nu_0)$。第二窗的点态界为
$$
 0<L\le aZ,\quad |M|\le a(Z-z)/(Z+z),\quad |N|\le a/z .
$$
首窗亦有 $L\ge0$，因为 $q=r(k/\ell_1)\ell\cos\theta\ge(k/\ell_1)\ell\cos\theta_1$ 而 $M^2\le (A_2\ell_1+A_1)^2\ell_1\ell< (k/\ell_1)\ell\cos\theta_1$，其中 $A_1,A_2$ 来自各自 R251。用 256 个整个常转窗的有理子区间加首窗，得
$$
 I_L=\int|L|<1.0970,\quad I_T=\int|M|/r<.23552,\quad
 I_n=\int\sqrt{L^2+(M/r)^2}<1.12326 .
$$
积分上下界及每一子区间上的形算子界由 [独立有理计算入口](../scripts/resume_980f70e5/free_equator_constant_turn.cjs) 生成。

由 $n_\ell=-LA-(M/r)T$、$T_\ell=(M/r)n$，有 $n_h\cdot\nu_0\ge\cos I_n$ 和 $|n_h\cdot t_0|\le I_T$。后者来自 $n\perp T$。在同一材料角上任取两个径向位置，它们的水平法向点积至少 $\cos^2 I_n-I_T^2>.1318$。由
$X_h=\gamma+\int_0^\ell(\ell-s)L(s)n_h(s)\,ds$ 和 $L\ge0$，得到 $X_h\cdot n_h\ge\gamma\cdot n_h$。写 $h_{\min}\le\gamma\cdot\nu_0,\ |\gamma\cdot t_0|\le h'_*$。这两个量分别由 R251 的位置与角误差加到原参考支撑及其导数得到。于是
$$
 X_h\cdot n_h\ge h_{\min}\cos I_n-h'_* I_T,\quad
 (X_h\times T_h)_z\ge h_{\min}\cos I_T-(h'_*+\ell_2 I_L I_T)I_T .
$$
后式使用水平正交基 $(\nu_0,t_0)$，其中 $X_h\cdot\nu_0\ge h_{\min}$ 且 $|T_h\cdot\nu_0|\le I_T$。纬圈极角定向递增并保持度数一，沿固定极角的高度导数有 $X_h\cdot n_h>0$ 的符号，故整领嵌入。再由 $|X_z|\le\ell_2,\ |n_z|\le\sin I_n$ 得全径向支撑。$A_z\ge\cos I_L>0$，上半领位于赤道之上。赤道的原二阶匹配来自首窗，反射在全域给嵌入的双半领。

| 真实左端 | $X_h\cdot n_h$ 下界 | 水平极角分子下界 | $X\cdot n$ 下界 | $|\kappa_i|$ 上界 |
|---|---:|---:|---:|---:|
| 3108-K16 | .2946910 | .7349454 | .0371435 | 6.95107 |
| 3108-K24 | .2946240 | .7349088 | .0370688 | 6.95196 |
| 988d-K24 | .2946219 | .7349077 | .0370665 | 6.95199 |

从 `scripts/resume_980f70e5` 调用 `node free_equator_constant_turn.cjs parameters/keep-shared-shoulder/equator-support.json parameters/keep-shared-shoulder/free-equator-988d-k24.json parameters/keep-shoulder/fixed-target.json`。另两次把中间文件名换为 `free-equator-3108-k16.json`、`free-equator-3108-k24.json`。三份完整标准输出按表序 SHA256 分别是 `ca31ac54858a572d81453488bbee33da10b9b0d48fde149362515aae502fe727`、`2a5b12ccf45b5d6d918dd4c8cd05310a1371ab06b63e0ff80e02b0fd16f5c633`、`e58a7e401f60d5752eaf7b4b636fcd8be4913482dcf188e1c4f2e3c49bc88d17`。曲率在此仅获表中上界，更紧上界需要从同一形状的真实特征场另证。
