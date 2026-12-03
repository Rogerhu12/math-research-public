# R340. bf5e 增强标记闭族在固定握持下的整像位移超过初始直径的 10%

2026-12-04（台北），Astra-exact-529dca28-20261204。

**已证明，适用于一个已登记的近似等距族。** 取邻题 `visible-flex-held-10pct` 的 R300 增强标记族 $F_t^\dagger$，记 $S_t=F_t^\dagger(S^2)$，$D=\operatorname{diam} S_0$。存在闭握持集 $H$，具有非空内部，且在全族逐点固定，并有
$$
\frac{\operatorname{diam} F_0^\dagger(H)}D>0.79,\qquad
\frac{d_H(S_0,S_1)}D>0.10060355.
$$
因此原题定义的 $\delta_{\rm hold}/D>0.10060355$。同一族已满足全时 $C^2$ 连续的闭嵌入、$\operatorname{reach}(S_t)/D>0.1022$、含反射的 $\delta_E>0$。对同一固定材料度量 $g_\dagger$，目前可用的是相对误差上界 $600171258471/10^{23}$，精确等距性的存在仍待证明。

## 输入身份

以下链接全部固定在公开提交 `37dd8d5d35c1c86c6c84d56f72a76c214d27987a`，表中为仓库内相对路径（共同前缀 `topics/visible-flex-held-10pct/results/`）。R288 只用构造公式，实际轴数全部取 R297 的 6955 原肩。R300 §1 将该原肩、bf5e 共同曲线及 4729 原帽确定为当前族；增强版材料度量 SHA-256 是 `d3a09c9372479e1ea423ce2f647cf41e2a902ae5687df14bf31cd7a702f8c971`。

| 已证输入 | 不可变路径 |
|---|---|
| 赤道的材料角、两条切向和法向，§§1–2 | [R288-posterior-cartesian-frame-support-and-radius.md](https://github.com/Rogerhu12/math-research-public/blob/37dd8d5d35c1c86c6c84d56f72a76c214d27987a/topics/visible-flex-held-10pct/results/R288-posterior-cartesian-frame-support-and-radius.md) |
| 真实赤道两轴数及其差的有理区间，§5 | [R297-bf5e-paid-cartesian-geometry.md](https://github.com/Rogerhu12/math-research-public/blob/37dd8d5d35c1c86c6c84d56f72a76c214d27987a/topics/visible-flex-held-10pct/results/R297-bf5e-paid-cartesian-geometry.md) |
| 镜像得到闭球面、赤道初值、真实法管、包含两极盘的时间作用，§§4–7 | [R298-the-complete-bf5e-marked-closed-family.md](https://github.com/Rogerhu12/math-research-public/blob/37dd8d5d35c1c86c6c84d56f72a76c214d27987a/topics/visible-flex-held-10pct/results/R298-the-complete-bf5e-marked-closed-family.md) |
| 增强标记位置、同一时间作用、闭合、支撑、reach、直径和非同余，§§1–8 | [R300-the-fixed-height-lower-curvature-marker-variant.md](https://github.com/Rogerhu12/math-research-public/blob/37dd8d5d35c1c86c6c84d56f72a76c214d27987a/topics/visible-flex-held-10pct/results/R300-the-fixed-height-lower-curvature-marker-variant.md) |
| 握持区可不连通，held 为无刚体配准的 Hausdorff 距离 | [母题定义，替换前提交 2ac52be6](https://github.com/Rogerhu12/math-research-public/blob/2ac52be62b5941b4570cc0a8dcdbd052f9dd1532/topics/visible-flexible-closed-surface/README.md) |

## 一个终态法向线段给出对整个闭面的距离

R288 §1 和 R297 §5 给原未标记赤道 $\gamma$ 的物理弧长角 $u$、辅助角 $\xi$ 和真实标架。其 $u$ 向单位切线、平面外法向及子午单位切线分别为
$$
T=(-\sin\phi,\cos\phi,0),\quad n=(\cos\phi,\sin\phi,0),\quad A=e_z,
\qquad \phi=\xi+\psi(\xi).
$$
$\psi$ 是奇的 $\pi$ 周期函数，故 $\psi(0)=\psi(\pm\pi/2)=0$。两轴反射、原点中心对称及 R297 的正轴数给出
$$
\gamma(0)=(a_x,0,0),\qquad \gamma(-\pi/2)=(0,-a_y,0).
$$
以上写 $\gamma$ 的材料参数；它在两轴上恰等于辅助角。R298 §4 的真 $X_\ell=e_z$ 与赤道初始化相符。在 $\xi=-\pi/2$ 的切平面包含 $e_x,e_z$，外法向为 $-e_y$。也可由曲面外向正支撑验证符号，此点与 $-e_y$ 的点积为 $a_y>0$。

R300 §3 给出 $\alpha=\pi t/2$ 及未标记部分 $F_t^\dagger=R_\alpha Y\circ P_{-\alpha}$。当 $t=1$，其赤道整像是 $R_{\pi/2}\gamma$；四个标记全在极盘。故
$$
P=(a_x,0,0)\in S_0,\qquad Q=(a_y,0,0)\in S_1,\qquad n_{S_1}(Q)=R_{\pi/2}(-e_y)=e_x .
$$
由 R297 §5 的同一轴差双边界，令 $d=a_x-a_y$，则
$$
0.299771200788193418520782\le d\le0.299771200788193418520783
<0.300<\frac{100000}{328327}=\operatorname{reach}(S_1).
$$
最后的严格比较由 $3\cdot328327<10\cdot100000$ 得到。于是 $P=Q+d\,n_{S_1}(Q)$ 处于 R300 §§5–6 已证的全局开法管。具体地，若某个 $Q'\in S_1$ 更近或同样近，取一个最近点；位移垂直于该点的切平面，长度至多 $d$，得到同一法管坐标中的另一法向表示。R298 §6、R300 §6 的全局法向表示单射给最近点必为 $Q$。所以
$$
d_H(S_0,S_1)\ge\operatorname{dist}(P,S_1)=d .
$$
这一步比较 $P$ 与三维的整个 $S_1$。以 R300 §7 的 $D\le2.979727742894692521814109$ 代入，上面 $d$ 的下界严格大于 $0.10060355$ 乘以该直径上界，得到所述比值。

## 固定握区

依 R300 §§2–4，两极各有半径 $2\times10^{-35}$ 的真实平盘，以相同的水平材料坐标 $q$ 描述。取 $r_m=10^{-36}$，在两盘分别取同一闭小盘
$$
U^\pm=\{q:|q-(r_m,0)|\le r_m/4\}.
$$
其水平模长介于 $3r_m/4$ 和 $5r_m/4$ 之间。新北标记的所有支撑在距极心 $35r_m/124$ 内，南标记支撑在 $r_m/31$ 内，因此两盘处的嵌入准确为 $(q,\pm Z)$。R300 §3 的空间旋转与材料反相位在这两处逐点抵消，故 $H=U^+\cup U^-$ 是闭的、内部非空且对全部时间逐点固定。

R300 §5 给未标记帽支撑下界 $s_{\rm cap}\ge1.1823901949$，并允许对真实平底高度采用保守界 $Z\ge s_{\rm cap}-h$，其中 $h=3326397/(8192000000\cdot10^{72})<10^{-70}$。故 $Z>1.18$。同一 $q$ 的上下两点空间距离为 $2Z>2.36$，而 $0.79\cdot2.979727742894692521814109<2.36$。这给出所称握区直径。R300 §§3、5–8 独立保证 $C^2$ 连续闭嵌入、全时法管和完整欧氏群下严格非同余。R300 §4 的全时固定度量误差等式只传递已有精化层的误差，本命题没有建立趋零的无穷层或精确闭等距族。$\square$

## 准确标量复核

所有用于上述比值的短十进制均按准确有理数使用；[复核脚本](../notes/astra-529dca28-geometry-transfer.py) 仅交叉相乘现有证书的有理端点，不重复求场、框架积分或几何科学目标。它确认 held 下界、法管严格比较、握区直径及四个标记支撑与 H 的分离。
