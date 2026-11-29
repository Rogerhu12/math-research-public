# R839　真实非轴正环的完整 Dirichlet 跨圈传递与双向奇异值

设两条取定的物质接圈围住一个全周严格正区。取实际非轴试面在线性化高度方程中的有号散度密度 $M$；必要时整体换号使其正定。用完整闭环，不对角作截断。在这一整个带上要求 $M$ 一致椭圆，边界光滑，等温图在两个边上有非退化一阶标记，图内的 $\log\sqrt{\det M}$ 为 Lipschitz。比如在 R831 的固定严格正中央桥中，取两端均在严格正开片的一段，真实正图的线性化满足这些条件。可跨系数连续且一导分片有界的物质缝。贴到真实 $K=0$ 线时另须估，不能把下述常数设为对全部端距一致。

一边给零 Dirichlet，另一边给原带标位移 $g$。令 $K g$ 是零边的实际共法通量密度。取实 Hilbert 空间，由 $H^1$ 边值到 $L^2$ 通量，常数模也保留。若该正环的等温圆柱以角周期 $2\pi$ 归一、宽为 $T$，则
$$
 c\,e^{-jT}\ \le\ s_{2j+1}(K)\ \le\ C\,e^{-jT},\qquad j=1,2,\ldots .       \tag{1}
$$
按非增序及实重数排列奇异值。因 $s_{2j+1}\le s_{2j}\le s_{2j-1}$，偶位同阶。$c,C$ 只依当前整个正环及两侧标记，不随频数 $j$ 变。交换两边作为零边同理。结果涉及真实线性传递算子，带内的未知解可以有全部角频。

## 1　真实等温宽及其边范

在物质环令 $D=M/\sqrt{\det M}$，$\det D=1$。二维等温标定后，色散密度的推前为 $\lambda I$，$\lambda=\sqrt{\det M}$ 取于真逆图，因两维密度的行列式在换标时不变。可在平面环上解等温 Beltrami 方程后将其像环共形归一到圆环；双边标记随图取回。等价地，以 $D$ 的容量解 $v$ 取内零外一，$\mathrm{cap}=\int \nabla v\cdot D\nabla v$。在圆柱归一直接有 $v=x/T$，所以 $T=2\pi/\mathrm{cap}$。这给用实际 $M$ 取宽的公式。在原轴 $\operatorname{diag}(W,W'/r)$ 上恰还原 $\int\sqrt{W'/(rW)}\,dr$。一般在两圈分别有自己的标记微分；通量是密度，换回时乘真实边 Jacobian。界上非退化光滑换标及其逆在上述 $H^1,L^2$ 有界，把奇异值两侧只改固定乘数。二维电导等温推前见 Astala、Lassas、Päivärinta 的原文 [Calderón's inverse problem for anisotropic conductivity in the plane](https://arxiv.org/abs/math/0401410)。

在 $z=y+ix$ 写 $0<x<T,\ y\in\mathbb R/(2\pi\mathbb Z)$。实解满足 $\operatorname{div}(\lambda\nabla u)=0,\ u(0,y)=0,\ u(T,y)=g(y)$。暂取 $K g=+\lambda(0)u_x(0)$（真外向通量取负，奇异值相同）。令
$$
 F=\sqrt\lambda\,(u_x+i u_y),\qquad
 \bar\partial=\tfrac12(\partial_y+i\partial_x),\quad
 \alpha=\tfrac12\partial\log\lambda .
$$
直接用两条实偏导及散度式得 $\bar\partial F=\alpha\bar F$。反向若满足此式，则 $(\Re F\,dx+\Im F\,dy)/\sqrt\lambda$ 闭且其 $\lambda$ 梯度通量无散度。这个实闭形式只在本身的积分周期为零时才恢复单值高度。零边使 $\Im F(0,y)=0$，由此周期确为零。所用真实导数只到 $\lambda$ 的一阶。

边界范可直接支付。取 $\eta(x)$ 在近 $T$ 处为一、近零处为零。把散度式乘 $2\eta u_x$，周向分部，得到
$$
 \int_{x=T}\lambda(u_x^2-u_y^2)\,dy
 =\iint [(\eta\lambda)_x(u_x^2-u_y^2)-2\eta\lambda_x u_x^2]\,dxdy .
$$
右端绝对值由 $C\|\nabla u\|_2^2$ 控制。Dirichlet 能量极小加提升 $xg/T$ 给 $\|\nabla u\|_2\le C\|g\|_{H^1}$，故 $\|F(T)\|_2\le C\|g\|_{H^1}$。余符号从 $(\lambda u_x)_x=-(\lambda u_y)_y$ 得，分片内部没有附加边荷。可先近似光滑 $\lambda,g$，或以差商得同一 Rellich 边迹。零边向内作奇延 $u(-x,y)=-u(x,y)$、偶延 $\lambda(-x,y)=\lambda(x,y)$；边上真实径通量相接，分布方程无面源。于是 $F(\bar z)=\overline{F(z)}$。零边邻域的内估计也给 $|F(0,y_*)|\le C\|g\|_{H^1}$，常数与标记无关：局部先由 $\Delta u=-\nabla\log\lambda\cdot\nabla u\in L^2$ 得 $W^{2,2}$，二维内嵌给梯度任意有限 $L^p$，再取 $p>2$ 的局部 Laplace 内估计得连续有界梯度。故在任一指定点置真法流零，是原 Hilbert 输入的一条连续实线性条件。

## 2　双环上的正反相似变换

用 $w=e^{iz}$ 将 $-T<x<T$ 化为 $e^{-T}<|w|<e^T$。$\bar\partial_w F=\alpha_w\bar F$，其中 $\alpha_w=\alpha/\overline{iw}$。以真实反射后的系数为准，向双环以外延零。$\alpha_w\in L^\infty_c(\mathbb C)$，距零、无穷都有空隙。用面积测度的 Cauchy 逆 $\mathcal C f(w)=\pi^{-1}\int f(\zeta)/(w-\zeta)\,dA(\zeta)$，并置 $C_* f=\mathcal C f(w)-\mathcal C f(1)$，锚 $w=1$ 在反射圆上。任取 $p>2$，对支撑在这个固定闭双环的 $f$，$C_* f$ 一致有界、有正 Hölder 模、在支撑附近属于 $W^{1,p}$，且有有限的无穷远极限；范以 $C_{p,T}\|f\|_{L^p}$ 控。这些界由 Cauchy 核局部积分、其平移差估计和普通 $L^p$ 奇积分得。特别在紧化球的连续函数范中上述有界集相对紧。选这个归一可在双环整个周期上无分支地工作，也不必把两侧真实解的法量分别归一。

对已有实场 $F$，令
$$
 s=C_*[\alpha_w\,\overline F/F],\qquad h=e^{-s}F.                        \tag{2}
$$
只在原双环取商；$F=0$ 处约定该商为零。因 $\bar\partial F=\alpha_w\bar F$，乘积弱法则和 Weyl 引理给 $h$ 在双环全纯。取零商也适用于零解。$\|s\|_\infty\le C$，常数完全独立于数据的节点和振幅。反射是 $w\mapsto 1/\bar w$。函数 $\overline{s(1/\bar w)}$ 对真实右端满足与 $s$ 相同的 $\bar\partial$ 方程；这是原 $z\mapsto\bar z,\ F\mapsto\bar F$ 在整个双环的导数换算，外部零延在反射下亦交换。两者在 $w=1$ 同为零且在球上有界，故差为零。于是 $s$ 与 $h$ 在 $x=0$ 都是实的。这里和下文 $s,h,F$ 在 $y$ 上都严格 $2\pi$ 周期。

反向给任一在双环全纯的非零 Laurent 多项式 $h(w)$，假定 $h(1/\bar w)=\overline{h(w)}$。求
$$
 s=C_*\!\left[\alpha_w\,\frac{\bar h}{h}\,e^{\bar s-s}\right].            \tag{3}
$$
有限零点置商零；区外右端为零，$0,\infty$ 的 Laurent 极点无碍。右侧对 $s\in C(\widehat{\mathbb C})$ 连续且在一个统一闭球中取值，因为 $|e^{\bar s-s}|=1$；上面的 Hölder 界给紧性。Schauder 给定点。若有两解，差 $v$ 满足 $|\bar\partial v|\le 2|\alpha_w|\,|v|$。在 $v\ne0$ 取 $B=(\bar\partial v)/v$、余处置零，由该不等式 $\bar\partial v=Bv$ 几乎处处。于是 $v e^{-\mathcal C B}$ 是整个平面上有界全纯，又在 $w=1$ 为零，故 $v=0$。由相同唯一性与反射得 $s(1/\bar w)=\overline{s(w)}$；反射后的定点满足 (3)，因为分布方程、球上有界、锚零等价于原 Cauchy 公式。若 $h_n$ 属同一有限 Laurent 空间、收敛到非零 $h$，$\bar h_n/h_n\to \bar h/h$ 在支撑上几乎处处且一致有界。各 $s_n$ 在球上相对紧，偶合支撑上的 $L^p$ 收敛与 (3) 给每个极限为唯一 $s_h$。故这个归一连续，且 $s_{-h}=s_h$。

所得 $F_h=e^{s_h}h$ 在双环解原式，在零圈为实。回到 §1 的实闭形式，由其在 $x=0$ 的周向分量为零得到唯一单值 $u_h$，取该圈常数为零。具体可写 $u_h(x,y)=\int_0^x\Re F_h(v,y)/\sqrt{\lambda(v,y)}\,dv$；其真实另一偏导为 $\Im F_h/\sqrt\lambda$。未另设共轭电位的周期为零：高度有此周期条件已经足够。$u_{-h}=-u_h$。此构造不要求左右两条物质边的原角标一致。经典相似原理与其拓扑逆的背景见 [Baratchart、Borichev、Chaabi，JEMS 18 (2016)](https://doi.org/10.4171/JEMS/634)；有孔域电导及其周期背景见 [Baratchart、Fischer、Leblond](https://arxiv.org/abs/1111.6776)。上面的反射、球锚及 (3) 的连续奇族为本环的显式证明。

## 3　两侧真实奇异值

上界先取 $2j$ 个固定标记 $y_k=k\pi/j$ 于零圈，限制 $F(0,y_k)=0,\ k=0,\ldots,2j-1$。它们是实法导条件，核在 $H^1$ 中闭、实余维至多 $2j$。由 (2)，全纯 $h(z)$ 在这些点均为零；若 $h$ 恒零直接成立。其余场的
$$
 h_1(z)= h(z)/\sin(jz)
$$
在整个双圆柱全纯且单值，因为分母的所有圆柱内零点就是这些简单点。在 $x=\pm T$，有 $|\sin(jz)|\ge\sinh(jT)$，反射两边的 $F$ 范相同，$\|s\|_\infty$ 已付。全纯圆柱两边的 $L^2$ 均界其中央 $L^2$：展开 $h_1=\sum a_k e^{ikz}$，两边平方范的平均为 $\sum|a_k|^2\cosh(2kT)$（角测度归一），即得
$$
 \|F(0)\|_2\le C\|h_1(0)\|_2\le C[\sinh(jT)]^{-1}\|F(T)\|_2.
$$
在光滑 $g$ 下可取真实端迹，Lipschitz $\lambda$ 也足：局部到边的 $W^{2,p}$ 估计来自平 Laplace、真 Dirichlet 和有界一阶漂移。一般 $H^1$ 数据可在上述约束的闭核中用光滑数据逼近。理由是有限维观测对全空间连续，从稠密光滑数据选取其像的基，在通常光滑近似上减去各趋零观测的这组修正。于是 (1) 的上界由实 Hilbert 极小极大式成立。也直接说明 $K$ 紧，因为这些有界余维核的算子范趋零。点标记数 $2j$ 决定实奇异值下标，不能把一个实法量当两个独立复条件。

下界令 $h(y)$ 遍历次数 $\le j$ 的全体实三角多项式单位 $L^2$ 球面，即 $S^{2j}$（实空间维数 $2j+1$）。作其唯一 Laurent 延拓及 (3)，记 $g_h=u_h(T,\cdot)$。这个到 $H^1$ 的映射连续奇；径积分给函数值、外圈 $\Im F_h/\sqrt\lambda$ 给角导，皆随 $h$ 连续。在零圈及任意中间圈，
$$
 \|K g_h\|_2=\|\sqrt\lambda F_h(0)\|_2\ge c,\qquad
 \|F_h(x)\|_2\le C\|h(x)\|_2\le C e^{j x},\qquad 0\le x\le T .
$$
故用实际径积分及外角导 $\|g_h\|_{H^1}\le C(1+T)e^{jT}$。特别 $g_h$ 从不为零，否则实 Dirichlet 唯一性与第一不等式冲突。给外数据空间中任意余维 $\le 2j$ 的闭线性子空间 $E$，取 $g_h$ 到 $E^\perp$ 的实正交投影，并把不足的坐标补零。这是 $S^{2j}\to\mathbb R^{2j}$ 连续奇映射。Borsuk–Ulam 保证某个 $h$ 使其为零，即真实非零 $g_h\in E$。对每个这样的 $E$，$\|K|_E\|\ge c e^{-jT}$，对 $E$ 取下确界给 (1) 的下界。没有把 $g_h$ 族认作线性子空间，亦没有仅从某个单一扭向的传递得到其余方向。作为归一检查，在常电导时非零 $j$ 的模为 $\lambda j/(\sqrt{1+j^2}\sinh(jT))$，两个真实方向相同；常角是另一个非零传递。

特别当两侧物理域用同一全圈反射保偶、且等温角已选反射轴，可另限偶边值：此时 $F(x,-y)=\overline{F(x,y)}$。上界取关于零对称的 $2j$ 个等距非固定点（如 $\cos jy$ 的零），只需 $j$ 个独立实约束；下界取实余弦多项式的 $j+1$ 维球族。两反射都固定锚 $z=0$，系数与 Cauchy 归一的唯一性保持该对称性，于是 $s_{j+1}$ 有同一指数。若真实两个角标没有这个共同反射，则保留 (1) 的整圈两倍计数。

## 4　相连正肩的实际合并与负腔接口

即使两条正肩紧邻，把它们分别测得的模数相加也可能低估完整指数。令 $D=M/\sqrt{\det M}$，把一整正环在物质圈 $\Gamma$ 切为两环，$\mathrm{cap}_1,\mathrm{cap}_2$ 是两真子环的 $D$ 容量。暂令 $\Gamma$ 等位，按串联能量极小得 $\mathrm{cap}_s=(\mathrm{cap}_1^{-1}+\mathrm{cap}_2^{-1})^{-1}$ 及其常值。令 $r_\Gamma$ 为这一分片解在 $\Gamma$ 的两向外 $D$ 密度通量之和。常值极小已给 $\int_\Gamma r_\Gamma=0$。设 $\Lambda_i$ 为本侧在 $\Gamma$ 的真实 $D$ Dirichlet–Neumann，另一端取零。其和在 $H^{1/2}\to H^{-1/2}$ 严格正且可逆，因两外端的 Dirichlet 和两侧迹提升、Poincaré 给能量上下界。放开全部真正接圈值 $\psi$ 后，能量准确增量为
$$
 2\langle r_\Gamma,\psi\rangle+
 \langle(\Lambda_1+\Lambda_2)\psi,\psi\rangle .
$$
因此全环实际 $\mathrm{cap}=\mathrm{cap}_s-\langle r_\Gamma,(\Lambda_1+\Lambda_2)^{-1}r_\Gamma\rangle$，$T\ge T_1+T_2$，等号恰在该物质缝是全环的一个容量等位圈时。这一差额可用实通量和两真 Dirichlet 解计算。它使用等温结构的 $D$，不是把 $D$ 或其通量替换进物理 $M$ 的有号 Jacobi 方程。先合并所有相连的严格正肩再应用 (1)，中间缝不消失任何额外角频。

若隔着真正负腔，来自 $M$ 的其余接口方程必须保留。以一正环的内、外真 Dirichlet 数据 $(v,h)$ 为例，其完整外向通量可写成 $(\Lambda_{00}v-K_* h,\ \Lambda_{11}h-K_*^{\,t}v)$，其中 $K_*$ 为按真实密度取负号的跨边 DN，$t$ 表 Dirichlet–通量对偶下的转置。之前的 $H^1\to L^2$ 只为度量奇异值；若改变这两个 Sobolev 范，Riesz 对偶亦应改。相邻区若确有同一标记下的有号 DN $L$，界面通量平衡要求 $(L+\Lambda_{00})v=K_* h$；若该区只能给 Cauchy 关系，必须直接把 $(v,-\Lambda_{00}v+K_*h)$ 限在那个关系内。真负腔的有限核、伴随条件、两个 Cauchy 端迹均没有在此式中消去。即便已知 $K_*$ 的全部奇异值，$L$ 和下一正环的实际左右奇函数基仍可相对转动，不能把 (1) 的指数逐腔相乘作为全帽逆。当前结论是单张真实非轴试面上一个严格正整环的准确定量传递；两真硬帽、所有负腔与共反射低核的同时安装，以及任何有限非零角的闭壳物理门，仍须原方程解决。
