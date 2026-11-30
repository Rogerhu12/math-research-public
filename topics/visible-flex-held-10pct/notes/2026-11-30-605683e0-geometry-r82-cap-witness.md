# R82 实际闭族的固定双帽、加柱下界和整柱见证上界

2026-11-30。沿用 [R82](../results/R82-actual-marked-closed-family-all-time-geometry.md) 的上下 canonical 帽和完整曲面，把相位连续地从零走到 $L=\pi/3$。帽中各取含极点的小材料子盘，取两盘的并作逐点固定的 $H$；两帽的材料角固定。原闭族在每一相位的几何与 [R90 全相位度量](../results/R90-complete-closed-all-phase-metric.md) 均已证明。于原短柱中间另插全长 $.076$ 的同材料弧长直柱，半长 $h=.038$。全图得到

$$D\le2.4610166810388336,\qquad \operatorname{reach}/D>.03303545,\qquad \delta_{\rm hold}/D>.04834705.$$

在这一闭族中，**整个中央柱上任一点**到任一其他相位整曲面的距离都小于 $.069131D$。因此单靠改柱长或在柱上移动见证点只可得到低于 10% 的证书。这一上界未覆盖两端其余曲面。以前缀内部点作见证仍须独立计算。另插柱所定的新完整度量无固定问题细化证据。

## 同场赤道的两轴支撑差

[原始同场 oracle](2026-11-28-new-prefix-continuous-geometry.json) 的 SHA-256 为 `afc6d7b3f2688aea7d38b9a90805f65fd54983c61b9a5df8d9705dd0904f8bf4`，source run `1ad16826…` 与 R79、R82 相同。取其完整 24 个准确 $a_j$、准确 $S,b,k,\lambda$ 和已证 $\beta\in(.7287,.7288)$。原核的曲率半径 $\rho=1+\sum(1-9j^2)a_j\cos(3j\phi)$，有 $\rho\ge .496$、$\rho\le 2-.496$，并有 $k+.46<1/(2-.496)$。有 $\kappa_0=1/\rho$。R84 的严格反射和三重对称使 $\Gamma_\lambda(0)=r_0$、$\Gamma_\lambda(L)=r_L e^{iL}$。从 $\Gamma'_\lambda=i e^{i\phi_\lambda}$ 得

$$r_0-r_L=\int_0^L f(\phi_\lambda(u))\,du,\qquad f(v)=\sin v-\cos v/\sqrt3.$$

在 $[0,L]$ 上 $f$ 递增且 $f'\le 2/\sqrt3$。取 $c=.46$、$v=L-S-b$。在 $[0,v]$ 上 $W=1$。由 $\kappa_0\ge k+c$ 和 $\beta\ge c$，R53 的曲率积分给

$$\phi_\lambda\ge(1-\lambda)\phi_0+\lambda ku+\lambda c\min(u,v).$$

右侧不超过 $\phi_0$。零参数两轴支撑差恰是 $2\sum_{j\ {\rm odd}}a_j$。用 $du=\rho(\phi)\,d\phi$ 积分 $\phi_0$，得真两轴支撑差下界

$$r_0-r_L\ge 2\sum_{j\ {\rm odd}}a_j-\frac{2\lambda}{\sqrt3}
\left[\frac{1-k-c}{2}L^2+\frac c2(S+b)^2+
\sum_{j\ {\rm odd}}\frac{2(9j^2-1)}{9j^2}a_j\right]>.1189829126.$$

有理向外标量可直接用 $L<355/339$、$2/\sqrt3<200000/173205$。括号小于 $.405713429$。以初态的 $r_0$ 为见证点，末态整条赤道的水平支撑是 $r_L$。[R118](../results/R118-equatorial-distance-after-reflected-column-insertion.md) 给整面距离至少 $\min(r_0-r_L,h+10/123)$；[R111](../results/R111-reflected-column-reach-and-threefold-diameter.md) 保全相位 reach 且增加直径至多 $2h$。结合 R82 的原 $D$ 得上表。实际帽的极点高度还可由 R82 的全图支撑 $>.642$ 给出，因此 $\operatorname{diam}F_0(H)\ge2(.642+h)>.2D$。新柱保留三重旋转、水平镜像、非圆的唯一赤道截线和两极 canonical 帽的 germ。对此增柱后的同一族逐项使用 [R108](../results/R108-two-fixed-phase-euclidean-witnesses-by-cap-symmetry.md)，取路径内的三个相位 $0,9/40,9/20$，至少有一个正相位与初态全欧氏不全等。

## 所有柱上见证和所有相位

同一实际曲率公式给 $|\phi_\lambda-\phi_0|\le\lambda L\max(\beta,1/\rho_{\min}-k)<.00380329$。上述端点积分也给 $r_0=\int_0^L(\sin\phi+\cot L\cos\phi)du$，故在同一材料弧长下，两核心的位置差至多 $e=(1+2/\sqrt3)L\cdot .00380329<.008582$，反射与三重协变覆盖全圆。原核支撑函数处处距单位圆支撑至多 $\sum|a_j|<.060549$。用上段未截断有理数字得 $\sum|a_j|+e<.069131$。于是任意两个相位的严格凸核心的支撑函数之差至多 $2(.069131)$。对两个闭凸域，边界的 Hausdorff 距离也由此控制。域外点可作最近凸投影；点若处于另一个域内，从此点向自身外支撑法线行进该距离就可遇到对方边界。在同一柱高应用这个平面界，给到整曲面的上界。任何柱长均含周长 $2\pi$ 的严格凸赤道，其平均方向宽度为 $2$，所以 $D\ge2$，从而得到所述比例。
