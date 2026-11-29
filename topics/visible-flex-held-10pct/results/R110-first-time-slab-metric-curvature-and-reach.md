# R110. 同一材料线性时间弦的首段证书与真实短窗圆柱预算

2026-11-29。对 R98 的 **Cartesian 线性时间插值本身**，本文证明只须相邻两端的一阶导差、诱导联络差和原来的静态几何预算，即可直接控制插值上的度量、主曲率、嵌入与 reach。R54 相位作用使整个等距时间网格只须检查**首时间段**的全空间域。实际计算了 R107 显式短窗种子圆柱的五层区间预算，并将定理用于 R82/R90 真实历史闭图。短窗前缀、扰动尾与标记后的真实闭图尚未返回；本条没有声称得到了目标闭族。

## 1. 一对端点的内蕴估计

设同一个共二 jet 的定向闭球面图册上有两张 $C^2$ 图 $X_0,X_1$ 和同一个正定度量 $g$。给定端点中心 $c_0,c_1\in\mathbb R^3$，它们各自在**全图**上统一使用。令 $L=DX_0,\ M=DX_1$，$G_0=L^TL,\ G_1=M^TM$。对 $j=0,1$ 支付下列一致界：
$$
\|G_j-g\|_{g,\mathrm{op}}\le\eta<1,\qquad
|X_j-c_j|\le R,\qquad (X_j-c_j)\cdot n_j\ge\sigma>0,\qquad
\max_i|\kappa_i(X_j)|\le K.
$$
两端法线使用同一材料定向。对所有 $g$ 单位向量 $w$，另付
$$
|(L-M)w|\le d,\qquad
|(\nabla^{G_0}-\nabla^{G_1})(w,w)|_g\le s.
\tag{1}
$$
第二项是两个**端点各自诱导度量**的 Levi-Civita 联络之差，是张量；在同一坐标中用 $\Gamma_0-\Gamma_1$ 求其分量。取 $d^2<1-\eta$。

对 $a=1-v,\ b=v,\ 0\le v\le1$，令 $Y=aX_0+bX_1,\ J=DY=aL+bM,\ c=ac_0+bc_1$。则 $|Y-c|\le R$，有全段一致的
$$
\boxed{\quad
\eta_*=\eta+\frac{d^2}{4},\quad
\sigma_*=\sigma-\frac{Rd}{\sqrt{2(1-\eta)}},\quad
K_*=K+\frac{K d^2+d s}{4(1-\eta-d^2/4)}.
\quad}
\tag{2}
$$
若 $\sigma_*>0$，每张 $Y$ 是嵌入，并满足
$$
\operatorname{reach}Y(M)\ge\min(\sigma_*,1/K_*).
\tag{3}
$$
$K_*=0$ 时曲率倒数按 $+\infty$ 理解。完整初始 $D$ 是所选族的 $t=0$ 直径；含 $t=0$ 的插值网格准确保留它。也有每一段 $\operatorname{diam}Y(M)\le\max_j\operatorname{diam} X_j(M)$，因为对任意同一材料点对可直接施以三角不等式。

**证明。** Gram 恒等式
$$J^TJ=aG_0+bG_1-ab(M-L)^T(M-L)$$
给 $\|J^TJ-g\|_{g,\mathrm{op}}\le\eta_*$ 与 $|Jw|^2\ge1-\eta_*>0$。取连续的定向法线 $n$。任一端点 0 的单位切向量为 $Lw'$，其中 $|w'|_g\le1/\sqrt{1-\eta}$，而 $n\cdot Jw'=0$。故 $n$ 在端点切平面的投影长度不超过 $bd/\sqrt{1-\eta}$，端点 1 的界同理以 $a$ 代 $b$。这两个量严格小于一，各自夹角从对应端点的零角连续变化，因而均为锐角或零。由 $|n-n_j|\le\sqrt2\,\sin\angle(n,n_j)$ 得
$$
(Y-c)\cdot n\ge\sigma-2\sqrt2\,ab R d/\sqrt{1-\eta}\ge\sigma_* .
$$
这里 $\sigma$ 是相对于该端点共用中心和**单位**外向法线的支持量。若 $\sigma_*>0$，连续定向亦由正支持确定为外向。中心为共享端点中心的线性插值，旋转不同的组件未另选中心。

在一个固定材料坐标中对坐标向量 $w$ 用 Gauss 公式
$$D^2X_j[w,w]=II_j[w,w]\,n_j+DX_j\,\Gamma_j(w,w).$$
后一项在两端加权后，减去新切向量 $J(a\Gamma_0+b\Gamma_1)(w,w)$，所余准确是 $ab(L-M)(\Gamma_0-\Gamma_1)(w,w)$。这也说明计算 (1) 时可分别由 $G_j^{-1}(DX_j)^TD^2X_j$ 得到 Christoffel 分量。对法向分量有
$$
|n\cdot D^2Y[w,w]|
 \le K(a|Lw|^2+b|Mw|^2)+abds
 \le K|Jw|^2+ab(Kd^2+ds).
$$
用 $|Jw|^2\ge1-\eta-d^2/4$ 除，再在 $w$ 上取上下 Rayleigh 商，得 (2)。这里没有把 $\Gamma_0$ 或 $\Gamma_1$ 单独当作张量，也无需以全坐标 Hessian 的大范数支付法向旋转。各空间接缝在固定材料图册中的相同二 jet 在线性组合中仍相同。最后直接应用 [R23 §7 的正支持闭球面引理](R23-shared-jets-closed-c2-geometry.md)，以中心 $c$ 作同一个全空间平移，即得 (3)。

## 2. 首时间段覆盖整条插值

记 $R_\theta$ 为绕竖轴的三维旋转，$O$ 为 R54 圆心的水平向量。令 $c_\alpha=O-R_{k\alpha}O$。按 [R54 式 (3),(6)](R54-transverse-held-arc-and-short-cylinder-window.md)，在**物理材料角** $u$ 中，握持后两类图分别为
$$
F_\alpha-c_\alpha=R_{k\alpha}A(s,u-\alpha),\qquad
F_\alpha-c_\alpha=R_{-(1-k)\alpha}B(p).
\tag{4}
$$
前者覆盖中央柱、前缀和随相位平移的尾；后者覆盖相位前已逐点固定的帽、极点 Cartesian 图以及旋转背景不动的部分。可用极坐标的旋转背景若写成第一类，也有 $A(s,u)=R_uA(s,0)$，两种表示一致。实际两半的固定竖向平移已包括在 $A,B$ 中。第一类的相应 $g$ 对 $u$ 平移不变；第二类无需对 $g$ 作角平移。

令 $\alpha_i=i\Delta,\ \Delta=\Omega/N$，对每个材料点按第一节构造 $P_N(i,v)=aF_{\alpha_i}+bF_{\alpha_{i+1}}$。第一类扣去 $ac_{\alpha_i}+bc_{\alpha_{i+1}}$ 后等于首段在 $u-\alpha_i$ 的弦再施 $R_{k\alpha_i}$；第二类等于首段弦再施 $R_{-(1-k)\alpha_i}$，材料点不移。旋转保持法线内积与曲率；材料平移对第一类保 $g$，因而也把两个端点的诱导联络差按张量拉回。正则 Cartesian 尾图也可将材料平移写成材料平面旋转，计算 (1) 时两端须先在同一材料标架求值。因此一份完整首段的 (1) 即覆盖全部 $N$ 段。各片的中心均是上述同一 $ac_{\alpha_i}+bc_{\alpha_{i+1}}$，无需为各片的旋转因子寻找单一旋转。

若已有原完整图的静态 $R,\sigma,K,\eta,D$，只须再给**同一图**的两个全域标量 $d,s$。也可逐片计算 (2) 再分别取最小支撑与最大曲率、度量误差。若希望一份静态全域扫描支持任意 $N$，取实际 $V\ge\|\partial_tDF\,g^{-1/2}\|_{\rm op}$，可令 $d=V/N$。设 $g$ 在每张图上 $C^1$；以 $E$ 界住所有 $g$ 单位方向上的 $|(\nabla^g_wG_\alpha)(z,q)|$。由 Koszul 差公式
$$
2G_\alpha((\nabla^{G_\alpha}-\nabla^g)(w,w),z)
 =2(\nabla^g_wG_\alpha)(w,z)-(\nabla^g_z G_\alpha)(w,w)
$$
得 $\|(\nabla^{G_\alpha}-\nabla^g)(w,w)\|_g\le3E/[2(1-\eta)]$，故可取 $s=3E/(1-\eta)$。$V,E$ 均只需原图的空间零至二阶 jet 与 $g$ 的一阶数据；第一类用 (4) 对物理角微分，第二类只微分刚性旋转。不要从微小的 $\eta$ 推断 $E$ 微小。若两个端点都精确等于同一度量，其 $s=0$。

即使暂时没有率，固定真实场的 $C^2$ 相位连续性在紧空间域上一致，$d,s\to0$。完整坐标曲线 $t\mapsto P_N(t)$ 在 $C^2$ 中连续，且 $\sup_t\|P_N(t)-F_t\|_{C^2}$ 不超过原场的 $C^2$ 连续模在 $1/N$ 处的值。有数值 $C^2$ 精度要求时仍须量化该模或用 [R98](R98-linear-time-refinement-complete-c2-and-relative-metric.md)。各空间层同一 $g$ 的径向/频率误差下降须来自该场的实际独立层，(2) 只支付时间弦。已有逐点固定的 $H$ 与两个端点的整像在 $P_N$ 中准确保留。

## 3. R107 显式短窗种子的真实有限时间层

采用 [R107 实际 2048 盒补偿区间](../notes/2026-11-29-f9f458c8-math-actual-circle-chord-2048.json) 和同一接受 run 的 48 个 binary64 支撑系数。$A=\sum_j(9j^2-1)|a_j|$ 按精确二进制值求和。$\beta>0$ 且 $1/(1+A)>k=1/2$，所以短窗 $\lambda=1$ **已构造核心本身**的曲率有
$$
k\le\kappa\le K_c:=\max(k,(1-A)^{-1}+\beta_{\rm up})\le2.994675671541.
$$
在它的直柱上，两端 $G_j=dz^2+du^2$，故 $\eta=s=0$。竖直切向量相同，单位水平切向量的未取模转角为 $k\Delta-\int_{u-\Delta}^{u}\kappa(v)\,dv$，由 $2|\sin(x/2)|\le|x|$ 得 $d\le(K_c-k)\Delta$。[R87 §4](R87-single-gentle-ramp-half-curvature-held-window.md) 的等边三角形界给共中心支持量 $>\tfrac35$；三重轨道和周长界给水平半径 $\le2\pi/(3\sqrt3)<1.21$，柱半长 $\le.005$ 时可取 $R=1.215$。

在第二类刚性旋转片上，首段弦关于共中心是水平二维复数乘法 $a+b\exp(-i(1-k)\Delta)$ 与竖直恒等的直积。水平奇异值 $m\le1$，且 $m^2\ge1-[(1-k)\Delta]^2/4$。设此线性算子为 $T$，则 $n_T=T^{-T}n/|T^{-T}n|$，$1\le|T^{-T}n|\le1/m$，从而支持量至少 $m\sigma$，任一实际主曲率模至多 $K/m^2$。在静态精确诱导目标 $g$ 的这些片上，度量误差至多 $1-m^2$。这适用于 [R67](R67-universal-threefold-marker-and-euclidean-noncongruence.md) 的准确帽及 [R58](R58-q060-valley-background-height-and-curvature.md) 的准确未扰动旋转背景。表中内环值要求其真参数、高度和最终居中放置仍满足 R58 的 $\sigma>.087,\ K\le8$；帽值要求 R67 的实际高度 $Z\ge.1$、半径与幅度界。未把扰动尾当作精确背景。

$\Omega=61/100,\ N=1024$ 的全空间/全段单侧数如下。脚本另实际算了 $256,512,2048,4096$ 四层。

| 组件与前提 | 固定 $g$ 误差上界 | 单位支持量下界 | 主曲率模上界 |
|---|---:|---:|---:|
| R107 已构造短窗种子柱 | .000000552113 | .598723251811 | 2.994677324941 |
| R67 规范帽，在所述高度和参数下 | .000000022179 | .099699998894 | .025200000559 |
| R58 未扰动内环，在所述放置下 | .000000022179 | .086999999035 | 8.000000177432 |

当 $D\le2.69004$，目标绝对 reach 是 $.0807012$ 即 $201753/2500000$，相应曲率上限 $2500000/201753=12.391389471284\ldots$。上表三类组件的充分预算均通过 $N\ge1024$；完整全局 reach 仍需每一个其余组件与公共 $C^2$ 接缝。若完整真实直径上界更小，(3) 应比较 $K_*$ 与 $1/(.03D_{\rm up})$、$\sigma_*$ 与 $.03D_{\rm up}$，不必用旧报表的固定分配 $12.3$ 拒绝真实曲率。只有在相同实际闭图上重新包住所需量，这种收紧才是实际证书。柱长在选定物理输入时可以使用 R54 允许的更小正长度以缩小 $D\le D_0+\ell$ 的成本；它不会降低未改前缀的曲率，随后须冻结选定长度和全部物理度量。[R108](R108-two-fixed-phase-euclidean-witnesses-by-cap-symmetry.md) 的非全等证据不需要另选柱长以排除活动矩抵消。

## 4. 已有完整闭图上的实际严格推论

[R82](R82-actual-marked-closed-family-all-time-geometry.md) 与 [R90](R90-complete-closed-all-phase-metric.md) 提供同一真实 $\lambda=.002$ 老图的所有节点相位 $R<1.193,\sigma>.64,K\le12.3,D<2.386$，并给 $\eta=9.9712858511\ldots\,10^{-7}$ 的严格有理上界（计算读取准确分数）。该老族在其原居中坐标中有相同的连续相位结构，中心可始终取零，无需假设它具有准确圆弧或 R54 握持图。由紧性及 $C^2$ 相位连续性，所有充分大的 $N$ 均有 $d\le10^{-4}, s\le1$。代入真实静态预算与这两个充分阈值，(2)–(3) 对**全部这样的完整线性时间插值**给出
$$
\eta_*\le .000000999629,\quad
\sigma_*\ge .639915642118,\quad K_*\le12.300025030776,\quad
\operatorname{reach}/D\ge .034074035020 .
$$
这是在实际已有完整场上得到的定量时间余量。没有从旧回执推断满足阈值的首个有限 $N$；同样没有将老场的曲率或直径转给短窗新场。

从仓库根复算全部实际表值。脚本的四个输入均固定 SHA-256，平方根用整数平方根按 $2^{-90}$ 向外包围，小数分别向下/向上输出。对已取得的同一完整场实数，也可用第二个入口，参数次序是 $R,\sigma,K,\eta,d,s,D_{\rm up}$；该入口只传播给定界，不能验证其全域来源。

~~~bash
python topics/visible-flex-held-10pct/scripts/geometry_f9f458c8_time_chord.py
python topics/visible-flex-held-10pct/scripts/geometry_f9f458c8_time_chord.py --whole 1.193 .64 12.3 .00000099713 .0001 1 2.386
~~~

[复算源](../scripts/geometry_f9f458c8_time_chord.py)；[实际五层完整输出](../notes/2026-11-29-f9f458c8-math-first-slab-transport.json)。短窗 final BVP、own physical-H 真尾与带帽全图、准确共同 $g$ 的真实空间加密仍待实际数据。
