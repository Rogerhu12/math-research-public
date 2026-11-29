# R800　每条真实 U 宽弧都必须出现周向横轴斜率

取 R743 的整源和 R750 的整刚底、外真袖末姿。设 $F$ 是满足课题 reach 条件的准确 $C^2$ 等距嵌入，$F_0$ 为真实源。令 $e_x$ 为横轴、$\ell$ 为正侧真实子午弧长、$\sigma$ 为原环单位弧长。在任一个 U 中标 $\sigma_c$ 的宽弧条带
$$
 \ell\in[a,d]=[.050069,.776-.174(.00025)],\qquad
 J=[\sigma_c-.26,\sigma_c+.26]
$$
上有
$$
 \max_{[a,d]\times J}\frac{|\partial_\sigma F\cdot e_x|}{h}>10^{-6},
 \qquad g_0=d\ell^2+h^2d\sigma^2.                                  \tag{1}
$$
任意允许的非共面姿态都须支付这条门。下面也给出不需要曲率预算的平面周圈排除，直接处理径向停止及反向。

## 1　准确平面周圈的切向刚性

假定在一条这样的完整参数矩形上 $\partial_\sigma(F\cdot e_x)=0$，故 $F=(X(\ell),Y(\ell,\sigma))$，$Y$ 值于 $YZ$ 平面。$Y_\sigma/h=t$ 是单位向量，在整个参数域定义平面旋转 $90^\circ$ 的 $n$。正交关系给 $Y_\ell=v n$，单位径速给 $v^2=1-X'^2$。固定 $\ell$，若右侧为正，连续函数 $v$ 在连通区间 $J$ 的符号相同；若为零，则 $v$ 在整条区间都为零。因此每一径层上的 $v$ 都只依赖 $\ell$。跨不同径层可以变号或在任意闭集停下。在所有径层逐标求导均有 $v_\sigma=0$。写 $t=(\cos\phi,\sin\phi)$，矩形单连通，所得连续角提升可在整个闭矩形选为 $C^1$。由 $Y_{\ell\sigma}=Y_{\sigma\ell}$ 在 $n$ 方向的分量得 $h\phi_\ell=v_\sigma=0$。每个真材料标的有向平面切向必须沿径保持。

在 $a$ 的两侧 U 真外袖都由外周原 U 作刚平移，切向等于 $T_0(\sigma)$。在 $d$ 所取末竖开带，硬盘的真实运动绕 $e_x$ 转动 $B=(1.0148)/2=.5074$，原圆角平行圈的切向也是 $T_0$。故末切向为 $R_{YZ}(B)T_0$，与首切向不同。上述平面周圈族不能符合两条真实边迹。这个推导只用 $h>0$、材料标连通、原理想度量和给定边迹，允许非凸周圈和周圈内曲率过零点。对 $C^{1,1}$ 准确等距极限也成立：$v$ 在每个连通径层仍为常数，$t$ 局部 Lipschitz，混合导数在分布意义可交换，遂 $\phi_\ell=0$ 几乎处处；绝对连续和闭矩形上的一阶连续迹给同一端角矛盾。

## 2　原物理条带上的方向与二导预算

R787 中标的真实恒曲率弧为 $|\omega(\sigma-\sigma_c)|<1.47$；$\omega=\pi/(.998L_U)$，$.62<L_U<.636$，故 $\omega<5.08$，$J$ 均在该恒曲率真开带。这里 $k=-\omega,\ h=1-\omega u$，在周标上恒定。从 $a$ 至 $b=.602$ 的长 S 有 $-.044<u\le0$，从 $b$ 至 $d$ 的圆角 $0\le u\le u_b<.1114$。最后一界来自 $.174(2/\pi+.001\pi)$，如 R798 第 2 节。因此
$$
 .43<h<1.225,\quad h\ge1\ {\rm on}\ [a,b],\quad
 |h_\ell|\le5.08,\quad \int_a^d\frac{d\ell}{h}<.552+.174/.43<.957 .    \tag{2}
$$
令 $A=F_\ell,\ T=F_\sigma/h$。准确等距给 $|A|=|T|=1,\ A\cdot T=0$。由 R787 关于源直径 $D>2.75$ 的真点对，$\|\mathrm{II}\|_{\rm op}<12.5$。这张等距标架的内蕴联络为 $\nabla_\ell A=\nabla_\ell T=0,\ \nabla_\sigma T=-h_\ell A$，故对应空间导数
$$
 |F_{\ell\ell}|<12.5,\quad |T_\ell|<12.5,\quad
 |T_\sigma|< |h_\ell|+12.5h<20.4.                                    \tag{3}
$$
最后取整界 $21$ 时将同时包含下面的平面投影归一。

## 3　真实有限下界

以 $\Pi$ 表示 $YZ$ 正交投影，反设 $\varepsilon=\max|T\cdot e_x|\le10^{-6}$。$\varepsilon=0$ 已由第 1 节排除。写 $t=T\cdot e_x,\ p=A\cdot e_x$，$q=|\Pi F_\sigma|=h\sqrt{1-t^2}$，$\widehat t=\Pi F_\sigma/q,\ \widehat n=R_{\pi/2}\widehat t$。这两个单位方向全程正则。用 $\phi$ 表 $\widehat t$ 的同一连续实角提升，$\Pi F_\ell=w\widehat t+v\widehat n$。正交及单位径速逐点给
$$
 w=-pt/\sqrt{1-t^2},\qquad v^2=1-p^2/(1-t^2),\qquad
 |w|<1.001\varepsilon .
$$
对任两周标 $s,s'\in J$ 固定之，记 $f(\ell)=(F(\ell,s)-F(\ell,s'))\cdot e_x$。由 (2)–(3)，$|f|\le(.52)(1.225)\varepsilon=.637\varepsilon,\ |f''|<25$。在任一 $\ell$ 处选长 $z=.32\sqrt\varepsilon$ 的单侧区间落在 $[a,d]$；可选性来自 $2z<d-a$，包含两端。Taylor 余项给
$$
 |p(\ell,s)-p(\ell,s')|\le 2(.637)\varepsilon/z+12.5z<8\sqrt\varepsilon.
$$
利用 $|p|\le1,|t|\le\varepsilon$，因此
$$
 |v(\ell,s)^2-v(\ell,s')^2|
 \le\frac{16\sqrt\varepsilon}{1-\varepsilon^2}
       +\frac{\varepsilon^2}{(1-\varepsilon^2)^2}<16.1\sqrt\varepsilon .
$$
$v$ 同号时开平方即给差界；异号时在两点之间有一个零点，将两端分别和该零点比较。因此对任两标，含任意个非横截零点，
$$
 |v(\ell,s)-v(\ell,s')|\le 2\sqrt{16.1}\,\varepsilon^{1/4}
                         <8.03\,\varepsilon^{1/4}.                     \tag{4}
$$

计算 $\Pi F_{\ell\sigma}$ 在 $\widehat n$ 的分量，得 $q\phi_\ell=v_\sigma+w\phi_\sigma$。由 (3) 与 $|\Pi T|=\sqrt{1-t^2}$，有 $|\phi_\sigma|<21$、$|\phi_\ell|<12.6$，且 $0\le h-q\le h\varepsilon^2$。在 $J$ 积分，$h(\ell)$ 可以提出积分号，$\int_J v_\sigma$ 恰为实际端值之差。由 (4)
$$
 \left|h(\ell)\int_J\phi_\ell\,d\sigma\right|
 \le8.03\varepsilon^{1/4}+.52(21.1\varepsilon+15.5\varepsilon^2).
$$
再由 (2) 沿径积分，得
$$
 \left|\int_J[\phi(d,\sigma)-\phi(a,\sigma)]\,d\sigma\right|
 <.957\,[8.03\varepsilon^{1/4}+.52(21.1\varepsilon+15.5\varepsilon^2)]
 <.244 .
$$
两硬开带的真实位置及一阶迹却给 $\phi(d,\sigma)-\phi(a,\sigma)=.5074+2\pi j$。连续性和连通性使整数 $j$ 在 $J$ 为常值，故左侧至少 $.52(.5074)>.263$。矛盾证明 (1)。这条定量门使用准确等距和原尺度法管；有限网的 Gram 峰不能代替这些假设。连续路径、实际全三 Gram、整个自由环带及两盘嵌入仍待求解。

[真实基线与长 S](R743-an-early-long-reverse-meridian-and-all-forced-sleeve-chords.md)　[两端和全部规定位置](R750-two-rigid-core-disks-and-all-prescribed-annulus-chords.md)　[真实曲率界和 U 宽弧](R787-positive-curvature-propagation-and-the-true-meridian-endpoint-budget.md)　[整周变形能量](R798-a-whole-circle-deformation-energy-on-the-actual-long-meridian.md)
