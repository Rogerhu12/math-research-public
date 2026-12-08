# Jointly changing the true normal radius and radial density admits a sufficient linear curvature bound

**状态：已证明充分不等式。** 真正整个径向区间是否通过，仍由每个实际候选的有向覆盖判定；有限锥行本身不是连续证。

固定当前材料周期、柱形开领及截断，使完整径向对数密度 $h(s)$ 对其样条系数仿射。
允许材料图Q任意移动，只要求它仍为全盘微分同胚；它不改变内禀曲率。
记
$$
 \mathcal Lh=h'(s)+s h''(s),\qquad K=-2e^{-h}\mathcal Lh .
$$
当前法半径 $r>0$ 与密度 $h$ 可以一起变化到 $r+\delta r>0$、$h+\delta h$。
给定固定 $0<\alpha<1$，以下两条是真正的充分条件：
$$
 \pm\big(\mathcal Lh+\mathcal L\delta h\big)
 \le \frac{\alpha e^h}{2r^2}
 \left(1+\delta h-\frac{2\delta r}{r}\right).
$$
它们蕴含实际新目标与实际新半径满足
$$
 (r+\delta r)^2|K_{\rm new}|\le\alpha .
$$
由于 $h,\mathcal Lh$ 对真实径密系数仿射，两符号给线性锥行。
在本次实体中 $r=0.1d+0.001$，所以必须使用实际 $\delta r=0.1\delta d$，不能冻结这个半径导数。

## 证明

函数
$$
 \Psi(h,r)=\frac{e^h}{r^2}
$$
在 $\mathbb R\times(0,\infty)$ 上联合严格凸，因为其Hessian为
$$
 \frac{e^h}{r^2}
 \begin{pmatrix}
 1&-2/r\\
 -2/r&6/r^2
 \end{pmatrix},
$$
首主子式正且行列式为 $2/r^2$ 乘正的公共因子。
故
$$
 \frac{e^{h+\delta h}}{(r+\delta r)^2}
 \ge \frac{e^h}{r^2}
 \left(1+\delta h-\frac{2\delta r}{r}\right).
$$
两符号条件同时成立时，右侧非负，并且控制了
$|\mathcal L(h+\delta h)|$。乘以 $2e^{-(h+\delta h)}(r+\delta r)^2$ 得所需结论。证毕。

这包含指数密度与半径的完整有限非线性，不是仅将K一阶展开后忽略二阶项。
现有几何恢复阶段冻结整个目标时只留下半径列；合格共同步阶段才释放真实径密和Q。
本次还保留负极导数 $\rho'(0)\ge0.1$，其约束同样是线性的。

## 实际后继如何使用

后继只接原生48072881110真正完成的实体恢复末件，保留全部真实实体系数、材料足和接触。
若当前Q32五数组身份与已证Q64的前驱完全一致，就采用48054264739已经证明的Q64表示；不重做旧逆证或精确细分。
再采用48084461965的实际曲率受控径规，在返回实体的全部保存二喷上重新定价，明确记录更换目标。

每次锥包含两个符号的真曲率行，使用 $\alpha=0.98$。
真实候选先在整个 $s\in[0,1]$ 上以192位有向算术证明 $r_{\rm new}^2|K_{\rm new}|<0.999$，然后才进入原来的昂贵全实体/法足检查。
新目标未变而只是r变化时，可直接转用已有绝对K界；若该界不够，只继续原有覆盖中尚不能支持新半径的区间。
实体焦、双侧法球、直径、完整张量下降和Q的全局逆门都保留。
实际初物点库完全一致时共享一次真正全场检查，免去第二次一模一样的最近足查询。
本次完整输出还保存每个真实最近足及距离，使后继能够验证身份后复用。

实现入口为 scripts/r940_continue_the_true_scalar_flow_with_a_whole_curvature_controlled_radial_metric.py
及 scripts/r940_keep_the_whole_radial_curvature_with_the_true_scalar_flow.py。
参数是 computations/20261208-continue-the-true-restored-disk-with-Q64-and-whole-target-curvature.json；
原生宿主为 .github/workflows/actual-scalar-flow-with-whole-target-curvature.yml。
这里没有预告任何尚未返回的物理步或全时管结论。
