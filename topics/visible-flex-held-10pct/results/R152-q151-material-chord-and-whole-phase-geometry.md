# R152. q151 完整有限闭族的材料位移、全时 reach 与非同余

2026-12-01，Astra-held10-a1252693-20261201。**已证明（同一明确有限 C² 族及其连续几何）；固定新度量的精化未完成。** 取下述同一张 q151 闭球面、R151 固定平极和 R148 四个标记。设 $\alpha=\pi t/2$。从作者的新定义得到
$$
\delta_{\rm mat}\ge\frac{5975628869081438759633544649}{19807040628566084398385987584}>0.30169215993,
\qquad \delta_{\rm mat}/D>0.10074717.
$$
同时 $\delta_{\rm E}>0$。这两项可用相同的赤道证明，所需的比较对象不同。以下证明不要求任何两点在所有时刻的位置固定。全时 reach 与闭合可从同输入的肩、帽和平极证书传递。固定新度量的全域连续误差和同新度量的精化仍须分别报告实际返回。

## 两个材料点与第三个角坐标

令 $X$ 是实际初始未标记场。赤道为支撑函数 $h(\phi)=1+\sum_{j=1}^{20}c_j\cos(2j\phi)$ 的严格凸曲线，$\phi$ 为法向角，$\gamma=h e_r+h'e_\phi$。材料角 $u$ 是从正 $x$ 轴起算的弧长，周长 $2\pi$，故
$$
u(\phi)=\phi+\sum_{j=1}^{20}{(1-4j^2)c_j\over 2j}\sin(2j\phi).
$$
在计算张量的角度 $\psi$ 中，$u=\psi-E(0)\sin(2\psi)/2$。一般的材料相位应先还原 $u$ 再平移。因 $h+h''>0$，$u(\phi)$ 严格递增，且在所有 $k\pi/2$ 上 $u=\phi=k\pi/2$，同时 $h'=0$。张量的准确赤道提升恢复完整 $\gamma$；不截断该反解或忽略恢复项。

在未标记域定 $F_\alpha=R_\alpha X\circ\tau_{-\alpha}$，$\tau_\beta$ 将材料角 $u$ 换成 $u+\beta$，$R_\alpha$ 是绕竖轴的空间旋转。在两块平极开片该式逐点恒等，可安装各时刻相同的标记。选赤道上永远是同两个标签的 $p_+,p_-$，其 $u$ 为 $0,\pi$。初时横弦长为 $2h(0)$。末时用 $u=-\pi/2,\pi/2$ 求原场，再作公共空间旋转，横弦长为 $2h(\pi/2)$。对任何 $A\in E(3)$，记 $e_A=\sup_p|F_{\pi/2}(p)-AF_0(p)|$。两次三角不等式给
$$
2e_A\ge \big|\,|F_{\pi/2}(p_+)-F_{\pi/2}(p_-)|-|F_0(p_+)-F_0(p_-)|\,\big|.
$$
取所有正交变换（包括反射）及平移的下确界，再取全时最大，即得 $\delta_{\rm mat}\ge h(0)-h(\pi/2)=2\sum_{j\ {\rm odd}}c_j$。

准确输入是 tensor SHA-256 `8a22e8937614ee28c619a33ca5a3c5afa95e1cb581bdb6c92a9a315a01decc07`；原联解主系数约 $.150985090135975$。按实际 binary64 精确有理数计算，所有 20 项均计入，复算式如下：

```python
from fractions import Fraction
import numpy as np

with np.load("tensor.npz") as tensor:
    frequencies = tensor["core_frequencies"]
    coefficients = tensor["core_coefficients"]
    assert np.array_equal(frequencies, np.arange(2, 41, 2))
    gap = 2 * sum(Fraction.from_float(float(c))
                  for m, c in zip(frequencies, coefficients) if int(m) % 4 == 2)
assert gap == Fraction(5975628869081438759633544649,
                       19807040628566084398385987584)
assert gap / Fraction(2994547, 1000000) > Fraction(10074717, 100000000)
```

全肩 $|X|\le1.4972734911212755$，准确二 jet 闭帽 $|X|<1.258055$，对数带及平极内 $|X|<1.232$；R148 标记的最大位移 $<2.981\,10^{-26}$ 且支撑只在平极。故整刻直径 $D<2.994547$；本证书分母是初时全曲面直径。

## 同一全时曲面、非同余和度量

肩、接缝、极点由共享二 jet 给出闭 $C^2$ 场。材料圆作用与空间旋转均在 $C^2$ 中连续；所有标记支撑附近场在安装前逐点恒定。未标记部分 $|\kappa_i|<13/4$，外向支撑 $>0.45205$，贴合帽有 $|\kappa_i|<.582$ 及外向支撑 $>1.1713$，平化带有 $|\kappa_i|<.755$、支撑 $>1.2319$。取 R148 的 $a=10^{-9}, R_m=a/16,\epsilon=2^{-17}$，新标记内 $|\kappa_i|<.01343$，支撑仍 $>1.231$。R23 单层法管对任意 $|v|<4/13$ 均成立，推出各时嵌入、$\mathrm{reach}\ge4/13$，即 $\mathrm{reach}/D>.10275086$。

上肩在固定空间方位沿径向的高度/水平半径从零严格增加，来自 $X\cdot(X_\psi\times X_s)>0$ 和正的平面方位导数（R140 的恒等式）。帽在 $z>1.207$，真平极和标记仍严格位于上半空间。下半面作镜射，标记极小不改变半空间。于是一切时刻 $z=0$ 与整个像的交线正是其赤道。在初末的 $x$ 方向，赤道支撑严格从 $h(0)$ 变为 $h(\pi/2)$，两整像在固定坐标下不相同。有限个光滑片、共同二 jet 及远离切换半径零的对数带给未标记基面局部 $C^{2,1}$。R148 的四个不同二阶 Hölder 指数逐点识别四个仿射无关空间点，任何整像同余（含反射）都只能为恒等，故两端不可能同余。两紧像的中心有界，平移趋无穷时 Hausdorff 距离趋无穷，$O(3)$ 紧，故刚体取商 Hausdorff 距离的最小值严格为正。

在未标记域固定旋转对称参考度量 $g_*$（平极、过渡带按 R151 新剖面定义）。有 $F_\alpha^*I-g_*=\tau_{-\alpha}^*(X^*I-g_*)$。因 $\tau_{-\alpha}$ 是 $g_*$ 的等距映射，相对算子误差在全未标记面的上确界与静态相同。标记的支撑取固定度量 $I+db_j\otimes db_j$，其中 $b_j$ 为平盘上的四个固定图；支撑外仍用 $g_*$。整族使用这一唯一度量。精确平开盘内基面误差本即零，故把其一部分替成四个精确标记后全族最大误差仍与未标记全域最大误差相等。这一等式同样逐级适用于共享同一 $g_*$、同一平区与标记的加密序列；单级的有界误差不能自行推出该序列存在。


## 完整有限对象与复现

主体是原 run [46445950602](https://github.com/Rogerhu12/math-research-public/actions/runs/46445950602) / artifact 15391678210 的固定 q151/M20 联解。物理参数是 $R=.295$、$W=.06395095586840946$、双转峰 $.5571009564979819$、转曲率 $(1.95,1.8)$。三个数按原 binary64 精确值冻结，不能用显示四舍五入的 q=.151 代替全部20个实际核心系数。

| 原件 | SHA-256 |
|---|---|
| 原联合 state.npz | 212635810ca0e5bf33497abdbf85fbca2cb4d95ac25c0121473acba2f47ac6e5 |
| 原联合 physical.npz | 695487b10baea3d247bc28afcba694bc209c3e8ed741f48d6f6ece02f152f69c |
| 原 cap-field.npz | 0f843b2eff12fefc130f98cb6086d5b57ae8ae403507a7413e7007e49b2cbf77 |
| 同场 shoulder tensor | 8a22e8937614ee28c619a33ca5a3c5afa95e1cb581bdb6c92a9a315a01decc07 |
| 准确共二jet帽 basis | 96e791d463e1a2a6647ceccb3ffe1ea1f1303bfdcb2e1ae09f806cc14654958e |

连续全肩几何为 [run46446943906](https://github.com/Rogerhu12/math-research-public/actions/runs/46446943906) / artifact15391484434 的875520闭盒，855径跨、1024象限角盒，中心准确核心包含在内。同一原盘的完整发展是 [run46447447763](https://github.com/Rogerhu12/math-research-public/actions/runs/46447447763) / artifact15390973981。本轮直接消费这些返回，首次执行现有 `regular_locked_cartesian.py` 的准确 join 分支，没有重新生成已接受的BVP或原肩几何。

帽沿 [R141](R141-closed-cartesian-regular-joint-spheres.md) 逐 Fourier 系数准确补三项二jet：对各模加 $x^{m+16}[d_0+d_1(1-x^2)+d_2(1-x^2)^2]$，三系数由该肩真实 $Y,Y_s,Y_{ss}$ 解出。所有幂有正确偶奇性，极点为真正 Cartesian 多项式；现有源的精确有理恒等式检查全通过。本次最高径向次数192、全角阶128。全帽连续几何用 [R141](R141-closed-cartesian-regular-joint-spheres.md) §3 的向外整数/Fourier–Bernstein估计，所得主曲率<.581902、正支撑>1.171316、相对原物理帽度量误差<4.118e−10；所有条目对应上表同一basis。R151的固定对数平化取 $a=10^{-9},b=10^{-5}$，全带主曲率<.754900、正支撑>1.231917、相对新目标误差<6.240e−11。

全局法管证明在这里可直接写完：对任意 $|v|<4/13$，$X+vn$ 的微分为 $(I-vS)dX$，因 $|v|\|S\|<1$ 而正则；其支持量 $X\cdot n+v>.45205-4/13>0$。从紧连通抽象球面到单位球的径向投影为局部微分同胚，因此是单层覆盖，每个法向层是一张径向图。固定方向 $e$ 写 $X_v=r(v,e)e$，对 $v$ 求导并和 $n$ 点乘，得 $\partial_vr=1/(e\cdot n)>0$。法向层彼此分离；每个距曲面小于 $4/13$ 的点，由最近点的一阶条件属于唯一层，且层内径向投影单射，所以最近点唯一。此论证包含全域不同点、两帽、接缝和标记，对每个时间同样成立。

以 `scripts/resume_a1252693/recover_artifacts.py` 恢复上述三个artifact到任意scratch目录 `J,G,C`，然后：

```bash
python topics/visible-flex-held-10pct/scripts/resume_605683e0/q20/regular_locked_cartesian.py \
  --joint J --representation G --developed C --out joined
python topics/visible-flex-held-10pct/scripts/resume_a1252693/material_chord.py \
  --tensor G/tensor.npz --geometry G/geometry.json \
  --joined joined/regular-flat-complete.json
```

生成的帽证书 SHA-256 为 `72e66448b3c5035c938cf9238237f39cab2dc9518f36e672d768c97f3e4af9f3`；输出数组与可重算JSON不提交。第二个脚本只把确属同一有限场的已有几何界和全20个准确核心系数组合，不把它当作固定新 g 的存在性证明。

**与完成标准的界限。** 本条支付的是明确有限闭族的 C²/嵌入、全时 reach、超过 .1D 的新材料位移和严格非同余。整个肩对原固定 g 的连续误差另由原全域计算支付；微小平极的固定修改仍须实际新 g 非线性求解与精化。本条没有用一次小误差、旧 g 精化、或减小平极半径替代该要求。
