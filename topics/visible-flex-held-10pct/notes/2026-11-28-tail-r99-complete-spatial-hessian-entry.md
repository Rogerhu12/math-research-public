# R99 所需同场完整坐标 Hessian：独立真实来源入口

## 范围与实际执行状态

新增 `tail/qr_fixed_complete_spatial_hessian.py` 直接消费一个**真正完成**的 `qr_fixed_complete_time_bounds.py` summary，复用其中相同的 own fixed 来源、final physical H、完整 tail、prefix/cut、公共 atlas 与 canonical R67 帽。它支付 R99 中基础场的完整空间二阶界，不调用 BVP、native、mean 重新构造或角积分，不重新认证旧几何盒。

本条只有源实现、完整公式及实际纯代数核验，**尚无合法实际 own fixed 场输入**。没有输出当前场的 $H_2,\gamma,B_2$，没有伪造正向来源包，也没有据此声称新的时间层数或 reach。现有完整 R98 生产者及其定义、门和历史记录均不改动。

纯数学源是 `tail/rational_spatial_hessian_bounds.py`，核验源是 `tail/check_rational_spatial_hessian.py`。输入真实源完整成立以后，新入口才遍历所有实际区间；任何部分返回保留 `incomplete` 状态。

## 1. 三个量及其坐标含义

输出分别控制

$$
H_2\ge\sup\|D^2_{\rm coord}Y\|_F,\qquad
\gamma\ge\sup\|g^{-1}\|_{\rm op},\qquad
B_2\ge\sup_{|v|_g=1}|D^2_{\rm coord}Y[v,v]|.
$$

这里的所有上确界都遍及相同实际 atlas 的全部图域、上下反射与相位。向量 Hessian Frobenius 范数包括混合项的系数 $2$。$B_2$ 可按分量先归一获得更紧的界；另外始终有可用界 $B_2\le\gamma H_2$。代码保留两个独立有效上界的较小者，并在完整聚合后再次核该关系。

这些量是完整坐标二阶量，不是法向第二基本形式。它们不要求原族与目标 $g$ 精确等距；R99 使用的实际相对 metric 门仍须由另一个同场完整证书支付。

空间导数不因时间相位的消零性质而丢失高度零模。只有真正的常数高度平移不影响 Hessian；完整径向非恒定零模、deep collar 和真实背景高度导数全部保留。

## 2. Prefix、cut 与柱

入口重用冻结的 `qr_fixed_complete_prefix_c2.py`、`qr_fixed_prefix_time_bounds.py` 及其完整 physical-$\theta$ 代数。它读取原真实有限 mean、完整 Cartesian Hermite 系数、角表、中心 lift、完整 cut 修补和共享角图，不重新构造这些定义。

对同源区间，设完整物理材料角二阶向量界为 $P_{20},P_{11},P_{02}$，原真实 target 半径下界为 $a_->0$。则

$$
H_2\le\sqrt{P_{20}^2+2P_{11}^2+P_{02}^2},\qquad
\gamma\le\max(1,a_-^{-2}),
$$

并可直接取

$$
B_2\le\sqrt{P_{20}^2+2(P_{11}/a_-)^2+(P_{02}/a_-^2)^2}.
$$

$a_-$ 来自同一已完成 prefix time receipt 的原区间 target oracle，不换成采样半径。新入口重新核其完整有理区间库存与相同 material-chart $\rho$ 下界，并从同场精确系数重算这次所需的全向量二阶 majorant。

中央柱的坐标为竖直长度和单位材料弧长；目标 metric 是恒等阵，只有材料角二阶导数贡献。因此它使用同场 true core 已严格给出的 $|\kappa|$ 上界，取 $H_2=B_2\le K_{\rm core}$、$\gamma=1$。半柱长只作平移，不改变空间 Hessian。

## 3. 完整尾部的真实背景导数

新入口沿原 `CompleteTail` 的完整源门核 R58 的同一参数、校准常数、真实积分定义与 normalization。**仅在该门成立时**使用 R58 的完整背景结论

$$
0\le w\le 41/100,\qquad
|\kappa_{\rm mer}|,|\kappa_{\rm ang}|\le8.
$$

本条没有把 R58 的旧非旋转场或旧空间位置数字继承给新场。所用只是真正相同的旋转背景定理。令 $G=1+w_{\max}^2$、$K=8$。背景高度满足

$$
|Z_{RR}|=|w_R|\le K G^{3/2},\qquad
|Z_R/R|=|w/R|\le K\sqrt G.
$$

所以在 Cartesian 环图中，背景的完整 Hessian Frobenius 界为

$$
H_{2,\mathrm{background},xy}\le K\sqrt{G^3+G}.
$$

背景水平映射是 $(x,y)$，其 Cartesian Hessian **严格为零**；该相消是函数恒等式，而非浮点减法或曲率近似。

## 4. 全 Fourier 扰动、全部图变换

每个实际有限或 deep 区间完整保留原 planar 和 height 谱，并强制包含 planar mode $1$ 与 height mode $0$。所有保存系数多项式均由原精确 Bernstein 代数支付；不截去高模或均值。只有原 reader 声明确为无扰动的 inner rotational 区域可以省去扰动系数。

设由完整空间谱得到 $V_R,V_{RR},V_\theta,V_{R\theta},V_{\theta\theta}$ 的向量范数上界，区间半径为 $[R_-,R_+]$ 且 $R_->0$。Cartesian 变换的完整三个 Hessian 分量分别控制为

$$
V_{RR},\quad
\frac{V_{R\theta}}{R_-}+\frac{V_\theta}{R_-^2},\quad
\frac{V_{\theta\theta}}{R_-^2}+\frac{V_R}{R_-}.
$$

中间一项包含来自 $-V_\theta/R^2$ 的绝对值成本，最后一项包含 $V_R/R$；没有遗漏极坐标连接项。对这三个量取完整对称 Frobenius 范数，再加上一节的真实背景 Hessian 界。该图中的旋转 target 为 $I+w^2dr\otimes dr\ge I$，所以 $\gamma_{xy}=1$。

为与完整 R98 time atlas 一致，入口还同时覆盖物理 $(R,\theta)$ 和原真实公共弧长 $(s,\theta)$。前者三个完整向量二阶界为

$$
KG^{3/2}+V_{RR},\quad 1+V_{R\theta},\quad R_++V_{\theta\theta}.
$$

后者利用 $|R_s|\le1$、$|R_{ss}|\le K$，以及真实单位速背景子午线的 $|X_{ss}|\le K$，得到

$$
K+V_{RR}+KV_R,\quad 1+V_{R\theta},\quad R_++V_{\theta\theta}.
$$

两种环坐标均可用 $\gamma\le\max(1,R_-^{-2})$，归一后的二阶界保留混合项的 $1/R_-$ 和角二阶项的 $1/R_-^2$。完整源输出三种图界的最大值，不把相异坐标的裸 jet 混成一个未声明范数。

极点用独立 Cartesian 盘图。环图从正的实际 cuff 开始，故不会将一个发散的极坐标逆 metric 界延伸至 $R=0$。全部 finite、deep、inner annulus 的分区沿原实际库存；没有固定写死 1152 段或每段 16 区间。

## 5. 完整固定帽盘与所有相位

盘仍是原 canonical R67 有理全谐波 marker，半径和幅度逐字来自同一实际 complete definition。原 metadata 给出

$$
\|D^2f\|_{\rm op}\le252\varepsilon/r^2.
$$

所以盘上完整向量 Hessian Frobenius 可用 $\sqrt2\,252\varepsilon/r^2$，且 $g=I+Df\otimes Df\ge I$，取 $\gamma=1$。平的盘补集自动被同一界覆盖；边界公共两阶零 jet 沿原 source 保留。没有改半径、帽幅或固定 $g$。

非盘部分的相位作用在同一真实物理材料角；输出刚体旋转与常数平移保持上述空间范数。Cartesian 环图的材料相移是固定角度的输入旋转，Frobenius 范数也保持。固定帽盘只有水平仿射部分随 held frame 改变，竖直完整 marker 不换定义。因此各组件的上界直接覆盖完整相位区间，不以有限 $t$ 采样替代。

## 6. 真实完成合同与 R99 消费接口

新入口只有下面一种消费方式：

```bash
python topics/visible-flex-held-10pct/scripts/resume_20261128/tail/qr_fixed_complete_spatial_hessian.py \
  --complete-time /scratch/SAME_ACTUAL_OWN_FIELD/time/summary.json \
  --outdir /scratch/SAME_ACTUAL_OWN_FIELD/spatial-hessian
```

路径为复现示意；本条没有对不存在的实际 own fixed 输入执行该命令。输出需保持在 scratch，不入 Git。

schema 为 `genuine-own-fixed-complete-coordinate-spatial-Hessian-v1`。只有 11 个同场组件全覆盖才输出终态 `actual_complete_same_atlas_spatial_Hessian_certified`，并令 `actual_complete_spatial_Hessian_certified`、`all_declared_chart_domains_covered` 为真且 `pending_components=[]`。

`R99_constants` 含三个 Fraction 字符串：`H2_exact`、`gamma_exact`、`B2_exact`。`source=ref(__file__)`、完整 `source_hashes` 与 `actual_complete_time_bounds` ref 绑定真实生产者。`source_run`、`actual_source`、`fixed_problem`、`geometry_bundle`、`actual_complete_definition`、`actual_complete_atlas_definition`、`canonical_marker_metadata` 以及 phase/held/cut/半柱长四个 exact 字段逐项沿同一原 time 对象核验。原 `R98_constants` 不改写。

入口重新执行真正 own accepted gate；完整 source/raw/physical/binding/packet/runtime/baseline/port/native manifest 都保留。每个新 prefix/tail 标量 receipt 持久保存，末尾核实际完整库存，并重核所有主 receipt、数学源及 prefix 原数据身份。部分源或部分组件不冒充完整。

Root 的 R99 整合器可用 `at_time_grid` 的保守 $B_2=\gamma H_2$，也可在 `geometry_at_errors` 中使用这里独立较紧的 $B_2$，同时保留 $b_2=\gamma M_2h^2/8$。实际完整 metric 的 $\eta$、实际全图 $R,\sigma,K$ 仍须来自同一图的真证书；本 H2 入口没有从 caller 参数或采样补造它们。

## 7. 已实际核验

三源编译与实际入口 `--help` 返回 0。纯代数检查实际返回 0，30 项通过：独立对完整形式 Fourier/径向多项式直接作 Cartesian 微分；核高度零模的非恒定部分确实增加空间 Hessian、常数平移确实消失；缺完整零模及极点极坐标门拒绝；核各向异性 $g$ 单位向量上的完整二次型；核全部三类尾部坐标都包含于输出最大值。

这些形式有理输入明确不是实际接受场。小 receipt 为 `held10-tail-preparation/spatial-Hessian-20261128/algebra.json`，SHA-256 `a2712ccd5af94a64bee283b037f129ccec7892b6914dd930f3bf76669681cc6f`。关键背景与图变换公式已有协作者只读逐式复核；没有新增独立审批门，也没有伪称执行了未来完整场证书。
