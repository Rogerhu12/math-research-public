# 真实闭横截在有限 Hu 弯肘上限制螺旋推进

取[初沟](R940-two-full-width-sectors-of-the-Hu-elbow-bend-with-exactly-the-initial-metric-and-the-transition-has-a-certified-minimum-width.md)的整截 \(v\in\mathbb R/L\mathbb Z,\ |s|\le.4\)，其初度量 \(g_0=J(v)^2 ds^2+dv^2\)，\(J=1-kx_0,\ k=.997/.31,\ L<2.642\)。假设整闭曲面各时均为真嵌入、双侧 reach 至少 .1，其与初面都在同一未知张量的1 ppm两号窗内。在此带上额外要求纵向材移由同一时刻的世界欧氏单参数群实现，轴、刚姿和速度都可随时间变化。则其轴向速度 \(p\) 全时满足
\[
                 |p|< .000113 .
\]
特别是不能展开到给定直芯。证明没有使用 \(s\) 的周期，截外形状和材料配准均自由。此附加条件并不适用于已实际出现非均匀纵向滑动的新补形。

**有向截面。** 取 \(\lambda=1000001/999999,\ \tau=(\lambda-\lambda^{-1})/2\)。记实际 \(E=|X_s|^2,F=X_s\cdot X_v,G=|X_v|^2\)。前述两窗给 \(\lambda^{-1}g_0\preceq G_{\rm full}\preceq\lambda g_0\)，从而 \(|F|\le\tau J\)。若是纯平移，则 \(E\) 在各 \(v\) 恒定，不能同时容下 \(J_{\min}=1\) 和 \(J_{\max}>2.8\)。后者因真平面初截最大曲率不超过 \(1/.28\)，且在右直面有内切的 .28 滚盘，故其径向宽度至少 .56。该初滚盘也可直接在凸平面截的支撑函数中减去常数 .28 得到。

其余情形，按角速向量择轴，记角速 \(\omega>0\)。在 \(s=0\) 的世界柱坐标记 \(r,\phi,z\)，则实际群在材站 \(s\) 加 \(\omega s,ps\) 至角和高；有
\[
 E=\omega^2 r^2+p^2,\qquad F=\omega r^2\phi'+p z'.
\]
先考察 \(|p|\le .01\) 的任一时刻。此处 \(r>0\)。闭截的径向总变差至少是其径差两倍，而 \(\int|r'|\,dv\le L\sqrt{\lambda}\)；从 \(J_{\max}>2.8,\ \min J=1\) 得 \(\omega>1.3\)。在 \(r\) 达最小处两个切向均无径分量，真法为径向，螺旋轨的法曲率模是 \(\omega^2r/E\)。故 \(\omega\le E_{\min}/(.1\sqrt{E_{\min}-p^2})<10.1\)。

由 \(|z'|\le\sqrt\lambda\)、\(J\le1+kL_b<5.05\)，整截总共需要的纵向材移满足
\[
 \int|\phi'/\omega|\,dv
 \le L\,(\tau J_{\max}+.01\sqrt\lambda)/(\lambda^{-1}-.0001)<.027.
\]
因此角绕数为零。把每个足按 \(s=(\phi(0)-\phi(v))/\omega\) 移到同一世界半平面，所有足都在真实 \(|s|\le.4\) 内。所得平面图 \((r,\zeta)\)，\(\zeta=z-p\phi/\omega\)（差一个常数），是简单正则闭曲线：整面嵌入给单射，独立原两切给非零切向。在 \(r_{\min}\) 处两号真实球截成相切圆盘，向半径增加侧的半径 \(R=.1\) 开盘严格在该 Jordan 域内，因为法向为径向、盘不触曲线、该侧局部在域内。

**通量与管。** 因 \(d\phi/\omega=(F-p\zeta')\,dv/E\)，闭合给 \(p\oint d\zeta/E=\int F\,dv/E\)。Green 定理给左边通量绝对值的正权：
\[
 \left|\oint d\zeta/E\right| = \iint_\Omega
        \frac{2\omega^2r}{(p^2+\omega^2r^2)^2}\,dr\,d\zeta .
\]
在上面的真盘积分，以 \(u=\omega r_{\min}\) 得下界
\[
 2\pi R^2\omega\,(1-p^2/E_{\min})^2
          (u^2+2u\omega R)^{-3/2} > .047 .
\]
用到 \(2\int_{B((c,0),R)} r^{-3}dr\,d\zeta=2\pi R^2/(c^2-R^2)^{3/2}\)；可对 \(2\pi(c-\sqrt{c^2-R^2})=\int_B r^{-1}\) 关于圆心 \(c\) 求两导。对 \(\omega\in[1.3,2],[2,4],[4,10.1]\) 分别代端点并平方即可得到给定有理下界。右边 \(\int |F|/E\le\tau\lambda L\)，所以整个 \(|p|\le.01\) 窗内实际 \(|p|<.000113\)。初时为纯旋转。即使不预先指定运动群的连续性，速度场 \(X_s=a+\Omega\times X\) 在三个非共线的固定材点唯一决定 \(a,\Omega\)，随 \(C^1\) 位置连续。纯平移已排，因而 \(p=a\cdot\Omega/|\Omega|\) 连续，首触 .01 不可能。若终芯纵材线为一段真直线，则非零角速迫它在轴上，需 \(|p|\ge1/\sqrt\lambda\)，矛盾。

**精确分支。** 若恰同 \(g_0\)，上面的正通量立即给 \(p=0\)。此时 \(r=J/\omega,\ \phi'=0,\ (z')^2=1-(J'/\omega)^2\)。闭合给某个 \(z'=0\)，故 \(\omega=\max|J'|=k\)。初截的 \(|J'|=k\) 只在两弯中点达到；在其补集的每个连通弧上，\(z'\) 的号随时保持。于是完整有限轴段的各幅均与初幅全等。在初截上另作1600站浮点复算，\(|\oint dz/r^2|=7.3975325950,\ \int J\,dv/r^2=16.9614292413\)。全时 .000113 采用的是有理滚盘下界。[有理常数核及真实初截积分](../scripts/r940_bound_the_world_screw_pitch_of_the_entire_closed_Hu_section_on_the_actual_finite_elbow.js)
