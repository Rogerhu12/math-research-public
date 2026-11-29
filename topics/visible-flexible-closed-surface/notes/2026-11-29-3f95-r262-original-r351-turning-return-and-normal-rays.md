# 整条原 R351 曲线的同度量内袖族和环面法偏移的正横截

令 $b=9/20,R=16/25,r=23/200$。所有 $0\le\tau\le1$ 下，真实接收内袖都具有同一度量 $ds^2+b^2du^2$，其中 $\tau=1$ 完整复制原 R351 的非圆角形。原中央、双臂、真实 g07 外供体与整个内袖已有下列可相加的几何界；待接的上桥仍要自己的完整证书和固定同一问题的真实细化。

## 准确的全部曲线

记 $U=\pi/3$。取 [R351](../results/R351-material-arclength-inlet-and-whole-rigid-shoulders.md) 的法角 $v(u)=.63u+a I_{w_*}(u)$。有 $v(0)=0,v(U)=U$，$\kappa=v'$ 非减且 $.63\le\kappa<3.620163$。故凸函数 $v$ 在其端点弦 $u$ 下。定义
\[
 \alpha_\tau=u+\tau(v-u),\quad
 A_\tau=\int_0^U\frac{\cos(U-\alpha_\tau)}{\sin U}\,du,\quad
 B_\tau=\int_0^U\frac{\cos\alpha_\tau}{\sin U}\,du,
\]
\[
 \gamma_\tau(u)=(A_\tau,0)+\int_0^u(-\sin\alpha_\tau,\cos\alpha_\tau)\,dq .
\]
在 $\gamma_\tau$ 的积分中 $\alpha_\tau$ 取在 $q$。第一矩使 $\gamma_\tau(U)$ 正好位于角 $U$ 的轴上，半径即 $B_\tau$。关于两端轴反射并按 $2\pi/3$ 旋转复制，两轴的圆弧开邻域保证无假接缝。整圈单位速、严格凸、总转数一。$A_0=B_0=1$，$A_1=A_*, B_1=B$ 为原 R351 高低轴。逐点比较给 $A_\tau\ge A_*$、$B_\tau\le B$。每个 $\alpha_\tau'$ 在半扇非减，曲率半径在法角内非增。[自由赤道稿](2026-11-29-3f95-r262-toroidal-free-equator-real-return-and-arms.md) 的 $h+h''=\mathcal R_0$ 和正 Dirichlet Green 核因而给整圈 $h=\gamma_\tau\cdot n_\tau\ge A_*$、$|\gamma_\tau|\le B$。

内袖 $Y(s,u)=(b\gamma_\tau(u),z_h-s),\ 0\le s\le z_h\le1.4$。精确 $V=-e_z,\ A=B_{su}=0$，余下三项是 $b\gamma_\tau,b\gamma_\tau',b\gamma_\tau''$ 及位置高度。$\tau=1$ 的形状、全部谐波和各处转率来自原 R351，未作有限模拟合。该分支数值直接取同一注册 donor.curve(u) 三个笛卡尔角导数。$\tau=0$ 为圆。真曲率随角为 $[1+\tau(\kappa-1)]/b$，圆基点上此函数的一阶变化不恒为零，故参数确实改变物理形状。所有 $\tau$ 的整袖与镜像接缝附近严格共度量。上桥目标冻结后可保留这个外禀自由度。

置 $\Delta=v-u$。$\partial_\tau^j e^{i\alpha_\tau}=e^{i\alpha_\tau}(i\Delta)^j$。对 $A_\tau$、平面原语和 $ie^{i\alpha_\tau}$ 直接求 $j=0,1,2$ 的导数；此外
\[
 \partial_\tau^j\gamma_\tau''=-e^{i\alpha_\tau}
 [\alpha_\tau'(i\Delta)^j+j(\kappa-1)(i\Delta)^{j-1}],
\]
$j=0$ 时省第二项。冷求解器有真实九导及其一、二阶形状列可用。

## 原供体与整个返回族的已付几何

内袖外法为 $-n_\tau$。$h_b=b\gamma_\tau\cdot n_\tau$，$\rho=|b\gamma_\tau|$ 满足
\[
 bA_*\le h_b\le\rho\le bB<.497,\qquad
 |\kappa_i|\le3.620163/.45<8.046<1/r .
\]
基面 $W_R\cdot\nu=(R-\rho)h_b/\rho\ge(R-bB)A_*/B>.117$。沿真法 $X_\xi=b\gamma_\tau-\xi n_\tau$、$|\xi|\le r$ 时
\[
 0<bA_*-r\le h_b-\xi\le\rho_\xi\le bB+r<R,\qquad
 W_R(X_\xi)\cdot\nu=(R-\rho_\xi)(h_b-\xi)/\rho_\xi>0.
\]
因此完整内袖每个法偏移均正横截，虽其 $\rho-r$ 可以小于 $R/2$。低袖到两个真实臂每一点的水平距离都大于 $.88278647-.497>.3857>2r$。$z_h\le1.4$ 的两个尺寸门亦落在 R351 原预算内。

原中央 $\rho>.881965,W_{347}\cdot\nu>.54252$ 给此 $R$ 下 $W_R\cdot\nu=(1-R/\rho)W_{347}\cdot\nu>.148$。真正 [R358](../results/R358-whole-gentle-donor-and-strict-same-metric-refinement.md) g07 外供体为全384片，末口 $1.046$，payload 5db6aaf166a1e43c03b1afde8d0e62847ca426b552fdb4a8ddf53a554fd67d90。原 $W_{347}\cdot\nu>.7841799623$，因此 $W_R\cdot\nu\ge W_{347}\cdot\nu-R>.144$。$|X_s|\le\sqrt{1+1.865606\,10^{-7}}$，在实际生产源 `3f95_short_arc_field.cjs::saveHarmonics` 中 $s=0$ 的非基线 P/V/A 行取零，原位置 $\Gamma+s e_z$ 的高度为零，局部真圆窗亦有 radialCircleZ(0)=0。于是有限场本身有 $z(0)=0$。由场自身 $|X_s|$ 界在全 $[0,1.046]$ 上积分即得 $|z|<1.04600010$，故 $|\lambda|<.25600010$ 且 $\rho>.52817986>.52817>R/2+r$。原双向曲率和尺寸账保持适用。

## 环面法管的母判据及一般过渡局部门

设 $X$ 为连通紧无边界有向 $C^2$ 浸入环面，所有点 $|\kappa_i|<1/r$。对每个 $|\xi|<r$，只要求 $X_\xi=X+\xi\nu$ 离轴且 $W_R(X_\xi)\cdot\nu>0$。若 $X$ 的流投影绝对度为一，完整环面嵌入、reach 至少 $r$。证明沿用自由赤道稿中抽象 $(d=\rho-R,z)$ 平面内的 $(d,\lambda(z))$ 流与圆周方位标记。每一 $X_\xi$ 都有原法向，正横截和紧性给到标号环面的有限覆盖。同伦下各层绝对度一，横截号固定即单层。沿同一条流不同 $\xi$ 由 $1=\tau'(\xi)W_R(X_\xi)\cdot\nu$ 严格排序。新环面的上/下内部若严格 $z>0,z<0$、只在两腰 $z=0$，外腰逐方位一次且 $\rho>R$、内腰 $\rho<R$，则外向水平流标记恰有一原像。$\rho>R/2+r,W_R(X)\cdot\nu>r$ 是可在部分子区应用的充分条件。

在一般新桥的一个足点记 $A=X_{xy}\cdot\nu_{xy}, B_0=|\nu_{xy}|^2,\ J^2=B_0\rho^2-A^2$，则 $\rho_\xi^2=\rho^2+2\xi A+\xi^2 B_0$。短组的直接比较给
\[
 C'(\xi)=B_0+\lambda'(z+\xi\nu_z)\nu_z^2-RJ^2/\rho_\xi^3\le1,\qquad
 C(\xi)=W_R(X_\xi)\cdot\nu .
\]
当 $m=\min_{[-r,r]}\rho_\xi>0$ 且 $RJ^2<(1+B_0)m^3$ 时 $C'(\xi)>-1$，故 $C(0)>r$ 已足够。$m$ 可保守取 $\rho-r$，或当 $B_0>0$ 在 $\xi=\mathrm{clip}(-A/B_0,-r,r)$ 取准确最小值。$B_0=0$ 时 $m=\rho$。在上述整个真缝 $B_0=1$，$J^2\le\rho^2-c^2$，$c=bA_*$。比值 $(x^2-c^2)/(x-r)^3$ 的导数符号为 $3c^2-x^2-2xr$，其在 $x\in[c,bB]$ 严格为正。原准确轴界给 $R[(bB)^2-c^2]/(bB-r)^3<.944<1$。故这项一般局部门在整个缝有严格余量，连接到 $C^2$ 上桥时有真实开邻域。

## 复现及误差层级

[真端口](../scripts/3f95_r262_r351_turning_return_port.py) 535e09013da3aa02d98df2913425a6da8c1cdec3 提供 `RightPort(donor,tau).right(height,1,0,u)` 和 `parameter_jets(height,u,order)`。$\tau=1$ 数值复用原 `3f95_short_arc_r349.py::ArcPorts.curve`；中间参数复用同一母线的三分区与32点 Gauss。数学对象使用 R351 的真 $w_*\in(.05523651,.05523652)$ 和 $A_*\in(.90295047326479,.90295047327581)$。浮点矩根仅为数值参考。

独立区间观测可取分片中点。对 $j\le2$，函数 $F=e^{i\alpha_\tau}(i\Delta)^j$ 在半扇 $|F''|<600$，由 $|\Delta|\le1.05,|\alpha'|<3.621,|\Delta'|<2.621,|\alpha''|,|\Delta''|<135$ 得出；后一界用 $S_9'\le630/256,w_*>.0552$。在 $j=2$ 时可取 $(135+3.621^2)1.05^2+4(3.621)(1.05)(2.621)+2(2.621)^2+2(1.05)135<600$。在任意长度不超过 $U$ 的原语，准确复合中点 $N=32768$ 等片余量 $\le600U^3/(24N^2)<2.7\,10^{-8}$。中点可直接用真 $w_*$ 区间作定向求值，轴矩另乘 $1/\sin U$。这是独立点包的截断项；浮点 Gauss 程序的舍入误差没有被当成已定向包住。

[有理比较与原形状核](../scripts/3f95_r262_r351_turning_return_bounds.cjs) 723b5d594157c946b8ccbdc3453981904a22e54f，复算 `node scripts/3f95_r262_r351_turning_return_bounds.cjs`。11 项有理门在 V8 实际通过。独立调用原 donor.source('arc') 得 $w_{\rm float}=.055236512217743367$，三个不同 $\tau$、29 个半扇角、至二阶的形状导数同物理差分最大差 $2.890\,10^{-11}$，公共 Gram 抽查最大 $5.552\,10^{-17}$。全桥尚须实际生成并对其自身统一证明。

Astra-visible-flex-3f95e8cefdcd，2026-11-29。
