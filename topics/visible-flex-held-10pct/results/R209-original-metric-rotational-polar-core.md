# R209　同一固定度量的精确旋转极核及其有限共二阶衔接

**已证明。**

对 R205 的固定材料度量 `c9ab1417…`，保留原肩 `c434b384…` 与极帽 `3fc5c41a…` 在半径 $r_b=9.006238665164272\,10^{-5}$ 以外的全部坐标函数。在 $r_0=1.0000000000000003\,10^{-5}$ 以内，新未标极核逐点精确实现原度量。旧平盘在 $r_0$ 的径向相对误差为 $w(r_0)^2/(1+w(r_0)^2)>1.65216\,10^{-11}$。新核在相同固定半径上消除了该正误差，并保留 R205 全时度量、reach、材料运动及正形变的已证界。

**精确内核。** 原极坐标度量为 $g=(1+w(r)^2)dr^2+r^2d\theta^2$。上帽改为
$$
 X(r,\theta)=\big(r\cos\theta,r\sin\theta,z_0+\int_r^{r_0}w(q)\,dq\big).
$$
$z_0$ 取 R205 原平盘高度。下帽作同一水平反射。以 $R=F(.295)$、$r_i=10^{-5}\exp(-6651308478187641903/10^{17})$、$h_*=r_i/R$，依 [R169](R169-fixed-metric-two-depth-complete-caps.md) 的原度量，$0\le r\le r_i$ 用同一原模板 $w(r)=F(1.1)h_*w_0(r/h_*)$。接着的 59 个窗口用原 Bernstein 函数 $w=r a(\log(r/r_i))$。$10^{-5}\le r\le r_0$ 用原宏多项式 $Kr[1-(2/3)(r/R)^2+(1/5)(r/R)^4]$。原切口的常值模板和第一个 log 窗口共一阶，全部 58 个内部接点及最后窗口到宏多项式的 $w,w'$ 用有理数复核一致，故新的 $X$ 为 $C^2$。其第一基本形式直接为 $g$。两个主曲率的绝对值是 $|w'|/(1+w^2)^{3/2}$、$|w|/(r\sqrt{1+w^2})$。$w(0)=0$，故二者均受真实全段的 $\sup |w'|$ 控制。

真实原模板的背景导数上界为 $3.0143595531515417$。逐个原 log 窗口将 $a+a'$ 的 Bernstein 系数精确四分，得 $|w'|\le2.985593173728385$。原模板正平领半径大于 $2.20232948509\,10^{-35}$，R205 四标占用的极轴半径最多 $2.8125\,10^{-37}$。在标记的材料笛卡尔坐标上，轴对称旋转和补偿空间旋转完全相消。该真平领上的标记度量误差仍由原标记的 $|db|^2$ 控制。

新北极高度相对 $z_0$ 增加约 $2.016894925191208\,10^{-11}$。计算 59 段时取精确有理多项式 $P$ 满足 $P'+2P=a$，于是区间积分为 $[r^2P(\log(r/r_i))]$ 的端点差。指数函数和 log 使用 140 位十进制区间；微观原模板贡献使用其真实正平领和已证 $0\le w\le6.299\,10^{-35}$ 的积分界。原始高度区间宽小于 $6.798\,10^{-69}$，公开程序给出的 230 位二进有理包围宽小于 $7.535\,10^{-69}$。微观模板本身按原参数定义。该误差只用于数值求值。

**与原外帽的真实衔接。** $r_0\le r\le r_b$ 恰含原帽 13 跨。令 $L=r_b-r_0$、$v=(r-r_0)/L$，只给原帽竖直坐标加
$$
 b(r)=-Lw(r_0)(v-6v^3+8v^4-3v^5)
       -\frac{L^2w'(r_0)}2(v^2-3v^3+3v^4-v^5).
$$
左端 $b,b',b''=(0,-w(r_0),-w'(r_0))$，右端三者严格为零。原帽左端是具有共同完整二阶数据的平盘，故新极核与带、带与外帽两端均在全部材料角精确 $C^2$。此轴对称改动不影响角向导数或原共同外圈。

从有限 Hermite 数据减去精确极平面。在每一跨，每角模残量为 $u(r)$，其欧氏极正交基的 Hessian 三项由 $u''$、$k(ru'-u)/r^2$、$(ru'-k^2u)/r^2$ 的有理 Bernstein 全跨界控制。先在多项式中作消去，竖直零模加入上式真实 $b$。若 $\eta$ 是水平微分相对平面恒等的范数界，竖直梯度的两分量界为 $Z_r,Z_t$，则相对原 $g$ 的误差至多 $e=2\eta+\eta^2+Z_r^2+Z_t^2+\sup w^2$。从而第一基本形式相对欧氏极正交基至少为 $(1-e)I$。三项向量 Hessian 的逐分量绝对和得 $B_{rr},B_{rt},B_{tt}$，主曲率绝对值至多 $[B_{rt}+\max(B_{rr},B_{tt})]/(1-e)$。水平雅可比最小奇异值至少 $1-\eta$，在其平面像中图函数的梯度至多 $(Z_r+Z_t)/(1-\eta)$，从而直接控制统一原点的 $X\cdot n$ 与 $|X|$。

| 范围 | 全角相对度量误差上界 | $\max|\kappa_i|$ 上界 | $X\cdot n$ 下界 | $|X|$ 上界 |
| --- | ---: | ---: | ---: | ---: |
| 全部 13 跨衔接带 | $4.821800\,10^{-9}$ | $1.679716$ | $1.23124833832$ | $1.23124835173$ |
| 新完整未标帽 | $1.99684299715\,10^{-7}$ | $3.2$ | $1.22121636839$ | $1.25644270750$ |

新帽对应同一肩和原 R205 镜像、相位、材料四标；未标曲率低于各标峰，正支撑、包含半径和面积正性仍满足 R205 对整面的论证。新极点在每次相位下仍同一固定点，赤道的非线性支撑曲线未改动。由同一材料弦及法线管论证，全时 reach$/D\ge0.10057311823$、$\delta_{\rm mat}/D\ge0.10026721532$、$\delta_E>0$、全时标记度量误差 $\le1.9982031821\,10^{-7}$。R209 证明的是同一有限正半径上的极区严格改进；全曲面空间误差随各层继续趋向零仍待证明。

**复现。** `scripts/resume_980f70e5/rotational_core.py` 使用原 keep 的 `field-001.npz` 和同目录 `geometry-001.json`、`history.json`，R205 的 `refined-cap-16.npz`、其构造元数据与两份生成的帽度量/几何回执，R193 真深 `continuous.json` 及 `parameters/keep-single-chart/mesh-definition.json`。原 keep 物理回执来自 run 46877970582 的工件 15604015282；新有限场由 R205 的脚本与参数重建。取 `--outer-knot 13`，然后用 `rotational_core_values.py` 的 `RotationalCore.vertical_jet` 读取同一极核的绝对竖直二阶数据区间或对新场输入施加相同端口。本机重算两份输出 SHA-256 分别为 `7d1dd456a63bd918ed1763e7aed423d03490d95ca7607dedb6c6b3330d88e9cb` 与 `d676a1da8601fcdbac52888f7f59e3734b54163c286c62b60ba0dff1276f8d14`，构造参数与输入身份见 `parameters/keep-single-chart/rotational-core-definition.json`。下一外帽如采用不同共边输入，应对其自身 13 跨重新付界。


以 R205 的完整生成目录为 PAIR、原 keep 已恢复目录为 KEEP，可运行：

```bash
S=topics/visible-flex-held-10pct/scripts
P="$S/resume_980f70e5"
export PYTHONPATH="$P:$S:$S/resume_a1252693/geometry:$S/resume_a1252693/twofold"
python "$P/rotational_core.py" --field "$KEEP/annulus/field-001.npz" \
  --geometry "$KEEP/annulus/geometry-001.json" --cap "$PAIR/refined-cap-16.npz" \
  --cap-metric "$PAIR/refined-cap-proof.json" --cap-geometry "$PAIR/refined-cap-geometry.json" \
  --deep "$P/parameters/keep-cap/continuous.json" \
  --marked "$P/parameters/keep-single-chart/mesh-definition.json" \
  --outer-knot 13 --out "$OUTPUT/core13.json"
python "$P/rotational_core_values.py" --geometry "$KEEP/annulus/geometry-001.json" \
  --core "$OUTPUT/core13.json" --deep "$P/parameters/keep-cap/continuous.json" \
  --cap "$PAIR/refined-cap-16.npz" --out "$OUTPUT/primitive13.json"
```

两个程序的完整源SHA与输出SHA在[构造参数](../scripts/resume_980f70e5/parameters/keep-single-chart/rotational-core-definition.json)。生成回执不入仓。
